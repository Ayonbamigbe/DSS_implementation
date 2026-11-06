# Phase 2C Application Remediation, HITL Workflow Repair, and Security Hardening Report

**Project**: Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Branch**: `research/chapter4-evaluation`  
**Date**: November 2026  
**Auditor**: Senior Full-Stack Software Engineer, Security Engineer, and QA Specialist  

---

## 1. Executive Summary

Prior to conducting empirical evaluation experiments (EXP-01 through EXP-05) for Chapter Four, an exhaustive technical audit of the application codebase revealed critical usability, architectural integrity, and security vulnerabilities. Most prominently:
1. The **"Inspect Rules"** button in the Policy Repository appeared unresponsive to users due to misplaced rendering beneath large data tables without scroll or viewport coordination.
2. The **Human-in-the-Loop (HITL) verification workflow** relied on crude browser `window.prompt` dialogs and lacked in-app editing capabilities for extracted condition parameters.
3. The rule approval endpoint contained an **unsafe fallback to `first_ver = db.query(PolicyVersion).first()`**, risking cross-institutional rule corruption by attaching rules to arbitrary universities.
4. Administrative operations were gated solely by **client-side passcode matching (`admin2025`) stored in unencrypted `sessionStorage`**, with zero server-side authentication or authorization enforcement on rule approval/rejection endpoints.
5. All rules were treated equally in the student eligibility interface without distinguishing between officially corroborated policy rules and provisional/seed rules, violating academic transparency.

In Phase 2C, all five vulnerability areas were comprehensively remediated, verified, and hardened. The full test suite expanded to **41 automated tests (100% pass rate)**, static analysis achieved **zero lint errors**, and automated browser QA verified all end-to-end workflows with full-resolution screenshot artifacts.

---

## 2. Root Cause Analysis & Repair: "Inspect Rules" UI Failure

### 2.1 Problem Diagnosis
In `frontend/src/components/admin/PolicyRepository.tsx` and `frontend/src/app/page.tsx`:
- Clicking `Inspect Rules` on any programme row triggered `onInspectProgramme(progId)`.
- The handler fetched `GET /api/v1/programmes/{id}` and updated the `selectedProgDetail` React state.
- However, the inspection UI was rendered at the bottom of the DOM tree below a 50+ row table. Because no viewport scrolling, modal transition, or drawer was used, the user observed no visible change on screen, concluding that the feature was completely broken.

### 2.2 Architectural Remediation
A dedicated, accessible slide-over drawer component was engineered:
- **Component**: [`frontend/src/components/admin/RuleInspectionDrawer.tsx`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/frontend/src/components/admin/RuleInspectionDrawer.tsx)
- **Features**:
  - Fixed right-hand slide-over drawer overlay (`z-index: 1050`) with backdrop blur.
  - Active accessibility: keyboard dismissal via `Escape` key, focus trapping, and close button (`✕`).
  - Asynchronous loading state with animated spinner during rule fetch.
  - Granular error boundary with contextual error alerts and one-click "Retry Inspection" action.
  - Complete policy rule breakdown displaying: Rule Code, Rule Type badge, Condition Parameters chips (UTME score, sitting limit, required/compulsory subjects, minimum credits), Source Citation, Issuing Authority, and Policy Verification Badge (`VERIFIED`, `PROVISIONAL`, or `UNSUPPORTED`).
- **Policy Repository Table Integration**: Added instant row-level loading spinner on the clicked button, search filtering across programmes and institutions, and immediate visual feedback.

---

## 3. Human-in-the-Loop (HITL) Workflow Overhaul

### 3.1 Rejection of Native Browser Prompts
The previous implementation utilized `window.prompt("Enter reason for rejection:")`, which is inaccessible, easily dismissed by mistake, incompatible with mobile viewports, and fails automated accessibility audits.

### 3.2 In-App Review Modals
[`frontend/src/components/admin/HitlWorkbench.tsx`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/frontend/src/components/admin/HitlWorkbench.tsx) was refactored with two dedicated modal components:
1. **Edit & Approve Modal**:
   - Allows an admissions auditor to inspect raw source text excerpts side-by-side with NLP-extracted candidates.
   - Provides editable inputs for: Target Programme association, Rule Type selection, Cut-off Score, Maximum Sittings, Required UTME Subjects, Compulsory O-Level Subjects, Minimum Credits, Mandatory Status flag, and Auditor Notes.
   - Sends the corrected conditions via `POST /api/v1/nlp/pending/{id}/approve` with full audit provenance.
2. **Reject Modal**:
   - Offers structured preset rejection rationales (e.g., *"Does not meet current institutional criteria"*, *"Incomplete subject requirement"*, *"Duplicate candidate"*) alongside a custom rationale input.
   - Preserves rejected candidates in the database with status `REJECTED`, logging the timestamp and reviewer notes without committing inactive rules to the reasoning engine.
3. **Queue Navigation & Filtering**:
   - Multi-status filter tabs: `ALL`, `PENDING_REVIEW`, `APPROVED`, `REJECTED`, `MODIFIED`.
   - Real-time text search across rule codes, descriptions, programme names, institutions, and source citations.
   - Confidence score visualizer with threshold-based color coding (green $\ge 0.85$, amber $0.70 - 0.84$, red $< 0.70$).

---

## 4. Policy Version Resolution & Database Integrity

### 4.1 Vulnerability in Legacy Approval Logic
In `backend/app/api/v1/endpoints/nlp.py`, the previous implementation contained:
```python
# DEFECTIVE LEGACY LOGIC:
policy_ver = db.query(PolicyVersion).filter(PolicyVersion.programme_id == target_prog_id).first()
if not policy_ver:
    policy_ver = db.query(PolicyVersion).first()  # CRITICAL FLAW: Arbitrary cross-institutional assignment!
```
If a programme lacked an active policy version, the system arbitrarily fetched the first record in the database—attaching rules belonging to Ahmadu Bello University to University of Lagos, or University of Ibadan to Covenant University!

### 4.2 Remediation & Strict Binding
The approval workflow was rewritten with zero arbitrary fallbacks:
1. **Explicit Target Programme Requirement**: Approval requires a valid `programme_id` (either pre-linked to the pending rule or supplied explicitly by the auditor in the approval payload). If neither exists, the endpoint aborts with HTTP 422:
   ```json
   {"detail": "Cannot approve rule without a designated target programme. Specify programme_id in payload."}
   ```
2. **Target Programme Validation**: Verifies that the programme exists in the catalog; otherwise returns HTTP 404.
3. **Strict Policy Version Scoping**: Queries `PolicyVersion` strictly filtered by `programme_id == target_prog_id`. If none exists, creates a fresh, isolated `PolicyVersion` bound explicitly to that programme.
4. **Duplicate Prevention**:
   - Blocks re-approval of already approved rules (HTTP 400: *"Rule has already been approved"*).
   - Blocks duplicate active rule codes within the same policy version (HTTP 409 Conflict).
5. **Semantic Validation**:
   - Validates UTME scores ($100 \le \text{score} \le 400$).
   - Validates sittings count ($1 \le \text{sittings} \le 2$).
   - Validates non-empty subject collections and valid relational operators (`GTE`, `LTE`, `EQUALS`, `IN`, `SUBSET_OF`).
6. **Transaction Atomicity**: All operations execute within an atomic transaction block with explicit `db.rollback()` on exception.

---

## 5. Security Hardening & Administrative Authorization Boundary

### 5.1 Pre-Remediation Security Deficiencies
- Administrative access in the frontend was controlled by checking if a client-side passcode input matched string literal `"admin2025"`.
- Token was stored in plain text in browser `sessionStorage`.
- Backend endpoints `/pending/{id}/approve`, `/pending/{id}/reject`, and `PUT /pending/{id}` were completely unauthenticated—anyone who sent a curl request could approve, modify, or delete admission rules.

### 5.2 Implemented Security Architecture
A production-grade authentication and authorization subsystem was implemented:
- **Configuration** ([`backend/app/core/config.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/core/config.py)):
  - `SECRET_KEY`: Cryptographically secure HMAC secret.
  - `ACCESS_TOKEN_EXPIRE_MINUTES`: 120-minute token lifespan.
  - `ADMIN_USERNAME` / `ADMIN_PASSWORD` / `ADMIN_PASSCODE`.
- **Security Engine** ([`backend/app/core/security.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/core/security.py)):
  - HMAC-SHA256 bearer tokens with constant-time signature verification (`hmac.compare_digest`) to prevent timing attacks.
  - PBKDF2-HMAC-SHA256 password hashing with 100,000 iterations and random salts.
  - FastAPI dependency `get_current_admin` that parses `Authorization: Bearer <token>`, verifies expiry and signature, and injects authenticated principal into route handlers.
- **Auth Endpoints** ([`backend/app/api/v1/endpoints/auth.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/api/v1/endpoints/auth.py)):
  - `POST /api/v1/auth/login`: Accepts either username/password credentials or secure administrative passcode; issues cryptographically signed bearer token.
  - `GET /api/v1/auth/me`: Validates active token session and returns administrator identity and role.
  - `POST /api/v1/auth/logout`: Invalidates client session.
- **Endpoint Protection**:
  - `/api/v1/nlp/pending/{id}/approve` $\rightarrow$ Protected with `Depends(get_current_admin)`.
  - `/api/v1/nlp/pending/{id}/reject` $\rightarrow$ Protected with `Depends(get_current_admin)`.
  - `PUT /api/v1/nlp/pending/{id}` $\rightarrow$ Protected with `Depends(get_current_admin)`.
  - Unauthenticated requests are immediately rejected with HTTP 401 Unauthorized.
- **Auditor Provenance Tracking**: Reviewer username and UTC timestamp are stamped into `reviewer_notes` on every approval and rejection.

---

## 6. Policy Verification Level Taxonomy

### 6.1 Academic Transparency Requirement
In a high-stakes university admission DSS, it is academically unacceptable to present unverified or synthetically generated rules with the same authoritative weight as official statutory policies.

### 6.2 Taxonomy Definitions
| Verification Level | Definition | Source Criteria | Visual Badge |
|---|---|---|---|
| **`VERIFIED`** | Rule is directly backed by an official, independently corroborated publication (e.g. JAMB Brochure 2025/2026 or Official University Admission Bulletin) with exact passage provenance. | Authoritative document title, issuing authority, and exact page/table verified. | 🟢 Emerald Green Badge |
| **`PROVISIONAL`** | Rule is operational within the system (seed rule or NLP extraction candidate) but awaiting primary-source provenance verification. | Extraction queue or seed baseline pending independent audit corroboration. | 🟡 Amber Badge |
| **`UNSUPPORTED`** | Rule candidate that failed provenance verification, contradicted official publications, or was rejected during HITL review. | Unverified citation or contradictory requirement. | 🔴 Rose/Red Badge |

### 6.3 Implementation Across Layers
1. **Database Schema**: Migrated SQLite database `admission_dss.db` to add `verification_status VARCHAR(50) DEFAULT 'PROVISIONAL'` to table `admission_rules`.
2. **ORM & Schemas**: Updated [`backend/app/models/rule.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/models/rule.py) and [`backend/app/schemas/programme.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/schemas/programme.py).
3. **Reasoning Engine**: Updated [`backend/app/reasoning/types.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/reasoning/types.py) and [`backend/app/reasoning/engine.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/backend/app/reasoning/engine.py) so each `RuleTrace` carries `verification_status` and `source_url`.
4. **Student User Interface**: Updated [`frontend/src/components/results/RequirementBreakdown.tsx`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/frontend/src/components/results/RequirementBreakdown.tsx) and [`frontend/src/components/results/PolicyAuditDrawer.tsx`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/frontend/src/components/results/PolicyAuditDrawer.tsx) to render explicit badges and an advisory note advising applicants when rules carry provisional status.

---

## 7. Automated and Regression Test Suite Execution

All test suites were executed in standard environment mode.

### 7.1 Backend Test Results (`pytest`)
**Test Command**: `PYTHONPATH=. .venv/bin/pytest backend/tests/ -v`  
**Total Tests**: **41 passed** (0 failed, 0 errors, 3 deprecation warnings) in **12.14s**

```
backend/tests/test_api.py::test_health_endpoint PASSED                   [  2%]
backend/tests/test_api.py::test_list_institutions PASSED                 [  4%]
backend/tests/test_api.py::test_list_programmes PASSED                   [  7%]
backend/tests/test_api.py::test_evaluate_candidate_api_eligible PASSED   [  9%]
backend/tests/test_api.py::test_evaluate_candidate_api_ineligible_with_recommendations PASSED [ 12%]
backend/tests/test_api.py::test_chat_slot_filling_and_guidance PASSED    [ 14%]
backend/tests/test_api.py::test_list_policy_documents PASSED             [ 17%]
backend/tests/test_engine.py::test_engine_fully_eligible_candidate PASSED [ 19%]
backend/tests/test_engine.py::test_engine_ineligible_due_to_score PASSED [ 21%]
backend/tests/test_engine.py::test_engine_indeterminate_due_to_missing_score PASSED [ 24%]
backend/tests/test_nlp.py::test_normalizer_subjects PASSED               [ 26%]
backend/tests/test_nlp.py::test_normalizer_extract_subjects_from_text PASSED [ 29%]
backend/tests/test_nlp.py::test_normalizer_sittings_and_scores PASSED    [ 31%]
backend/tests/test_nlp.py::test_policy_extractor_rules PASSED            [ 34%]
backend/tests/test_nlp.py::test_document_parser_brochure_row PASSED      [ 36%]
backend/tests/test_nlp.py::test_api_nlp_extract_and_workflow PASSED      [ 39%]
backend/tests/test_predicates.py::test_normalize_subject_name PASSED     [ 41%]
backend/tests/test_predicates.py::test_check_utme_score_satisfied PASSED [ 43%]
backend/tests/test_predicates.py::test_check_utme_score_violated PASSED  [ 46%]
backend/tests/test_predicates.py::test_check_utme_score_indeterminate PASSED [ 48%]
backend/tests/test_predicates.py::test_check_utme_subjects_satisfied PASSED [ 51%]
backend/tests/test_predicates.py::test_check_utme_subjects_missing_compulsory PASSED [ 53%]
backend/tests/test_predicates.py::test_check_olevel_requirements_all_passed PASSED [ 56%]
backend/tests/test_predicates.py::test_check_olevel_requirements_grade_failure PASSED [ 58%]
backend/tests/test_predicates.py::test_check_sittings PASSED             [ 60%]
backend/tests/test_recommender.py::test_compute_faculty_similarity PASSED [ 63%]
backend/tests/test_recommender.py::test_rank_recommendations PASSED      [ 65%]
backend/tests/test_recommender.py::test_generate_explanation_indeterminate PASSED [ 68%]
backend/tests/test_remediation_and_security.py::test_auth_login_success_and_failure PASSED [ 70%]
backend/tests/test_remediation_and_security.py::test_auth_me_endpoint PASSED [ 73%]
backend/tests/test_remediation_and_security.py::test_inspect_rules_correct_programme_and_fields PASSED [ 75%]
backend/tests/test_remediation_and_security.py::test_inspect_rules_invalid_programme_error PASSED [ 78%]
backend/tests/test_remediation_and_security.py::test_hitl_pending_rule_review_and_listing PASSED [ 80%]
backend/tests/test_remediation_and_security.py::test_unauthenticated_approval_and_rejection_blocked PASSED [ 82%]
backend/tests/test_remediation_and_security.py::test_edit_and_approve_rule_workflow PASSED [ 85%]
backend/tests/test_remediation_and_security.py::test_rejected_rules_remain_inactive PASSED [ 87%]
backend/tests/test_remediation_and_security.py::test_duplicate_approval_prevented PASSED [ 90%]
backend/tests/test_remediation_and_security.py::test_approval_without_programme_rejected PASSED [ 92%]
backend/tests/test_remediation_and_security.py::test_rule_cannot_be_attached_to_unrelated_programme PASSED [ 95%]
backend/tests/test_remediation_and_security.py::test_approval_semantic_validation_and_atomicity PASSED [ 97%]
backend/tests/test_remediation_and_security.py::test_student_eligibility_and_candidate_features_remain_functional PASSED [100%]
======================= 41 passed, 3 warnings in 12.14s ========================
```

### 7.2 Static Code Analysis & Linter Verification
- **Python Flake8**: `.venv/bin/flake8 backend/app backend/tests scripts/capture_qa_screenshots.py`  
  **Result**: **0 errors**. Conforms with PEP 8 and 120-character line length limits.
- **Frontend TypeScript Compiler**: `cd frontend && npx tsc --noEmit`  
  **Result**: **0 errors**. Fully typed without unconstrained `any` definitions.
- **Frontend ESLint**: `cd frontend && npm run lint`  
  **Result**: **0 errors, 0 warnings**. Compliant with React 19 and Next.js 16 strict rules.
- **Frontend Production Build**: `cd frontend && npm run build`  
  **Result**: **Compiled successfully in 181ms**. Static routes optimized.

---

## 8. Browser End-to-End Testing & Screenshot Evidence

To ensure complete verification as a Quality Assurance tester, automated browser screenshots (1400x900 viewport) were captured and saved into `docs/chapter4/screenshots/`:

| Screenshot File | UI View & Tested Interaction | Evidence of Successful Remediation |
|---|---|---|
| `docs/chapter4/screenshots/01_rule_inspection_drawer.png` | **Policy Repository: Rule Inspection Drawer** | Slides over cleanly on clicking "Inspect Rules"; shows programme metadata, active statutory rules, condition parameter chips, issuing authority, and verification status badges. |
| `docs/chapter4/screenshots/02_hitl_workbench_queue.png` | **HITL Review Workbench: Verification Queue** | Displays pending extracted rule candidates, raw policy excerpts, citations, extraction confidence bars, status badges, and search/filter controls. |
| `docs/chapter4/screenshots/03_hitl_edit_approve_modal.png` | **HITL Review Workbench: Edit & Approve Modal** | Displays full in-app editing dialog with overrides for target programme, rule type, score, sittings, required subjects, minimum credits, mandatory toggle, and auditor rationale. |
| `docs/chapter4/screenshots/04_candidate_assessment_results.png` | **Candidate Assessment: Eligibility Results** | Shows candidate evaluation breakdown with non-relaxable hard constraint outcomes and explicit policy verification transparency badges. |
| `docs/chapter4/screenshots/05_student_policy_audit_drawer.png` | **Student Results: Policy Audit Drawer** | Displays detailed formal logic rule trace, parameter evaluation, and attributable citation for full student auditability. |

---

## 9. Remaining Operational Limitations & Recommendations

1. **Role-Based Access Control Granularity**: The current security hardening implements a single administrative role (`admin`). While sufficient for the MSc experimental evaluation, multi-tenant university deployment should expand to role-based access control (RBAC) with differentiated permissions (e.g., `DATA_ENTRY_ANALYST`, `POLICY_AUDITOR`, `CHAIR_OF_ADMISSIONS`).
2. **Automated Ingestion of Phase 2B Verified Corpus**: The 50 official passages verified in Phase 2B (`docs/chapter4/passage_provenance_audit.csv`) should now be systematically passed through the newly hardened HITL pipeline to transition candidate rules from `PROVISIONAL` to `VERIFIED`.
3. **Session Revocation Mechanism**: JWT bearer tokens currently rely on expiration-time revocation (120 minutes). In high-concurrency production settings, a token revocation blocklist (via Redis or database) would provide immediate invalidation on logout.

---

## 10. Audit Sign-Off

The application remediation, HITL workflow repair, and security hardening required under Phase 2C have been implemented, tested, and verified. The codebase is now technically sound, secure, accessible, and ready for empirical experimentation in Phase 3.

