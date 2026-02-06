import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# -----------------------------
# Paths
# -----------------------------
INPUT_CSV = Path("data/derived/scenario_comparison.csv")
OUTPUT_DIR = Path("data/derived/scenario_analysis")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv(INPUT_CSV)
print("✅ Loaded scenario comparison CSV")
print(df)

# -----------------------------
# Add Absolute Change Columns
# -----------------------------
df["abs_context_change"] = df["context_count_change"].abs()
df["abs_window_change"] = df["window_change"].abs()

# -----------------------------
# Descriptive Summary
# -----------------------------
summary = df[["scenario", "context_count_change", "window_change",
              "abs_context_change", "abs_window_change"]]
summary_path = OUTPUT_DIR / "scenario_summary.csv"
summary.to_csv(summary_path, index=False)
print(f"✅ Summary saved → {summary_path}")
print(summary)

# -----------------------------
# Visualization
# -----------------------------
# 1️⃣ Context Count Change
plt.figure(figsize=(8, 4))
plt.bar(df["scenario"], df["context_count_change"], color="skyblue")
plt.title("Context Count Change per Scenario")
plt.ylabel("Context Count Change")
plt.xlabel("Scenario")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "context_change.png")
plt.show()

# 2️⃣ Event Window Change
plt.figure(figsize=(8, 4))
plt.bar(df["scenario"], df["window_change"], color="salmon")
plt.title("Event Window Change per Scenario")
plt.ylabel("Window Change")
plt.xlabel("Scenario")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "window_change.png")
plt.show()

print(f"✅ Charts saved → {OUTPUT_DIR}")
