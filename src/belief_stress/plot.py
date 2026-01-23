import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ----------------------------
# Load divergence time series
# ----------------------------
divergence_path = Path("data/derived/divergence/inflation_unemployment_divergence.csv")


df = pd.read_csv(divergence_path, parse_dates=["date"])
df = df.sort_values("date")

# ----------------------------
# Identify stress windows
# ----------------------------
stress_threshold = df["divergence"].quantile(0.9)
df["stress_window"] = df["divergence"] >= stress_threshold

# ----------------------------
# Plot
# ----------------------------
plt.figure(figsize=(10, 5))

plt.plot(df["date"], df["divergence"])
plt.fill_between(
    df["date"],
    df["divergence"],
    where=df["stress_window"],
    alpha=0.3
)

plt.title("Cross-Context Divergence Over Time")
plt.xlabel("Date")
plt.ylabel("Divergence")

plt.tight_layout()
plt.show()
