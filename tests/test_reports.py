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
    assert ">Value</th>" in document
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


def _rows(count: int) -> list[dict]:
    return [{"name": f"row {index}", "value": float(index)} for index in range(count)]


def test_blocks_render_in_the_order_given():
    document = reports.render_report(
        "T", blocks=[
            {"type": "heading", "text": "First"},
            {"type": "paragraph", "text": "About this"},
            {"type": "table", "title": "Data", "rows": [{"a": 1}]},
        ],
    )

    text = _strip(document)
    assert text.index("First") < text.index("About this") < text.index("Data")


def test_heading_level_is_clamped_to_a_safe_range():
    document = reports.render_report(
        "T", blocks=[{"type": "heading", "text": "Deep", "level": 99}]
    )

    assert "<h4>Deep</h4>" in document


def test_a_short_table_is_open_by_default():
    document = reports.render_report(
        "T", blocks=[{"type": "table", "title": "Short", "rows": _rows(3)}]
    )

    assert "<details open><summary>Short</summary>" in document


def test_a_long_table_is_collapsed_by_default():
    """A long table should not push the rest of the report off the page."""
    document = reports.render_report(
        "T", blocks=[{"type": "table", "title": "Long", "rows": _rows(40)}]
    )

    assert "<details><summary>Long</summary>" in document
    assert "<details open>" not in document


def test_the_open_setting_overrides_the_length_rule():
    open_doc = reports.render_report(
        "T", blocks=[{"type": "table", "title": "Long", "rows": _rows(40), "open": True}]
    )
    closed_doc = reports.render_report(
        "T", blocks=[{"type": "table", "title": "Short", "rows": _rows(3), "open": False}]
    )

    assert "<details open><summary>Long</summary>" in open_doc
    assert "<details><summary>Short</summary>" in closed_doc


def test_a_table_without_a_title_is_not_collapsed():
    document = reports.render_report("T", blocks=[{"type": "table", "rows": [{"a": 1}]}])

    assert "<details" not in document


def test_a_section_groups_blocks_under_one_collapsible_heading():
    document = reports.render_report(
        "T",
        blocks=[
            {
                "type": "section",
                "title": "Vapor phase",
                "blocks": [
                    {"type": "paragraph", "text": "Properties"},
                    {"type": "table", "title": "Composition", "rows": _rows(20)},
                ],
            }
        ],
    )

    # The section holds a long table, so the whole section starts collapsed.
    assert "<details><summary>Vapor phase</summary>" in document
    assert "Properties" in document
    # The long table inside is collapsed on its own as well.
    assert "<details><summary>Composition</summary>" in document


def test_a_section_holding_a_long_table_is_collapsed_by_default():
    document = reports.render_report(
        "T",
        blocks=[
            {
                "type": "section",
                "title": "Big",
                "blocks": [{"type": "table", "title": "Many", "rows": _rows(30)}],
            }
        ],
    )

    assert "<details><summary>Big</summary>" in document


def test_an_empty_section_is_left_out():
    document = reports.render_report(
        "T", blocks=[{"type": "section", "title": "Empty", "blocks": []}]
    )

    assert "Empty" not in document


def test_key_values_show_label_value_and_unit():
    document = reports.render_report(
        "T",
        blocks=[
            {
                "type": "key_values",
                "values": [
                    {"label": "Temperature", "value": 329.7637, "unit": "K"},
                    {"label": "Pressure", "value": 4301.325, "unit": "kPa"},
                ],
            }
        ],
    )

    assert "Temperature" in document and "Pressure" in document
    assert ">329.764<" in document or ">329.764</span>" in document
    assert "kPa" in document


def test_key_values_keep_the_exact_value_in_a_tooltip():
    document = reports.render_report(
        "T",
        blocks=[{"type": "key_values", "values": [{"label": "T", "value": 329.7637320676028}]}],
    )

    assert 'title="329.7637320676028"' in document


def test_block_text_is_escaped():
    document = reports.render_report(
        "T",
        blocks=[
            {"type": "heading", "text": "<script>alert(1)</script>"},
            {"type": "paragraph", "text": "<img src=x onerror=alert(1)>"},
        ],
    )

    assert "<script>alert(1)</script>" not in document
    assert "<img src=x" not in document


def test_an_unknown_block_type_is_rejected():
    with pytest.raises(reports.ReportError, match="Unknown block type 'chart'"):
        reports.render_report("T", blocks=[{"type": "chart"}])


def test_a_block_without_a_type_is_rejected():
    with pytest.raises(reports.ReportError, match="Block 0 must be an object"):
        reports.render_report("T", blocks=[{"text": "no type"}])


def test_a_report_needs_at_least_one_block():
    with pytest.raises(reports.ReportError, match="at least one block"):
        reports.render_report("T", blocks=[])


def test_a_section_needs_a_title():
    with pytest.raises(reports.ReportError, match="section block needs a title"):
        reports.render_report("T", blocks=[{"type": "section", "blocks": []}])


def test_a_stream_result_is_collapsed_as_a_whole():
    document = reports.render_report(
        "T",
        blocks=[{"type": "table", "title": "Stream", "kind": "stream", "stream": _stream_result()}],
    )

    assert "<details><summary>Stream</summary>" in document


def test_the_report_contains_no_script():
    """Collapsing uses the native details element, so the file needs no script."""
    document = reports.render_report(
        "T", blocks=[{"type": "table", "title": "Long", "rows": _rows(40)}]
    )

    assert "<script" not in document
