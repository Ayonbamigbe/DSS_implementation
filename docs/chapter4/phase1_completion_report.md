# Phase 1 Completion Report: Experimental Foundation & Implementation Audit

**Author**: Senior NLP Research Engineer, Software Evaluation Specialist, and Research Reproducibility Engineer  
**Project**: Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Branch**: `research/chapter4-evaluation`  
**Base Commit**: `f792a39`  
**Date**: November 2026  
**Status**: Milestone 1 Complete & Verified  

---

## 1. Executive Summary

Phase 1 of the experimental preparation for **Chapter Four (System Implementation and Results)** has been successfully completed. 

The primary purpose of this phase was to conduct an uncompromising, evidence-based audit of the existing codebase (`DSS_implementation`), protect the repository, dismantle the reliance on unverified synthetic figures previously recorded in `scripts/run_comprehensive_evaluation.py`, establish clean gold-standard data schemas, and formulate an authoritative, reproducible experimental evaluation plan.

All existing research evidence files in `data/evaluation_evidence/` have been strictly preserved for historical auditability, while new, isolated research directories and verifiable templates have been established.

---

## 2. Inventory of Phase 1 Deliverables

| Deliverable Artifact | File Location | Status | Core Contribution |
| :--- | :--- | :---: | :--- |
| **Implementation Audit Report** | `docs/chapter4/implementation_audit.md` | **Complete** | Exhaustive technical audit of NLP capabilities, policy knowledge base, 50-case benchmark, and previous evaluation scripts. |
| **Experimental Evaluation Plan** | `docs/chapter4/experimental_evaluation_plan.md` | **Complete** | Formal protocols for 6 reproducible experiments (EXP-01 to EXP-06) adhering to scientific reproducibility mandates. |
| **Policy Source Inventory** | `docs/chapter4/policy_source_inventory.csv` | **Complete** | Comprehensive audit register of 252 policy sources with explicit verification statuses and physical file availability. |
| **Blank Template: Policy Sources** | `data/gold_standard/policy_source_inventory_template.csv` | **Complete** | Standardized blank CSV schema for registering authoritative admission policy publications. |
| **Blank Template: NLP Annotation** | `data/gold_standard/nlp_annotation_dataset_template.json` | **Complete** | JSON Schema for token-level entity spans, relation bindings, and target constraint directives. |
| **Blank Template: Eligibility Dataset**| `data/gold_standard/eligibility_reference_dataset_template.json` | **Complete** | Standardized JSON Schema for candidate benchmark profiles with expert-reviewed expected verdicts. |
| **Blank Template: Experiment Manifest**| `data/gold_standard/experiment_manifest_template.json` | **Complete** | JSON Schema for tracking experiment provenance, Git commit, versions, hardware, and checksums. |
| **Completion Report** | `docs/chapter4/phase1_completion_report.md` | **Complete** | Synthesis of findings, missing elements, and Phase 2 action items (this document). |

---

## 3. Critical Findings: Discrepancies and Missing Elements

### 3.1 Objective 1 Discrepancy: Transformer Methodology vs Actual NLP Implementation
- **The Stated Methodology**: Theoretical documentation (`docs/full_system_specification_and_replication_guide.md`, Chapter 3 drafts) describes a *Transformer / Gemini Flash Named Entity Recognition (NER) and Relation Extractor* that parses unstructured regulatory brochures.
- **The Codebase Reality**:
  - **Zero Transformer Dependencies**: Neither `transformers`, `torch`, `huggingface_hub`, nor any neural model packages are present in `requirements.txt` or imported anywhere in the code.
  - **Deterministic Rule-Based Extractor**: Extraction is handled entirely by `PolicyExtractor` in [`backend/app/nlp/extractor.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/nlp/extractor.py) using regular expressions, keyword proximity, and heuristic confidence scores.
  - **No Neural Relation Extraction**: Relations are inferred through sentence-level regex groupings rather than graph or neural relation models.
- **Scientific Resolution**:
  The existing rule-based `PolicyExtractor` is fully functional and must be presented honestly in Chapter 4 as the **Rule-Based NLP Baseline Pipeline**. In subsequent phases, it can be comparatively evaluated against an actual Transformer or LLM API pipeline using the gold-standard corpus.

### 3.2 Objective 2 Status: Reasoning Engine & Decision Support Architecture
- **Implementation Status**: **Fully Functional and Sound**.
  The First-Order Logic (FOL) constraint solver (`ConstraintReasoningEngine` in `engine.py`, `predicates.py`) correctly evaluates Kleene tri-state logic ($\text{ELIGIBLE}, \text{INELIGIBLE}, \text{INDETERMINATE}$) in sub-millisecond execution time ($< 0.15\text{ ms}$).
- **Recommender Guard**: The Macro-Discipline Guard in `recommender.py` successfully prevents cross-faculty contamination (e.g. Engineering applicants are never recommended Law or Accounting).
- **Human-in-the-Loop Workflow**: The `pending_extracted_rules` table and `HitlWorkbench.tsx` provide genuine human verification before any extracted rule candidate is activated in the production database.

### 3.3 Policy Knowledge Base & Provenance Degeneracy
- **Missing Local Documents**: `policy_documents.file_path` is `NULL` for all 31 records in `admission_dss.db`, and `data/raw/` contains 0 files. No physical PDF brochures are stored locally.
- **Foreign Key Degeneracy**: All 8,492 rules in `admission_rules` are linked to `document_id = 1` (`JAMB IBASS Brochure`), ignoring specific institutional document records (IDs 2–31).
- **Synthetic vs Authentic Coverage**: Only 5 pilot universities (UI, UNILAG, OAU, ABU, Covenant University) have authentic institutional policy titles; the remaining 228 universities in the database were derived from programmatic templates (`PROGRAMME_TEMPLATES` in `scripts/national_university_extraction.py`).

### 3.4 Candidate Benchmark Redundancy
- The 50-case benchmark previously reported in `scripts/run_comprehensive_evaluation.py` contains **only 12 unique candidate profile signatures** across 50 cases (38 duplicates).
- **Single-Institution Bias**: 100% of cases (50/50) were evaluated against the University of Ibadan across only 4 academic programmes.
- **Programmatic Labels**: Expected outcomes were generated by the script author in code rather than cross-validated against external admissions records.

---

## 4. Software Quality & Automated Test Verification

A clean, non-destructive test run was executed to verify software integrity prior to branch commitment:

```bash
# Test Execution
PYTHONPATH=. .venv/bin/pytest backend/tests/ -v
# Result: 28 passed in 9.24s (100% pass rate)

# Python Code Style & PEP8 Linting
.venv/bin/flake8 backend/app backend/tests
# Result: 0 errors, 0 warnings

# Frontend TypeScript/React Linting
npm --prefix frontend run lint
# Result: 0 errors, 0 warnings
```

### Essential Scientific Distinction:
- **Automated Unit Tests**: Validate that individual software functions (e.g. `check_utme_score`, `evaluate_programme_rules`, REST endpoints) return expected outputs for hardcoded software inputs.
- **Empirical Research Results**: Measure system performance against **unseen, independent real-world ground truth** across external populations.
Passing all 28 automated tests demonstrates high software engineering quality, but it does **not** constitute the empirical validation required for Chapter Four. That validation begins in Phase 2.

---

## 5. Execution Environment & Provenance Record

- **Git Branch**: `research/chapter4-evaluation`
- **Base Commit Hash**: `f792a39`
- **Operating System**: macOS Darwin (Darwin Kernel Version 24.1.0, arm64)
- **Python Runtime**: Python 3.10.8 (`.venv`)
- **Node Runtime**: Node.js v20+ / Next.js 16.4.0
- **Primary Database**: SQLite 3 (`admission_dss.db`, 233 institutions, 2,123 programmes, 8,492 rules)
- **Authoritative Methodology Status**: The complete authoritative text of **Chapters One, Two, and Three** has been provided, integrated into [`docs/chapters/DISSERTATION_CHAPTERS_1_TO_3.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/docs/chapters/DISSERTATION_CHAPTERS_1_TO_3.md), and cross-referenced with all experimental evaluation protocols. Research objectives 1, 2, and 3 are anchored to Section 1.3, while evaluation protocols are anchored to Sections 3.6.1 through 3.6.6.

---

## 6. Strategic Next Steps for Phase 2

1. **Formalize 50-Passage Policy Corpus**:
   Populate `data/gold_standard/nlp_policy_corpus_50_passages.json` with authentic, diverse policy passages across 5 institutions and 5 faculty clusters with verified token spans and ground-truth constraint rules.
2. **Execute EXP-01 (NLP Baseline Evaluation)**:
   Run `PolicyExtractor` against the gold-standard corpus, recording genuine $TP, FP, FN$, Precision, Recall, and F1 metrics computed directly from recorded prediction items.
3. **Construct Deduplicated 50-Scenario Candidate Benchmark**:
   Populate `data/gold_standard/candidate_benchmark_50_cases.json` covering 5 institutions (UI, UNILAG, ABU, OAU, CU) across all 6 test categories without duplicates.
4. **Execute EXP-02 (Deterministic Eligibility Assessment)**:
   Run the First-Order Logic reasoning engine against the deduplicated benchmark, recording individual rule evaluation traces and computing authentic decision accuracy.

