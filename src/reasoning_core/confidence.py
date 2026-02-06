from enum import Enum


class ConfidenceMode(Enum):
    FULL = "FULL"
    LIMITED = "LIMITED"
    UNKNOWN = "UNKNOWN"


def compute_confidence_mode(reasoning_metadata: dict) -> ConfidenceMode:
    if reasoning_metadata.get("integrity_limit_triggered", False):
        return ConfidenceMode.UNKNOWN

    if reasoning_metadata.get("stability_warning", False):
        return ConfidenceMode.LIMITED

    if not reasoning_metadata.get("guardrails_passed", False):
        return ConfidenceMode.LIMITED

    return ConfidenceMode.FULL
