# DSS Runtime Compatibility and Correctness Report

**Dissertation Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Branch:** `research/chapter4-evaluation`  
**Date:** 7 November 2026  
**Auditor / Author:** Ayonbamigbe (MSc Software Engineering Candidate)  
**Primary Artifacts:**
- Symbolic Reasoning Engine: [`backend/app/reasoning/engine.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/reasoning/engine.py)
- First-Order Logic Predicates: [`backend/app/reasoning/predicates.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/reasoning/predicates.py)
- Domain Reasoning Types: [`backend/app/reasoning/types.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/reasoning/types.py)
- Production Rule Model: [`backend/app/models/rule.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/models/rule.py)
- Evaluation Endpoint: [`backend/app/api/v1/endpoints/evaluation.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/api/v1/endpoints/evaluation.py)
- Targeted Runtime Correctness Suite: [`backend/tests/test_runtime_correctness.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/tests/test_runtime_correctness.py)

---

## 1. Executive Summary & Purpose

Following the Phase 5 policy corpus reconciliation (50 passages, 156 rules, and an 11-passage, 24-rule source-supported subset), a comprehensive runtime compatibility and correctness audit was conducted across the reasoning engine. 

The primary objective was to ensure that the symbolic solver faithfully executes the nuanced policy requirements established during official-source research without introducing false acceptances (`ELIGIBLE`), silently dropping unhandled constraints, or bypassing statutory safeguards.

All 11 targeted regression checks in `backend/tests/test_runtime_correctness.py` and all 92 backend tests passed successfully with 0 errors. The revised reasoning engine maintains **100% verdict agreement** (50 / 50 cases) across the historical EXP-02 candidate benchmark while closing critical logical loopholes.

---

## 2. Actual Runtime Defects Identified and Repaired

### 2.1 O-Level Reasoning: Elective Subject Groups and Minimum Counts
- **Defect in Prior Implementation:** `check_olevel_requirements` previously verified compulsory credit passes and counted the raw number of total credits (`total_credits >= min_total_credits`), but completely ignored `electives` and `min_electives`. Consequently, a candidate presenting compulsory science subjects and an unapproved fifth subject (e.g., Music or CRS for an Engineering or Building degree) was falsely evaluated as meeting programme requirements.
- **Correction Applied:**
  1. `check_olevel_requirements` now explicitly parses `electives` and `min_electives`.
  2. The candidate's credit passes in allowed electives are computed separately from compulsory subjects (`passed_electives = [s for s in electives if s in credit_subjects and s not in compulsory_subjects]`).
  3. If `len(passed_electives) < min_electives`, the rule status is flagged as `RuleEvaluationStatus.VIOLATED`, returning a clear diagnostic explanation:
     `Requires at least {min_electives} credit(s) from allowed electives [{electives}], but found {len(passed_electives)}`.
  4. Both valid Chemistry electives and valid Biology alternatives are correctly recognized. An unapproved fifth subject with exactly 5 credits is strictly rejected.

### 2.2 Canonical Normalisation of `min_credits` and `min_total_credits`
- **Defect in Prior Implementation:** Research policy extracts and legacy fixtures used inconsistent field naming: some rules specified `min_credits: 5`, while others specified `min_total_credits: 5`. When `min_total_credits` was missing, the engine fell back to a hardcoded default (5) without reading `min_credits`.
- **Correction Applied:** Canonical normalisation was introduced in `check_olevel_requirements` and `map_research_rule_to_production_schema`:
  ```python
  min_total_credits = condition_data.get("min_total_credits")
  if min_total_credits is None:
      min_total_credits = condition_data.get("min_credits", 5)
  ```
  Both representations are canonically synchronized.

### 2.3 Prevention of False `ELIGIBLE` Verdicts Caused by Skipped Rules
- **Defect in Prior Implementation:** In `engine.evaluate_programme_rules()`, rules with unrecognized or unsupported types were not evaluated. Crucially, the loop did not append any trace for unhandled types. Because the engine's tri-state decision model evaluates `len(violated) == 0 and len(indeterminate) == 0 and all_rules_verified`, dropping a rule resulted in an unhandled constraint being treated as satisfied, triggering a false `ELIGIBLE` verdict.
- **Correction Applied:**
  1. A strict fail-safe branch was added to `evaluate_programme_rules`:
     ```python
     else:
         trace = RuleTrace(
             rule_id=r_id,
             policy_version_id=pv_id,
             rule_code=code,
             rule_type=rtype or "UNKNOWN",
             description=desc,
             status=RuleEvaluationStatus.INDETERMINATE,
             candidate_value="UNSUPPORTED_RULE_TYPE",
             required_value=str(cond),
             trace_message=(
                 f"Rule '{code}' has unsupported type '{rtype}' and cannot be evaluated automatically; "
                 f"marked INDETERMINATE to prevent false ELIGIBLE verdict."
             ),
             ...
         )
     ```
  2. Every rule in `rules_data` is guaranteed to generate an auditable `RuleTrace`.
  3. Any unhandled or custom rule immediately yields `INDETERMINATE`, ensuring the engine communicates uncertainty rather than clearing an unvetted applicant.

### 2.4 Institutional Exceptions: Concessional Pass vs. Compulsory Credit
- **Defect in Prior Implementation:** Institutional concessions (such as UNN Mass Communication accepting a Mathematics pass of D7 or E8 in lieu of a credit) had no execution predicate in the reasoning engine.
- **Correction Applied:**
  1. Implemented `check_institutional_exception` in `backend/app/reasoning/predicates.py`.
  2. Added dedicated logic for `CONCESSIONAL_PASS` and `MATHS_CONCESSION`. The predicate retrieves the candidate's best grade in the subject and tests it against the allowed pass rank (e.g. Grade rank $\le 8$ for E8, or $\le 7$ for D7).
  3. If the candidate achieves D7 or E8, the exception rule evaluates to `SATISFIED`. If the candidate achieves F9, it evaluates to `VIOLATED`. If results are missing, it evaluates to `INDETERMINATE`.

### 2.5 Statutory Minimum Age Enforcement and Date of Birth Resolution
- **Defect in Prior Implementation:** Minimum age rules (such as JAMB's statutory 16-year matriculation requirement as of 30th September) were omitted from automated runtime evaluation because `CandidateProfileInput` lacked age fields.
- **Correction Applied:**
  1. Added `age: Optional[int]` and `date_of_birth: Optional[str]` to `CandidateProfileInput` and `EvaluateCandidateRequest`.
  2. Implemented `get_effective_age(reference_date_str="2025-09-30")` to resolve candidate age from explicit input or ISO date of birth (`YYYY-MM-DD`).
  3. In `check_institutional_exception`:
     - If age information is missing: returns `INDETERMINATE` ("Candidate age or date of birth has not been provided...").
     - If candidate age $< 16$: returns `VIOLATED`.
     - If candidate age $\ge 16$: returns `SATISFIED`.

### 2.6 Alignment of Research Rules with Production Database Schema
- **Correction Applied:**
  1. Implemented `map_research_rule_to_production_schema` to bridge research corpus data with `AdmissionRule` and `RuleCondition` production schemas.
  2. Maps research `SPECIAL_WAIVER` to production `RuleType.INSTITUTIONAL_EXCEPTION` while preserving `research_rule_type: "SPECIAL_WAIVER"`.
  3. Maps research criteria (`COMPULSORY_SUBJECTS` $\to$ `REQUIRED_SUBJECT_SET`).
  4. Preserves verification status: `PROVISIONAL` rules are strictly kept as `PROVISIONAL` and never automatically promoted to `VERIFIED`.

---

## 3. Targeted Regression Tests Performed

The dedicated test suite [`backend/tests/test_runtime_correctness.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/tests/test_runtime_correctness.py) verified 11 targeted scenarios:

| # | Test Function Name | Tested Behavior | Status |
| :-: | :--- | :--- | :-: |
| 1 | `test_valid_chemistry_elective` | Verifies valid Chemistry elective satisfies O-Level condition | **PASSED** |
| 2 | `test_valid_biology_alternative` | Verifies Biology satisfies elective alternative in lieu of Chemistry | **PASSED** |
| 3 | `test_invalid_fifth_olevel_elective` | Verifies unapproved fifth elective (Geography) strictly fails rule | **PASSED** |
| 4 | `test_insufficient_elective_count` | Verifies candidate with 1 elective when 2 are required is flagged VIOLATED | **PASSED** |
| 5 | `test_exactly_five_credits_with_invalid_subject` | Verifies exactly 5 credits with an invalid subject fails Building requirement | **PASSED** |
| 6 | `test_valid_and_invalid_utme_combinations` | Verifies UTME combinations (valid, invalid elective, incomplete $<4$ subjects) | **PASSED** |
| 7 | `test_mathematics_pass_versus_credit_requirements` | Verifies D7 fails standard credit rule but satisfies UNN concessional pass rule; F9 fails | **PASSED** |
| 8 | `test_unsupported_institutional_exception` | Verifies unhandled institutional concession returns INDETERMINATE | **PASSED** |
| 9 | `test_missing_age_or_date_of_birth` | Verifies missing age yields INDETERMINATE; age 15 yields VIOLATED; age 16 yields SATISFIED | **PASSED** |
| 10 | `test_rule_schema_compatibility` | Verifies research schema mapping and non-promotion of PROVISIONAL rules | **PASSED** |
| 11 | `test_no_false_eligible_verdict_caused_by_skipped_rules` | Verifies unhandled rule type generates INDETERMINATE trace, preventing false ELIGIBLE | **PASSED** |

**Full Backend Regression Suite:**
- Total tests executed: **92 passed** (81 historical + 11 new) in **2.59s**.
- Flake8 linting: **0 errors, 0 warnings**.

---

## 4. Evaluation of Historical Benchmark Cases (EXP-02 Audit)

To verify whether the engine changes altered historical eligibility decisions, all 50 cases in `data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json` were re-evaluated:
- **Total Cases Evaluated:** 50
- **Matches Ground Truth:** **50 / 50 (100.00%)**
- **Changed Verdicts:** **0**
- **Compliance Error Rate (CER):** **0.00%** (0 false acceptances across 29 ineligible cases)

*Preservation Notice:* Historical evaluation outputs (`eligibility_evaluation_results.json`, `eligibility_prediction_traces.json`, and `decision_consistency_results.json`) were preserved untouched.

---

## 5. Unresolved Limitations & Research Boundaries

In accordance with academic rigor, the following boundaries are formally recorded:
1. **Controlled Fixture Disclaimer:**
   The 50 candidate benchmark cases represent controlled synthetic test fixtures designed to evaluate constraint logic coverage. They do not represent independently authenticated live student records from university registry databases.
2. **External Human Expert Review Pending:**
   The 50-passage policy corpus and 147 rules remain `RESEARCHER_SOURCE_CORROBORATED_PENDING_EXTERNAL_EXPERT_REVIEW`. Independent external admissions officers have not signed off on the review workbook (`independent_expert_approval: "NOT_REVIEWED"`).
3. **In-Process Latency Scope:**
   Response times ($26.7\ \mu\text{s}$ engine latency; $12.39\text{ ms}$ HTTP transaction latency) reflect in-process execution on local hardware. They do not model public cellular network delays (e.g. Nigerian 3G/4G round-trip latency) or browser DOM rendering overhead.
4. **LLM Comparison Scope (EXP-05 Not Conducted):**
   Commercial generative LLMs (GPT-4o, Gemini 1.5 Pro) were not empirically benchmarked due to the absence of API credentials in the execution environment. Theoretical comparisons regarding temperature-induced variance are architectural hypotheses and must not be reported as empirical superiority over unbenchmarked models.
5. **No Claim of Nationwide Universality:**
   Admission policies in Nigeria are decentralized and subject to annual senate revisions. The DSS demonstrates a software engineering architecture for deterministic policy evaluation; it does not claim to encapsulate all 270+ Nigerian tertiary institutions.

---

## 6. Operational Readiness for Controlled Evaluation

The revised symbolic constraint reasoning engine has successfully passed all runtime compatibility and correctness audits. It correctly enforces O-Level electives, canonical normalisation, concessional passes, minimum age limits, and institutional exceptions, while guaranteeing that unhandled rules cannot produce false positive admissions decisions.

**Conclusion:** The reasoning engine is fully compatible, logically sound, and ready for controlled academic evaluation.
