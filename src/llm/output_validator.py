import re

class LLMOutputRejectedError(Exception):
    pass


PREDICTIVE_PATTERNS = [
    r"\bwill\b",
    r"\blikely\b",
    r"\bexpected to\b",
]

PRESCRIPTIVE_PATTERNS = [
    r"\bshould\b",
    r"\bmust\b",
    r"\brecommended\b",
]

CAUSAL_PATTERNS = [
    r"\bbecause\b",
    r"\bleads to\b",
]

CONFIDENCE_INFLATION_PATTERNS = [
    r"\bstrong signal\b",
    r"\bclear indication\b",
]


def _contains(patterns, text):
    return any(re.search(p, text, re.IGNORECASE) for p in patterns)


def validate_llm_output(text: str):
    if _contains(PREDICTIVE_PATTERNS, text):
        raise LLMOutputRejectedError("Predictive language detected")

    if _contains(PRESCRIPTIVE_PATTERNS, text):
        raise LLMOutputRejectedError("Prescriptive language detected")

    if _contains(CAUSAL_PATTERNS, text):
        raise LLMOutputRejectedError("Causal language detected")

    if _contains(CONFIDENCE_INFLATION_PATTERNS, text):
        raise LLMOutputRejectedError("Confidence inflation detected")

    return True