"""Generate :mod:`proii_com_mcp.catalog` from a verification result.

Run after :mod:`proii_com_mcp.catalog_builder`::

    python -m proii_com_mcp.catalog_builder CASE.pr1 --out catalog-verified.json
    python -m proii_com_mcp.catalog_generator catalog-verified.json

The generated module is committed, so the server never needs PRO/II or the
manual at run time to know which attributes it may read.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

TARGET = Path(__file__).resolve().parent / "catalog.py"

#: Manual type spellings, normalised. PDF conversion split several of them.
_TYPE_ALIASES = {
    "int": "Int",
    "integ er": "Int",
    "integer": "Int",
    "in t": "Int",
    "real": "Real",
    "char": "Char",
    "character": "Char",
    "strm id": "StrmID",
    "streamid": "StrmID",
    "stream id": "StrmID",
    "meth id": "MethID",
    "spec id": "SpecID",
    "comp id": "CompID",
    "comp ids": "CompID",
    "hid": "HID",
}

_HEADER = '''"""Verified PRO/II COM attribute catalog. GENERATED FILE, do not edit.

Every entry here was read successfully from a live PRO/II database by
:mod:`proii_com_mcp.catalog_builder`. An attribute the manual documents but
that could not be read is deliberately absent; see ``UNTESTED_CLASSES`` for
classes that had no objects in the verification case.

Regenerate with :mod:`proii_com_mcp.catalog_generator`.
"""

from __future__ import annotations

from typing import Any

#: Classes with no objects in the verification case, so their attributes are
#: not yet verified. They are listed so a caller can tell "not available in
#: this PRO/II build" apart from "not verified yet".
UNTESTED_CLASSES: tuple[str, ...] = @@UNTESTED@@

#: Unit codes and the quantity each one measures.
UNIT_CODES: dict[str, str] = @@UNITS@@

#: ``(class, attribute) -> (unit code or "", type, label)``.
ATTRIBUTES: dict[tuple[str, str], tuple[str, str, str]] = {
'''

_FOOTER = '''}


def attributes_for(class_name: str) -> list[dict[str, Any]]:
    """Return every verified attribute of a class, sorted by name."""
    return [
        {
            "attribute": attribute,
            "unit_code": unit,
            "unit": UNIT_CODES.get(unit, ""),
            "type": value_type,
            "label": label,
        }
        for (owner, attribute), (unit, value_type, label) in sorted(
            ATTRIBUTES.items(), key=lambda item: (item[0][0], item[0][1])
        )
        if owner == class_name
    ]


def classes() -> list[str]:
    """Return every class that has at least one verified attribute."""
    return sorted({owner for owner, _ in ATTRIBUTES})


def lookup(class_name: str, attribute: str) -> dict[str, Any] | None:
    """Return the catalog entry for one attribute, or ``None``."""
    entry = ATTRIBUTES.get((class_name, attribute))
    if entry is None:
        return None
    unit, value_type, label = entry
    return {
        "attribute": attribute,
        "unit_code": unit,
        "unit": UNIT_CODES.get(unit, ""),
        "type": value_type,
        "label": label,
    }
'''


def _normalise_type(value_type: str) -> str:
    key = re.sub(r"\s+", " ", value_type.strip().lower())
    return _TYPE_ALIASES.get(key, value_type.strip())


def _literal(text: str) -> str:
    return json.dumps(text, ensure_ascii=False)


def generate(result: dict[str, Any]) -> str:
    """Return the source text of the catalog module."""
    entries: dict[tuple[str, str], tuple[str, str, str]] = {}
    for row in result["verified"]:
        key = (row["com_class"], row["attribute"])
        unit = row.get("unit_code") or ""
        value_type = _normalise_type(row.get("value_type") or "")
        label = (row.get("property_label") or row["attribute"]).strip()
        # Prefer the entry that carries a unit or a type if there are ties.
        existing = entries.get(key)
        if existing is None or (not existing[0] and unit) or (not existing[1] and value_type):
            entries[key] = (unit, value_type, label)

    from .manual_catalog import UNIT_CODES

    unit_map = {code: UNIT_CODES.get(code, code) for code in sorted({u for u, _t, _l in entries.values() if u})}

    header = _HEADER.replace("@@UNTESTED@@", repr(tuple(sorted(result["untested_classes"]))))
    header = header.replace("@@UNITS@@", repr(unit_map))
    lines = [header]
    for (owner, attribute), (unit, value_type, label) in sorted(entries.items()):
        lines.append(
            f"    ({_literal(owner)}, {_literal(attribute)}): "
            f"({_literal(unit)}, {_literal(value_type)}, {_literal(label)}),"
        )
    lines.append(_FOOTER)
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("verified_json", help="Output of catalog_builder")
    parser.add_argument("--out", default=str(TARGET), help="Module to write")
    args = parser.parse_args()

    result = json.loads(Path(args.verified_json).read_text(encoding="utf-8"))
    source = generate(result)
    Path(args.out).write_text(source, encoding="utf-8")
    print(f"wrote {args.out}: {len(result['verified'])} verified attributes")


if __name__ == "__main__":
    main()
