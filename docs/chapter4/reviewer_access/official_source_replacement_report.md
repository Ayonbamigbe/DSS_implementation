# Official admission-source replacement research — 50 passages

**Date:** 7 November 2026  
**Source:** Official JAMB, university and (for WAEC grading context) secondary qualification-authority publications.  
**Scope:** Source discovery and preliminary claim-to-source checking, **not** human expert approval.  
**Full inventory:** `docs/chapter4/reviewer_access/official_source_replacements_50.csv` (50 passage-level records)

## Key source documents

| Source | Official URL | Strongest supported use |
|---|---|---|
| UNILAG 2025/2026 requirements | https://unilag.edu.ng/wp-content/uploads/2025/05/2025-2026-Admission-Requirement-New-UPDATED.pdf | Faculty-by-faculty, programme-specific subject / O-Level requirements |
| UI 2025/2026 screening announcement | https://ui.edu.ng/news/post-utme-direct-entry-screening-prospective-candidates-20252026-admission-exercise | General minimum screening conditions and College of Medicine / Pharmacy sitting restriction |
| UI 2025/26 aggregate selection cutoff PDF | https://admissions.ui.edu.ng/uploadedfilefolder/2025-26_UI_admission_cutoff_marks.pdf | **Screening aggregate** by programme, not UTME raw score; never conflate |
| ABU Student Handbook 2025/2026 | https://abu.edu.ng/wp-content/uploads/2026/06/ABU-Student-Handbook-for-the-2025-2026-Session.pdf | General institutional rules; programme-specific scores/waivers not demonstrated |
| OAU 2025 admission screening | https://oauife.edu.ng/oau-2025-admission-screening-exercise-for-utme-and-direct-entry-candidates/ | General OAU screening application threshold, not departmental cutoff |
| BUKAT 2025 programme score table | https://mybuk2.buk.edu.ng/bukat2025/eligibility.php | Programme-specific raw UTME application thresholds |
| FUT Minna 2025/26 score table | https://eportal.futminna.edu.ng/upase_screening/cut_off_new22.html | Programme-specific raw UTME screening thresholds |
| FUT Minna 2025/26 screening notice | https://futminna.edu.ng/2025-2026-pre-admission-screening-exercise-2025-utme-de/ | General requirements and programme details |
| JAMB 14 July 2025 bulletin | https://www.jamb.gov.ng/Bulletin/2025/JAMBulletin_14-07-2025.pdf | **150** minimum university benchmark for 2025/26 (national, not specific programme) |
| JAMB FAQ | https://jamb.gov.ng/FAQ | **16 years by 30 September 2025** age rule |
| JAMB official IBASS | https://eligibility.jamb.gov.ng/ | Institution and programme subject combinations; current cycle may differ |

Other institution-owned pages are in the CSV for Covenant University, UNN, UNIBEN and JAMB subject brochures.

## Priority corrections before altering the gold corpus

| Draft ID | Problem and official support |
|---|---|
| EX_010 — BUK Radiography | Draft UTME **220** versus 2025 BUKAT **190**: https://mybuk2.buk.edu.ng/bukat2025/eligibility.php |
| EX_019 — FUT Minna Telecommunication Engineering | Draft UTME **190** versus 2025 FUT Minna **170**: https://eportal.futminna.edu.ng/upase_screening/cut_off_new22.html |
| EX_036 — JAMB 2025 national benchmark | Draft university minimum **140**, JAMB bulletin **150**; draft age deadline 31 August, JAMB FAQ **30 September 2025**: https://www.jamb.gov.ng/Bulletin/2025/JAMBulletin_14-07-2025.pdf and https://jamb.gov.ng/FAQ |
| EX_021 — UNILAG Computer Science | Draft makes Chemistry mandatory; official 2025 UTME allows Chemistry **or Biology** as fourth subject and similar O-Level option: https://unilag.edu.ng/wp-content/uploads/2025/05/2025-2026-Admission-Requirement-New-UPDATED.pdf |
| EX_027 — UNILAG Law | Draft mandatory UTME Literature and one-sitting claim not established; official says English + any 3 approved Arts/Social Sciences: https://unilag.edu.ng/wp-content/uploads/2025/05/2025-2026-Admission-Requirement-New-UPDATED.pdf |
| EX_031 — UNILAG Accounting | Financial Accounting is one option, **not mandatory** in the official UTME fourth subject and O-Level fifth subjects list: https://unilag.edu.ng/wp-content/uploads/2025/05/2025-2026-Admission-Requirement-New-UPDATED.pdf |
| EX_040 — UNILAG Architecture | Original omits material art/drawing O-Level options/requirements: https://unilag.edu.ng/wp-content/uploads/2025/05/2025-2026-Admission-Requirement-New-UPDATED.pdf |
| EX_044 — UNILAG Building | Official fifth O-Level elective limited to specific subjects; draft 'any other' too broad: https://unilag.edu.ng/wp-content/uploads/2025/05/2025-2026-Admission-Requirement-New-UPDATED.pdf |
| EX_047 — UNILAG Political Science | Official subject options narrower than generic 'any social science' draft: https://unilag.edu.ng/wp-content/uploads/2025/05/2025-2026-Admission-Requirement-New-UPDATED.pdf |
| EX_033 — Covenant Accounting | Official departmental page provides multiple choices rather than mandatory Financial Accounting. **2025 policy version unknown**: https://acc.covenantuniversity.edu.ng/index.php/study |
| EX_023 — Covenant MIS | Available prospectus is explicitly **2026**, not a valid source of 2025/26 rules. Draft and current subject requirements may differ: https://storage.covenantuniversity.edu.ng/wp-content/uploads/2026/04/2026-Undergraduate-Prospectus.pdf |

## Research-protocol cautions

1. Existing strings like `VERIFIED_SUBSTANTIVELY_SUPPORTED` in the old audit did not correspond to externally inspectable, approved line-by-line records. Do **not** automatically convert them into independently verified source rows.
2. Many old "cutoff" numbers mixed raw UTME (0–400), national minimum, screening registration minimum and institutional *aggregate merit scores*. They must be kept separate.
3. Official programme-page availability alone does not validate a 2025/26 policy when the year is unspecified or different.
4. Source URLs are linked for review, but live availability may vary with authentication, network DNS, TLS certificate configuration and later institutional changes.
5. No source links alone satisfy expert annotation agreement; leave researcher sign-off pending until someone actually checks the specific rule and captures page/table evidence.

## Integration plan for Antigravity

- Keep old corpus `data/gold_standard/nlp_policy_corpus_v1_1_working.json` and prior EXP-01 predictions **unchanged as historical exploratory artifacts**.
- Import 50-row mapping into the local researcher review workbook/Google Sheets.
- Open the primary official source, inspect the relevant programme table or published policy, and record the correct clause, programme, publication cycle and page. For all conflicting cases, **correct the original requirements and structured rule values, then reannotate spans/relation targets**.
- Export a distinct **new versioned research-verified corpus** containing only actually confirmed items, with evidence references and new dataset hash, once review is performed.
- Do not rerun old score reports under the new corpus without proper retraining/splitting. Controlled eligibility fixtures that cite unsupported programme cutoffs need to be relabelled as **synthetic test fixtures**, not as official regulations.
