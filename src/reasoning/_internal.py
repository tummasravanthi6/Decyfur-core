from src.divergence import compute_divergence
from src.belief_stress.compute import compute_belief_stress



def _compute_reasoning(contexts, event_window, metadata):
    return {
        "divergence": compute_divergence(contexts, event_window),
        "stress": compute_belief_stress(contexts, event_window),
        "metadata": metadata,
    }
