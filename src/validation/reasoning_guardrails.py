from datetime import datetime, timezone

class ReasoningInvalidError(Exception):
    """Raised when reasoning inputs fail validation."""
    pass


def validate_reasoning_inputs(contexts, event_window, metadata):
    """
    Validates inputs for the reasoning pipeline.

    Args:
        contexts (list): List of context objects. Each must have 'context_id' and 'last_date' (datetime).
        event_window (int or tuple): Event window as int or tuple of two ints.
        metadata (dict): Run metadata. Must contain 'run_time'.

    Raises:
        ReasoningInvalidError: If any validation fails.
    """
    # -----------------------------
    # Check contexts
    # -----------------------------
    if not isinstance(contexts, list) or len(contexts) < 2:
        raise ReasoningInvalidError("Need at least 2 contexts to compute reasoning")

    for ctx in contexts:
        if not hasattr(ctx, "context_id") or not hasattr(ctx, "last_date"):
            raise ReasoningInvalidError("Context missing 'context_id' or 'last_date' attribute")
        if not isinstance(ctx.last_date, datetime):
            raise ReasoningInvalidError("'last_date' must be a datetime object")

    # -----------------------------
    # Check event_window
    # -----------------------------
    if not (isinstance(event_window, int) or 
            (isinstance(event_window, tuple) and len(event_window) == 2 and all(isinstance(x, int) for x in event_window))):
        raise ReasoningInvalidError("Event window must be int or tuple of two ints")

    # -----------------------------
    # Check metadata
    # -----------------------------
    if not isinstance(metadata, dict):
        raise ReasoningInvalidError("Metadata must be a dict")
    if "run_time" not in metadata:
        raise ReasoningInvalidError("Missing 'run_time' in metadata")
    if isinstance(metadata["run_time"], str):
        try:
            metadata["run_time"] = datetime.fromisoformat(metadata["run_time"])
        except Exception:
            raise ReasoningInvalidError("'run_time' string must be ISO 8601 datetime")

    if not isinstance(metadata["run_time"], datetime):
        raise ReasoningInvalidError("'run_time' must be datetime object")
