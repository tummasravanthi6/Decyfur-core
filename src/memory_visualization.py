import json
import matplotlib.pyplot as plt

paths = [
    "data/reasoning_memory/2022-03-15/reasoning_memory.json",
    "data/reasoning_memory/2022-03-20/reasoning_memory.json"
]

dates = []
stress_levels = []

mapping = {
    "low": 1,
    "elevated": 2,
    "high": 3
}

for path in paths:
    with open(path) as f:
        snap = json.load(f)
        dates.append(snap["as_of_date"])
        stress_levels.append(
            mapping[snap["stress_indicators"]["overall_level"]]
        )

plt.figure()
plt.plot(dates, stress_levels, marker="o")
plt.axvline("2022-03-16")
plt.xlabel("Date")
plt.ylabel("Stress Level")
plt.title("Reasoning Stress Over Time")
plt.show()
