"""Tests for the web layer's MCP bridge and route wiring."""

import json

import pytest

from proii_com_mcp.web import bridge


class _Result:
    def __init__(self, texts, is_error=False):
        self.content = [type("Item", (), {"text": text})() for text in texts]
        self.isError = is_error


def test_decode_parses_json_payloads():
    assert bridge._decode(_Result([json.dumps({"a": 1})])) == {"a": 1}


def test_decode_returns_plain_text_when_not_json():
    assert bridge._decode(_Result(["plain text"])) == "plain text"


def test_decode_returns_none_for_empty_content():
    assert bridge._decode(_Result([])) is None


def test_decode_raises_on_error_result():
    with pytest.raises(bridge.McpBridgeError, match="boom"):
        bridge._decode(_Result(["boom"], is_error=True))


def test_app_exposes_mcp_endpoint_and_api_routes():
    pytest.importorskip("fastapi")
    from proii_com_mcp.web.app import create_app

    app = create_app()
    paths = {getattr(route, "path", "") for route in app.routes}

    assert "/mcp" in paths
    assert "/api/health" in paths
    assert "/api/tools" in paths
    assert "/api/runs" in paths
    assert "/api/query" in paths
    assert "/api/manuals/search" in paths


def test_mcp_endpoint_is_mounted_at_documented_path():
    pytest.importorskip("fastapi")
    from proii_com_mcp.web.app import MCP_PATH, create_app

    app = create_app()
    mounts = {
        getattr(route, "path", "")
        for route in app.routes
        if route.__class__.__name__ == "Mount"
    }

    assert MCP_PATH in mounts
    assert MCP_PATH == "/mcp"


def test_health_endpoint_responds_through_the_app(tmp_path, monkeypatch):
    """A live request catches wiring bugs that route assertions miss.

    The trailing-slash 404, the uninitialised MCP task group, and the 422 from
    models defined inside create_app all passed the route-existence checks.
    """
    pytest.importorskip("fastapi")
    from fastapi.testclient import TestClient

    from proii_com_mcp.web.app import create_app

    monkeypatch.setenv("PROII_COM_DB_PATH", str(tmp_path / "runs.sqlite3"))
    app = create_app()

    with TestClient(app) as client:
        response = client.get("/api/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["mcp_endpoint"] == "/mcp"


def test_mcp_endpoint_accepts_a_real_session(tmp_path, monkeypatch):
    """The mounted MCP app must be reachable at /mcp, not /mcp/mcp."""
    pytest.importorskip("fastapi")
    from fastapi.testclient import TestClient

    from proii_com_mcp.web.app import create_app

    monkeypatch.setenv("PROII_COM_DB_PATH", str(tmp_path / "runs.sqlite3"))
    app = create_app()

    with TestClient(app) as client:
        response = client.post(
            "/mcp",
            json={
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {},
                    "clientInfo": {"name": "test", "version": "1"},
                },
            },
            headers={"Accept": "application/json, text/event-stream"},
        )

    assert response.status_code == 200
    assert "proii-com-mcp" in response.text


def test_query_endpoint_accepts_a_json_body(tmp_path, monkeypatch):
    """Models defined inside create_app produced 422s; this pins the contract."""
    pytest.importorskip("fastapi")
    from fastapi.testclient import TestClient

    from proii_com_mcp.database import initialize_database
    from proii_com_mcp.web.app import create_app

    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    monkeypatch.setenv("PROII_COM_DB_PATH", str(database))
    app = create_app()

    with TestClient(app) as client:
        response = client.post(
            "/api/query",
            json={"sql": "SELECT 1 AS one", "limit": 10},
        )

    assert response.status_code == 200, response.text
    assert response.json()["rows"] == [{"one": 1}]


def test_decode_joins_multiple_content_items():
    """A tool returning several text items must not be truncated to the first."""
    result = _Result(["line one", "line two"])

    assert bridge._decode(result) == "line one\nline two"


def test_decode_parses_json_split_across_items():
    result = _Result(['{"a":', " 1}"])

    assert bridge._decode(result) == {"a": 1}


def test_compare_endpoint_returns_deltas(tmp_path, monkeypatch):
    """The compare route must reach the tool through the bridge and return data."""
    pytest.importorskip("fastapi")
    from fastapi.testclient import TestClient

    from proii_com_mcp.database import (
        create_run,
        finish_run,
        initialize_database,
        store_category,
    )
    from proii_com_mcp.web.app import create_app

    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    for run_id, temperature in (("base", 313.15), ("hot", 350.0)):
        create_run(
            database,
            {
                "run_id": run_id,
                "stem": "case",
                "fingerprint_sha256": "abc123",
                "files": {k: {"path": f"C:/runs/case.{k}"} for k in ("pr1", "pr2", "pr3")},
            },
        )
        store_category(
            database, run_id, "streams", [("FEED", {"stream": {"Temperature": temperature}})]
        )
        finish_run(database, run_id, "completed")
    monkeypatch.setenv("PROII_COM_DB_PATH", str(database))
    app = create_app()

    with TestClient(app) as client:
        response = client.post(
            "/api/compare",
            json={"baseline_run_id": "base", "candidate_run_id": "hot"},
        )

    assert response.status_code == 200, response.text
    body = response.json()
    assert body["summary"]["changed_attributes"] == 1
    assert body["deltas"][0]["after"] == 350.0


def test_compare_endpoint_rejects_mismatched_sources(tmp_path, monkeypatch):
    pytest.importorskip("fastapi")
    from fastapi.testclient import TestClient

    from proii_com_mcp.database import create_run, finish_run, initialize_database
    from proii_com_mcp.web.app import create_app

    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    for run_id, sha in (("base", "aaa"), ("other", "bbb")):
        create_run(
            database,
            {
                "run_id": run_id,
                "stem": "case",
                "fingerprint_sha256": sha,
                "files": {k: {"path": f"C:/runs/case.{k}"} for k in ("pr1", "pr2", "pr3")},
            },
        )
        finish_run(database, run_id, "completed")
    monkeypatch.setenv("PROII_COM_DB_PATH", str(database))
    app = create_app()

    with TestClient(app) as client:
        response = client.post(
            "/api/compare",
            json={"baseline_run_id": "base", "candidate_run_id": "other"},
        )

    assert response.status_code == 400
    assert "different simulations" in response.json()["detail"]
