from src.llm.capabilities import validate_capability
from src.llm.output_validator import validate_llm_output


def run_llm_assistant(
    *,
    capability: str,
    approved_claim_bundle: dict,
    llm_call_fn,
):
    # 1. Capability gate
    validate_capability(capability)

    # 2. Only approved data reaches the LLM
    llm_input = {
        "claim_type": approved_claim_bundle["claim_type"],
        "confidence_mode": approved_claim_bundle["confidence_mode"],
        "content": approved_claim_bundle["content"],
    }

    # 3. Call LLM
    llm_text = llm_call_fn(llm_input)

    # 4. Hard output validation
    validate_llm_output(llm_text)

    return llm_text
