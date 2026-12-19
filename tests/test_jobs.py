import os

import pytest

from proii_com_mcp.jobs import (
    _cleanup_worker_directory,
    ensure_com_environment,
    resolve_categories,
)


class _RetryingDirectory:
    name = "temporary-copy"


class _MessageQueue:
    def __init__(self):
        self.messages = []

    def put(self, message):
        self.messages.append(message)


def test_temporary_copy_cleanup_reports_failure(monkeypatch):
    directory = _RetryingDirectory()
    message_queue = _MessageQueue()
    monkeypatch.setattr(
        "proii_com_mcp.jobs.remove_directory_with_retry",
        lambda _path: "still locked",
    )

    _cleanup_worker_directory(directory, message_queue)

    assert len(message_queue.messages) == 1
    assert message_queue.messages[0]["category"] == "temporary_files_cleanup"
    assert "still locked" in message_queue.messages[0]["message"]


def test_temporary_copy_cleanup_is_silent_on_success(monkeypatch):
    directory = _RetryingDirectory()
    message_queue = _MessageQueue()
    monkeypatch.setattr(
        "proii_com_mcp.jobs.remove_directory_with_retry", lambda _path: None
    )

    _cleanup_worker_directory(directory, message_queue)

    assert message_queue.messages == []


def test_ensure_com_environment_restores_missing_tmp(monkeypatch):
    monkeypatch.delenv("TMP", raising=False)
    monkeypatch.setenv("TEMP", r"C:\Users\test\AppData\Local\Temp")

    ensure_com_environment()

    assert os.environ["TMP"] == r"C:\Users\test\AppData\Local\Temp"


def test_ensure_com_environment_preserves_existing_tmp(monkeypatch):
    monkeypatch.setenv("TMP", r"C:\custom\tmp")
    monkeypatch.setenv("TEMP", r"C:\Users\test\AppData\Local\Temp")

    ensure_com_environment()

    assert os.environ["TMP"] == r"C:\custom\tmp"


def test_ensure_com_environment_falls_back_to_tempfile(monkeypatch):
    monkeypatch.delenv("TMP", raising=False)
    monkeypatch.delenv("TEMP", raising=False)

    ensure_com_environment()

    assert os.environ["TMP"]


def test_resolve_categories_defaults_to_everything():
    selected = resolve_categories(None)
    assert "components" in selected
    assert "streams" in selected


def test_resolve_categories_always_includes_components():
    assert resolve_categories(["streams"]) == ["streams", "components"]
    assert resolve_categories(["columns", "pumps"]) == ["columns", "pumps", "components"]


def test_resolve_categories_keeps_explicit_components_once():
    assert resolve_categories(["components"]) == ["components"]


def test_resolve_categories_rejects_unknown():
    with pytest.raises(ValueError, match="Unsupported extraction categories"):
        resolve_categories(["streams", "bogus"])


def test_resolve_categories_rejects_empty():
    with pytest.raises(ValueError, match="At least one"):
        resolve_categories([])
