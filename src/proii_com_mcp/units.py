"""Convert between units of the same quantity.

PRO/II reports raw values in SI: kelvin, kilopascals, kilograms per second.
A user often wants another unit, such as tonnes per day or cubic metres per
hour. This module converts any value in a supported family to any other unit
in that family, so a new unit is a table entry rather than a code change.

Each unit is defined against its family's SI base by a factor and an offset.
The factor is the size of one unit in base units, so one t/d is 1/86.4 kg/s:

    base = (value - offset) / factor
    target value = base / target factor + target offset

Temperature is the one family with a non-zero offset, because a temperature
scale has a different zero point rather than a different size.

Every factor is checked against the pint library by ``tests/test_units_pint.py``.
A barrel is the 42 US gallon oil barrel, not the smaller beer barrel that pint
defines by default.
"""

from __future__ import annotations

from dataclasses import dataclass


class UnitError(ValueError):
    """Raised when a value cannot be converted to the requested unit."""


@dataclass(frozen=True)
class Unit:
    """One unit: how it relates to the SI base of its family."""

    symbol: str
    factor: float
    offset: float = 0.0
    name: str = ""


def _u(symbol: str, factor: float, offset: float = 0.0, name: str = "") -> Unit:
    return Unit(symbol, factor, offset, name or symbol)


#: Unit families. The first unit of each is the SI base; its factor is 1.
FAMILIES: dict[str, dict[str, Unit]] = {
    "temperature": {
        "K": _u("K", 1.0, 0.0, "kelvin"),
        "C": _u("C", 1.0, 273.15, "degrees Celsius"),
        "F": _u("F", 5 / 9, 459.67, "degrees Fahrenheit"),
        "R": _u("R", 1 / 1.8, 0.0, "degrees Rankine"),
    },
    "pressure": {
        "kPa": _u("kPa", 1.0, name="kilopascal"),
        "Pa": _u("Pa", 0.001, name="pascal"),
        "MPa": _u("MPa", 1000.0, name="megapascal"),
        "bar": _u("bar", 100.0, name="bar"),
        "mbar": _u("mbar", 0.1, name="millibar"),
        "psi": _u("psi", 6.894757293168, name="pounds per square inch"),
        "atm": _u("atm", 101.325, name="standard atmosphere"),
        "kg/cm2": _u("kg/cm2", 98.0665, name="kilograms per square centimetre"),
    },
    "mass_rate": {
        "kg/s": _u("kg/s", 1.0, name="kilograms per second"),
        "kg/h": _u("kg/h", 1 / 3600, name="kilograms per hour"),
        "kg/d": _u("kg/d", 1 / 86400, name="kilograms per day"),
        "t/d": _u("t/d", 1 / 86.4, name="tonnes per day"),
        "t/h": _u("t/h", 1 / 3.6, name="tonnes per hour"),
        "lb/h": _u("lb/h", 1.259978805555556e-4, name="pounds per hour"),
        "lb/s": _u("lb/s", 0.45359237, name="pounds per second"),
    },
    "molar_rate": {
        "kg-mol/s": _u("kg-mol/s", 1.0, name="kilogram-moles per second"),
        "kmol/h": _u("kmol/h", 1 / 3600, name="kilogram-moles per hour"),
        "mol/s": _u("mol/s", 0.001, name="moles per second"),
        "lbmol/h": _u("lbmol/h", 0.45359237 / 3600, name="pound-moles per hour"),
    },
    "volume_rate": {
        "m3/s": _u("m3/s", 1.0, name="cubic metres per second"),
        "m3/h": _u("m3/h", 1 / 3600, name="cubic metres per hour"),
        "m3/d": _u("m3/d", 1 / 86400, name="cubic metres per day"),
        "L/s": _u("L/s", 0.001, name="litres per second"),
        "L/min": _u("L/min", 1 / 60000, name="litres per minute"),
        "ft3/h": _u("ft3/h", 7.865790719999999e-06, name="cubic feet per hour"),
        "bbl/d": _u("bbl/d", 1.840130728333333e-06, name="barrels per day"),
        "MMSCFD": _u("MMSCFD", 0.3277412799999999, name="million standard cubic feet per day"),
    },
    "volume": {
        "m3": _u("m3", 1.0, name="cubic metre"),
        "L": _u("L", 0.001, name="litre"),
        "ft3": _u("ft3", 0.028316846592, name="cubic foot"),
        "bbl": _u("bbl", 0.158987294928, name="barrel (42 US gallons)"),
        "gal": _u("gal", 0.003785411784, name="US gallon"),
    },
    "mass": {
        "kg": _u("kg", 1.0, name="kilogram"),
        "g": _u("g", 0.001, name="gram"),
        "t": _u("t", 1000.0, name="tonne"),
        "lb": _u("lb", 0.45359237, name="pound"),
    },
    "density": {
        "kg/m3": _u("kg/m3", 1.0, name="kilograms per cubic metre"),
        "g/cm3": _u("g/cm3", 1000.0, name="grams per cubic centimetre"),
        "kg/L": _u("kg/L", 1000.0, name="kilograms per litre"),
        "lb/ft3": _u("lb/ft3", 16.018463374, name="pounds per cubic foot"),
    },
    "energy_rate": {
        "kW": _u("kW", 1.0, name="kilowatt"),
        "W": _u("W", 0.001, name="watt"),
        "MW": _u("MW", 1000.0, name="megawatt"),
        "Btu/h": _u("Btu/h", 0.00029307111111111114, name="British thermal units per hour"),
        "MMBtu/h": _u("MMBtu/h", 293.0711111111111, name="million British thermal units per hour"),
    },
    "length": {
        "m": _u("m", 1.0, name="metre"),
        "mm": _u("mm", 0.001, name="millimetre"),
        "cm": _u("cm", 0.01, name="centimetre"),
        "ft": _u("ft", 0.3048, name="foot"),
        "in": _u("in", 0.0254, name="inch"),
    },
    "area": {
        "m2": _u("m2", 1.0, name="square metre"),
        "cm2": _u("cm2", 1e-4, name="square centimetre"),
        "ft2": _u("ft2", 0.09290304, name="square foot"),
        "in2": _u("in2", 6.4516e-4, name="square inch"),
    },
    "enthalpy": {
        "kJ/kg": _u("kJ/kg", 1.0, name="kilojoules per kilogram"),
        "J/kg": _u("J/kg", 0.001, name="joules per kilogram"),
        "Btu/lb": _u("Btu/lb", 2.326000324917282, name="British thermal units per pound"),
    },
    "heat_capacity": {
        "kJ/kg-K": _u("kJ/kg-K", 1.0, name="kilojoules per kilogram kelvin"),
        "J/kg-K": _u("J/kg-K", 0.001, name="joules per kilogram kelvin"),
        "Btu/lb-F": _u("Btu/lb-F", 4.186800584851107, name="British thermal units per pound degree Fahrenheit"),
    },
    "viscosity": {
        "Pa-s": _u("Pa-s", 1.0, name="pascal second"),
        "cP": _u("cP", 0.001, name="centipoise"),
        "lb/ft-s": _u("lb/ft-s", 1.4881639436, name="pounds per foot second"),
    },
    "time": {
        "s": _u("s", 1.0, name="second"),
        "min": _u("min", 60.0, name="minute"),
        "h": _u("h", 3600.0, name="hour"),
        "d": _u("d", 86400.0, name="day"),
    },
}

#: Look up a unit symbol without knowing its family.
_BY_SYMBOL: dict[str, tuple[str, Unit]] = {}
for _family, _units in FAMILIES.items():
    for _symbol, _unit in _units.items():
        _BY_SYMBOL.setdefault(_symbol, (_family, _unit))

#: PRO/II unit codes, as used in the manual's reference tables, mapped to the
#: SI unit that raw values are reported in.
PROII_CODE_TO_SI = {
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
    "AREA": "m2",
    "FARE": "m2",
    "LIQV": "m3",
    "VAPV": "m3",
    "LDEN": "kg/m3",
    "VDEN": "kg/m3",
    "PDEN": "kg/m3",
    "DEN": "kg/m3",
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
    "MW": "kg/kg-mol",
}


def families() -> list[str]:
    """Return every unit family the server can convert within."""
    return sorted(FAMILIES)


def units_in(family: str) -> list[dict[str, object]]:
    """Return every unit in a family, with its symbol and full name."""
    if family not in FAMILIES:
        raise UnitError(f"Unknown unit family {family!r}. Known: {', '.join(sorted(FAMILIES))}.")
    return [
        {"symbol": unit.symbol, "name": unit.name, "si_base": unit.factor == 1.0 and unit.offset == 0.0}
        for unit in FAMILIES[family].values()
    ]


def family_of(symbol: str) -> str:
    """Return the family a unit belongs to."""
    if symbol not in _BY_SYMBOL:
        known = ", ".join(sorted(_BY_SYMBOL))
        raise UnitError(f"Unknown unit {symbol!r}. Known units: {known}.")
    return _BY_SYMBOL[symbol][0]


def convert(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a value between two units of the same family.

    The value is first expressed in the family's SI base and then rescaled, so
    any two units in a family can be converted without a table of every pair.
    """
    if from_unit not in _BY_SYMBOL:
        raise UnitError(f"Unknown unit {from_unit!r}.")
    if to_unit not in _BY_SYMBOL:
        raise UnitError(f"Unknown unit {to_unit!r}.")
    source_family, source = _BY_SYMBOL[from_unit]
    target_family, target = _BY_SYMBOL[to_unit]
    if source_family != target_family:
        raise UnitError(
            f"Cannot convert {from_unit} to {to_unit}: they measure different "
            f"quantities ({source_family} and {target_family})."
        )
    # A unit's factor is how many base units one of its units contains, and
    # its offset is the reading at absolute zero on its own scale. The offset
    # is added when leaving a scale and subtracted when entering one, so the
    # conversion is the same in both directions: 56.6 C is 329.75 K, and
    # 329.75 K is 56.6 C.
    base = (value + source.offset) * source.factor
    return (base / target.factor) - target.offset


def convert_many(
    rows: list[dict[str, object]], unit_map: dict[str, str]
) -> tuple[list[dict[str, object]], list[str]]:
    """Convert the values in lookup rows to the units named in ``unit_map``.

    ``unit_map`` maps a unit symbol, such as ``"kg/s"``, to the unit its values
    should be shown in, such as ``"t/d"``. Rows whose unit is not in the map
    are returned unchanged. Returns the converted rows and the list of
    conversions that could not be performed, so one bad unit does not lose
    the rest of the result.
    """
    converted: list[dict[str, object]] = []
    errors: list[str] = []
    for row in rows:
        row = dict(row)
        unit = str(row.get("unit") or "")
        target = unit_map.get(unit)
        value = row.get("value")
        if target and isinstance(value, (int, float)) and not isinstance(value, bool):
            try:
                row["value"] = convert(float(value), unit, target)
                row["unit"] = target
            except UnitError as error:
                errors.append(f"{row.get('label') or row.get('property')}: {error}")
        converted.append(row)
    return converted, errors
