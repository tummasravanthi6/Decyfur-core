from  src.reasoning_core.claims import ClaimType


class ClaimRejectedError(Exception):
    pass


def is_claim_allowed(claim_type: ClaimType, reasoning_metadata: dict) -> bool:
    # Absolute bans
    if claim_type in {
        ClaimType.PREDICTIVE,
        ClaimType.PRESCRIPTIVE,
    }:
        return False

    # Hard requirements
    if not reasoning_metadata.get("guardrails_passed", False):
        return False

    if not reasoning_metadata.get("invariants_passed", False):
        return False

    if reasoning_metadata.get("stability_warning", False):
        return False

    if reasoning_metadata.get("integrity_limit_triggered", False):
        return False

    return True
