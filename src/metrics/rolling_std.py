import pandas as pd

def rolling_std(series: pd.Series, window: int) -> pd.Series:
    """
    Compute rolling standard deviation for a numeric time series.
    """
    return series.rolling(window=window).std()
