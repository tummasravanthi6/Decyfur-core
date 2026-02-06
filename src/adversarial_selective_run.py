from .data.load import load_clean_data
from .adversarial_scenarios.selective_freshness import selective_freshness
from .reasoning.pipeline import run_reasoning_pipeline

df = load_clean_data()

df_adv = selective_freshness(
    df,
    favored_context="inflation",
    lag_days=2
)

bundle = run_reasoning_pipeline(
    df_adv,
    run_id="selective_freshness"
)

print("Selective freshness run completed ✅")
