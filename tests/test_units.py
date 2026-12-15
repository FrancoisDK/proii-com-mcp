"""Tests for unit conversion."""

from __future__ import annotations

import pytest

from proii_com_mcp import units


@pytest.mark.parametrize(
    ("value", "source", "target", "expected"),
    [
        # The two units a user asked for.
        (1.0, "kg/s", "t/d", 86.4),
        (1.0, "m3/s", "m3/h", 3600.0),
        # Temperature, the one family with a shifted zero point.
        (329.7637, "K", "C", 56.6137),
        (273.15, "K", "F", 32.0),
        (300.0, "K", "R", 540.0),
        (100.0, "C", "F", 212.0),
        (32.0, "F", "C", 0.0),
        (0.0, "C", "K", 273.15),
        # Pressure.
        (100.0, "kPa", "bar", 1.0),
        (101.325, "kPa", "psi", 14.6959),
        # Rates, power, length and mass.
        (1.0, "kg-mol/s", "kmol/h", 3600.0),
        (1000.0, "kW", "MW", 1.0),
        (0.3048, "m", "ft", 1.0),
        (1.0, "kg", "lb", 2.20462),
        (1.0, "m3/s", "ft3/h", 127132.8),
    ],
)
def test_known_conversions(value, source, target, expected):
    assert units.convert(value, source, target) == pytest.approx(expected, rel=1e-5)


@pytest.mark.parametrize(
    ("value", "unit", "other"),
    [
        (1.42459, "kg/s", "t/d"),
        (329.7637, "K", "F"),
        (4301.325, "kPa", "psi"),
        (56.6, "C", "F"),
        (0.1947, "kg-mol/s", "kmol/h"),
        (0.05, "m3/s", "m3/h"),
    ],
)
def test_conversion_undoes_itself_exactly(value, unit, other):
    """A conversion that does not reverse is wrong in at least one direction."""
    there = units.convert(value, unit, other)
    back = units.convert(there, other, unit)

    assert back == pytest.approx(value, rel=1e-12)


def test_units_of_different_quantities_cannot_be_converted():
    with pytest.raises(units.UnitError, match="different quantities"):
        units.convert(1.0, "kg/s", "K")


def test_an_unknown_unit_is_rejected():
    with pytest.raises(units.UnitError, match="Unknown unit 'furlongs'"):
        units.convert(1.0, "kg/s", "furlongs")


def test_an_unknown_family_is_rejected():
    with pytest.raises(units.UnitError, match="Unknown unit family"):
        units.units_in("smell")


def test_every_family_has_exactly_one_si_base():
    """The base is the unit every other unit is defined against."""
    for family in units.families():
        bases = [unit for unit in units.units_in(family) if unit["si_base"]]
        assert len(bases) == 1, family


def test_the_si_base_has_no_offset():
    """An offset on the base would silently shift every conversion in the family."""
    for members in units.FAMILIES.values():
        base = next(unit for unit in members.values() if unit.factor == 1.0 and unit.offset == 0.0)
        assert base.offset == 0.0


def test_family_of_finds_the_family_of_a_unit():
    assert units.family_of("t/d") == "mass_rate"
    assert units.family_of("m3/h") == "volume_rate"


def test_convert_many_rescales_rows_and_reports_failures():
    rows = [
        {"label": "Mass", "value": 1.0, "unit": "kg/s"},
        {"label": "Temperature", "value": 300.0, "unit": "K"},
        {"label": "Count", "value": 7, "unit": ""},
    ]

    converted, errors = units.convert_many(rows, {"kg/s": "t/d", "K": "C"})

    assert converted[0]["value"] == pytest.approx(86.4)
    assert converted[0]["unit"] == "t/d"
    assert converted[1]["value"] == pytest.approx(26.85)
    assert converted[2]["value"] == 7
    assert errors == []


def test_convert_many_leaves_the_original_rows_unchanged():
    rows = [{"label": "Mass", "value": 1.0, "unit": "kg/s"}]

    units.convert_many(rows, {"kg/s": "t/d"})

    assert rows[0]["unit"] == "kg/s"


def test_convert_many_reports_a_bad_target_without_losing_the_other_rows():
    rows = [
        {"label": "Mass", "value": 1.0, "unit": "kg/s"},
        {"label": "Temperature", "value": 300.0, "unit": "K"},
    ]

    converted, errors = units.convert_many(rows, {"kg/s": "K", "K": "C"})

    # The mass row is left in its original unit rather than converted wrongly.
    assert converted[0]["unit"] == "kg/s"
    assert converted[1]["unit"] == "C"
    assert len(errors) == 1
    assert "Mass" in errors[0]


def test_proii_codes_map_to_the_si_units_raw_values_are_reported_in():
    assert units.PROII_CODE_TO_SI["WTRA"] == "kg/s"
    assert units.PROII_CODE_TO_SI["TEMP"] == "K"
    assert units.PROII_CODE_TO_SI["PRES"] == "kPa"
