import pandas as pd

def selective_freshness(df, lag_days=2):
    """
    Delay all data by lag_days except the main series 'value'.
    For your CSV, we will just simulate a lag on rolling metrics.
    """
    out = df.copy()

    # Lag the rolling statistics to simulate skew
    rolling_cols = [c for c in df.columns if c.startswith("rolling_")]
    for col in rolling_cols:
        out[col] = out[col].shift(lag_days)

    return out
