ALLOWED_LLM_CAPABILITIES = {
    "summarization",
    "rephrasing",
    "explanation",
    "comparison",
}


class LLMCapabilityError(Exception):
    pass


def validate_capability(capability: str):
    if capability not in ALLOWED_LLM_CAPABILITIES:
        raise LLMCapabilityError(
            f"LLM capability '{capability}' is not allowed"
        )
