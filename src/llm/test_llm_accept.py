from src.llm.llm_pipeline import run_llm_assistant


def mock_llm_ok(_):
    return (
        "The data reports CPI year-over-year at 3.2%, "
        "with a recent increase of 0.4 percentage points."
    )


approved_claim = {
    "claim_type": "observational",
    "confidence_mode": "FULL",
    "content": {
        "metric": "CPI YoY",
        "value": 3.2,
        "delta_3m": 0.4,
    },
}


output = run_llm_assistant(
    capability="summarization",
    approved_claim_bundle=approved_claim,
    llm_call_fn=mock_llm_ok,
)

print("ACCEPTED OUTPUT:")
print(output)