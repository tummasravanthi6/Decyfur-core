import pandas as pd
from pathlib import Path

# Load aligned data
df = pd.read_csv(
    "data/derived/aligned/inflation_unemployment_aligned.csv",
    parse_dates=["date"]
)

# Z-score normalization
df["inflation_z"] = (
    df["value_inflation"] - df["value_inflation"].mean()
) / df["value_inflation"].std()

df["unemployment_z"] = (
    df["value_unemployment"] - df["value_unemployment"].mean()
) / df["value_unemployment"].std()

# Output path
OUTPUT_DIR = Path("data/derived/comparison_ready")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

output_path = OUTPUT_DIR / "inflation_unemployment_normalized.csv"
df.to_csv(output_path, index=False)

print("Normalized dataset saved")
print(f"Output → {output_path}")
