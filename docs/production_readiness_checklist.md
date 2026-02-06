# Production Readiness Checklist — DECYFUR v0

This checklist defines the minimum conditions required for the v0 reasoning core
to be considered production-safe.

All items must be true.

---

## Determinism

- [x] All outputs are deterministic given the same inputs
- [x] No randomness or non-seeded processes exist
- [x] No time-of-run dependencies affect results

---

## Reproducibility

- [x] All artifacts can be regenerated from raw inputs
- [x] No manual steps are required to recompute outputs
- [x] Code paths are explicit and inspectable

---

## State & Side Effects

- [x] No hidden global state
- [x] No caching that changes results silently
- [x] No background recomputation

---

## Data Provenance

- [x] Every artifact has a clear source
- [x] All transformations are documented
- [x] Metadata files exist where applicable

---

## Temporal Integrity

- [x] All datasets are time- or event-indexed
- [x] No forward-looking data leaks into history
- [x] Timestamps are explicit and consistent

---

## Scope Control

- [x] Only artifacts listed in v0_manifest.json are included
- [x] All other artifacts are explicitly excluded
- [x] No optional or conditional logic affects inclusion

---

## Interpretability

- [x] Every artifact can be explained in under 1 minute
- [x] No composite or opaque metrics exist
- [x] Outputs support inspection, not conclusions
