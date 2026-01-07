import pandas as pd

def rolling_mean(series: pd.Series, window: int) -> pd.Series:
    """
    Compute rolling mean for a numeric time series.
    """
    return series.rolling(window=window).mean()
