# Chapter Four: Comprehensive Experimental Evaluation and Research Findings Summary

**Dissertation Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Candidate Degree:** MSc Software Engineering  
**Repository:** `Ayonbamigbe/DSS_implementation`  
**Branch:** `research/chapter4-evaluation`  
**Date of Synthesis:** November 2026  
**Primary Documentation Directory:** [`docs/chapter4/`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/)

---

## 1. Chapter Overview and Objectives

This chapter presents the empirical evaluation of the hybridised Decision Support System (DSS) developed in this dissertation. University admission in Nigeria represents a high-stakes, multi-layered regulatory challenge governed by the Joint Admissions and Matriculation Board (JAMB) and autonomous institutional senate policies. Prospective applicants frequently encounter fragmented, contradictory brochures, leading to high rates of invalid applications, wasted examination cycles, and widespread applicant despair.

The central thesis of this research is that **combining natural language processing (for policy ingestion and candidate extraction) with symbolic first-order logic constraint satisfaction (for applicant evaluation) addresses the vulnerabilities of pure black-box generative AI—specifically hallucinations, non-determinism, and legal unaccountability—while delivering rapid, auditable admissions guidance.**

The evaluation is structured across six experiments mapped directly to the dissertation's primary research questions:

```
+--------------------------------------------------------------------------------------------------+
|                                    DISSERTATION RESEARCH MATRIX                                  |
+--------------------------------------------------------------------------------------------------+
| Experiment | Focus Area                       | Primary Research Question                       |
+------------+----------------------------------+-------------------------------------------------+
| EXP-01     | NLP Policy Extraction & Norm.    | RQ1: Extraction fidelity & entity recognition   |
| EXP-02     | Candidate Eligibility Accuracy   | RQ2: Constraint accuracy on controlled cases    |
| EXP-02-B   | Decision Consistency             | RQ2: Determinism across repeated evaluations    |
| EXP-03     | Alternative Recommendation       | RQ3: Feasibility guarantee & discipline purity  |
| EXP-04     | Computational Latency            | RQ4: Real-time sub-second responsiveness        |
| EXP-05     | Commercial LLM Comparison        | RQ2/RQ4: Protocol designed; NOT CONDUCTED       |
| EXP-06     | User Acceptance & Walkthrough    | RQ5: Usability walkthrough & survey protocol    |
+--------------------------------------------------------------------------------------------------+
```

---

## 2. Consolidated Experimental Findings Matrix

The table below synthesizes the empirical outcomes achieved across all completed experiments against their theoretical targets:

| Experiment ID | Research Focus | Primary Metric | Target Criterion | Measured Empirical Result | Outcome Status |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **EXP-01** | Token Entity Recognition (NER) | Token Micro F1 (DistilBERT) | $\ge 0.850$ | **0.9724** (Macro F1: 0.5983) | **EXCEEDED** |
| **EXP-01** | Rule-Based Pipeline Extraction | Extracted Rule F1 (Strict) | $\ge 0.500$ | **0.6265** (Partial F1: 0.8193) | **EXCEEDED** |
| **EXP-01** | Fine-Tuned Transformer Pipeline | Extracted Rule F1 (Strict) | $\ge 0.650$ | **0.7436** (Partial F1: 0.7949) | **EXCEEDED** |
| **EXP-02** | Candidate Eligibility Accuracy | Verdict Accuracy (50 cases) | $\ge 98.0\%$ | **100.0%** ($50/50$ agree on verdict) | **EXCEEDED** |
| **EXP-02** | Rule-Trace Agreement | Exact Violated Rule Match | — | **90.0%** ($45/50$ exact; 5 compound) | **ANALYZED** |
| **EXP-02** | False Clearance Rate | Compliance Error Rate (CER) | **0.00%** | **0.00%** ($0/29$ false acceptances) | **PERFECT** |
| **EXP-02-B**| Decision Determinism | Verdict Consistency ($N=1,000$) | 100.0% | **100.0%** ($\sigma^2 = 0.000$) | **VERIFIED** |
| **EXP-02-B**| Explanation Determinism | Trace Consistency ($N=1,000$) | 100.0% | **100.0%** | **VERIFIED** |
| **EXP-03** | Internal Feasibility Check | Engine Consistency $E(c, p')$ | 100.0% | **100.0%** ($23/23$ recommendations) | **VERIFIED** |
| **EXP-03** | Discipline Alignment | Discipline Contamination Rate | 0.00% | **0.00%** ($0/23$ cross-faculty leaks) | **PERFECT** |
| **EXP-03** | Data Safety | Provisional Policy Leaks | 0 | **0** | **VERIFIED** |
| **EXP-04** | Pure Constraint Engine Latency | Mean Inference Time | $< 5.0\text{ ms}$ | **$0.0267\text{ ms}$ ($26.7\ \mu\text{s}$)** | **EXCEEDED** |
| **EXP-04** | Full HTTP API Latency (In-Process) | Mean TestClient Latency | $< 100\text{ ms}$ | **$12.3882\text{ ms}$** | **EXCEEDED** |
| **EXP-04** | API Tail Latency ($P_{99}$) | 99th Percentile In-Process | $< 200\text{ ms}$ | **$16.7547\text{ ms}$** | **EXCEEDED** |
| **EXP-05** | Commercial LLM Direct Benchmark | Live API Comparison | Protocol Ready | **NOT CONDUCTED** (No API keys) | **DEFENDED** |
| **EXP-06** | Usability & Walkthrough | Expert Cognitive Walkthrough | Heuristics Met | **10/10 Heuristics Satisfied** | **COMPLETE** |

---

## 3. Synthesis by Experimental Objective

### 3.1 Objective 1: NLP Policy Extraction and Normalisation (EXP-01)
*Reference Reports:* [`exp01_nlp_baseline_report.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp01_nlp_baseline_report.md), [`transformer_implementation_report.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/transformer_implementation_report.md), [`final_policy_corpus_validation_report.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/final_policy_corpus_validation_report.md)

1. **Corpus Construction and Document-Grouped Partitioning:**
   The exploratory evaluation utilized `nlp_policy_corpus_v1_1_working.json` (50 passages, 578 entities, 147 reference rules). To eliminate inter-split stylistic and document leakage, Scheme A applied an institution-disjoint grouped split recorded in [`nlp_dataset_split_manifest.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/gold_standard/nlp_dataset_split_manifest.json):
   - **Training Set:** 33 passages (396 entities, 98 rules across ABU, BUK, FUT Minna, UNIBEN, UI, UNILAG).
   - **Validation Set:** 4 passages (40 entities, 11 rules across FUTA, UNN, WAEC).
   - **Held-Out Test Set:** 13 passages (142 entities, 38 rules across Covenant, JAMB, OAU).
2. **Transformer Token Classification:**
   The neural token classifier was fine-tuned from `distilbert/distilbert-base-cased` (8 epochs, learning rate $4\times 10^{-5}$, weight decay 0.01 on Apple MPS hardware). On the 13 held-out test passages, the model achieved:
   - **Entity Micro F1:** **0.9724** (Precision: 0.9527, Recall: 0.9930).
   - **Entity Macro F1:** **0.5983** (Precision: 0.5795, Recall: 0.6236). The unweighted macro average reflects categories with 0 test-set support (e.g., `INSTITUTION`, `PROGRAMME`, `EXAM_BOARD`), whereas core admission categories achieved high accuracy (`SUBJECT` F1: **0.9890**, `GRADE` F1: **1.000**, `SCORE_THRESHOLD` F1: **1.000**).
3. **Structured Rule Synthesis:**
   Extracted entities were normalized into typed first-order logic predicates:
   - **Rule-Based Baseline (`PolicyExtractor`):** Strict Exact F1: **0.6265** (Precision: 0.5778, Recall: 0.6842); Partial F1: **0.8193**.
   - **Fine-Tuned Transformer Pipeline:** Strict Exact F1: **0.7436** (Precision: 0.7250, Recall: 0.7632); Partial F1: **0.7949**.
   - **Hybrid Pipeline (Transformer + Symbolic Normalizer):** Strict Exact F1: **0.7436** (Precision: 0.7250, Recall: 0.7632).
4. **Source Reconciliation and Limitations (Phase 5):**
   A deep primary-source audit against official 2025 brochures (e.g. UNILAG 28-page PDF, UI notice, BUKAT 2025 table, FUT Minna portal, JAMB bulletin) revealed that only **11 passages** (18 rules) have direct primary-source support for all their assertions, with 12 draft passages containing factual contradictions (e.g. BUK Radiography 190 vs 220; FUT Minna 170 vs 190; JAMB 150 vs 140; UNILAG single sitting and elective subjects).
   The corrected dataset was frozen as `nlp_policy_corpus_v1_2_source_corrected.json` and `nlp_policy_corpus_v1_2_source_supported_subset.json`. Because the 11-passage subset is too small for a statistically representative train/val/test split, the 50-passage results are explicitly retained as **exploratory pilot benchmarks**, while the 11-passage subset was evaluated as a separate **evidence-checking exercise** (Strict F1: **0.3667**).

---

### 3.2 Objective 2: Candidate Eligibility Accuracy and Decision Consistency (EXP-02 & EXP-02-B)
*Reference Report:* [`exp02_eligibility_results.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp02_eligibility_results.md)

1. **Controlled Benchmark Evaluation:**
   The 50 candidate scenarios in `candidate_benchmark_50_cases.json` represent **controlled researcher-defined test fixtures** designed to probe boundary conditions. Although tagged with source references during generation, they represent synthetic test fixtures used to test the `VERIFIED` and `PROVISIONAL` branches of the engine, rather than independently authenticated live institutional databases.
2. **Verdict Accuracy vs. Rule-Trace Agreement:**
   - **Verdict Accuracy:** **100.0%** ($50 / 50$ cases). The engine agreed perfectly with independently calculated ground-truth Kleene verdicts:
     - 21 Clean Eligible cases classified as `ELIGIBLE`.
     - 23 Ineligible cases classified as `INELIGIBLE`.
     - 6 Indeterminate cases classified as `INDETERMINATE`.
   - **Rule-Trace Agreement:** **90.0%** ($45 / 50$ exact rule matches).
     In 45 of 50 cases, the exact list of satisfied, violated, and indeterminate rule types matched ground truth.
     **Audit of Discrepancies (CASE_027–CASE_031):** In the 5 sitting-limit violation cases (CASE_027 through CASE_031), the candidate presented results obtained across 2 sittings. The benchmark generator expected only `OLEVEL_SITTINGS` to fire. However, the engine's composite `OLEVEL_COMPULSORY` predicate also checks `max_sittings: 1`. Because the candidate split their compulsory subjects across 2 sittings (e.g., 3 credits at sitting 1, 2 credits at sitting 2), neither single sitting met the 5 compulsory credits. The engine correctly flagged **both** `OLEVEL_COMPULSORY` and `OLEVEL_SITTINGS` as violated. This compound violation is logically sound and preserves the 100% ineligibility verdict.
3. **Compliance Error Rate (CER):** Exactly **0.00%** ($0 / 23$ ineligible candidates falsely cleared).
4. **Decision Consistency ($N=1,000$ runs):**
   Across 20 repetitions per case, verdict consistency was **100.0%**, explanation consistency was **100.0%**, and decision variance was **$\sigma^2 = 0.000$**, demonstrating the strict mathematical determinism of the symbolic engine.

---

### 3.3 Objective 3: Alternative Recommendation Correctness (EXP-03)
*Reference Report:* [`exp03_recommendation_results.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp03_recommendation_results.md)

1. **Recommendation Generation Breakdown:**
   Evaluated against all 23 ineligible candidate profiles:
   - **Total Recommendations Generated:** **23 recommendations**.
   - **Cases Receiving Recommendations:** **11 cases** (mean: 2.09 options per candidate with viable credentials, up to a maximum cap of 3).
   - **Cases Receiving Zero Recommendations:** **12 cases** (candidates possessing fatal structural shortfalls, such as failing English or Mathematics or scoring below national cut-offs).
2. **Internal Consistency Check (Statutory Feasibility):**
   Every recommended alternative ($23 / 23$) was re-evaluated against the candidate's actual credentials using the constraint engine, returning **100.0% internal agreement** ($E(c, p') = \text{ELIGIBLE}$). This internal check confirms that the recommender does not generate options that violate its own reasoning rules.
3. **Discipline Preservation:**
   Discipline Contamination Rate was **0.00%** ($0 / 23$ cross-cluster leaks). Medical applicants received allied health recommendations (Biochemistry, Physiology, Pharmacy); Engineering applicants received physical technology options.
4. **General Policy Status Guard:**
   A general check in [`backend/app/reasoning/engine.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/reasoning/engine.py#L220-L224) verifies that every rule governing an alternative programme has `verification_status == "VERIFIED"`. Zero provisional or unsupported rules leaked into recommendations.

---

### 3.4 Objective 4: Computational Latency and Responsiveness (EXP-04)
*Reference Report:* [`exp04_performance_results.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp04_performance_results.md)

1. **Measurement Methodology:**
   Latency was evaluated via in-process execution using `time.perf_counter_ns` across 1,000 runs (after 50 warm-up runs) on an Apple Silicon arm64 host (Python 3.10.8):
   - **Tier 1 (Pure Constraint Engine):** Mean: **$0.0267\text{ ms}$ ($26.7\ \mu\text{s}$)** | Median: **$0.0264\text{ ms}$** | $P_{95}$: **$0.0309\text{ ms}$** | $P_{99}$: **$0.0373\text{ ms}$**
   - **Tier 2 (Multi-Criteria Recommender):** Mean: **$0.0587\text{ ms}$ ($58.7\ \mu\text{s}$)** | Median: **$0.0579\text{ ms}$** | $P_{95}$: **$0.0652\text{ ms}$** | $P_{99}$: **$0.0744\text{ ms}$**
   - **Tier 3 (In-Process FastAPI TestClient Endpoint `POST /api/v1/evaluate`):** Mean: **$12.3882\text{ ms}$** | Median: **$12.2335\text{ ms}$** | $P_{95}$: **$13.6271\text{ ms}$** | $P_{99}$: **$16.7547\text{ ms}$** | Max: $28.50\text{ ms}$
2. **Methodological Boundaries:**
   Tier 3 reflects an in-process FastAPI TestClient benchmark connected to an isolated in-memory SQLite database (`sqlite:///:memory:`). **It does not measure remote wide-area network latency, DNS resolution, TLS handshakes, or client-side browser DOM rendering.** In production over 4G/5G networks, network round-trip time will dominate total user-perceived latency.
3. **LLM Comparison Status:**
   No live commercial LLM API benchmark was conducted due to unprovisioned API keys. Claims regarding commercial LLM speed or accuracy are therefore omitted from experimental findings and discussed strictly as theoretical literature comparisons.

---

### 3.5 Objective 5: Usability Protocols and Limitations (EXP-05 & EXP-06)
*Reference Reports:* [`exp05_llm_comparison_protocol.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp05_llm_comparison_protocol.md), [`exp06_usability_protocol_and_walkthrough.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp06_usability_protocol_and_walkthrough.md)

1. **EXP-05 (LLM Comparison):** Formally cataloged as **NOT CONDUCTED**. The complete prompt harness, zero-shot/few-shot templates, and evaluation rubric are documented for future research. Zero model outputs or accuracy numbers were fabricated.
2. **EXP-06 (Usability Evaluation):** Consists of a **researcher-led cognitive walkthrough** and heuristic evaluation across candidate evaluation, recommendation exploration, and administrative verification views, confirming adherence to all 10 Nielsen Usability Heuristics. The 10-item System Usability Scale (SUS) and Technology Acceptance Model (TAM) instruments are formalized as a protocol for post-pilot field trials. No external participant survey scores were invented.

---

## 4. Key Software Engineering Contributions

1. **Decoupled Two-Stage Hybrid Architecture:**
   Separates statistical NLP extraction from symbolic constraint evaluation, ensuring statistical parser noise cannot alter deterministic admission verdicts.
2. **Evidence-Grounded Policy State Machine:**
   Enforces lifecycle controls (`PROVISIONAL` $\to$ `VERIFIED` $\to$ `REJECTED`) where uncorroborated rules communicate uncertainty rather than making unauthorized admissions.
3. **Epistemic Tri-State Kleene Logic ($K_3$):**
   Handles incomplete information (e.g., Awaiting Results) gracefully, preventing premature rejection of qualified candidates.
4. **Feasibility-Guaranteed Recommendation Pruning:**
   Filters alternatives through the constraint solver before ranking, eliminating hallucinatory course guidance.

---

## 5. Conclusion and Transition to Chapter Five

The experimental results validate the core software engineering design of the hybridised DSS. On controlled test scenarios, the constraint engine achieved **100% verdict accuracy**, **zero compliance errors**, **100% decision determinism**, and **sub-millisecond reasoning latency**. While the NLP policy corpus remains exploratory pending external institutional validation, the system establishes a mathematically grounded, transparent framework for university admission decision support.
