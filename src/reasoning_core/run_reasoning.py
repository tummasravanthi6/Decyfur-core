from src.reasoning_core.validation.validate_input import validate_input_bundle
from src.reasoning_core.invariants.core_invariants import check_core_invariants
from src.reasoning_core.signals.stability import compute_stability_signals
from src.reasoning_core.scenarios.compute_scenarios import compute_reasoning
from src.reasoning_core.outputs.build_output import build_output
from src.reasoning_core.known_limits import get_known_limits

def run_reasoning(input_bundle, config):
    """
    THE ONLY AUTHORIZED REASONING ENTRYPOINT
    """

    validate_input_bundle(input_bundle, config)

    state = compute_reasoning(input_bundle, config)

    check_core_invariants(state)

    signals = compute_stability_signals(state)

    output = build_output(state)

    return {
        "reasoning_output": output,
        "metadata": {
            "stability_signals": signals,
            "known_limits": get_known_limits(),
        },
    }
