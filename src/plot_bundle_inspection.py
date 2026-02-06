import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ---- Paths ----
BASE = Path("data/reasoning_bundles/bundle_2026-01-13")

context_file = BASE / "contexts" / "inflation_context.csv"
divergence_dir = BASE / "divergence"

# ---- Load data ----
context = pd.read_csv(context_file, parse_dates=["date"])
context = context.sort_values("date")

# Normalize for visual comparison
context["value_norm"] = (
    context["value"] - context["value"].mean()
) / context["value"].std()

# Pick first divergence file
div_file = next(divergence_dir.iterdir())
div = pd.read_csv(div_file, parse_dates=["date"])

# ---- Plot ----
plt.figure(figsize=(10, 5))

plt.plot(context["date"], context["value_norm"], label="Context (normalized)")

plt.plot(div["date"], div["divergence"], label="Divergence", linestyle="--")

# Event marker
event_date = pd.to_datetime("2026-01-13")
plt.axvline(event_date)

plt.title("Reasoning Bundle Inspection View")
plt.xlabel("Date")
plt.ylabel("Normalized Units")

plt.legend()
plt.tight_layout()
plt.show()
