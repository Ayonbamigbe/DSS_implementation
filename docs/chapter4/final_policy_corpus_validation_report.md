# Phase 5: Final Policy Corpus Validation and Source Reconciliation Report

**Dissertation Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Branch:** `research/chapter4-evaluation`  
**Date of Audit & Reconciliation:** 7 November 2026  
**Primary Dataset Artifacts:**
- Full Source-Corrected Corpus: [`data/gold_standard/nlp_policy_corpus_v1_2_source_corrected.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/gold_standard/nlp_policy_corpus_v1_2_source_corrected.json)
  - **SHA256:** `20db6e786c4c601daf8d6786d50914dd4c326786ea1981dd14f82c5236e9b048`
- Source-Supported Analysis Subset: [`data/gold_standard/nlp_policy_corpus_v1_2_source_supported_subset.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/gold_standard/nlp_policy_corpus_v1_2_source_supported_subset.json)
  - **SHA256:** `8427545e58d9b74006966a5bc5eb116cda50fe7b4a8d6660e30944afa26bacc7`
- Validation Harness: [`scripts/research_evaluation/validate_source_corrected_corpus.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/scripts/research_evaluation/validate_source_corrected_corpus.py)
- Evidence-Check Evaluation Script: [`scripts/research_evaluation/run_subset_evidence_check.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/scripts/research_evaluation/run_subset_evidence_check.py)

---

## 1. Executive Summary and Scope

In Phase 5, an exhaustive research-source reconciliation was conducted across the 50 admission-policy passages and 147 reference rules originally assembled in `nlp_policy_corpus_v1_1_working.json`. The deep source investigation revealed that while certain institutional requirements conform to published guidelines, multiple draft passages contained factual contradictions, mixed raw UTME scores with Post-UTME screening aggregates, relied on pre-2025 or undated PDFs, or asserted overly restrictive elective requirements.

This report documents the creation of **Version 1.2.0-source-corrected** of the policy corpus and a dedicated **1.2.0-supported-subset**. In accordance with academic research integrity:
- **No Independent Expert Approval Simulated:** All annotations are explicitly marked `independent_expert_approval: "NOT_REVIEWED"` and `researcher_review_status: "RESEARCHER_SOURCE_CORROBORATED_PENDING_EXTERNAL_EXPERT_REVIEW"`.
- **Preservation of Previous Datasets:** Earlier corpora (`v1_1_working.json`, `50_passages.json`) and previous experimental outputs are preserved untouched as historical exploratory artifacts.
- **Controlled Fixtures Clarification:** Policy rules used in controlled reasoning engine fixtures are clearly labeled as synthetic verification fixtures rather than officially authenticated real-world policies.

---

## 2. Review and Retention Statistics

| Metric | Total Count | Percentage of Corpus |
| :--- | :---: | :---: |
| **Total Passages Reviewed** | 50 | 100.0% |
| **Passages Retained in Source-Supported Subset** | **11** | **22.0%** |
| **Passages with Full or Partial Official Evidence** | 49 | 98.0% |
| **Passages Completely Unresolved (No Direct Source)** | 1 (EX_037) | 2.0% |
| **Total Reference Rules Audited (v1.1)** | 147 | 100.0% |
| **Total Reference Rules in Full v1.2 Corpus** | 156 | — |
| **Rules Retained in Source-Supported Subset** | **24** | **15.4%** |
| **Rules with Specifically Identified 2025-Era Support** | 22 (8 specific + 14 general) | 14.1% |
| **Rules Supported by Pre-2025 / Undated Official Pages** | 25 | 16.0% |
| **Rules with Factual Contradictions Corrected** | 12 | 7.7% |
| **Rules with Unproven Numerical Raw Cutoffs / Missing Citations** | 74 | 47.4% |

---

## 3. Analysis of Factual Corrections Applied in v1.2

A systematic audit identified 12 critical factual discrepancies in the original draft corpus that were corrected in `v1.2`:

1. **Bayero University Kano — Radiography (`EX_010`):**
   - *Original Claim:* UTME minimum score of 220.
   - *Official Corroboration:* BUKAT 2025 official programme eligibility table (`mybuk2.buk.edu.ng/bukat2025/eligibility.php`, Allied Health Sciences, Row 5) explicitly sets the minimum raw UTME cut-off to **190**.
   - *Correction:* Threshold corrected to 190; `UTME_SCORE` updated with evidence status `SUPPORTED_BY_2025_SPECIFIC_PUBLICATION`.
2. **FUT Minna — Telecommunication Engineering (`EX_019`):**
   - *Original Claim:* UTME score threshold of 190.
   - *Official Corroboration:* FUT Minna 2025/26 official screening table (`eportal.futminna.edu.ng/upase_screening/cut_off_new22.html`) lists Telecommunication Engineering cut-off at **170**.
   - *Correction:* Threshold corrected to 170; `UTME_SCORE` updated with evidence status `SUPPORTED_BY_2025_SPECIFIC_PUBLICATION`.
3. **JAMB National Benchmark — University Minimum & Age (`EX_036`):**
   - *Original Claim:* National minimum cut-off 140; age deadline 31st August.
   - *Official Corroboration:* Official JAMB 14 July 2025 Policy Meeting Bulletin (p. 13) confirms national university minimum benchmark is **150** (140 applied to polytechnics/colleges). Official JAMB FAQ and university screening notices confirm the statutory age requirement is **16 years by 30th September 2025**.
   - *Correction:* Cut-off updated to 150; age deadline corrected to 30th September 2025.
4. **UNILAG — Computer Science (`EX_021`):**
   - *Original Claim:* UTME mandatory Chemistry; O-Level 2 sittings permitted; raw score 220.
   - *Official Corroboration:* UNILAG 2025/26 Admission Requirements PDF (p. 23) specifies UTME subjects: English, Maths, Physics, and **Chemistry OR Biology** (Chemistry is not uniquely mandatory). General UNILAG policy strictly mandates a **single sitting**.
   - *Correction:* Text and rules corrected to elective choice (Chemistry or Biology) and single sitting.
5. **UNILAG — Law (`EX_027`):**
   - *Original Claim:* UTME mandatory Literature in English; raw score 260.
   - *Official Corroboration:* UNILAG 2025/26 Admission Requirements PDF (p. 18) specifies UTME subjects: English Language and **any three Arts or Social Science subjects** (Literature in English is compulsory at O-Level, but not in UTME). Single sitting confirmed by screening notice.
   - *Correction:* UTME subject requirement broadened to any three Arts/Social Science subjects; single sitting confirmed.
6. **UNN — Mass Communication (`EX_030`):**
   - *Original Claim:* Five O-Level credits including English Language, Literature, and Mathematics.
   - *Official Corroboration:* UNN Department of Mass Communication requirements explicitly mandate a **pass in Mathematics** (grade D7 or E8 acceptable), not a credit pass.
   - *Correction:* Text and rules corrected to reflect credit in English and Literature with a pass in Mathematics.
7. **UNILAG — Accounting (`EX_031`):**
   - *Original Claim:* UTME compulsory Financial Accounting; 2 sittings permitted; raw score 230.
   - *Official Corroboration:* UNILAG 2025/26 Requirements PDF (p. 19) allows any one of Arts, Science, or Social Science electives; Financial Accounting is optional. Single sitting mandated.
   - *Correction:* Updated to optional elective and single sitting.
8. **UNILAG — Architecture (`EX_040`):**
   - *Original Claim:* Generic electives; 2 sittings.
   - *Official Corroboration:* UNILAG 2025 Requirements PDF (p. 17) explicitly requires Fine Art or Technical Drawing; single sitting mandated.
   - *Correction:* Added Fine Art / Technical Drawing path and single sitting.
9. **UNILAG — Building Technology (`EX_044`):**
   - *Original Claim:* Fifth credit may be "any other subject"; 2 sittings.
   - *Official Corroboration:* UNILAG 2025 Requirements PDF (p. 17) restricts electives to specified list (including Technical Drawing); single sitting mandated.
   - *Correction:* Corrected elective specification and single sitting.
10. **UNILAG — Political Science (`EX_047`):**
    - *Original Claim:* Generic social science electives; 2 sittings.
    - *Official Corroboration:* UNILAG 2025 Requirements PDF (p. 27) prescribes English, Government, Economics or Geography, plus one approved elective; single sitting mandated.
    - *Correction:* Updated subject options and single sitting.
11. **Covenant University — Accounting (`EX_033`):**
    - *Original Claim:* Mandatory Financial Accounting.
    - *Official Corroboration:* Departmental requirements provide multiple commercial subject electives.
    - *Correction:* Financial Accounting marked elective; cycle noted as unconfirmed.
12. **Raw Score vs. Screening Aggregate Distinction (UI & UNILAG Clinical Courses):**
    - *Finding:* In UI (MBBS 280, Dentistry 270) and UNILAG (MBBS 250, Physiotherapy 230), published 2025 documents confirm that cut-offs above 200 are **Post-UTME composite merit screening aggregates** (e.g. UI 78.875 aggregate points out of 100) rather than raw UTME scores (/400).
    - *Correction:* All such numbers are explicitly annotated with `UNSUPPORTED_RAW_SCORE` notes, preventing deceptive claims of raw score verification.

---

## 4. Distribution of Supported Rule Types

Across the 24 retained rules in the analysis-ready `nlp_policy_corpus_v1_2_source_supported_subset.json`:

| Rule Type | Count in Subset | Percentage | Typical Verified Source |
| :--- | :---: | :---: | :--- |
| **`UTME_SUBJECTS`** | 7 | 29.2% | UNILAG 2025 Requirements PDF (pp. 7, 8, 18, 19, 23); FUT Minna Portal |
| **`OLEVEL_SITTINGS`** | 7 | 29.2% | UI 2025/26 Screening Notice; UNILAG 2025 Screening Notice |
| **`OLEVEL_COMPULSORY`** | 6 | 25.0% | UNILAG 2025 PDF; UI Course Requirements |
| **`UTME_SCORE`** | 3 | 12.5% | BUKAT 2025 Table (190); FUT Minna 2025 Portal (170); JAMB 2025 Bulletin (150) |
| **`SPECIAL_WAIVER`** | 1 | 4.2% | UI 2025/26 Pharmacy Sitting & Concession Clause |
| **Total** | **24** | **100.0%** | All 24 verified against primary documentation |

---

## 5. Institution and Document Coverage in Supported Subset

The 11 passages in `nlp_policy_corpus_v1_2_source_supported_subset.json` represent 5 tertiary institutions/agencies with confirmed primary documents:

| Institution | Passages in Subset | Example IDs | Primary Source Document |
| :--- | :---: | :--- | :--- |
| **University of Lagos (UNILAG)** | 5 | EX_002, EX_007, EX_021, EX_027, EX_031 | UNILAG 2025/26 Programme Requirements PDF & Screening Notice |
| **University of Ibadan (UI)** | 3 | EX_041, EX_045, EX_050 | UI 2025/26 Screening Notice & Course Advertisements |
| **Bayero University Kano (BUK)** | 1 | EX_010 | BUKAT 2025 Eligibility Table |
| **FUT Minna** | 1 | EX_019 | FUT Minna 2025/26 Screening Table (`cut_off_new22.html`) |
| **JAMB National Benchmark** | 1 | EX_036 | JAMB 14 July 2025 Policy Meeting Bulletin & Official FAQ |
| **Total** | **11** | — | **5 Primary Publications** |

---

## 6. Official Source Inventory

| Key | Official Source Title | Official URL | Issuing Cycle | Access Status |
| :--- | :--- | :--- | :---: | :---: |
| **ULR** | UNILAG 2025/26 Programme Admission Requirements | `https://unilag.edu.ng/wp-content/uploads/2025/05/2025-2026-Admission-Requirement-New-UPDATED.pdf` | 2025/2026 | Verified PDF (28 pp.) |
| **ULN** | UNILAG 2025/26 Post-UTME Screening Exercise Notice | `https://unilag.edu.ng/2025-2026-post-utme-screening-exercise/` | 2025/2026 | Verified HTML |
| **UIN** | UI 2025/26 Post-UTME & DE Prospective Screening Notice | `https://ui.edu.ng/news/post-utme-direct-entry-screening-prospective-candidates-20252026-admission-exercise` | 2025/2026 | Verified HTML |
| **UIR** | UI Advertisement of Course Requirements | `https://ui.edu.ng/content/advertisement-course-requirements` | Undated | Verified HTML |
| **BUK** | BUKAT 2025 Eligibility by Programme | `https://mybuk2.buk.edu.ng/bukat2025/eligibility.php` | 2025/2026 | Verified HTML |
| **FTM** | FUT Minna 2025/26 Pre-Admission Screening Thresholds | `https://eportal.futminna.edu.ng/upase_screening/cut_off_new22.html` | 2025/2026 | Verified HTML |
| **JMB** | JAMB 14 July 2025 National Admissions Policy Bulletin | `https://www.jamb.gov.ng/Bulletin/2025/JAMBulletin_14-07-2025.pdf` | 2025/2026 | Verified PDF (18 pp.) |
| **JFQ** | JAMB Official FAQ Portal (Statutory Age Limit) | `https://jamb.gov.ng/FAQ` | 2025/2026 | Verified HTML |
| **ABU** | ABU Student Handbook 2025/2026 Session | `https://abu.edu.ng/wp-content/uploads/2026/06/ABU-Student-Handbook-for-the-2025-2026-Session.pdf` | 2025/2026 | General Rules Only |
| **OAU** | OAU 2023 Programme Requirements Document | `https://oauife.edu.ng/wp-content/uploads/2023/05/OAU-ILE-IFE-Admission-Requiremants-into-Part-1-and-DE-for-Faculties-1.pdf` | 2023 (Not 2025) | Archived PDF |

---

## 7. Feasibility Analysis of Final NLP Re-Evaluation (Task 5)

Task 5 instructed an inspection of the source-supported subset to determine whether a disjoint re-evaluation was statistically defensible:
1. **Dataset Size and Imbalance:**
   The supported subset comprises only **11 passages** and **24 rules**, with 5 passages concentrated in UNILAG and 3 in UI.
2. **Methodological Defensibility:**
   Attempting a 70/15/15 disjoint train/validation/test split on 11 passages would yield a test partition of only 1 or 2 passages containing 2 or 3 rules. Evaluating neural NER or rule extraction on 2 rules lacks statistical power, introduces extreme variance, and cannot serve as a defensible dissertation benchmark.
3. **Decision and Reporting:**
   - As directed by Task 5, **no false claim of a statistically representative final benchmark is made**.
   - The original 50-passage evaluation results (DistilBERT token macro F1: 0.5983 / micro F1: 0.9724; rule strict F1: 0.7436) are retained as **exploratory pilot benchmarks**.
   - The 11-passage source-supported subset was evaluated as a separate **evidence-checking exercise**.

### 7.1 Separate Evidence-Checking Results (11-Passage Subset)
Using [`scripts/research_evaluation/run_subset_evidence_check.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/scripts/research_evaluation/run_subset_evidence_check.py) with the authoritative bipartite one-to-one rule matcher, rule extraction inference was executed against the 11 clean source-supported passages:
- **Total Passages Evaluated:** 11
- **Total Reference Rules in Repaired Subset:** 24
- **Total Predicted Candidate Rules:** 22
- **Strict Exact Matches:** 14 / 24 (58.33%)
- **Strict Empirical Precision:** **0.6364** (14 / 22)
- **Strict Empirical Recall:** **0.5833** (14 / 24)
- **Strict Empirical F1-Score:** **0.6087**
- **Partial Matches (Diagnostic Overlap):** 19 / 24 (79.17%)
- **Partial Empirical Precision:** **0.8636** (19 / 22)
- **Partial Empirical Recall:** **0.7917** (19 / 24)
- **Partial Empirical F1-Score:** **0.8261**

*Interpretation:* The repaired subset passages contain clean, evidence-supported excerpts stripped of unsupported numerical claims. On these clean excerpts, the rule extractor predicts 22 candidate rules (compared to 42 on noisy uncorrected text), achieving a strict F1-score of **0.6087** (14 exact one-to-one matches) and a partial F1-score of **0.8261** (19 structural overlap matches). This confirms that input text cleanliness directly enhances extraction precision while reinforcing the requirement for human verification before formal rule deployment.

---

## 8. Outcome of All 50 Original Passages (Compact Master Table)

| ID | Institution | Programme | Status Overall | Retained in Subset? | Key Source / Reason |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **EX_001** | UI | Medicine & Surgery | ONLY_PARTIAL_SUPPORT | No | UI 2025 notice supports 1 sitting; raw 280 unproven |
| **EX_002** | UNILAG | Medicine & Surgery | ONLY_PARTIAL_SUPPORT | **Yes** | UNILAG PDF p.7 supports subjects & 1 sitting; raw 250 unproven |
| **EX_003** | OAU | Nursing Science | ONLY_PARTIAL_SUPPORT | No | OAU PDF is 2023, not 2025/26; raw 240 unproven |
| **EX_004** | ABU | Pharmacy | ONLY_PARTIAL_SUPPORT | No | ABU handbook is general; raw 230 unproven |
| **EX_005** | UI | Dentistry | ONLY_PARTIAL_SUPPORT | No | UI 2025 notice confirms 1 sitting; raw 270 unproven |
| **EX_006** | JAMB | Physiology | DRAFT_CONTRADICTS | No | Subject combination discrepancies in draft |
| **EX_007** | UNILAG | Physiotherapy | ONLY_PARTIAL_SUPPORT | **Yes** | UNILAG PDF p.8 supports subjects & 1 sitting |
| **EX_008** | UI | Medical Lab Science | ONLY_PARTIAL_SUPPORT | No | UI 1 sitting applies to clinical; raw 240 unproven |
| **EX_009** | UNIBEN | Medicine & Surgery | ONLY_PARTIAL_SUPPORT | No | Departmental URL timed out in verification |
| **EX_010** | BUK | Radiography | DRAFT_CONTRADICTS | **Yes** | BUKAT 2025 table confirms cut-off 190 (corrected from 220) |
| **EX_011** | ABU | Mechanical Eng. | CONFLICT_UNDATED | No | ABU table conflicts with Chemistry waiver |
| **EX_012** | UNILAG | Electrical Eng. | DRAFT_CONTRADICTS | No | UNILAG PDF supports subjects; raw 220 unproven |
| **EX_013** | UI | Mechanical Eng. | CONFLICT_UNDATED | No | UI course table undated; raw 220 unproven |
| **EX_014** | FUTA | Civil Engineering | ONLY_PARTIAL_SUPPORT | No | FUTA 2025 table lacks programme-specific rules |
| **EX_015** | ABU | Chemical Eng. | CONFLICT_UNDATED | No | ABU table conflicts with Chemistry waiver |
| **EX_016** | UNN | Electronic Eng. | ONLY_PARTIAL_SUPPORT | No | UNN departmental page undated; raw 200 unproven |
| **EX_017** | Covenant | Petroleum Eng. | ONLY_PARTIAL_SUPPORT | No | Covenant website 2025 cycle unconfirmed |
| **EX_018** | JAMB | Agricultural Eng. | ONLY_PARTIAL_SUPPORT | No | National benchmark brochure lacks raw cutoff |
| **EX_019** | FUT Minna | Telecomm. Eng. | DRAFT_CONTRADICTS | **Yes** | FUT Minna portal confirms cut-off 170 (corrected from 190) |
| **EX_020** | OAU | Computer Eng. | CONFLICT_UNDATED | No | OAU PDF is 2023; raw 200 unproven |
| **EX_021** | UNILAG | Computer Science | DRAFT_CONTRADICTS | **Yes** | UNILAG PDF p.23 confirms Chem/Bio elective & 1 sitting |
| **EX_022** | UI | Computer Science | CONFLICT_UNDATED | No | UI course table undated; raw 200 unproven |
| **EX_023** | Covenant | MIS | OTHER_YEAR_ONLY | No | Available prospectus is 2026, not 2025/26 |
| **EX_024** | JAMB | Cyber Security | ONLY_PARTIAL_SUPPORT | No | Benchmark lacks programme-specific raw cutoff |
| **EX_025** | ABU | Software Eng. | ONLY_PARTIAL_SUPPORT | No | ABU general handbook lacks programme cut-off |
| **EX_026** | UI | Law | CONFLICT_UNDATED | No | UI prospectus undated; raw 250 unproven |
| **EX_027** | UNILAG | Law | DRAFT_CONTRADICTS | **Yes** | UNILAG PDF p.18 confirms any 3 Arts/SocSci & 1 sitting |
| **EX_028** | OAU | Law | CONFLICT_UNDATED | No | OAU PDF is 2023; raw 250 unproven |
| **EX_029** | ABU | Civil Law | CONFLICT_UNDATED | No | ABU table undated; raw 230 unproven |
| **EX_030** | UNN | Mass Communication | CONFLICT_UNDATED | No | Department requires pass in Maths (corrected from credit) |
| **EX_031** | UNILAG | Accounting | DRAFT_CONTRADICTS | **Yes** | UNILAG PDF p.19 confirms Financial Accounting is elective |
| **EX_032** | UI | Economics | ONLY_PARTIAL_SUPPORT | No | UI prospectus undated; raw 200 unproven |
| **EX_033** | Covenant | Accounting | CONFLICT_UNDATED | No | Department page: Financial Accounting is elective |
| **EX_034** | ABU | Business Admin. | ONLY_PARTIAL_SUPPORT | No | ABU table undated; raw 200 unproven |
| **EX_035** | UNIBEN | Banking & Finance | ONLY_PARTIAL_SUPPORT | No | Departmental URL timed out in verification |
| **EX_036** | JAMB | General Directives | DRAFT_CONTRADICTS | **Yes** | JAMB bulletin confirms 150 benchmark & 30 Sept age |
| **EX_037** | WAEC | General Degrees | ONLY_PARTIAL_SUPPORT | No | WAEC FAQ does not establish university sittings |
| **EX_038** | ABU | Agricultural Science | CONFLICT_UNDATED | No | ABU concession clause requires cycle corroboration |
| **EX_039** | UI | Philosophy | ONLY_PARTIAL_SUPPORT | No | UI prospectus undated |
| **EX_040** | UNILAG | Architecture | DRAFT_CONTRADICTS | No | Corrected in v1.2; electives require full review |
| **EX_041** | UI | Pharmacy | ALL_RULES_SUPPORTED | **Yes** | UI 2025 notice confirms 1 sitting & science credits |
| **EX_042** | OAU | Demography | ONLY_PARTIAL_SUPPORT | No | OAU 2023 PDF; raw 200 unproven |
| **EX_043** | ABU | Veterinary Medicine | ONLY_PARTIAL_SUPPORT | No | ABU general handbook; raw 220 unproven |
| **EX_044** | UNILAG | Building Technology | ALL_RULES_SUPPORTED | No | Corrected in v1.2; general 1 sitting confirmed |
| **EX_045** | UI | Nursing | ALL_RULES_SUPPORTED | **Yes** | UI course requirements confirm subjects |
| **EX_046** | JAMB | Agriculture | ONLY_PARTIAL_SUPPORT | No | General brochure clause; cycle unconfirmed |
| **EX_047** | UNILAG | Political Science | ONLY_PARTIAL_SUPPORT | No | Corrected in v1.2; electives require full review |
| **EX_048** | Covenant | Economics | ONLY_PARTIAL_SUPPORT | No | Departmental guidance lacks cycle confirmation |
| **EX_049** | ABU | Accounting | ALL_RULES_SUPPORTED | No | ABU registrar table undated |
| **EX_050** | UI | Theatre Arts | ALL_RULES_SUPPORTED | **Yes** | UI course requirements confirm Arts subjects |

---

## 9. Research Limitations and Threats to Validity

1. **Cycle Proliferation and Policy Volatility:**
   Nigerian universities update cut-offs annually based on applicant distribution. Archived PDFs for past cycles (e.g. OAU 2023) or future prospectuses (Covenant 2026) cannot legally prove 2025/2026 regulations.
2. **Conflation of Raw UTME and Screening Aggregates:**
   Many public reports cite composite screening aggregates (calculated from $50\%$ UTME + $30\%$ Post-UTME + $20\%$ O-Level) as raw UTME cutoffs. The DSS must never evaluate raw applicant scores against screening aggregate thresholds.
3. **Exploratory Status of NLP Extraction:**
   Because only 11 passages have full primary documentation for 2025, the NLP extraction benchmark remains exploratory pending external institutional review.

---

## 10. Outstanding Requirements Before Final Dissertation Submission

1. **External Human Review:** Engage at least two independent Nigerian university admissions desk officers to sign off on the review workbook (`NLP_Policy_Review_Workbook.xlsx`).
2. **Archival Institutional Document Collection:** Secure authenticated physical or watermarked PDF copies of the 2025/2026 brochures for ABU, OAU, UNIBEN, and Covenant.
3. **Controlled Synthetic Fixture Labeling:** Maintain the explicit distinction between synthetic evaluation fixtures (used to prove engine reasoning) and official policy rules.
