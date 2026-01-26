from datetime import datetime, timezone

def _compute_reasoning(contexts, event_window, metadata):
    """
    Minimal internal computation of reasoning.
    Generates a bundle with contexts, event_window, and metadata.
    """

    # Convert event_window to tuple if single int
    if isinstance(event_window, int):
        event_window = (event_window, event_window)
    
    # Build simple bundle
    bundle = {
        "schema_version": "v0",
        "contexts": [{"context_id": ctx.context_id, "last_date": ctx.last_date.isoformat()} for ctx in contexts],
        "event_window": {"start": event_window[0], "end": event_window[1]},
        "metadata": metadata,
        "generated_at": datetime.now(timezone.utc).isoformat()
    }
    return bundle
