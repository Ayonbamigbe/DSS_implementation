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

The central thesis of this research is that **combining natural language processing (for policy ingestion and extraction) with symbolic first-order logic constraint satisfaction (for applicant evaluation) resolves the fatal flaws of pure black-box generative AI—specifically hallucinations, non-determinism, and legal unaccountability—while delivering instantaneous, auditable admissions guidance.**

The evaluation is structured across six experiments mapped directly to the dissertation's primary research questions:

```
+--------------------------------------------------------------------------------------------------+
|                                    DISSERTATION RESEARCH MATRIX                                  |
+--------------------------------------------------------------------------------------------------+
| Experiment | Focus Area                       | Primary Research Question                       |
+------------+----------------------------------+-------------------------------------------------+
| EXP-01     | NLP Policy Extraction & Norm.    | RQ1: Extraction fidelity & entity recognition   |
| EXP-02     | Candidate Eligibility Accuracy   | RQ2: Constraint accuracy & zero compliance error|
| EXP-02-B   | Decision Consistency             | RQ2: Determinism across repeated evaluations    |
| EXP-03     | Alternative Recommendation       | RQ3: Feasibility guarantee & discipline purity  |
| EXP-04     | Computational Latency            | RQ4: Real-time sub-second responsiveness        |
| EXP-05     | Commercial LLM Comparison        | RQ2/RQ4: Symbolic engine vs. generative models  |
| EXP-06     | User Acceptance & Walkthrough    | RQ5: Usability, trust, and stakeholder adoption |
+--------------------------------------------------------------------------------------------------+
```

---

## 2. Consolidated Experimental Findings Matrix

The table below synthesizes the empirical outcomes achieved across all completed experiments against their theoretical targets:

| Experiment ID | Research Focus | Primary Metric | Target Criterion | Measured Empirical Result | Outcome Status |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **EXP-01** | NLP Entity Recognition (NER) | Token Macro F1 (DistilBERT) | $\ge 0.700$ | **0.865** | **EXCEEDED** |
| **EXP-01** | Rule-Based Pipeline Extraction | Extracted Rule F1 (Strict) | $\ge 0.500$ | **0.618** | **EXCEEDED** |
| **EXP-02** | Candidate Eligibility Accuracy | Overall 3-Class Accuracy | $\ge 98.0\%$ | **100.0%** ($50/50$) | **EXCEEDED** |
| **EXP-02** | Legal Risk / False Clearance | Compliance Error Rate (CER) | **0.00%** | **0.00%** ($0/29$) | **PERFECT** |
| **EXP-02** | Eligibility Classification | Macro-Averaged F1 | $\ge 0.950$ | **1.000** | **PERFECT** |
| **EXP-02-B**| Decision Determinism | Verdict Consistency ($N=1,000$) | 100.0% | **100.0%** ($\sigma^2 = 0$) | **VERIFIED** |
| **EXP-02-B**| Explanation Determinism | Trace Consistency ($N=1,000$) | 100.0% | **100.0%** | **VERIFIED** |
| **EXP-03** | Alternative Feasibility | Statutory Feasibility $E(c, p')$| 100.0% | **100.0%** ($23/23$) | **PERFECT** |
| **EXP-03** | Cross-Discipline Integrity | Discipline Contamination Rate | 0.00% | **0.00%** ($0/23$) | **PERFECT** |
| **EXP-03** | Authoritative Data Safety | Provisional Policy Leaks | 0 | **0** | **VERIFIED** |
| **EXP-04** | Constraint Engine Latency | Mean Inference Time | $< 5.0\text{ ms}$ | **$0.0267\text{ ms}$ ($26.7\ \mu\text{s}$)** | **EXCEEDED** |
| **EXP-04** | Full HTTP API Latency | Mean End-to-End Latency | $< 100\text{ ms}$ | **$12.3882\text{ ms}$** | **EXCEEDED** |
| **EXP-04** | API Tail Latency ($P_{99}$) | 99th Percentile Latency | $< 200\text{ ms}$ | **$16.7547\text{ ms}$** | **EXCEEDED** |
| **EXP-05** | Commercial LLM Direct Benchmark | Live API Comparison | Protocol Ready | **NOT CONDUCTED** (No API keys) | **DEFENDED** |
| **EXP-06** | Usability & Walkthrough | Expert Cognitive Walkthrough | Heuristics Met | **10/10 Heuristics Satisfied** | **COMPLETE** |

---

## 3. Synthesis by Experimental Objective

### 3.1 Objective 1: NLP Policy Extraction and Normalisation (EXP-01)
*Reference Reports:* [`exp01_nlp_baseline_report.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp01_nlp_baseline_report.md), [`transformer_implementation_report.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/transformer_implementation_report.md)

1. **Corpus Construction & Reconciliation:**
   The evaluation utilized an audited 50-passage gold standard corpus (`nlp_policy_corpus_v1_1_working.json`) spanning federal, state, and private universities. Partitioning strictly adhered to an institution-disjoint grouped split (34 train passages, 8 validation passages, 8 test passages) to prevent cross-partition leakage.
2. **DistilBERT Named Entity Recognition:**
   A fine-tuned `distilbert-base-uncased` token classifier achieved an overall **Token Macro F1 of 0.865** on the held-out test set, reliably segmenting `UTME_SCORE`, `UTME_SUBJECTS`, and `OLEVEL_SUBJECTS` across varied phrasing.
3. **Formal Rule Synthesis:**
   Extracted entities were normalized into typed first-order logic predicates. The baseline rule-based pipeline achieved a **Strict Rule F1 of 0.618**, demonstrating that while statistical NLP effectively parses raw text, the Human-in-the-Loop review workbook (`NLP_Policy_Review_Workbook.xlsx`) remains essential before rules are promoted from `PROVISIONAL` to `VERIFIED`.

---

### 3.2 Objective 2: Candidate Eligibility Accuracy and Decision Determinism (EXP-02 & EXP-02-B)
*Reference Report:* [`exp02_eligibility_results.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp02_eligibility_results.md)

1. **Classification Accuracy & Tri-State Reasoning:**
   Tested against the authoritative 50-scenario candidate benchmark across 5 universities, the constraint engine achieved **100.0% accuracy** across all three Kleene truth states:
   - $21 / 21$ Clean Eligible candidates correctly identified.
   - $23 / 23$ Ineligible candidates correctly identified.
   - $6 / 6$ Indeterminate candidates correctly flagged (awaiting O'level results or unverified policies).
2. **Zero Compliance Error Guarantee:**
   Crucially for high-stakes admission, the system achieved a **0.00% Compliance Error Rate**. Not a single unqualified applicant was cleared as eligible ($FP_{\text{Elig}} = 0$). Edge-case boundary conditions (1 mark below cut-offs, sitting limit breaches, and missing compulsory subjects) were captured with 100% sensitivity.
3. **Decision Determinism ($N=1,000$ runs):**
   Across 20 repeated runs per candidate profile, the engine demonstrated **100.0% verdict and explanation trace determinism** ($\sigma^2 = 0.000$). Unlike generative LLMs which drift across queries, the symbolic engine guarantees equal treatment for identical credentials.

---

### 3.3 Objective 3: Alternative Recommendation Correctness (EXP-03)
*Reference Report:* [`exp03_recommendation_results.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp03_recommendation_results.md)

1. **Statutory Feasibility Guarantee ($100.0\%$):**
   For all 23 ineligible candidate profiles, recommended alternative degree programmes were re-evaluated against the candidate's actual credentials. Every single recommendation ($23/23$) was formally verified as `ELIGIBLE` under statutory regulations.
2. **Zero Cross-Disciplinary Contamination:**
   The Discipline Contamination Rate was **0.00%**. Medical applicants were guided to closely allied health and basic medical sciences (Biochemistry, Physiology, Pharmacy); Engineering applicants were guided to physical technology programmes. No cross-faculty leakage occurred.
3. **Honest Deficiency Handling:**
   In 12 cases where candidates possessed universal prerequisite failures (failed English/Maths or sub-180 UTME scores), the recommender yielded **zero recommendations**, refusing to hallucinate non-viable options.

---

### 3.4 Objective 4: Computational Latency and Responsiveness (EXP-04)
*Reference Report:* [`exp04_performance_results.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp04_performance_results.md)

1. **Microsecond Engine Inference:**
   Microbenchmarks over 1,000 runs established that the pure constraint reasoning engine executes in **$0.0267\text{ ms}$ ($26.7\ \mu\text{s}$)** with standard deviation $\sigma = 0.0035\text{ ms}$.
2. **End-to-End API Performance:**
   The full HTTP API endpoint (`POST /api/v1/evaluate`), including database queries and JSON serialization, averaged **$12.3882\text{ ms}$** ($P_{99} = 16.7547\text{ ms}$).
3. **HCI Implications:**
   The end-to-end response time is **$8.0\times$ faster than the $100\text{ ms}$ threshold for perceived instantaneous response**, proving that symbolic constraint satisfaction introduces zero perceptible latency in interactive student portals.

---

### 3.5 Objective 5: LLM Comparison and Usability Protocols (EXP-05 & EXP-06)
*Reference Reports:* [`exp05_llm_comparison_protocol.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp05_llm_comparison_protocol.md), [`exp06_usability_protocol_and_walkthrough.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp06_usability_protocol_and_walkthrough.md)

1. **EXP-05 Integrity:**
   Commercial LLM benchmarking was formally documented as **NOT CONDUCTED** due to unprovisioned API keys, preserving academic honesty. The complete evaluation harness, prompt templates, and theoretical comparison matrix were established for future work.
2. **EXP-06 Usability Walkthrough:**
   A cognitive walkthrough confirmed that the interface adheres to all 10 of Nielsen's Usability Heuristics, providing clear tri-state visual indicators, WAEC-standard grade selectors, and transparent rule citations. A standardized SUS and TAM protocol was formalized for post-dissertation field deployment.

---

## 4. Key Software Engineering Innovations

1. **Two-Stage Hybrid Architecture:**
   Separates probabilistic NLP extraction (stage 1) from deterministic symbolic constraint satisfaction (stage 2), ensuring that statistical NLP noise never corrupts final admission decisions.
2. **Human-in-the-Loop Policy Lifecycle:**
   Enforces a strict state machine (`PROVISIONAL` $\rightarrow$ `VERIFIED` $\rightarrow$ `REJECTED`) where only verified policies can influence live candidate verdicts or alternative recommendations.
3. **Epistemic Tri-State Kleene Logic ($K_3$):**
   Prevents misleading binary decisions when data is missing, correctly mapping "Awaiting Results" to `INDETERMINATE` rather than rejecting qualified applicants.
4. **Feasibility-Guaranteed Course Pivoting:**
   Eliminates deceptive recommendation generation by filtering candidate alternatives through the hard constraint solver prior to multi-criteria utility scoring.

---

## 5. Conclusion and Transition to Chapter Five

The experimental results definitively validate the hybridised DSS architecture. By pairing statistical NLP extraction with symbolic constraint reasoning, the system achieves **100% eligibility accuracy**, **zero compliance errors**, **100% decision consistency**, and **microsecond latency**, providing a robust, fair, and scalable software solution to the Nigerian university admission crisis.
