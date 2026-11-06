# Chapter Four Experimental Evaluation Plan: Reproducible Empirical Protocols

**Author**: Senior NLP Research Engineer, Software Evaluation Specialist, and Research Reproducibility Engineer  
**Project**: Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Branch**: `research/chapter4-evaluation`  
**Date**: November 2026  
**Status**: Authoritative Experimental Protocol Specification  

---

## 1. Overview and Scientific Integrity Principles

This experimental evaluation plan formalizes the empirical protocols required to evaluate the Decision Support System for **Chapter Four (System Implementation and Results)**. 

To eliminate the methodological deficits identified in the preliminary evaluation (static metrics, predefined LLM values, programmatic survey generation, and duplicate benchmarks), every experiment in this plan adheres to four **Reproducibility Mandates**:
1. **Raw Trace Persistence**: No aggregate metric (Precision, Accuracy, Latency) may be reported without an accompanying machine-readable JSON/CSV log recording individual item-level predictions.
2. **Deterministic Provenance**: Every experiment run must link to a signed `experiment_manifest.json` recording the exact Git commit, software versions, database state, random seed, and timestamps.
3. **Independent Gold-Standard Ground Truth**: System predictions must be evaluated against expert-verified ground truth prepared independently from system code.
4. **Zero Fabrication**: Simulated, randomized, or hand-coded results are strictly barred. If an experiment cannot be run (e.g. human participant surveys pending), it must be reported as pending or staged.

### 1.1 Authoritative Alignment with Chapter Three Evaluation Strategy
The experimental suite is derived directly from the evaluation methodology specified in [`docs/chapters/DISSERTATION_CHAPTERS_1_TO_3.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/docs/chapters/DISSERTATION_CHAPTERS_1_TO_3.md) (Chapter Three, Section 3.6):

| Experiment Code | Title | Chapter Three Section | Target Evaluation Dimensions |
| :--- | :--- | :---: | :--- |
| **EXP-01** | NLP Policy Extraction & Normalisation Accuracy | **Section 3.6.2** | Precision, Recall, and F1-score against manually annotated policy text; exact-match accuracy on complete rule records. |
| **EXP-02** | Candidate Eligibility Assessment Accuracy | **Section 3.6.3** | Accuracy, Precision, Recall, F1, and $3\times 3$ confusion matrix against expert-validated candidate cases; indeterminate analysis. |
| **EXP-03** | Alternative Recommendation & Macro-Discipline Guard | **Section 3.4.4 & 3.6.3** | Hard constraint compliance guarantee ($E(c, p') = 1$) and zero cross-faculty discipline contamination. |
| **EXP-04** | Computational Latency & Execution Efficiency | **Section 3.6.4** | Isolated constraint engine micro-benchmarking ($N=1,000$ runs) and end-to-end web service response time. |
| **EXP-05** | Comparative Evaluation with Selected LLMs | **Section 3.6.6** | Live API benchmark against GPT-4o and Gemini 1.5 Pro evaluating decision accuracy, consistency, hallucination rate, and latency. |
| **EXP-06** | Stakeholder Usability & User Acceptance | **Section 3.6.5** | Real-world task interaction and standardized survey instruments (SUS and TAM) across candidates, counsellors, and admissions officers. |

---

## 2. Priority Experiment 1: NLP Policy Rule Extraction & Normalisation Accuracy (EXP-01)

### 1. Research Objective
**Objective 1**: Extract, normalise, and formally represent admission requirements from official JAMB and university policy documents using NLP.

### 2. Input Data
- **Corpus**: 50 authentic policy text excerpts extracted from official publications:
  - JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026.
  - University of Ibadan Undergraduate Academic Prospectus 2025/2026.
  - University of Lagos Undergraduate Student Handbook 2025/2026.
  - Obafemi Awolowo University Faculty Regulations 2025/2026.
  - Ahmadu Bello University Faculty Guidelines 2025/2026.
- **Coverage**: 10 Medical/Health, 10 Engineering/Technology, 10 Computing/Sciences, 10 Social/Management, 10 Law/Arts.
- **Format**: Stored in `data/gold_standard/nlp_policy_corpus_50_passages.json`.

### 3. Ground-Truth Preparation
- Passages are independently annotated following the schema in `data/gold_standard/nlp_annotation_dataset_template.json`.
- Each passage contains:
  - Token-level entity spans: `SUBJECT`, `GRADE`, `SCORE_THRESHOLD`, `SITTING_LIMIT`.
  - Ground-truth target constraints: Minimum 140 ground-truth directives partitioned into:
    1. Sitting Limits ($M_{\text{sit}} \in \{1, 2\}$).
    2. UTME Cut-Off Scores ($\theta_{\text{min}}$).
    3. Mandatory UTME 4-Subject Combinations ($\mathcal{S}_{\text{utme}}$).
    4. Compulsory O-Level Credits ($\mathcal{S}_{\text{comp}} \subseteq O, g \le C_6$).
    5. Special Waivers / Concessions.
- Double-reviewed and signed off with status `VERIFIED`.

### 4. Evaluation Function & API Endpoint
- **Baseline Extractor**: `PolicyExtractor.extract_from_text(raw_text, citation, page, programme_code)` in [`backend/app/nlp/extractor.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/nlp/extractor.py#L36-L76).
- **HTTP Endpoint**: `POST /api/v1/nlp/extract` (defined in [`backend/app/api/v1/endpoints/nlp.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/api/v1/endpoints/nlp.py#L25-L94)).
- **Subsequent Phase**: Transformer / LLM extraction endpoints executing against the identical text input.

### 5. Evaluation Metrics
For each of the 5 constraint categories and in the aggregate:
- **True Positives ($TP$)**: Extracted rule matches ground-truth rule type, operator, and normalized target value.
- **False Positives ($FP$)**: Extracted rule that does not exist in ground truth or contains incorrect values/thresholds.
- **False Negatives ($FN$)**: Ground-truth directive present in text but missed by the extractor.
- **Precision**: $\text{Precision} = \frac{TP}{TP + FP}$
- **Recall**: $\text{Recall} = \frac{TP}{TP + FN}$
- **F1-Score**: $\text{F1} = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$
- **Macro and Micro-averaged F1** across all 5 directive classes.

### 6. Raw Output Format
Saved to `data/experiments/exp01_nlp_extraction/`:
- `raw_extractions.json`: Individual JSON array of all 50 passages with ground truth vs predicted rule objects.
- `confusion_and_metrics.json`: Per-class $TP, FP, FN$, Precision, Recall, F1.

### 7. How the Result Will Be Reproduced
- Dedicated runner script: `python scripts/research_evaluation/run_exp01_nlp_extraction.py`.
- Generates `experiment_manifest.json` with execution checksum.

### 8. Necessary Human-Review Activities
- Manual audit of passage annotations against source brochure PDFs to ensure 100% ground-truth accuracy.
- Adjudication of partial extractions (e.g. correct subject extracted but incomplete credit count).

### 9. Current Readiness
- **Extractor Baseline**: 100% Ready (`PolicyExtractor` operational).
- **Gold-Standard Dataset**: Schema created; authentic text passages must be formalized in Phase 2.

### 10. Missing Implementation or Dataset
- Formalized gold-standard JSON with verified entity spans.
- Execution runner script `run_exp01_nlp_extraction.py`.

---

## 3. Priority Experiment 2: Candidate Eligibility Assessment & Decision Accuracy (EXP-02)

### 1. Research Objective
**Objective 2 & 3**: Assess candidate profiles against validated constraints, providing deterministic eligibility verdicts with 0% compliance error rate and auditable explanations.

### 2. Input Data
- **Benchmark Corpus**: Exactly 50 **unique, non-duplicated** candidate scenarios.
- **Institutional Distribution**:
  - University of Ibadan (UI, Federal): 10 cases.
  - University of Lagos (UNILAG, Federal): 10 cases.
  - Ahmadu Bello University (ABU, Federal): 10 cases.
  - Obafemi Awolowo University (OAU, Federal): 10 cases.
  - Covenant University (CU, Private): 10 cases.
- **Academic Disciplines**: Medicine & Clinical Sciences, Computing & IT, Engineering, Law, Accounting & Management, Agricultural Sciences.
- **Test Group Stratification**:
  1. *Clean Eligible*: 15 distinct cases satisfying all institutional and departmental criteria.
  2. *Cut-Off Boundary Cases*: 10 distinct cases testing $\theta_{\text{min}} - 1$ (fail), $\theta_{\text{min}}$ (pass), and $\theta_{\text{min}} + 1$ (pass).
  3. *Sitting Limit Violations*: 7 distinct cases with 2 sittings applied to single-sitting clinical faculties.
  4. *UTME Subject Mismatches*: 7 distinct cases (e.g. sat Economics instead of Physics for Engineering).
  5. *O-Level Prerequisite Deficiencies*: 7 distinct cases ($D_7$ or missing compulsory credit).
  6. *Indeterminate / Incomplete Credentials*: 4 distinct cases with missing UTME score or pending WAEC results.

### 3. Ground-Truth Preparation
- Ground truth created using `data/gold_standard/eligibility_reference_dataset_template.json`.
- Each scenario specifies:
  - Exact target institution code and programme name.
  - Full candidate credentials ($S_{\text{utme}}, \sigma_{\text{utme}}, Q_{\text{olevel}}, k_{\text{sittings}}$).
  - Expected Kleene Tri-State Verdict: $\text{Verdict}^* \in \{\text{ELIGIBLE}, \text{INELIGIBLE}, \text{INDETERMINATE}\}$.
  - Expected violated rule codes and handbook citations for ineligible cases.
- Validated independently by cross-referencing published institutional criteria.

### 4. Evaluation Function & API Endpoint
- **Core Reasoning Engine**: `ConstraintReasoningEngine.evaluate()` in [`backend/app/reasoning/engine.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/reasoning/engine.py#L90-L188).
- **HTTP REST Endpoint**: `POST /api/v1/evaluation/evaluate` in [`backend/app/api/v1/endpoints/evaluation.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/api/v1/endpoints/evaluation.py#L73-L190).

### 5. Evaluation Metrics
- **Classification Accuracy**: $\text{Acc} = \frac{\sum_{i=1}^{50} \mathbb{I}[\text{Verdict}_i = \text{Verdict}^*_i]}{50} \times 100\%$
- **Compliance Error Rate (Critical)**: Frequency where an unqualified candidate is erroneously ruled ELIGIBLE (False Acceptance Rate):
  $$\text{CER} = \frac{\text{Count}(\text{Verdict} = \text{ELIGIBLE} \land \text{Verdict}^* = \text{INELIGIBLE})}{\text{Count}(\text{Verdict}^* = \text{INELIGIBLE})} \times 100\%$$
  *System Target: Strictly $0.00\%$*.
- **Tri-State Confusion Matrix**: $3 \times 3$ matrix covering Eligible, Ineligible, Indeterminate.
- **Trace Citation Accuracy**: Percentage of violated rules whose citation matches official policy text.

### 6. Raw Output Format
Saved to `data/experiments/exp02_candidate_eligibility/`:
- `candidate_evaluation_traces_50.json`: Complete record of candidate input, rule traces, verdict, and discrepancy flags.
- `eligibility_metrics_summary.json`: Accuracy, CER, confusion matrix, and execution timestamps.

### 7. How the Result Will Be Reproduced
- Executed via: `python scripts/research_evaluation/run_exp02_eligibility_benchmark.py`.

### 8. Necessary Human-Review Activities
- Verification that institutional cut-offs in the database match 2025/2026 published figures for the 5 selected universities.

### 9. Current Readiness
- **Reasoning Engine**: 100% Ready (`ConstraintReasoningEngine` tested and passed).
- **Benchmark Dataset**: Redundant old benchmark must be replaced with the deduplicated 5-institution dataset.

### 10. Missing Implementation or Dataset
- Deduplicated 50-case benchmark file conforming to `eligibility_reference_dataset_template.json`.

---

## 4. Priority Experiment 3: Recommendation Feasibility & Macro-Discipline Guard (EXP-03)

### 1. Research Objective
**Objective 2 & 3**: Validate that the multi-criteria course recommender suggests only 100% compliant alternatives ($E(c, p') = 1$) without cross-faculty discipline contamination.

### 2. Input Data
All candidate scenarios from EXP-02 that resulted in `INELIGIBLE` ($N \approx 28\text{--}30$ scenarios).

### 3. Ground-Truth Preparation
- For each rejected candidate, the pool of valid alternatives must belong strictly to the candidate's verified macro-discipline $\mathcal{D}$:
  $$\mathcal{D} \in \{\text{Science \& Technology}, \text{Medical \& Health}, \text{Social \& Management}, \text{Arts \& Humanities}\}$$
- Ground truth rule: A candidate rejected from Engineering may receive recommendations in Computer Science, Physics, or Mathematics, but **0 recommendations** in Accounting, Economics, or Law.

### 4. Evaluation Function
- `rank_recommendations()` in [`backend/app/reasoning/recommender.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/reasoning/recommender.py#L58-L146).

### 5. Evaluation Metrics
- **Discipline Contamination Rate**:
  $$\text{DCR} = \frac{\text{Count}(\text{Discipline}(p') \ne \text{Discipline}(p_{\text{target}}))}{\text{Total Recommendations Checked}} \times 100\% \quad (\text{Target: } 0.00\%)$$
- **Alternative Statutory Feasibility Guarantee Rate**:
  $$\text{AFG} = \frac{\text{Count}(E(c, p') = \text{ELIGIBLE})}{\text{Total Recommendations Checked}} \times 100\% \quad (\text{Target: } 100.00\%)$$
- **Mean Recommended Alternatives Per Ineligible Candidate**.

### 6. Raw Output Format
Saved to `data/experiments/exp03_recommender/recommender_feasibility_results.json`.

### 7. How the Result Will Be Reproduced
- Run as part of `scripts/research_evaluation/run_exp03_recommender_evaluation.py`.

### 8. Necessary Human-Review Activities
- Qualitative review of recommended course ranking rationale strings for semantic appropriateness.

### 9. Current Readiness
- Recommender logic and macro-discipline classifier are 100% implemented and tested.

---

## 5. Priority Experiment 4: Computational Latency Micro-Benchmark (EXP-04)

### 1. Research Objective
**Objective 3**: Measure system response time, execution latency, and scalability.

### 2. Input Data
- Benchmark candidate profile evaluated against a 5-rule statutory policy version.

### 3. Ground-Truth Preparation
- Static input profile; $N = 1,000$ consecutive execution runs using `time.perf_counter_ns()`.

### 4. Evaluation Functions
- **Phase A (Isolated Constraint Reasoning Engine)**: `ConstraintReasoningEngine.evaluate_programme_rules(candidate, rules)`.
- **Phase B (End-to-End API Call via HTTP)**: Client requests via `httpx.AsyncClient` against running FastAPI test server.

### 5. Evaluation Metrics
- Arithmetic Mean Latency ($\text{ms}$).
- Median Latency ($P_{50}$, $\text{ms}$).
- 90th, 95th, and 99th Percentile Latency ($P_{90}, P_{95}, P_{99}$, $\text{ms}$).
- Minimum and Maximum Execution Time ($\text{ms}$).
- Standard Deviation ($\sigma$, $\text{ms}$).

### 6. Raw Output Format
Saved to `data/experiments/exp04_latency/latency_microbenchmark_1000_runs.json`.

### 7. How the Result Will Be Reproduced
- Executed via: `python scripts/research_evaluation/run_exp04_latency_microbenchmark.py`.

### 8. Necessary Human-Review Activities
- Verification that execution hardware, CPU frequency, RAM, and OS build are documented in the experiment manifest.

### 9. Current Readiness
- 100% Ready (Logic exists; needs standalone execution in the research evaluation directory).

---

## 6. Priority Experiment 5: Comparative Evaluation Against LLM Baselines (EXP-05)

### 1. Research Objective
**Objective 3**: Evaluate extraction accuracy, eligibility decision accuracy, consistency, response time, and hallucination rate against selected state-of-the-art LLM tools.

### 2. Input Data
The identical 50 deduplicated candidate scenarios from EXP-02, paired with the official statutory brochure text for the target course.

### 3. Ground-Truth Preparation
- Same ground truth as EXP-02 ($\text{Verdict}^* \in \{\text{ELIGIBLE}, \text{INELIGIBLE}, \text{INDETERMINATE}\}$).
- Prompts constructed with standard zero-shot and few-shot Chain-of-Thought (CoT) system instructions:
  *"You are an expert Nigerian university admissions screening committee member. Based strictly on the following policy text, determine if the applicant is ELIGIBLE, INELIGIBLE, or INDETERMINATE..."*

### 4. Evaluation Function
- Automated API harness:
  - `openai` Python SDK calling `gpt-4o`.
  - `google-genai` / `google-generativeai` calling `gemini-1.5-pro` (or `gemini-2.5-flash`).
  - Recorded with structured JSON schema outputs (`response_format={"type": "json_object"}`).

### 5. Evaluation Metrics
- **Decision Accuracy (%)**.
- **Regulatory Compliance Error Rate (%)**: Frequency where LLM declares an ineligible student eligible.
- **Hallucination Rate (%)**: Frequency where LLM invents non-existent regulatory requirements, incorrect cut-offs, or fabricated sittings policies.
- **Constraint Audit Precision (%)**: Precision of citing valid brochure clauses.
- **Mean API Latency ($\text{ms}$)**.
- **Repeatability Variance**: Variance across 3 repeated runs on identical temperature ($T=0.0$).

### 6. Raw Output Format
Saved to `data/experiments/exp05_llm_comparison/`:
- `llm_raw_responses.json`: Exact API responses, prompt tokens, completion tokens, latency, and parsed verdict.
- `comparative_evaluation_matrix.json`: Comparative performance table contrasting Symbolic DSS vs GPT-4o vs Gemini.

### 7. How the Result Will Be Reproduced
- Executed via: `python scripts/research_evaluation/run_exp05_llm_comparative_benchmark.py`.
- Requires valid `OPENAI_API_KEY` and `GEMINI_API_KEY`.

### 8. Necessary Human-Review Activities
- Manual inspection of LLM trace justifications to verify hallucination classifications.

### 9. Current Readiness
- Script harness needs to be implemented in Phase 3. Requires API key configuration.

---

## 7. Priority Experiment 6: Stakeholder Usability & Acceptance Evaluation (EXP-06)

### 1. Research Objective
**Objective 3**: Evaluate explanation quality and user acceptance across secondary school leavers, guidance counsellors, and university admissions officers.

### 2. Evaluation Instruments
1. **System Usability Scale (SUS)**: 10 standardized 5-point Likert items (yielding a calibrated score from $0\text{--}100$).
2. **Technology Acceptance Model (TAM)**:
   - Perceived Usefulness (PU): 4 items.
   - Perceived Ease of Use (PEOU): 4 items.
   - Decision Transparency & Traceability (DTT): 2 items.
   - Behavioural Intention to Use (BIU): 2 items.

### 3. Sampling & Target Population
- Minimum 30 human participants:
  - 20 Prospective Candidates (Secondary School Leavers / UTME Candidates).
  - 5 Secondary School Guidance Counsellors.
  - 5 University Admissions / Academic Affairs Officers.

### 4. Administration Protocol
- Participants complete a real-world task on the live DSS web interface:
  1. Complete candidate self-assessment via the 4-step wizard.
  2. Inspect the verdict card and review the First-Order Logic requirement breakdown.
  3. Explore ranked alternative programmes for ineligible profiles.
  4. Query the guidance conversational assistant in the Chat tab.
- Submit the survey via digital form.

### 5. Evaluation Metrics
- Mean SUS Score across stakeholder groups (Target: $> 80$, representing Grade A usability).
- Mean and standard deviation for PU, PEOU, DTT, and BIU constructs.
- Qualitative feedback categorization.

### 6. Raw Output Format
Saved to `data/experiments/exp06_user_study/`:
- `stakeholder_survey_responses_genuine.csv`: Unedited, anonymized responses with participant timestamps.
- `statistical_usability_analysis.json`: Mean, median, standard deviation, Cronbach's alpha reliability coefficient ($\alpha \ge 0.70$).

### 7. Current Readiness
- Web application interface is fully operational. Human survey administration protocol must be conducted before final dissertation reporting.

---

## 8. Summary Execution Roadmap

| Milestone | Target Activity | Output Artifact | Expected Readiness |
| :---: | :--- | :--- | :---: |
| **Phase 1** | Implementation Audit, Directory Scaffolding & Blank Templates | Audit report, Plan, Source Inventory, Blank Templates | **Complete (Current)** |
| **Phase 2** | Formalize 50-Passage Policy Corpus & 50-Case Candidate Dataset | `nlp_policy_corpus_50.json`, `eligibility_benchmark_50.json` | Next Priority |
| **Phase 3** | Execute EXP-01 (NLP Extraction), EXP-02 (Eligibility), EXP-04 (Latency) | Authentic JSON results in `data/experiments/` | Phase 3 |
| **Phase 4** | Execute EXP-05 (Real LLM Calls) & EXP-06 (Survey Administration) | `llm_raw_responses.json`, `survey_genuine.csv` | Phase 4 |

