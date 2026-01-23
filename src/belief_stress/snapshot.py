import json
from datetime import date

from belief_stress.normalize import build_stress_component
from belief_stress.aggregate import aggregate_stress
from belief_stress.score import score_stress


def build_belief_stress_snapshot():
    belief_id = "soft_landing_assumption"
    today = date.today().isoformat()

    components = [build_stress_component()]
    aggregation = aggregate_stress(components)
    tier = score_stress(aggregation)

    snapshot = {
        "belief_id": belief_id,
        "as_of_date": today,
        "contexts_evaluated": ["inflation", "labor"],
        "stress_components": components,
        "aggregation_summary": aggregation,
        "stress_tier": tier,
        "limitations": [
            "Does not predict outcomes",
            "Does not recommend actions",
            "Does not assess belief correctness"
        ]
    }

    return snapshot


if __name__ == "__main__":
    snapshot = build_belief_stress_snapshot()

    output_path = f"data/belief_stress/belief_stress_{snapshot['as_of_date']}.json"

    with open(output_path, "w") as f:
        json.dump(snapshot, f, indent=2)

    print(f"Saved belief stress snapshot → {output_path}")
