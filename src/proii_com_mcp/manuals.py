"""Access to generated section-level PRO/II manual Markdown."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

MANUALS_ROOT = Path(__file__).resolve().parents[2] / "docs" / "markdown"
MANIFEST_PATH = MANUALS_ROOT / "manifest.json"


def load_manifest() -> dict[str, Any]:
    if not MANIFEST_PATH.is_file():
        return {"manuals": [], "status": "not_generated"}
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def list_manual_sections(manual: str | None = None) -> dict[str, Any]:
    manifest = load_manifest()
    if manual is None:
        return manifest
    if manifest.get("status") == "not_generated":
        raise FileNotFoundError("Converted manual Markdown is not available; run the converter.")
    matches = [item for item in manifest.get("manuals", []) if item["slug"] == manual]
    if not matches:
        raise KeyError(f"Unknown manual slug: {manual}")
    return matches[0]


def read_manual_section(manual: str, section: str) -> str:
    entry = list_manual_sections(manual)
    matches = [item for item in entry.get("sections", []) if item["slug"] == section]
    if not matches:
        raise KeyError(f"Unknown section '{section}' in manual '{manual}'.")
    path = (MANUALS_ROOT / matches[0]["file"]).resolve()
    if not path.is_relative_to(MANUALS_ROOT.resolve()):
        raise ValueError("Manual section path is outside the generated manuals directory.")
    return path.read_text(encoding="utf-8")


def search_manual_sections(
    query: str, manual: str | None = None, limit: int = 5
) -> dict[str, Any]:
    if not query.strip():
        raise ValueError("query cannot be empty")
    if not 1 <= limit <= 20:
        raise ValueError("limit must be between 1 and 20")
    manifest = load_manifest()
    if manifest.get("status") == "not_generated":
        raise FileNotFoundError("Converted manual Markdown is not available; run the converter.")
    manuals = manifest.get("manuals", [])
    if manual is not None:
        manuals = [item for item in manuals if item["slug"] == manual]
        if not manuals:
            raise KeyError(f"Unknown manual slug: {manual}")

    terms = [term.casefold() for term in re.findall(r"[\w.-]+", query) if len(term) > 1]
    phrase = query.casefold().strip()
    results = []
    for manual_entry in manuals:
        for section in manual_entry.get("sections", []):
            if section.get("status") != "converted":
                continue
            text = read_manual_section(manual_entry["slug"], section["slug"])
            folded = text.casefold()
            score = sum(folded.count(term) for term in terms)
            score += 5 * folded.count(phrase)
            if score == 0:
                continue
            earliest = min(
                (folded.find(term) for term in terms if folded.find(term) >= 0),
                default=0,
            )
            start = max(0, earliest - 140)
            excerpt = re.sub(r"\s+", " ", text[start : earliest + 280]).strip()
            results.append(
                {
                    "manual": manual_entry["slug"],
                    "section": section["slug"],
                    "title": section["title"],
                    "parent_title": section.get("parent_title"),
                    "pages": [section["start_page"], section["end_page"]],
                    "score": score,
                    "excerpt": excerpt,
                }
            )
    results.sort(key=lambda result: (-result["score"], result["manual"], result["section"]))
    return {"query": query, "results": results[:limit], "result_count": len(results)}
