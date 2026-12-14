"""Adapters for the supplied PRO/II Python COM extraction examples."""

from __future__ import annotations

import importlib
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

EXAMPLES_DIR = Path(__file__).resolve().parents[2] / "docs" / "python code examples"

SUPPORTED_CATEGORIES = (
    "streams",
    "components",
    "thermo",
    "calculators",
    "pumps",
    "compressors",
    "flash_units",
    "columns",
    "heat_exchangers",
    "sequence",
)


def ensure_examples_path() -> None:
    if not EXAMPLES_DIR.is_dir():
        raise FileNotFoundError(f"Legacy extractor directory does not exist: {EXAMPLES_DIR}")
    examples_path = str(EXAMPLES_DIR)
    if examples_path not in sys.path:
        sys.path.insert(0, examples_path)


def _records(dataframe: Any, name_field: str) -> list[tuple[str, dict[str, Any]]]:
    if dataframe is None:
        return []
    records = dataframe.to_dict(orient="records")
    result = []
    for index, record in enumerate(records):
        name = record.get(name_field)
        if name is None:
            name = record.get("Name")
        if name is None:
            name = f"row-{index + 1}"
        result.append((str(name), record))
    return result


def extract_category(
    p2db: Any,
    category: str,
    warning_callback: Callable[[str], None] | None = None,
) -> list[tuple[str, Any]]:
    """Run one legacy extractor and return named JSON-serializable payloads."""
    if category not in SUPPORTED_CATEGORIES:
        raise ValueError(f"Unsupported extraction category: {category}")
    ensure_examples_path()

    def report_log(message: str) -> None:
        if warning_callback and any(
            word in message.lower() for word in ("warning", "error", "failed")
        ):
            warning_callback(message)

    if category == "streams":
        extractor = importlib.import_module("streams").Streams(p2db)
        compositions = getattr(extractor, "stream_compositions", {})
        if warning_callback:
            for warning in getattr(extractor, "stream_warning_details", []):
                warning_callback(str(warning))
        return [
            (
                str(name),
                {
                    "stream": payload,
                    "composition": (
                        getattr(compositions.get(name), "compositions", None)
                        if compositions.get(name) is not None
                        else None
                    ),
                },
            )
            for name, payload in getattr(extractor, "streams", {}).items()
        ]
    if category == "components":
        extractor = importlib.import_module("componentsDB").Components
        return _records(
            extractor(p2db, log_callback=report_log).df_components, "Component Name"
        )
    if category == "thermo":
        data = importlib.import_module("thermo").Thermo(p2db).thermoDict
        return [(str(name), payload) for name, payload in data.items()]
    if category == "calculators":
        extractor = importlib.import_module("calc").Calculator
        data = extractor(p2db, log_callback=report_log).calculator_dict
        return [(str(name), payload) for name, payload in data.items()]
    if category == "pumps":
        extractor = importlib.import_module("pumps").Pumps
        data = extractor(p2db, log_callback=report_log).pump_data
        return [(str(name), payload) for name, payload in data.items()]
    if category == "compressors":
        extractor = importlib.import_module("compressors").Compressors
        data = extractor(p2db, log_callback=report_log).compressor_data
        return [(str(name), payload) for name, payload in data.items()]
    if category == "flash_units":
        extractor = importlib.import_module("flash").Flash
        data = extractor(p2db, log_callback=report_log).flash_dict
        return [(str(name), payload) for name, payload in data.items()]
    if category == "columns":
        extractor = importlib.import_module("column").Column
        data = extractor(p2db, log_callback=report_log).column_dict
        return [(str(name), payload) for name, payload in data.items()]
    if category == "heat_exchangers":
        extractor = importlib.import_module("simple_heat_exchangers").SimpleHex
        return _records(extractor(p2db, log_callback=report_log).df_SimpleHex, "Hx name")
    if category == "sequence":
        extractor = importlib.import_module("sequence").Sequence()
        extractor.process_sequence(p2db)
        payload = {
            "method": extractor.get_method(),
            "sequence": extractor.get_sequence_data().to_dict(orient="records"),
            "loops": extractor.get_loops().to_dict(orient="records"),
            "excluded_units": extractor.get_excluded_units().to_dict(orient="records"),
        }
        return [("calculation_sequence", payload)]
    raise ValueError(f"Unsupported extraction category: {category}")
