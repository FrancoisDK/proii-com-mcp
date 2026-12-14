import pytest

from proii_com_mcp.files import (
    copy_simulation_triplet,
    inspect_simulation_files,
    probe_case_readable,
    require_complete_triplet,
)


def test_triplet_must_share_stem_and_folder(tmp_path):
    source = tmp_path / "case.pr1"
    source.write_text("input", encoding="utf-8")
    source.with_suffix(".pr2").write_text("results", encoding="utf-8")
    source.with_suffix(".pr3").write_text("report", encoding="utf-8")

    result = require_complete_triplet(source)

    assert result["complete_triplet"] is True
    assert result["files"]["pr2"]["path"].endswith("case.pr2")
    assert result["fingerprint_sha256"]


def test_missing_companion_is_reported(tmp_path):
    source = tmp_path / "case.pr1"
    source.write_text("input", encoding="utf-8")

    result = inspect_simulation_files(source)

    assert result["complete_triplet"] is False
    assert any("case.pr2" in error for error in result["errors"])


def test_copy_simulation_triplet_isolates_writes_from_source(tmp_path):
    source = tmp_path / "source" / "case.pr1"
    source.parent.mkdir()
    originals = {
        ".pr1": b"input",
        ".pr2": b"database",
        ".pr3": b"results",
    }
    for extension, content in originals.items():
        source.with_suffix(extension).write_bytes(content)
    destination = tmp_path / "worker"

    copied_pr1 = copy_simulation_triplet(source, destination)
    copied_pr1.write_bytes(b"modified by COM")

    assert copied_pr1.parent == destination
    assert copied_pr1.read_bytes() == b"modified by COM"
    for extension, content in originals.items():
        assert source.with_suffix(extension).read_bytes() == content


def test_copy_simulation_triplet_requires_all_companions(tmp_path):
    source = tmp_path / "case.pr1"
    source.write_bytes(b"input")

    with pytest.raises(FileNotFoundError, match="case.pr2"):
        copy_simulation_triplet(source, tmp_path / "worker")


def test_probe_reports_unavailable_when_com_cannot_be_imported(tmp_path, monkeypatch):
    source = tmp_path / "case.pr1"
    source.write_bytes(b"input")
    source.with_suffix(".pr2").write_bytes(b"db")
    source.with_suffix(".pr3").write_bytes(b"results")

    def boom():
        raise FileNotFoundError("no examples directory")

    monkeypatch.setattr("proii_com_mcp.legacy_extractors.ensure_examples_path", boom)

    result = probe_case_readable(source)

    assert result["readable"] is None
    assert "COM probe unavailable" in result["detail"]


def test_probe_reports_false_when_open_fails(tmp_path, monkeypatch):
    source = tmp_path / "case.pr1"
    source.write_bytes(b"input")
    source.with_suffix(".pr2").write_bytes(b"db")
    source.with_suffix(".pr3").write_bytes(b"results")

    class FakeP2com:
        @staticmethod
        def instantiate_P2DB(_path):
            raise ConnectionError("returned None after 3 attempt(s)")

        @staticmethod
        def cleanup_P2DB(_db, _srv):
            pass

    monkeypatch.setattr(
        "proii_com_mcp.legacy_extractors.ensure_examples_path", lambda: None
    )
    monkeypatch.setitem(__import__("sys").modules, "P2com", FakeP2com)

    result = probe_case_readable(source)

    assert result["readable"] is False
    assert "returned None" in result["detail"]


def test_probe_reports_true_when_open_succeeds(tmp_path, monkeypatch):
    source = tmp_path / "case.pr1"
    source.write_bytes(b"input")
    source.with_suffix(".pr2").write_bytes(b"db")
    source.with_suffix(".pr3").write_bytes(b"results")

    class FakeP2com:
        @staticmethod
        def instantiate_P2DB(_path):
            return object(), object()

        @staticmethod
        def cleanup_P2DB(_db, _srv):
            pass

    monkeypatch.setattr(
        "proii_com_mcp.legacy_extractors.ensure_examples_path", lambda: None
    )
    monkeypatch.setitem(__import__("sys").modules, "P2com", FakeP2com)

    result = probe_case_readable(source)

    assert result["readable"] is True


def test_remove_directory_with_retry_retries_transient_locks(tmp_path, monkeypatch):
    from proii_com_mcp.files import remove_directory_with_retry

    target = tmp_path / "locked"
    target.mkdir()
    (target / "case.pr1").write_bytes(b"data")

    calls = {"n": 0}
    real_rmtree = __import__("shutil").rmtree

    def flaky(path, *args, **kwargs):
        calls["n"] += 1
        if calls["n"] < 3:
            raise PermissionError("COM server is releasing the file")
        return real_rmtree(path, *args, **kwargs)

    monkeypatch.setattr("proii_com_mcp.files.shutil.rmtree", flaky)
    monkeypatch.setattr("proii_com_mcp.files.time.sleep", lambda _s: None)

    assert remove_directory_with_retry(target) is None
    assert calls["n"] == 3
    assert not target.exists()


def test_remove_directory_with_retry_reports_persistent_failure(tmp_path, monkeypatch):
    from proii_com_mcp.files import remove_directory_with_retry

    target = tmp_path / "locked"
    target.mkdir()

    def always_locked(path, *args, **kwargs):
        raise PermissionError("still locked")

    monkeypatch.setattr("proii_com_mcp.files.shutil.rmtree", always_locked)
    monkeypatch.setattr("proii_com_mcp.files.time.sleep", lambda _s: None)

    error = remove_directory_with_retry(target, attempts=3)

    assert error is not None
    assert "still locked" in error
