# Chrome Policy Source Audit — Evidence Status (2026-11-07)

**Dataset:** `docs/chapter4/reviewer_access/policy_review_50.csv`  
**Browser log:** `docs/chapter4/reviewer_access/chrome_check_results.csv`  
**Merged review + browser evidence:** `docs/chapter4/reviewer_access/policy_review_with_browser_evidence.csv`

## Counts computed from saved run

| Outcome | Count | Interpretation |
|---|---:|---|
| Browser error | 23 | DNS, certificate or other navigation failure |
| HTTP error | 11 | 4xx/5xx responses, including invalid paths |
| Authentication required | 10 | Login required; access not established |
| Authentication/forbidden | 3 | HTTP 401/403; access not established |
| Readable HTML captured | 3 | Webpage readable; may be only a homepage |
| **Total evaluated passages** | **50** | 18 distinct cited URLs |

**Literal text matches: 0.** Three passages had readable page text but no exact passage match; 47 were not testable for exact match. Paraphrased passages can legitimately lack verbatim text matches, but require an original source passage or table for substantive checking.

**Human review status:** Original researcher review remains pending for all 50. Independent expert approval remains absent. No row is thereby qualified as independently verified.

## Material discrepancy: national 2025/2026 university benchmark

- **EX_036** claims the 2025/2026 national minimum university UTME benchmark was **140**.
- JAMB's published **14 July 2025 JAMBulletin, page 13**, states **150** for universities in the 2025/2026 cycle, contrasting it with **140** in 2024.
- Primary source: https://www.jamb.gov.ng/Bulletin/2025/JAMBulletin_14-07-2025.pdf
- Independent government summary: https://fmino.gov.ng/fg-mandates-integrity-age-limit-and-sanctions-2025-tertiary-admissions-policy-unveiled/
- **Action:** Flag EX_036 for correction and reannotation; do not silently change the frozen pilot benchmark or reuse its prior scores as corrected scores.

## Confirmed accessible primary source example

The University of Ibadan published an actual **2025/2026 Admission Exercise: Cut Off Marks** document:
https://admissions.ui.edu.ng/uploadedfilefolder/2025-26_UI_admission_cutoff_marks.pdf

The publication contains **merit/catchment/ELDS aggregate screening scores**, distinct from raw UTME scores out of 400. For instance the publication gives Medicine and Surgery's *merit* value as **78.875**. Do not directly compare or substitute this with the draft corpus's separately described UTME score of 280; the measures use different scales and must be verified independently.

## Research disposition and next step

1. Preserve the original 50-passage draft and historical exploratory model outputs.
2. Mark source evidence as **unverified** unless a policy statement is checked against an attributable official document, correct year, page/table and programme.
3. Build a smaller, explicitly sourced verified corpus as evidence becomes available; do not fill it with fabricated excerpts.
4. Run a corrected NLP evaluation once the reference corpus is genuinely reviewed by the researcher; disclose that independent expert approval was unavailable.
5. Continue controlled software and eligibility tests separately using independently derived labels (synthetic candidate profiles are acceptable where policies are real and labels are transparent).

**Important:** Website availability, browser screenshots, literal text matches, and reviewer attestations do not substitute for independent academic expert review. Reporting limitations honestly is essential.
