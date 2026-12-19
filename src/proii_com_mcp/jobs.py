"""Isolated asynchronous PRO/II COM extraction jobs."""

from __future__ import annotations

import copy
import importlib
import multiprocessing
import os
import queue
import tempfile
import threading
import time
import traceback
import uuid
from pathlib import Path
from typing import Any

from .database import (
    add_warnings,
    create_run,
    find_reusable_run,
    finish_run,
    store_category,
)
from .files import (
    copy_simulation_triplet,
    remove_directory_with_retry,
    require_complete_triplet,
)
from .legacy_extractors import SUPPORTED_CATEGORIES, ensure_examples_path, extract_category


def resolve_categories(categories: list[str] | None) -> list[str]:
    """Return the categories to extract for a request.

    ``None`` means every supported category. The ``components`` category is
    always included: component metadata (NBP, carbon number, databank) is a
    dependency of stream lumping and composition analysis, so a narrower
    request still gets it.
    """
    selected = list(SUPPORTED_CATEGORIES) if categories is None else list(categories)
    unknown = sorted(set(selected) - set(SUPPORTED_CATEGORIES))
    if unknown:
        raise ValueError(f"Unsupported extraction categories: {', '.join(unknown)}")
    if not selected:
        raise ValueError("At least one extraction category must be selected.")
    if "components" not in selected:
        selected.append("components")
    return selected


def ensure_com_environment() -> None:
    """Restore environment variables the PRO/II COM server requires.

    MCP clients launch stdio servers with a whitelisted environment that omits
    ``TMP``. ``p2oledbs.exe`` aborts during ``Initialize`` (0xc0000409 in
    MSVCR120.dll) when ``TMP`` is absent, which surfaces to the client as
    ``RPC_S_CALL_FAILED`` (-2147023170). Restore it from ``TEMP`` before any
    COM call.
    """
    if os.environ.get("TMP"):
        return
    fallback = os.environ.get("TEMP") or tempfile.gettempdir()
    if fallback:
        os.environ["TMP"] = fallback


def _worker_main(
    run_id: str,
    pr1_path: str,
    database_path: str,
    categories: list[str],
    cancel_event: Any,
    message_queue: Any,
) -> None:
    p2db = None
    p2server = None
    worker_directory = None
    completed_categories = 0
    failed_categories = 0
    message_queue.put({"kind": "progress", "message": "Connecting to the PRO/II COM server."})

    try:
        ensure_com_environment()
        ensure_examples_path()
        p2com = importlib.import_module("P2com")
        worker_directory = tempfile.TemporaryDirectory(prefix="proii-com-mcp-")
        worker_pr1 = copy_simulation_triplet(pr1_path, worker_directory.name)
        p2db, p2server = p2com.instantiate_P2DB(str(worker_pr1))
        for category in categories:
            if cancel_event.is_set():
                finish_run(database_path, run_id, "cancelled")
                message_queue.put({"kind": "finished", "status": "cancelled"})
                return
            message_queue.put({"kind": "progress", "message": f"Extracting {category}."})
            category_warnings: list[str] = []

            try:
                objects = extract_category(
                    p2db, category, warning_callback=category_warnings.append
                )
                count = store_category(database_path, run_id, category, objects)
                completed_categories += 1
                message_queue.put(
                    {"kind": "category", "category": category, "object_count": count}
                )
            except Exception as error:  # noqa: BLE001 - COM/extractor exceptions vary by category.
                failed_categories += 1
                warning = f"{type(error).__name__}: {error}"
                category_warnings.append(warning)
            add_warnings(database_path, run_id, category, category_warnings)
            for warning in category_warnings:
                message_queue.put(
                    {"kind": "warning", "category": category, "message": warning}
                )

        if cancel_event.is_set():
            status = "cancelled"
        elif failed_categories and completed_categories:
            status = "partial"
        elif failed_categories:
            status = "failed"
        else:
            status = "completed"
        finish_run(database_path, run_id, status)
        message_queue.put({"kind": "finished", "status": status})
    except Exception as error:  # noqa: BLE001 - Persist any worker-level COM failure.
        details = f"{type(error).__name__}: {error}"
        finish_run(database_path, run_id, "failed", details)
        message_queue.put(
            {
                "kind": "error",
                "message": details,
                "traceback_tail": traceback.format_exc().splitlines()[-20:],
            }
        )
        message_queue.put({"kind": "finished", "status": "failed"})
    finally:
        if p2db is not None or p2server is not None:
            try:
                p2db = None
                p2server = None
                p2com.cleanup_P2DB(None, None)
            except Exception as error:  # noqa: BLE001 - Report cleanup failures without masking results.
                message_queue.put(
                    {"kind": "warning", "category": "com_cleanup", "message": str(error)}
                )
        if worker_directory is not None:
            _cleanup_worker_directory(worker_directory, message_queue)


def _cleanup_worker_directory(directory: Any, message_queue: Any) -> None:
    error = remove_directory_with_retry(directory.name)
    if error:
        message_queue.put(
            {
                "kind": "warning",
                "category": "temporary_files_cleanup",
                "message": (
                    f"Could not remove temporary simulation copy "
                    f"'{directory.name}': {error}"
                ),
            }
        )


class ExtractionJobManager:
    def __init__(self) -> None:
        self._context = multiprocessing.get_context("spawn")
        self._jobs: dict[str, dict[str, Any]] = {}
        self._lock = threading.Lock()

    def start(
        self,
        pr1_path: str,
        database_path: str | Path,
        categories: list[str] | None = None,
        reuse_existing: bool = True,
    ) -> dict[str, Any]:
        run_info = require_complete_triplet(pr1_path)
        selected = resolve_categories(categories)

        if reuse_existing:
            existing = find_reusable_run(
                database_path, run_info["fingerprint_sha256"], selected
            )
            if existing is not None:
                return {
                    "run_id": existing,
                    "status": "reused",
                    "reused": True,
                    "categories": selected,
                    "files": run_info["files"],
                    "database_path": str(Path(database_path).resolve()),
                    "message": (
                        "An identical simulation was already extracted with these "
                        "categories; returning the existing run instead of duplicating it."
                    ),
                }

        run_id = str(uuid.uuid4())
        cancel_event = self._context.Event()
        message_queue = self._context.Queue()
        process = self._context.Process(
            target=_worker_main,
            args=(
                run_id,
                str(Path(pr1_path).resolve()),
                str(Path(database_path).resolve()),
                selected,
                cancel_event,
                message_queue,
            ),
            name=f"proii-com-{run_id[:8]}",
        )
        state = {
            "run_id": run_id,
            "status": "starting",
            "started_at": time.time(),
            "categories": selected,
            "category_results": [],
            "warnings": [],
            "progress": [],
            "error": None,
            "database_path": str(Path(database_path).resolve()),
            "process": process,
            "cancel_event": cancel_event,
            "message_queue": message_queue,
        }
        create_run(database_path, {"run_id": run_id, **run_info})
        try:
            process.start()
        except Exception as error:
            details = f"{type(error).__name__}: {error}"
            finish_run(database_path, run_id, "failed", details)
            state["status"] = "failed"
            state["error"] = details
            raise
        state["status"] = "running"
        state["files"] = run_info["files"]
        with self._lock:
            self._jobs[run_id] = state
        return self._public_state(state)

    def get(self, run_id: str) -> dict[str, Any]:
        with self._lock:
            state = self._jobs.get(run_id)
            if state is None:
                raise KeyError(f"Unknown extraction job: {run_id}")
            self._drain(state)
            process = state["process"]
            if not process.is_alive() and state["status"] in ("running", "starting"):
                process.join()
                self._drain(state, wait_seconds=0.2)
            if not process.is_alive() and state["status"] in ("running", "starting"):
                state["status"] = "failed"
                state["error"] = f"Extraction worker exited with code {process.exitcode}."
                finish_run(state["database_path"], run_id, "failed", state["error"])
            return self._public_state(state)

    def cancel(self, run_id: str, grace_seconds: float = 2.0) -> dict[str, Any]:
        with self._lock:
            state = self._jobs.get(run_id)
            if state is None:
                raise KeyError(f"Unknown extraction job: {run_id}")
            self._drain(state)
            process = state["process"]
            if state["status"] in ("completed", "partial", "failed", "cancelled"):
                return self._public_state(state)
            state["cancel_event"].set()
            process.join(grace_seconds)
            if process.is_alive():
                process.terminate()
                process.join()
                state["status"] = "cancelled"
                state["error"] = "Worker terminated after cancellation grace period."
                finish_run(
                    state["database_path"],
                    run_id,
                    "cancelled",
                    state["error"],
                )
            else:
                self._drain(state, wait_seconds=0.2)
                if state["status"] not in ("completed", "partial", "failed", "cancelled"):
                    state["status"] = "cancelled"
            return self._public_state(state)

    def _drain(self, state: dict[str, Any], wait_seconds: float = 0.0) -> None:
        message_queue = state["message_queue"]
        wait_for_message = wait_seconds
        while True:
            try:
                if wait_for_message:
                    message = message_queue.get(timeout=wait_for_message)
                    wait_for_message = 0.0
                else:
                    message = message_queue.get_nowait()
            except queue.Empty:
                break
            kind = message.get("kind")
            if kind == "progress":
                state["progress"].append(message["message"])
            elif kind == "category":
                state["category_results"].append(message)
            elif kind == "warning":
                state["warnings"].append(message)
            elif kind == "error":
                state["error"] = message
            elif kind == "finished":
                state["status"] = message["status"]

    @staticmethod
    def _public_state(state: dict[str, Any]) -> dict[str, Any]:
        public = copy.deepcopy(
            {
                key: value
                for key, value in state.items()
                if key not in {"process", "cancel_event", "message_queue"}
            }
        )
        warning_count = len(public["warnings"])
        progress_count = len(public["progress"])
        public["warnings"] = public["warnings"][-50:]
        public["warning_count"] = warning_count
        public["warnings_omitted"] = max(0, warning_count - len(public["warnings"]))
        public["progress"] = public["progress"][-20:]
        public["progress_omitted"] = max(0, progress_count - len(public["progress"]))
        return public


job_manager = ExtractionJobManager()
