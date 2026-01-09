import pandas as pd


def validate_alignment(aligned, event_date, timestamp_col="date"):
    """
    Validate that PRE / EVENT / POST windows contain
    no leaked timestamps.
    """

    event_ts = pd.to_datetime(event_date, utc=True)
    errors = []

    pre_df = aligned.get("pre")
    post_df = aligned.get("post")

    if pre_df is not None and not pre_df.empty:
        if pre_df[timestamp_col].max() >= event_ts:
            errors.append(
                "PRE window contains event-date or future timestamps"
            )

    if post_df is not None and not post_df.empty:
        if post_df[timestamp_col].min() <= event_ts:
            errors.append(
                "POST window contains event-date or past timestamps"
            )

    if errors:
        raise ValueError(" | ".join(errors))
