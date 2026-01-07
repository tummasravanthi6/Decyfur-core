import pandas as pd
from pathlib import Path
import yaml

BASE_DIR = Path(__file__).resolve().parents[1]

def main():
    # Load config
    with open(BASE_DIR / "config.yaml", "r") as f:
        config = yaml.safe_load(f)

    raw_path = BASE_DIR / config["paths"]["raw"]
    processed_path = BASE_DIR / config["paths"]["processed"]

    # Read raw CSV
    df = pd.read_csv(raw_path)

    # Lowercase column names
    df.columns = [c.lower() for c in df.columns]

    # Explicit schema mapping for FRED CPI
    if "observation_date" not in df.columns:
        raise ValueError(f"Expected 'observation_date'. Found: {list(df.columns)}")

    if "cpiaucsl" not in df.columns:
        raise ValueError(f"Expected 'cpiaucsl'. Found: {list(df.columns)}")

    # Rename to internal schema
    df = df.rename(columns={
        "observation_date": "date",
        "cpiaucsl": "value"
    })

    # Type enforcement (no filling, no dropping)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    # Sort by time
    df = df.sort_values("date")

    # Ensure output directory exists
    processed_path.parent.mkdir(parents=True, exist_ok=True)

    # Write normalized data
    df.to_csv(processed_path, index=False)

    print(f"Normalized data saved to {processed_path}")

if __name__ == "__main__":
    main()
