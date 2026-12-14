"""Tests for comparing two extraction runs of the same simulation."""

import pytest

from proii_com_mcp.compare import compare_runs
from proii_com_mcp.database import (
    create_run,
    finish_run,
    initialize_database,
    store_category,
)


def _run(run_id: str, sha256: str = "abc123") -> dict:
    return {
        "run_id": run_id,
        "stem": "case",
        "fingerprint_sha256": sha256,
        "files": {key: {"path": f"C:/runs/case.{key}"} for key in ("pr1", "pr2", "pr3")},
    }


def _seed(database, run_id: str, streams: dict, sha256: str = "abc123") -> None:
    create_run(database, _run(run_id, sha256))
    store_category(database, run_id, "streams", list(streams.items()))
    finish_run(database, run_id, "completed")


def _stream(temperature: float, pressure: float, name: str = "FEED") -> dict:
    return {
        "stream": {
            "General Data": {"Stream Name": name},
            "Total Stream Properties": {
                "Temperature": temperature,
                "Pressure": pressure,
            },
        }
    }


def test_identical_runs_report_no_changes(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    _seed(database, "base", {"FEED": _stream(313.15, 100.0)})
    _seed(database, "same", {"FEED": _stream(313.15, 100.0)})

    result = compare_runs(database, "base", "same")

    assert result["summary"]["delta_count"] == 0
    assert result["summary"]["unchanged_attributes"] == 3
    assert result["deltas"] == []


def test_numeric_change_reports_difference_and_percent(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    _seed(database, "base", {"FEED": _stream(313.15, 100.0)})
    _seed(database, "hot", {"FEED": _stream(350.0, 100.0)})

    result = compare_runs(database, "base", "hot")

    assert result["summary"]["changed_attributes"] == 1
    delta = result["deltas"][0]
    assert delta["kind"] == "changed"
    assert delta["attribute"].endswith("/Temperature")
    assert delta["before"] == 313.15
    assert delta["after"] == 350.0
    assert delta["difference"] == pytest.approx(36.85)
    assert delta["percent"] == pytest.approx(36.85 / 313.15 * 100)


def test_added_and_removed_objects_are_listed(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    _seed(database, "base", {"FEED": _stream(313.15, 100.0)})
    _seed(database, "next", {"FEED": _stream(313.15, 100.0), "PROD": _stream(300.0, 50.0)})

    result = compare_runs(database, "base", "next")

    assert result["added_objects"] == [{"category": "streams", "object": "PROD"}]
    assert result["removed_objects"] == []
    assert result["summary"]["added_objects"] == 1


def test_removed_object_is_reported(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    _seed(database, "base", {"FEED": _stream(313.15, 100.0), "PROD": _stream(300.0, 50.0)})
    _seed(database, "next", {"FEED": _stream(313.15, 100.0)})

    result = compare_runs(database, "base", "next")

    assert result["removed_objects"] == [{"category": "streams", "object": "PROD"}]
    assert result["summary"]["removed_objects"] == 1


def test_attribute_added_and_removed_within_an_object(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    _seed(database, "base", {"FEED": {"stream": {"A": 1}}})
    _seed(database, "next", {"FEED": {"stream": {"B": 2}}})

    result = compare_runs(database, "base", "next")

    kinds = {(d["attribute"], d["kind"]) for d in result["deltas"]}
    assert ("stream/A", "removed") in kinds
    assert ("stream/B", "added") in kinds


def test_runs_from_different_sources_are_rejected(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    _seed(database, "base", {"FEED": _stream(313.15, 100.0)}, sha256="aaa")
    _seed(database, "other", {"FEED": _stream(313.15, 100.0)}, sha256="bbb")

    with pytest.raises(ValueError, match="different simulations"):
        compare_runs(database, "base", "other")


def test_unknown_run_is_rejected(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)

    with pytest.raises(ValueError, match="Unknown run"):
        compare_runs(database, "nope", "also-nope")


def test_category_filter_limits_the_comparison(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    create_run(database, _run("base"))
    store_category(database, "base", "streams", [("FEED", _stream(313.15, 100.0))])
    store_category(database, "base", "pumps", [("P1", {"duty": 10.0})])
    finish_run(database, "base", "completed")
    create_run(database, _run("next"))
    store_category(database, "next", "streams", [("FEED", _stream(350.0, 100.0))])
    store_category(database, "next", "pumps", [("P1", {"duty": 99.0})])
    finish_run(database, "next", "completed")

    result = compare_runs(database, "base", "next", category="streams")

    assert result["category_filter"] == "streams"
    assert {d["category"] for d in result["deltas"]} == {"streams"}


def test_deltas_are_limited_and_flagged_as_truncated(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    _seed(database, "base", {"FEED": {"stream": {f"F{i}": i for i in range(50)}}})
    _seed(database, "next", {"FEED": {"stream": {f"F{i}": i + 1 for i in range(50)}}})

    result = compare_runs(database, "base", "next", limit=10)

    assert len(result["deltas"]) == 10
    assert result["summary"]["delta_count"] == 50
    assert result["summary"]["truncated"] is True


def test_largest_relative_change_sorts_first(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    _seed(database, "base", {"FEED": {"stream": {"small": 100.0, "big": 10.0}}})
    _seed(database, "next", {"FEED": {"stream": {"small": 101.0, "big": 20.0}}})

    result = compare_runs(database, "base", "next")

    assert result["deltas"][0]["attribute"].endswith("/big")
    assert result["deltas"][0]["percent"] == pytest.approx(100.0)


def test_float_noise_within_tolerance_is_not_a_change(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    _seed(database, "base", {"FEED": {"stream": {"rate": 0.11874370998481708}}})
    _seed(database, "next", {"FEED": {"stream": {"rate": 0.11874370998481709}}})

    result = compare_runs(database, "base", "next")

    assert result["summary"]["delta_count"] == 0


def test_zero_baseline_reports_no_percent(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    _seed(database, "base", {"FEED": {"stream": {"duty": 0.0}}})
    _seed(database, "next", {"FEED": {"stream": {"duty": 5.0}}})

    result = compare_runs(database, "base", "next")

    delta = result["deltas"][0]
    assert delta["difference"] == 5.0
    assert "percent" not in delta
