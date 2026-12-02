"""Shared test setup: Powertools settings, sample API Gateway events, and a fake Lambda context."""

import json
import os
from collections.abc import Callable
from pathlib import Path
from typing import Any, cast

import pytest
from aws_lambda_powertools.utilities.typing import LambdaContext

# Read by Powertools when its objects are created, so set them before the package is imported.
os.environ.setdefault("POWERTOOLS_TRACE_DISABLED", "true")
os.environ.setdefault("POWERTOOLS_METRICS_NAMESPACE", "tests")
os.environ.setdefault("POWERTOOLS_SERVICE_NAME", "tests")

EVENTS_DIR = Path(__file__).resolve().parents[1] / "events"


class FakeLambdaContext:
    """The attributes Powertools reads from a Lambda context, with fixed values."""

    function_name = "test-function"
    function_version = "$LATEST"
    invoked_function_arn = "arn:aws:lambda:us-east-1:123456789012:function:test-function"
    memory_limit_in_mb = 256
    aws_request_id = "00000000-0000-0000-0000-000000000000"
    log_group_name = "/aws/lambda/test-function"
    log_stream_name = "2026/12/02/[$LATEST]0000"

    def get_remaining_time_in_millis(self) -> int:
        """Return a fixed remaining time, as a real context would."""
        return 10_000


@pytest.fixture
def lambda_context() -> LambdaContext:
    """A fake context; cast because it implements only what the handler reads."""
    return cast(LambdaContext, FakeLambdaContext())


@pytest.fixture
def load_event() -> Callable[[str], dict[str, Any]]:
    """Return a loader for the sample events in events/."""

    def load(name: str) -> dict[str, Any]:
        event: dict[str, Any] = json.loads((EVENTS_DIR / name).read_text(encoding="utf-8"))
        return event

    return load


@pytest.fixture
def with_path(load_event: Callable[[str], dict[str, Any]]) -> Callable[..., dict[str, Any]]:
    """Return a loader for a sample event with its raw path (and HTTP path) replaced."""

    def load(name: str, path: str) -> dict[str, Any]:
        event = load_event(name)
        event["rawPath"] = path
        event["requestContext"]["http"]["path"] = path
        return event

    return load
