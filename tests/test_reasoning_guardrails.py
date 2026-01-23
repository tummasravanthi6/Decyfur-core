# tests/test_reasoning_guardrails.py

import pytest
from datetime import datetime, timedelta, timezone
from src.validation.reasoning_guardrails import validate_reasoning_inputs, ReasoningInvalidError

# --------------------------
# Helper class to simulate contexts
# --------------------------
class FakeContext:
    def __init__(self, last_date):
        self.last_date = last_date

# --------------------------
# Test 1: Valid run
# --------------------------
def test_valid_run():
    now = datetime.now(timezone.utc)  # UTC-aware current time
    ctx1 = FakeContext(last_date=now)
    ctx2 = FakeContext(last_date=now)
    event_window = 7
    metadata = {"example": True, "run_time": now}  # Must include 'run_time'

    # Should NOT raise error
    assert validate_reasoning_inputs([ctx1, ctx2], event_window, metadata) is True

# --------------------------
# Test 2: Invalid run (stale context)
# --------------------------
def test_invalid_run_stale_context():
    now = datetime.now(timezone.utc)
    ctx1 = FakeContext(last_date=now)
    ctx2 = FakeContext(last_date=now - timedelta(days=100))  # Stale context
    event_window = 7
    metadata = {"example": True, "run_time": now}

    # Should raise ReasoningInvalidError
    with pytest.raises(ReasoningInvalidError):
        validate_reasoning_inputs([ctx1, ctx2], event_window, metadata)

# --------------------------
# Test 3: Invalid run (misaligned contexts)
# --------------------------
def test_invalid_run_misaligned_contexts():
    now = datetime.now(timezone.utc)
    ctx1 = FakeContext(last_date=now)
    ctx2 = FakeContext(last_date=now - timedelta(days=2))  # More than 1 day skew
    event_window = 7
    metadata = {"example": True, "run_time": now}

    with pytest.raises(ReasoningInvalidError):
        validate_reasoning_inputs([ctx1, ctx2], event_window, metadata)

# --------------------------
# Test 4: Invalid run (missing run_time metadata)
# --------------------------
def test_invalid_run_missing_metadata():
    now = datetime.now(timezone.utc)
    ctx1 = FakeContext(last_date=now)
    ctx2 = FakeContext(last_date=now)
    event_window = 7
    metadata = {"example": True}  # Missing 'run_time'

    with pytest.raises(ReasoningInvalidError):
        validate_reasoning_inputs([ctx1, ctx2], event_window, metadata)
