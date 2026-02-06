import pandas as pd

def apply(df: pd.DataFrame, smooth_window: int = 10) -> pd.DataFrame:
    """
    Smooths alternating rows to create asymmetric behavior.
    
    Args:
        df: Input dataframe with a 'value' column
        smooth_window: Rolling window for smoothing
    
    Returns:
        DataFrame with asymmetric smoothing applied
    """
    df = df.copy()
    smooth = df["value"].rolling(smooth_window, min_periods=1).mean()
    df.loc[df.index % 2 == 0, "value"] = smooth[df.index % 2 == 0]
    return df
