"""Optional bridge to the external UI/UX design MCP server.

The design server is a Node stdio process, so it cannot be mounted into this
Python server's HTTP transport. Instead its tools are proxied: each call opens a
short-lived stdio session, invokes one tool, and closes.

A fresh session per call is deliberate. ``stdio_client`` runs an anyio task
group, and FastMCP may dispatch tool handlers on different tasks; holding one
session open across calls risks "cancel scope exited in a different task"
errors. Node starts in a few hundred milliseconds, which is acceptable for
design lookups that are not on the extraction hot path.

The proxy is entirely optional. When Node or the design server is missing,
:func:`design_status` reports why and the proxied tools return that explanation
instead of failing the whole server.
"""

from __future__ import annotations

import asyncio
import json
import os
import shutil
from pathlib import Path
from typing import Any

DEFAULT_SCRIPT = Path(r"C:\code\tools\ui-ux-design-mcp\dist\index.js")
DEFAULT_PORTABLE_NODE = Path(r"C:\code\tools\node-v22.14.0-win-x64\node.exe")

#: Tools exposed by the design server that are worth proxying.
DESIGN_TOOLS = (
    "search_design_knowledge",
    "get_design_principles",
    "get_design_patterns",
    "get_design_tokens",
    "get_accessibility_checklist",
)

CALL_TIMEOUT_SECONDS = 30.0


def _script_path() -> Path:
    return Path(os.environ.get("PROII_DESIGN_MCP_SCRIPT") or DEFAULT_SCRIPT)


def _node_path() -> str | None:
    """Locate a Node executable: explicit override, PATH, then portable install."""
    override = os.environ.get("PROII_DESIGN_MCP_NODE")
    if override:
        return override if Path(override).is_file() else None
    found = shutil.which("node")
    if found:
        return found
    if DEFAULT_PORTABLE_NODE.is_file():
        return str(DEFAULT_PORTABLE_NODE)
    return None


def design_status() -> dict[str, Any]:
    """Report whether the design MCP can be reached, and why not if it cannot."""
    script = _script_path()
    node = _node_path()
    problems: list[str] = []
    if node is None:
        problems.append(
            "Node.js was not found. Set PROII_DESIGN_MCP_NODE to a node executable."
        )
    if not script.is_file():
        problems.append(
            f"Design MCP entrypoint not found at {script}. "
            "Set PROII_DESIGN_MCP_SCRIPT to its dist/index.js."
        )
    return {
        "available": not problems,
        "node": node,
        "script": str(script),
        "tools": list(DESIGN_TOOLS),
        "problems": problems,
    }


def _flatten(error: BaseException) -> str:
    """Turn a possibly-nested exception group into one readable message.

    ``stdio_client`` runs an anyio task group, so any error raised inside it is
    re-raised as an ``ExceptionGroup``. Reporting that wrapper verbatim hides the
    actual cause, which is usually a plain validation message from the design
    server.
    """
    # Duck-typed: BaseExceptionGroup only exists on 3.11+, and this package
    # still supports 3.10.
    inner_errors = getattr(error, "exceptions", None)
    if inner_errors:
        parts = [_flatten(inner) for inner in inner_errors]
        return "; ".join(part for part in parts if part) or str(error)
    return str(error) or type(error).__name__


def _decode(result: Any) -> Any:
    texts = [item.text for item in result.content if hasattr(item, "text")]
    if result.isError:
        raise RuntimeError("\n".join(texts) or "Design MCP tool call failed")
    if not texts:
        return None
    payload = "\n".join(texts)
    try:
        return json.loads(payload)
    except (TypeError, ValueError):
        return payload


async def call_design_tool(name: str, arguments: dict[str, Any] | None = None) -> Any:
    """Invoke one design MCP tool over a short-lived stdio session."""
    status = design_status()
    if not status["available"]:
        raise RuntimeError("Design MCP is unavailable: " + "; ".join(status["problems"]))

    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    params = StdioServerParameters(
        command=status["node"],
        args=[status["script"]],
        env={**os.environ},
    )

    async def run() -> Any:
        async with (
            stdio_client(params) as (read_stream, write_stream),
            ClientSession(read_stream, write_stream) as session,
        ):
            await session.initialize()
            return _decode(await session.call_tool(name, arguments or {}))

    return await asyncio.wait_for(run(), timeout=CALL_TIMEOUT_SECONDS)


async def list_design_tools() -> list[dict[str, Any]]:
    """List the design server's tools, or an empty list when it is unavailable."""
    status = design_status()
    if not status["available"]:
        return []

    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    params = StdioServerParameters(
        command=status["node"],
        args=[status["script"]],
        env={**os.environ},
    )

    async def run() -> list[dict[str, Any]]:
        async with (
            stdio_client(params) as (read_stream, write_stream),
            ClientSession(read_stream, write_stream) as session,
        ):
            await session.initialize()
            result = await session.list_tools()
            return [
                {
                    "name": tool.name,
                    "description": tool.description,
                    "input_schema": tool.inputSchema,
                }
                for tool in result.tools
            ]

    try:
        return await asyncio.wait_for(run(), timeout=CALL_TIMEOUT_SECONDS)
    except Exception:  # noqa: BLE001 - listing is a convenience, never fatal
        # An unreachable server is reported by design_status() instead.
        return []
