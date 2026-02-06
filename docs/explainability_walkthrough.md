\# Explainability Walkthrough — Decyfur v0



This document explains how the v0 reasoning core works step-by-step.

It is meant for product, security, and future self (6 months later).



---



\## 1. Question the System Answers



\- “What is the state of macro beliefs around a single policy event?”

\- “How do these beliefs diverge from reference points?”

\- “How dispersed or unstable are beliefs around this event?”



\*\*Explicitly does NOT answer:\*\*

\- What will happen next

\- Recommendations or actions

\- Forecasts or scores



---



\## 2. Data Inputs



| Artifact | Path | Purpose |

|----------|------|---------|

| Macro Liquidity Context | data/derived/context/macro\_liquidity.parquet | Provides background macro conditions, time-indexed |

| Policy Expectation Context | data/derived/context/policy\_expectations.parquet | Market-implied beliefs around events, event-aligned |

| Canonical Macro Policy Event | data/events/macro\_policy\_event.json | Anchor for alignment of all analyses |

| Reference Series (for divergence) | data/derived/divergence/divergence\_timeseries.parquet | Baseline to compute descriptive divergence |

| Belief Stress Window | data/derived/belief\_stress/stress\_window.parquet | Captures dispersion and instability only |



---



\## 3. Transformations



1\. Align context datasets to the canonical event timestamp

2\. Compute divergence as difference between belief and reference

3\. Compute stress as statistical dispersion over the belief window

4\. Package context, divergence, and stress into a reasoning bundle

5\. Record provenance: source, timestamps, and revision IDs



\*\*Notes:\*\*

\- No predictive transformations occur

\- All transformations are deterministic and reproducible

\- Aggregation preserves raw distributions, no compression into a score



---



\## 4. Outputs



# Explainability Walkthrough — DECYFUR Reasoning Core v0

This document explains what the Decyfur v0 reasoning core does,
how it operates, and what it explicitly refuses to do.

It is written for product, engineering, and future maintainers.

---

## 1. What Question Does This System Help Inspect?

This system helps inspect:

“How do macroeconomic conditions and belief dispersion evolve
around a clearly defined macro policy event?”

It does NOT answer what will happen next.
It does NOT make predictions or recommendations.

---

## 2. What Data Enters the System?

Inputs include:

- Time-indexed macroeconomic context data
  (example: liquidity-related measures)
- Event timestamps defining a single canonical macro policy event
- Pre-computed divergence measures between related indicators

All inputs are historical, descriptive, and timestamped.

---

## 3. What Transformations Occur?

The system performs only transparent transformations:

- Rolling statistics (mean, standard deviation)
- Deviation-from-median calculations
- Alignment of indicators on time or event boundaries

No optimization, weighting, scoring, or learning occurs.

---

## 4. What Artifacts Come Out?

The system produces:

- Context datasets describing macro conditions over time
- Divergence artifacts showing how indicators separate or converge
- Belief stress artifacts capturing dispersion and instability
- A static reasoning bundle that links all artifacts to one event

All outputs are inspectable tables or static JSON files.

---

## 5. What the System Explicitly Refuses to Answer

This system does NOT:

- Predict outcomes
- Recommend actions
- Assign probabilities to future events
- Produce scores or rankings
- Generate conclusions automatically

It exists to support human reasoning, not replace it.

---

## 6. Design Principle

Every output must be:

- Reproducible
- Explainable
- Descriptive
- Honest about uncertainty

If an output cannot be explained simply,
it does not belong in Decyfur v0.
