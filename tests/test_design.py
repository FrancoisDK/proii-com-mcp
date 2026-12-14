"""Tests for the optional UI/UX design MCP proxy."""

from __future__ import annotations

import asyncio

import pytest

from proii_com_mcp import design


def test_design_status_reports_missing_node(monkeypatch):
    monkeypatch.setenv("PROII_DESIGN_MCP_NODE", r"C:\nope\node.exe")
    status = design.design_status()

    assert status["available"] is False
    assert any("Node.js" in problem for problem in status["problems"])


def test_design_status_reports_missing_script(monkeypatch, tmp_path):
    monkeypatch.setenv("PROII_DESIGN_MCP_SCRIPT", str(tmp_path / "missing.js"))
    status = design.design_status()

    assert status["available"] is False
    assert any("entrypoint not found" in problem for problem in status["problems"])


def test_design_status_lists_the_proxied_tools():
    status = design.design_status()

    assert status["tools"] == list(design.DESIGN_TOOLS)
    assert "get_accessibility_checklist" in status["tools"]


def test_call_design_tool_fails_clearly_when_unavailable(monkeypatch):
    monkeypatch.setenv("PROII_DESIGN_MCP_NODE", r"C:\nope\node.exe")

    with pytest.raises(RuntimeError, match="Design MCP is unavailable"):
        asyncio.run(design.call_design_tool("get_design_tokens", {}))


def test_list_design_tools_returns_empty_when_unavailable(monkeypatch):
    monkeypatch.setenv("PROII_DESIGN_MCP_NODE", r"C:\nope\node.exe")

    assert asyncio.run(design.list_design_tools()) == []


def test_flatten_unwraps_nested_exception_groups():
    """stdio_client wraps every failure in a task group; the cause must survive."""

    class Group(Exception):
        def __init__(self, *inner):
            super().__init__("unhandled errors in a TaskGroup")
            self.exceptions = inner

    nested = Group(Group(ValueError("invalid_enum_value: received 'colors'")))

    assert design._flatten(nested) == "invalid_enum_value: received 'colors'"


def test_flatten_falls_back_to_the_type_name_for_empty_messages():
    assert design._flatten(ValueError()) == "ValueError"
