"""Live property lookup against a PRO/II case through COM.

This is the "what does the simulation say" tool. It reads values straight from
PRO/II rather than from stored extraction data, so it can answer for a case
that has never been extracted, and it only reads attributes that
:mod:`proii_com_mcp.catalog` has verified are readable.

Every call runs in a worker process with a timeout, the same way extraction
does, so a hung COM call cannot freeze the MCP server.
"""

from __future__ import annotations

import math
import multiprocessing
import queue
import tempfile
from pathlib import Path
from typing import Any

from . import catalog, units
from .files import copy_simulation_triplet, remove_directory_with_retry

#: How long a lookup may take before the worker is terminated.
DEFAULT_TIMEOUT_SECONDS = 60.0

#: Properties that PRO/II does not expose directly but that can be computed
#: from attributes it does. Each entry maps a name to the COM reads it needs
#: and the expression combining them. ``mass_rate`` follows the formula the
#: supplied ``stream.py`` example uses.
DERIVED: dict[str, dict[str, Any]] = {
    "mass_rate": {
        "class": "Stream",
        "label": "Mass flow rate",
        "unit_code": "WTRA",
        "reads": (
            ("Stream", "TotalMolarRate"),
            ("SrBulkProp", "BulkMwOfPhase"),
            ("Stream", "InertWeightRate"),
        ),
        "compute": lambda molar, mw, inert: molar * mw + inert,
        "formula": "TotalMolarRate * BulkMwOfPhase + InertWeightRate",
    },
    # PRO/II exposes no volumetric flow for a stream. The supplied stream.py
    # derives it as mass rate divided by standard density, which gives m3/s.
    "std_volume_rate": {
        "class": "Stream",
        "label": "Standard volumetric flow rate",
        "unit_code": "LVRA",
        "reads": (
            ("Stream", "TotalMolarRate"),
            ("SrBulkProp", "BulkMwOfPhase"),
            ("Stream", "InertWeightRate"),
            ("SrBulkProp", "BulkDensityStd"),
        ),
        # A zero density means the rate is undefined, so it is reported as
        # unavailable rather than as zero.
        "compute": lambda molar, mw, inert, density: (
            (molar * mw + inert) / density if density else None
        ),
        "formula": "(TotalMolarRate * BulkMwOfPhase + InertWeightRate) / BulkDensityStd",
    },
}

#: The basis of raw values read from the PRO/II database, as stated by the
#: supplied ``streams_UoM.py`` and ``stream_unit_conversion.py`` examples.
#: Raw values are SI: a temperature is kelvin, a pressure is kilopascals, and
#: a rate is per second. This is the one unit that is always known.
SI_UNITS: dict[str, str] = {
    "TEMP": "K",
    "TDIF": "K",
    "TABS": "K",
    "PRES": "kPa",
    "PDIF": "kPa",
    "PABS": "kPa",
    "WT": "kg",
    "TIME": "s",
    "LENG": "m",
    "FLEN": "m",
    "ILEN": "1/m",
    "AREA": "m2",
    "FARE": "m2",
    "VELO": "m/s",
    "LIQV": "m3",
    "VAPV": "m3",
    "EQVO": "m3/m",
    "LDEN": "kg/m3",
    "VDEN": "kg/m3",
    "PDEN": "kg/m3",
    "SPVO": "m3/mol",
    "SPVV": "m3/mol",
    "ENER": "kJ",
    "WORK": "kW",
    "DUTY": "kW",
    "CDUT": "kW",
    "ENTH": "kJ/kg",
    "ENTR": "kJ/kg-K",
    "CP": "kJ/kg-K",
    "MRAT": "kg-mol/s",
    "WTRA": "kg/s",
    "LVRA": "m3/s",
    "VRA": "m3/s",
    "HVRA": "kJ/m3",
    "HTC": "W/m2-K",
    "TC": "W/m-K",
    "DEN": "kg/m3",
    "MMOL": "mol/m3",
    "MW": "kg/kg-mol",
    "FRAC": "",
    "RATIO": "",
}

#: Unit codes PRO/II can convert to the case's own display units.
_CONVERTIBLE = set(catalog.UNIT_CODES)

#: Composition arrays on the Stream class, one per phase.
_COMPOSITION_ATTRIBUTES = {
    "total": "TotalComposition",
    "vapor": "VaporComposition",
    "liquid": "LiquidComposition",
}

#: Every composition array, including phases that are not broken down in the
#: report. Read as a single value each returns its first element, which looks
#: like a property but is not one, so none of them belong in the overall table.
_ALL_COMPOSITION_ATTRIBUTES = frozenset({*_COMPOSITION_ATTRIBUTES.values(), "SolidComposition"})

#: Prefixes that mark an SrBulkProp attribute as belonging to one phase.
_PHASE_PREFIXES = {"total": "Bulk", "vapor": "Vap", "liquid": "Liq"}

#: Attributes that hold the phase fraction and flow rate, shown first.
_PHASE_SUMMARY = {
    "total": ("BulkMwOfPhase", "BulkDensityAct"),
    "vapor": ("VapMoleRate", "VapMwOfPhase", "VapDensityAct"),
    "liquid": ("LiqMoleRate", "LiqMwOfPhase", "LiqDensityAct"),
}


def _component_table(database: Any) -> list[dict[str, Any]]:
    """Return every component in the case with its name and molecular weight.

    The component list lives on the ``CompCalc`` object, not on the stream.
    """
    obj = database.ActivateObject("CompCalc", "CompCalc")
    if obj is None:
        raise LookupError("PRO/II could not open the component list for this case.")
    try:
        names = obj.GetAttribute("ComponentId", -1)
        weights = obj.GetAttribute("MolWeight", -1)
    finally:
        obj = None
    weights = list(weights) if weights is not None else []
    return [
        {
            "component": str(name),
            "molecular_weight": weights[index] if index < len(weights) else None,
        }
        for index, name in enumerate(names)
    ]


def _composition_rows(
    database: Any, object_name: str, phase: str, components: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """Return the per-component mole fractions of one phase.

    A component with no presence in the phase is left out, so a stream with
    98 components and 3 present does not produce 95 rows of zeros.
    """
    attribute = _COMPOSITION_ATTRIBUTES[phase]
    obj = database.ActivateObject("Stream", object_name)
    if obj is None:
        raise LookupError(f"PRO/II could not open Stream '{object_name}'.")
    try:
        values = obj.GetAttribute(attribute, -1)
    finally:
        obj = None
    if values is None:
        return []
    rows = []
    for index, fraction in enumerate(values):
        if index >= len(components) or not fraction:
            continue
        rows.append(
            {
                "component": components[index]["component"],
                "mole_fraction": fraction,
                "molecular_weight": components[index]["molecular_weight"],
            }
        )
    return rows


def _phase_properties(
    database: Any, object_name: str, phase: str
) -> list[dict[str, Any]]:
    """Return the verified SrBulkProp attributes that belong to one phase."""
    prefix = _PHASE_PREFIXES[phase]
    rows: list[dict[str, Any]] = []
    for entry in catalog.attributes_for("SrBulkProp"):
        if not entry["attribute"].startswith(prefix):
            continue
        value = _read(database, "SrBulkProp", object_name, entry["attribute"])
        if _is_blank(value):
            continue
        unit_code = entry["unit_code"]
        rows.append(
            _row(
                entry["attribute"],
                entry["label"],
                value,
                unit_code,
                _display_value(database, value, unit_code),
                derived=False,
            )
        )
    # Put the flow rate, molecular weight and density first; a reader wants
    # those before the more specialised properties.
    lead = _PHASE_SUMMARY[phase]
    rows.sort(key=lambda row: (lead.index(row["property"]) if row["property"] in lead else len(lead), row["property"]))
    return rows


def read_stream(
    database: Any, object_name: str, unit_map: dict[str, str] | None = None
) -> dict[str, Any]:
    """Return everything the verified catalog holds about one stream.

    The result is grouped so a report can show it as separate tables: the
    overall stream values, the properties of each phase, and the composition
    of each phase broken down by component.
    """
    # Read every scalar attribute plus the derived properties such as
    # mass_rate. The composition attributes are arrays and are reported in
    # the per-phase tables instead.
    scalar_properties = [
        entry["attribute"]
        for entry in catalog.attributes_for("Stream")
        if entry["attribute"] not in _ALL_COMPOSITION_ATTRIBUTES
    ]
    scalar_properties += [name for name in DERIVED if DERIVED[name]["class"] == "Stream"]
    overall = read_properties(database, "Stream", object_name, scalar_properties, unit_map)
    components = _component_table(database)
    fractions = {row["property"]: row["value"] for row in overall}

    phases: dict[str, Any] = {}
    for phase in ("total", "vapor", "liquid"):
        composition = _composition_rows(database, object_name, phase, components)
        properties = _phase_properties(database, object_name, phase)
        if unit_map:
            properties, _errors = units.convert_many(properties, unit_map)
        phases[phase] = {
            "properties": properties,
            "composition": composition,
            "composition_sum": sum(row["mole_fraction"] for row in composition),
        }
    return {
        "stream": object_name,
        "overall": overall,
        "fractions": {
            "vapor": fractions.get("VaporFraction"),
            "liquid": fractions.get("LiquidFraction"),
            "water": fractions.get("WaterFraction"),
            "solid": fractions.get("SolidFraction"),
        },
        "phases": phases,
        "component_count": len(components),
    }


class LookupError(RuntimeError):
    """Raised when a lookup cannot be completed."""


def _is_blank(value: Any) -> bool:
    if value is None:
        return True
    if isinstance(value, float) and math.isnan(value):
        return True
    return isinstance(value, str) and not value.strip()


#: Unit classes whose display value is a gauge rather than an absolute
#: quantity. PRO/II applies an offset for these, so the converted number is
#: relative to a reference point (atmospheric pressure for pressure) and is
#: not comparable with the SI value without knowing that reference.
_GAUGE_UNIT_CODES = {"PRES", "PDIF"}


def _display_value(database: Any, value: Any, unit_code: str) -> Any:
    """Convert a raw SI value to the units this case displays in PRO/II.

    PRO/II converts to whatever the case was set up with, so this is the
    number a user sees in the PRO/II interface. It is ``None`` when PRO/II
    cannot convert the value, in which case only the raw value is reported.
    """
    if not unit_code or unit_code not in _CONVERTIBLE or not isinstance(value, (int, float)):
        return None
    try:
        return database.ConvertValue(value, unit_code, "internal", "output")
    except Exception:  # noqa: BLE001 - report the raw value only
        return None


def _display_is_gauge(unit_code: str) -> bool:
    """Return whether a display value is on a gauge basis for this unit class."""
    return unit_code in _GAUGE_UNIT_CODES


def _row(
    property_name: str,
    label: str,
    raw: Any,
    unit_code: str,
    display: Any,
    derived: bool,
    formula: str = "",
) -> dict[str, Any]:
    """Build one result row carrying both the raw and the display value."""
    return {
        "property": property_name,
        "label": label,
        # The raw value is SI and its unit is always known.
        "value": raw,
        "unit": SI_UNITS.get(unit_code, unit_code),
        # The display value is what PRO/II shows for this case. PRO/II does not
        # expose the name of that unit, so only the unit class is reported.
        "display_value": display,
        "display_unit_code": unit_code if display is not None else "",
        # True when the display value is relative to a reference point, such
        # as a gauge pressure, rather than an absolute quantity.
        "display_is_gauge": display is not None and _display_is_gauge(unit_code),
        "derived": derived,
        "formula": formula,
    }


def list_classes(database: Any) -> list[dict[str, Any]]:
    """Return every catalog class with the number of objects in this case."""
    rows = []
    for class_name in catalog.classes():
        try:
            count = int(database.GetObjectCount(class_name))
        except Exception:  # noqa: BLE001 - unknown class, so it has no objects
            count = 0
        rows.append(
            {
                "class": class_name,
                "object_count": count,
                "attribute_count": len(catalog.attributes_for(class_name)),
            }
        )
    return sorted(rows, key=lambda row: (-row["object_count"], row["class"]))


def list_objects(database: Any, class_name: str) -> list[str]:
    """Return the names of every object of a class in this case."""
    try:
        count = int(database.GetObjectCount(class_name))
    except Exception as e:
        raise LookupError(f"PRO/II does not recognise the class '{class_name}'.") from e
    names = []
    for index in range(count):
        try:
            name = database.GetObjectNames(class_name, index)
        except Exception:  # noqa: BLE001, S112 - unreadable name, skip it
            continue
        if name:
            names.append(str(name))
    return names


def _read(database: Any, class_name: str, object_name: str, attribute: str) -> Any:
    obj = database.ActivateObject(class_name, object_name)
    if obj is None:
        raise LookupError(
            f"PRO/II could not open {class_name} '{object_name}'. "
            "The object may not exist in this case."
        )
    try:
        return obj.GetAttribute(attribute)
    finally:
        obj = None


def read_properties(
    database: Any,
    class_name: str,
    object_name: str,
    properties: list[str] | None = None,
    unit_map: dict[str, str] | None = None,
) -> list[dict[str, Any]]:
    """Read verified properties of one object.

    ``properties`` may name verified attributes of the class, or a derived
    property such as ``mass_rate``. ``None`` reads every verified attribute.

    Each row carries the raw SI value and, where PRO/II can convert it, the
    value in this case's display units.
    """
    if class_name not in catalog.classes():
        known = ", ".join(catalog.classes())
        raise LookupError(
            f"'{class_name}' has no verified attributes. Classes with verified "
            f"attributes: {known}."
        )

    available = {entry["attribute"] for entry in catalog.attributes_for(class_name)}
    derived_here = {name for name, spec in DERIVED.items() if spec["class"] == class_name}
    wanted = list(properties) if properties else sorted(available | derived_here)

    rows: list[dict[str, Any]] = []
    missing: list[str] = []
    for name in wanted:
        if name in derived_here:
            spec = DERIVED[name]
            values = []
            for owner, attribute in spec["reads"]:
                values.append(_read(database, owner, object_name, attribute))
            if any(_is_blank(value) for value in values):
                missing.append(name)
                continue
            raw = spec["compute"](*values)
            if _is_blank(raw):
                missing.append(name)
                continue
            unit_code = spec["unit_code"]
            rows.append(
                _row(
                    name,
                    spec["label"],
                    raw,
                    unit_code,
                    _display_value(database, raw, unit_code),
                    derived=True,
                    formula=spec["formula"],
                )
            )
            continue

        if name not in available:
            missing.append(name)
            continue
        entry = catalog.lookup(class_name, name)
        assert entry is not None
        raw = _read(database, class_name, object_name, entry["attribute"])
        if _is_blank(raw):
            missing.append(name)
            continue
        unit_code = entry["unit_code"]
        rows.append(
            _row(
                name,
                entry["label"],
                raw,
                unit_code,
                _display_value(database, raw, unit_code),
                derived=False,
            )
        )
    if missing and not rows:
        raise LookupError(
            f"None of the requested properties could be read from "
            f"{class_name} '{object_name}'. Not available: {', '.join(missing)}."
        )
    for row in rows:
        row["unavailable"] = missing
    if unit_map:
        # A conversion error is reported rather than raised, so one
        # impossible unit does not lose the rest of the result.
        rows, errors = units.convert_many(rows, unit_map)
        for row in rows:
            row["unit_errors"] = errors
    return rows


def _worker_main(request: dict[str, Any], result_queue: Any) -> None:
    """Open the case in this process, run the lookup, and post the result."""
    from .jobs import ensure_com_environment
    from .legacy_extractors import ensure_examples_path

    ensure_com_environment()
    ensure_examples_path()
    import importlib

    p2com = importlib.import_module("P2com")
    database = None
    server = None
    try:
        database, server = p2com.instantiate_P2DB(request["pr1_path"])
        if database is None:
            raise LookupError(
                "PRO/II could not open the case. The .pr1, .pr2 and .pr3 may be "
                "from different saves; re-save the case from PRO/II."
            )
        action = request["action"]
        if action == "classes":
            result = list_classes(database)
        elif action == "objects":
            result = list_objects(database, request["class_name"])
        elif action == "stream":
            result = read_stream(database, request["object_name"], request.get("units"))
        else:
            result = read_properties(
                database,
                request["class_name"],
                request["object_name"],
                request.get("properties"),
                request.get("units"),
            )
        result_queue.put({"ok": True, "result": result})
    except Exception as error:  # noqa: BLE001 - reported to the caller as data
        result_queue.put({"ok": False, "error": f"{type(error).__name__}: {error}"})
    finally:
        try:
            database = None
            if server is not None:
                p2com.cleanup_P2DB(None, server)
        except Exception:  # noqa: BLE001, S110 - best-effort COM cleanup
            pass


def run_lookup(
    pr1_path: str,
    action: str,
    class_name: str | None = None,
    object_name: str | None = None,
    properties: list[str] | None = None,
    timeout_seconds: float = DEFAULT_TIMEOUT_SECONDS,
    unit_map: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Run one lookup in a worker process and return its result.

    The case is copied to a temporary folder first so PRO/II cannot modify the
    user's files, and the worker is terminated if it exceeds the timeout.
    """
    source = Path(pr1_path).expanduser()
    if not source.is_file():
        raise LookupError(f"Simulation file does not exist: {source}")

    context = multiprocessing.get_context("spawn")
    result_queue: Any = context.Queue()
    directory = tempfile.mkdtemp(prefix="proii-lookup-")
    try:
        working = copy_simulation_triplet(source, directory)
        request = {
            "pr1_path": str(working),
            "action": action,
            "class_name": class_name,
            "object_name": object_name,
            "properties": properties,
            "units": unit_map,
        }
        worker = context.Process(target=_worker_main, args=(request, result_queue))
        worker.start()
        try:
            outcome = result_queue.get(timeout=timeout_seconds)
        except queue.Empty as error:
            raise LookupError(
                f"PRO/II did not answer within {timeout_seconds:.0f} seconds. "
                "The worker was terminated."
            ) from error
        finally:
            # Terminate first: a worker blocked in a COM call will not exit on
            # its own, and join() alone would wait forever.
            if worker.is_alive():
                worker.terminate()
            worker.join(timeout=5)
    finally:
        remove_directory_with_retry(directory)
    if not outcome.get("ok"):
        raise LookupError(outcome.get("error", "Lookup failed."))
    return {"case": source.stem, "result": outcome["result"]}
