"""Tests for the live property lookup, using a stand-in COM database."""

from __future__ import annotations

import math

import pytest

from proii_com_mcp import catalog, lookup


class _FakeDatabase:
    """Implements the few COM calls the lookup makes, with fixed values."""

    def __init__(
        self,
        objects: dict[str, list[str]],
        values: dict[tuple[str, str, str], object],
        arrays: dict | None = None,
        components: dict | None = None,
    ):
        self._objects = objects
        self._values = values
        self._arrays = arrays or {}
        self._components = components or {}

    def GetObjectCount(self, class_name: str) -> int:
        return len(self._objects.get(class_name, []))

    def GetObjectNames(self, class_name: str, index: int) -> str:
        return self._objects[class_name][index]

    def ActivateObject(self, class_name: str, object_name: str):
        if class_name == "CompCalc":
            return _FakeObject(self._values, class_name, object_name, components=self._components)
        if object_name in self._objects.get(class_name, []):
            return _FakeObject(self._values, class_name, object_name, arrays=self._arrays)
        return None

    def ConvertValue(self, value, unit_code, source, target):
        # A stand-in for PRO/II's conversion: kelvin to celsius, and a fixed
        # factor for everything else, so tests can tell the two values apart.
        if unit_code == "TEMP":
            return value - 273.15
        return value * 10.0


class _FakeObject:
    def __init__(self, values, class_name, object_name, arrays=None, components=None):
        self._values = values
        self._class = class_name
        self._name = object_name
        self._arrays = arrays or {}
        self._components = components or {}

    def GetAttribute(self, attribute: str, index=None):
        # Like the real server, an index of -1 returns a whole array.
        if self._class == "CompCalc":
            return self._components.get(attribute, ()) if index == -1 else None
        if index == -1:
            return self._arrays.get((self._class, self._name, attribute), ())
        return self._values.get((self._class, self._name, attribute))


def _database(overrides: dict | None = None) -> _FakeDatabase:
    values = {
        ("Stream", "FEED", "Temperature"): 350.0,
        ("Stream", "FEED", "Pressure"): 5000.0,
        ("Stream", "FEED", "TotalMolarRate"): 2.0,
        ("Stream", "FEED", "InertWeightRate"): 0.0,
        ("SrBulkProp", "FEED", "BulkMwOfPhase"): 18.0,
        ("Stream", "EMPTY", "Temperature"): None,
    }
    if overrides:
        values.update(overrides)
    return _FakeDatabase({"Stream": ["FEED", "EMPTY"], "SrBulkProp": ["FEED"]}, values)


def test_reads_a_verified_attribute_with_raw_and_display_values():
    rows = lookup.read_properties(_database(), "Stream", "FEED", ["Temperature"])

    assert len(rows) == 1
    row = rows[0]
    assert row["value"] == 350.0
    assert row["unit"] == "K"
    assert row["display_value"] == pytest.approx(76.85)
    assert row["derived"] is False


def test_pressure_is_reported_in_kilopascals():
    """Raw values are SI, so a pressure is kPa rather than an unnamed code."""
    row = lookup.read_properties(_database(), "Stream", "FEED", ["Pressure"])[0]

    assert row["value"] == 5000.0
    assert row["unit"] == "kPa"


def test_mass_rate_is_derived_from_molar_rate_and_molecular_weight():
    """PRO/II exposes no stream mass rate, so it is computed as in stream.py."""
    row = lookup.read_properties(_database(), "Stream", "FEED", ["mass_rate"])[0]

    assert row["value"] == pytest.approx(36.0)
    assert row["unit"] == "kg/s"
    assert row["derived"] is True
    assert "TotalMolarRate" in row["formula"]


def test_a_blank_value_is_reported_as_unavailable():
    """A property with no value is not returned as null; it is named as missing."""
    with pytest.raises(lookup.LookupError, match="Not available: Temperature"):
        lookup.read_properties(_database(), "Stream", "EMPTY", ["Temperature"])


def test_a_blank_property_is_listed_as_unavailable_beside_the_others():
    database = _database({("Stream", "FEED", "Pressure"): None})

    rows = lookup.read_properties(database, "Stream", "FEED", ["Temperature", "Pressure"])

    assert [row["property"] for row in rows] == ["Temperature"]
    assert rows[0]["unavailable"] == ["Pressure"]


def test_an_unverified_property_is_rejected():
    with pytest.raises(lookup.LookupError, match="TotalMassRate"):
        lookup.read_properties(_database(), "Stream", "FEED", ["TotalMassRate"])


def test_a_class_with_no_verified_attributes_is_rejected():
    with pytest.raises(lookup.LookupError, match="has no verified attributes"):
        lookup.read_properties(_database(), "NoSuchClass", "FEED")


def test_an_object_that_does_not_exist_is_rejected():
    with pytest.raises(lookup.LookupError, match="could not open"):
        lookup.read_properties(_database(), "Stream", "MISSING", ["Temperature"])


def test_reading_every_attribute_skips_blank_ones():
    rows = lookup.read_properties(_database(), "Stream", "FEED")

    names = {row["property"] for row in rows}
    assert "Temperature" in names
    assert "Pressure" in names
    # Attributes with no value are left out rather than returned as null.
    assert all(row["value"] is not None for row in rows)


def test_nan_is_treated_as_blank():
    database = _database({("Stream", "FEED", "Temperature"): math.nan})

    with pytest.raises(lookup.LookupError):
        lookup.read_properties(database, "Stream", "FEED", ["Temperature"])


def test_list_classes_counts_objects_and_attributes():
    rows = lookup.list_classes(_database())

    stream = next(row for row in rows if row["class"] == "Stream")
    assert stream["object_count"] == 2
    assert stream["attribute_count"] == len(catalog.attributes_for("Stream"))
    # A class with objects sorts above one without.
    assert rows[0]["object_count"] >= rows[-1]["object_count"]


def test_list_objects_returns_every_name():
    assert lookup.list_objects(_database(), "Stream") == ["FEED", "EMPTY"]


def test_list_objects_rejects_an_unknown_class():
    class _RaisesOnCount(_FakeDatabase):
        def GetObjectCount(self, class_name: str) -> int:
            raise RuntimeError("no such class")

    with pytest.raises(lookup.LookupError, match="does not recognise"):
        lookup.list_objects(_RaisesOnCount({}, {}), "NoSuchClass")


def test_a_missing_file_is_rejected_before_any_worker_starts(tmp_path):
    with pytest.raises(lookup.LookupError, match="does not exist"):
        lookup.run_lookup(str(tmp_path / "missing.pr1"), "classes")


def test_the_catalog_only_holds_verified_entries():
    """The generated catalog must stay consistent with its own helpers."""
    for (owner, attribute), (unit, _type, _label) in catalog.ATTRIBUTES.items():
        assert catalog.lookup(owner, attribute)["attribute"] == attribute
        assert unit == "" or unit in catalog.UNIT_CODES
    assert set(catalog.classes()) == {owner for owner, _ in catalog.ATTRIBUTES}


def test_the_stream_mass_rate_is_not_in_the_catalog():
    """PRO/II returns None for it, so it must be derived rather than read."""
    assert catalog.lookup("Stream", "TotalMassRate") is None
    assert "mass_rate" in lookup.DERIVED


def _stream_database() -> _FakeDatabase:
    values = {
        ("Stream", "FEED", "Temperature"): 300.0,
        ("Stream", "FEED", "Pressure"): 1000.0,
        ("Stream", "FEED", "TotalMolarRate"): 2.0,
        ("Stream", "FEED", "InertWeightRate"): 0.0,
        ("Stream", "FEED", "VaporFraction"): 0.75,
        ("Stream", "FEED", "LiquidFraction"): 0.25,
        ("SrBulkProp", "FEED", "BulkMwOfPhase"): 20.0,
        ("SrBulkProp", "FEED", "VapMoleRate"): 1.5,
        ("SrBulkProp", "FEED", "VapMwOfPhase"): 18.0,
        ("SrBulkProp", "FEED", "LiqMoleRate"): 0.5,
    }
    arrays = {
        ("Stream", "FEED", "TotalComposition"): (0.6, 0.4, 0.0),
        ("Stream", "FEED", "VaporComposition"): (0.8, 0.2, 0.0),
        ("Stream", "FEED", "LiquidComposition"): (0.2, 0.8, 0.0),
    }
    components = {"ComponentId": ("H2", "H2O", "N2"), "MolWeight": (2.0, 18.0, 28.0)}
    return _FakeDatabase({"Stream": ["FEED"], "SrBulkProp": ["FEED"]}, values, arrays, components)


def test_stream_returns_overall_values_and_phase_fractions():
    result = lookup.read_stream(_stream_database(), "FEED")

    assert result["stream"] == "FEED"
    assert result["fractions"] == {"vapor": 0.75, "liquid": 0.25, "water": None, "solid": None}
    assert {row["property"] for row in result["overall"]} >= {"Temperature", "Pressure", "mass_rate"}


def test_stream_overall_table_holds_no_composition_arrays():
    """Read as a single value an array returns its first element, which is
    not a property; the composition belongs in the per-phase tables."""
    result = lookup.read_stream(_stream_database(), "FEED")

    names = {row["property"] for row in result["overall"]}
    assert not names & {"TotalComposition", "VaporComposition", "LiquidComposition", "SolidComposition"}


def test_stream_composition_is_broken_down_by_component():
    result = lookup.read_stream(_stream_database(), "FEED")

    vapor = result["phases"]["vapor"]["composition"]
    assert [row["component"] for row in vapor] == ["H2", "H2O"]
    assert vapor[0]["mole_fraction"] == 0.8
    assert vapor[0]["molecular_weight"] == 2.0
    # A component with no presence in the phase is left out.
    assert "N2" not in {row["component"] for row in vapor}


def test_stream_reports_the_composition_sum():
    result = lookup.read_stream(_stream_database(), "FEED")

    assert result["phases"]["vapor"]["composition_sum"] == pytest.approx(1.0)
    assert result["phases"]["liquid"]["composition_sum"] == pytest.approx(1.0)


def test_stream_phase_properties_are_split_by_phase():
    result = lookup.read_stream(_stream_database(), "FEED")

    vapor_names = {row["property"] for row in result["phases"]["vapor"]["properties"]}
    liquid_names = {row["property"] for row in result["phases"]["liquid"]["properties"]}
    assert "VapMoleRate" in vapor_names and "VapMoleRate" not in liquid_names
    assert "LiqMoleRate" in liquid_names and "LiqMoleRate" not in vapor_names


def test_stream_phase_properties_put_flow_rate_first():
    result = lookup.read_stream(_stream_database(), "FEED")

    assert result["phases"]["vapor"]["properties"][0]["property"] == "VapMoleRate"


def test_stream_leaves_out_a_property_with_no_value():
    """An all-vapour stream has no liquid molecular weight; it is not reported as zero."""
    database = _stream_database()
    database._values.pop(("SrBulkProp", "FEED", "LiqMoleRate"))

    result = lookup.read_stream(database, "FEED")

    assert result["phases"]["liquid"]["properties"] == []


def test_stream_needs_a_component_list():
    class _NoComponents(_FakeDatabase):
        def ActivateObject(self, class_name, object_name):
            return None if class_name == "CompCalc" else super().ActivateObject(class_name, object_name)

    database = _stream_database()
    database._components = {}

    class _NoComponents(_FakeDatabase):
        def ActivateObject(self, class_name, object_name):
            return None if class_name == "CompCalc" else super().ActivateObject(class_name, object_name)

    with pytest.raises(lookup.LookupError, match="component list"):
        lookup.read_stream(_NoComponents(database._objects, database._values, database._arrays), "FEED")


def test_a_gauge_display_value_is_flagged():
    """A pressure converts on a gauge basis, so the reader must be told."""
    row = lookup.read_properties(_database(), "Stream", "FEED", ["Pressure"])[0]

    assert row["display_is_gauge"] is True


def test_a_non_gauge_display_value_is_not_flagged():
    row = lookup.read_properties(_database(), "Stream", "FEED", ["Temperature"])[0]

    assert row["display_is_gauge"] is False


def test_a_units_map_converts_matching_rows():
    """Any unit can be requested, so a new unit needs no code change."""
    rows = lookup.read_properties(
        _database(), "Stream", "FEED", ["Temperature", "Pressure"],
        unit_map={"K": "C", "kPa": "bar"},
    )

    by_name = {row["property"]: row for row in rows}
    assert by_name["Temperature"]["value"] == pytest.approx(76.85)
    assert by_name["Temperature"]["unit"] == "C"
    assert by_name["Pressure"]["value"] == pytest.approx(50.0)
    assert by_name["Pressure"]["unit"] == "bar"


def test_mass_rate_can_be_shown_in_tonnes_per_day():
    row = lookup.read_properties(
        _database(), "Stream", "FEED", ["mass_rate"], unit_map={"kg/s": "t/d"}
    )[0]

    # The stand-in gives a mass rate of 36 kg/s, which is 3110.4 t/d.
    assert row["value"] == pytest.approx(36.0 * 86.4)
    assert row["unit"] == "t/d"


def test_an_impossible_conversion_is_reported_not_raised():
    rows = lookup.read_properties(
        _database(), "Stream", "FEED", ["Temperature"], unit_map={"K": "kg/s"}
    )

    # The row keeps its original unit and the error is attached to it.
    assert rows[0]["unit"] == "K"
    assert rows[0]["value"] == 350.0
    assert len(rows[0]["unit_errors"]) == 1


def test_a_units_map_applies_to_every_phase_of_a_stream():
    result = lookup.read_stream(_stream_database(), "FEED", unit_map={"kg-mol/s": "kmol/h"})

    vapor = {row["property"]: row for row in result["phases"]["vapor"]["properties"]}
    assert vapor["VapMoleRate"]["unit"] == "kmol/h"
    assert vapor["VapMoleRate"]["value"] == pytest.approx(1.5 * 3600)


def test_standard_volume_rate_is_derived_from_mass_rate_and_density():
    """PRO/II exposes no stream volume rate, so it is mass rate over density."""
    database = _database({("SrBulkProp", "FEED", "BulkDensityStd"): 720.0})

    row = lookup.read_properties(database, "Stream", "FEED", ["std_volume_rate"])[0]

    # 36 kg/s at 720 kg/m3 is 0.05 m3/s.
    assert row["value"] == pytest.approx(0.05)
    assert row["unit"] == "m3/s"


def test_standard_volume_rate_is_unavailable_without_a_density():
    database = _database({("SrBulkProp", "FEED", "BulkDensityStd"): 0.0})

    with pytest.raises(lookup.LookupError, match="std_volume_rate"):
        lookup.read_properties(database, "Stream", "FEED", ["std_volume_rate"])


def test_standard_volume_rate_can_be_shown_in_cubic_metres_per_hour():
    database = _database({("SrBulkProp", "FEED", "BulkDensityStd"): 720.0})

    row = lookup.read_properties(
        database, "Stream", "FEED", ["std_volume_rate"], unit_map={"m3/s": "m3/h"}
    )[0]

    assert row["value"] == pytest.approx(180.0)
    assert row["unit"] == "m3/h"
