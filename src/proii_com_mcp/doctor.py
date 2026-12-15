"""Check the environment the PRO/II server depends on.

Each check returns a status and a message, so ``proii doctor`` can show what
is wrong and what to do about it in one place.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

#: The COM class PRO/II v10.2 registers for its database server.
COM_CLASS = "SimSciDbs.Database.102"

#: The default port the web and MCP server listens on.
DEFAULT_PORT = 8765

OK = "ok"
WARNING = "warning"
ERROR = "error"


def _check_com_registration() -> dict[str, Any]:
    """Check that the PRO/II COM server is registered."""
    try:
        import winreg
    except ImportError:
        return {"status": WARNING, "check": "COM registration", "message": "Not on Windows."}
    try:
        winreg.CloseKey(winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, COM_CLASS))
    except OSError:
        return {
            "status": ERROR,
            "check": "COM registration",
            "message": f"{COM_CLASS} is not registered. Install or repair PRO/II.",
        }
    return {"status": OK, "check": "COM registration", "message": f"{COM_CLASS} is registered."}


def _check_temp() -> dict[str, Any]:
    """Check that TMP is set, which the PRO/II COM server needs to start."""
    if os.environ.get("TMP"):
        return {"status": OK, "check": "TMP", "message": f"TMP is {os.environ['TMP']}"}
    if os.environ.get("TEMP"):
        return {
            "status": WARNING,
            "check": "TMP",
            "message": "TMP is not set. The server restores it from TEMP before any COM call.",
        }
    return {
        "status": ERROR,
        "check": "TMP",
        "message": "Neither TMP nor TEMP is set. The PRO/II COM server cannot start.",
    }


def _check_server(port: int) -> dict[str, Any]:
    """Check whether the web and MCP server answers on a port."""
    url = f"http://127.0.0.1:{port}/api/health"
    try:
        with urllib.request.urlopen(url, timeout=3) as response:
            body = response.read().decode("utf-8", "replace")
    except (TimeoutError, urllib.error.URLError, OSError):
        return {
            "status": WARNING,
            "check": "server",
            "message": f"Nothing is listening on port {port}. Start it with: proii serve",
        }
    return {
        "status": OK,
        "check": "server",
        "message": f"The server answers on port {port}: {body}",
    }


def _check_server_units(port: int) -> dict[str, Any]:
    """Check that a running server has the current unit table.

    A server keeps the code it started with, so it can serve old unit factors
    after the table is corrected. Converting one value through the server and
    comparing it with the local table shows whether they agree.
    """
    from . import units

    expected = units.convert(1.0, "m3/s", "ft3/h")
    try:
        import json

        request = urllib.request.Request(
            f"http://127.0.0.1:{port}/api/convert",
            data=json.dumps({"value": 1.0, "from_unit": "m3/s", "to_unit": "ft3/h"}).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=5) as response:
            served = json.loads(response.read().decode("utf-8"))["value"]
    except (TimeoutError, urllib.error.URLError, OSError, KeyError, ValueError):
        return {
            "status": WARNING,
            "check": "server units",
            "message": "The server did not answer a conversion. Is it running the current code?",
        }
    if abs(served - expected) > abs(expected) * 1e-9:
        return {
            "status": ERROR,
            "check": "server units",
            "message": (
                f"The server converts 1 m3/s to {served} ft3/h but this code gives {expected}. "
                "Restart it with: proii serve"
            ),
        }
    return {"status": OK, "check": "server units", "message": "The server has the current unit table."}


def _check_orphaned_processes() -> dict[str, Any]:
    """Check for PRO/II processes left behind by a timed-out lookup."""
    try:
        output = subprocess.run(
            ["tasklist", "/FI", "IMAGENAME eq p2oledbs.exe", "/NH", "/FO", "CSV"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return {"status": WARNING, "check": "orphaned processes", "message": "Could not list processes."}
    count = output.count("p2oledbs.exe")
    if count:
        return {
            "status": WARNING,
            "check": "orphaned processes",
            "message": (
                f"{count} p2oledbs.exe process(es) are running. They may hold case files open. "
                "Stop them in Task Manager if no PRO/II window is using them."
            ),
        }
    return {"status": OK, "check": "orphaned processes", "message": "No stray PRO/II processes."}


def _check_locked_folders() -> dict[str, Any]:
    """Check for lookup folders that a timed-out lookup left in the temp directory."""
    folder = Path(tempfile.gettempdir())
    leftovers = [path for path in folder.glob("proii-lookup-*") if path.is_dir()]
    if leftovers:
        return {
            "status": WARNING,
            "check": "lookup folders",
            "message": (
                f"{len(leftovers)} proii-lookup-* folder(s) are in {folder}. "
                "Delete them if no lookup is running."
            ),
        }
    return {"status": OK, "check": "lookup folders", "message": "No leftover lookup folders."}


def _check_git() -> dict[str, Any]:
    """Check that git is on PATH, which the pre-commit hook needs."""
    if shutil.which("git"):
        return {"status": OK, "check": "git", "message": "git is on PATH."}
    return {
        "status": WARNING,
        "check": "git",
        "message": "git is not on PATH. Add C:\\Program Files\\Git\\cmd to PATH before committing.",
    }


def check(port: int = DEFAULT_PORT) -> dict[str, Any]:
    """Run every check and return them with an overall status."""
    results = [
        _check_com_registration(),
        _check_temp(),
        _check_server(port),
        _check_server_units(port),
        _check_orphaned_processes(),
        _check_locked_folders(),
        _check_git(),
    ]
    worst = next(
        (level for level in (ERROR, WARNING) if any(r["status"] == level for r in results)),
        OK,
    )
    return {"status": worst, "checks": results}
