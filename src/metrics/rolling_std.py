import pandas as pd

def rolling_std(series: pd.Series, window: int) -> pd.Series:
    """
    Compute rolling standard deviation for a numeric time series.
    """
    return series.rolling(window=window).std()

def belief_dispersion_index(series: pd.Series, window: int = 7) -> pd.Series:
    """
    Compute the Belief Dispersion Index (BDI) as the rolling standard deviation
    of market probability values over a fixed window.
    """
    return rolling_std(series, window)
