"""stdio MCP server exposing PRO/II extraction and SQLite tools."""

from __future__ import annotations

import json
from typing import Any

from mcp.server.fastmcp import FastMCP

from .compare import compare_runs
from .database import (
    default_database_path,
    delete_run,
    list_runs,
    prune_runs,
    query_database,
    schema_description,
    vacuum_database,
)
from .design import _flatten, call_design_tool, design_status
from .files import inspect_simulation_files, probe_case_readable
from .jobs import ensure_com_environment, job_manager
from .logging_setup import configure_logging
from .lookup import run_lookup
from .lumping import LumpingError, lump_stream_from_db
from .manuals import list_manual_sections as get_manual_sections
from .manuals import (
    read_manual_section,
    search_manual_sections,
)
from .reports import write_report
from .units import convert, units_in
from .units import families as unit_families


def build_server() -> FastMCP:
    """Create a FastMCP instance with every tool and resource registered.

    A fresh instance is needed per application: the streamable-HTTP session
    manager can only be started once per instance, so the web app cannot reuse
    the module-level server that stdio mode runs.
    """
    mcp = FastMCP("proii-com-mcp")
    _register(mcp)
    return mcp


def _register(mcp: FastMCP) -> None:
    @mcp.tool()
    def inspect_simulation(pr1_path: str, probe_com: bool = False) -> dict[str, Any]:
        """Check that a .pr1 file has same-folder, same-stem .pr2 and .pr3 companions.

        Set ``probe_com`` to also ask PRO/II whether it can actually open the case.
        File checks alone cannot detect a stale or mismatched triplet: a case whose
        ``.pr1`` and ``.pr2`` come from different saves has a complete, correctly
        sized file set yet still fails to open. The probe takes about a second and
        opens a throwaway copy, so the source files are never touched.
        """
        result = inspect_simulation_files(pr1_path)
        if probe_com and result["complete_triplet"]:
            probe = probe_case_readable(pr1_path)
            result["com_probe"] = probe
            # ``complete_triplet`` stays about the files: the triplet is copyable
            # even when PRO/II rejects the case. Readability is reported
            # separately so the two conditions stay independently testable.
            result["case_readable"] = probe["readable"]
            if probe["readable"] is False:
                result["errors"].append(
                    "PRO/II cannot open this case even though the file set is complete. "
                    "The .pr1 and its companions are probably from different saves; "
                    "re-save the case from PRO/II."
                )
        return result

    @mcp.tool()
    def start_extraction(
        pr1_path: str,
        categories: list[str] | None = None,
        database_path: str | None = None,
        reuse_existing: bool = True,
    ) -> dict[str, Any]:
        """Start an isolated COM extraction job and return its run ID immediately.

        ``categories`` defaults to every supported category. The ``components``
        category is always included even when a narrower set is requested,
        because component metadata (NBP, carbon number, databank) is required
        for stream lumping and composition analysis.

        When ``reuse_existing`` is true and an identical simulation (same SHA-256)
        was already extracted with the requested categories, the existing run is
        returned instead of storing a duplicate copy.
        """
        db_path = database_path or str(default_database_path())
        return job_manager.start(pr1_path, db_path, categories, reuse_existing)

    @mcp.tool()
    def get_extraction_status(run_id: str) -> dict[str, Any]:
        """Return progress, extracted categories, warnings, and current status."""
        state = job_manager.get(run_id)
        return {key: value for key, value in state.items() if key not in {"started_at"}}

    @mcp.tool()
    def cancel_extraction(run_id: str) -> dict[str, Any]:
        """Request cancellation; terminate the worker if a COM call remains hung."""
        return job_manager.cancel(run_id)

    @mcp.tool()
    def list_simulation_runs(
        limit: int = 50, database_path: str | None = None
    ) -> dict[str, Any]:
        """List recent persisted extraction runs and their object/warning counts.

        Returns ``{"runs": [...], "run_count": n}``. A bare list would be collapsed
        to its first element by the MCP result serializer, hiding every other run.
        """
        runs = list_runs(database_path or default_database_path(), limit)
        return {"runs": runs, "run_count": len(runs)}

    @mcp.tool()
    def query_simulation_db(
        sql: str, limit: int = 100, database_path: str | None = None
    ) -> dict[str, Any]:
        """Execute one bounded, read-only SELECT/WITH query against the SQLite database."""
        return query_database(database_path or default_database_path(), sql, limit)

    @mcp.tool()
    def lump_stream_composition(
        run_id: str,
        stream_name: str,
        lumps: list[dict[str, Any]] | None = None,
        preset: str | None = None,
        selection: str = "pseudos",
        phases: list[str] | None = None,
        bases: list[str] | None = None,
        database_path: str | None = None,
    ) -> dict[str, Any]:
        """Aggregate a stream's composition into named cuts (lumps).

        Provide either ``lumps`` or ``preset`` (or both; the preset is used
        first and the explicit lumps are appended).

        ``lumps`` is a list of ``{"name": ..., "nbp_c": [lower, upper]}`` for
        a normal boiling point range in degrees Celsius, or ``{"name": ...,
        "carbon": [lower, upper]}`` for a carbon-number range. Boundaries are
        inclusive.

        ``preset`` names a standard cut set: ``"refinery"`` (fuel gas, light
        and heavy naphtha, kerosene, diesel, vacuum gas oil, residue),
        ``"crude_assay"`` (light ends, naphtha, kerosene, diesel,
        atmospheric residue), or ``"light_ends"`` (fuel gas, light and heavy
        naphtha). Use this when asked for "typical naphtha, kerosene, diesel
        ranges" — the boundaries are resolved server-side.

        ``selection`` is ``"pseudos"`` (only assay pseudocomponents) or
        ``"all"`` (pseudos plus pure components). ``phases`` and ``bases``
        default to all phases (Total/Vapor/Liquid) and all bases
        (mol%/wt%/LV%). Returns the summed fraction of each lump per phase
        and basis, plus the components that fell into each lump.
        """
        try:
            return lump_stream_from_db(
                run_id,
                stream_name,
                lumps,
                preset=preset,
                selection=selection,
                phases=tuple(phases) if phases else None,
                bases=tuple(bases) if bases else None,
                database_path=database_path or default_database_path(),
            )
        except LumpingError as error:
            return {"error": str(error)}

    @mcp.tool()
    def delete_simulation_run(
        run_id: str, database_path: str | None = None
    ) -> dict[str, Any]:
        """Delete one extraction run and all of its objects, warnings, and compositions."""
        db_path = database_path or str(default_database_path())
        return {"run_id": run_id, "deleted": delete_run(db_path, run_id)}

    @mcp.tool()
    def get_object_properties(
        pr1_path: str,
        action: str,
        class_name: str | None = None,
        object_name: str | None = None,
        properties: list[str] | None = None,
        timeout_seconds: float = 60.0,
        units: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        """Read simulation data live from PRO/II through COM.

        Use ``action`` to choose what to do:

        - ``"classes"``: list every class with verified attributes and the
          number of objects of that class in this case.
        - ``"objects"``: list the names of every object of ``class_name``.
        - ``"properties"``: read ``properties`` of ``object_name`` in
          ``class_name``. Omit ``properties`` to read every verified attribute.
        - ``"stream"``: return everything about one stream in ``object_name``:
          its overall values, the properties of the total, vapor and liquid
          phases, and the composition of each phase broken down by component.
          Use this for a complete stream result; use ``"properties"`` to read
          only named values.

        Only attributes verified against a live PRO/II database are read, so a
        value is never guessed. ``properties`` may also name a derived
        property; ``mass_rate`` on a stream is molar rate times molecular
        weight, because PRO/II does not expose a stream mass rate directly.

        Each row carries ``value`` and ``unit`` in SI (kelvin, kilopascals,
        per second), which is the basis of raw database values, and
        ``display_value`` in the units this case shows in PRO/II. PRO/II does
        not report the name of that display unit, so rely on the SI value.

        Pass ``units`` to show values in other units. It maps the unit a value
        is in to the unit it should become, for example
        ``{"kg/s": "t/d", "m3/s": "m3/h", "K": "C"}``. Every matching value is
        converted. Call ``list_units`` to see every unit and family available.
        """
        return run_lookup(
            pr1_path,
            action,
            class_name=class_name,
            object_name=object_name,
            properties=properties,
            timeout_seconds=timeout_seconds,
            unit_map=units,
        )

    @mcp.tool()
    def list_units(family: str | None = None) -> dict[str, Any]:
        """List the units the server can convert between.

        With no argument, return every unit family and its units. Pass a
        ``family`` such as ``"mass_rate"`` to return only that family's units.
        Use ``convert_value`` to convert a number between two units of one
        family.
        """
        if family is None:
            return {"families": {name: units_in(name) for name in unit_families()}}
        return {"family": family, "units": units_in(family)}

    @mcp.tool()
    def convert_value(value: float, from_unit: str, to_unit: str) -> dict[str, Any]:
        """Convert a number between two units of the same quantity.

        Both units must measure the same thing; call ``list_units`` to see
        which units belong together. Returns the converted value and both
        units, so the result can be shown without looking them up again.
        """
        converted = convert(value, from_unit, to_unit)
        return {"value": converted, "from_unit": from_unit, "to_unit": to_unit}

    @mcp.tool()
    def build_report(
        title: str,
        tables: list[dict[str, Any]] | None = None,
        source: str | None = None,
        blocks: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        """Write results to a standalone HTML report instead of a table in chat.

        Use this whenever a result has more than a few rows, or the user wants
        to keep or share it. Prefer ``blocks``, which lets a report mix any of
        these in any order:

        - ``{"type": "heading", "text": ...}``: a heading. ``level`` is 2 to 4.
        - ``{"type": "paragraph", "text": ...}``: explanatory text.
        - ``{"type": "table", "title": ..., "rows": [...], "kind": ...}``: a
          table. ``kind`` is ``"lookup"`` for rows from
          ``get_object_properties``, ``"stream"`` for a complete stream result
          passed under ``"stream"``, or omitted for plain rows.
        - ``{"type": "key_values", "values": [{"label", "value", "unit"}]}``:
          a few important numbers shown prominently.
        - ``{"type": "section", "title": ..., "blocks": [...]}``: a titled
          group of the blocks above.

        Any titled table or section is collapsible. It starts open when short
        and collapsed when it holds a table longer than 12 rows; set
        ``"open": true`` or ``false`` to choose. Collapsing needs no script, so
        the file stays self-contained.

        ``tables`` is the older input and still works: a list of
        ``{"title", "rows", "kind"}`` rendered in order.

        Returns the file path and a ``url_path`` that opens the report when the
        web server is running. The file is self-contained, so it also opens
        straight from disk.
        """
        return write_report(title, tables, source=source, blocks=blocks)

    @mcp.tool()
    def compare_simulation_runs(
        baseline_run_id: str,
        candidate_run_id: str,
        category: str | None = None,
        limit: int = 500,
        database_path: str | None = None,
    ) -> dict[str, Any]:
        """Compare two extraction runs of the same simulation, leaf by leaf.

        Both runs must share a ``source_sha256``; comparing two different
        flowsheets is rejected. Returns added/removed objects and the attribute
        deltas sorted by largest relative change, so the first entries are the
        ones that moved most. Use ``category`` to restrict to one category.
        """
        return compare_runs(
            database_path or default_database_path(),
            baseline_run_id,
            candidate_run_id,
            limit=limit,
            category=category,
        )

    @mcp.tool()
    def prune_simulation_runs(
        keep_failed: bool = False, database_path: str | None = None
    ) -> dict[str, Any]:
        """Remove failed runs and superseded duplicates, then reclaim disk space."""
        db_path = database_path or str(default_database_path())
        removed = prune_runs(db_path, keep_failed)
        vacuum_database(db_path)
        return {"removed": removed, "vacuumed": True}

    @mcp.tool()
    def list_manual_sections(manual: str | None = None) -> dict[str, Any]:
        """List converted PDF manuals and their TOC-based Markdown sections."""
        return get_manual_sections(manual)

    @mcp.tool()
    def get_manual_section(manual: str, section: str) -> str:
        """Read one generated Markdown section by manual and section slug."""
        return read_manual_section(manual, section)

    @mcp.tool()
    def search_manual(
        query: str, manual: str | None = None, limit: int = 5
    ) -> dict[str, Any]:
        """Search converted manuals and return concise matching section excerpts."""
        return search_manual_sections(query, manual, limit)

    @mcp.tool()
    async def design_assistant(
        tool: str, arguments: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Call the external UI/UX design MCP server through this server.

        ``tool`` is one of ``search_design_knowledge``, ``get_design_principles``,
        ``get_design_patterns``, ``get_design_tokens`` or
        ``get_accessibility_checklist``. ``arguments`` is that tool's own argument
        object, passed through unchanged.

        The design server is a Node stdio process, so it is proxied rather than
        mounted. Use ``design_availability`` first if a call fails.
        """
        from .design import DESIGN_TOOLS

        if tool not in DESIGN_TOOLS:
            return {
                "error": f"Unknown design tool '{tool}'.",
                "available_tools": list(DESIGN_TOOLS),
            }
        try:
            return {"tool": tool, "result": await call_design_tool(tool, arguments)}
        except Exception as error:  # noqa: BLE001 - reported, never raised
            # Any design-server failure (bad arguments, missing Node, timeout)
            # must come back as data so the caller can see what went wrong.
            return {"tool": tool, "error": _flatten(error), "status": design_status()}

    @mcp.tool()
    def design_availability() -> dict[str, Any]:
        """Report whether the external UI/UX design MCP server can be reached."""
        return design_status()

    @mcp.resource("proii://database/schema")
    def database_schema_resource() -> str:
        """Return the SQLite database schema and read-only query policy."""
        return json.dumps(schema_description(), indent=2)

    @mcp.resource("proii://manuals")
    def manuals_manifest_resource() -> str:
        """Return the manual conversion manifest and section index."""
        return json.dumps(get_manual_sections(), indent=2, ensure_ascii=False)

    @mcp.resource("proii://manual/{manual}/{section}")
    def manual_section_resource(manual: str, section: str) -> str:
        """Return one section of the converted PRO/II manuals."""
        return read_manual_section(manual, section)


def main() -> None:
    ensure_com_environment()
    configure_logging()
    build_server().run(transport="stdio")


if __name__ == "__main__":
    main()
