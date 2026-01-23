import pandas as pd
from pathlib import Path


def compute_percentile(series, current_value):
    """
    Returns historical percentile of current_value
    within the full historical series.
    """
    return round((series < current_value).mean() * 100, 2)


def load_divergence_data():
    """
    Loads divergence data from the derived folder.
    Assumes a single CSV inside data/derived/divergence/.
    """
    divergence_path = Path("data/derived/divergence")
    files = list(divergence_path.glob("*.csv"))

    if not files:
        raise FileNotFoundError("No divergence CSV found")

    return pd.read_csv(files[0], parse_dates=["date"])


def build_stress_component():
    df = load_divergence_data().sort_values("date")

    latest = df.iloc[-1]

    current_value = latest["divergence"]
    percentile = compute_percentile(df["divergence"], current_value)

    window_active = percentile >= 75

    return {
        "component": "cross_context_divergence",
        "source_context": "inflation_vs_labor",
        "metric": "divergence",
        "current_value": float(round(current_value, 3)),
        "historical_percentile": float(percentile),
        "window_active": bool(window_active)
    }
if __name__ == "__main__":
    component = build_stress_component()
    print(component)
