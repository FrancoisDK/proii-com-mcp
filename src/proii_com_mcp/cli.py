"""Command line for PRO/II COM MCP.

Each subcommand calls the same function its MCP tool calls, so the server and
the command line cannot disagree. Run ``proii --help`` for the list.
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from . import units
from .compare import compare_runs
from .database import default_database_path
from .lookup import run_lookup
from .lumping import lump_stream_from_db
from .reports import write_report


class CliError(Exception):
    """A failure that should be shown as a message, not a traceback."""


def parse_units(pairs: list[str] | None) -> dict[str, str] | None:
    """Turn ``["kPa=bar", "K=C"]`` into ``{"kPa": "bar", "K": "C"}``.

    This is the short form of the ``units`` argument the lookup tool takes.
    """
    if not pairs:
        return None
    unit_map: dict[str, str] = {}
    for pair in pairs:
        source, separator, target = pair.partition("=")
        if not separator or not source.strip() or not target.strip():
            raise CliError(f"--units expects FROM=TO, got {pair!r}. Example: kPa=bar")
        unit_map[source.strip()] = target.strip()
    return unit_map


def _emit(data: Any, as_json: bool) -> None:
    """Print a result as JSON, or as a compact table when JSON is not asked for."""
    if as_json:
        print(json.dumps(data, indent=2, default=str))
        return
    print(_plain(data))


def _plain(data: Any) -> str:
    """Render a result for a terminal without adding a table-drawing dependency."""
    if isinstance(data, dict):
        return "\n".join(f"{key}: {_plain(value)}" for key, value in data.items())
    if isinstance(data, list):
        return "\n".join(_plain(item) for item in data)
    return "" if data is None else str(data)


def _report_url(path: str) -> str:
    """Return the address a report is served at, if the web server is running."""
    return f"http://127.0.0.1:8765{path}"


def cmd_stream(args: argparse.Namespace) -> dict[str, Any]:
    """Read one stream, or every object of a class, from a case."""
    if args.action == "objects":
        result = run_lookup(args.pr1_path, "objects", class_name=args.class_name)
    else:
        result = run_lookup(
            args.pr1_path,
            "stream",
            object_name=args.stream,
            unit_map=parse_units(args.units),
            timeout_seconds=args.timeout,
        )
    if args.action == "stream" and args.report:
        stream = result["result"]
        return write_report(
            f"Stream {args.stream}",
            blocks=[
                {
                    "type": "table",
                    "title": f"{args.stream}: overall values",
                    "kind": "stream",
                    "stream": stream,
                    "open": True,
                }
            ],
        )
    return result


def cmd_compare(args: argparse.Namespace) -> dict[str, Any]:
    """Compare two extraction runs of the same simulation."""
    result = compare_runs(
        args.database or default_database_path(),
        args.baseline,
        args.candidate,
        limit=args.limit,
        category=args.category,
    )
    if args.report:
        return write_report(
            "Run comparison",
            tables=[
                {"title": "Summary", "rows": [result["summary"]]},
                {"title": "Attribute deltas", "rows": result["deltas"]},
            ],
        )
    return result


def _parse_lump_specs(specs: list[str]) -> list[dict[str, Any]]:
    """Turn ``["naphtha:30-120", "kerosene:120-200"]`` into lump dicts.

    Each spec is ``name:lower-upper`` where the bounds are an NBP range in
    degrees Celsius. Prefix the bounds with ``c`` for a carbon-number range,
    e.g. ``"light:c5-c8"``.
    """
    lumps: list[dict[str, Any]] = []
    for spec in specs:
        name, separator, bounds = spec.partition(":")
        if not separator or not name.strip() or not bounds.strip():
            raise CliError(
                f"--lump expects NAME:LOWER-UPPER, got {spec!r}. "
                "Example: naphtha:30-120 or light:c5-c8"
            )
        lower, dash, upper = bounds.partition("-")
        if not dash or not lower.strip() or not upper.strip():
            raise CliError(
                f"--lump bounds must be LOWER-UPPER, got {bounds!r} in {spec!r}"
            )
        try:
            if lower.strip().lower().startswith("c") and upper.strip().lower().startswith("c"):
                lumps.append(
                    {
                        "name": name.strip(),
                        "carbon": [float(lower.strip()[1:]), float(upper.strip()[1:])],
                    }
                )
            else:
                lumps.append(
                    {
                        "name": name.strip(),
                        "nbp_c": [float(lower.strip()), float(upper.strip())],
                    }
                )
        except ValueError as error:
            raise CliError(f"Could not parse bounds in {spec!r}: {error}") from error
    return lumps


def cmd_lump(args: argparse.Namespace) -> dict[str, Any]:
    """Aggregate a stream's composition into named cuts."""
    lumps = _parse_lump_specs(args.lump) if args.lump else None
    return lump_stream_from_db(
        args.run_id,
        args.stream,
        lumps,
        preset=args.preset,
        selection=args.selection,
        phases=tuple(args.phase) if args.phase else None,
        bases=tuple(args.basis) if args.basis else None,
        database_path=args.database or default_database_path(),
    )


def cmd_units(args: argparse.Namespace) -> dict[str, Any]:
    """List unit families, or the units in one family."""
    if args.family:
        return {"family": args.family, "units": units.units_in(args.family)}
    return {"families": {name: units.units_in(name) for name in units.families()}}


def _print_units(data: dict[str, Any]) -> None:
    """Print units one per line, which a terminal reads better than a nested list."""
    if "family" in data:
        print(f"{data['family']}:")
        for unit in data["units"]:
            base = " (SI base)" if unit["si_base"] else ""
            print(f"  {unit['symbol']:<10} {unit['name']}{base}")
    else:
        for family, members in data["families"].items():
            print(f"{family}: " + ", ".join(unit["symbol"] for unit in members))


def cmd_convert(args: argparse.Namespace) -> dict[str, Any]:
    """Convert a number between two units of the same quantity."""
    return {
        "value": units.convert(args.value, args.from_unit, args.to_unit),
        "from_unit": args.from_unit,
        "to_unit": args.to_unit,
    }


def cmd_doctor(args: argparse.Namespace) -> dict[str, Any]:
    """Check the environment the server depends on."""
    from .doctor import check

    return check()


def _print_doctor(data: dict[str, Any]) -> None:
    """Print one line per check, worst status last so it is not scrolled away."""
    markers = {"ok": "ok   ", "warning": "WARN ", "error": "ERROR"}
    for check in data["checks"]:
        print(f"{markers[check['status']]} {check['check']:<20} {check['message']}")
    print(f"overall: {data['status']}")


def cmd_serve(args: argparse.Namespace) -> dict[str, Any]:
    """Start the web and MCP server."""
    from .serve import run

    return run(args)


def cmd_completion(args: argparse.Namespace) -> dict[str, Any]:
    """Print completion candidates for the word being typed."""
    from .completion import complete

    return complete(args)


def cmd_completion_script(args: argparse.Namespace) -> None:
    """Print the completion script for a shell."""
    from .completion import script

    print(script(args.shell))


def build_parser() -> argparse.ArgumentParser:
    """Return the command line parser."""
    parser = argparse.ArgumentParser(
        prog="proii",
        description="Work with PRO/II simulations from the command line.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="print every result as JSON, for piping into another program",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    stream = sub.add_parser("stream", help="read a stream from a case")
    stream.add_argument("pr1_path", help="path to the .pr1 case")
    stream.add_argument("stream", help="name of the stream, such as R1IN")
    stream.add_argument(
        "--units",
        action="append",
        metavar="FROM=TO",
        help="convert values, for example kPa=bar or K=C. Repeatable.",
    )
    stream.add_argument("--timeout", type=float, default=60.0, help="seconds to wait for PRO/II")
    stream.add_argument("--report", action="store_true", help="write an HTML report")
    stream.set_defaults(func=cmd_stream, action="stream")

    objects = sub.add_parser("objects", help="list the objects of a class in a case")
    objects.add_argument("pr1_path", help="path to the .pr1 case")
    objects.add_argument("class_name", help="class such as Stream or Column")
    objects.set_defaults(func=cmd_stream, action="objects")

    compare = sub.add_parser("compare", help="compare two extraction runs")
    compare.add_argument("baseline", help="run ID of the baseline")
    compare.add_argument("candidate", help="run ID of the candidate")
    compare.add_argument("--category", help="restrict to one category")
    compare.add_argument("--limit", type=int, default=500, help="most changed attributes to return")
    compare.add_argument("--database", help="path to the SQLite database")
    compare.add_argument("--report", action="store_true", help="write an HTML report")
    compare.set_defaults(func=cmd_compare)

    lump = sub.add_parser(
        "lump",
        help="aggregate a stream's composition into named cuts by NBP or carbon number",
    )
    lump.add_argument("run_id", help="run ID of the extraction")
    lump.add_argument("stream", help="name of the stream, such as BGNF")
    lump.add_argument(
        "--lump",
        action="append",
        metavar="NAME:LOWER-UPPER",
        help="a cut, e.g. naphtha:30-120 (NBP in C) or light:c5-c8 (carbon). Repeatable.",
    )
    lump.add_argument(
        "--preset",
        choices=["refinery", "crude_assay", "light_ends"],
        help="use a standard cut set (naphtha/kerosene/diesel ranges)",
    )
    lump.add_argument(
        "--selection",
        choices=["pseudos", "all"],
        default="pseudos",
        help="pseudos only, or pseudos plus pure components",
    )
    lump.add_argument(
        "--phase",
        action="append",
        choices=["Total Composition", "Vapor Composition", "Liquid Composition"],
        help="phase to lump; repeatable, defaults to all",
    )
    lump.add_argument(
        "--basis",
        action="append",
        choices=["mol%", "wt%", "LV%"],
        help="basis to lump; repeatable, defaults to all",
    )
    lump.add_argument("--database", help="path to the SQLite database")
    lump.set_defaults(func=cmd_lump)

    units_cmd = sub.add_parser("units", help="list unit families and their units")
    units_cmd.add_argument("family", nargs="?", help="show only this family, such as mass_rate")
    units_cmd.set_defaults(func=cmd_units)

    convert = sub.add_parser("convert", help="convert a number between two units")
    convert.add_argument("value", type=float, help="the number to convert")
    convert.add_argument("from_unit", help="unit the number is in")
    convert.add_argument("to_unit", help="unit to convert it to")
    convert.set_defaults(func=cmd_convert)

    doctor = sub.add_parser("doctor", help="check the environment the server depends on")
    doctor.set_defaults(func=cmd_doctor)

    serve = sub.add_parser("serve", help="start the web and MCP server")
    serve.add_argument("--host", default="127.0.0.1", help="address to listen on")
    serve.add_argument("--port", type=int, default=8765, help="port to listen on")
    serve.add_argument("--detach", action="store_true", help="run in the background")
    serve.add_argument("--reload", action="store_true", help="restart when the package changes")
    serve.set_defaults(func=cmd_serve)

    completion = sub.add_parser("completion", help=argparse.SUPPRESS)
    completion.add_argument("command", help="the subcommand being completed")
    completion.add_argument("previous", help="the word before the one being typed")
    completion.add_argument("word", help="the word being typed")
    completion.set_defaults(func=cmd_completion)

    script_cmd = sub.add_parser("completion-script", help="print a shell completion script")
    script_cmd.add_argument("shell", choices=["bash", "powershell"])
    script_cmd.set_defaults(func=cmd_completion_script)

    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the command line. Returns the process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = args.func(args)
    except CliError as error:
        print(f"proii: {error}", file=sys.stderr)
        return 2
    except Exception as error:  # noqa: BLE001 - a CLI shows the message, not a traceback
        print(f"proii: {type(error).__name__}: {error}", file=sys.stderr)
        return 1
    if result is not None:
        if args.command == "units" and not args.json:
            _print_units(result)
        elif args.command == "doctor" and not args.json:
            _print_doctor(result)
        else:
            _emit(result, args.json)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
