def validate_input_bundle(input_bundle, config):
    if input_bundle is None:
        raise ValueError("input_bundle is missing")

    if not isinstance(input_bundle, dict):
        raise TypeError("input_bundle must be a dict")

    if "contexts" not in input_bundle:
        raise ValueError("contexts missing from input_bundle")

    if not isinstance(input_bundle["contexts"], list):
        raise TypeError("contexts must be a list")

    if len(input_bundle["contexts"]) == 0:
        raise ValueError("no contexts provided")
