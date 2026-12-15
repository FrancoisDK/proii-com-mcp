"""Parse the PRO/II COM reference tables into a candidate attribute catalog.

The converted manual is the only complete list of COM attributes, but its
tables are not uniform. PDF conversion merged some header cells, folded table
captions into the header row, and split some words with a stray space. This
module repairs those defects well enough to produce *candidates*. Every
candidate is then verified against a live PRO/II database before it is trusted;
see :mod:`proii_com_mcp.catalog`.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

MANUALS_ROOT = Path(__file__).resolve().parents[2] / "docs" / "markdown"
MANIFEST_PATH = MANUALS_ROOT / "manifest.json"
REFERENCE_SLUG = "proii-com-server-reference-guide"

#: The six columns of a standard reference table, in order.
STANDARD_HEADER = ("Property", "Attribute Name", "Index", "Units", "Type", "Description")

#: Header text that is a caption rather than a column name. Docling prefixed
#: the table caption to every header cell in some sections.
_CAPTION_PREFIX = re.compile(r"^Table B\.\d+[A-Z]?\s.*?-\s*(?=(Property|Attribute Name|Index|Units|Type|Description)\b)")

_SEPARATOR = re.compile(r"^\|?[\s:|-]+\|?$")
#: A row whose cells are all identical is a section heading, not an attribute.
_CLASS_TAG = re.compile(r"Class\s*=\s*([A-Za-z][A-Za-z0-9]*)")
#: Identifiers that PDF conversion split with a stray space. The break can
#: fall before a capital ("Tabl eIn"), before a run of capitals ("Temp UOMIn"),
#: or before a lowercase letter ("NMPI n"). A real attribute name never
#: contains a space, so any space inside an otherwise-identifier token is a
#: conversion artefact.
_SPLIT_IDENTIFIER = re.compile(r"(?<=[A-Za-z0-9])\s+(?=[A-Za-z0-9(])")

#: Unit codes from Appendix A. ``None`` means the attribute has no unit.
UNIT_CODES = {
    "TEMP": "Temperature",
    "TDIF": "Temperature difference",
    "TABS": "Absolute temperature",
    "PRES": "Pressure",
    "PDIF": "Pressure difference",
    "PABS": "Absolute pressure",
    "WT": "Mass",
    "TIME": "Time",
    "LENG": "Length",
    "FLEN": "Fine length",
    "ILEN": "Inverse length",
    "AREA": "Area",
    "FARE": "Fine area",
    "VELO": "Velocity",
    "CRES": "Cake resistance",
    "LIQV": "Liquid volume",
    "VAPV": "Vapor volume",
    "EQVO": "Equivalent volume",
    "LDEN": "Liquid density",
    "VDEN": "Vapor density",
    "PDEN": "Petroleum density",
    "SPVO": "Specific molar volume",
    "SPVV": "Specific molar vapor volume",
    "ENER": "Energy",
    "WORK": "Work",
    "DUTY": "Duty",
    "CDUT": "Calculational duty",
    "ENTH": "Enthalpy",
    "ENTR": "Entropy",
    "CP": "Heat capacity",
    "MRAT": "Molar rate",
    "WTRA": "Mass rate",
    "LVRA": "Liquid volume rate",
    "VRA": "Vapor volume rate",
    "HVRA": "Heating value rate",
    "HTC": "Heat transfer coefficient",
    "TC": "Thermal conductivity",
    "DEN": "Density",
    "MMOL": "Molar concentration",
    "MW": "Molecular weight",
    "FRAC": "Fraction",
    "RATIO": "Ratio",
}

#: Types that mark an attribute as an array rather than a scalar.
ARRAY_TYPES = {"Strm ID", "Meth ID", "Unit ID", "Int", "Real", "Char"}

#: A COM identifier: letters, digits and underscores, starting with a letter.
_IDENTIFIER = re.compile(r"[A-Za-z][A-Za-z0-9_]*")


@dataclass
class AttributeCandidate:
    """One attribute row from the manual, before verification."""

    section: str
    class_name: str
    property_label: str
    attribute: str
    index: str
    unit_code: str
    value_type: str
    description: str
    repairs: list[str] = field(default_factory=list)

    @property
    def key(self) -> tuple[str, str]:
        return (self.class_name, self.attribute)


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _is_separator(line: str) -> bool:
    return bool(_SEPARATOR.match(line.strip())) and "-" in line


def _repair_header(cells: list[str]) -> list[str] | None:
    """Normalise a header row to the six standard columns, or return ``None``.

    Returns ``None`` when the row cannot be recognised as a reference table
    header, so the caller can skip tables that are not attribute tables.
    """
    cells = [_CAPTION_PREFIX.sub("", cell).strip() for cell in cells]
    lowered = [cell.lower() for cell in cells]

    def find(name: str) -> int | None:
        target = name.lower()
        for position, cell in enumerate(lowered):
            if cell == target:
                return position
        return None

    positions = {name: find(name) for name in STANDARD_HEADER}
    if positions["Property"] is None or positions["Attribute Name"] is None:
        return None

    # A merged header such as "Index Units" or "Units Type" holds two names in
    # one cell. Split it so both columns can be located.
    merged: dict[str, str] = {}
    for position, cell in enumerate(cells):
        for left, right in (("Index", "Units"), ("Units", "Type")):
            if cell.lower() == f"{left.lower()} {right.lower()}":
                merged[left] = cell
                merged[right] = cell
    for name, cell in merged.items():
        if positions[name] is None:
            for position, candidate in enumerate(cells):
                if candidate == cell:
                    positions[name] = position
                    break

    # "Index" is sometimes spelled with a stray space ("Inde x").
    if positions["Index"] is None:
        for position, cell in enumerate(lowered):
            if cell.replace(" ", "") == "index":
                positions["Index"] = position
                break

    return [str(positions[name]) if positions[name] is not None else "" for name in STANDARD_HEADER]


def _repair_identifier(value: str) -> tuple[str, bool]:
    """Rejoin an identifier that PDF conversion split with a stray space.

    Only a value that is a single identifier once its spaces are removed counts
    as repairable. Prose such as "Number of feeds" or a footnote contains
    several words and is left alone, so it stays recognisable as not-an-attribute.
    """
    words = value.split()
    if len(words) < 2:
        return value.strip(), False
    compact = "".join(words)
    # Prose such as "Number of feeds" also becomes an identifier once its
    # spaces are removed, so require the pieces to look like identifier parts:
    # a real break leaves a leading digit or letter on both sides, and the
    # first piece is not a whole dictionary-style word on its own.
    if not _IDENTIFIER.fullmatch(compact):
        return value.strip(), False
    if len(words) != 2:
        return value.strip(), False
    return compact, True


def _class_from_row(cells: list[str]) -> str | None:
    """Return the class named in a section-heading row, if any."""
    for cell in cells:
        match = _CLASS_TAG.search(cell)
        if match:
            return match.group(1)
    return None


def _class_from_section(text: str, slug: str) -> str | None:
    """Infer the class from the section's read/write example or its title."""
    match = re.search(r"(\w+)Object\.(?:Get|Put)Attribute", text)
    if match:
        return match.group(1)
    # Deriving a class from the slug is unreliable ("...-calculated-data"
    # would become "Data"), so a section with no example and no class tag
    # contributes no default class.
    return None


def parse_section(text: str, slug: str) -> list[AttributeCandidate]:
    """Parse every attribute table in one manual section."""
    candidates: list[AttributeCandidate] = []
    default_class = _class_from_section(text, slug)
    current_class = default_class
    header: list[str] | None = None
    # Set while skipping the rows of a table that is not an attribute table.
    skipping = False

    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip().startswith("|"):
            header = None
            skipping = False
            # A class can also change at a Markdown heading between tables,
            # such as "## Bulk Total Stream Properties, Class = SrBulkProp".
            # Missing these attributes every later row to the wrong class.
            if line.lstrip().startswith("#"):
                tag = _CLASS_TAG.search(line)
                if tag:
                    current_class = tag.group(1)
            continue
        if _is_separator(line):
            continue
        if skipping:
            continue
        cells = _cells(line)

        if header is None:
            repaired = _repair_header(cells)
            if repaired is not None:
                header = repaired
                continue
            # Some tables lost their header row in conversion and start
            # directly with data, such as the bulk stream properties table.
            # Dropping the row here silently lost valid attributes, including
            # the stream molecular weight. Assume the standard column order
            # and treat this row as data.
            if len(cells) >= len(STANDARD_HEADER) or len(set(cells)) > 1:
                header = [str(i) for i in range(len(STANDARD_HEADER))]
            else:
                continue
            # A table with a different, recognisable header is not an
            # attribute table (the unit-code appendix, a contents list).
            lowered = [cell.lower() for cell in cells]
            if any(name in lowered for name in ("code", "order", "unit-of-measure class")):
                header = None
                skipping = True
                continue

        if len(set(cells)) == 1:
            tag = _class_from_row(cells)
            if tag:
                current_class = tag
            continue

        def at(name: str, cells: list[str] = cells, header: list[str] | None = header) -> str:
            position = header[STANDARD_HEADER.index(name)] if header else ""
            index = int(position) if position else -1
            return cells[index] if 0 <= index < len(cells) else ""

        attribute, split = _repair_identifier(at("Attribute Name"))
        if not attribute:
            continue
        unit_code = at("Units").strip().upper()
        repairs: list[str] = []
        if split:
            repairs.append("rejoined split identifier")
        if unit_code and unit_code not in UNIT_CODES:
            repairs.append(f"unknown unit code {unit_code!r}")
        candidates.append(
            AttributeCandidate(
                section=slug,
                class_name=current_class or default_class or "",
                property_label=at("Property"),
                attribute=attribute,
                index=at("Index"),
                unit_code=unit_code if unit_code in UNIT_CODES else "",
                value_type=at("Type"),
                description=at("Description"),
                repairs=repairs,
            )
        )
    return candidates


def load_candidates(manifest_path: Path = MANIFEST_PATH) -> list[AttributeCandidate]:
    """Parse every section of the reference guide into attribute candidates."""
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    reference = next(
        (manual for manual in manifest["manuals"] if manual["slug"] == REFERENCE_SLUG), None
    )
    if reference is None:
        raise FileNotFoundError(f"Reference guide not found in {manifest_path}")
    candidates: list[AttributeCandidate] = []
    for section in reference["sections"]:
        text = (manifest_path.parent / section["file"]).read_text(encoding="utf-8")
        candidates.extend(parse_section(text, section["slug"]))
    return candidates


def candidates_by_class(
    candidates: list[AttributeCandidate],
) -> dict[str, list[AttributeCandidate]]:
    """Group candidates by class, keeping the first occurrence of each attribute."""
    grouped: dict[str, dict[str, AttributeCandidate]] = {}
    for candidate in candidates:
        grouped.setdefault(candidate.class_name, {})
        grouped[candidate.class_name].setdefault(candidate.attribute, candidate)
    return {name: list(rows.values()) for name, rows in grouped.items()}


def summary(candidates: list[AttributeCandidate]) -> dict[str, Any]:
    """Return counts that describe how well the manual parsed."""
    by_class = candidates_by_class(candidates)
    return {
        "candidate_count": len(candidates),
        "class_count": len(by_class),
        "classes": {name: len(rows) for name, rows in sorted(by_class.items())},
        "repaired_identifiers": sum(
            1 for c in candidates if "rejoined split identifier" in c.repairs
        ),
        "unknown_unit_codes": sorted(
            {c.unit_code for c in candidates if any("unknown unit" in r for r in c.repairs)}
        ),
    }
