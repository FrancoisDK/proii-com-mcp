"""Tests for building HTML reports from tool results."""

from __future__ import annotations

import html
import re
from pathlib import Path

import pytest

from proii_com_mcp import reports


def _strip(document: str) -> str:
    """Return the document without tags, for content assertions."""
    return html.unescape(re.sub(r"<[^>]+>", " ", document))


def _lookup_rows() -> list[dict]:
    return [
        {
            "property": "Temperature",
            "label": "Temperature",
            "value": 329.7637320676028,
            "unit": "K",
            "display_value": 56.613731384277344,
            "display_unit_code": "TEMP",
            "derived": False,
        },
        {
            "property": "mass_rate",
            "label": "Mass flow rate",
            "value": 1.4245949178896555,
            "unit": "kg/s",
            "display_value": 123.08499908447266,
            "display_unit_code": "WTRA",
            "derived": True,
        },
    ]


def test_report_is_a_complete_html_document():
    document = reports.render_report("RGCI properties", [{"title": "Stream", "rows": _lookup_rows()}])

    assert document.startswith("<!doctype html>")
    assert "<title>RGCI properties</title>" in document
    # The style is embedded so the file is self-contained.
    assert "<style>" in document
    assert "src=" not in document and "href=" not in document


def test_numbers_are_shown_with_readable_precision():
    """Six significant digits are shown; the rest is float noise."""
    document = reports.render_report("Values", [{"title": "T", "rows": _lookup_rows()}])

    assert ">329.764</span>" in document
    assert ">1.42459</span>" in document
    # The full-precision value appears only in the tooltip, never as the text.
    assert ">329.7637320676028<" not in document


def test_the_exact_value_is_kept_in_a_tooltip():
    """Rounding the display must not lose the value that was read."""
    document = reports.render_report("Values", [{"title": "T", "rows": _lookup_rows()}])

    assert 'title="329.7637320676028"' in document
    assert 'title="1.4245949178896555"' in document


def test_a_number_that_needs_no_rounding_has_no_tooltip():
    document = reports.render_report("Whole", [{"title": "T", "rows": [{"n": 42}]}])

    assert ">42<" in document
    assert "title=" not in document


def test_lookup_table_shows_units_and_marks_derived_values():
    document = reports.render_report(
        "RGCI", [{"title": "Stream RGCI", "rows": _lookup_rows(), "kind": "lookup"}]
    )

    assert "kg/s" in document
    assert "K" in document
    assert 'class="tag derived"' in document
    assert "Value (SI)" in document
    assert "Case display value" in document


def test_plain_table_renders_every_column_in_order():
    rows = [{"case": "HMB", "value": 1.5}, {"case": "C1", "value": 2.5, "extra": "x"}]

    document = reports.render_report("Runs", [{"title": "Cases", "rows": rows}])

    text = _strip(document)
    assert text.index("case") < text.index("value") < text.index("extra")
    assert "HMB" in text and "C1" in text


def test_plain_table_right_aligns_numeric_columns():
    rows = [{"name": "A", "value": 1.0}, {"name": "B", "value": 2.0}]

    document = reports.render_report("Numbers", [{"title": "T", "rows": rows}])

    assert '<th scope="col" class="num">value</th>' in document


def test_text_is_escaped():
    document = reports.render_report(
        "<script>alert(1)</script>",
        [{"title": "<b>Table</b>", "rows": [{"name": "<img src=x onerror=alert(1)>"}]}],
    )

    assert "<script>alert(1)</script>" not in document
    assert "<img src=x" not in document
    assert "&lt;script&gt;" in document


def test_empty_rows_render_a_message():
    document = reports.render_report("Empty", [{"title": "Nothing", "rows": []}])

    assert "No rows were returned." in document


def test_a_report_needs_at_least_one_table():
    with pytest.raises(reports.ReportError, match="at least one table"):
        reports.render_report("Empty", [])


def test_each_table_needs_a_title():
    with pytest.raises(reports.ReportError, match="needs a title"):
        reports.render_report("Bad", [{"rows": [{"a": 1}]}])


def test_rows_must_be_a_list():
    with pytest.raises(reports.ReportError, match="not a list"):
        reports.render_report("Bad", [{"title": "T", "rows": {"a": 1}}])


def test_writing_twice_never_overwrites(tmp_path):
    first = reports.write_report("Same title", [{"title": "T", "rows": [{"a": 1}]}], directory=tmp_path)
    second = reports.write_report("Same title", [{"title": "T", "rows": [{"a": 2}]}], directory=tmp_path)

    assert first["path"] != second["path"]
    # The first file must still hold the first report's value.
    first_text = Path(first["path"]).read_text(encoding="utf-8")
    second_text = Path(second["path"]).read_text(encoding="utf-8")
    assert ">1<" in first_text
    assert ">2<" in second_text


def test_a_numeric_tooltip_cannot_inject_markup():
    """The tooltip is built from a number, so it holds no user-controlled text."""
    document = reports.render_report("T", [{"title": "T", "rows": [{"n": 1.5}]}])

    assert document.count("<span") == document.count("</span>")


def test_file_name_is_made_safe(tmp_path):
    result = reports.write_report(
        'RGCI: mass/flow & temperature?', [{"title": "T", "rows": [{"a": 1}]}], directory=tmp_path
    )

    assert re.fullmatch(r"[a-z0-9-]+-\d{8}-\d{6}(-\d+)?\.html", result["file"])
    assert result["url_path"] == f"/reports/{result['file']}"


def test_source_is_shown_in_the_header():
    document = reports.render_report(
        "T", [{"title": "T", "rows": [{"a": 1}]}], source="HMB.pr1"
    )

    assert "Source: HMB.pr1" in document


def test_report_directory_can_be_overridden(tmp_path, monkeypatch):
    monkeypatch.setenv("PROII_REPORTS_DIR", str(tmp_path / "elsewhere"))

    assert reports.reports_directory() == (tmp_path / "elsewhere").resolve()
    assert (tmp_path / "elsewhere").is_dir()


def _stream_result() -> dict:
    return {
        "stream": "FEED",
        "overall": [{"property": "Temperature", "label": "Temperature", "value": 300.0, "unit": "K"}],
        "fractions": {"vapor": 0.75, "liquid": 0.25, "water": None, "solid": None},
        "phases": {
            "vapor": {
                "properties": [{"property": "VapMoleRate", "label": "Mole flow rate", "value": 1.5, "unit": "kg-mol/s"}],
                "composition": [
                    {"component": "H2", "mole_fraction": 0.8, "molecular_weight": 2.0},
                    {"component": "H2O", "mole_fraction": 0.2, "molecular_weight": 18.0},
                ],
                "composition_sum": 1.0,
            },
            "liquid": {"properties": [], "composition": [], "composition_sum": 0.0},
        },
        "component_count": 2,
    }


def test_stream_report_shows_a_section_per_phase():
    document = reports.render_report(
        "Feed", [{"title": "Feed", "kind": "stream", "stream": _stream_result()}]
    )

    assert "Vapor phase" in document
    # A phase with no properties and no composition is left out.
    assert "Liquid phase" not in document
    assert "Phase fractions (mole basis): vapor 0.75, liquid 0.25" in document


def test_stream_report_lists_components_with_their_fractions():
    document = reports.render_report(
        "Feed", [{"title": "Feed", "kind": "stream", "stream": _stream_result()}]
    )

    text = _strip(document)
    assert "H2" in text and "H2O" in text
    assert "Sum of fractions: 1" in document


def test_stream_report_rejects_a_result_without_a_stream():
    with pytest.raises(reports.ReportError, match="under 'stream'"):
        reports.render_report("Feed", [{"title": "Feed", "kind": "stream"}])


def test_stream_report_shows_the_title_as_a_heading_only_once():
    """The stream name used to be printed as a second heading under the title."""
    document = reports.render_report(
        "Feed", [{"title": "Feed", "kind": "stream", "stream": _stream_result()}]
    )

    assert document.count("<h2>Feed</h2>") == 1


def test_report_labels_a_gauge_display_value():
    rows = [
        {"property": "Pressure", "label": "Pressure", "value": 4301.3, "unit": "kPa",
         "display_value": 42.0, "display_is_gauge": True},
        {"property": "Temperature", "label": "Temperature", "value": 329.8, "unit": "K",
         "display_value": 56.6, "display_is_gauge": False},
    ]

    document = reports.render_report("T", [{"title": "T", "rows": rows, "kind": "lookup"}])

    assert "42</span>" in document or ">42<" in document
    assert "gauge</span>" in document
    assert "case units</span>" in document
