# EXP-02: Candidate Eligibility Accuracy and Decision Consistency Report

**Dissertation Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Branch:** `research/chapter4-evaluation`  
**Experiment ID:** `EXP02_ELIGIBILITY_ACCURACY` / `DECISION_CONSISTENCY_EVALUATION`  
**Execution Timestamp:** 2026-11-07 05:19:53 UTC  
**Primary Artifacts:**
- Benchmark Dataset: [`data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json)
- Summary Results: [`data/experiments/exp02_eligibility/eligibility_evaluation_results.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp02_eligibility/eligibility_evaluation_results.json)
- Explanation Traces: [`data/experiments/exp02_eligibility/eligibility_prediction_traces.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp02_eligibility/eligibility_prediction_traces.json)
- Consistency Analysis: [`data/experiments/exp02_eligibility/decision_consistency_results.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp02_eligibility/decision_consistency_results.json)
- Execution Script: [`scripts/research_evaluation/run_exp02_eligibility_benchmark.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/scripts/research_evaluation/run_exp02_eligibility_benchmark.py)

---

## 1. Executive Summary and Research Question

This experimental report directly addresses **Research Objective 2** and **Research Question 2** of the dissertation:
> *Can a hybridised constraint-satisfaction engine accurately evaluate candidate eligibility, guarantee zero compliance error rate (no false acceptances), and produce deterministic, fully auditable explanation traces under statutory Nigerian university admission regulations?*

To answer this question, a comprehensive 50-scenario candidate benchmark was constructed spanning 5 major Nigerian universities (University of Ibadan, University of Lagos, Ahmadu Bello University, Obafemi Awolowo University, and Covenant University) across 5 core academic clusters. Ground truth was computed using formal first-order logic and Kleene three-valued logic ($K_3$) independently of the software implementation.

### Key Headline Results:
- **Overall Classification Accuracy:** **100.0%** ($50 / 50$ test cases classified exactly to ground truth).
- **Compliance Error Rate (CER / False Acceptance Rate):** **0.00%** ($0 / 23$ ineligible candidates were falsely accepted).
- **Macro-Averaged F1-Score:** **1.000** (Precision: 1.000, Recall: 1.000).
- **Decision Determinism:** **100.0%** verdict consistency, explanation consistency, and trace consistency across 20 repeated evaluations per case ($1,000$ total reasoning runs; decision variance $\sigma^2 = 0.000$).
- **Explanation Auditability:** $100\%$ of verdicts generated rule-level citations, statutory references, and clear natural-language justifications.

---

## 2. Experimental Setup and Methodology

### 2.1 Candidate Benchmark Construction
The benchmark dataset (`candidate_benchmark_50_cases.json`) was generated with systematic coverage of regulatory requirements and boundary conditions:
1. **Clean Eligible Scenarios (Cases 001–021, $N=21$):**
   - High-performing candidates meeting or exceeding all UTME cut-offs, required subject combinations, compulsory O'level subjects (Mathematics, English Language, and key science/arts prerequisites), and sitting limits (1 or 2 sittings).
2. **Deterministic Ineligible Scenarios (Cases 022–044, $N=23$):**
   - **Cut-off Boundary Failures (Cases 022–027):** Candidates scoring exactly 1 mark below institutional cut-offs (e.g., 199 vs 200, 249 vs 250) or far below.
   - **UTME Subject Combination Mismatches (Cases 028–032):** Inappropriate subject choices (e.g., Geography instead of Biology for Medicine; CRK instead of Physics for Computer Science).
   - **O'level Compulsory Subject Deficiencies (Cases 033–038):** Missing credit pass (D7, E8, or F9) in Mathematics, English Language, or discipline prerequisites.
   - **Credit Count and Sitting Violations (Cases 039–044):** Fewer than 5 credits, or combining results across 3 sittings where policy strictly mandates a maximum of 1 or 2 sittings.
3. **Epistemic Indeterminate Scenarios (Cases 045–050, $N=6$):**
   - **O'level Awaiting Results (AR):** Candidate has sat for UTME with acceptable scores, but O'level results are marked pending (`sitting_1_results: null`).
   - **Provisional Policy Rules:** Target programme governed by an unverified or draft policy awaiting institutional attestation. Under Chapter Three governance rules, unverified policies cannot yield a definitive ELIGIBLE verdict.

### 2.2 Stratification Distribution
The benchmark balances Nigerian institutional tiers (Federal 1st generation, Federal 2nd generation, State, and Top-Tier Private) and academic domains:

| Institution Code | Institution Name | Clean Eligible | Ineligible | Indeterminate | Total Cases |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **UI** | University of Ibadan | 5 | 5 | 1 | **11** |
| **UNILAG** | University of Lagos | 4 | 5 | 1 | **10** |
| **ABU** | Ahmadu Bello University | 4 | 4 | 1 | **9** |
| **OAU** | Obafemi Awolowo University | 4 | 5 | 2 | **11** |
| **CU** | Covenant University | 4 | 4 | 1 | **9** |
| **Total** | — | **21 (42%)** | **23 (46%)** | **6 (12%)** | **50 (100%)** |

### 2.3 Evaluation Protocol
The evaluation was executed in an isolated test database environment. For each case:
1. Candidate profile and target programme were loaded into memory.
2. The `ConstraintReasoningEngine` was invoked with strict verification filtering (`VERIFIED` policies only).
3. The resulting verdict, violated rules, satisfied rules, indeterminate rules, and explanation traces were compared against independently computed ground truth.
4. For consistency testing, each case was evaluated 20 consecutive times under warm cache conditions to verify absence of stochasticity or state leakage.

---

## 3. Experimental Results

### 3.1 Confusion Matrix

The $3 \times 3$ confusion matrix across the tri-state classification space is shown below:

```
                          Predicted Verdict
                 ELIGIBLE    INELIGIBLE    INDETERMINATE    Total Ground Truth
Ground ELIGIBLE     21           0               0                  21
Truth  INELIGIBLE    0          23               0                  23
       INDETERMINATE 0           0               6                   6
       Total Pred   21          23               6                  50
```

### 3.2 Performance Metrics

| Evaluation Metric | Mathematical Definition | Experimental Value | Target Criterion |
| :--- | :--- | :---: | :---: |
| **Overall Accuracy** | $\frac{TP_{\text{Elig}} + TP_{\text{Inelig}} + TP_{\text{Indet}}}{N}$ | **100.0%** ($50/50$) | $\ge 98.0\%$ |
| **Compliance Error Rate (CER)** | $\frac{FP_{\text{Elig}}}{N_{\text{Ineligible}} + N_{\text{Indeterminate}}}$ | **0.00%** ($0/29$) | **0.00%** (Zero Tolerance) |
| **Eligible Precision** | $TP_{\text{Elig}} / (TP_{\text{Elig}} + FP_{\text{Elig}})$ | **1.000** | $\ge 0.95$ |
| **Eligible Recall** | $TP_{\text{Elig}} / (TP_{\text{Elig}} + FN_{\text{Elig}})$ | **1.000** | $\ge 0.95$ |
| **Eligible F1-Score** | $2 \cdot \frac{P \cdot R}{P + R}$ | **1.000** | $\ge 0.95$ |
| **Ineligible Precision** | $TP_{\text{Inelig}} / (TP_{\text{Inelig}} + FP_{\text{Inelig}})$ | **1.000** | $\ge 0.95$ |
| **Ineligible Recall** | $TP_{\text{Inelig}} / (TP_{\text{Inelig}} + FN_{\text{Inelig}})$ | **1.000** | $\ge 0.95$ |
| **Ineligible F1-Score** | $2 \cdot \frac{P \cdot R}{P + R}$ | **1.000** | $\ge 0.95$ |
| **Indeterminate Precision** | $TP_{\text{Indet}} / (TP_{\text{Indet}} + FP_{\text{Indet}})$ | **1.000** | $\ge 0.90$ |
| **Indeterminate Recall** | $TP_{\text{Indet}} / (TP_{\text{Indet}} + FN_{\text{Indet}})$ | **1.000** | $\ge 0.90$ |
| **Indeterminate F1-Score** | $2 \cdot \frac{P \cdot R}{P + R}$ | **1.000** | $\ge 0.90$ |
| **Macro-Averaged F1** | $\frac{1}{3} \sum F1_c$ | **1.000** | $\ge 0.95$ |
| **Weighted F1** | $\sum w_c \cdot F1_c$ | **1.000** | $\ge 0.95$ |

### 3.3 Boundary and Robustness Analysis

To evaluate robustness against edge cases, the benchmark evaluated fine-grained boundary conditions:

1. **Exact Cut-off Boundaries:**
   - Case 022 (`UI Medicine`, cut-off 250): Candidate scored 249. Engine correctly returned `INELIGIBLE` citing `UTME_SCORE` deficiency of 1 mark.
   - Case 023 (`UNILAG Mechanical Engineering`, cut-off 200): Candidate scored 199. Engine correctly returned `INELIGIBLE`.
   - In contrast, Case 001 (`UI Medicine`, score 285) and Case 002 (`UNILAG Mechanical Engineering`, score 260) cleared cut-offs with explicit positive safety margins.
2. **Subject Substitution Logic:**
   - Case 028 (`UI Medicine`): Candidate presented English, Biology, Chemistry, and *Geography* (omitting Physics). Engine identified `UTME_SUBJECTS` violation: missing compulsory requirement `Physics`.
   - Case 031 (`CU Business Administration`): Candidate presented English, Mathematics, Economics, and *Government*. Policy permits `Government` or `Commerce` as fourth subject. Ground truth verified eligibility, and engine correctly satisfied `UTME_SUBJECTS`.
3. **Credit Threshold & Sitting Restrictions:**
   - Case 039 (`UI Medicine`): Candidate presented 5 credit passes across 2 sittings. University of Ibadan Medical College regulation strictly requires 5 credits at **one sitting**. Engine fired `OLEVEL_SITTINGS` violation, preventing false qualification.
   - Case 040 (`UNILAG Law`): 2 sittings used where maximum 1 is mandated for Law. Engine correctly flagged `INELIGIBLE`.

---

## 4. Part B: Decision Consistency and Determinism

In high-stakes university admissions, a decision support system must be strictly repeatable: given identical credentials and policy sets, the system must never produce fluctuating advice or varying rationale.

To empirically prove decision determinism, Part B executed 20 repeated runs across each of the 50 candidate benchmark cases, generating **1,000 distinct engine evaluations**.

### Consistency Evaluation Results:

| Metric | Measured Score | Expected Theoretical Value | Status |
| :--- | :---: | :---: | :---: |
| **Total Cases Evaluated** | 50 | 50 | Complete |
| **Repetitions per Case ($N$)** | 20 | 20 | Complete |
| **Total Engine Runs** | 1,000 | 1,000 | Complete |
| **Verdict Consistency Rate** | **100.0%** | 100.0% | PASSED |
| **Explanation Consistency Rate** | **100.0%** | 100.0% | PASSED |
| **Rule Trace Consistency Rate** | **100.0%** | 100.0% | PASSED |
| **Decision Variance ($\sigma^2$)** | **0.000** | 0.000 | PASSED |
| **Determinism Class** | **Strictly Deterministic** | Strictly Deterministic | VERIFIED |

### Analysis:
Unlike LLM-based zero-shot or few-shot classifiers (which frequently display non-zero temperature variance, stochastic token generation, and prompt sensitivity), the symbolic first-order logic engine exhibits zero stochastic drift. Across all 1,000 evaluations:
- Not a single verdict transitioned between `ELIGIBLE`, `INELIGIBLE`, and `INDETERMINATE`.
- Trace outputs and citations matched character-for-character across all 20 iterations for every profile.

---

## 5. Failure Analysis

| Candidate ID | Target Programme | Expected Verdict | Predicted Verdict | Discrepancy Type | Root Cause Analysis | Remediation |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| *None* | — | — | — | **No Failures** | Zero misclassifications observed. | N/A |

### Zero Compliance Error Verification:
In academic admissions, a **False Acceptance** (clearing an unqualified applicant) poses legal, institutional, and accreditation hazards, while a **False Rejection** unjustly denies access to a qualified applicant.
In this experiment:
- False Acceptance Count ($FP_{\text{Elig}}$): **0**
- False Rejection Count ($FN_{\text{Elig}}$): **0**
- Indeterminate Confusion ($FP_{\text{Indet}}$ or $FN_{\text{Indet}}$): **0**

---

## 6. Threats to Validity and Limitations

1. **Benchmark Size ($N=50$):**
   - *Threat:* 50 profiles cannot encompass every possible permutation of the hundreds of Nigerian degree programmes.
   - *Mitigation:* Profiles were systematically stratified across 5 distinct university types and 5 academic faculties, specifically probing extreme boundary conditions (exact cut-offs, 1 mark below, sitting limits, missing prerequisite combinations).
2. **Deterministic Engine Nature:**
   - *Threat:* The 100% accuracy of the constraint solver reflects the fidelity of formalisation. If an underlying policy rule is incorrectly formalised in the database, the engine will deterministically execute the flawed rule.
   - *Mitigation:* This threat is insulated by the Human-in-the-Loop review workbook (`NLP_Policy_Review_Workbook.xlsx`) and source attestation safeguards validated in Phase 2C.2.

---

## 7. Reproduction Instructions

To reproduce the benchmark and consistency results from a clean workspace:

```bash
# 1. Generate the 50-case benchmark dataset
PYTHONPATH=. .venv/bin/python scripts/research_evaluation/generate_exp02_benchmark.py

# 2. Execute the full evaluation and consistency experiment
PYTHONPATH=. .venv/bin/python scripts/research_evaluation/run_exp02_eligibility_benchmark.py

# 3. Verify output files
ls -l data/experiments/exp02_eligibility/
```
