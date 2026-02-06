# Failure Mode Analysis — DECYFUR v0

This document enumerates known ways the v0 reasoning core can silently break,
mislead, or degrade without obvious errors.

No mitigations are proposed here.
Awareness only.

---

## 1. Macro Liquidity Context

Artifact:
- data/derived/macro_liquidity_context.csv

### How this could silently break
- Upstream liquidity data may be revised without version change
- Time index could shift from monthly to irregular without detection

### What would make it misleading
- Rolling statistics may smooth structural breaks
- Missing data forward-filled could imply stability that did not exist

### Assumptions this relies on
- Liquidity measures are comparable across time
- Reported values reflect real conditions, not policy artifacts

---

## 2. Inflation–Unemployment Divergence

Artifact:
- data/derived/divergence/inflation_unemployment_divergence.csv

### How this could silently break
- Input series may use different revision schedules
- Alignment window may drift from intended policy period

### What would make it misleading
- Divergence magnitude may increase due to scaling, not behavior
- Long-term trends may dominate short-term dynamics

### Assumptions this relies on
- Inflation and unemployment are meaningfully comparable
- Divergence is interpreted descriptively, not normatively

---

## 3. Instability Windows

Artifact:
- data/derived/divergence/instability_windows.csv

### How this could silently break
- Threshold definitions may change without notice
- Window length may be altered upstream

### What would make it misleading
- Instability may reflect noise, not regime change
- Sparse events may exaggerate perceived stress

### Assumptions this relies on
- Volatility reflects uncertainty, not data errors
- Windows are interpreted contextually

---

## 4. Reasoning Bundle

Artifact:
- bundles/reasoning/event_bundle_v0.json

### How this could silently break
- Artifact references may become stale
- Included files may be recomputed after bundling

### What would make it misleading
- Context may be interpreted as explanation
- Bundle may be mistaken for conclusion

### Assumptions this relies on
- Bundle is static and immutable
- Consumers understand it is non-decisional
