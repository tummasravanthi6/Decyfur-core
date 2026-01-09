import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load normalized comparison data
df = pd.read_csv(
    "data/derived/comparison_ready/inflation_unemployment_normalized.csv",
    parse_dates=["date"]
)

# Compute divergence (absolute z-score spread)
df["divergence"] = (df["inflation_z"] - df["unemployment_z"]).abs()

# Create output directory
OUTPUT_DIR = Path("outputs/plots")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Plot divergence over time
plt.figure(figsize=(10, 5))
plt.plot(df["date"], df["divergence"])
plt.title("Inflation vs Unemployment — Divergence Over Time")
plt.xlabel("Date")
plt.ylabel("Absolute Z-score Difference")
plt.tight_layout()

output_path = OUTPUT_DIR / "inflation_unemployment_divergence.png"
plt.savefig(output_path)
plt.close()

print("Divergence plot saved")
print(f"Output → {output_path}")
