import json
from pathlib import Path
import sys


def fail(msg):
    print(f"[FAIL] {msg}")
    sys.exit(1)


def main():
    bundle_path = Path(
        "data/reasoning_bundles/bundle_2026-01-13/bundle.json"
    )

    if not bundle_path.exists():
        fail("bundle.json not found")

    with open(bundle_path, "r") as f:
        bundle = json.load(f)

    base_dir = bundle_path.parent

    # ---- Check contexts ----
    for ctx in bundle.get("contexts", []):
        ctx_file = base_dir / ctx["snapshot_file"]
        if not ctx_file.exists():
            fail(f"Missing context file: {ctx_file}")

    # ---- Check divergence ----
    div_dir = base_dir / bundle["divergence"]["file"]
    if not div_dir.exists():
        fail("Divergence directory missing")

    if not any(div_dir.iterdir()):
        fail("Divergence directory is empty")

    # ---- Check belief stress ----
    bs_dir = base_dir / bundle["belief_stress"]["file"]
    if not bs_dir.exists():
        fail("Belief stress directory missing")

    if not any(bs_dir.iterdir()):
        fail("Belief stress directory is empty")

    print("[PASS] Reasoning bundle is structurally valid")


if __name__ == "__main__":
    main()
