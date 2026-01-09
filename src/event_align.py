import pandas as pd
from datetime import timedelta


def align_event_windows(
    df: pd.DataFrame,
    event_date: str,
    timestamp_col: str = "date",
    pre_days: int = 30,
    post_days: int = 30,
):
    """
    Slice a context dataframe into PRE / EVENT / POST windows
    around a fixed event date.

    Boundaries:
    PRE   : [event_date - pre_days, event_date)
    EVENT : [event_date]
    POST  : (event_date, event_date + post_days]
    """

    df = df.copy()

    # Ensure UTC timestamps
    df[timestamp_col] = pd.to_datetime(df[timestamp_col], utc=True)
    event_ts = pd.to_datetime(event_date, utc=True)

    pre_start = event_ts - timedelta(days=pre_days)
    post_end = event_ts + timedelta(days=post_days)

    pre_df = df[
        (df[timestamp_col] >= pre_start) &
        (df[timestamp_col] < event_ts)
    ]

    event_df = df[df[timestamp_col] == event_ts]

    post_df = df[
        (df[timestamp_col] > event_ts) &
        (df[timestamp_col] <= post_end)
    ]

    return {
        "pre": pre_df,
        "event": event_df,
        "post": post_df,
    }
