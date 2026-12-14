"""Logging configuration shared by the stdio and web entry points."""

from __future__ import annotations

import logging
from typing import Any

#: The MCP streamable-HTTP server logs this when a client ends its session.
#: ``terminate()`` closes the session's memory streams, so the standalone SSE
#: writer's pending ``receive()`` raises ``ClosedResourceError``. That is the
#: normal end of every session, not a failure, and it is logged once per
#: session at ERROR level with a full traceback.
_BENIGN_SSE_MESSAGE = "Error in standalone SSE writer"
_BENIGN_SSE_EXCEPTION = "ClosedResourceError"


class _DropBenignSseClose(logging.Filter):
    """Drop the SSE-writer record that merely reports a closed session.

    The filter matches on both the message and the exception type. The same
    logger reports a dozen genuine failures through ``logger.exception``, and
    the same message is used for any exception raised in the writer, so
    matching on the logger name or the message alone would hide real errors.
    """

    def filter(self, record: logging.LogRecord) -> bool:
        if record.getMessage() != _BENIGN_SSE_MESSAGE:
            return True
        error: Any = record.exc_info[1] if record.exc_info else None
        if error is None:
            return True
        return type(error).__name__ != _BENIGN_SSE_EXCEPTION


def configure_logging() -> None:
    """Install the project's logging filters. Safe to call more than once."""
    target = logging.getLogger("mcp.server.streamable_http")
    if not any(isinstance(item, _DropBenignSseClose) for item in target.filters):
        target.addFilter(_DropBenignSseClose())
