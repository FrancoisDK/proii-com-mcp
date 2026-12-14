import pytest

from proii_com_mcp.manual_converter import (
    _clean_markdown_tables,
    _printed_toc_entries,
    _toc_sections,
)


class _Page:
    def __init__(self, text, toc_lines=()):
        self._text = text
        self._toc_lines = toc_lines

    def get_text(self, mode="text"):
        if mode == "blocks":
            return [(indent, 0, 0, 0, line, 0, 0) for indent, line in self._toc_lines]
        return self._text


class _Document(list):
    pass


def test_toc_sections_use_next_top_level_bookmark_as_boundary():
    toc = [
        [1, "Introduction", 1],
        [2, "Scope", 2],
        [1, "Database", 6],
        [2, "Attributes", 8],
        [1, "Appendix", 12],
    ]

    sections = _toc_sections(toc, page_count=15)

    assert [(item["start_page"], item["end_page"]) for item in sections] == [
        (1, 5),
        (6, 11),
        (12, 15),
    ]
    assert sections[1]["slug"] == "002-database"


def test_toc_sections_add_front_matter_before_first_bookmark():
    sections = _toc_sections([[1, "Reference", 4]], page_count=10)

    assert [(item["title"], item["start_page"], item["end_page"]) for item in sections] == [
        ("Front matter", 1, 3),
        ("Reference", 4, 10),
    ]


def test_toc_sections_split_oversized_chapters_at_child_bookmarks():
    sections = _toc_sections(
        [
            [1, "Introduction", 1],
            [1, "Appendix B", 10],
            [2, "Component Data", 20],
            [2, "Stream Data", 45],
        ],
        page_count=100,
        max_section_pages=20,
    )

    assert [
        (
            item["title"],
            item["parent_title"],
            item["start_page"],
            item["end_page"],
        )
        for item in sections
    ] == [
        ("Introduction", None, 1, 9),
        ("Appendix B", None, 10, 19),
        ("Component Data", "Appendix B", 20, 44),
        ("Stream Data", "Appendix B", 45, 100),
    ]


def test_toc_sections_require_bookmarks():
    with pytest.raises(ValueError, match="no usable bookmark"):
        _toc_sections([], page_count=5)


def test_printed_toc_maps_top_level_and_second_level_entries():
    document = _Document(
        [
            _Page(
                "Table of Contents",
                [
                    (72, "Introduction ---------------- 1"),
                    (94, "Overview -------------------- 1"),
                    (94, "Notes on Syntax ------------- 1"),
                    (94, "Notes on Examples ----------- 2"),
                    (57, "Further Reference ---------- 2"),
                    (72, "Server Object --------------- 3"),
                    (94, "Overview -------------------- 3"),
                    (57, "TowerMerge ------------------ 4"),
                ],
            ),
            _Page("Guide\n1\nIntroduction\nOverview"),
            _Page("Guide\n2\nIntroduction continues"),
            _Page("Guide\n3\nServer Object\nOverview"),
            _Page("Guide\n4\nNote: this method is described elsewhere"),
        ]
    )

    assert _printed_toc_entries(document) == [
        [1, "Introduction", 2],
        [2, "Overview", 2],
        [2, "Notes on Syntax", 2],
        [2, "Notes on Examples", 3],
        [1, "Server Object", 4],
        [2, "Overview", 4],
    ]


def test_clean_markdown_tables_drops_header_only_tables():
    markdown = "Intro\n\n| A | B |\n|---|---|\n\nAfter\n"

    cleaned, dropped, merged = _clean_markdown_tables(markdown)

    assert dropped == 1
    assert merged == 0
    assert "| A | B |" not in cleaned
    assert "After" in cleaned


def test_clean_markdown_tables_merges_page_split_continuations():
    markdown = (
        "| Property | Units |\n"
        "|----------|-------|\n"
        "| Tc | TEMP |\n"
        "\n"
        "Table B.1 Component Data\n"
        "\n"
        "| Property | Units |\n"
        "|----------|-------|\n"
        "| Pc | PRES |\n"
    )

    cleaned, dropped, merged = _clean_markdown_tables(markdown)

    assert dropped == 0
    assert merged == 1
    assert cleaned.count("| Property | Units |") == 1
    assert "| Tc | TEMP |" in cleaned
    assert "| Pc | PRES |" in cleaned


def test_clean_markdown_tables_keeps_distinct_tables_separate():
    markdown = (
        "| A | B |\n|---|---|\n| 1 | 2 |\n\n"
        "| C | D |\n|---|---|\n| 3 | 4 |\n"
    )

    cleaned, dropped, merged = _clean_markdown_tables(markdown)

    assert (dropped, merged) == (0, 0)
    assert cleaned.count("|---|") == 2
