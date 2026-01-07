import subprocess
import sys

PIPELINE_STEPS = [
    ("Ingestion", ["python", "src/ingest.py"]),
    ("Normalization", ["python", "src/normalize.py"]),
    ("Context Metrics", ["python", "src/compute_context.py"]),
    ("Validation", ["python", "src/validate.py"]),
]

def run_step(name, command):
    print(f"\n=== Running: {name} ===")
    result = subprocess.run(command)

    if result.returncode != 0:
        print(f"❌ {name} failed")
        sys.exit(1)

    print(f"✅ {name} completed successfully")

def main():
    print("Starting DECYFUR Day-1 context pipeline")

    for name, command in PIPELINE_STEPS:
        run_step(name, command)

    print("\nAll pipeline steps completed successfully.")

if __name__ == "__main__":
    main()
