from src.llm.llm_pipeline import run_llm_assistant
from src.llm.output_validator import LLMOutputRejectedError


def mock_llm_bad(_):
    return "Inflation will likely rise because prices are increasing."


approved_claim = {
    "claim_type": "observational",
    "confidence_mode": "FULL",
    "content": {
        "metric": "CPI YoY",
        "value": 3.2,
    },
}


try:
    run_llm_assistant(
        capability="explanation",
        approved_claim_bundle=approved_claim,
        llm_call_fn=mock_llm_bad,
    )
    print("ERROR: This output should have been rejected")
except LLMOutputRejectedError as e:
    print("REJECTED OUTPUT (as expected):")
    print(e)
