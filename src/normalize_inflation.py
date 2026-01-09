import pandas as pd

# Load aligned data
df = pd.read_csv(
    "data/derived/aligned/inflation_unemployment_aligned.csv",
    parse_dates=["date"]
)

# Select inflation series only
inflation = df[["date", "value_inflation"]].copy()

# Rolling Z-score normalization
WINDOW = 52  # 52 months (~4 years)

rolling_mean = inflation["value_inflation"].rolling(WINDOW).mean()
rolling_std = inflation["value_inflation"].rolling(WINDOW).std()

inflation["normalized_inflation"] = (
    inflation["value_inflation"] - rolling_mean
) / rolling_std

# Drop rows where normalization is not defined
inflation = inflation.dropna(subset=["normalized_inflation"])

# Save normalized output
inflation.to_csv(
    "data/derived/comparison_ready/inflation_normalized.csv",
    index=False
)

# Basic check
print("Normalized inflation rows:", len(inflation))
print(
    "Date range:",
    inflation["date"].min(),
    "->",
    inflation["date"].max()
)
