from datetime import datetime, timedelta
import pandas as pd

from src.reasoning.run import run_reasoning
from src.validation.reasoning_guardrails import ReasoningInvalidError



now = datetime.utcnow()

dates = pd.date_range(now - timedelta(days=10), now, freq="D")

ctx_a = {
    "name": "A",
    "data": pd.Series(range(len(dates)), index=dates),
}

ctx_b = {
    "name": "B",
    "data": pd.Series(range(len(dates)), index=dates),
}

event_window = (now - timedelta(days=7), now)
metadata = {"run_time": now}


print("=== VALID RUN ===")
result = run_reasoning([ctx_a, ctx_b], event_window, metadata)
print("OK:", result.keys())


print("\n=== INVALID RUN (missing latest data) ===")
ctx_b_bad = {
    "name": "B",
    "data": ctx_b["data"].iloc[:-5],
}

try:
    run_reasoning([ctx_a, ctx_b_bad], event_window, metadata)
except ReasoningInvalidError as e:
    print("REFUSED:", e)
