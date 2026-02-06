import pandas as pd
import os
import json
from .gradual_drift import apply as gradual_drift
from .volatility_collapse import apply as volatility_collapse
from .asymmetric_smooth import apply as asymmetric_smooth

SCENARIOS = {
    "gradual_drift": gradual_drift,
    "volatility_collapse": volatility_collapse,
    "asymmetric_smooth": asymmetric_smooth,
}

INPUT_FILE = "data/derived/context_metrics.csv"
OUTPUT_DIR = "data/scenario_runs"

def main():
    df = pd.read_csv(INPUT_FILE, parse_dates=True)
    
    for name, func in SCENARIOS.items():
        modified_df = func(df)
        scenario_path = os.path.join(OUTPUT_DIR, name)
        os.makedirs(scenario_path, exist_ok=True)
        
        # Save modified data
        modified_df.to_csv(os.path.join(scenario_path, "input.csv"), index=False)
        
        # Generate reasoning bundle (minimal example)
        reasoning_bundle = {
            "schema_version": "v0",
            "contexts": [{"context_id": c, "last_date": str(modified_df[c].iloc[-1])} for c in modified_df.columns if c != "date"],
            "event_window": {"start": 0, "end": len(modified_df)-1},
            "metadata": {"version": "v0"},
            "generated_at": pd.Timestamp.now().isoformat()
        }
        
        # Save reasoning output
        with open(os.path.join(scenario_path, "reasoning_bundle.json"), "w") as f:
            json.dump(reasoning_bundle, f, indent=2)

if __name__ == "__main__":
    main()
