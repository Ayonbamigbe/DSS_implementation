# Dataset Reconciliation and Provenance Audit Report

**Project:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Candidate:** MSc Software Engineering Dissertation  
**Stage:** Phase 3.1 — Dataset Reconciliation (Chapter Four, Section 4.1.2)  
**Date:** November 2026  
**Status:** Working Reconciliation (`PENDING_INDEPENDENT_REVIEW`)  

---

## 1. Executive Summary

During the Phase 3 implementation, an independent review identified discrepancies between two dataset files present in `data/gold_standard/`:
1. `nlp_policy_corpus_50_passages.json` (Version `1.0.0-draft`)
2. `nlp_policy_corpus_verified_working.json` (Version `1.1.0-audited`)

This report provides a systematic comparison between the two datasets, resolves the constraint count discrepancy, establishes a canonical versioned dataset (`nlp_policy_corpus_v1_1_working.json`), and documents the exact provenance of all 50 admission policy passages.

---

## 2. Dataset Version Comparison & Checksums

| Dataset Identifier | File Path | Version Tag | Total Passages | Total Entities | Total Rules | SHA-256 Checksum |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **Original Draft Corpus** | `data/gold_standard/nlp_policy_corpus_50_passages.json` | `1.0.0-draft` | 50 | 578 | 144 | `262d66b12cc572ac7fd1dc6d5b5a40116baa7b568a44eab6b9fb779aa2b1f209` |
| **Audited Working Corpus** | `data/gold_standard/nlp_policy_corpus_verified_working.json` | `1.1.0-audited` | 50 | 578 | 147 | `9bfd210f66665f5ad6b49fba3b4fc3454521ed736e18c5b142f4fcde2cce4934` |
| **Canonical Working Corpus** | `data/gold_standard/nlp_policy_corpus_v1_1_working.json` | `1.1.0-working-reconciled` | 50 | 578 | 147 | `c164b8dbf7300804295ea52393c1144b04bdcc2663c74556a8153f34386c0a0d` |

---

## 3. Discrepancy Analysis

A systematic field-by-field audit across all 50 passages identified the following findings:

### 3.1 Total Entities Match Exactly (578 Entities)
Every entity label, token span (`start_char`, `end_char`), and token text matches identically between the two versions. There are no missing, modified, or extraneous entity annotations.

### 3.2 Missing Constraints in EX_043
The 3-rule discrepancy between the original draft (144 rules) and the audited dataset (147 rules) originates exclusively from passage `EX_043`:

- **Passage Text (`EX_043`):**
  > *"Minimum UTME score of 210. Five credits in English Language, Mathematics, Biology, Chemistry and Physics at not more than two sittings."*
- **Institution:** Ahmadu Bello University (ABU Zaria)
- **Programme:** Veterinary Medicine (DVM)
- **Source Document:** `SRC_DB_014` (ABU Undergraduate Prospectus & Faculty of Veterinary Medicine Entry Standards)

#### Discrepancy Detail:
- In `nlp_policy_corpus_50_passages.json`, `EX_043` had an empty array for `structured_reference_rules: []`.
- In `nlp_policy_corpus_verified_working.json`, the three explicit statutory requirements were completed:
  1. `UTME_SCORE`: Criterion `MIN_SCORE`, Operator `GTE`, Target Value `{"min_score": 210}`.
  2. `OLEVEL_COMPULSORY`: Criterion `COMPULSORY_SUBJECTS`, Operator `SUBSET_OF`, Target Value `{"compulsory_subjects": ["English Language", "Mathematics", "Biology", "Chemistry", "Physics"], "min_credits": 5}`.
  3. `OLEVEL_SITTINGS`: Criterion `MAX_SITTINGS`, Operator `LTE`, Target Value `{"max_sittings": 2}`.

#### Impact on Experimental Evaluation:
In Phase 3's sequential split (`EX_001`–`EX_035` Train, `EX_036`–`EX_050` Test):
- `EX_043` is situated in the **held-out test split**.
- In the draft dataset, the test set contained only 18 reference rules.
- In the reconciled dataset, the test set contains 21 reference rules.
- Evaluating a model against an empty reference rule set falsely inflated False Positives and produced distorted rule recall figures.

### 3.3 Passage-Level Provenance Audit Fields
All 50 passages in `1.1.0-working-reconciled` now incorporate structured `provenance_audit` objects specifying:
- `source_id`: Canonical catalog identifier (e.g. `SRC_DB_011`, `SRC_DB_012`, `SRC_DB_001`).
- `verified_document_title`: Full official publication title.
- `official_url`: Canonical public URL of the issuing authority.
- `verified_section`: Section heading, page number, or table locator.
- `quotation_match_status`: `EXACT_OFFICIAL_TEXT` vs. `PARAPHRASED_SUMMARY`.
- `verification_status`: `VERIFIED_SUBSTANTIVELY_SUPPORTED` vs. `PROVISIONAL`.

---

## 4. Dataset Governance Decision

1. **Preservation:** The original `nlp_policy_corpus_50_passages.json` is preserved unmodified in the repository to maintain historical traceability and auditability.
2. **Canonical Working Selection:** `nlp_policy_corpus_v1_1_working.json` is designated as the active working corpus for Phase 3.1 and subsequent Chapter Four experiments.
3. **No Phantom Approvals:** The dataset status is explicitly designated as:
   `annotation_status: "PENDING_INDEPENDENT_REVIEW"`.
   Neither dataset is claimed to have received external human multi-annotator sign-off. All reported metrics remain **exploratory pilot evaluations**.
