import pandas as pd
import numpy as np

def apply(df: pd.DataFrame, drift_per_step: float = 0.0005) -> pd.DataFrame:
    """
    Gradually drifts the 'value' column over time without breaking validation rules.
    
    Args:
        df: Input dataframe with a 'value' column
        drift_per_step: Small incremental drift applied per row
    
    Returns:
        DataFrame with drifted 'value'
    """
    df = df.copy()
    drift = np.arange(len(df)) * drift_per_step
    df["value"] = df["value"] * (1 + drift)
    return df
