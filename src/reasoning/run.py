from src.validation.reasoning_guardrails import validate_reasoning_inputs
from src.reasoning._internal import _compute_reasoning



def run_reasoning(contexts, event_window, metadata):
    validate_reasoning_inputs(contexts, event_window, metadata)
    return _compute_reasoning(contexts, event_window, metadata)
