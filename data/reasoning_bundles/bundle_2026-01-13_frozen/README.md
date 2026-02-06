\# Day 4 — Cross-Context Divergence \& Stress



\## Objective



Surface \*\*where commonly linked contexts stop agreeing\*\* by measuring divergence, instability, and regime inconsistency across time.



This work does \*\*not explain why\*\* divergence occurs and does \*\*not predict outcomes\*\*.



It exposes \*\*assumption stress\*\* by showing where historical relationships weaken.



---



\## Contexts Compared



\- \*\*Context A:\*\* Inflation

\- \*\*Context B:\*\* Unemployment



> These contexts are compared because they are often assumed to move together.

> 



---



\## Pipeline Overview



Day-4 extends the system from \*event snapshots\* to \*assumption stress detection\* using five data artifacts:



1\. Cross-context alignment

2\. Normalized comparison datasets

3\. Divergence metrics

4\. Instability windows

5\. Stress snapshot artifacts



---



\## 1. Context Alignment



Raw inflation and unemployment series are aligned on their \*\*shared date range\*\* to ensure valid comparison.



\*\*Output\*\*



```

data/derived/aligned/inflation\_unemployment\_aligned.csv



```



This step ensures:



\- No future leakage

\- No mismatched time assumptions

\- One-to-one temporal comparison



---



\## 2. Normalization for Comparison



Raw values are \*\*never compared directly\*\*.



Both contexts are normalized using \*\*z-score normalization\*\* to place them on a comparable scale.



\*\*Output\*\*



```

data/derived/comparison\_ready/inflation\_unemployment\_normalized.csv



```



Normalization exists solely to make disagreement measurable — not interpretable in isolation.



---



\## 3. Divergence Metric



Divergence is computed as the \*\*absolute difference between normalized values\*\* over time.



This metric answers:



> “Are these contexts moving together like they usually do?”

> 



It does \*\*not\*\* answer:



\- Which context is correct

\- What happens next



\*\*Output\*\*



```

data/derived/divergence/contextA\_contextB\_divergence.csv



```



---



\## 4. Instability Windows



Periods of \*\*unusually high or persistent divergence\*\* are identified using rolling statistics.



Each instability window records:



\- Start date

\- End date

\- Divergence magnitude

\- Duration



No semantic labels (e.g., “crisis”, “signal”) are applied.



\*\*Output\*\*



```

data/derived/comparison\_ready/instability\_windows.csv



```



---



\## 5. Stress Snapshot Artifacts



Stress snapshots summarize \*\*assumption stress\*\* during identified instability windows.



Each snapshot is \*\*purely descriptive\*\* and includes:



\- Date range

\- Mean and maximum divergence

\- Number of observations in the window



\*\*Output\*\*



```

data/snapshots/stress/stress\_snapshots\_summary.csv



```



These artifacts power Decyfur’s \*“stress-test belief”\* features.



---



\## 6. Divergence Visualization



A single visualization exposes disagreement to a human observer:



\- Normalized Inflation

\- Normalized Unemployment

\- Divergence over time



No interpretation or narrative is included.



\*\*Output\*\*



```

outputs/plots/inflation\_unemployment\_divergence.png



```



---



\## What Day-4 Explicitly Does NOT Do



\- No prediction

\- No causal inference

\- No leading / lagging claims

\- No recommendations

\- No machine learning



Day-4 is about \*\*exposing tension\*\*, not resolving it.



---



\## Summary



By the end of Day-4, the system can:



\- Detect when assumptions between contexts become fragile

\- Quantify disagreement without interpretation

\- Surface instability zones for human reasoning



Decyfur does not answer questions.



It shows \*\*where questions become dangerous\*\*.

