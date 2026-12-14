from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def _normalize_json_value(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(key): _normalize_json_value(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_normalize_json_value(item) for item in value]
    if isinstance(value, tuple):
        return [_normalize_json_value(item) for item in value]
    if isinstance(value, set):
        return [_normalize_json_value(item) for item in value]

    for type_name in ("item", "tolist"):
        converter = getattr(value, type_name, None)
        if callable(converter):
            try:
                converted = converter()
            except Exception:
                continue
            return _normalize_json_value(converted)

    if hasattr(value, "__dict__") and not isinstance(value, type):
        public_attrs = {
            key: item
            for key, item in vars(value).items()
            if not key.startswith("_")
        }
        if public_attrs:
            return _normalize_json_value(public_attrs)

    return value


def build_stream_export_payload(streams_obj: Any, proii_file: str, excel_path: str, prefix: str) -> dict:
    stream_names = list(getattr(streams_obj, "stream_names", list(getattr(streams_obj, "streams", {}).keys())))
    stream_payloads: dict[str, dict[str, Any]] = {}

    compositions = getattr(streams_obj, "stream_compositions", {}) or {}
    streams = getattr(streams_obj, "streams", {}) or {}

    for stream_name in stream_names:
        stream_payloads[stream_name] = {
            "stream_data": _normalize_json_value(streams.get(stream_name, {})),
            "composition": _normalize_json_value(
                getattr(compositions.get(stream_name), "compositions", None)
            ),
        }

    return {
        "schema_version": 1,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "source": {
            "proii_file": proii_file,
            "excel_file": excel_path,
            "prefix": prefix,
        },
        "summary": {
            "stream_count": int(getattr(streams_obj, "number_of_streams", len(stream_payloads))),
            "warning_count": int(getattr(streams_obj, "stream_warning_count", 0)),
            "warning_streams": int(getattr(streams_obj, "stream_warning_streams", 0)),
        },
        "stream_order": stream_names,
        "warnings": _normalize_json_value(getattr(streams_obj, "stream_warning_details", [])),
        "streams": stream_payloads,
    }


def get_stream_export_json_path(excel_path: str) -> Path:
    workbook_path = Path(excel_path)
    if workbook_path.suffix:
        return workbook_path.with_suffix(".json")
    return workbook_path.with_name(f"{workbook_path.name}.json")


def get_stream_export_preset_json_path(extraction_json_path: str | Path) -> Path:
    extraction_path = Path(extraction_json_path)
    return extraction_path.with_suffix(".presets.json")


def write_stream_export_json(streams_obj: Any, proii_file: str, excel_path: str, prefix: str) -> Path:
    json_path = get_stream_export_json_path(excel_path)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    payload = build_stream_export_payload(streams_obj, proii_file, excel_path, prefix)
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return json_path


def _derive_package_base_name(extraction_payload: dict[str, Any], extraction_json_path: str | Path | None = None) -> str:
    if extraction_json_path is not None:
        return Path(extraction_json_path).stem

    source = extraction_payload.get("source", {}) if isinstance(extraction_payload, dict) else {}
    excel_file = source.get("excel_file") if isinstance(source, dict) else None
    if excel_file:
        return Path(str(excel_file)).stem

    prefix = source.get("prefix") if isinstance(source, dict) else None
    if prefix:
        return str(prefix)

    return "extraction"


def write_stream_export_package(
    folder_path: str | Path,
    extraction_payload: dict[str, Any],
    preset_payload: dict[str, Any] | None = None,
    extraction_json_path: str | Path | None = None,
) -> dict[str, Path | None]:
    folder = Path(folder_path)
    folder.mkdir(parents=True, exist_ok=True)

    base_name = _derive_package_base_name(extraction_payload, extraction_json_path)
    extraction_path = folder / f"{base_name}.json"
    extraction_path.write_text(json.dumps(extraction_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    preset_path: Path | None = None
    if preset_payload is not None:
        preset_path = folder / f"{base_name}.presets.json"
        preset_path.write_text(json.dumps(preset_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    manifest_payload = {
        "schema_version": 1,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "package_type": "stream_export_package",
        "extraction_json": extraction_path.name,
        "preset_json": preset_path.name if preset_path is not None else None,
        "source": extraction_payload.get("source", {}) if isinstance(extraction_payload, dict) else {},
        "summary": extraction_payload.get("summary", {}) if isinstance(extraction_payload, dict) else {},
    }
    manifest_path = folder / "manifest.json"
    manifest_path.write_text(json.dumps(manifest_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    return {
        "extraction_path": extraction_path,
        "preset_path": preset_path,
        "manifest_path": manifest_path,
    }


def load_stream_export_json(json_path: str | Path) -> dict:
    return json.loads(Path(json_path).read_text(encoding="utf-8"))


def load_stream_export_folder(folder_path: str | Path) -> tuple[Path, dict]:
    folder = Path(folder_path)
    if not folder.exists() or not folder.is_dir():
        raise FileNotFoundError(f"Extraction folder not found: {folder}")

    manifest_path = folder / "manifest.json"
    if manifest_path.exists():
        return manifest_path, load_stream_export_json(manifest_path)

    json_files = sorted(path for path in folder.glob("*.json") if path.is_file())
    if not json_files:
        raise FileNotFoundError(f"No JSON extraction file found in: {folder}")

    preset_names = {"dashboard_presets.json", "presets.json"}
    extraction_candidates = [
        path
        for path in json_files
        if path.name.lower() not in preset_names and not path.name.lower().endswith(".presets.json")
    ]

    if len(extraction_candidates) > 1:
        raise ValueError(f"Multiple extraction JSON files found in {folder}; add a manifest.json to disambiguate")

    if not extraction_candidates:
        raise FileNotFoundError(f"No extraction JSON file found in: {folder}")

    json_path = extraction_candidates[0]
    return json_path, load_stream_export_json(json_path)


def find_dashboard_preset_path(folder: str | Path, extraction_json_path: str | Path | None = None) -> Path | None:
    base_folder = Path(folder)
    candidates: list[Path] = []

    if extraction_json_path is not None:
        extraction_path = Path(extraction_json_path)
        candidates.append(extraction_path.with_suffix(".presets.json"))

    candidates.append(base_folder / "dashboard_presets.json")
    candidates.append(base_folder / "presets.json")

    for candidate in candidates:
        if candidate.exists() and candidate.is_file():
            return candidate

    return None


def load_stream_export_package(folder_path: str | Path) -> dict[str, Any]:
    folder = Path(folder_path)
    manifest_path = folder / "manifest.json"

    if manifest_path.exists():
        manifest_payload = load_stream_export_json(manifest_path)
        extraction_name = manifest_payload.get("extraction_json")
        preset_name = manifest_payload.get("preset_json")

        if extraction_name:
            extraction_path = folder / str(extraction_name)
            extraction_payload = load_stream_export_json(extraction_path)
        else:
            extraction_path, extraction_payload = load_stream_export_folder(folder)

        preset_payload = None
        preset_path: Path | None = None
        if preset_name:
            preset_path = folder / str(preset_name)
            if preset_path.exists():
                preset_payload = load_stream_export_json(preset_path)
        elif extraction_name:
            preset_path = find_dashboard_preset_path(folder, extraction_path)
            if preset_path is not None:
                preset_payload = load_stream_export_json(preset_path)
    else:
        extraction_path, extraction_payload = load_stream_export_folder(folder)
        preset_path = find_dashboard_preset_path(folder, extraction_path)
        preset_payload = load_stream_export_json(preset_path) if preset_path is not None else None

    return {
        "extraction_path": extraction_path,
        "extraction_payload": extraction_payload,
        "preset_path": preset_path,
        "preset_payload": preset_payload,
        "manifest_path": manifest_path if manifest_path.exists() else None,
    }