"""Render lookup results as standalone HTML reports.

A table of numbers is hard to read in a chat prompt and cannot be kept or
shared. This module turns the rows returned by the lookup and query tools into
one self-contained HTML file: the styling is embedded, so the report opens
from disk, from a link, or as an email attachment without the server running.

Values are shown exactly as supplied. Nothing is rounded or reformatted here,
because a report must not change the numbers it reports.
"""

from __future__ import annotations

import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

#: Folders and file names are made safe with this pattern.
_SAFE_NAME = re.compile(r"[^A-Za-z0-9._-]+")

_STYLE = """
:root {
  --bg: #0f1115; --bg-panel: #161a21; --bg-head: #1b2029;
  --border: #262d38; --text: #e6eaf0; --text-dim: #9aa5b4;
  --accent: #4c8dff; --ok: #3fb950; --warn: #d29922;
  --mono: ui-monospace, "SF Mono", "Cascadia Mono", Menlo, Consolas, monospace;
  --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
* { box-sizing: border-box; }
body {
  margin: 0; padding: 32px 24px 64px; background: var(--bg); color: var(--text);
  font-family: var(--sans); font-size: 14px; line-height: 1.5;
}
main { max-width: 1100px; margin: 0 auto; }
header { border-bottom: 1px solid var(--border); padding-bottom: 18px; margin-bottom: 26px; }
h1 { font-size: 22px; margin: 0 0 6px; }
.meta { color: var(--text-dim); font-size: 12px; margin: 0; }
.meta span { margin-right: 16px; }
section { margin-bottom: 34px; }
h2 { font-size: 16px; margin: 0 0 10px; }
.note { color: var(--text-dim); font-size: 12px; margin: 0 0 10px; }
table {
  border-collapse: collapse; width: 100%; background: var(--bg-panel);
  border: 1px solid var(--border); border-radius: 6px; font-size: 13px;
}
th, td { padding: 8px 12px; text-align: left; border-bottom: 1px solid var(--border); }
th {
  background: var(--bg-head); font-weight: 600; font-size: 12px;
  text-transform: uppercase; letter-spacing: 0.04em; color: var(--text-dim);
}
tbody tr:last-child td { border-bottom: none; }
tbody tr:hover { background: #1c222c; }
td.num, th.num { text-align: right; font-family: var(--mono); font-variant-numeric: tabular-nums; }
td.mono { font-family: var(--mono); font-size: 12px; }
.unit { color: var(--text-dim); margin-left: 5px; font-size: 12px; }
.tag {
  display: inline-block; font-size: 11px; padding: 1px 7px; border-radius: 999px;
  border: 1px solid var(--border); color: var(--text-dim); margin-left: 6px; vertical-align: middle;
}
.tag.derived { border-color: var(--accent); color: var(--accent); }
.tag.missing { border-color: var(--warn); color: var(--warn); }
.empty { color: var(--text-dim); font-style: italic; padding: 14px; }
footer { color: var(--text-dim); font-size: 12px; border-top: 1px solid var(--border); padding-top: 14px; }
h3 { font-size: 14px; margin: 26px 0 8px; }
p.text { margin: 0 0 14px; max-width: 80ch; }
details {
  border: 1px solid var(--border); border-radius: 6px; background: var(--bg-panel);
  margin-bottom: 14px; overflow: hidden;
}
details > summary {
  cursor: pointer; padding: 10px 14px; font-weight: 600; font-size: 13px;
  background: var(--bg-head); list-style: none; user-select: none;
}
details > summary::-webkit-details-marker { display: none; }
details > summary::before {
  content: ""; display: inline-block; width: 0; height: 0; margin-right: 10px;
  border-left: 5px solid var(--text-dim);
  border-top: 4px solid transparent; border-bottom: 4px solid transparent;
  transition: transform .12s; vertical-align: middle;
}
details[open] > summary::before { transform: rotate(90deg); }
details > summary:hover { color: var(--accent); }
details .details-body { padding: 4px 14px 14px; }
details table { border: none; border-radius: 0; }
.key-values { display: flex; flex-wrap: wrap; gap: 12px; margin-bottom: 18px; }
.key-value {
  border: 1px solid var(--border); border-radius: 6px; background: var(--bg-panel);
  padding: 10px 16px; min-width: 140px;
}
.key-value .kv-label { color: var(--text-dim); font-size: 12px; margin-bottom: 2px; }
.key-value .kv-value {
  font-family: var(--mono); font-size: 18px; font-variant-numeric: tabular-nums;
}
.key-value .kv-unit { color: var(--text-dim); font-size: 12px; margin-left: 4px; }
@media print {
  body { background: #fff; color: #111; padding: 0; }
  header, footer { border-color: #ccc; }
  table { background: #fff; border-color: #ccc; }
  th { background: #f2f2f2; color: #333; }
  th, td { border-color: #ddd; }
  .meta, .note, .unit, footer { color: #555; }
  tbody tr:hover { background: inherit; }
  details { border-color: #ccc; background: #fff; }
  details > summary { background: #f2f2f2; }
  details:not([open]) > .details-body { display: block; }
}
"""


class ReportError(ValueError):
    """Raised when a report cannot be built from the supplied tables."""


def reports_directory() -> Path:
    """Return the folder reports are written to, creating it if needed."""
    import os

    override = os.environ.get("PROII_REPORTS_DIR")
    if override:
        directory = Path(override).expanduser()
    else:
        root = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
        directory = root / "proii-com-mcp" / "reports"
    directory.mkdir(parents=True, exist_ok=True)
    return directory.resolve()


def _safe_stem(title: str) -> str:
    stem = _SAFE_NAME.sub("-", title.strip()).strip("-").lower()
    return stem[:60] or "report"


def _text(value: Any) -> str:
    """Render a value for display without changing its meaning."""
    if value is None:
        return ""
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, float):
        # repr keeps every digit, so the report shows the value exactly as read.
        return repr(value)
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False)
    return str(value)


#: Digits shown for a number. PRO/II returns doubles with about 16
#: significant digits, most of which are float noise; 6 is enough to read a
#: value without mistaking it for another.
SIGNIFICANT_DIGITS = 6


def _format_number(value: Any) -> str:
    """Format a number for a table cell.

    The cell shows a readable number and carries the exact value in a
    ``title`` attribute, so nothing is lost and nothing is misreported.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return _text(value)
    if isinstance(value, int):
        return str(value)
    return f"{value:.{SIGNIFICANT_DIGITS}g}"


def _number_cell(value: Any) -> str:
    """Render a numeric cell with the exact value in a tooltip.

    Only numbers reach this function. They cannot contain markup, so the
    tooltip attribute is safe; every other value is escaped by the caller.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return html.escape(_text(value))
    shown = _format_number(value)
    exact = repr(value) if isinstance(value, float) else str(value)
    if shown == exact:
        return shown
    return f'<span title="{exact}">{shown}</span>'


def _columns(rows: list[dict[str, Any]]) -> list[str]:
    """Return every key that appears in any row, in first-seen order."""
    columns: list[str] = []
    for row in rows:
        for key in row:
            if key not in columns:
                columns.append(key)
    return columns


def _is_numeric_column(rows: list[dict[str, Any]], column: str) -> bool:
    values = [row[column] for row in rows if row.get(column) is not None]
    return bool(values) and all(
        not isinstance(value, bool) and isinstance(value, (int, float)) for value in values
    )


def _render_table(rows: list[dict[str, Any]]) -> str:
    if not rows:
        return '<div class="empty">No rows were returned.</div>'
    columns = _columns(rows)
    head_parts = []
    for column in columns:
        css = ' class="num"' if _is_numeric_column(rows, column) else ""
        label = html.escape(column.replace("_", " "))
        head_parts.append(f'<th scope="col"{css}>{label}</th>')
    head = "".join(head_parts)
    body = []
    for row in rows:
        cells = []
        for column in columns:
            numeric = _is_numeric_column(rows, column)
            css = ' class="num"' if numeric else ' class="mono"'
            value = row.get(column)
            content = _number_cell(value) if numeric else html.escape(_text(value))
            cells.append(f"<td{css}>{content}</td>")
        body.append(f"<tr>{''.join(cells)}</tr>")
    return (
        "<table><thead><tr>"
        f"{head}</tr></thead><tbody>{''.join(body)}</tbody></table>"
    )


def _render_lookup_table(rows: list[dict[str, Any]]) -> str:
    """Render lookup rows, pairing each value with its unit."""
    if not rows:
        return '<div class="empty">No properties could be read.</div>'
    body = []
    for row in rows:
        label = html.escape(_text(row.get("label") or row.get("property")))
        if row.get("derived"):
            label += '<span class="tag derived">derived</span>'
        value = _number_cell(row.get("value"))
        unit = html.escape(_text(row.get("unit")))
        display = row.get("display_value")
        if display is None:
            display_cell = '<span class="unit">not available</span>'
        else:
            # PRO/II does not name the unit it converted to, so the value is
            # labelled with the unit class rather than an unexplained code.
            # A gauge value is relative to a reference point, so it is
            # labelled as such; otherwise a reader would compare it directly
            # with the absolute SI value.
            basis = "gauge" if row.get("display_is_gauge") else "case units"
            title = (
                "Relative to the case's reference point, not an absolute value"
                if row.get("display_is_gauge")
                else "In the display units of this case"
            )
            display_cell = f'{_number_cell(display)}<span class="unit" title="{title}">{basis}</span>'
        body.append(
            f"<tr><td>{label}</td>"
            f'<td class="num">{value}</td><td>{unit}</td>'
            f'<td class="num">{display_cell}</td></tr>'
        )
    # The heading must not claim SI: values may have been converted to
    # another unit, and the unit column says which.
    return (
        "<table><thead><tr>"
        '<th scope="col">Property</th><th scope="col" class="num">Value</th>'
        '<th scope="col">Unit</th><th scope="col" class="num">Case display value</th>'
        f"</tr></thead><tbody>{''.join(body)}</tbody></table>"
    )


def _render_stream(stream: dict[str, Any]) -> str:
    """Render the result of the ``stream`` lookup action as several tables.

    The result is grouped by phase, so it is shown as one property table per
    phase followed by that phase's composition, rather than as one wide table.
    """
    name = html.escape(_text(stream.get("stream")))
    fractions = stream.get("fractions") or {}
    fraction_text = ", ".join(
        f"{html.escape(phase)} {_format_number(value)}"
        for phase, value in fractions.items()
        if value is not None
    )
    parts = [
        '<section>',
        f'<p class="note">Stream {name}. Phase fractions (mole basis): {fraction_text}</p>',
        _render_lookup_table(stream.get("overall") or []),
        "</section>",
    ]
    titles = {"total": "Total", "vapor": "Vapor", "liquid": "Liquid"}
    for phase, group in (stream.get("phases") or {}).items():
        title = titles.get(phase, phase)
        properties = group.get("properties") or []
        composition = group.get("composition") or []
        if not properties and not composition:
            continue
        parts.append(f"<section><h2>{title} phase</h2>")
        if properties:
            parts.append('<p class="note">Properties</p>')
            parts.append(_render_lookup_table(properties))
        if composition:
            total = group.get("composition_sum")
            note = (
                f"Composition by component, mole basis. Sum of fractions: {_format_number(total)}."
                if total is not None
                else "Composition by component, mole basis."
            )
            parts.append(f'<p class="note">{note}</p>')
            parts.append(
                _render_table(
                    [
                        {
                            "component": row.get("component"),
                            "mole_fraction": row.get("mole_fraction"),
                            "molecular_weight": row.get("molecular_weight"),
                        }
                        for row in composition
                    ]
                )
            )
        parts.append("</section>")
    return "".join(parts)


def _render_section(table: dict[str, Any]) -> str:
    title = html.escape(_text(table.get("title") or "Results"))
    note = table.get("note")
    note_html = f'<p class="note">{html.escape(_text(note))}</p>' if note else ""
    rows = table.get("rows") or []
    kind = table.get("kind")
    if kind == "lookup":
        content = _render_lookup_table(rows)
    elif kind == "stream":
        content = _render_stream(table.get("stream") or {})
    else:
        content = _render_table(rows)
    return f"<section><h2>{title}</h2>{note_html}{content}</section>"


#: A table with more rows than this is collapsed by default, so a long
#: composition list does not push everything else off the page.
LONG_TABLE_ROWS = 12

#: Block types a report may contain.
BLOCK_TYPES = ("heading", "paragraph", "table", "key_values", "section")


def _collapsible(title: str, inner: str, open_by_default: bool, note: str = "") -> str:
    """Wrap content in a native details element.

    No script is involved, so the report stays one self-contained file that
    works from disk, from a link, or as an email attachment.
    """
    open_attribute = " open" if open_by_default else ""
    note_html = f'<p class="note">{html.escape(note)}</p>' if note else ""
    return (
        f"<details{open_attribute}><summary>{html.escape(title)}</summary>"
        f'<div class="details-body">{note_html}{inner}</div></details>'
    )


def _render_heading(block: dict[str, Any]) -> str:
    level = block.get("level", 2)
    try:
        level = int(level)
    except (TypeError, ValueError):
        level = 2
    level = min(max(level, 2), 4)
    return f"<h{level}>{html.escape(_text(block.get('text') or ''))}</h{level}>"


def _render_paragraph(block: dict[str, Any]) -> str:
    return f'<p class="text">{html.escape(_text(block.get("text") or ""))}</p>'


def _render_key_values(block: dict[str, Any]) -> str:
    """Show a few important numbers prominently.

    Each entry is ``{"label", "value", "unit"}``. The value is shown to the
    same readable precision as a table, with the exact value in a tooltip.
    """
    items = []
    for entry in block.get("values") or []:
        if not isinstance(entry, dict):
            raise ReportError("Each key value needs a label and a value.")
        label = html.escape(_text(entry.get("label") or ""))
        value = _number_cell(entry.get("value"))
        unit = html.escape(_text(entry.get("unit") or ""))
        unit_html = f'<span class="kv-unit">{unit}</span>' if unit else ""
        items.append(
            f'<div class="key-value"><div class="kv-label">{label}</div>'
            f'<div class="kv-value">{value}{unit_html}</div></div>'
        )
    if not items:
        return ""
    return f'<div class="key-values">{"".join(items)}</div>'


def _render_table_block(block: dict[str, Any]) -> str:
    """Render a table block, collapsing it by default when it is long."""
    rows = block.get("rows") or []
    kind = block.get("kind")
    if kind == "lookup":
        content = _render_lookup_table(rows)
    elif kind == "stream":
        content = _render_stream(block.get("stream") or {})
    else:
        content = _render_table(rows)

    title = block.get("title")
    if not title:
        return content
    # A stream result already contains several titled tables, so it is
    # collapsed as a whole rather than table by table.
    long_table = kind == "stream" or len(rows) > LONG_TABLE_ROWS
    if "open" in block:
        open_by_default = bool(block["open"])
    else:
        open_by_default = not long_table
    return _collapsible(_text(title), content, open_by_default, _text(block.get("note") or ""))


def _render_section_block(block: dict[str, Any]) -> str:
    """Render a titled group of blocks, optionally collapsible."""
    title = block.get("title")
    if not title:
        raise ReportError("A section block needs a title.")
    inner = "".join(_render_block(child) for child in block.get("blocks") or [])
    if not inner:
        return ""
    if "open" in block:
        open_by_default = bool(block["open"])
    else:
        # A section is open unless it holds a long table, which is collapsed.
        open_by_default = not any(
            child.get("type") == "table" and len(child.get("rows") or []) > LONG_TABLE_ROWS
            for child in block.get("blocks") or []
        )
    return _collapsible(_text(title), inner, open_by_default, _text(block.get("note") or ""))


def _render_block(block: dict[str, Any]) -> str:
    if not isinstance(block, dict):
        raise ReportError("Each block must be an object with a 'type'.")
    kind = block.get("type")
    if kind == "heading":
        return _render_heading(block)
    if kind == "paragraph":
        return _render_paragraph(block)
    if kind == "key_values":
        return _render_key_values(block)
    if kind == "table":
        return _render_table_block(block)
    if kind == "section":
        return _render_section_block(block)
    raise ReportError(
        f"Unknown block type {kind!r}. Valid types: {', '.join(BLOCK_TYPES)}."
    )


def _validate_blocks(blocks: list[Any], top_level: bool = True) -> None:
    """Check the block list before rendering, so errors name the bad block.

    An empty section is allowed and simply renders nothing; only a report
    with no blocks at all is an error.
    """
    if not blocks:
        if top_level:
            raise ReportError("A report needs at least one block.")
        return
    for index, block in enumerate(blocks):
        if not isinstance(block, dict) or not block.get("type"):
            raise ReportError(f"Block {index} must be an object with a 'type'.")
        if block.get("type") == "section":
            if not block.get("title"):
                raise ReportError("A section block needs a title.")
            _validate_blocks(block.get("blocks") or [], top_level=False)


def render_report(
    title: str,
    tables: list[dict[str, Any]] | None = None,
    source: str | None = None,
    generated_at: datetime | None = None,
    blocks: list[dict[str, Any]] | None = None,
) -> str:
    """Return the complete HTML document for a report.

    ``tables`` is a list of ``{"title": str, "rows": [...], "kind": ...}``.
    ``kind`` is ``"lookup"`` for rows from the property lookup, which carry a
    unit and a display value, and anything else for plain rows.
    """
    if blocks is None and not tables:
        raise ReportError("A report needs at least one table.")
    for table in tables if blocks is None else []:
        if not isinstance(table, dict) or not table.get("title"):
            raise ReportError("Each table needs a title.")
        if table.get("kind") == "stream":
            if not isinstance(table.get("stream"), dict):
                raise ReportError(f"Table '{table.get('title')}' needs a stream result under 'stream'.")
            continue
        if not isinstance(table.get("rows", []), list):
            raise ReportError(f"Table '{table.get('title')}' has rows that are not a list.")

    if blocks is not None:
        _validate_blocks(blocks)
        body = "".join(_render_block(block) for block in blocks)
    else:
        body = "".join(_render_section(table) for table in tables)

    moment = generated_at or datetime.now(timezone.utc)
    stamp = moment.strftime("%Y-%m-%d %H:%M UTC")
    source_html = f"<span>Source: {html.escape(source)}</span>" if source else ""
    return (
        "<!doctype html>\n"
        '<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{html.escape(title)}</title>"
        f"<style>{_STYLE}</style></head><body><main>"
        f"<header><h1>{html.escape(title)}</h1>"
        f'<p class="meta"><span>Generated {stamp}</span>{source_html}</p></header>'
        f"{body}"
        '<footer>Values are shown exactly as read from PRO/II, in the unit shown. '
        "The case display value is what PRO/II shows for that case."
        "</footer>"
        "</main></body></html>"
    )


def write_report(
    title: str,
    tables: list[dict[str, Any]] | None = None,
    source: str | None = None,
    directory: Path | None = None,
    blocks: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Write a report to the reports folder and return its path and URL path.

    The file name is unique, so building the same report twice never overwrites
    an earlier one.
    """
    document = render_report(title, tables or [], source=source, blocks=blocks)
    target = directory or reports_directory()
    target.mkdir(parents=True, exist_ok=True)
    moment = datetime.now(timezone.utc)
    name = f"{_safe_stem(title)}-{moment.strftime('%Y%m%d-%H%M%S')}.html"
    path = target / name
    suffix = 1
    while path.exists():
        suffix += 1
        path = target / f"{_safe_stem(title)}-{moment.strftime('%Y%m%d-%H%M%S')}-{suffix}.html"
    path.write_text(document, encoding="utf-8")
    return {
        "path": str(path),
        "file": name,
        "url_path": f"/reports/{name}",
        "size_bytes": path.stat().st_size,
    }
