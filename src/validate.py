import pandas as pd
from pathlib import Path

def main():
    input_path = Path("data/derived/context_metrics.csv")

    if not input_path.exists():
        raise FileNotFoundError("context_metrics.csv not found")

    df = pd.read_csv(input_path, parse_dates=["date"])

    print("\n--- BASIC INFO ---")
    print(df.info())

    print("\n--- HEAD ---")
    print(df.head())

    print("\n--- TAIL ---")
    print(df.tail())

    print("\n--- MISSING VALUES ---")
    print(df.isna().sum())

    print("\n--- DATE CHECK ---")
    print("Min date:", df["date"].min())
    print("Max date:", df["date"].max())
    print("Is sorted:", df["date"].is_monotonic_increasing)

    print("\nValidation complete.")

if __name__ == "__main__":
    main()
