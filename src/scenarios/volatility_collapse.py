import pandas as pd

def apply(df: pd.DataFrame, window: int = 20, collapse_factor: float = 0.3) -> pd.DataFrame:
    """
    Collapses short-term volatility while keeping the long-term level roughly unchanged.
    
    Args:
        df: Input dataframe with a 'value' column
        window: Rolling window size for local mean
        collapse_factor: Fraction of original deviation retained
    
    Returns:
        DataFrame with volatility collapsed
    """
    df = df.copy()
    mean = df["value"].rolling(window, min_periods=1).mean()
    df["value"] = mean + (df["value"] - mean) * collapse_factor
    return df
