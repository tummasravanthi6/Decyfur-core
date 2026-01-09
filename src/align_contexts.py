import pandas as pd
import os

# Load raw context files
inflation = pd.read_csv("data/raw/fred_cpi.csv")
unemployment = pd.read_csv("data/raw/UNRATE.csv")

# Parse dates
inflation["date"] = pd.to_datetime(inflation["observation_date"])
unemployment["date"] = pd.to_datetime(unemployment["observation_date"])

# Select and rename value columns
inflation = inflation[["date", "CPIAUCSL"]].rename(
    columns={"CPIAUCSL": "value_inflation"}
)

unemployment = unemployment[["date", "UNRATE"]].rename(
    columns={"UNRATE": "value_unemployment"}
)

# Align on shared dates
aligned = pd.merge(
    inflation,
    unemployment,
    on="date",
    how="inner"
)

# Z-score normalization
aligned["inflation_z"] = (
    aligned["value_inflation"] - aligned["value_inflation"].mean()
) / aligned["value_inflation"].std()

aligned["unemployment_z"] = (
    aligned["value_unemployment"] - aligned["value_unemployment"].mean()
) / aligned["value_unemployment"].std()

# Sanity check
print(aligned[["inflation_z", "unemployment_z"]].describe())

# Ensure output directory exists
os.makedirs("data/derived/aligned", exist_ok=True)

# Save normalized aligned output
aligned.to_csv(
    "data/derived/aligned/inflation_unemployment_normalized.csv",
    index=False
)

