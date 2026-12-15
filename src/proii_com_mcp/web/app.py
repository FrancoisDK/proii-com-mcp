"""FastAPI application: MCP endpoint plus the browser UI.

The MCP server is mounted at ``/mcp`` so external MCP clients can connect over
streamable HTTP. The UI's own REST endpoints under ``/api`` are thin wrappers
that call the MCP tools through :mod:`proii_com_mcp.web.bridge`, so the browser
exercises the same tool surface as any other MCP client.
"""

from __future__ import annotations

import os
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

import httpx
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from httpx import ASGITransport
from pydantic import BaseModel, Field

from ..database import default_database_path, query_database
from ..design import design_status
from ..jobs import ensure_com_environment
from ..logging_setup import configure_logging
from ..query_builder import QuerySpecError, catalog, compile_query
from ..reports import reports_directory
from ..server import build_server
from . import bridge

STATIC_DIR = Path(__file__).resolve().parent / "static"

# FastMCP's streamable-HTTP app routes its endpoint at ``settings.streamable_http_path``
# ("/mcp" by default). Mounting that app under "/mcp" would expose "/mcp/mcp", so
# the internal path is set to "/" and the app is mounted at "/mcp" instead.
MCP_PATH = "/mcp"


class InspectRequest(BaseModel):
    pr1_path: str
    probe_com: bool = False


class ExtractRequest(BaseModel):
    pr1_path: str
    categories: list[str] | None = None
    reuse_existing: bool = True


class QueryRequest(BaseModel):
    sql: str
    limit: int = Field(default=200, ge=1, le=1000)


class LookupRequest(BaseModel):
    pr1_path: str
    action: str
    class_name: str | None = None
    object_name: str | None = None
    properties: list[str] | None = None
    timeout_seconds: float = Field(default=60.0, gt=0, le=600)
    units: dict[str, str] | None = None


class ConvertRequest(BaseModel):
    value: float
    from_unit: str
    to_unit: str


class CompareRequest(BaseModel):
    baseline_run_id: str
    candidate_run_id: str
    category: str | None = None
    limit: int = Field(default=500, ge=1, le=5000)


class BuildQueryRequest(BaseModel):
    table: str
    fields: list[str] = Field(default_factory=list)
    filters: list[dict[str, Any]] = Field(default_factory=list)
    sort: list[dict[str, Any]] = Field(default_factory=list)
    group_by: list[str] = Field(default_factory=list)
    aggregate: dict[str, Any] | None = None
    limit: int = Field(default=100, ge=1, le=1000)


def _mcp_url() -> str:
    """Absolute URL of this process's own MCP endpoint.

    ``PROII_WEB_HOST`` is the *bind* address, which may be ``0.0.0.0`` or ``::``
    and is not routable as a client target. ``PROII_WEB_CLIENT_HOST`` overrides
    the address used to reach the server; it defaults to loopback.
    """
    bind_host = os.environ.get("PROII_WEB_HOST", "127.0.0.1")
    client_host = os.environ.get("PROII_WEB_CLIENT_HOST")
    if not client_host:
        client_host = "127.0.0.1" if bind_host in {"0.0.0.0", "::", ""} else bind_host
    port = os.environ.get("PROII_WEB_PORT", "8765")
    return f"http://{client_host}:{port}{MCP_PATH}"


def create_app() -> FastAPI:
    ensure_com_environment()

    # A fresh server per app: the session manager can only be started once per
    # FastMCP instance, so tests and repeated create_app() calls need their own.
    mcp = build_server()
    mcp.settings.streamable_http_path = "/"
    # The MCP transport rejects unknown Host headers. Allow the loopback names
    # plus whatever the app is bound to, so the UI's own bridge and local MCP
    # clients both work without disabling the check entirely.
    from mcp.server.transport_security import TransportSecuritySettings

    # "in-process" is the placeholder host the bridge uses with ASGITransport.
    allowed_hosts = ["127.0.0.1", "localhost", "::1", "testserver", "in-process"]
    bind_host = os.environ.get("PROII_WEB_HOST", "127.0.0.1")
    if bind_host and bind_host not in {"0.0.0.0", "::"}:
        allowed_hosts.append(bind_host)
    # Validation matches either an exact Host value or a "<host>:*" pattern, so
    # both forms are listed: TestClient sends a bare "testserver" with no port.
    hosts = list(dict.fromkeys(allowed_hosts))
    mcp.settings.transport_security = TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=hosts + [f"{host}:*" for host in hosts],
        allowed_origins=[f"http://{host}:*" for host in hosts],
    )
    mcp_app = mcp.streamable_http_app()

    # The bridge reaches the mounted MCP app through an ASGI transport rather
    # than a TCP socket. That keeps the UI working when the server is bound to a
    # port the process cannot dial (0.0.0.0, a container, or a test client) and
    # removes any dependency on the server having finished binding.
    # httpx still parses the URL even when the transport is in-process, so the
    # host is a placeholder; ASGITransport routes by path only.
    # The transport is given ``mcp_app`` directly, so the request path is the
    # sub-app's own root ("/"), not the "/mcp" mount point.
    bridge_client = bridge.McpBridge(
        "http://in-process/",
        http_client=httpx.AsyncClient(transport=ASGITransport(app=mcp_app)),
    )

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        # The streamable-HTTP session manager starts its task group in its own
        # lifespan. Mounting the app alone leaves it uninitialised, so every
        # request fails with "Task group is not initialized".
        async with mcp.session_manager.run():
            # Open and close in this task. anyio task groups must be exited by
            # the task that entered them, so a session opened lazily inside a
            # request handler could not be closed here. The in-process transport
            # makes an eager open safe: nothing waits on a bound TCP port.
            await bridge_client.open()
            try:
                yield
            finally:
                await bridge_client.close()

    app = FastAPI(
        title="PRO/II COM MCP",
        description="Browser UI and MCP endpoint for PRO/II simulation extraction.",
        version="0.1.0",
        lifespan=lifespan,
    )
    app.mount(MCP_PATH, mcp_app)
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
    # Reports are written by the build_report tool and opened from this mount.
    app.mount("/reports", StaticFiles(directory=reports_directory()), name="reports")

    @app.get("/")
    def index() -> FileResponse:
        return FileResponse(STATIC_DIR / "index.html")

    @app.get("/api/health")
    async def health() -> dict[str, Any]:
        return {
            "status": "ok",
            "mcp_endpoint": MCP_PATH,
            "database_path": str(default_database_path()),
        }

    @app.get("/api/tools")
    async def tools() -> dict[str, Any]:
        try:
            listed = await bridge_client.list_tools()
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error
        return {
            "tools": listed,
            "tool_count": len(listed),
            "design": design_status(),
        }

    @app.get("/api/resources")
    async def resources() -> dict[str, Any]:
        try:
            listed = await bridge_client.list_resources()
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error
        return {"resources": listed, "resource_count": len(listed)}

    @app.get("/api/resource")
    async def resource(uri: str) -> dict[str, Any]:
        try:
            return {"uri": uri, "content": await bridge_client.read_resource(uri)}
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error

    @app.get("/api/runs")
    async def runs(limit: int = 50) -> dict[str, Any]:
        try:
            return await bridge_client.call_tool("list_simulation_runs", {"limit": limit})
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error

    @app.post("/api/inspect")
    async def inspect(request: InspectRequest) -> dict[str, Any]:
        try:
            return await bridge_client.call_tool(
                "inspect_simulation",
                {"pr1_path": request.pr1_path, "probe_com": request.probe_com},
            )
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error

    @app.post("/api/extract")
    async def extract(request: ExtractRequest) -> dict[str, Any]:
        arguments: dict[str, Any] = {
            "pr1_path": request.pr1_path,
            "reuse_existing": request.reuse_existing,
        }
        if request.categories:
            arguments["categories"] = request.categories
        try:
            return await bridge_client.call_tool("start_extraction", arguments)
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error

    @app.get("/api/status/{run_id}")
    async def status(run_id: str) -> dict[str, Any]:
        try:
            return await bridge_client.call_tool(
                "get_extraction_status", {"run_id": run_id}
            )
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error

    @app.post("/api/cancel/{run_id}")
    async def cancel(run_id: str) -> dict[str, Any]:
        try:
            return await bridge_client.call_tool("cancel_extraction", {"run_id": run_id})
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error

    @app.post("/api/query")
    async def query(request: QueryRequest) -> dict[str, Any]:
        try:
            return await bridge_client.call_tool(
                "query_simulation_db",
                {"sql": request.sql, "limit": request.limit},
            )
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error

    @app.get("/api/builder/catalog")
    async def builder_catalog() -> dict[str, Any]:
        return catalog()

    @app.post("/api/builder/compile")
    async def builder_compile(request: BuildQueryRequest) -> dict[str, Any]:
        """Compile a builder spec to SQL without running it."""
        try:
            sql, params = compile_query(request.model_dump())
        except QuerySpecError as error:
            raise HTTPException(status_code=400, detail=str(error)) from error
        return {"sql": sql, "parameters": params}

    @app.post("/api/builder/run")
    async def builder_run(request: BuildQueryRequest) -> dict[str, Any]:
        """Compile and execute a builder spec, returning rows plus the SQL used."""
        try:
            sql, params = compile_query(request.model_dump())
        except QuerySpecError as error:
            raise HTTPException(status_code=400, detail=str(error)) from error

        database = default_database_path()
        try:
            # The compiled statement is already parameterised, but the read-only
            # query path only accepts literal SQL, so bind the values here.
            bound = sql
            for value in params:
                if isinstance(value, str):
                    literal = "'" + value.replace("'", "''") + "'"
                elif value is None:
                    literal = "NULL"
                else:
                    literal = str(value)
                bound = bound.replace("?", literal, 1)
            result = query_database(database, bound, limit=request.limit)
        except Exception as error:
            raise HTTPException(status_code=400, detail=str(error)) from error
        return {**result, "sql": bound}

    @app.delete("/api/runs/{run_id}")
    async def delete_run(run_id: str) -> dict[str, Any]:
        try:
            return await bridge_client.call_tool(
                "delete_simulation_run", {"run_id": run_id}
            )
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error

    @app.post("/api/lookup")
    async def lookup(payload: LookupRequest) -> JSONResponse:
        try:
            result = await bridge_client.call_tool(
                "get_object_properties",
                {
                    "pr1_path": payload.pr1_path,
                    "action": payload.action,
                    "class_name": payload.class_name,
                    "object_name": payload.object_name,
                    "properties": payload.properties,
                    "timeout_seconds": payload.timeout_seconds,
                    "units": payload.units,
                },
            )
        except Exception as error:
            raise HTTPException(status_code=400, detail=str(error)) from error
        return JSONResponse(result)

    @app.post("/api/convert")
    async def convert(payload: ConvertRequest) -> dict[str, Any]:
        from ..units import UnitError, convert

        try:
            value = convert(payload.value, payload.from_unit, payload.to_unit)
        except UnitError as error:
            raise HTTPException(status_code=400, detail=str(error)) from error
        return {"value": value, "from_unit": payload.from_unit, "to_unit": payload.to_unit}

    @app.post("/api/compare")
    async def compare(payload: CompareRequest) -> JSONResponse:
        try:
            result = await bridge_client.call_tool(
                "compare_simulation_runs",
                {
                    "baseline_run_id": payload.baseline_run_id,
                    "candidate_run_id": payload.candidate_run_id,
                    "category": payload.category,
                    "limit": payload.limit,
                },
            )
        except Exception as error:
            raise HTTPException(status_code=400, detail=str(error)) from error
        return JSONResponse(result)

    @app.post("/api/prune")
    async def prune(keep_failed: bool = False) -> dict[str, Any]:
        try:
            return await bridge_client.call_tool(
                "prune_simulation_runs", {"keep_failed": keep_failed}
            )
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error

    @app.get("/api/manuals")
    async def manuals(manual: str | None = None) -> dict[str, Any]:
        arguments = {"manual": manual} if manual else {}
        try:
            return await bridge_client.call_tool("list_manual_sections", arguments)
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error

    @app.get("/api/manuals/search")
    async def manual_search(query: str, manual: str | None = None, limit: int = 5) -> dict[str, Any]:
        arguments: dict[str, Any] = {"query": query, "limit": limit}
        if manual:
            arguments["manual"] = manual
        try:
            return await bridge_client.call_tool("search_manual", arguments)
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error

    @app.get("/api/manuals/{manual}/{section}")
    async def manual_section(manual: str, section: str) -> JSONResponse:
        try:
            content = await bridge_client.call_tool(
                "get_manual_section", {"manual": manual, "section": section}
            )
        except Exception as error:
            raise HTTPException(status_code=502, detail=str(error)) from error
        return JSONResponse({"manual": manual, "section": section, "content": content})

    return app


app = create_app()


def main() -> None:
    import uvicorn

    configure_logging()
    host = os.environ.get("PROII_WEB_HOST", "127.0.0.1")
    port = int(os.environ.get("PROII_WEB_PORT", "8765"))
    uvicorn.run(app, host=host, port=port, log_level="info")


if __name__ == "__main__":
    main()
