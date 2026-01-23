def score_stress(aggregation_summary):
    """
    Assigns a descriptive stress tier based on aggregation summary.
    """

    active = aggregation_summary.get("active_stress_count", 0)
    max_percentile = aggregation_summary.get("max_percentile", 0)

    if active >= 2 and max_percentile >= 90:
        return "elevated"

    if active >= 1 and max_percentile >= 75:
        return "moderate"

    return "low"


if __name__ == "__main__":
    # simple sanity check
    example = {
        "active_stress_count": 1,
        "max_percentile": 93.8,
        "mean_percentile": 93.8
    }

    print(score_stress(example))
