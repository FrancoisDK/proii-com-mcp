"""Lump stream composition components into cuts by NBP or carbon number.

The visual query builder and the raw SQL path expose per-component
compositions, but process engineers usually think in cuts: naphtha, kerosene,
diesel, and so on. This module aggregates the per-component mole or mass
fractions of a stream into named lumps whose boundaries are a normal boiling
point (NBP) range or a carbon-number range.

The composition is read from the normalized tables:

- ``stream_compositions`` holds one row per (run, stream, phase, basis,
  component) with the percentage on that basis (mol%, wt% or LV%).
- ``components`` holds the metadata needed to place a component in a lump:
  ``normal_boiling_point`` (kelvin), ``carbon_number`` and ``databank``
  (``'Assay Pseudocomponent'`` marks a pseudo).

A lump is a dict with a name and either ``nbp_c`` (a [lower, upper] range in
degrees Celsius, inclusive) or ``carbon`` (a [lower, upper] carbon-number
range, inclusive). ``selection`` controls which components are eligible:

- ``"pseudos"``: only assay pseudocomponents (databank = 'Assay
  Pseudocomponent').
- ``"all"``: pseudos and pure components.

The result is the summed fraction of each lump per phase and basis, plus the
components that fell into each lump so the aggregation is auditable.
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .database import default_database_path

# The phase names as stored in stream_compositions.
PHASES = ("Total Composition", "Vapor Composition", "Liquid Composition")
# The basis names as stored in stream_compositions.
BASES = ("mol%", "wt%", "LV%")

SELECTION_MODES = ("pseudos", "all")

# NBP is stored in kelvin; the lump boundaries are given in degrees Celsius.
_KELVIN_OFFSET = 273.15

# Standard refinery cut presets, as NBP ranges in degrees Celsius. These are
# the conventional atmospheric distillation cuts used for crude assays and
# refinery planning. The boundaries are inclusive and follow the common
# convention (e.g. naphtha ends where kerosene begins).
CUT_PRESETS: dict[str, tuple[tuple[float, float], ...]] = {
    "refinery": (
        ("fuel_gas", (-50.0, 30.0)),
        ("light_naphtha", (30.0, 90.0)),
        ("heavy_naphtha", (90.0, 150.0)),
        ("kerosene", (150.0, 250.0)),
        ("diesel", (250.0, 350.0)),
        ("vacuum_gas_oil", (350.0, 550.0)),
        ("residue", (550.0, 1000.0)),
    ),
    "crude_assay": (
        ("light_ends", (-50.0, 30.0)),
        ("naphtha", (30.0, 150.0)),
        ("kerosene", (150.0, 250.0)),
        ("diesel", (250.0, 350.0)),
        ("atmospheric_residue", (350.0, 1000.0)),
    ),
    "light_ends": (
        ("fuel_gas", (-50.0, 30.0)),
        ("light_naphtha", (30.0, 90.0)),
        ("heavy_naphtha", (90.0, 150.0)),
    ),
}


def resolve_lumps(
    lumps: list[dict[str, Any]] | None, preset: str | None = None
) -> list[Lump]:
    """Turn lump dicts and/or a named preset into Lump objects.

    ``lumps`` may be explicit ``{"name", "nbp_c"|"carbon"}`` dicts; ``preset``
    may name one of :data:`CUT_PRESETS`. When both are given the preset is
    used first and the explicit lumps are appended, so a caller can extend a
    standard cut with a custom one.
    """
    resolved: list[Lump] = []
    if preset:
        if preset not in CUT_PRESETS:
            raise LumpingError(
                f"Unknown preset '{preset}'; expected one of {sorted(CUT_PRESETS)}"
            )
        resolved.extend(
            Lump(name=name, nbp_c=bounds) for name, bounds in CUT_PRESETS[preset]
        )
    for item in lumps or []:
        nbp = item.get("nbp_c")
        carbon = item.get("carbon")
        resolved.append(
            Lump(
                name=str(item.get("name", "")),
                nbp_c=tuple(nbp) if nbp else None,
                carbon=tuple(carbon) if carbon else None,
            )
        )
    return resolved


class LumpingError(ValueError):
    """Raised when a lumping request is invalid."""


@dataclass(frozen=True)
class Lump:
    """A named cut defined by an NBP range or a carbon-number range."""

    name: str
    nbp_c: tuple[float, float] | None = None
    carbon: tuple[float, float] | None = None

    def __post_init__(self) -> None:
        if (self.nbp_c is None) == (self.carbon is None):
            raise LumpingError(
                f"Lump '{self.name}' must define exactly one of nbp_c or carbon"
            )
        for label, bounds in (("nbp_c", self.nbp_c), ("carbon", self.carbon)):
            if bounds is not None and not bounds[0] <= bounds[1]:
                raise LumpingError(
                    f"Lump '{self.name}' has {label} lower > upper: {bounds}"
                )

    def matches(self, nbp_k: float | None, carbon: float | None) -> bool:
        """Return whether a component with these properties falls in the lump."""
        if self.nbp_c is not None:
            if nbp_k is None:
                return False
            nbp_c = nbp_k - _KELVIN_OFFSET
            return self.nbp_c[0] <= nbp_c <= self.nbp_c[1]
        if self.carbon is not None:
            if carbon is None:
                return False
            return self.carbon[0] <= carbon <= self.carbon[1]
        return False


def _component_metadata(
    connection: sqlite3.Connection, run_id: str
) -> dict[str, dict[str, Any]]:
    """Return per-component metadata for a run, keyed by component_name."""
    rows = connection.execute(
        """
        SELECT component_name, normal_boiling_point, carbon_number, databank
        FROM components WHERE run_id = ?
        """,
        (run_id,),
    ).fetchall()
    return {
        str(row[0]): {
            "normal_boiling_point": row[1],
            "carbon_number": row[2],
            "databank": row[3],
        }
        for row in rows
    }


def _composition_rows(
    connection: sqlite3.Connection, run_id: str, stream_name: str
) -> list[dict[str, Any]]:
    """Return the per-component percentages of one stream."""
    rows = connection.execute(
        """
        SELECT phase, basis, component_name, percentage
        FROM stream_compositions
        WHERE run_id = ? AND stream_name = ?
        """,
        (run_id, stream_name),
    ).fetchall()
    return [
        {
            "phase": row[0],
            "basis": row[1],
            "component_name": row[2],
            "percentage": row[3],
        }
        for row in rows
    ]


def _eligible(metadata: dict[str, Any], selection: str) -> bool:
    """Whether a component is eligible for lumping under a selection mode."""
    if selection == "all":
        return True
    return metadata.get("databank") == "Assay Pseudocomponent"


def lump_stream(
    database_path: str | Path,
    run_id: str,
    stream_name: str,
    lumps: list[Lump],
    selection: str = "pseudos",
    phases: tuple[str, ...] = PHASES,
    bases: tuple[str, ...] = BASES,
) -> dict[str, Any]:
    """Aggregate a stream's composition into named lumps.

    Returns a dict with the summed fraction of each lump per phase and basis,
    plus the components that fell into each lump. Components that match no
    lump are reported under ``"unassigned"`` so nothing is silently dropped.
    """
    if selection not in SELECTION_MODES:
        raise LumpingError(
            f"Unknown selection '{selection}'; expected one of {SELECTION_MODES}"
        )
    if not lumps:
        raise LumpingError("Provide at least one lump")
    for phase in phases:
        if phase not in PHASES:
            raise LumpingError(f"Unknown phase '{phase}'; expected one of {PHASES}")
    for basis in bases:
        if basis not in BASES:
            raise LumpingError(f"Unknown basis '{basis}'; expected one of {BASES}")

    connection = sqlite3.connect(str(database_path))
    try:
        metadata = _component_metadata(connection, run_id)
        composition = _composition_rows(connection, run_id, stream_name)
    finally:
        connection.close()

    if not composition:
        raise LumpingError(
            f"No composition found for stream '{stream_name}' in run '{run_id}'"
        )

    # result[phase][basis][lump_name] = {"fraction": ..., "components": [...]}
    result: dict[str, dict[str, dict[str, dict[str, Any]]]] = {}
    for phase in phases:
        result[phase] = {}
        for basis in bases:
            result[phase][basis] = {}
            for lump in lumps:
                result[phase][basis][lump.name] = {"fraction": 0.0, "components": []}
            result[phase][basis]["unassigned"] = {"fraction": 0.0, "components": []}

    for row in composition:
        if row["phase"] not in phases or row["basis"] not in bases:
            continue
        component = row["component_name"]
        meta = metadata.get(component, {})
        if not _eligible(meta, selection):
            continue
        bucket = result[row["phase"]][row["basis"]]["unassigned"]
        for lump in lumps:
            if lump.matches(
                meta.get("normal_boiling_point"), meta.get("carbon_number")
            ):
                bucket = result[row["phase"]][row["basis"]][lump.name]
                break
        bucket["fraction"] += row["percentage"]
        bucket["components"].append(component)

    return {
        "run_id": run_id,
        "stream_name": stream_name,
        "selection": selection,
        "lumps": [lump.name for lump in lumps],
        "phases": {
            phase: {
                basis: {
                    name: {
                        "fraction": round(entry["fraction"], 6),
                        "components": sorted(entry["components"]),
                    }
                    for name, entry in result[phase][basis].items()
                }
                for basis in bases
            }
            for phase in phases
        },
    }


def lump_stream_from_db(
    run_id: str,
    stream_name: str,
    lumps: list[dict[str, Any]] | None = None,
    preset: str | None = None,
    selection: str = "pseudos",
    phases: tuple[str, ...] = PHASES,
    bases: tuple[str, ...] = BASES,
    database_path: str | Path | None = None,
) -> dict[str, Any]:
    """CLI/MCP-friendly wrapper that accepts lumps as plain dicts.

    ``lumps`` may be explicit cut dicts; ``preset`` may name one of
    :data:`CUT_PRESETS` (e.g. ``"refinery"`` for naphtha/kerosene/diesel).
    At least one of the two must be provided.
    """
    parsed = resolve_lumps(lumps, preset)
    if not parsed:
        raise LumpingError("Provide at least one lump or a preset")
    return lump_stream(
        database_path or default_database_path(),
        run_id,
        stream_name,
        parsed,
        selection=selection,
        phases=phases,
        bases=bases,
    )