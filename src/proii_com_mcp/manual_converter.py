"""Convert PDF manuals to TOC-section Markdown with Docling 2."""

from __future__ import annotations

import argparse
import importlib
import json
import re
import tempfile
from pathlib import Path
from typing import Any

_PRINTED_TOC_LINE = re.compile(r"^(?P<title>.+?)\s*-{2,}\s*(?P<page>\d+)\s*$")

_TABLE_SEPARATOR = re.compile(r"^\|(?:\s*:?-{2,}:?\s*\|)+\s*$")


def _slug(value: str) -> str:
    normalized = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    return normalized[:80] or "section"
_TABLE_BOILERPLATE = re.compile(
    r"^(?:Table\s+[A-Z]?\.?\d|Read an attribute:|Write an attribute:)", re.IGNORECASE
)


def _table_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _clean_markdown_tables(markdown: str) -> tuple[str, int, int]:
    """Drop header-only tables and merge page-split table continuations."""
    lines = markdown.splitlines()
    output: list[str] = []
    dropped = 0
    merged = 0
    last_header_cells: list[str] | None = None
    last_table_end = -1
    index = 0
    while index < len(lines):
        line = lines[index]
        is_header = (
            line.strip().startswith("|")
            and index + 1 < len(lines)
            and _TABLE_SEPARATOR.match(lines[index + 1].strip()) is not None
        )
        if not is_header:
            output.append(line)
            index += 1
            continue

        header = line
        separator = lines[index + 1]
        rows: list[str] = []
        cursor = index + 2
        while cursor < len(lines) and lines[cursor].strip().startswith("|"):
            rows.append(lines[cursor])
            cursor += 1

        if not rows:
            dropped += 1
            index = cursor
            continue

        header_cells = _table_cells(header)
        between = output[last_table_end + 1 :] if last_table_end >= 0 else None
        continues_previous = (
            last_header_cells == header_cells
            and between is not None
            and all(
                not candidate.strip() or _TABLE_BOILERPLATE.match(candidate.strip())
                for candidate in between
            )
        )
        if continues_previous:
            merged += 1
            del output[last_table_end + 1 :]
            output.extend(rows)
        else:
            output.extend([header, separator, *rows])
        last_header_cells = header_cells
        last_table_end = len(output) - 1
        index = cursor
    return "\n".join(output), dropped, merged


def _toc_sections(
    toc: list[list[Any]], page_count: int, max_section_pages: int = 60
) -> list[dict[str, Any]]:
    if page_count < 1:
        raise ValueError("The PDF contains no pages.")
    if max_section_pages < 1:
        raise ValueError("max_section_pages must be at least 1.")
    usable = [
        {"level": int(level), "title": str(title).strip(), "start_page": int(page)}
        for level, title, page in toc
        if str(title).strip() and 1 <= int(page) <= page_count
    ]
    if not usable:
        raise ValueError("The PDF has no usable bookmark table of contents.")
    first_level = min(item["level"] for item in usable)
    roots = sorted(
        (item for item in usable if item["level"] == first_level),
        key=lambda item: item["start_page"],
    )
    deduplicated_roots = []
    for item in roots:
        if deduplicated_roots and item["start_page"] == deduplicated_roots[-1]["start_page"]:
            continue
        deduplicated_roots.append(item)
    if not deduplicated_roots:
        raise ValueError("The PDF table of contents has no top-level sections.")
    if deduplicated_roots[0]["start_page"] > 1:
        deduplicated_roots.insert(
            0, {"level": first_level, "title": "Front matter", "start_page": 1}
        )

    section_ranges = []
    for root_index, root in enumerate(deduplicated_roots):
        start_page = root["start_page"]
        end_page = (
            deduplicated_roots[root_index + 1]["start_page"] - 1
            if root_index + 1 < len(deduplicated_roots)
            else page_count
        )
        children = sorted(
            (
                item
                for item in usable
                if item["level"] == first_level + 1
                and start_page <= item["start_page"] <= end_page
            ),
            key=lambda item: item["start_page"],
        )
        unique_children = []
        for child in children:
            if unique_children and child["start_page"] == unique_children[-1]["start_page"]:
                continue
            unique_children.append(child)

        if (
            root["title"] != "Front matter"
            and end_page - start_page + 1 > max_section_pages
            and unique_children
        ):
            if unique_children[0]["start_page"] > start_page:
                section_ranges.append(
                    (root, start_page, unique_children[0]["start_page"] - 1, None)
                )
            for child_index, child in enumerate(unique_children):
                child_end = (
                    unique_children[child_index + 1]["start_page"] - 1
                    if child_index + 1 < len(unique_children)
                    else end_page
                )
                section_ranges.append(
                    (child, child["start_page"], child_end, root["title"])
                )
        else:
            section_ranges.append((root, start_page, end_page, None))

    sections = []
    for index, (item, start_page, end_page, parent_title) in enumerate(section_ranges):
        title_path = f"{parent_title} {item['title']}" if parent_title else item["title"]
        sections.append(
            {
                **item,
                "start_page": start_page,
                "end_page": end_page,
                "parent_title": parent_title,
                "slug": f"{index + 1:03d}-{_slug(title_path)}",
            }
        )
    return sections


def _printed_toc_entries(document: Any) -> list[list[Any]]:
    toc_start = next(
        (
            index
            for index in range(len(document))
            if "table of contents" in document[index].get_text().casefold()
        ),
        None,
    )
    if toc_start is None:
        raise ValueError("The PDF has neither bookmarks nor a printed table of contents.")

    entries: list[tuple[float, str, int]] = []
    toc_end = toc_start
    has_entries = False
    for page_index in range(toc_start, len(document)):
        page_entries = []
        for block in document[page_index].get_text("blocks"):
            for line in block[4].splitlines():
                normalized = " ".join(line.split())
                match = _PRINTED_TOC_LINE.match(normalized)
                if match and match.group("title").strip():
                    page_entries.append(
                        (float(block[0]), match.group("title").strip(), int(match.group("page")))
                    )
        if not page_entries:
            if has_entries:
                break
            continue
        has_entries = True
        toc_end = page_index
        entries.extend(page_entries)

    if not entries:
        raise ValueError("The printed table of contents contains no recognizable entries.")

    left_edge = min(entry[0] for entry in entries)
    root_indent = left_edge + 25
    root_candidates = [
        entry for entry in entries if entry[0] <= root_indent
    ]
    if not root_candidates:
        raise ValueError("No top-level printed table-of-contents entries were found.")

    _, first_title, first_printed_page = root_candidates[0]
    normalized_first_title = " ".join(first_title.casefold().split())
    page_offset = None
    for page_index in range(toc_end + 1, min(toc_end + 21, len(document))):
        lines = [line.strip() for line in document[page_index].get_text().splitlines() if line.strip()]
        searchable = " ".join(lines[2:12]).casefold()
        if normalized_first_title in " ".join(searchable.split()):
            page_offset = page_index + 1 - first_printed_page
            break
    if page_offset is None:
        raise ValueError("Could not map printed TOC page numbers to PDF pages.")

    mapped_entries = []
    verified_roots = []
    for indent, title, printed_page in root_candidates:
        physical_page = printed_page + page_offset
        page_index = physical_page - 1
        if not 0 <= page_index < len(document):
            continue
        lines = [
            line.strip()
            for line in document[page_index].get_text().splitlines()
            if line.strip()
        ]
        searchable = " ".join(lines[2:12]).casefold()
        if " ".join(title.casefold().split()) in " ".join(searchable.split()):
            verified_roots.append((indent, title, printed_page))
    verified_roots.sort(key=lambda entry: entry[2])

    mapped_entries = []
    for root_index, (root_indent, title, printed_page) in enumerate(verified_roots):
        physical_page = printed_page + page_offset
        mapped_entries.append([1, title, physical_page])
        next_root_page = (
            verified_roots[root_index + 1][2]
            if root_index + 1 < len(verified_roots)
            else float("inf")
        )
        child_entries = [
            entry
            for entry in entries
            if root_indent < entry[0]
            and printed_page <= entry[2] < next_root_page
        ]
        if not child_entries:
            continue
        child_indent = min(entry[0] for entry in child_entries)
        for indent, child_title, child_page in child_entries:
            if indent > child_indent + 5:
                continue
            child_physical_page = child_page + page_offset
            if 1 <= child_physical_page <= len(document):
                mapped_entries.append([2, child_title, child_physical_page])
    if not mapped_entries:
        raise ValueError("Could not map top-level printed TOC entries to section pages.")
    return mapped_entries


def _build_converter() -> Any:
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import PdfPipelineOptions, TableFormerMode
    from docling.document_converter import DocumentConverter, PdfFormatOption

    pipeline_options = PdfPipelineOptions()
    pipeline_options.do_table_structure = True
    pipeline_options.table_structure_options.mode = TableFormerMode.ACCURATE
    return DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
        }
    )


def convert_manual(pdf_path: Path, output_root: Path, converter: Any, force: bool) -> dict[str, Any]:
    pymupdf = importlib.import_module("pymupdf")

    pdf_path = pdf_path.resolve()
    manual_slug = _slug(pdf_path.stem)
    manual_root = output_root / manual_slug
    source_pdf = pymupdf.open(pdf_path)
    page_count = source_pdf.page_count
    try:
        toc = source_pdf.get_toc()
        toc_source = "pdf_bookmarks"
        if not toc:
            toc = _printed_toc_entries(source_pdf)
            toc_source = "printed_table_of_contents"
        sections = _toc_sections(toc, page_count)
        if not force:
            existing = [
                manual_root / f"{section['slug']}.md"
                for section in sections
                if (manual_root / f"{section['slug']}.md").exists()
            ]
            if existing:
                raise FileExistsError(
                    f"{len(existing)} generated section file(s) already exist under "
                    f"{manual_root}; pass --force to replace them."
                )
        manual_root.mkdir(parents=True, exist_ok=True)
        converted_sections = []

        for section in sections:
            destination = manual_root / f"{section['slug']}.md"
            selected_pdf = pymupdf.open()
            selected_pdf.insert_pdf(
                source_pdf,
                from_page=section["start_page"] - 1,
                to_page=section["end_page"] - 1,
            )
            with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as temporary:
                temporary_path = Path(temporary.name)
            try:
                try:
                    selected_pdf.save(temporary_path)
                    result = converter.convert(temporary_path)
                    document = result.document
                    markdown, dropped_tables, merged_tables = _clean_markdown_tables(
                        document.export_to_markdown()
                    )
                    table_count = len(getattr(document, "tables", []))
                    display_title = (
                        f"{section['parent_title']}: {section['title']}"
                        if section.get("parent_title")
                        else section["title"]
                    )
                    heading = (
                        f"# {display_title}\n\n"
                        f"> Source: `{pdf_path.name}`; original PDF pages "
                        f"{section['start_page']}-{section['end_page']}. "
                        f"Docling detected {table_count} table(s) in this section.\n\n"
                    )
                    destination.write_text(heading + markdown.rstrip() + "\n", encoding="utf-8")
                    converted_sections.append(
                        {
                            **section,
                            "file": f"{manual_slug}/{destination.name}",
                            "table_count": table_count,
                            "empty_tables_dropped": dropped_tables,
                            "tables_merged": merged_tables,
                            "status": "converted",
                        }
                    )
                except Exception as error:  # noqa: BLE001 - Record the failed section and continue.
                    converted_sections.append(
                        {
                            **section,
                            "file": f"{manual_slug}/{destination.name}",
                            "status": "failed",
                            "error": f"{type(error).__name__}: {error}",
                        }
                    )
            finally:
                selected_pdf.close()
                temporary_path.unlink(missing_ok=True)
        status = "complete" if all(item["status"] == "converted" for item in converted_sections) else "partial"
    finally:
        source_pdf.close()
    return {
        "slug": manual_slug,
        "title": pdf_path.stem,
        "source_pdf": str(pdf_path),
        "page_count": page_count,
        "toc_source": toc_source,
        "status": status,
        "sections": converted_sections,
    }


def convert_all(pdf_paths: list[Path], output_root: Path, force: bool = False) -> dict[str, Any]:
    converter = _build_converter()
    manuals = []
    for pdf_path in pdf_paths:
        try:
            manuals.append(convert_manual(pdf_path, output_root, converter, force))
        except Exception as error:  # noqa: BLE001 - Record the failed manual and continue.
            manuals.append(
                {
                    "slug": _slug(pdf_path.stem),
                    "title": pdf_path.stem,
                    "source_pdf": str(pdf_path.resolve()),
                    "status": "failed",
                    "error": f"{type(error).__name__}: {error}",
                    "sections": [],
                }
            )
    manifest = {
        "status": (
            "complete"
            if all(item["status"] == "complete" for item in manuals)
            else "partial"
        ),
        "converter": "Docling 2 with accurate table-structure mode",
        "manuals": manuals,
    }
    output_root.mkdir(parents=True, exist_ok=True)
    (output_root / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return manifest


def main() -> None:
    project_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "pdfs",
        nargs="*",
        type=Path,
        help="PDFs to convert (defaults to all PDFs in docs/).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=project_root / "docs" / "markdown",
        help="Output directory for section Markdown and manifest.",
    )
    parser.add_argument("--force", action="store_true", help="Replace existing generated files.")
    args = parser.parse_args()
    pdfs = args.pdfs or sorted((project_root / "docs").glob("*.pdf"))
    if not pdfs:
        parser.error("No PDF files found.")
    manifest = convert_all(pdfs, args.output, args.force)
    section_count = sum(len(item["sections"]) for item in manifest["manuals"])
    table_count = sum(
        section["table_count"]
        for manual in manifest["manuals"]
        for section in manual["sections"]
        if "table_count" in section
    )
    print(
        f"Conversion {manifest['status']}: {len(manifest['manuals'])} manual(s), "
        f"{section_count} section(s), and detected {table_count} table(s). "
        f"Manifest: {args.output / 'manifest.json'}"
    )
    if manifest["status"] != "complete":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
