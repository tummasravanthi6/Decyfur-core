def aggregate_stress(components):
    """
    Deterministic aggregation of belief stress components.
    No weighting. No prediction. Fully inspectable.
    """

    percentiles = [
        c["historical_percentile"]
        for c in components
        if c.get("historical_percentile") is not None
    ]

    return {
        "aggregation_method": "mean_historical_percentile",
        "component_count": len(percentiles),
        "aggregate_percentile": round(sum(percentiles) / len(percentiles), 1)
        if percentiles else None
    }
