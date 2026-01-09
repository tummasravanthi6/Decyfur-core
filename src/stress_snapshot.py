import pandas as pd
from pathlib import Path

# Load normalized comparison data
df = pd.read_csv(
    "data/derived/comparison_ready/inflation_unemployment_normalized.csv",
    parse_dates=["date"]
)

# Compute divergence (absolute z-score spread)
df["divergence"] = (df["inflation_z"] - df["unemployment_z"]).abs()

# Load instability windows
windows = pd.read_csv(
    "data/derived/comparison_ready/instability_windows.csv",
    parse_dates=["start_date", "end_date"]
)

snapshots = []

for _, row in windows.iterrows():
    start = row["start_date"]
    end = row["end_date"]

    window_df = df[(df["date"] >= start) & (df["date"] <= end)]

    if window_df.empty:
        continue

    snapshot = {
        "start_date": start.strftime("%Y-%m-%d"),
        "end_date": end.strftime("%Y-%m-%d"),
        "mean_divergence": round(window_df["divergence"].mean(), 3),
        "max_divergence": round(window_df["divergence"].max(), 3),
        "observations": int(len(window_df))
    }

    snapshots.append(snapshot)

# Convert to DataFrame
snapshots_df = pd.DataFrame(snapshots)

# Save output
OUTPUT_DIR = Path("data/snapshots/stress")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

output_path = OUTPUT_DIR / "stress_snapshots_summary.csv"
snapshots_df.to_csv(output_path, index=False)

print(f"Stress snapshots saved: {len(snapshots_df)}")
print(f"Output → {output_path}")
