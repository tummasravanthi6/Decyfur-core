import pandas as pd

CSV_FILE = "data/derived/scenario_comparison.csv"

# Thresholds for suspicious changes
WINDOW_CHANGE_THRESHOLD = 100  # adjust as needed
CONTEXT_COUNT_CHANGE_THRESHOLD = 0  # any change is suspicious

def main():
    df = pd.read_csv(CSV_FILE)
    
    for _, row in df.iterrows():
        warnings = []
        if row["window_change"] > WINDOW_CHANGE_THRESHOLD:
            warnings.append(f"window_change={row['window_change']}")
        if row["context_count_change"] > CONTEXT_COUNT_CHANGE_THRESHOLD:
            warnings.append(f"context_count_change={row['context_count_change']}")
        
        if warnings:
            print(f"⚠ Suspicious stability detected in scenario '{row['scenario']}': {', '.join(warnings)}")

if __name__ == "__main__":
    main()
