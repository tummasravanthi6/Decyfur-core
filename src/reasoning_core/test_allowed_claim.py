from src.reasoning_core.output import emit_reasoning_output
from src.reasoning_core.claims import ClaimType

metadata = {
    "guardrails_passed": True,
    "invariants_passed": True,
    "stability_warning": False,
    "integrity_limit_triggered": False,
}

output = emit_reasoning_output(
    content={
        "metric": "CPI YoY",
        "value": 3.2,
        "delta_3m": 0.4,
    },
    claim_type=ClaimType.OBSERVATIONAL,
    reasoning_metadata=metadata,
)

print(output)
