"""Start the web and MCP server from the command line.

``proii serve`` starts the same application ``proii-com-web`` starts, with the
host and port chosen on the command line.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from typing import Any

from .doctor import DEFAULT_PORT


def config_entry(port: int) -> str:
    """Return the ``mcp-config.json`` entry that registers this server."""
    return json.dumps(
        {"proii-com-mcp": {"type": "http", "url": f"http://127.0.0.1:{port}/mcp/"}},
        indent=2,
    )


def _wait_until_up(host: str, port: int, seconds: float = 15.0) -> bool:
    """Return whether the server answers within ``seconds``."""
    deadline = time.monotonic() + seconds
    url = f"http://127.0.0.1:{port}/api/health"
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=2):
                return True
        except (urllib.error.URLError, OSError):
            time.sleep(0.5)
    return False


def _listening_process(port: int) -> int | None:
    """Return the PID listening on a port, or None."""
    try:
        output = subprocess.run(
            ["netstat", "-ano", "-p", "tcp"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    for line in output.splitlines():
        parts = line.split()
        listening = len(parts) >= 5 and parts[0].upper() == "TCP" and parts[3].upper() == "LISTENING"
        if listening and parts[1].endswith(f":{port}"):
            try:
                return int(parts[4])
            except ValueError:
                return None


def restart_if_running(port: int = DEFAULT_PORT) -> dict[str, Any]:
    """Restart the server if one is listening on ``port``; otherwise do nothing.

    Called by the post-commit hook, so a server that is running picks up the
    code that was just committed.
    """
    pid = _listening_process(port)
    if pid is None:
        return {"status": "not running", "port": port}
    subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], check=False, capture_output=True)
    for _ in range(20):
        if _listening_process(port) is None:
            break
        time.sleep(0.5)
    args = argparse.Namespace(host="127.0.0.1", port=port, detach=True, reload=False)
    result = run(args)
    return {"status": "restarted", "port": port, "previous_pid": pid, **(result or {})}


def run(args: argparse.Namespace) -> dict[str, Any] | None:
    """Start the server in the foreground, or in the background with --detach."""
    if args.detach:
        command = [
            sys.executable,
            "-m",
            "proii_com_mcp.web.app",
        ]
        environment = dict(os.environ, PROII_WEB_HOST=args.host, PROII_WEB_PORT=str(args.port))
        subprocess.Popen(
            command,
            env=environment,
            creationflags=getattr(subprocess, "DETACHED_PROCESS", 0)
            | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if not _wait_until_up(args.host, args.port):
            raise RuntimeError(f"The server did not start on port {args.port} within 15 seconds.")
        return {
            "status": "running",
            "url": f"http://{args.host}:{args.port}",
            "mcp_endpoint": f"http://{args.host}:{args.port}/mcp/",
            "mcp_config": json.loads(config_entry(args.port)),
        }

    os.environ["PROII_WEB_HOST"] = args.host
    os.environ["PROII_WEB_PORT"] = str(args.port)
    from .web.app import main as web_main

    if args.reload:
        import uvicorn

        from .web.app import configure_logging

        configure_logging()
        uvicorn.run(
            "proii_com_mcp.web.app:app",
            host=args.host,
            port=args.port,
            log_level="info",
            reload=True,
            reload_dirs=[os.path.dirname(os.path.dirname(os.path.abspath(__file__)))],
        )
        return None
    web_main()
    return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["restart-if-running"])
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    arguments = parser.parse_args()
    print(json.dumps(restart_if_running(arguments.port)))
