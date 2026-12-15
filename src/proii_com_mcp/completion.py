"""Shell completion for the ``proii`` command.

A shell calls ``proii completion COMMAND WORD`` with the word being typed and
prints the candidates that start with it. Stream names come from the case, so
they are read through the same lookup the ``stream`` command uses.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from . import units


def _case_names(word: str) -> list[str]:
    """Return .pr1 files in the folder the word points at."""
    folder = Path(word).expanduser()
    if word.endswith(("\\\\", "/")) and folder.is_dir():
        search_in, prefix = folder, ""
    else:
        search_in, prefix = folder.parent, folder.name
    if not search_in.is_dir():
        return []
    return sorted(
        str(path)
        for path in search_in.glob("*.pr1")
        if path.name.lower().startswith(prefix.lower())
    )


def _cases(word: str, previous: str) -> list[str]:
    """Return case names for the word being typed.

    A partial path may be split across two words: the folder in ``previous``
    and the start of the file name in ``word``. Both spellings are tried.
    """
    if previous and (word and not any(sep in word for sep in ("\\", "/"))):
        joined = _case_names(previous.rstrip("\\/") + "\\" + word)
        if joined:
            return joined
    return _case_names(word) or _case_names(previous)


def _stream_names(pr1_path: str, word: str) -> list[str]:
    """Return the streams of a case whose names start with the word."""
    from .lookup import run_lookup

    try:
        result = run_lookup(pr1_path, "objects", class_name="Stream")
    except Exception:  # noqa: BLE001 - completion must never break the shell
        return []
    names = result["result"]
    return sorted(name for name in names if name.upper().startswith(word.upper()))


def complete(args: argparse.Namespace) -> dict[str, Any]:
    """Return the candidates for the word being typed.

    ``args.previous`` is the word before the one being typed. For a stream
    name it is the case path, so the streams of that case can be completed.
    """
    word = args.word or ""
    previous = args.previous or ""
    symbols = sorted(units._BY_SYMBOL)
    candidates: dict[str, list[str]] = {
        "units": [s for s in symbols if s.startswith(word)],
        "cases": _cases(word, previous),
        "families": [f for f in units.families() if f.startswith(word)],
    }
    if previous.lower().endswith(".pr1"):
        candidates["streams"] = _stream_names(previous, word)
    return candidates


def script(shell: str) -> str:
    """Return a completion script for ``bash`` or ``powershell``.

    Register it once, for example in ``~/.bashrc`` or ``$PROFILE``:

        eval "$(proii completion-script bash)"
        proii completion-script powershell | Out-String | Invoke-Expression
    """
    if shell == "bash":
        return _BASH
    if shell == "powershell":
        return _POWERSHELL
    raise ValueError(f"Unsupported shell {shell!r}. Use bash or powershell.")


_BASH = r"""
_proii() {
    local cur prev
    cur="${COMP_WORDS[COMP_CWORD]}"
    prev="${COMP_WORDS[COMP_CWORD-1]}"
    local candidates
    candidates=$(proii completion "${COMP_WORDS[1]}" "$prev" "$cur" 2>/dev/null \
        | python -c "import json,sys; d=json.load(sys.stdin); print('\n'.join(d.get('streams') or d.get('units') or d.get('cases') or d.get('families') or []))")
    COMPREPLY=( $(compgen -W "$candidates" -- "$cur") )
}
complete -F _proii proii
"""

_POWERSHELL = r"""
Register-ArgumentCompleter -CommandName proii -ScriptBlock {
    param($wordToComplete, $commandAst, $cursorPosition)
    $words = $commandAst.ToString() -split '\s+'
    $previous = if ($words.Count -ge 2) { $words[-2] } else { '' }
    $command = if ($words.Count -ge 2) { $words[1] } else { '' }
    $result = proii completion $command $previous $wordToComplete 2>$null | ConvertFrom-Json
    $list = if ($result.streams) { $result.streams } elseif ($result.units) { $result.units } else { $result.cases }
    $list | ForEach-Object { [System.Management.Automation.CompletionResult]::new($_) }
}
"""
