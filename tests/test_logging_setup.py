"""Tests for the logging filters installed by the entry points."""

from __future__ import annotations

import logging

import anyio
import pytest

from proii_com_mcp import logging_setup

LOGGER_NAME = "mcp.server.streamable_http"


@pytest.fixture
def logger():
    target = logging.getLogger(LOGGER_NAME)
    saved = list(target.filters)
    saved_level = target.level
    saved_handlers = list(target.handlers)
    target.handlers = [logging.NullHandler()]
    target.setLevel(logging.DEBUG)
    target.propagate = False
    logging_setup.configure_logging()
    try:
        yield target
    finally:
        target.filters = saved
        target.setLevel(saved_level)
        target.handlers = saved_handlers


def _records(logger: logging.Logger, level: int, message: str, error: BaseException | None):
    emitted: list[logging.LogRecord] = []
    handler = logging.Handler()
    handler.emit = emitted.append
    logger.addHandler(handler)
    try:
        if error is None:
            logger.log(level, message)
        else:
            logger.log(level, message, exc_info=(type(error), error, error.__traceback__))
    finally:
        logger.removeHandler(handler)
    return emitted


def test_closed_session_sse_error_is_dropped(logger):
    """Ending a session closes its streams; that must not be reported as an error."""
    emitted = _records(
        logger,
        logging.ERROR,
        "Error in standalone SSE writer",
        anyio.ClosedResourceError(),
    )

    assert emitted == []


def test_same_message_with_another_exception_is_kept(logger):
    """The message is reused for any writer failure, so only the closed-stream
    case is benign."""
    emitted = _records(
        logger,
        logging.ERROR,
        "Error in standalone SSE writer",
        RuntimeError("writer broke"),
    )

    assert len(emitted) == 1


def test_other_errors_from_the_same_logger_are_kept(logger):
    emitted = _records(
        logger,
        logging.ERROR,
        "Error handling POST request",
        anyio.ClosedResourceError(),
    )

    assert len(emitted) == 1


def test_record_without_an_exception_is_kept(logger):
    emitted = _records(logger, logging.ERROR, "Error in standalone SSE writer", None)

    assert len(emitted) == 1


def test_configure_logging_is_idempotent():
    target = logging.getLogger(LOGGER_NAME)
    saved = list(target.filters)
    try:
        logging_setup.configure_logging()
        logging_setup.configure_logging()
        installed = [f for f in target.filters if type(f) is logging_setup._DropBenignSseClose]
        assert len(installed) == 1
    finally:
        target.filters = saved
