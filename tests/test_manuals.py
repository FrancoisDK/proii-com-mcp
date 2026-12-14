import json

from proii_com_mcp import manuals


def test_search_returns_ranked_excerpt_without_full_section(tmp_path, monkeypatch):
    root = tmp_path / "markdown"
    manual_root = root / "com-reference"
    manual_root.mkdir(parents=True)
    (manual_root / "001-database.md").write_text(
        "# Database\n\nOpenDatabase opens a PRO/II database file.\n" + ("details " * 200),
        encoding="utf-8",
    )
    (root / "manifest.json").write_text(
        json.dumps(
            {
                "manuals": [
                    {
                        "slug": "com-reference",
                        "sections": [
                            {
                                "slug": "001-database",
                                "title": "Database",
                                "file": "com-reference/001-database.md",
                                "start_page": 2,
                                "end_page": 8,
                                "status": "converted",
                            }
                        ],
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(manuals, "MANUALS_ROOT", root)
    monkeypatch.setattr(manuals, "MANIFEST_PATH", root / "manifest.json")

    result = manuals.search_manual_sections("OpenDatabase")

    assert result["result_count"] == 1
    assert result["results"][0]["pages"] == [2, 8]
    assert "OpenDatabase" in result["results"][0]["excerpt"]
    assert len(result["results"][0]["excerpt"]) < 500
