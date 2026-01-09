import pandas as pd
import os

# Load normalized aligned data
df = pd.read_csv(
    "data/derived/aligned/inflation_unemployment_normalized.csv",
    parse_dates=["date"]
)

# Compute divergence
df["divergence"] = (df["inflation_z"] - df["unemployment_z"]).abs()

# Sanity check
print(df["divergence"].describe())

# Ensure output directory exists
os.makedirs("data/derived/divergence", exist_ok=True)

# Save divergence output
df[["date", "divergence"]].to_csv(
    "data/derived/divergence/inflation_unemployment_divergence.csv",
    index=False
)
