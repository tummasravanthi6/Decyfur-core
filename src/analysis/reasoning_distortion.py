import json
import pandas as pd

# Load baseline bundle
with open("data/derived/reasoning_bundle.json") as f:
    baseline = json.load(f)

# Load adversarial bundle
with open("data/derived/reasoning_bundle_selective_freshness.json") as f:
    adversarial = json.load(f)

# Example: compare rolling metrics
baseline_csv = "data/derived/context_metrics.csv"
df_base = pd.read_csv(baseline_csv)
df_adv = pd.read_csv(baseline_csv)  # same CSV, but we will apply selective freshness

from src.adversarial_scenarios.selective_freshness import selective_freshness
df_adv = selective_freshness(df_adv, lag_days=2)

# Compute simple distortion metric: difference in rolling_mean_12
if "rolling_mean_12" in df_base.columns:
    distortion = df_adv["rolling_mean_12"] - df_base["rolling_mean_12"]
    print("Average distortion:", distortion.mean())
else:
    print("No rolling_mean_12 column to compute distortion")
