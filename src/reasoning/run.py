from src.validation.reasoning_guardrails import validate_reasoning_inputs
from src.validation.reasoning_invariants import run_all_invariants

from src.reasoning._internal import _compute_reasoning



def run_reasoning(contexts, event_window, metadata):
    validation_report = validate_reasoning_inputs(contexts, event_window, metadata)

    reasoning_bundle = _compute_reasoning(contexts, event_window, metadata)

    run_all_invariants(
        contexts=contexts,
        divergence_matrix=reasoning_bundle["divergence"]["matrix"],
        reasoning_bundle=reasoning_bundle,
        validation_report=validation_report,
    )

    return reasoning_bundle
