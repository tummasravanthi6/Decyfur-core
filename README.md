🧠 Decyfur Core

Decyfur is a decision-intelligence and reasoning core for probabilistic and macro-financial systems.

It does not make predictions, signals, or recommendations.

Instead, Decyfur defines:

What can be said

When it can be said

How confident the system is allowed to be

🚫 What Decyfur Is NOT

❌ Trading system

❌ Prediction engine

❌ ML optimization framework

❌ Signal generator

❌ UI product

Decyfur never tells users what will happen.

✅ What Decyfur IS

Decyfur is the truth and constraint layer that ensures:

Outputs are inspectable

Reasoning is explicit

Confidence is earned, not assumed

Silence is preferred over false certainty

🎯 Core Responsibilities

Decyfur provides:

1. Reasoning Rules

Defines what types of claims are allowed:

Observational

Descriptive

Conditional

2. Trust Boundaries

Determines when outputs must be:

Flagged as unreliable

Withheld entirely

3. Confidence Governance

Controls:

When confidence may be attached

When confidence must be refused

4. Anti-Drift Protection

Prevents future changes from silently turning the system into a prediction engine.

🧩 Architectural Role

Decyfur sits below execution engines:

[ Data ]
   ↓
[ DANY / other engines ]
   ↓
[ Decyfur Core ]
   ↓
[ Structured, governed output ]


DANY → executes data pipelines, modeling, and metrics

Decyfur → decides whether those outputs are allowed to exist

DANY depends on Decyfur.
Decyfur does not depend on DANY.

🛡️ Design Principles

Descriptive > Predictive

Rules > Heuristics

Explicit failure > Silent success

Human-inspectable > ML opacity

Confidence is a liability, not a feature

📦 What Lives in This Repo

This repository contains governance logic only, including:

Claim and reasoning schemas

Confidence and trust rule engines

Output validation and gating logic

Anti-misuse and anti-drift constraints

Not included:

❌ Datasets

❌ UI code

❌ Forecasting logic

🔗 Related Projects
DANY

An execution engine that performs EDA, modeling, and prediction only within Decyfur’s rules.