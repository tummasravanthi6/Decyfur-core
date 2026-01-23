# src/validation/reasoning_guardrails.py

from datetime import datetime, timedelta, timezone

# --------------------------
# Custom exception
# --------------------------
class ReasoningInvalidError(Exception):
    pass

# --------------------------
# Hard guardrail validator
# --------------------------
def validate_reasoning_inputs(contexts, event_window, metadata):
    """
    Raises ReasoningInvalidError if reasoning should NOT be computed.
    Enforces:
      - At least 2 contexts
      - Contexts have 'last_date' attribute
      - Context timestamps aligned
      - Event window is reasonable
      - Metadata contains 'run_time'
    """

    # Must have at least 2 contexts
    if len(contexts) < 2:
        raise ReasoningInvalidError("Need at least 2 contexts to compute reasoning")

    # Check metadata
    if "run_time" not in metadata:
        raise ReasoningInvalidError("Missing run_time metadata")

    # Check event window
    if event_window < 1:
        raise ReasoningInvalidError(f"Event window too small: {event_window}")

    # Current time (UTC-aware)
    now = datetime.now(timezone.utc)

    # Check all contexts
    last_dates = []
    for ctx in contexts:
        # Must have 'last_date' attribute
        if not hasattr(ctx, "last_date"):
            raise ReasoningInvalidError("Context missing 'last_date' attribute")

        last_date = ctx.last_date
        # Ensure last_date is UTC-aware
        if last_date.tzinfo is None:
            raise ReasoningInvalidError(
                f"Context last_date must be timezone-aware: {last_date}"
            )

        # Stale context: >30 days difference from now
        if (now - last_date).days > 30:
            raise ReasoningInvalidError(f"Context too stale: last_date={last_date}")

        last_dates.append(last_date)

    # Check alignment: max skew between contexts <= 1 day
    max_date = max(last_dates)
    min_date = min(last_dates)
    if (max_date - min_date).days > 1:
        raise ReasoningInvalidError(
            f"Contexts misaligned: max skew={(max_date - min_date).days} days"
        )

    # All checks passed → reasoning can run
    return True

