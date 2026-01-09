import pandas as pd
from pathlib import Path

# Load normalized comparison-ready data
df = pd.read_csv(
    "data/derived/comparison_ready/inflation_unemployment_normalized.csv",
    parse_dates=["date"]
)

# Simple divergence measure
df["divergence"] = (df["inflation_z"] - df["unemployment_z"]).abs()

# Rolling instability
WINDOW = 12  # months
THRESHOLD = df["divergence"].rolling(WINDOW).mean().mean()

df["rolling_divergence"] = df["divergence"].rolling(WINDOW).mean()
df["unstable"] = df["rolling_divergence"] > THRESHOLD

# Extract instability windows
windows = []
current_start = None

for _, row in df.iterrows():
    if row["unstable"] and current_start is None:
        current_start = row["date"]
    elif not row["unstable"] and current_start is not None:
        windows.append({
            "start_date": current_start,
            "end_date": row["date"]
        })
        current_start = None

if current_start is not None:
    windows.append({
        "start_date": current_start,
        "end_date": df["date"].iloc[-1]
    })

windows_df = pd.DataFrame(windows)

# Save output
OUTPUT_DIR = Path("data/derived/comparison_ready")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

output_path = OUTPUT_DIR / "instability_windows.csv"
windows_df.to_csv(output_path, index=False)

print(f"Instability windows found: {len(windows_df)}")
print(f"Saved → {output_path}")

