import pandas as pd
from pathlib import Path
import yaml

BASE_DIR = Path(__file__).resolve().parents[1]

def main():
    # Load config
    with open(BASE_DIR / "config.yaml", "r") as f:
        config = yaml.safe_load(f)

    processed_path = BASE_DIR / config["paths"]["processed"]
    derived_path = BASE_DIR / config["paths"]["derived"]

    # Read normalized data
    df = pd.read_csv(processed_path)

    # Ensure correct types
    df["date"] = pd.to_datetime(df["date"])
    df["value"] = pd.to_numeric(df["value"])

    df = df.sort_values("date")

    # --- Context metrics ---
    df["rolling_mean_12"] = df["value"].rolling(window=12).mean()
    df["rolling_std_12"] = df["value"].rolling(window=12).std()
    df["rate_of_change"] = df["value"].pct_change()

    # Ensure output directory exists
    derived_path.parent.mkdir(parents=True, exist_ok=True)

    # Write derived metrics
    df.to_csv(derived_path, index=False)

    print(f"Context metrics saved to {derived_path}")

if __name__ == "__main__":
    main()
