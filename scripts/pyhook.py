"""Run a module with the project's own interpreter.

``language: system`` hooks run whichever ``python`` comes first on PATH, which
may be another program's bundled interpreter with no project packages
installed. This wrapper launches the module with the interpreter named by
``PROII_PYTHON``, falling back to the project's virtual environment.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

_VENV_PYTHON = Path(__file__).resolve().parent.parent / ".venv" / "Scripts" / "python.exe"


def main() -> None:
    if len(sys.argv) < 3 or sys.argv[1] != "-m":
        raise SystemExit("usage: pyhook.py -m MODULE [ARGS...]")
    interpreter = os.environ.get("PROII_PYTHON") or str(_VENV_PYTHON)
    if not Path(interpreter).is_file():
        raise SystemExit(
            f"pyhook: interpreter not found: {interpreter}. "
            "Set PROII_PYTHON to the python of the environment you installed "
            "the dev dependencies into."
        )
    raise SystemExit(subprocess.call([interpreter, "-m", *sys.argv[2:]]))


if __name__ == "__main__":
    main()
