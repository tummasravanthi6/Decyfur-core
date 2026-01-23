# src/validation/reasoning_invariants.py

def invariant_min_contexts(contexts):
    assert contexts is not None, "Contexts missing"
    assert len(contexts) >= 2, "At least 2 contexts required"


def invariant_divergence_symmetric(divergence_matrix):
    for (a, b), value in divergence_matrix.items():
        reverse = divergence_matrix.get((b, a))
        assert reverse == value, f"Divergence asymmetry: {(a, b)}"


def invariant_immutable_artifacts(reasoning_bundle):
    artifacts = reasoning_bundle.get("artifacts", [])
    for a in artifacts:
        assert a.get("immutable") is True, "Mutable artifact referenced"


def invariant_guardrails_triggered(validation_report):
    assert validation_report.get("guardrails_passed") is True, "Guardrails not enforced"


def run_all_invariants(*, contexts, divergence_matrix, reasoning_bundle, validation_report):
    invariant_guardrails_triggered(validation_report)
    invariant_min_contexts(contexts)
    invariant_divergence_symmetric(divergence_matrix)
    invariant_immutable_artifacts(reasoning_bundle)
