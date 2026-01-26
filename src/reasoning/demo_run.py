from datetime import datetime, timezone
from src.reasoning.run import run_reasoning

# -----------------------------
# Minimal context objects
# -----------------------------
class Context:
    def __init__(self, context_id, last_date):
        self.context_id = context_id
        self.last_date = last_date  # datetime object

# Two contexts to satisfy guardrails
ctx_a = Context("inflation", datetime(2026, 1, 13, tzinfo=timezone.utc))
ctx_b = Context("unemployment", datetime(2026, 1, 13, tzinfo=timezone.utc))

contexts = [ctx_a, ctx_b]

# -----------------------------
# Event window as tuple (required by guardrails)
# -----------------------------
event_window = (13, 13)  # Must be int or tuple of two ints

# -----------------------------
# Metadata
# -----------------------------
metadata = {
    "version": "v0",
    "run_time": datetime.now(timezone.utc).isoformat()
}

# -----------------------------
# Run reasoning
# -----------------------------
try:
    reasoning_bundle = run_reasoning(contexts, event_window, metadata)
    print("=== REASONING BUNDLE ===")
    print(reasoning_bundle)
except Exception as e:
    print("=== ERROR ===")
    print(e)
