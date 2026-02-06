def check_core_invariants(state):
    if not isinstance(state, dict):
        raise TypeError("state must be dict")

    if "stress" not in state:
        raise ValueError("stress missing from state")

    stress = state["stress"]

    if stress.isna().any():
        raise ValueError("NaN stress detected")

    if (stress < 0).any():
        raise ValueError("negative stress forbidden")
