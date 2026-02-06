import json

PRE_PATH = "data/reasoning_memory/2022-03-15/reasoning_memory.json"
POST_PATH = "data/reasoning_memory/2022-03-20/reasoning_memory.json"
OUT_PATH = "data/reasoning_memory/post_event_summary_sample_event.json"


def load(path):
    with open(path, "r") as f:
        return json.load(f)


def extract_context_ids(snapshot):
    return {c["context_id"] for c in snapshot["contexts_used"]}


def compare_overall_stress(pre, post):
    return {
        "pre": pre["stress_indicators"]["overall_level"],
        "post": post["stress_indicators"]["overall_level"]
    }


def compare_components(pre, post):
    pre_map = {c["name"]: c["level"] for c in pre["stress_indicators"]["components"]}
    post_map = {c["name"]: c["level"] for c in post["stress_indicators"]["components"]}

    changes = []
    for name in set(pre_map) | set(post_map):
        if pre_map.get(name) != post_map.get(name):
            changes.append({
                "component": name,
                "pre": pre_map.get(name),
                "post": post_map.get(name)
            })
    return changes


def compare_assumptions(pre, post):
    pre_set = {a["assumption"] for a in pre["assumptions"]}
    post_set = {a["assumption"] for a in post["assumptions"]}

    return {
        "held": list(pre_set & post_set),
        "dropped": list(pre_set - post_set),
        "new": list(post_set - pre_set)
    }


def main():
    pre = load(PRE_PATH)
    post = load(POST_PATH)

    summary = {
        "event_id": pre["event_id"],
        "context_changes": {
            "removed": list(extract_context_ids(pre) - extract_context_ids(post)),
            "added": list(extract_context_ids(post) - extract_context_ids(pre))
        },
        "overall_stress_change": compare_overall_stress(pre, post),
        "component_stress_changes": compare_components(pre, post),
        "assumption_changes": compare_assumptions(pre, post)
    }

    with open(OUT_PATH, "w") as f:
        json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
