import argparse
import json
from pathlib import Path

import pandas as pd
import yaml

from src.metrics.rolling_mean import rolling_mean
from src.metrics.rolling_std import rolling_std
from src.metrics.deviation import deviation_from_median


METRIC_REGISTRY = {
    "rolling_mean": rolling_mean,
    "rolling_std": rolling_std,
    "deviation_from_median": deviation_from_median,
}


def load_context_config(context_id: str) -> dict:
    path = Path("contexts") / f"{context_id}.yaml"
    with open(path, "r") as f:
        return yaml.safe_load(f)


def load_normalized_data(context_id: str) -> pd.DataFrame:
    """
    Temporary assumption:
    normalized data is already prepared per context.
    (We will generalize later.)
    """
    path = Path("data/processed/normalized.csv")
    return pd.read_csv(path, parse_dates=["date"])


def apply_metrics(df: pd.DataFrame, metrics: list, window: int) -> pd.DataFrame:
    result = df.copy()

    for metric_name in metrics:
        metric_fn = METRIC_REGISTRY[metric_name]
        result[metric_name] = metric_fn(result["value"], window)

    return result


def save_outputs(context_id: str, df: pd.DataFrame, meta: dict):
    out_dir = Path("data/derived")
    out_dir.mkdir(exist_ok=True)

    data_path = out_dir / f"{context_id}_context.csv"
    meta_path = out_dir / f"{context_id}_context.meta.json"

    df.to_csv(data_path, index=False)

    with open(meta_path, "w") as f:
        json.dump(meta, f, indent=2)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--context", required=True)
    parser.add_argument("--window", type=int, default=12)

    args = parser.parse_args()

    config = load_context_config(args.context)
    df = load_normalized_data(args.context)

    df_out = apply_metrics(
        df,
        metrics=config["metrics"],
        window=args.window,
    )

    meta = {
        "context_id": config["context_id"],
        "source": config["source"],
        "metrics": config["metrics"],
        "frequency": config["frequency"],
        "time_range": {
            "start": df["date"].min().isoformat(),
            "end": df["date"].max().isoformat(),
        },
        "last_updated": pd.Timestamp.utcnow().isoformat(),
        "known_limitations": "Uses rolling window; edge values contain NaNs.",
    }

    save_outputs(args.context, df_out, meta)


if __name__ == "__main__":
    main()
