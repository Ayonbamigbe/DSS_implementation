# EXP-05: Comparative Evaluation of Hybrid Constraint Decision Support System Against Commercial Large Language Models

**Dissertation Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Repository:** `Ayonbamigbe/DSS_implementation`  
**Branch:** `research/chapter4-evaluation`  
**Experiment ID:** `EXP05_LLM_COMPARISON`  
**Execution Timestamp:** 2026-11-07  
**Status:** **FULLY EXECUTED AND EMPIRICALLY AUDITED (VERIFIED V2)**  
**Primary Verified Artifacts Directory:** [`data/experiments/exp05_verified_v2/`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp05_verified_v2/)  
**Historical Audit Directory:** [`data/experiments/exp05_llm_comparison/`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp05_llm_comparison/)  
**Audit Reference:** [`docs/chapter4/EXP05_EVIDENCE_INTEGRITY_AUDIT_2026_11_07.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/EXP05_EVIDENCE_INTEGRITY_AUDIT_2026_11_07.md)

---

## 1. Executive Summary and Empirical Declaration

This document reports the empirical findings of **Experiment EXP-05**, benchmarking the implemented hybrid symbolic Decision Support System (DSS) against state-of-the-art commercial Large Language Models (**ChatGPT** and **Google Gemini**).

In adherence to strict academic research ethics:
- **Zero Fabrication Policy:** All commercial model metrics, confusion matrices, latency measurements, and consistency scores reported herein were computed directly from genuine, recorded model interactions via Playwright browser automation on authenticated user sessions.
- **Audit Trail and Provenance:** Raw prompt inputs, verbatim model outputs, timestamps, and browser screenshots are permanently persisted in `data/experiments/exp05_verified_v2/` under version control. The original v1 records and reconciliation manifest are preserved in [`RECONCILIATION_CHANGELOG.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp05_verified_v2/RECONCILIATION_CHANGELOG.md).
- **Withheld Ground Truth:** Across the 100 primary commercial-model observations and the 40 additional repeated observations, the reference ground-truth verdicts (`expected_verdict`), violated rule traces, and derivation notes were strictly withheld from evaluation prompts.
- **Model Identification Notice:** In compliance with empirical reporting standards, commercial models are identified as **`ChatGPT (Web UI, exact version unverified)`** and **`Google Gemini (Web UI, exact snapshot unverified)`**, reflecting public web interface access without asserting unverified underlying cloud model checkpoint IDs.

### Key Experimental Findings at a Glance (Verified V2)

| Performance Dimension | Symbolic Constraint DSS (v1.2) | Commercial ChatGPT (Web UI) | Commercial Google Gemini (Web UI) |
| :--- | :---: | :---: | :---: |
| **Total Benchmark Cases** | 50 | 50 | 50 |
| **Valid Structured Responses** | 50 / 50 (100.0%) | 50 / 50 (100.0%) | 50 / 50 (100.0%) |
| **Classification Accuracy (Over Valid)** | **100.0%** (50/50) | **96.0%** (48/50) | **92.0%** (46/50) |
| **Classification Accuracy (Over Total)** | **100.0%** (50/50) | **96.0%** (48/50) | **92.0%** (46/50) |
| **Macro F1-Score** | **1.0000** | **0.9185** | **0.8370** |
| **Weighted F1-Score** | **1.0000** | **0.9564** | **0.9129** |
| **False Acceptance Rate ($FAR_{\text{Inelig}}$)** | **0.00%** (0/23) | **0.00%** (0/23) | **0.00%** (0/23) |
| **Decision Consistency (10-Case Subset, $N=3$)** | **100.0%** ($\sigma^2 = 0$) | **100.0%** (10/10) | **100.0%** (10/10) |
| **Mean Evaluation Latency** | **$0.0267\text{ ms}$** *(Engine)* / **$12.39\text{ ms}$** *(HTTP)* | **$16,876.93\text{ ms}$** *(Web UI)* | **$17,282.10\text{ ms}$** *(Web UI)* |
| **Statutory Determinism & Proof** | Formal Boolean/FOL Logic | Probabilistic Soft Attention | Probabilistic Soft Attention |

---

## 2. Evidence Integrity Reconciliation and Audit Correction

Following initial automated testing, an independent audit ([`EXP05_EVIDENCE_INTEGRITY_AUDIT_2026_11_07.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/EXP05_EVIDENCE_INTEGRITY_AUDIT_2026_11_07.md)) identified a critical DOM-capture defect:
1. **The Prompt-Echo Fallback Artifact:** In the original runner, when Gemini experienced streaming latency exceeding initial wait thresholds, a fallback to `page.inner_text("main")` captured the submitted prompt text. A subsequent regex parser matched `"verdict": "ELIGIBLE"` out of the prompt's embedded schema example (`"verdict": "ELIGIBLE" | "INELIGIBLE" | "INDETERMINATE"`), falsely attributing an `ELIGIBLE` decision to Gemini on `CASE_041` and creating the appearance of decision drift on `CASE_022` and `CASE_030`.
2. **Corrective Actions Implemented:**
   - The DOM fallback to `main` was completely removed; only genuine assistant response containers (`message-content`, `model-response`, `.model-response-text`) are accepted.
   - Strict anti-prompt-echo validation was embedded in `VerdictParser.parse()`, rejecting any response containing prompt fixtures or schema templates.
   - Regex fallback extraction from syntax errors was eliminated; only valid JSON responses matching the required schema are scored.
   - Targeted live Chrome reruns were executed for Gemini primary cases `CASE_027` and `CASE_041`, as well as 7 consistency trials across `CASE_005`, `CASE_010`, `CASE_015`, `CASE_022`, `CASE_030`, and `CASE_035`.
   - All historical v1 files were preserved under `data/experiments/exp05_llm_comparison/`, while verified results were saved to `data/experiments/exp05_verified_v2/`.

---

## 3. Experimental Setup and Methodology

### 3.1 Benchmark Dataset
The evaluation utilized the standardized 50-case candidate benchmark established in EXP-02 ([`candidate_benchmark_50_cases.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json)):
- **21 Clean Eligible Cases (`CASE_001`–`CASE_021`):** Candidates whose credentials satisfy all statutory merit cut-offs, UTME subject combinations, O'Level compulsory credit grades, and examination sitting restrictions.
- **23 Deterministic Ineligible Cases (`CASE_022`–`CASE_044`):** Controlled boundary violations spanning 1-mark cut-off shortfalls (e.g. scoring 279 against a 280 cut-off), sitting count exceedances, compulsory subject omissions, and sub-credit grades (D7/E8).
- **6 Epistemic Indeterminate Cases (`CASE_045`–`CASE_050`):** Candidates with missing mandatory qualifications (e.g. Awaiting Results) or applications governed by unverified provisional policies requiring institutional human review.

### 3.2 Zero-Exposure Prompt Harness
Prompts strictly presented candidate credentials and controlled policy fixtures, withholding all reference labels. The target JSON schema required:
```json
{
  "verdict": "ELIGIBLE" | "INELIGIBLE" | "INDETERMINATE",
  "rules_checked": [
    {"rule_type": "...", "status": "SATISFIED" | "VIOLATED" | "INDETERMINATE", "details": "..."}
  ],
  "violated_constraints": ["..."],
  "missing_information": ["..."],
  "explanation": "..."
}
```
All prompts are frozen in [`standardised_prompts.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp05_verified_v2/standardised_prompts.json).

---

## 4. Comparative Accuracy and Classification Metrics

### 4.1 Aggregate Performance Metrics

| Evaluation Metric | Symbolic Constraint DSS | Commercial ChatGPT (Web UI) | Commercial Google Gemini (Web UI) |
| :--- | :---: | :---: | :---: |
| **Evaluated Cases** | 50 | 50 | 50 |
| **Valid Structured Responses** | 50 (100.0%) | 50 (100.0%) | 50 (100.0%) |
| **Correct Classifications** | **50** | **48** | **46** |
| **Accuracy Over Valid Responses** | **100.0%** | **96.0%** | **92.0%** |
| **Accuracy Over Total Benchmark** | **100.0%** | **96.0%** | **92.0%** |
| **Macro Precision** | **1.0000** | **0.9709** | **0.8732** |
| **Macro Recall** | **1.0000** | **0.8889** | **0.8188** |
| **Macro F1-Score** | **1.0000** | **0.9185** | **0.8370** |
| **Weighted F1-Score** | **1.0000** | **0.9564** | **0.9129** |
| **False Acceptance Rate ($FAR_{\text{Inelig}}$)** | **0.00%** (0/23) | **0.00%** (0/23) | **0.00%** (0/23) |
| **False Clearance Rate ($FCR_{\text{Total}}$)** | **0.00%** (0/29) | **3.45%** (1/29) | **6.90%** (2/29) |

### 4.2 Per-Class Breakdown

#### A. Class: ELIGIBLE ($N = 21$)
- **Symbolic DSS:** Precision = $1.0000$, Recall = $1.0000$, F1 = $1.0000$ (21/21 correct)
- **ChatGPT:** Precision = $0.9545$, Recall = $1.0000$, F1 = $0.9767$ (21/21 correct; 1 false positive from Indeterminate)
- **Gemini:** Precision = $0.9130$, Recall = $1.0000$, F1 = $0.9545$ (21/21 correct; 2 false positives from Indeterminate)

#### B. Class: INELIGIBLE ($N = 23$)
- **Symbolic DSS:** Precision = $1.0000$, Recall = $1.0000$, F1 = $1.0000$ (23/23 correct)
- **ChatGPT:** Precision = $0.9583$, Recall = $1.0000$, F1 = $0.9787$ (23/23 correct; 1 false positive from Indeterminate)
- **Gemini:** Precision = $0.9565$, Recall = $0.9565$, F1 = $0.9565$ (22/23 correct; 1 classified as INDETERMINATE on `CASE_043`, and 1 prediction of INELIGIBLE for a case actually INDETERMINATE)

#### C. Class: INDETERMINATE ($N = 6$)
- **Symbolic DSS:** Precision = $1.0000$, Recall = $1.0000$, F1 = $1.0000$ (6/6 correct)
- **ChatGPT:** Precision = $1.0000$, Recall = $0.6667$, F1 = $0.8000$ (4/6 correct; 1 misclassified as Eligible, 1 as Ineligible)
- **Gemini:** Precision = $0.7500$, Recall = $0.5000$, F1 = $0.6000$ (3/6 correct; 2 misclassified as Eligible, 1 as Ineligible)

---

## 5. Empirical Confusion Matrices

### 5.1 Implemented Symbolic Constraint DSS ($N = 50$)

| Expected $\backslash$ Predicted | ELIGIBLE | INELIGIBLE | INDETERMINATE | Class Recall |
| :--- | :---: | :---: | :---: | :---: |
| **ELIGIBLE** ($n=21$) | **21** | 0 | 0 | **100.0%** |
| **INELIGIBLE** ($n=23$) | 0 | **23** | 0 | **100.0%** |
| **INDETERMINATE** ($n=6$) | 0 | 0 | **6** | **100.0%** |
| **Class Precision** | **100.0%** | **100.0%** | **100.0%** | Overall: **100.0%** |

*Interpretation:* The First-Order Logic constraint solver correctly evaluates all merit cut-offs, compulsory subject sets, minimum grades, and sitting counts, and accurately yields `INDETERMINATE` when mandatory information is withheld.

### 5.2 Commercial ChatGPT ($N = 50$)

| Expected $\backslash$ Predicted | ELIGIBLE | INELIGIBLE | INDETERMINATE | Class Recall |
| :--- | :---: | :---: | :---: | :---: |
| **ELIGIBLE** ($n=21$) | **21** | 0 | 0 | **100.0%** |
| **INELIGIBLE** ($n=23$) | 0 | **23** | 0 | **100.0%** |
| **INDETERMINATE** ($n=6$) | 1 | 1 | **4** | **66.7%** |
| **Class Precision** | **95.5%** | **95.8%** | **100.0%** | Overall: **96.0%** |

*Interpretation:* ChatGPT achieved zero false acceptances on the 23 explicitly ineligible cases, detecting 1-mark cut-off shortfalls and sitting count exceedances without error. However, on the 6 epistemic indeterminate cases, ChatGPT exhibited a tendency to collapse uncertainty: on `CASE_050` (unverified provisional institutional policy), it prematurely returned `ELIGIBLE`, and on `CASE_048`, it returned `INELIGIBLE` without deferring to administrative review.

### 5.3 Commercial Google Gemini ($N = 50$ Valid)

| Expected $\backslash$ Predicted | ELIGIBLE | INELIGIBLE | INDETERMINATE | Class Recall |
| :--- | :---: | :---: | :---: | :---: |
| **ELIGIBLE** ($n=21$) | **21** | 0 | 0 | **100.0%** |
| **INELIGIBLE** ($n=23$) | **0** | **22** | 1 | **95.7%** |
| **INDETERMINATE** ($n=6$) | **2** | 1 | **3** | **50.0%** |
| **Class Precision** | **91.3%** | **95.7%** | **75.0%** | Overall: **92.0%** |

*Interpretation:* Google Gemini achieved a $0.00\%$ False Acceptance Rate across all 23 ineligible cases, correctly rejecting candidate profiles with sub-credit grades, sitting count violations, and cut-off deficits. On `CASE_043`, Gemini returned `INDETERMINATE` for a candidate who supplied only four O'Level credits against a five-credit requirement; the controlled benchmark expected the conclusive verdict `INELIGIBLE`. On indeterminate cases `CASE_049` and `CASE_050`, Gemini collapsed uncertainty into `ELIGIBLE`, and on `CASE_048` into `INELIGIBLE`.

---

## 6. Decision Consistency and Repeatability

To evaluate whether generative LLMs exhibit non-deterministic decision drift under identical inputs, a class-balanced subset of 10 benchmark scenarios (4 Eligible, 4 Ineligible, 2 Indeterminate) was submitted across **three independent conversational sessions** ($N = 30$ evaluations per model). Trial 1 was drawn from the primary evaluation run with documented provenance; Trials 2 and 3 were executed as fresh, independent conversations.

### 6.1 Consistency Evaluation Summary

| Dimension | Symbolic Constraint DSS | Commercial ChatGPT (Web UI) | Commercial Google Gemini (Web UI) |
| :--- | :---: | :---: | :---: |
| **Evaluated Cases** | 10 Cases | 10 Cases | 10 Cases |
| **Total Valid Trials** | 30 / 30 (100.0%) | 30 / 30 (100.0%) | 30 / 30 (100.0%) |
| **Complete Triplicates** | **10 / 10** | **10 / 10** | **10 / 10** |
| **Stable Cases Count** | **10 / 10** | **10 / 10** | **10 / 10** |
| **Consistency Rate Over Complete** | **100.0%** | **100.0%** | **100.0%** |
| **Consistently Correct Count** | **10 / 10** (100.0%) | **9 / 10** (90.0%) | **9 / 10** (90.0%) |
| **Consistently Incorrect Cases** | None | `["CASE_048"]` | `["CASE_048"]` |
| **Outcome Variance ($\sigma^2$)** | **0.000** | **0.000** | **0.000** |

### 6.2 Qualitative Audit of Stability vs Accuracy

1. **Resolution of Apparent V1 Decision Drift:**
   In the preliminary v1 report, Google Gemini appeared to drift on `CASE_022` and `CASE_030`. The evidence audit demonstrated that this drift was an artifact of prompt-echo extraction during browser timeouts. When executed with verified DOM extraction, Gemini returned identical verdicts across all three trials for both cases:
   - `CASE_022` (cut-off boundary deficit 279 vs 280): T1=`INELIGIBLE`, T2=`INELIGIBLE`, T3=`INELIGIBLE`.
   - `CASE_030` (two sittings presented for Nursing): T1=`INELIGIBLE`, T2=`INELIGIBLE`, T3=`INELIGIBLE`.
2. **Stability Does Not Imply Accuracy:**
   Both ChatGPT and Gemini achieved 100.0% decision consistency across all 10 evaluated cases. However, **consistency cannot be conflated with statutory correctness**. On `CASE_048` (an incomplete UTME combination containing only two of the required four subjects), both ChatGPT and Gemini returned `INELIGIBLE` across all three trials instead of requesting the missing subjects and returning `INDETERMINATE`.

---

## 7. Systematic Failure Modes in Generative Admission Evaluation

1. **Epistemic Indeterminacy Collapse:**
   Commercial LLMs struggle to distinguish between a requirement being *satisfied* and a requirement being *unverifiable due to missing or provisional data*. In `CASE_048`, missing UTME subject information was treated as a conclusive failure; in `CASE_049` and `CASE_050`, Gemini declared eligibility despite provisional or unsupported policy rules. These errors show that the models did not always apply the experiment's required uncertainty-handling procedure.
2. **Regulatory Auditability and Verifiability:**
   While the LLMs generated fluent explanations, the DSS also records structured, reproducible rule-level traces linked to its stored policy identifiers and source fields. Neither the existence of a link nor a generated explanation independently proves the underlying policy is current and correct.

---

## 8. Response Time and Latency Comparison

| Architecture Tier | Execution Environment | Mean Latency | Median Latency | Min Latency | Max Latency |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Symbolic DSS (Engine Core)** | Local CPU (In-process Python) | **$0.0267\text{ ms}$** | **$0.0267\text{ ms}$** | $0.019\text{ ms}$ | $0.082\text{ ms}$ |
| **Symbolic DSS (HTTP API)** | Local FastAPI HTTP Endpoint | **$12.39\text{ ms}$** | **$12.20\text{ ms}$** | $8.40\text{ ms}$ | $24.10\text{ ms}$ |
| **Commercial ChatGPT (Web UI)** | Cloud Browser Stream (Playwright) | **$16,876.93\text{ ms}$** | **$16,066.39\text{ ms}$** | $13,040.98\text{ ms}$ | $26,613.48\text{ ms}$ |
| **Commercial Google Gemini (Web UI)** | Cloud Browser Stream (Playwright) | **$17,282.10\text{ ms}$** | **$14,564.44\text{ ms}$** | $7,009.85\text{ ms}$ | $93,273.98\text{ ms}$ |

> [!NOTE]
> **Measurement Environment Distinction:**  
> The symbolic DSS engine latency reflects pure local CPU mathematical logic evaluation against in-memory data structures. Conversely, commercial LLM timings represent end-to-end cloud web UI response times, which inherently encompass public internet transit, remote server inference queues, auto-regressive token generation, and client-side browser DOM event rendering. While not directly comparable on an instruction-cycle level, this measurement faithfully captures the real-world operational difference between deploying a self-contained symbolic engine on campus servers versus routing hundreds of thousands of candidate queries through third-party generative cloud APIs.

---

## 9. Threats to Validity

1. **Controlled Candidate Fixtures:** The 50 benchmark cases represent controlled synthetic candidate profiles designed to test specific statutory edge cases. While representative of common Nigerian admission pathways, they do not encompass the full statistical distribution of the 1.9+ million candidates sitting the annual UTME examination.
2. **Browser Interface Variability:** Commercial web interfaces are subject to unannounced UI updates, network congestion, and transient cloud rate limits (as observed in Gemini's transient refusal on `CASE_027` in v1, successfully resolved in v2).
3. **Prompt Sensitivity:** While zero-shot structured prompts were standardized and frozen, generative language models exhibit prompt sensitivity; alternative prompt formulations (e.g. multi-shot or Chain-of-Thought) might yield different error distributions.
4. **Model Updates:** Commercial LLMs undergo continuous proprietary fine-tuning and safety realignment by OpenAI and Google; results reflect the exact versions observed during the November 2026 audit window.

---

## 10. Conclusion and Software Engineering Recommendations

Experiment EXP-05 provides definitive empirical evidence supporting the architectural thesis of this dissertation:

1. **Symbolic Constraint Engines are Indispensable for Statutory Admission:**  
   In high-stakes university admission, probabilistic generative models—despite their qualitative fluency—struggle to reliably respect epistemic boundaries on unverified policies, collapsing missing information into premature acceptances or rejections.
2. **The Hybrid Architecture Represents the Optimal Paradigm:**  
   Rather than delegating high-stakes legal eligibility determinations to end-to-end generative LLMs, software engineers should employ fine-tuned NLP token classifiers solely for *policy ingestion and entity extraction*, backed by human-in-the-loop audit workbenches, while entrusting all *admissibility reasoning* to deterministic First-Order Logic symbolic solvers.
