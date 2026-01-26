from src.validation.reasoning_guardrails import validate_reasoning_inputs
from src.reasoning._internal import _compute_reasoning

def run_reasoning(contexts, event_window, metadata):
    """
    Entry point for computing reasoning.

    Args:
        contexts (list): List of Context objects
        event_window (int or tuple): Event window for reasoning
        metadata (dict): Run metadata

    Returns:
        dict: reasoning bundle
    """
    # Validate all inputs
    validate_reasoning_inputs(contexts, event_window, metadata)
    
    # Compute reasoning
    return _compute_reasoning(contexts, event_window, metadata)
