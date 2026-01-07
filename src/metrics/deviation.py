import pandas as pd

def deviation_from_median(series: pd.Series, window: int) -> pd.Series:
    """
    Deviation of values from rolling median.
    """
    median = series.rolling(window=window).median()
    return series - median
