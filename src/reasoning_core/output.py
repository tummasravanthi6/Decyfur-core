from src.reasoning_core.claim_gate import is_claim_allowed, ClaimRejectedError
from src.reasoning_core.confidence import compute_confidence_mode
from src.reasoning_core.claims import ClaimType



def emit_reasoning_output(
    content: dict,
    claim_type: ClaimType,
    reasoning_metadata: dict,
):
    if not is_claim_allowed(claim_type, reasoning_metadata):
        raise ClaimRejectedError(
            f"Claim type '{claim_type.value}' is not allowed."
        )

    confidence_mode = compute_confidence_mode(reasoning_metadata)

    return {
        "claim_type": claim_type.value,
        "confidence_mode": confidence_mode.value,
        "content": content,
    }
