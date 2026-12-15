"""Tests for parsing the PRO/II COM reference tables."""

from __future__ import annotations

from proii_com_mcp import manual_catalog as mc


def _section(*lines: str) -> str:
    return "\n".join(lines)


HEADER = "| Property | Attribute Name | Index | Units | Type | Description |"
SEPARATOR = "|---|---|---|---|---|---|"


def test_parses_a_standard_table():
    text = _section(
        HEADER,
        SEPARATOR,
        "| Pressure | PressIn | | PRES | Real | |",
        "| Efficiency | EffIn | | FRAC | Real | Pump efficiency |",
    )

    rows = mc.parse_section(text, "013-pump-input-data")

    assert [r.attribute for r in rows] == ["PressIn", "EffIn"]
    assert rows[0].unit_code == "PRES"
    assert rows[0].value_type == "Real"


def test_skips_section_heading_rows_and_tracks_the_class():
    text = _section(
        HEADER,
        SEPARATOR,
        "| Products, Class = Pump | Products, Class = Pump | Products, Class = Pump |"
        " Products, Class = Pump | Products, Class = Pump | Products, Class = Pump |",
        "| Number of products | CurrentProducts | | | Int | |",
    )

    rows = mc.parse_section(text, "013-pump-input-data")

    assert [r.attribute for r in rows] == ["CurrentProducts"]
    assert rows[0].class_name == "Pump"


def test_follows_a_class_change_at_a_markdown_heading():
    """A class can change between tables, not only inside one.

    Missing this attributed every bulk stream property to ``Stream``, where
    none of them can be read.
    """
    text = _section(
        "Read an attribute: StreamObject.GetAttribute(AttributeName, Index)",
        "",
        HEADER,
        SEPARATOR,
        "| Temperature | Temperature | | TEMP | Real | |",
        "",
        "## Bulk Total Stream Properties, Class = SrBulkProp",
        "",
        "| Molecular weight | BulkMwOfPhase | | | Real | |",
        SEPARATOR,
        "| Acentric factor | BulkAccenFactor | | | Real | |",
    )

    rows = mc.parse_section(text, "010-stream-calculated-data")

    by_attribute = {r.attribute: r.class_name for r in rows}
    assert by_attribute["Temperature"] == "Stream"
    assert by_attribute["BulkMwOfPhase"] == "SrBulkProp"


def test_reads_a_table_that_lost_its_header_row():
    """Some tables start directly with data; the first row must not be lost."""
    text = _section(
        "| Molecular weight | BulkMwOfPhase | | | Real | |",
        SEPARATOR,
        "| Acentric factor | BulkAccenFactor | | | Real | |",
    )

    rows = mc.parse_section(text, "010-stream-calculated-data")

    assert [r.attribute for r in rows] == ["BulkMwOfPhase", "BulkAccenFactor"]


def test_rejoins_an_identifier_split_by_a_space():
    text = _section(
        HEADER,
        SEPARATOR,
        "| Calculated pressure drop | ReactorPresDropC alc | | PDIF | Real | |",
    )

    rows = mc.parse_section(text, "041-equreactor-calculated-properties")

    assert rows[0].attribute == "ReactorPresDropCalc"
    assert "rejoined split identifier" in rows[0].repairs


def test_does_not_rejoin_prose_into_a_fake_identifier():
    """A description is several words and must stay recognisable as prose."""
    text = _section(
        HEADER,
        SEPARATOR,
        "| Number of feeds | Number of feeds | | | Int | |",
    )

    rows = mc.parse_section(text, "013-pump-input-data")

    assert rows[0].attribute == "Number of feeds"


def test_splits_a_merged_header_cell():
    text = _section(
        "| Property | Attribute Name | Index Units | Type | Description |",
        "|---|---|---|---|---|",
        "| Duty | DutyCalc | | DUTY | Real | |",
    )

    rows = mc.parse_section(text, "029-hx-input-data")

    assert rows[0].attribute == "DutyCalc"


def test_ignores_a_table_that_is_not_an_attribute_table():
    text = _section(
        "| Unit-of-Measure Class | Code | Order |",
        "|---|---|---|",
        "| Temperature | TEMP | 1 |",
    )

    assert mc.parse_section(text, "006-unit-of-measure-codes") == []


def test_unknown_unit_code_is_flagged_and_dropped():
    text = _section(
        HEADER,
        SEPARATOR,
        "| Density | BulkDensityStd | | DENS | Real | |",
    )

    rows = mc.parse_section(text, "010-stream-calculated-data")

    assert rows[0].unit_code == ""
    assert any("unknown unit code" in repair for repair in rows[0].repairs)


def test_candidates_by_class_keeps_the_first_occurrence():
    first = mc.AttributeCandidate("a", "Pump", "Pressure", "PressIn", "", "PRES", "Real", "")
    duplicate = mc.AttributeCandidate("b", "Pump", "Inlet pressure", "PressIn", "", "", "", "")

    grouped = mc.candidates_by_class([first, duplicate])

    assert len(grouped["Pump"]) == 1
    assert grouped["Pump"][0].property_label == "Pressure"
