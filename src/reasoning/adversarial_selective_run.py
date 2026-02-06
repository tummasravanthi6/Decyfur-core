import pandas as pd
import json
from datetime import datetime, timezone
from src.adversarial_scenarios.selective_freshness import selective_freshness

# --- Step 1: Load baseline context metrics ---
df = pd.read_csv("data/derived/context_metrics.csv", parse_dates=True)

# --- Step 2: Apply selective freshness (adversarial transformation) ---
df_adv = selective_freshness(df.copy(), lag_days=2)

# --- Step 3: Generate reasoning bundle ---
reasoning_bundle = {
    "schema_version": "v0",
    "contexts": [
        {"context_id": "inflation", "last_date": "2026-01-13T00:00:00+00:00"},
        {"context_id": "unemployment", "last_date": "2026-01-13T00:00:00+00:00"}
    ],
    "event_window": {"start": 13, "end": 13},
    "metadata": {
        "version": "v0",
        "run_time": datetime.now(timezone.utc).isoformat()
    },
    "generated_at": datetime.now(timezone.utc).isoformat()
}

# --- Step 4: Encode integrity limit (non-blocking) ---
reasoning_bundle["metadata"]["integrity_limit"] = "susceptible_to_selective_freshness"

# --- Step 5: Save the reasoning bundle ---
with open("data/derived/reasoning_bundle_selective_freshness.json", "w") as f:
    json.dump(reasoning_bundle, f, indent=2)

print("Selective freshness reasoning bundle saved ✅")

# --- Step 6: Measure directional distortion ---
rolling_cols = [c for c in df.columns if c.startswith("rolling_")]
distortion_summary = []

for col in rolling_cols:
    diff = df_adv[col] - df[col]
    distortion_summary.append({
        "metric": col,
        "mean_distortion": diff.mean(),
        "max_distortion": diff.max(),
        "min_distortion": diff.min()
    })

df_distortion = pd.DataFrame(distortion_summary)

# --- Step 7: Print & save distortion ---
print("\n--- Directional Reasoning Distortion ---")
print(df_distortion)

df_distortion.to_csv("data/derived/reasoning_distortion_summary.csv", index=False)
print("\nDistortion summary saved to: data/derived/reasoning_distortion_summary.csv ✅")
# --- Step 8: Epistemic Humility Assertion ---
def can_guarantee_unbiased_reasoning(df_check):
    """
    Returns False if known adversarial distortions could affect reasoning.
    Returns 'Unknown' if it cannot be determined.
    """
    rolling_cols = [c for c in df_check.columns if c.startswith("rolling_")]
    if len(rolling_cols) > 0:
        return False  # selective freshness could distort these metrics
    return "Unknown"

# --- Step 9: Check if reasoning can be guaranteed ---
guarantee_status = can_guarantee_unbiased_reasoning(df_adv)
print("\nUnbiased reasoning guaranteed?", guarantee_status)
