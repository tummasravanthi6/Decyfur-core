import json
import numpy as np


def compute_change_summary(pre_df, post_df, value_col):
    """
    Describe how a context changed between PRE and POST windows.
    No interpretation. No causality.
    """

    summary = {
        "direction": None,
        "magnitude": None,
        "volatility_change": None,
        "regime_shift": False,
    }

    # Handle empty windows explicitly
    if pre_df is None or post_df is None:
        return summary

    if pre_df.empty or post_df.empty:
        return summary

    pre_mean = pre_df[value_col].mean()
    post_mean = post_df[value_col].mean()

    diff = post_mean - pre_mean

    if diff > 0:
        summary["direction"] = "↑"
    elif diff < 0:
        summary["direction"] = "↓"
    else:
        summary["direction"] = "↔"

    summary["magnitude"] = diff

    pre_vol = pre_df[value_col].std()
    post_vol = post_df[value_col].std()

    summary["volatility_change"] = post_vol - pre_vol

    return summary


def write_change_summary(summary, output_path):
    with open(output_path, "w") as f:
        json.dump(summary, f, indent=2)
