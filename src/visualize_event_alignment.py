import pandas as pd
import matplotlib.pyplot as plt


def plot_event_alignment(
    df,
    event_date,
    timestamp_col,
    value_col,
    pre_days,
    post_days,
):
    """
    Visual sanity check for event alignment.
    No interpretation. No annotations.
    """

    df = df.copy()
    df[timestamp_col] = pd.to_datetime(df[timestamp_col], utc=True)
    event_ts = pd.to_datetime(event_date, utc=True)

    plt.figure()
    plt.plot(df[timestamp_col], df[value_col])
    plt.axvline(event_ts)

    plt.axvspan(
        event_ts - pd.Timedelta(days=pre_days),
        event_ts,
        alpha=0.1,
    )

    plt.axvspan(
        event_ts,
        event_ts + pd.Timedelta(days=post_days),
        alpha=0.1,
    )

    plt.show()
