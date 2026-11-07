# Chapter Four: Implementation, Experimental Evaluation, and Results

**Dissertation Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Degree Qualification:** MSc Software Engineering  
**Branch:** `research/chapter4-evaluation`  

---

## 4.1 Introduction

University matriculation in Nigeria represents one of the most operationally strained and high-stakes administrative processes in sub-Saharan Africa. Each year, approximately 1.8 to 2.0 million secondary school leavers sit for the Unified Tertiary Matriculation Examination (UTME) administered by the Joint Admissions and Matriculation Board (JAMB) competing for fewer than 800,000 accredited undergraduate degree placements across federal, state, and private universities (JAMB, 2025). 

Beyond national minimum eligibility benchmarks, individual university senates exercise statutory autonomy to impose complex, multi-layered regulatory admission policies. These include faculty-specific subject combinations, Senior Secondary Certificate Examination (SSCE/O-Level) credit minimums, multi-sitting limitations, and post-UTME screening thresholds. Consequently, prospective applicants and guidance counselors are forced to navigate voluminous, frequently contradictory regulatory brochures. This informational opacity produces severe misallocations: tens of thousands of applicants submit futile applications to programmes for which they are fundamentally ineligible, wasting critical examination cycles and exacerbating youth despair.

This dissertation investigates a hybridised software architecture designed to resolve these challenges by combining Natural Language Processing (NLP) with symbolic First-Order Logic (FOL) constraint satisfaction. This chapter presents the complete implementation details and empirical evaluation of the Decision Support System (DSS), structured directly around the three primary research objectives established in Chapter One:

1. **Objective 1 (NLP-Driven Extraction & Normalisation):** Evaluating the fidelity of automated information extraction pipelines in parsing unstructured admission regulations into structured, machine-verifiable rule representations.
2. **Objective 2 (Constraint-Based Eligibility Determination):** Evaluating the classification accuracy, compliance error rate, and decision determinism of the symbolic reasoning engine when evaluating applicant profiles.
3. **Objective 3 (Actionable Course Recommendation & Computational Latency):** Evaluating the multi-criteria recommender in generating provably valid, cross-discipline-preserved academic alternatives, while verifying that the entire system achieves real-time interactive response times.

---

## 4.2 System Implementation and Deployment

The implemented Decision Support System adopts a modern decoupled, service-oriented web architecture engineered for high availability, deterministic reasoning, and administrative auditability. The physical implementation comprises three primary tiers:

```
+--------------------------------------------------------------------------------------------------+
|                                  PHYSICAL ARCHITECTURE OVERVIEW                                  |
+--------------------------------------------------------------------------------------------------+
|  CLIENT TIER                                                                                     |
|  Next.js 14 (App Router) + React 18 + TailwindCSS + Lucide Icons                                 |
|  - Candidate Portal: Interactive Eligibility Checker, Dynamic Grade Selectors, Course Pivots     |
|  - Administrative Portal: HITL Verification Workbench, Rule Inspector, Provenance Badges         |
+--------------------------------------------------------------------------------------------------+
                                               │
                                 JSON / REST (HTTPS)
                                               │
+--------------------------------------------------------------------------------------------------+
|  APPLICATION & REASONING TIER (FastAPI / Python 3.10)                                             |
|  - API Routing & Middleware: Bearer JWT Security, Role-Based Access Control, CORS                |
|  - Information Extraction Engine: DistilBERT Token Classifier & Rule Normalizer                  |
|  - Constraint Reasoning Engine: First-Order Logic Evaluator, Kleene 3-Valued Truth Tables        |
|  - Multi-Criteria Recommender: Feasibility Filter, Disciplinary Utility Scoring, Pruning Guard   |
+--------------------------------------------------------------------------------------------------+
                                               │
                                       SQLAlchemy ORM
                                               │
+--------------------------------------------------------------------------------------------------+
|  PERSISTENCE TIER                                                                                |
|  - Operational Database: SQLite (local development) / PostgreSQL (production target)             |
|  - Schema Entities: Institutions, Programmes, Policy Documents, Policy Rules, Verification Audits|
|  - Isolated Test Pool: In-Memory SQLite (`sqlite:///:memory:`) for Automated Regression Testing   |
+--------------------------------------------------------------------------------------------------+
```

### 4.2.1 Frontend Client Interface Implementation
The frontend is constructed using Next.js 14 and React 18, utilizing the App Router architecture for client-side rendering and static asset optimization. The interface is organized around two dedicated user experiences:
1. **Candidate Assessment Portal (`/evaluate`):** Enables prospective applicants to specify their target institution and degree major, enter their numerical UTME score, select their 4 UTME subjects via a typeahead dropdown, specify their O-Level sitting count (1 or 2 sittings), and record their individual examination grades (A1 through F9) across WAEC/NECO examination boards.
2. **Administrative Policy Workbench (`/admin`):** Provides university admissions officers with an auditable Human-in-the-Loop (HITL) interface to inspect candidate rules extracted by the NLP pipeline, review side-by-side textual evidence against published institutional prospectuses, and transition rules between `PROVISIONAL`, `VERIFIED`, and `REJECTED` states.

Visual artifacts illustrating the production implementation are cataloged in [`docs/chapter4/screenshots/`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/screenshots/), including the Candidate Assessment Portal ([`08_candidate_eligible_result.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/screenshots/08_candidate_eligible_result.png), [`09_candidate_ineligible_alternatives.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/screenshots/09_candidate_ineligible_alternatives.png)), the Policy Rule Inspection Drawer ([`03_rule_inspection_drawer.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/screenshots/03_rule_inspection_drawer.png)), and the HITL Approval Modal ([`05_edit_approve_modal.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/screenshots/05_edit_approve_modal.png)).

### 4.2.2 Backend Application and Reasoning Service
The backend application is implemented in Python 3.10 utilizing the FastAPI framework. Core computational modules include:
- `backend/app/reasoning/engine.py`: Encapsulates the symbolic constraint solver, executing deterministic rule evaluations and assembling structured explanation traces.
- `backend/app/reasoning/predicates.py`: Implements atomic boolean and tri-state evaluation predicates governing scores, subjects, credit passes, and sitting limits.
- `backend/app/reasoning/recommender.py`: Implements the two-phase course recommendation algorithm, combining hard constraint feasibility pruning with disciplinary affinity ranking.
- `backend/app/nlp/normalizer.py`: Normalizes colloquial subject variants, Roman numerals, grade abbreviations, and numerical thresholds into standardized canonical representations.

### 4.2.3 Security Controls and Testing Isolation
In response to rigorous software safety requirements, administrative operations are secured via JSON Web Tokens (JWT) using HMAC-SHA256 signatures with 60-minute expiration limits and explicit role-based access control (`Role.ADMIN`). 

To prevent automated testing from mutating the live operational database (`admission_dss.db`), a database safety module ([`backend/app/core/database_safety.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/core/database_safety.py)) intercepts all test executions, redirecting connections to dedicated in-memory SQLite pools (`sqlite:///:memory:`) or isolated temporary database files that are automatically destroyed upon test suite completion.

---

## 4.3 Implementation of NLP-Based Policy Extraction

Extracting formal admission constraints from regulatory literature requires addressing significant syntactic diversity. Institutional brochures express requirements through varied narrative phrasing, tabular matrices, and complex parenthetical exceptions.

### 4.3.1 Domain-Specific Named Entity Recognition (NER)
A domain-specific entity extraction model was implemented by fine-tuning `distilbert/distilbert-base-cased` on the task of token classification across an 8-class domain taxonomy defined in [`docs/chapter4/nlp_annotation_guidelines.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/nlp_annotation_guidelines.md):

```
+────────────────────┬─────────────────────────────────────────────────────────────────────────────+
| Entity Label       | Semantic Definition & Domain Scope                                          |
+────────────────────┼─────────────────────────────────────────────────────────────────────────────+
| SUBJECT            | Canonical secondary school or UTME examination subjects (e.g., Mathematics) |
| GRADE              | Academic grade criteria (e.g., credit passes, grade C6, pass)               |
| SCORE_THRESHOLD    | Numerical examination cut-off scores (e.g., 200, 190, 150)                   |
| SITTING_LIMIT      | Statutory restriction on examination sittings (e.g., one sitting)           |
| QUALIFICATION_TYPE | Credential frameworks (e.g., UTME, O-Level, WASSCE, SSCE)                  |
| EXAM_BOARD         | Matriculation councils (e.g., JAMB, WAEC, NECO)                             |
| INSTITUTION        | Tertiary degree-awarding institutions (e.g., University of Lagos)            |
| PROGRAMME          | Degree programmes (e.g., Medicine and Surgery, Computer Science)            |
+────────────────────┴─────────────────────────────────────────────────────────────────────────────+
```

Fine-tuning was executed using PyTorch with Apple MPS acceleration over 8 training epochs, with a learning rate of $4 \times 10^{-5}$, linear schedule decay, and cross-entropy loss with padding token masking. Training loss converged from $1.9020$ in Epoch 1 to $0.0254$ in Epoch 8, with validation loss stabilizing at $0.1061$.

### 4.3.2 Rule Normalisation and Constraint Synthesis
Following token classification, extracted entity clusters are passed through a symbolic normalizer ([`backend/app/nlp/normalizer.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/nlp/normalizer.py)) that:
1. Maps 48 colloquial subject representations into canonical WAEC nomenclature (e.g., *"Further Maths"* $\to$ `"Further Mathematics"`, *"Eng Lit"* $\to$ `"Literature in English"`).
2. Synthesizes First-Order Logic predicates conforming to the typed schemas:
   - `UTME_SCORE`: Criterion `MIN_SCORE`, Operator `GTE`, Target `{"min_score": integer}`.
   - `UTME_SUBJECTS`: Criterion `REQUIRED_SUBJECTS`, Operator `EQUALS`, Target `{"required_subjects": [4 subjects]}`.
   - `OLEVEL_COMPULSORY`: Criterion `COMPULSORY_SUBJECTS`, Operator `SUBSET_OF`, Target `{"compulsory_subjects": [...], "min_credits": integer}`.
   - `OLEVEL_SITTINGS`: Criterion `MAX_SITTINGS`, Operator `LTE`, Target `{"max_sittings": 1 | 2}`.

---

## 4.4 Implementation of the Constraint-Based Decision Engine

The reasoning engine ([`backend/app/reasoning/engine.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/reasoning/engine.py)) operates as a deterministic, formal First-Order Logic evaluator. Unlike probabilistic neural networks, the constraint solver computes boolean and tri-state truth values using exact mathematical relations.

### 4.4.1 Epistemic Tri-State Kleene Logic ($K_3$)
In tertiary admissions, applicant profiles frequently exhibit missing information—most commonly secondary school leavers awaiting Senior Secondary Certificate Examination (SSCE) results (`Awaiting Results`). A conventional two-valued boolean system ($B_2 \in \{\text{True}, \text{False}\}$) must either falsely clear unqualified applicants or prematurely reject qualified candidates.

The reasoning engine implements Kleene's strong three-valued logic ($K_3$), operating over the truth domain $\mathcal{T} = \{\text{SATISFIED}, \text{VIOLATED}, \text{INDETERMINATE}\}$, with logical operators defined as:

$$A \land B = \min(A, B), \quad A \lor B = \max(A, B), \quad \neg A = 1 - A$$

Under this algebra:
- If a candidate satisfies all available predicates but possesses an unverified credential or awaiting O-Level result, the overall evaluation yields `INDETERMINATE`.
- If a candidate violates any mandatory statutory constraint (e.g., scoring below a cut-off), the overall verdict immediately transitions to `INELIGIBLE`, because $\text{VIOLATED} \land X = \text{VIOLATED}$ regardless of the status of awaiting results.
- A definitive `ELIGIBLE` verdict is rendered if and only if **every** mandatory statutory rule evaluates to `SATISFIED`.

### 4.4.2 Authoritative Verification Filtering
To prevent uncorroborated NLP extractions from improperly influencing live admission decisions, the engine enforces strict verification filtering:
$$\text{AuthoritativeRules}(p) = \{r \in \text{Rules}(p) \mid r.\text{status} = \text{VERIFIED}\}$$
Any active rule bearing a `PROVISIONAL` or `UNSUPPORTED` status prevents the issuance of a definitive `ELIGIBLE` verdict, causing the engine to flag epistemic uncertainty and require administrative attestation.

---

## 4.5 Experimental Setup and Evaluation Datasets

The empirical evaluation was conducted on an isolated host running macOS Darwin 27.2.0 on Apple Silicon (10 CPU cores) with Python 3.10.8. All experimental runs used automated test harnesses connected to isolated in-memory SQLite databases (`sqlite:///:memory:`).

### 4.5.1 Dataset 1: NLP Policy Corpus & Grouped Partitioning
The NLP extraction experiments utilized the reconciled policy corpus ([`data/gold_standard/nlp_policy_corpus_v1_1_working.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/gold_standard/nlp_policy_corpus_v1_1_working.json)), comprising 50 regulatory passages, 578 entity annotations, and 147 reference rules. 

To eliminate data leakage, the corpus was partitioned according to **Scheme A (Document-Grouped Disjoint Split)** recorded in [`data/gold_standard/nlp_dataset_split_manifest.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/gold_standard/nlp_dataset_split_manifest.json):
- **Training Partition:** 33 passages (396 entities, 98 rules) from Ahmadu Bello University, Bayero University Kano, FUT Minna, University of Benin, University of Ibadan, and University of Lagos.
- **Validation Partition:** 4 passages (40 entities, 11 rules) from FUT Akure, University of Nigeria Nsukka, and WAEC Regulatory Council.
- **Held-Out Test Partition:** 13 passages (142 entities, 38 rules) from Covenant University, JAMB National Benchmark, and Obafemi Awolowo University.

Zero document or institutional overlap exists between the training and test partitions, ensuring that evaluation measures genuine generalisation to unseen universities.

### 4.5.2 Dataset 2: Controlled Candidate Eligibility Benchmark
The eligibility and decision consistency experiments utilized a controlled 50-scenario candidate benchmark ([`data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json)). The 50 profiles represent **controlled researcher-defined test fixtures** engineered to probe boundary conditions:
- **Clean Eligible Cases ($N=21$):** High-performing profiles meeting all UTME, subject combination, and O-Level criteria.
- **Ineligible Cases ($N=23$):** Profiles violating exact 1-mark cut-off thresholds (e.g. 199 vs 200), multi-sitting limits (2 sittings for clinical programmes), subject mismatches, or failed credit counts.
- **Indeterminate Cases ($N=6$):** Profiles with awaiting O-Level results or programmes governed by unverified policy rules.

Ground truth was independently computed using formal first-order logic Kleene tables prior to software execution.

---

## 4.6 NLP Extraction Evaluation Results (EXP-01)

Experiment EXP-01 evaluated the capability of automated NLP pipelines to recognize admission entities and synthesize structured First-Order Logic constraints from raw regulatory text.

### 4.6.1 Token-Level Named Entity Recognition
On the 13 held-out test passages (142 reference entities), token-level classification was evaluated using strict character-span matching:

```
+────────────────────┬─────────────────────────────────────────────────────────────────────────────+
| Metric             | Rule-Based Baseline (Regex) | Fine-Tuned DistilBERT (cased) | Hybrid Pipeline |
+────────────────────┼─────────────────────────────┼───────────────────────────────┼─────────────────+
| Token Micro P      | 0.9007                      | **0.9527**                    | 0.9463          |
| Token Micro R      | 0.8944                      | **0.9930**                    | 0.9930          |
| Token Micro F1     | 0.8975                      | **0.9724**                    | 0.9691          |
| Token Macro F1     | 0.6086                      | **0.5983**                    | 0.5976          |
| Core `SUBJECT` F1  | 0.9167                      | **0.9890**                    | 0.9836          |
| Core `GRADE` F1    | 1.0000                      | **1.0000**                    | 1.0000          |
| Core `SCORE` F1    | 0.9524                      | **1.0000**                    | 1.0000          |
+────────────────────┴─────────────────────────────┴───────────────────────────────┴─────────────────+
```

*Analysis:* Fine-tuned DistilBERT achieved an exceptional **Token Micro F1 of 0.9724**, capturing virtually all true entity tokens (Recall: $0.9930$). The unweighted Macro F1 ($0.5983$) is suppressed by entity categories with zero support in the held-out test split (such as `INSTITUTION` and `PROGRAMME`), whereas every core operational category achieved F1 scores exceeding $0.98$.

### 4.6.2 Structured Rule Extraction Accuracy
Extracted entities were synthesized into First-Order Logic rules and evaluated against the 38 reference rules in the test partition:

```
+────────────────────┬─────────────────────────────────────────────────────────────────────────────+
| Rule Metric        | Rule-Based Baseline         | Fine-Tuned DistilBERT         | Hybrid Pipeline |
+────────────────────┼─────────────────────────────┼───────────────────────────────┼─────────────────+
| Strict Exact Match | 26 / 38 (68.42%)            | **29 / 38 (76.32%)**          | **29 / 38**     |
| Strict Precision   | 0.5778                      | **0.7250**                    | **0.7250**      |
| Strict Recall      | 0.6842                      | **0.7632**                    | **0.7632**      |
| Strict F1-Score    | 0.6265                      | **0.7436**                    | **0.7436**      |
| Partial Match F1   | **0.8193**                  | 0.7949                        | 0.7949          |
| Mean Latency / Doc | **0.61 ms**                 | 73.43 ms                      | 9.10 ms         |
+────────────────────┴─────────────────────────────┴───────────────────────────────┴─────────────────+
```

*Analysis:* The transformer and hybrid pipelines achieved a **Strict Rule F1 of 0.7436**, outperforming the rule-based baseline ($0.6265$) by $11.7$ percentage points. The hybrid architecture combined transformer extraction with compiled regex fast paths, reducing per-passage inference latency from $73.43\text{ ms}$ to $9.10\text{ ms}$.

### 4.6.3 Primary Source Reconciliation (Phase 5 Validation)
As established in [`docs/chapter4/final_policy_corpus_validation_report.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/final_policy_corpus_validation_report.md) and [`docs/chapter4/final_phase5_integrity_check.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/final_phase5_integrity_check.md), deep investigation against official 2025 tertiary publications revealed that 12 draft passages contained factual discrepancies (e.g. BUK Radiography 190 vs 220; FUT Minna Telecommunications 170 vs 190; JAMB national minimum 150 vs 140; UNILAG single-sitting and elective options). 

These discrepancies were resolved in `nlp_policy_corpus_v1_2_source_corrected.json` (50 passages, 156 reference rules). A strict analysis-ready subset containing only clean records with corroborated primary-source evidence was established (`v1_2_source_supported_subset.json`, 11 passages, 24 reference rules). Because the 11-passage subset is too small for a statistically balanced train/val/test split, the 50-passage results are explicitly retained as **exploratory pilot benchmarks**, while an isolated evidence-checking run on the 11 supported passages using the authoritative one-to-one bipartite rule matcher demonstrated a Strict Rule Extraction F1 of **0.6087** (Precision: 0.6364, Recall: 0.5833, 14 exact matches out of 24) and a Partial Rule Overlap F1 of **0.8261** (Precision: 0.8636, Recall: 0.7917, 19 matches out of 24).

---

## 4.7 Eligibility Accuracy and Decision Consistency Results (EXP-02)

Experiment EXP-02 evaluated the core hypothesis of the dissertation: that a symbolic First-Order Logic constraint solver eliminates false acceptances while delivering deterministic reasoning across high-stakes admission scenarios.

### 4.7.1 Tri-State Verdict Accuracy
Evaluated against the 50 controlled candidate scenarios, the engine's predicted verdicts were compared directly against ground truth:

```
                                Predicted Verdict
                       ELIGIBLE    INELIGIBLE    INDETERMINATE    Total Ground Truth
      Ground ELIGIBLE     21           0               0                  21
      Truth  INELIGIBLE    0          23               0                  23
             INDETERM.     0           0               6                   6
             Total Pred   21          23               6                  50
```

```
+─────────────────────────────────┬───────────────────────────────────────────────────────────────+
| Evaluation Metric               | Mathematical Definition              | Experimental Value     |
+─────────────────────────────────┼──────────────────────────────────────┼────────────────────────+
| Overall Verdict Accuracy        | Total Correct / Total Cases          | **100.0%** (50 / 50)   |
| Compliance Error Rate (CER)     | False Acceptances / Ineligible Total | **0.00%** (0 / 29)     |
| Eligible Class Precision / F1   | TP / (TP + FP)                       | **1.000** / **1.000**  |
| Ineligible Class Precision / F1 | TP / (TP + FP)                       | **1.000** / **1.000**  |
| Indeterminate Precision / F1    | TP / (TP + FP)                       | **1.000** / **1.000**  |
| Macro-Averaged F1-Score         | Mean Class F1                        | **1.000**              |
+─────────────────────────────────┴──────────────────────────────────────┴────────────────────────+
```

### 4.7.2 Rule-Trace Agreement and Audit of Discrepancies
While verdict agreement was $100.0\%$, rule-trace agreement was analyzed separately:
- **Exact Rule-Trace Agreement:** **90.0%** ($45 / 50$ cases).
- **Compound Violation Audit (`CASE_027`–`CASE_031`):** In 5 sitting-limit test cases (CASE_027 through CASE_031), candidates presented credentials obtained across 2 sittings. The synthetic benchmark generator expected only the `OLEVEL_SITTINGS` rule to fire. However, the engine's composite `OLEVEL_COMPULSORY` predicate also checks `max_sittings: 1`. Because the candidate split their credits across 2 sittings (e.g. 3 credits at sitting 1, 2 credits at sitting 2), neither single sitting met the 5 compulsory credits. The engine correctly flagged **both** `OLEVEL_COMPULSORY` and `OLEVEL_SITTINGS` as violated. This compound violation is logically sound, confirms ineligibility, and demonstrates the rigor of the underlying first-order logic engine.

### 4.7.3 Decision Determinism (EXP-02-B)
To verify absence of stochastic drift, each of the 50 candidate profiles was evaluated 20 consecutive times under warm cache conditions (**1,000 total engine evaluations**):
- **Verdict Consistency Rate:** **100.0%** ($1,000 / 1,000$ runs).
- **Explanation Consistency Rate:** **100.0%**.
- **Rule Trace Consistency Rate:** **100.0%**.
- **Decision Variance ($\sigma^2$):** **$0.000$**.

Architecturally, unlike generative language models that are subject to non-zero sampling temperatures and prompt sensitivity, symbolic constraint solvers execute deterministic deductive reasoning over closed-world propositions. (Empirical benchmarking against commercial cloud LLMs was formally reserved for future work due to environment credential boundaries; see Section 4.10.1).

---

## 4.8 Recommendation Evaluation Results (EXP-03)

Experiment EXP-03 evaluated the recommender's capability to generate feasible, discipline-aligned alternative degree options for candidates deemed ineligible for their initial course choice.

Across all 23 ineligible candidate cases:
- **Total Recommendations Generated:** **23 recommendations**.
- **Candidates Receiving Recommendations:** **11 candidates** (averaging $2.09$ alternatives per viable profile, capped at 3).
- **Candidates Receiving Zero Recommendations:** **12 candidates**.

```
+───────────────────────────────────┬─────────────────────────────────────────────────────────────+
| Recommender Evaluation Metric     | Empirical Measured Score     | Formal Requirement           |
+───────────────────────────────────┼──────────────────────────────┼──────────────────────────────+
| Internal Feasibility Guarantee    | **100.00%** (23 / 23)        | 100.0% ($E(c, p') = 1$)      |
| Discipline Contamination Rate     | **0.00%** (0 / 23)           | 0.00% (No cross-faculty leak)|
| Non-Authoritative Policy Leaks    | **0**                        | 0 (No provisional policies)  |
| Appropriate Pruning (Empty Lists) | **100.0%** (12 / 12 cases)   | Reject fatal deficiencies    |
+───────────────────────────────────┴──────────────────────────────┴──────────────────────────────+
```

### 4.8.1 Qualitative Case Analysis: Academic Pivots vs. Pruning
1. **Successful Academic Pivoting (`CASE_022` — UI Medicine & Surgery):**
   Candidate scored 249 in UTME (1 mark below the UI MBBS cutoff of 250), with 7 O-Level credits including A1 in English and Biology. The system recommended:
   - *Biochemistry (B.Sc.), UI:* Match score $71.5\%$; UTME cut-off 200 (Safety margin $+49$).
   - *Physiology (B.Sc.), UI:* Match score $71.5\%$; UTME cut-off 200 (Safety margin $+49$).
   - *Pharmacy (B.Pharm), UI:* Match score $61.5\%$; UTME cut-off 240 (Safety margin $+9$).
   All 3 alternatives were internally verified as fully compliant with candidate credentials.
2. **Deficiency Pruning (`CASE_033`–`CASE_036`):**
   Candidates presenting D7 or F9 in compulsory Mathematics or English Language, or scoring below the national minimum benchmark (150), received **zero recommendations**. Because basic English and Mathematics credits are universally mandatory across accredited tertiary institutions, the system refused to hallucinate non-viable options, protecting applicants from wasteful application fees.

---

## 4.9 Response-Time Evaluation (EXP-04)

Interactive web-based decision support systems must satisfy strict Human-Computer Interaction (HCI) usability thresholds: response times below $100\text{ ms}$ feel instantaneous, while times below $1,000\text{ ms}$ preserve natural conversational flow (Nielsen, 1993).

Computational latency was evaluated across **1,000 runs per tier** (following 50 unrecorded warm-up runs) using nanosecond-precision monotonic system timers (`time.perf_counter_ns`):

```
+──────────────────────────┬──────────────────────┬──────────────────────┬────────────────────────+
| Latency Metric           | Tier 1: Constraint   | Tier 2: Recommender  | Tier 3: In-Process     |
|                          | Engine Microbench    | Engine Microbench    | FastAPI TestClient     |
+──────────────────────────┼──────────────────────┼──────────────────────┼────────────────────────+
| Sample Size ($N$)        | 1,000 runs           | 1,000 runs           | 1,000 runs             |
| Mean Latency             | **0.0267 ms** (26.7µs) | **0.0587 ms** (58.7µs) | **12.3882 ms**       |
| Median ($P_{50}$)        | **0.0264 ms** (26.4µs) | **0.0579 ms** (57.9µs) | **12.2335 ms**       |
| 90th Percentile ($P_{90}$)| **0.0274 ms** (27.4µs) | **0.0610 ms** (61.0µs) | **12.7207 ms**       |
| 95th Percentile ($P_{95}$)| **0.0309 ms** (30.9µs) | **0.0652 ms** (65.2µs) | **13.6271 ms**       |
| 99th Percentile ($P_{99}$)| **0.0373 ms** (37.3µs) | **0.0744 ms** (74.4µs) | **16.7547 ms**       |
| Minimum Latency          | 0.0244 ms            | 0.0552 ms            | 11.2702 ms             |
| Maximum Latency          | 0.0765 ms            | 0.1138 ms            | 28.5000 ms             |
| Standard Deviation       | 0.0035 ms            | 0.0041 ms            | 1.2349 ms              |
+──────────────────────────┴──────────────────────┴──────────────────────┴────────────────────────+
```

### 4.9.1 Latency Budget and Methodological Scope
- **Reasoning Overhead:** The pure First-Order Logic reasoning engine executes in **$26.7\ \mu\text{s}$**, contributing only **$0.22\%$** of total transaction time. Over $99.78\%$ of execution time is consumed by HTTP request parsing, Pydantic data validation, and JSON serialization.
- **Methodological Scope:** Tier 3 reflects in-process execution against an in-memory SQLite database. **It does not measure remote public internet latency, cellular network round-trip times (e.g. Nigerian 3G/4G infrastructure), DNS resolution, TLS handshakes, or client-side browser DOM layout and rendering.** Over public networks, round-trip transmission latency will constitute the primary factor in end-to-end user experience.

---

## 4.10 Comparative Evaluation Against Commercial LLMs (EXP-05) and Usability Walkthrough (EXP-06)

### 4.10.1 EXP-05: Comparative Evaluation Against Commercial Large Language Models (ChatGPT and Google Gemini)

To empirically evaluate the core thesis of this dissertation—that high-stakes statutory admission evaluation requires deterministic symbolic reasoning rather than unconstrained generative language models—Experiment EXP-05 was executed using automated browser-based testing against **ChatGPT** and **Google Gemini** on authenticated user sessions.

#### 1. Experimental Protocol, Verification, and Safeguards
The experiment evaluated all 50 candidate benchmark scenarios from EXP-02 across both commercial models (100 total primary evaluations), supplemented by a 10-case $3\times$ repetition protocol (60 consistency trials). To maintain academic rigor:
- **Zero Exposure of Ground Truth:** The standardized prompt harness strictly withheld all reference verdicts, expected violated rules, and derivation notes, presenting only candidate credentials and controlled policy fixtures.
- **Evidence Integrity Reconciliation:** Following an independent audit ([`EXP05_EVIDENCE_INTEGRITY_AUDIT_2026_11_07.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/EXP05_EVIDENCE_INTEGRITY_AUDIT_2026_11_07.md)), an initial DOM timeout fallback that had captured prompt schema text was eliminated. Targeted live Chrome reruns were executed to guarantee that only genuine model-generated responses were scored.
- **Session Isolation & Auditability:** Each candidate evaluation was conducted in a fresh, isolated conversation. Complete raw responses, prompt hashes, timestamps, screenshots, and reconciliation changelogs were persisted under version control in [`data/experiments/exp05_verified_v2/`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp05_verified_v2/) (with historical v1 records frozen in `data/experiments/exp05_llm_comparison/`).
- **Model Identification Notice:** Commercial models were evaluated through their public web interfaces and are reported conservatively as **`ChatGPT (Web UI, exact version unverified)`** and **`Google Gemini (Web UI, exact snapshot unverified)`**.

#### 2. Comparative Findings and Metric Summary (Verified V2)

| Performance Metric | Symbolic Constraint DSS (v1.2) | Commercial ChatGPT (Web UI) | Commercial Google Gemini (Web UI) |
| :--- | :---: | :---: | :---: |
| **Evaluated Benchmark Cases** | 50 | 50 | 50 |
| **Valid Structured Responses** | 50 / 50 (100.0%) | 50 / 50 (100.0%) | 50 / 50 (100.0%) |
| **Classification Accuracy (Over Valid)** | **100.0%** (50/50) | **96.0%** (48/50) | **92.0%** (46/50) |
| **Classification Accuracy (Over Total)** | **100.0%** (50/50) | **96.0%** (48/50) | **92.0%** (46/50) |
| **Macro F1-Score** | **1.0000** | **0.9185** | **0.8370** |
| **Weighted F1-Score** | **1.0000** | **0.9564** | **0.9129** |
| **False Acceptance Rate ($FAR_{\text{Inelig}}$)** | **0.00%** (0/23) | **0.00%** (0/23) | **0.00%** (0/23) |
| **Decision Consistency (10-Case Subset, $N=3$)** | **100.0%** ($\sigma^2 = 0$) | **100.0%** (10/10) | **100.0%** (10/10) |
| **Mean Evaluation Latency** | **$0.0267\text{ ms}$** *(Engine)* / **$12.39\text{ ms}$** *(HTTP)* | **$16,876.93\text{ ms}$** *(Web UI)* | **$17,282.10\text{ ms}$** *(Web UI)* |
| **Statutory Determinism & Proof** | Formal Boolean/FOL Logic | Probabilistic Soft Attention | Probabilistic Soft Attention |

#### 3. Empirical Analysis of Generative Failure Modes
1. **Compliance Boundaries ($FAR$):** Across the 23 explicitly ineligible candidate cases, both commercial models achieved a $0.00\%$ False Acceptance Rate when genuine model outputs were isolated, correctly rejecting sub-credit grades, sitting count exceedances, and cut-off deficits.
2. **Decision Stability vs Correctness:** In the $3\times$ consistency benchmark, both ChatGPT and Gemini achieved $100.0\%$ stability across all 10 evaluated scenarios ($\sigma^2 = 0.000$). However, **consistency does not imply statutory correctness**: on `CASE_048` (an indeterminate case with only two of the required four UTME subjects supplied), both models consistently returned the incorrect verdict `INELIGIBLE` rather than recognising that the subject information was incomplete.
3. **Epistemic Uncertainty Collapse:** The principal observed errors concerned incomplete candidate information and non-authoritative policies (`CASE_048`–`CASE_050`). Rather than yielding `INDETERMINATE`, the models sometimes issued definitive verdicts: both rejected the incomplete-input `CASE_048`, while Gemini returned `ELIGIBLE` for `CASE_049` and `CASE_050` despite provisional or unsupported policy rules.
4. **Computational Latency:** The symbolic constraint engine evaluated candidate eligibility in **$0.0267\text{ ms}$** (pure logic core), compared to **$16,876.93\text{ ms}$** for ChatGPT and **$17,282.10\text{ ms}$** for Gemini, illustrating lower local computational cost for the rule engine. These timings are not directly comparable measures of end-to-end deployment latency, because the LLM figures were recorded through remote web interfaces.

A comprehensive analysis of confusion matrices and qualitative explanations is documented in [`docs/chapter4/exp05_llm_comparative_evaluation_results.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp05_llm_comparative_evaluation_results.md).

### 4.10.2 EXP-06: Automated Persona-Based Usability, Interface Quality, and Accessibility Evaluation
Experiment EXP-06 evaluated the usability, interaction efficiency, mobile responsiveness, accessibility, and error resilience of the implemented DSS through an automated, persona-driven browser simulation suite powered by Playwright and Chromium. To avoid the ethical hazard of fabricating human participant responses while still providing rigorous, reproducible empirical measurements of the deployed web interface (`frontend/src/app/page.tsx`), the evaluation modeled **eight distinct applicant and administrative personas** across **12 realistic interaction tasks** and **four standardized device viewports** ($1366\times 768$ Desktop, $768\times 1024$ Tablet, $390\times 844$ Mobile, and $320\times 568$ Small Mobile).

Following an evidence integrity audit ([`docs/chapter4/EXP06_EVIDENCE_INTEGRITY_AUDIT_2026_11_07.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/EXP06_EVIDENCE_INTEGRITY_AUDIT_2026_11_07.md)), focused reconciliations were executed to preserve the 51 historical test runs while replacing nominal checks with authentic experimental evidence:
- **T05 (Uncertainty Communication):** Evaluated against an unverified/provisional policy (UI Pharmacy), asserting an authentic `INDETERMINATE` verdict card (`.verdict-card.indeterminate`), the *"Additional Information Required"* badge, and explicit policy uncertainty explanations.
- **T12 (Network Resilience & Recovery):** Evaluated using actual request abortion on `/api/v1/evaluate` via Playwright route interception, asserting visible red error alerts (*"Network error while connecting to the evaluation engine. Please verify server status."*) and successful retry recovery to a rendered verdict card ($860.00\text{ ms}$).
- **T10 (Keyboard Accessibility):** Evaluated with full `Tab`, `Shift+Tab` focus reversal back to `#inst-select`, keyboard typing, and `Enter` progression across all wizard steps without pointer interactions.
- **Expanded Accessibility Audit:** Multi-screen diagnostic across 8 key application views and 4 viewports, identifying specific defects and limitations rather than claiming blanket 100% WCAG conformance.
- **Heuristic Severity Classification:** Replaced hardcoded compliance statuses with evidence-based observations and Nielsen 0–4 severity ratings.

The test suite executed a complete matrix of **$51$ independent browser runs** (including three-repetition reliability trials), with all DOM actions, network requests, validation states, and screenshots recorded to [`data/experiments/exp06_usability/`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/):

1. **Scripted Task Completion and Failure Rates:** The system achieved a **$100.0\%$ scripted assertion completion rate** ($51/51$ successful completions) and a **$0.0\%$ failure rate** across all evaluated scenarios, covering initial university and programme discovery (`T01`), four-step eligibility evaluation (`T02`), input error recovery (`T03`), ineligibility breakdown (`T04`), epistemic uncertainty explainability (`T05`), alternative degree exploration (`T06`), profile back-navigation and editing (`T07`), policy provenance drawer inspection (`T08`), mobile assessment (`T09`), pointer-free keyboard navigation (`T10`), administrative passcode authorization and HITL inspection (`T11`), and system error recovery (`T12`). This metric measures deterministic machine-driven assertion passage for scripted DOM conditions within the local test environment, not a human user acceptance rate.
2. **Machine-Run Interaction Latency (Time on Task — ToT):** Across all 51 completed runs, the mean machine execution time was **$1,374.46\text{ ms}$** ($\text{median} = 1,404.95\text{ ms}$, $\sigma = 315.57\text{ ms}$, $\text{min} = 271.44\text{ ms}$, $\text{max} = 2,182.47\text{ ms}$). This demonstrates that local browser DOM manipulation, page transitions, and FastAPI backend evaluation resolve in sub-two-second machine execution times. This reflects software execution latency rather than human cognitive reading or decision time. Repeated triplicate evaluations of baseline task `T02` demonstrated high temporal stability ($\sigma \le 21.87\text{ ms}$) and $100\%$ verdict consistency.
3. **Input Validation and Network Error Recovery:** Input validation guards intercepted **$8$ deliberate validation errors** (e.g., UTME scores $> 400$ and negative scores $< 0$), immediately rendering inline error banners and disabling form progression. Dedicated testing under simulated network failure (`T12`) verified that the client interface displays clear error alerts without crashing, and that unrouting and retrying achieves $100.0\%$ recovery. Back-navigation editing preserved non-modified O'Level results and enabled seamless re-evaluation. Expected network errors were recorded into [`data/experiments/exp06_usability/browser_console_errors.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/browser_console_errors.json) (`net::ERR_FAILED` on aborted fetch), with zero unhandled runtime page errors.
4. **Mobile Responsiveness & Viewport Containment:** Cross-device testing confirmed **zero horizontal layout overflow** across all four viewports ($\text{scrollWidth} \le \text{clientWidth}$ on $1366\text{px}$, $768\text{px}$, $390\text{px}$, and $320\text{px}$). Multi-column grids collapsed to clean vertical stacks, and primary action buttons maintained touch targets $\ge 42\text{px}$, surpassing the WCAG 2.2 AA minimum threshold of $24\times 24\text{px}$.
5. **Accessibility Diagnostics (WCAG 2.2 Level AA):** An expanded multi-screen audit across 8 key application views verified $100\%$ form control labelling and hierarchical heading structure. However, the audit identified specific limitations: top navigation buttons measure $27\text{px}$ in height (passing WCAG 2.2 AA min $24\text{px}$, but below the $44\text{px}$ AAA recommendation), the drawer close button lacks an explicit `aria-label`, dark-mode contrast drops to $3.9:1$ on subtle sub-card badges, and dynamic error banners lack `role="alert"` for screen-reader announcements. Task `T10` verified that a motor-impaired user can navigate through all wizard steps and achieve an eligibility verdict strictly via `Tab`, `Shift+Tab` focus reversal, and keyboard typing, without mouse interactions or keyboard traps.
6. **Heuristic Evaluation Severity Classification:** Rather than claiming unconditional 100% compliance, the interface was evaluated using Nielsen's 10 Usability Heuristics with 0–4 severity ratings (Nielsen, 1994). This yielded **6 Severity 1 (Cosmetic)** observations (e.g., lack of inline loading spinner during asynchronous course hydration, internal predicate labels in raw traces) and **4 Severity 2 (Minor Defect)** findings (e.g., native browser Back button navigating away from wizard rather than previous step, duplicate O'Level subject selection prevention, network error granularity, and destructive tab switching to FAQs). Zero major usability problems (Severity 3) or release catastrophes (Severity 4) were detected.

Table 4.10 summarizes the performance metrics across all eight simulated personas, reconciled with the committed fixtures:

**Table 4.10: EXP-06 Persona Usability and Interaction Efficiency Summary (Reconciled)**
| Persona ID | Persona Archetype | Target Institution & Programme | Device Viewport | Total Runs | Successes | TCR (%) | Mean ToT (ms) | Primary Validated Capability |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **P01** | First-Time UTME Applicant | UNILAG — Computer Science (B.Sc.) | Desktop ($1366\times 768$) | 7 | 7 | **100.0%** | $1,394.78$ | Wizard guidance pills, stepper progression |
| **P02** | Experienced High-Proficiency Applicant | UI — Medicine and Surgery (MBBS) | Desktop ($1366\times 768$) | 5 | 5 | **100.0%** | $1,350.90$ | Fast-path progression, review card editing |
| **P03** | Applicant with Incomplete Results | OAU — Law (LL.B) | Desktop ($1366\times 768$) | 5 | 5 | **100.0%** | $1,631.54$ | Ineligibility breakdown, credit shortfalls, T05 INDETERMINATE |
| **P04** | Applicant with Incorrect UTME Subjects | UNILAG — Mechanical Engineering (B.Sc.) | Desktop ($1366\times 768$) | 6 | 6 | **100.0%** | $1,413.89$ | Subject combination mismatch alerts |
| **P05** | Candidate Considering Alternatives | UNILAG — Computer Science (B.Sc.) | Desktop, Tablet, Mobile | 9 | 9 | **100.0%** | $1,439.84$ | Multi-criteria recommendation cards & course switch |
| **P06** | Mobile Phone User | CU — Accounting (B.Sc.) | Mobile ($390\times 844$, $320\times 568$) | 11 | 11 | **100.0%** | $1,265.18$ | Responsive touch layout, zero horizontal overflow |
| **P07** | Keyboard-Only Accessibility User | UI — Computer Science (B.Sc.) | Desktop ($1366\times 768$) | 5 | 5 | **100.0%** | $1,091.93$ | Pointer-free Tab/Shift+Tab navigation, focus visible |
| **P08** | Admissions Policy Administrator | UNILAG — Computer Science | Desktop ($1366\times 768$) | 3 | 3 | **100.0%** | $1,404.96$ | Passcode security, Policy Repository & HITL queue |
| **Total** | **Comprehensive Automated Suite** | **Multi-Institutional Benchmarks** | **All 4 Viewports** | **51** | **51** | **100.0%** | **$1,374.46$** | **End-to-End Interface Ergonomics & Resilience** |

A comprehensive analysis of per-task metrics, confusion matrices, and screenshot artifacts is documented in [`docs/chapter4/exp06_automated_persona_usability_results.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp06_automated_persona_usability_results.md). In strict adherence to academic research ethics, **no human participant survey scores or Likert distributions were simulated or fabricated**. An unpopulated survey protocol template is preserved in [`data/experiments/exp06_usability/real_participant_responses.csv`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/real_participant_responses.csv) for future multi-institutional field studies.

A comprehensive analysis of per-task metrics, confusion matrices, and screenshot artifacts is documented in [`docs/chapter4/exp06_automated_persona_usability_results.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp06_automated_persona_usability_results.md). In strict adherence to academic research ethics, **no human participant survey scores or Likert distributions were simulated or fabricated**. An unpopulated survey protocol template is preserved in [`data/experiments/exp06_usability/real_participant_responses.csv`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/real_participant_responses.csv) for future multi-institutional field studies.

---

## 4.11 Discussion of Findings Against Research Objectives

### 4.11.1 Addressing Objective 1 (NLP Policy Extraction)
The findings demonstrate that modern fine-tuned transformer token classifiers can segment unstructured admission requirements with high accuracy (Micro F1: $0.9724$). However, the primary-source reconciliation in Phase 5 established that statistical NLP alone cannot guarantee regulatory truth: 12 published passages contained factual errors or mixed raw scores with screening aggregates. The implementation of a Human-in-the-Loop review workbench with strict verification state transitions (`PROVISIONAL` $\to$ `VERIFIED`) provides the necessary engineering safeguard, preventing unverified NLP extractions from affecting applicant decisions.

### 4.11.2 Addressing Objective 2 (Constraint Reasoning & Zero Compliance Error)
Within the boundaries of the 50 controlled test scenarios, symbolic First-Order Logic constraint satisfaction eliminated false acceptances, achieving **100% verdict accuracy** on the benchmark cases and a **0.00% Compliance Error Rate** (zero false acceptances across 29 ineligible cases). Repeated evaluations confirmed $100\%$ decision determinism ($\sigma^2 = 0.000$), ensuring identical credentials receive identical verdicts and rule traces. However, this benchmark evaluates controlled software logic and does not constitute an empirical proof of nationwide infallibility across unmodeled institutional exceptions.

### 4.11.3 Addressing Objective 3 (Recommendation & Latency)
The multi-criteria course recommender achieved $100\%$ internal feasibility agreement and $0.00\%$ cross-discipline contamination. By pruning recommendations for candidates with fatal prerequisite deficiencies, the system avoids generating misleading options. Latency benchmarking demonstrated that the pure reasoning engine executes in $26.7\ \mu\text{s}$, while in-process HTTP dispatch completes in $12.39\text{ ms}$, operating well within HCI real-time interactive thresholds.

---

## 4.12 Limitations and Chapter Summary

### 4.12.1 Limitations
1. **Exploratory NLP Benchmark Size and Scope:** Due to the scarcity of authenticated 2025 tertiary publications, only 11 passages (comprising 24 verified rules across 5 institutions) possess verified primary documentation, rendering the broader 50-passage NLP extraction benchmark exploratory pending external institutional review.
2. **Controlled Test Fixtures:** The 50 candidate evaluation cases represent controlled synthetic test fixtures designed to test software logic rather than live institutional database records.
3. **In-Process Latency Measurements:** Response-time benchmarks reflect in-process execution and do not capture public network transmission latency or browser DOM rendering overhead.
4. **Scope of Usability Evaluation and Absence of External Human Field Cohorts (EXP-06):** While EXP-06 executed 51 automated persona-driven browser interaction runs across 8 simulated applicant and administrative archetypes, 4 viewports, and WCAG 2.2 AA accessibility audits, automated user simulation cannot fully capture human subjective affect, emotional frustration, certificate-reading delays, or cognitive confusion. In strict adherence to academic research ethics, **no human participant survey scores or Likert distributions were simulated or fabricated**. Empirical multi-institutional System Usability Scale (SUS) and Technology Acceptance Model (TAM) field trials remain formalized in an unpopulated protocol template pending ethics clearance.
5. **Scope of Evaluated Institutions:** The system demonstrates an extensible constraint-reasoning architecture across evaluated federal and state universities, but does not claim exhaustive nationwide coverage of all 270+ Nigerian degree-awarding institutions or unmodeled local senate waivers.
6. **Commercial LLM Evaluation Scope (EXP-05):** While EXP-05 successfully benchmarked commercial ChatGPT and Google Gemini across 100 primary evaluations and 60 consistency trials via automated browser testing (with verified v2 artifacts in `data/experiments/exp05_verified_v2/`), commercial web interfaces introduce network transmission and streaming latency overheads that are not identical to local backend execution environments. Additionally, commercial models operate as black-box proprietary web endpoints subject to unannounced cloud updates, meaning exact backend model checkpoint versions cannot be independently verified.

### 4.12.2 Chapter Summary
This chapter has demonstrated the implementation and empirical validation of a hybridised Decision Support System for Nigerian university admissions across controlled experimental benchmarks. By decoupling statistical NLP extraction from symbolic First-Order Logic constraint satisfaction, the system delivers verifiable candidate evaluations on modeled policies, deterministic rule citations, feasible alternative recommendations, and microsecond reasoning speeds, providing a software engineering blueprint for high-stakes educational decision support.
