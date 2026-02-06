from src.reasoning_core.output import emit_reasoning_output
from src.reasoning_core.claims import ClaimType


metadata = {
    "guardrails_passed": True,
    "invariants_passed": True,
    "stability_warning": False,
    "integrity_limit_triggered": False,
}

emit_reasoning_output(
    content={"text": "Rates will fall next quarter"},
    claim_type=ClaimType.PREDICTIVE,
    reasoning_metadata=metadata,
)
