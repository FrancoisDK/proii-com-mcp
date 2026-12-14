"""MCP client bridge used by the web UI.

The browser never talks to PRO/II directly. Every action goes through this
module, which opens a real MCP session against the server's streamable-HTTP
endpoint and calls the same tools an MCP client would call. That keeps the UI
and any external MCP client on exactly one code path.
"""

from __future__ import annotations

import json
from contextlib import asynccontextmanager
from typing import Any

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


class McpBridgeError(RuntimeError):
    """Raised when the MCP server returns an error result."""


def _decode(result: Any) -> Any:
    """Convert an MCP CallToolResult into plain Python data."""
    texts = [item.text for item in result.content if hasattr(item, "text")]
    if result.isError:
        raise McpBridgeError("\n".join(texts) or "MCP tool call failed")
    if not texts:
        return None
    payload = texts[0]
    try:
        return json.loads(payload)
    except (TypeError, ValueError):
        return payload


@asynccontextmanager
async def mcp_session(url: str):
    """Open one MCP session against the server's HTTP endpoint."""
    async with (
        streamablehttp_client(url) as (read_stream, write_stream, _),
        ClientSession(read_stream, write_stream) as session,
    ):
        await session.initialize()
        yield session


async def call_tool(url: str, name: str, arguments: dict[str, Any] | None = None) -> Any:
    """Call one MCP tool and return its decoded result."""
    async with mcp_session(url) as session:
        return _decode(await session.call_tool(name, arguments or {}))


async def list_tools(url: str) -> list[dict[str, Any]]:
    """List the tools the MCP server exposes, with their input schemas."""
    async with mcp_session(url) as session:
        result = await session.list_tools()
        return [
            {
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.inputSchema,
            }
            for tool in result.tools
        ]


async def list_resources(url: str) -> list[dict[str, Any]]:
    """List static MCP resources."""
    async with mcp_session(url) as session:
        result = await session.list_resources()
        return [
            {"uri": str(resource.uri), "name": resource.name, "description": resource.description}
            for resource in result.resources
        ]


async def read_resource(url: str, uri: str) -> str:
    """Read one MCP resource by URI."""
    async with mcp_session(url) as session:
        result = await session.read_resource(uri)
        return "\n".join(
            item.text for item in result.contents if hasattr(item, "text")
        )
