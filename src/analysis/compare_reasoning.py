import os
import json
import pandas as pd

BASELINE_FILE = "data/derived/reasoning_bundle.json"
SCENARIO_DIR = "data/scenario_runs"
OUTPUT_FILE = "data/derived/scenario_comparison.csv"

def load_bundle(file_path):
    with open(file_path, "r") as f:
        return json.load(f)

def compute_deltas(baseline, scenario):
    # Example numeric comparison
    # We'll use counts of contexts and event_window differences
    baseline_context_count = len(baseline["contexts"])
    scenario_context_count = len(scenario["contexts"])
    
    baseline_window = baseline["event_window"]["end"] - baseline["event_window"]["start"]
    scenario_window = scenario["event_window"]["end"] - scenario["event_window"]["start"]
    
    delta = {
        "baseline_context_count": baseline_context_count,
        "scenario_context_count": scenario_context_count,
        "context_count_change": scenario_context_count - baseline_context_count,
        "baseline_window": baseline_window,
        "scenario_window": scenario_window,
        "window_change": scenario_window - baseline_window
    }
    return delta

def main():
    baseline = load_bundle(BASELINE_FILE)
    results = []

    for scenario_name in os.listdir(SCENARIO_DIR):
        scenario_path = os.path.join(SCENARIO_DIR, scenario_name, "reasoning_bundle.json")
        if not os.path.exists(scenario_path):
            continue
        scenario = load_bundle(scenario_path)
        delta = compute_deltas(baseline, scenario)
        delta["scenario"] = scenario_name
        results.append(delta)

    df = pd.DataFrame(results)
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"Scenario comparison saved to {OUTPUT_FILE} ✅")
    print(df)

if __name__ == "__main__":
    main()
