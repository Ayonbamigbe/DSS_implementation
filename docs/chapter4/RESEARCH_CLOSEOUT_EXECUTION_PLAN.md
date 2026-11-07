# Research Closeout Execution Plan — Chapter Four

**Objective:** Finish the MSc DSS evaluation from actual code and recorded evidence, without placeholder or fabricated metrics.

## Verified starting status (2026-11-07)

- Web-based DSS, tri-state engine, HITL review workflow, and DistilBERT-based NLP extractor implemented.
- Existing NLP evaluation files are exploratory and use unapproved policy annotations.
- Browser evidence run recorded for 50 passages; zero exact text matches, 47 not testable, 3 readable pages needing manual review.
- The 2025/2026 minimum university benchmark in EX_036 (140) conflicts with official JAMB's 150.
- No independently reviewed candidate benchmark or EXP-02..EXP-05 evaluation runner found at expected repository paths.
- Existing survey and LLM comparison files from the original script are generated/predefined, not empirical measurements.

## One consolidated finish line

### Gate 1 — Minimum trustworthy source corpus

- Use actual official publications/screenshots/PDFs and the corrected merged review sheet.
- Validate source issue authority, cycle, programme, rule content, scoring scale, and original reference passage.
- Record **researcher verified**, **not verifiable**, or **corrected** as appropriate; keep independent expert approval blank unless genuinely obtained.
- Establish *reviewed* and *exploratory* datasets separately; if the verified subset is tiny, report that limitation rather than claiming broad accuracy.

### Gate 2 — EXP-01 NLP

- Rerun frozen pipelines only on a properly reviewed corpus or report the existing results exclusively as exploratory.
- Compare rule-based, DistilBERT and hybrid, with identical matching definitions.
- Preserve all predictions, TP/FP/FN, source data checksums, model checkpoints, and dataset/split manifests.
- Do not tune on held-out test passages or silently overwrite original result files.

### Gate 3 — EXP-02/03 eligibility and recommendations

- Create at least 50 **unique** controlled candidate profiles using verified policies from the source subset (expand coverage only if source support allows).
- Expected labels and violated constraints derived explicitly from the policy and checked independent of system predictions.
- Run three-state confusion matrix, accuracy, per-class precision/recall/F1, consistency/repeatability, rule trace citation checks, and alternative recommendation correctness.
- Run on isolated test DB. Label the experiment **controlled policy-grounded test**, not a national admissions validation.

### Gate 4 — EXP-04 latency

- Core-engine and full HTTP API latency, each with 1000 repeated runs, reasonable warm-up, fixed hardware and workload.
- Save raw durations, mean, p50/p90/p95/p99 and error rates. Do not equate engine latency to end-user perceived time.

### Gate 5 — EXP-05 LLM comparison (only if real access available)

- Run real model calls using documented model IDs, timestamps, prompts, supplied policy excerpts and same candidate cases.
- Save raw output and labels; report API failures/cost; do not reuse original hardcoded 78%, 82% or hallucination values.
- If no authorised API access: mark comparison **not conducted**, replace with conceptual limitation/discussion, not invented table.

### Gate 6 — EXP-06 user study (only real participants)

- Collect actual consented task ratings and usability survey responses.
- Never use synthetic user responses as participant evidence.
- If no participants: mark pilot usability check as researcher walkthrough, acknowledge lack of measured user acceptance.

### Gate 7 — Chapter Four

Draft complete Chapter Four with system implementation, architecture/screenshots, policy corpus and NLP pilot, eligibility and recommendation results, consistency, latency, model comparison (if conducted), usability (if conducted), limitations, and objective-by-objective discussion. Every result table points to raw data/runner/commit. Do not describe pending experiments as completed.

## Explicit stopping criteria

- Code and data hashes retained, experiment outputs reproducible, reports consistent with raw JSON/CSV.
- Claims proportionate to evidence; source and annotation uncertainty prominently disclosed.
- Report factual inconsistency in EX_036 and any remaining synthetic-template policy limitations.
- Preserve original data files and prior exploratory results.
