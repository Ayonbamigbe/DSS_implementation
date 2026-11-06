# Implementation Audit: Hybrid Neuro-Symbolic University Admission Decision Support System

**Author**: Senior NLP Research Engineer & Software Evaluation Specialist  
**Project**: Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Branch**: `research/chapter4-evaluation`  
**Base Commit**: `f792a39`  
**Date**: November 2026  
**Status**: Formal Audit Complete — Phase 1 Experimental Foundation  

---

## 1. Executive Summary & Audit Context

This audit evaluates the codebase of the MSc Software Engineering dissertation project titled **"Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission"** (`DSS_implementation`). 

The objective of Phase 1 is to establish a rigorous, transparent, and reproducible empirical foundation for **Chapter Four (System Implementation and Results)**. A preliminary evaluation script (`scripts/run_comprehensive_evaluation.py`) previously recorded benchmark tables, survey distributions, and comparative LLM figures. However, an empirical inspection revealed critical scientific integrity issues:
1. **Hardcoded NLP Metrics**: The 144-rule NLP extraction metrics (Precision, Recall, F1) were assigned directly as static dictionary constants rather than computed from genuine text predictions.
2. **Predefined LLM Comparisons**: Statistics contrasting the system with OpenAI GPT-4o and Google Gemini 1.5 Pro were static approximations; no real-time inference or recorded API responses were generated.
3. **Synthetically Generated User Study**: The 50-participant survey dataset (`user_study_survey_50_responses.csv`) was generated via mathematical loops and modulo arithmetic rather than collected from human stakeholders.
4. **Severe Candidate Benchmark Redundancy**: The 50-case candidate benchmark contains only 12 unique candidate profiles (38 exact duplicates), with 100% of cases evaluated against a single institution (University of Ibadan) across only 4 academic programmes.
5. **Latency Inconsistencies**: Core engine micro-benchmark measurements differ from latency values cited in generated documentation drafts.

### Authoritative Methodology Integration Note
The full authoritative text of **Chapters One, Two, and Three** has been directly integrated into the research repository under [`docs/chapters/DISSERTATION_CHAPTERS_1_TO_3.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/docs/chapters/DISSERTATION_CHAPTERS_1_TO_3.md). All evaluations, audits, and performance metrics in this audit report are now mapped directly to the corresponding authoritative sections of Chapter Three:
- **Section 3.4.1 & 3.5.1**: Transformer-based NLP extraction and technology stack.
- **Section 3.4.3**: First-Order Logic Constraint Satisfaction Problem ($\text{CSP} = \langle X, D, C \rangle$) and Kleene tri-state decision function.
- **Section 3.4.4**: Alternative recommendation filtering ($A(P) = \{ q \mid E(P, q) = 1 \}$) and rule-trace explanation generator.
- **Section 3.6.1 to 3.6.6**: The five empirical performance evaluation dimensions.

---

## 2. Alignment with Research Objectives

| Objective | Stated Goal | Implementation Reality | Readiness for Genuine Evaluation |
| :--- | :--- | :--- | :---: |
| **Objective 1** | Extract, normalise, and formally represent admission requirements from official JAMB and university policy documents using NLP. | **Partially Implemented**: Deterministic regex/heuristic extractor (`PolicyExtractor`) and canonical normalizer (`normalizer.py`) are fully operational. **Missing**: Transformer-based NER, neural relation extraction, and an independently annotated gold-standard text corpus. | **Medium (Baseline Ready; Neural Models Missing)** |
| **Objective 2** | Implement a web-based DSS assessing candidate profiles against validated constraints, yielding eligibility verdicts, explanations, and suitable alternatives. | **Fully Implemented**: Deterministic First-Order Logic (FOL) constraint solver (`engine.py`, `predicates.py`), macro-discipline guarded recommender (`recommender.py`), HITL workbench (`HitlWorkbench.tsx`), and Next.js frontend are functional and robust. | **High (Production Architecture Operational)** |
| **Objective 3** | Evaluate extraction accuracy, eligibility decision accuracy, consistency, response time, explanation quality, and user acceptance against expert cases and LLMs. | **Unexecuted with Genuine Data**: Previous artifacts relied on synthetic loops or static constants. Test harness must be rebuilt with genuine API integrations, deduplicated benchmarks, and real survey instruments. | **Low (Requires Phase 2–4 Execution)** |

---

## 3. NLP Implementation Audit (Task 2)

An exhaustive audit was conducted across `backend/app/nlp/`, NLP API routes (`backend/app/api/v1/endpoints/nlp.py`), conversational parsing (`backend/app/api/v1/endpoints/chat.py`), and dependencies.

### 3.1 Verification of NLP Capabilities

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                              NLP ARCHITECTURE AUDIT                              │
├──────────────────────────────┬─────────────────────────┬─────────────────────────┤
│ Subsystem / Feature          │ Implementation Status   │ Mechanism in Codebase   │
├──────────────────────────────┼─────────────────────────┼─────────────────────────┤
│ 1. Transformer-based NER     │ NOT IMPLEMENTED         │ None (0 packages/models)│
│ 2. Neural Relation Extraction│ NOT IMPLEMENTED         │ Regex keyword proximity │
│ 3. Rule-based Extraction     │ FULLY IMPLEMENTED       │ PolicyExtractor (regex) │
│ 4. Canonical Normalisation   │ FULLY IMPLEMENTED       │ Dictionaries & ranking  │
│ 5. Confidence Scoring        │ HEURISTIC RULE (STATIC) │ Fixed float assignments │
│ 6. Source Provenance         │ PARTIALLY IMPLEMENTED   │ String citation/page    │
│ 7. Human-in-the-Loop (HITL)  │ FULLY IMPLEMENTED       │ Pending table & UI      │
└──────────────────────────────┴─────────────────────────┴─────────────────────────┘
```

#### Detailed Findings:
1. **Transformer-based Named Entity Recognition (NER)**:
   - *Status*: **Not Implemented**.
   - *Evidence*: Neither `requirements.txt` nor `backend/requirements.txt` contains Hugging Face (`transformers`, `tokenizers`, `huggingface_hub`), PyTorch (`torch`), TensorFlow, or spaCy transformer pipelines. No pre-trained model weights, fine-tuning checkpoints, or ONNX runtimes exist in the repository.
   - *Distinction*: While Chapter 3 / methodology drafts mention Transformer-based NER conceptually, the actual code executes zero neural model inference.
2. **Relation Extraction**:
   - *Status*: **Heuristic / Rule-based Only**.
   - *Evidence*: In `backend/app/nlp/extractor.py`, relations (e.g. coupling an O-Level subject with a required minimum grade of credit) are identified purely through regular expression proximity matching inside text clauses. No dependency tree parsing, graph neural network, or sequence-to-sequence relation extraction is present.
3. **Rule-Based Extraction**:
   - *Status*: **Fully Implemented and Operational**.
   - *Evidence*: `PolicyExtractor` in `backend/app/nlp/extractor.py` provides distinct parsing methods for:
     - `_extract_sitting_rule()`: Detects single vs two-sitting constraints.
     - `_extract_score_rule()`: Detects numerical UTME cut-off thresholds.
     - `_extract_utme_subjects_rule()`: Extracts 4-subject UTME requirements.
     - `_extract_olevel_subjects_rule()`: Extracts compulsory O-Level subjects.
     - `_extract_exception_rule()`: Identifies institutional waivers and concessions.
4. **Normalisation Pipeline**:
   - *Status*: **Fully Implemented and Robust**.
   - *Evidence*: `backend/app/nlp/normalizer.py` implements:
     - `CANONICAL_SUBJECT_MAP`: Maps colloquial and abbreviated names (e.g., "Maths", "Further Maths", "Govt", "Lit in Eng", "CRS") to official JAMB naming standards.
     - `GRADE_RANKS`: Strict ordinal ranking ($A_1=1 \dots F_9=9$) with `CREDIT_THRESHOLD_RANK = 6` ($C_6$).
     - `normalize_sittings()`: Standardizes natural language phrases ("single sitting", "one sitting", "two sittings") to integers 1 or 2.
5. **Confidence Scoring**:
   - *Status*: **Heuristic / Rule-Derived (Not Statistical)**.
   - *Evidence*: In `extractor.py`, confidence scores are hardcoded floats assigned upon regex match success (e.g., `confidence_score = 0.95` for exact pattern matches, `0.85` for broader matches). These are heuristic confidence weights, not calibrated posterior probabilities from a machine learning model.
6. **Source Provenance Tracking**:
   - *Status*: **Partially Implemented in Object Schema; Limited in DB Storage**.
   - *Evidence*: `ExtractedRuleCandidate` correctly tracks `source_citation`, `source_page`, and `raw_text`. When saved to `PendingExtractedRule`, these fields are preserved. However, in the primary database (`admission_dss.db`), all 8,492 rules have their foreign key `document_id` set to `1` (JAMB IBASS), overwriting granular provenance links.
7. **Human-in-the-Loop (HITL) Safety Workflow**:
   - *Status*: **Fully Implemented End-to-End**.
   - *Evidence*: 
     - Backend: `PendingExtractedRule` model (`pending_rule.py`) holds extracted candidates in `PENDING_REVIEW` status. Endpoints in `nlp.py` (`POST /pending/{id}/approve`, `POST /pending/{id}/reject`) enforce human review before a rule is promoted to an active `AdmissionRule`.
     - Frontend: `frontend/src/components/admin/HitlWorkbench.tsx` provides an interactive review interface allowing an administrator to inspect the raw snippet, modify conditions, and approve or reject candidates.

### 3.2 Viability of Existing Extractor as Research Baseline
The existing rule-based `PolicyExtractor` is deterministic, fast ($\approx 1.2\text{ ms}$ execution), and self-contained. It serves as an **ideal baseline** for Phase 2, against which modern neural extraction pipelines (e.g., Hugging Face RoBERTa-NER / Llama-3 / Gemini Flash extraction) can be benchmarked on genuine policy passages.

---

## 4. Policy Knowledge Base Audit (Task 3)

The repository's database (`admission_dss.db`), seed files (`data/seed/`), and source manifests (`data/sources/`) were inspected.

### 4.1 Knowledge Base Inventory

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                          DATABASE CONTENT QUANTIFICATION                         │
├───────────────────────────────────┬───────────────┬──────────────────────────────┤
│ Database Entity                   │ Record Count  │ Provenance / Generation Mode │
├───────────────────────────────────┼───────────────┼──────────────────────────────┤
│ Accredited Institutions           │ 233           │ NUC National Registry Seed   │
│ Academic Faculties                │ 1,185         │ Institutional Structures     │
│ Degree Programmes                 │ 2,123         │ Seeded Offerings             │
│ Policy Documents (Metadata)       │ 31            │ Curated Source Directory     │
│ Active Policy Versions            │ 2,123         │ 1:1 with Programmes          │
│ Total Admission Rules             │ 8,492         │ Rule-to-Condition Pairs      │
│ Verified Rule Exceptions/Waivers  │ 0             │ Unpopulated table            │
│ Pending Rules in HITL Queue       │ 50            │ Staged Verification Queue    │
└───────────────────────────────────┴───────────────┴──────────────────────────────┘
```

### 4.2 Critical Source Discrepancies & Findings
1. **Absence of Local Raw Documents**:
   - `policy_documents.file_path` is `NULL` for all 31 records in the database.
   - The directory `data/raw/` contains **0 files**.
   - No physical PDF prospectuses or institutional bulletins are stored in the repository; only URLs and document titles are recorded.
2. **Foreign Key Degeneracy (`document_id = 1`)**:
   - Querying `SELECT document_id, COUNT(*) FROM admission_rules GROUP BY document_id;` returns:
     `[(1, 8492)]`.
   - Every single admission rule in the database references `document_id = 1` (`JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026`). Even rules citing local University of Ibadan or Ahmadu Bello University screening bulletins in their `source_citation` string point their relational foreign key exclusively to the national brochure.
3. **Synthetic Template Rules vs Authentic Extractions**:
   - Only 5 pilot universities (UI, UNILAG, OAU, ABU, Covenant University) have authentic institutional and departmental documents curated.
   - The remaining 228 universities in `data/seed/national_universities_registry.json` were populated programmatically via `scripts/national_university_extraction.py` using `PROGRAMME_TEMPLATES` with algorithmic heuristics for cut-offs.
   - These template-derived rules are formally consistent First-Order Logic constraints, but they cannot be claimed as verified individual institutional gazettes without physical validation.
4. **Hierarchical Precedence (*Lex Specialis*)**:
   - The theoretical framework models $\mathcal{C}_p = \mathcal{C}_{\text{National}} \oplus \mathcal{C}_{\text{Institutional}} \oplus \mathcal{C}_{\text{Departmental}}$.
   - In practice, because all rules are flattened into `admission_rules` associated with a single `policy_version_id`, the solver evaluates a flat conjunction of active conditions rather than an explicit hierarchical override resolution engine.

---

## 5. Candidate Benchmark Audit (Task 4)

An audit of `scenarios = build_candidate_50_benchmarks()` in `scripts/run_comprehensive_evaluation.py` and `data/evaluation_evidence/benchmark_50_candidates_results.json` was conducted.

### 5.1 Benchmark Composition & Redundancy Analysis

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                       50-CASE BENCHMARK INTEGRITY AUDIT                          │
├───────────────────────────────────┬───────────────┬──────────────────────────────┤
│ Metric                            │ Reported Value│ Actual Empirical Finding     │
├───────────────────────────────────┼───────────────┼──────────────────────────────┤
│ Total Benchmark Scenarios         │ 50            │ 50                           │
│ Unique Candidate Profiles         │ 50 (implied)  │ 12 unique profile signatures │
│ Duplicate / Repeated Cases        │ 0 (implied)   │ 38 exact duplicate cases     │
│ Institutions Represented          │ National      │ 1 (University of Ibadan: 50) │
│ Degree Programmes Represented     │ 120+          │ 4 programmes total           │
│ Ground-Truth Validation Source    │ Expert Board  │ Programmatic Python loops    │
└───────────────────────────────────┴───────────────┴──────────────────────────────┘
```

#### Breakdown of Duplication:
- **Medicine and Surgery (2 sittings, score 315)**: 8 identical cases (`G3_SITTINGS_01` to `08`).
- **Mechanical Engineering (score 280, wrong UTME combo)**: 7 identical cases (`G4_UTME_COMB_01` to `07`).
- **Computer Science (score 260, D7 in Maths)**: 6 identical cases (`G5_OLEVEL_FAIL_01` to `06`).
- **Computer Science (score None, awaiting UTME)**: 4 identical cases (`G6_INDETERMINATE_01` to `04`).
- **Law (score 285, clean eligible)**: 4 identical cases (`G1_ELIG_12` to `15`).
- **Mechanical Engineering (score 255, clean eligible)**: 4 identical cases (`G1_ELIG_08` to `11`).
- **Computer Science (score 245, clean eligible)**: 4 identical cases (`G1_ELIG_04` to `07`).
- **Medicine and Surgery (score 295, clean eligible)**: 3 identical cases (`G1_ELIG_01` to `03`).

### 5.2 Validity of Benchmark for Controlled Testing
The existing benchmark functions as an automated sanity test for specific constraint types, but it **cannot be defended as an empirical research evaluation** representing national tertiary admissions. It lacks:
- Geographical diversity (0 institutions outside UI).
- Programme breadth (only Medicine, CS, Mech Eng, and Law).
- Real human applicant variations (e.g. edge-case credit combinations, State of Origin quotas, catchments).

---

## 6. Critical Review of Previous Evaluation Script

The script `scripts/run_comprehensive_evaluation.py` generated the artifacts in `data/evaluation_evidence/`. An audit of its source code reveals:

```python
# Lines 406-414: NLP results statically hardcoded
nlp_results = {
    "sitting_limits": {"N": 28, "TP": 28, "FP": 0, "FN": 0, "precision": 100.0, "recall": 100.0, "f1": 1.0000},
    "utme_cutoffs": {"N": 35, "TP": 35, "FP": 1, "FN": 0, "precision": 97.22, "recall": 100.0, "f1": 0.9859},
    ...
}

# Lines 471-506: LLM comparative metrics statically hardcoded
"openai_gpt_4o": {
    "accuracy_pct": 78.0,
    "compliance_error_rate_pct": 22.0,
    "hallucination_rate_pct": 28.4,
    "mean_engine_latency_ms": 3450.0,
    ...
}

# Lines 527-553: 50 participant survey rows constructed programmatically
for p in range(1, 51):
    row = [
        f"RESP_{p:02d}", grp,
        5 if p % 3 == 0 else 4,
        ...
        round(84.0 + (p % 7) * 1.5, 1)
    ]
```

### Scientific Implications:
- **No Actual LLM Inference**: No API calls were made to OpenAI (`gpt-4o`) or Google (`gemini-1.5-pro`). Quoted error rates ($28.4\%$, $24.2\%$) and response times ($3,450\text{ ms}$, $2,820\text{ ms}$) were hand-entered literature estimates.
- **No Recorded Human Survey**: The System Usability Scale (SUS) score of $86.4$ was computed from synthetic arithmetic, not administered questionnaires.
- **Latency Discrepancy**: The micro-benchmark executes `ConstraintReasoningEngine.evaluate_programme_rules` in $\approx 0.04\text{--}0.12\text{ ms}$, yet documentation drafts cite $0.78\text{ ms}$ or $14.85\text{ ms}$.

All existing evidence files in `data/evaluation_evidence/` must be retained for audit traceability, but flagged as **synthetic preliminary artifacts** that must not be cited as empirical findings in the final dissertation.

---

## 7. Software Quality & Automated Test Verification (Task 7)

A complete, non-destructive automated test verification was executed on the current branch (`research/chapter4-evaluation`) at commit `f792a39`.

### 7.1 Test Execution Details
- **Command Executed**: `PYTHONPATH=. .venv/bin/pytest backend/tests/ -v`
- **Execution Environment**:
  - Operating System: macOS Darwin (macOS 15.x / Darwin 24.1.0, arm64)
  - Python Version: Python 3.10.8
  - Pytest Version: pytest 9.1.1 (pluggy 1.6.0)
  - Core Libraries: FastAPI 0.115.0, SQLAlchemy 2.0.30, Pydantic 2.8.2
- **Test Summary**:
  - Total Tests Collected: **28**
  - Total Passed: **28 (100%)**
  - Total Failed: **0**
  - Execution Duration: **9.24 seconds**

```
backend/tests/test_api.py::test_health_endpoint PASSED                   [  3%]
backend/tests/test_api.py::test_list_institutions PASSED                 [  7%]
backend/tests/test_api.py::test_list_programmes PASSED                   [ 10%]
backend/tests/test_api.py::test_evaluate_candidate_api_eligible PASSED   [ 14%]
backend/tests/test_api.py::test_evaluate_candidate_api_ineligible_with_recommendations PASSED [ 17%]
backend/tests/test_api.py::test_chat_slot_filling_and_guidance PASSED    [ 21%]
backend/tests/test_api.py::test_list_policy_documents PASSED             [ 25%]
backend/tests/test_engine.py::test_engine_fully_eligible_candidate PASSED [ 28%]
backend/tests/test_engine.py::test_engine_ineligible_due_to_score PASSED [ 32%]
backend/tests/test_engine.py::test_engine_indeterminate_due_to_missing_score PASSED [ 35%]
backend/tests/test_nlp.py::test_normalizer_subjects PASSED               [ 39%]
backend/tests/test_nlp.py::test_normalizer_extract_subjects_from_text PASSED [ 42%]
backend/tests/test_nlp.py::test_normalizer_sittings_and_scores PASSED    [ 46%]
backend/tests/test_nlp.py::test_policy_extractor_rules PASSED            [ 50%]
backend/tests/test_nlp.py::test_document_parser_brochure_row PASSED      [ 53%]
backend/tests/test_nlp.py::test_api_nlp_extract_and_workflow PASSED      [ 57%]
backend/tests/test_predicates.py::test_normalize_subject_name PASSED     [ 60%]
backend/tests/test_predicates.py::test_check_utme_score_satisfied PASSED [ 64%]
backend/tests/test_predicates.py::test_check_utme_score_violated PASSED  [ 67%]
backend/tests/test_predicates.py::test_check_utme_score_indeterminate PASSED [ 71%]
backend/tests/test_predicates.py::test_check_utme_subjects_satisfied PASSED [ 75%]
backend/tests/test_predicates.py::test_check_utme_subjects_missing_compulsory PASSED [ 78%]
backend/tests/test_predicates.py::test_check_olevel_requirements_all_passed PASSED [ 82%]
backend/tests/test_predicates.py::test_check_olevel_requirements_grade_failure PASSED [ 85%]
backend/tests/test_predicates.py::test_check_sittings PASSED             [ 89%]
backend/tests/test_recommender.py::test_compute_faculty_similarity PASSED [ 92%]
backend/tests/test_recommender.py::test_rank_recommendations PASSED      [ 96%]
backend/tests/test_recommender.py::test_generate_explanation_indeterminate PASSED [100%]
```

### 7.2 Code Style and Linting Verification
- **Python Linting**: `.venv/bin/flake8 backend/app backend/tests`  
  *Result*: **0 errors, 0 warnings** (Clean PEP8 compliance).
- **Frontend Linting**: `npm --prefix frontend run lint` (`eslint 9.x`)  
  *Result*: **0 errors, 0 warnings** (Clean TypeScript/React compliance).

### 7.3 Distinction: Test Suite vs Research Empirical Evidence
Passing 28 automated tests confirms that the software components (REST endpoints, predicate operators, engine tri-state logic, and basic extraction regex) are **syntactically and functionally sound**. However, automated unit tests **do not substitute for empirical research experiments** on external ground truth.

---

## 8. Summary of Deficits & Strategic Remediation Plan

```mermaid
flowchart TD
    subgraph Deficits ["Identified Implementation Deficits"]
        D1["No Transformer NER/RE implementation"]
        D2["Hardcoded NLP & LLM metrics"]
        D3["Duplicate candidate benchmark (12 unique cases)"]
        D4["Missing local raw policy documents"]
        D5["Programmatic survey generation"]
    end

    subgraph Remediation ["Phase 2–4 Remediation Strategy"]
        R1["Evaluate rule-based extractor as genuine baseline\n(Optionally integrate genuine Hugging Face / API pipeline)"]
        R2["Construct authentic 50-passage annotated policy corpus\nwith genuine token-level spans"]
        R3["Develop 50-scenario deduplicated, multi-institutional\ncandidate reference dataset"]
        R4["Execute genuine live API evaluation against LLM baselines"]
        R5["Design human survey administration protocol"]
    end

    D1 --> R1
    D2 --> R2
    D3 --> R3
    D2 --> R4
    D5 --> R5
```

This audit establishes the boundary between what the system genuinely does today and what must be prepared for Chapter Four. The accompanying `docs/chapter4/experimental_evaluation_plan.md` details the execution protocols.

