"""Validation and fingerprinting for PRO/II simulation file triplets."""

from __future__ import annotations

import hashlib
import logging
import shutil
import time
from pathlib import Path
from typing import Any

_COMPANION_EXTENSIONS = (".pr2", ".pr3")

logger = logging.getLogger(__name__)


def inspect_simulation_files(pr1_path: str | Path) -> dict[str, Any]:
    """Inspect a .pr1 file and its same-stem .pr2/.pr3 companions."""
    source = Path(pr1_path).expanduser().resolve()
    files: dict[str, dict[str, Any]] = {}

    for extension in (".pr1", *_COMPANION_EXTENSIONS):
        candidate = source.with_suffix(extension)
        exists = candidate.is_file()
        files[extension[1:]] = {
            "path": str(candidate),
            "exists": exists,
            "size_bytes": candidate.stat().st_size if exists else None,
        }

    errors = []
    if source.suffix.lower() != ".pr1":
        errors.append("The simulation input must have a .pr1 extension.")
    if not files["pr1"]["exists"]:
        errors.append(f"PRO/II input file does not exist: {source}")
    for extension in _COMPANION_EXTENSIONS:
        if not files[extension[1:]]["exists"]:
            errors.append(f"Required companion file is missing: {source.with_suffix(extension)}")

    fingerprint = None
    if files["pr1"]["exists"]:
        hasher = hashlib.sha256()
        for extension in (".pr1", *_COMPANION_EXTENSIONS):
            candidate = source.with_suffix(extension)
            if candidate.is_file():
                hasher.update(extension.encode("ascii"))
                hasher.update(candidate.stat().st_size.to_bytes(8, "big"))
                with candidate.open("rb") as stream:
                    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                        hasher.update(chunk)
        fingerprint = hasher.hexdigest()

    return {
        "pr1_path": str(source),
        "folder": str(source.parent),
        "stem": source.stem,
        "files": files,
        "complete_triplet": not errors,
        "fingerprint_sha256": fingerprint,
        "errors": errors,
    }


def remove_directory_with_retry(directory: str | Path, attempts: int = 10) -> str | None:
    """Remove a directory, retrying while PRO/II releases its file handles.

    ``p2oledbs.exe`` closes its handles slightly after ``CoUninitialize``, so a
    single ``rmtree`` can fail with WinError 32. Returns an error message when
    the directory could not be removed, otherwise ``None``.
    """
    path = Path(directory)
    for attempt in range(attempts):
        try:
            shutil.rmtree(path)
            return None
        except FileNotFoundError:
            return None
        except OSError as error:
            if attempt == attempts - 1:
                return str(error)
            time.sleep(0.25)
    return None


def probe_case_readable(pr1_path: str | Path) -> dict[str, Any]:
    """Ask PRO/II whether it can actually open the case.

    File-level checks cannot detect a stale or mismatched triplet: a case whose
    ``.pr1`` and ``.pr2`` come from different saves has a complete, correctly
    sized file set yet ``OpenDatabase`` still returns ``None``. Only PRO/II can
    answer, so this opens a throwaway copy through COM.

    Returns ``{"readable": bool | None, "detail": str}``. ``None`` means the
    probe could not run (not Windows, or no COM server available).
    """
    import os
    import tempfile

    source = Path(pr1_path).expanduser().resolve()
    if os.name != "nt":
        return {"readable": None, "detail": "COM probing requires Windows."}

    try:
        from .jobs import ensure_com_environment
        from .legacy_extractors import ensure_examples_path

        # COM aborts during Initialize when TMP is missing, which would make a
        # perfectly good case look unreadable.
        ensure_com_environment()
        ensure_examples_path()
        import importlib

        p2com = importlib.import_module("P2com")
    except Exception as error:  # noqa: BLE001 - probing is best effort
        return {"readable": None, "detail": f"COM probe unavailable: {error}"}

    directory = tempfile.mkdtemp(prefix="proii-probe-")
    try:
        copied = copy_simulation_triplet(source, directory)
        database = server = None
        try:
            database, server = p2com.instantiate_P2DB(str(copied))
            return {"readable": True, "detail": "PRO/II opened the case."}
        except Exception as error:  # noqa: BLE001 - report, do not raise
            return {"readable": False, "detail": str(error)}
        finally:
            if database is not None or server is not None:
                database = server = None
                try:
                    p2com.cleanup_P2DB(None, None)
                except Exception as cleanup_error:  # noqa: BLE001 - best effort
                    logger.debug("COM cleanup during probe failed: %s", cleanup_error)
    except Exception as error:  # noqa: BLE001 - copying or temp setup failed
        return {"readable": None, "detail": f"COM probe failed: {error}"}
    finally:
        cleanup_error = remove_directory_with_retry(directory)
        if cleanup_error:
            logger.debug("Could not remove probe directory %s: %s", directory, cleanup_error)


def require_complete_triplet(pr1_path: str | Path) -> dict[str, Any]:
    """Return file metadata or fail with actionable companion-file errors."""
    result = inspect_simulation_files(pr1_path)
    if result["errors"]:
        raise ValueError(" ".join(result["errors"]))
    return result


def copy_simulation_triplet(pr1_path: str | Path, destination: str | Path) -> Path:
    """Copy a complete simulation triplet into an isolated working directory."""
    source = Path(pr1_path).expanduser().resolve()
    if source.suffix.lower() != ".pr1":
        raise ValueError(f"Expected a .pr1 simulation file: {source}")
    target_directory = Path(destination).resolve()
    if target_directory == source.parent:
        raise ValueError("The working directory must differ from the source directory.")
    target_directory.mkdir(parents=True, exist_ok=True)

    for extension in (".pr1", *_COMPANION_EXTENSIONS):
        source_file = source.with_suffix(extension)
        if not source_file.is_file():
            raise FileNotFoundError(f"Required simulation file is missing: {source_file}")
        destination_file = target_directory / source_file.name
        shutil.copyfile(source_file, destination_file)
        # PRO/II returns None from OpenDatabase (without raising) when a case is
        # truncated, so verify the copy before handing it to COM.
        if destination_file.stat().st_size != source_file.stat().st_size:
            raise OSError(
                f"Copy of {source_file.name} is incomplete: "
                f"{destination_file.stat().st_size} of {source_file.stat().st_size} bytes"
            )
    return target_directory / source.with_suffix(".pr1").name
