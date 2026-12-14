"""Compare two extraction runs of the same simulation.

This is the regression check for the "edit the .inp, re-run, see what moved"
loop. Two runs of the same source are flattened to leaf paths and compared
leaf-to-leaf, so a change anywhere in a nested payload is reported with the
path that reached it.

Only runs with the same ``source_sha256`` are compared. Comparing two
different flowsheets produces thousands of meaningless deltas, so that case is
rejected with an explanation rather than reported as a diff.
"""

from __future__ import annotations

import json
import math
import sqlite3
from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

#: Relative tolerance for numeric comparison. PRO/II reports doubles that can
#: differ in the last bits between otherwise identical runs.
REL_TOLERANCE = 1e-9
#: Absolute floor, so values near zero are not judged by relative error alone.
ABS_TOLERANCE = 1e-12
#: Maximum number of deltas returned. The UI pages through them; the MCP tool
#: returns a count so a caller knows when the list is truncated.
DEFAULT_LIMIT = 500


def _flatten(value: Any, prefix: str, out: dict[str, Any]) -> None:
    """Flatten a nested payload to ``{path: leaf}`` for scalar leaves.

    Lists are indexed by position. An empty list or dict is kept as a leaf so
    that ``[]`` and ``{}`` are still distinguishable from a missing key.
    """
    if isinstance(value, dict):
        if not value:
            out[prefix] = value
            return
        for key, item in value.items():
            _flatten(item, f"{prefix}/{key}" if prefix else str(key), out)
        return
    if isinstance(value, list):
        if not value:
            out[prefix] = value
            return
        for index, item in enumerate(value):
            _flatten(item, f"{prefix}[{index}]", out)
        return
    out[prefix] = value


def _numbers_close(left: Any, right: Any) -> bool:
    """Return whether two numbers are equal within tolerance."""
    if math.isnan(left) and math.isnan(right):
        return True
    if math.isinf(left) or math.isinf(right):
        return left == right
    return math.isclose(left, right, rel_tol=REL_TOLERANCE, abs_tol=ABS_TOLERANCE)


def _values_equal(left: Any, right: Any) -> bool:
    """Compare two leaves, treating ints and floats as one numeric type."""
    if isinstance(left, bool) or isinstance(right, bool):
        return left is right
    if isinstance(left, (int, float)) and isinstance(right, (int, float)):
        return _numbers_close(left, right)
    return left == right


def _delta(left: Any, right: Any) -> dict[str, Any]:
    """Describe one changed leaf."""
    both_numeric = (
        not isinstance(left, bool)
        and not isinstance(right, bool)
        and isinstance(left, (int, float))
        and isinstance(right, (int, float))
    )
    change: dict[str, Any] = {"before": left, "after": right}
    if both_numeric:
        difference = right - left
        change["difference"] = difference
        if left != 0:
            change["percent"] = difference / abs(left) * 100
    return change


@contextmanager
def _read_only(path: str | Path) -> Generator[sqlite3.Connection, None, None]:
    db_path = Path(path).expanduser().resolve()
    if not db_path.is_file():
        raise FileNotFoundError(f"Simulation database does not exist: {db_path}")
    connection = sqlite3.connect(f"{db_path.as_uri()}?mode=ro", uri=True)
    try:
        yield connection
    finally:
        connection.close()


def _load_run(connection: sqlite3.Connection, run_id: str) -> dict[str, Any]:
    """Load one run's metadata and every flattened object."""
    row = connection.execute(
        """
        SELECT run_id, source_stem, source_sha256, status, started_at, completed_at
        FROM simulation_runs WHERE run_id = ?
        """,
        (run_id,),
    ).fetchone()
    if row is None:
        raise ValueError(f"Unknown run: {run_id}")
    objects: dict[tuple[str, str], dict[str, Any]] = {}
    for category, object_name, payload_json in connection.execute(
        "SELECT category, object_name, payload_json FROM extracted_objects WHERE run_id = ?",
        (run_id,),
    ):
        flat: dict[str, Any] = {}
        try:
            _flatten(json.loads(payload_json), "", flat)
        except ValueError:
            flat = {"<unparseable>": payload_json}
        objects[(category, object_name)] = flat
    return {
        "run_id": row[0],
        "source_stem": row[1],
        "source_sha256": row[2],
        "status": row[3],
        "started_at": row[4],
        "completed_at": row[5],
        "objects": objects,
    }


def compare_runs(
    path: str | Path,
    baseline_run_id: str,
    candidate_run_id: str,
    limit: int = DEFAULT_LIMIT,
    category: str | None = None,
) -> dict[str, Any]:
    """Compare a candidate run against a baseline run of the same source.

    Returns a summary (object counts, change counts), the lists of added and
    removed objects, and up to ``limit`` attribute deltas sorted by absolute
    relative change so the largest movements appear first.
    """
    with _read_only(path) as connection:
        baseline = _load_run(connection, baseline_run_id)
        candidate = _load_run(connection, candidate_run_id)

    if baseline["source_sha256"] != candidate["source_sha256"]:
        raise ValueError(
            "Runs come from different simulations and cannot be compared. "
            f"Baseline {baseline_run_id[:8]} is '{baseline['source_stem']}' and "
            f"candidate {candidate_run_id[:8]} is '{candidate['source_stem']}'."
        )

    if category is not None:
        baseline_objects = {k: v for k, v in baseline["objects"].items() if k[0] == category}
        candidate_objects = {k: v for k, v in candidate["objects"].items() if k[0] == category}
    else:
        baseline_objects = baseline["objects"]
        candidate_objects = candidate["objects"]

    added = sorted(k for k in candidate_objects if k not in baseline_objects)
    removed = sorted(k for k in baseline_objects if k not in candidate_objects)

    deltas: list[dict[str, Any]] = []
    unchanged = 0
    for key in sorted(set(baseline_objects) & set(candidate_objects)):
        before_flat = baseline_objects[key]
        after_flat = candidate_objects[key]
        for leaf in sorted(set(before_flat) | set(after_flat)):
            if leaf not in before_flat:
                deltas.append(_entry(key, leaf, "added", {"after": after_flat[leaf]}))
            elif leaf not in after_flat:
                deltas.append(_entry(key, leaf, "removed", {"before": before_flat[leaf]}))
            elif _values_equal(before_flat[leaf], after_flat[leaf]):
                unchanged += 1
            else:
                deltas.append(
                    _entry(key, leaf, "changed", _delta(before_flat[leaf], after_flat[leaf]))
                )

    deltas.sort(key=_sort_key, reverse=True)

    return {
        "baseline": _public_run(baseline),
        "candidate": _public_run(candidate),
        "category_filter": category,
        "summary": {
            "baseline_objects": len(baseline_objects),
            "candidate_objects": len(candidate_objects),
            "added_objects": len(added),
            "removed_objects": len(removed),
            "changed_attributes": sum(1 for d in deltas if d["kind"] == "changed"),
            "added_attributes": sum(1 for d in deltas if d["kind"] == "added"),
            "removed_attributes": sum(1 for d in deltas if d["kind"] == "removed"),
            "unchanged_attributes": unchanged,
            "delta_count": len(deltas),
            "truncated": len(deltas) > limit,
        },
        "added_objects": [_object_label(k) for k in added],
        "removed_objects": [_object_label(k) for k in removed],
        "deltas": deltas[:limit],
    }


def _entry(
    key: tuple[str, str], leaf: str, kind: str, change: dict[str, Any]
) -> dict[str, Any]:
    return {
        "category": key[0],
        "object": key[1],
        "attribute": leaf,
        "kind": kind,
        **change,
    }


def _sort_key(delta: dict[str, Any]) -> float:
    """Order by magnitude of relative change; non-numeric changes sort last."""
    percent = delta.get("percent")
    if percent is None:
        return -1.0
    return abs(percent)


def _object_label(key: tuple[str, str]) -> dict[str, str]:
    return {"category": key[0], "object": key[1]}


def _public_run(run: dict[str, Any]) -> dict[str, Any]:
    return {k: run[k] for k in ("run_id", "source_stem", "source_sha256", "status", "started_at")}
