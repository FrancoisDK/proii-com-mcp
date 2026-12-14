"""MCP client bridge used by the web UI.

The browser never talks to PRO/II directly. Every action goes through this
module, which opens a real MCP session against the server's streamable-HTTP
endpoint and calls the same tools an MCP client would call. That keeps the UI
and any external MCP client on exactly one code path.
"""

from __future__ import annotations

import asyncio
import json
from contextlib import asynccontextmanager
from typing import Any

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


class McpBridgeError(RuntimeError):
    """Raised when the MCP server returns an error result."""


def _decode(result: Any) -> Any:
    """Convert an MCP CallToolResult into plain Python data.

    Multiple content items are joined rather than truncated to the first, which
    matches how :func:`read_resource` treats them.
    """
    texts = [item.text for item in result.content if hasattr(item, "text")]
    if result.isError:
        raise McpBridgeError("\n".join(texts) or "MCP tool call failed")
    if not texts:
        return None
    payload = "\n".join(texts)
    try:
        return json.loads(payload)
    except (TypeError, ValueError):
        return payload


class McpBridge:
    """Holds one MCP session and serialises calls through it.

    ``ClientSession`` is not safe for concurrent requests, so calls are guarded
    by a lock. The session is opened once and reused until :meth:`close`.
    """

    def __init__(self, url: str, http_client: Any = None) -> None:
        self._url = url
        # When supplied, requests go through this client instead of the network.
        # The web app passes an ASGI-transport client so it can reach its own
        # MCP endpoint in-process, without depending on a bound TCP port.
        self._http_client = http_client
        self._lock = asyncio.Lock()
        self._stack: Any = None
        self._session: ClientSession | None = None

    async def open(self) -> None:
        """Open the shared session. Safe to call more than once."""
        if self._session is not None:
            return
        stack = self._connect()
        self._session = await stack.__aenter__()
        self._stack = stack

    async def close(self) -> None:
        """Close the shared session, if open."""
        if self._stack is not None:
            try:
                await self._stack.__aexit__(None, None, None)
            finally:
                self._stack = None
                self._session = None

    @asynccontextmanager
    async def _connect(self):
        options: dict[str, Any] = {}
        if self._http_client is not None:
            options["http_client"] = self._http_client
        async with (
            streamable_http_client(self._url, **options) as (read_stream, write_stream, _),
            ClientSession(read_stream, write_stream) as session,
        ):
            await session.initialize()
            yield session

    async def _call(self, operation):
        """Run ``operation(session)`` under the lock, reconnecting if needed."""
        async with self._lock:
            if self._session is None:
                await self.open()
            try:
                return await operation(self._session)
            except Exception:
                # A dropped session would otherwise poison every later request.
                await self.close()
                raise

    async def call_tool(self, name: str, arguments: dict[str, Any] | None = None) -> Any:
        return _decode(
            await self._call(lambda session: session.call_tool(name, arguments or {}))
        )

    async def list_tools(self) -> list[dict[str, Any]]:
        result = await self._call(lambda session: session.list_tools())
        return [
            {
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.inputSchema,
            }
            for tool in result.tools
        ]

    async def list_resources(self) -> list[dict[str, Any]]:
        result = await self._call(lambda session: session.list_resources())
        return [
            {
                "uri": str(resource.uri),
                "name": resource.name,
                "description": resource.description,
            }
            for resource in result.resources
        ]

    async def read_resource(self, uri: str) -> str:
        result = await self._call(lambda session: session.read_resource(uri))
        return "\n".join(item.text for item in result.contents if hasattr(item, "text"))


@asynccontextmanager
async def mcp_session(url: str):
    """Open one MCP session against the server's HTTP endpoint."""
    async with (
        streamable_http_client(url) as (read_stream, write_stream, _),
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
