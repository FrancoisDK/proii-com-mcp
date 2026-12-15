"""Verify manual attribute candidates against a live PRO/II database.

The manual lists every COM attribute, but PDF conversion left some names
split, merged or mislabelled, and the manual itself documents attributes that
a given PRO/II version may not implement. Nothing is trusted until it has
been read successfully from a real object.

This module is a build-time tool: it opens a case, tries every candidate, and
writes the survivors to :mod:`proii_com_mcp.catalog`. It is not imported by
the server at run time.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections.abc import Callable
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .manual_catalog import AttributeCandidate, load_candidates

#: A candidate must be a plausible COM identifier to be worth a live call.
IDENTIFIER = re.compile(r"[A-Za-z][A-Za-z0-9_]*")

#: Classes that are not unit operations or streams but share their object
#: names, so an attribute can be verified against the same object name.
_SHARED_NAME_CLASSES = {
    "StreamIn": "Stream",
    "StreamAsIn": "Stream",
    "SrBulkProp": "Stream",
    "SrDecProp": "Stream",
    "SrRefProp": "Stream",
    "SrExtraProp": "Stream",
    "SrTempOut": "Stream",
    "ColumnIn": "Column",
    "TrayProp": "Column",
    "TraySizRat": "Column",
    "HxRigIn": "Hx",
    "CompIn": "CompCalc",
    "CompSPGenIn": "CompSPGen",
    "CompSPUsrIn": "CompSPUsr",
}

#: Tables in the manual that are not attribute tables. Their rows parse as
#: candidates but describe unit codes, a contents list or version strings.
NON_ATTRIBUTE_CLASSES = {"Codes", "Matter", "Object", "Reactor"}

#: Manual class names that the COM server knows under a different name.
_CLASS_ALIASES = {
    "Component": "CompCalc",
    "HX": "Hx",
    "Plug": "PFR",
    "Data": "DatabaseData",
    "Reactor": "ConReactor",
    "StrmSPGenIn": "StreamAsIn",
    "StrmSPUsrIn": "StreamAsIn",
}


def _is_blank(value: Any) -> bool:
    """Return whether a value carries no information."""
    if value is None:
        return True
    if isinstance(value, float) and math.isnan(value):
        return True
    return bool(
        (isinstance(value, str) and not value.strip())
        or (isinstance(value, (list, tuple)) and not value)
    )


#: How many objects of each class to test an attribute against. Three was too
#: few: an attribute that is blank on the first few objects of a class, such
#: as a molecular weight on an empty stream, was wrongly rejected.
SAMPLE_SIZE = 12


def _sample_names(database: Any, class_name: str, limit: int = SAMPLE_SIZE) -> list[str]:
    """Return up to ``limit`` real object names for a class, spread across the class.

    The first objects of a class are often the empty or degenerate ones, so the
    sample is taken at even intervals rather than from the start only.
    """
    try:
        count = int(database.GetObjectCount(class_name))
    except Exception:  # noqa: BLE001 - unknown class, so it has no objects
        return []
    if count <= 0:
        return []
    step = max(1, count // limit)
    names = []
    for index in range(0, count, step):
        if len(names) >= limit:
            break
        try:
            name = database.GetObjectNames(class_name, index)
        except Exception:  # noqa: BLE001, S112 - unreadable name, skip it
            continue
        if name:
            names.append(str(name))
    return names


def verify_candidates(
    database: Any,
    candidates: list[AttributeCandidate],
    log: Callable[[str], None] | None = None,
) -> dict[str, Any]:
    """Try every candidate against a real object and report what worked.

    An attribute is verified when at least one object of its class returns a
    non-blank value for it. A class with no objects in the case cannot be
    verified and is reported as untested rather than rejected.
    """
    say = log or (lambda _message: None)
    # Two manual spellings of one COM class must be merged before testing, or
    # the same attributes are verified twice and appear twice in the catalog.
    merged: dict[str, dict[str, AttributeCandidate]] = {}
    for candidate in candidates:
        if candidate.class_name in NON_ATTRIBUTE_CLASSES:
            continue
        com_class = _CLASS_ALIASES.get(candidate.class_name, candidate.class_name)
        merged.setdefault(com_class, {}).setdefault(candidate.attribute, candidate)
    by_class = {name: list(rows.values()) for name, rows in merged.items()}
    verified: list[dict[str, Any]] = []
    rejected: dict[str, list[str]] = {}
    untested_classes: list[str] = []
    class_report: dict[str, dict[str, Any]] = {}

    for com_class, rows in sorted(by_class.items()):
        manual_class = com_class
        names = _sample_names(database, com_class)
        if not names:
            # Some classes share object names with another class; try that one.
            host = _SHARED_NAME_CLASSES.get(manual_class)
            if host:
                names = _sample_names(database, host)
        if not names:
            untested_classes.append(manual_class)
            class_report[manual_class] = {"tested": 0, "verified": 0, "objects": 0}
            continue

        objects = []
        for name in names:
            try:
                obj = database.ActivateObject(com_class, name)
            except Exception:  # noqa: BLE001 - object not activatable
                obj = None
            if obj is not None:
                objects.append(obj)
        if not objects:
            untested_classes.append(manual_class)
            class_report[manual_class] = {"tested": 0, "verified": 0, "objects": 0}
            continue

        kept = failed = 0
        for row in rows:
            if not IDENTIFIER.fullmatch(row.attribute):
                rejected.setdefault(manual_class, []).append(row.attribute)
                failed += 1
                continue
            value = None
            ok = False
            for obj in objects:
                try:
                    value = obj.GetAttribute(row.attribute)
                except Exception:  # noqa: BLE001, S112 - unreadable attribute
                    continue
                if not _is_blank(value):
                    ok = True
                    break
            if ok:
                kept += 1
                verified.append({**asdict(row), "com_class": com_class, "sample": value})
            else:
                failed += 1
                rejected.setdefault(manual_class, []).append(row.attribute)
        class_report[manual_class] = {
            "com_class": com_class,
            "objects": len(objects),
            "tested": len(rows),
            "verified": kept,
            "rejected": failed,
        }
        say(f"{manual_class:<16} objects={len(objects):<4} tested={len(rows):<4} verified={kept:<4} rejected={failed}")

    return {
        "verified": verified,
        "rejected": rejected,
        "untested_classes": untested_classes,
        "classes": class_report,
    }


def _open_database(pr1_path: str) -> tuple[Any, Any]:
    from .jobs import ensure_com_environment
    from .legacy_extractors import ensure_examples_path

    ensure_com_environment()
    ensure_examples_path()
    import importlib

    p2com = importlib.import_module("P2com")
    return p2com.instantiate_P2DB(pr1_path)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pr1_path", help="Path to a .pr1 case to verify against")
    parser.add_argument("--out", required=True, help="JSON file to write")
    args = parser.parse_args()

    candidates = [c for c in load_candidates()]
    database, server = _open_database(args.pr1_path)
    try:
        result = verify_candidates(database, candidates, log=lambda m: print(m, file=sys.stderr))
    finally:
        try:
            database = None
            import importlib

            importlib.import_module("P2com").cleanup_P2DB(None, server)
        except Exception:  # noqa: BLE001, S110 - best-effort COM cleanup
            pass

    Path(args.out).write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")
    print(
        f"verified={len(result['verified'])} "
        f"untested_classes={len(result['untested_classes'])} -> {args.out}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
