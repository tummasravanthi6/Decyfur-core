import json
from src.reasoning.demo_run import run_full_reasoning
import pandas as pd

# Load baseline data
df = pd.read_csv("data/derived/context_metrics.csv", parse_dates=True)

# Run reasoning
reasoning_bundle = run_full_reasoning(df)

# Save to file
with open("data/derived/reasoning_bundle.json", "w") as f:
    json.dump(reasoning_bundle, f, default=str, indent=2)

print("Baseline reasoning bundle saved ✅")
