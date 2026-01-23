import pandas as pd
import os

def compute_divergence(contexts, event_window):
    """
    Compute divergence between inflation and unemployment from aligned data.
    contexts: list of dicts with 'data' key (unused for now)
    event_window: tuple(start, end) datetime
    """
    # Load normalized aligned data
    df = pd.read_csv(
        "data/derived/aligned/inflation_unemployment_normalized.csv",
        parse_dates=["date"]
    )

    # Restrict to event window
    start, end = event_window
    df = df[(df["date"] >= start) & (df["date"] <= end)]

    # Compute divergence
    df["divergence"] = (df["inflation_z"] - df["unemployment_z"]).abs()

    # Sanity check
    print(df["divergence"].describe())

    # Ensure output directory exists
    os.makedirs("data/derived/divergence", exist_ok=True)

    # Save divergence output
    out_path = "data/derived/divergence/inflation_unemployment_divergence.csv"
    df[["date", "divergence"]].to_csv(out_path, index=False)

    return df["divergence"]
