from enum import Enum

class LLMRole(str, Enum):
    SUMMARIZER = "summarizer"
    REPHRASER = "rephraser"
    EXPLAINER = "explainer"
    COMPARATOR = "comparator"


ALLOWED_LLM_ACTIONS = {
    LLMRole.SUMMARIZER,
    LLMRole.REPHRASER,
    LLMRole.EXPLAINER,
    LLMRole.COMPARATOR,
}


DISALLOWED_LLM_BEHAVIORS = {
    "create_facts",
    "infer_causality",
    "predict_outcomes",
    "assign_confidence",
    "override_metadata",
}