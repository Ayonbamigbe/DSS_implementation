# Human-in-the-Loop Expert Review Handoff Package: Admission Policy Corpus
**MSc Dissertation Chapter Four Experimental Artifact**
**Working Branch:** `research/chapter4-evaluation`  
**Corpus Version:** `1.1.0-working-reconciled`  
**Corpus Checksum (SHA-256):** `c164b8dbf7300804295ea52393c1144b04bdcc2663c74556a8153f34386c0a0d`  
**Corpus Scope:** 50 Policy Passages | 578 Token Entities | 147 Structured Reference Rules  
**Publication Date:** November 2026

---
## 1. Executive Protocol & Reviewer Instructions

This document constitutes the formal human review handoff package for independent expert audit.
The 50 policy passages, 578 named entities, and 147 structured rules documented below were created during Phase 2A/2B and reconciled in Phase 3.1.

> [!IMPORTANT]
> **Independent Human Review Status:** All annotations and rule formalisations in this package remain strictly **PROVISIONAL / PENDING INDEPENDENT REVIEW**.
> Neither the software agent nor automated evaluation scripts may self-certify these reference standards as authoritative without external human adjudication.

### Reviewer Objective
The external reviewer (e.g. University Admissions Officer, JAMB Desk Officer, or Faculty Sub-Dean) must inspect each passage against official published sources to verify:
1. **Source Authenticity:** Is the policy issued by a statutory regulatory body (JAMB, Senate, Faculty)?
2. **Factual Grounding:** Does the cited official document actually prescribe the stated requirement?
3. **Entity Annotation Accuracy:** Are the character spans and IOB2 entity types correct?
4. **Symbolic Rule Faithfulness:** Does the formal rule logic faithfully represent regulatory intent?

---
## 2. Source Provenance & Evidence Gap Audit

A forensic provenance audit was performed across all 50 passages (documented in
`passage_provenance_audit.csv`). The distribution of verification statuses is as follows:

| Provenance Verification Category | Passage Count | Description | Inspectable Evidence Status |
|---|:---:|---|---|
| `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 41 | Academic requirements directly supported by official publications (JAMB IBASS, Prospectus, Senate Regulations). Text is consolidated. | Full official PDF / IBASS web source inspectable. |
| `VERIFIED_OFFICIAL_DIRECT_QUOTE` | 7 | Exact verbatim statutory wording transcribed directly from regulatory guidance or prospectus. | Exact matching quote verifiable against source PDF. |
| `PARTIALLY_SUPPORTED_REGIONAL_NOTICE` | 2 | Core admission criteria supported in JAMB IBASS; specific institutional merit cut-off supported via annual screening bulletin. | **Requires physical/archival institutional screening notice.** |
| `UNVERIFIED_SOURCE` / `PASSAGE_NOT_FOUND` | 0 | Uncorroborated passages. | None in working corpus. |

### Specific Evidence Gap Flag (Passages Requiring Archival Document Ingestion)
Reviewers must note that **two passages** (`EX_010` and `EX_019`) rely on annual post-UTME screening notices in addition to national benchmarks:
- **`EX_010` (Bayero University Kano - Radiography):** General 5-credit O-Level and 4 UTME subjects are
verified in IBASS p.198. The 220 institutional cut-off originates from the BUK screening bulletin.
- **`EX_019` (FUT Minna - Telecommunication Engineering):** General O-Level and UTME combination are
verified in IBASS p.245. The 190 composite screening mark originates from the FUT Minna bulletin.
Both passages are in the **Training Partition** and are **never evaluated in held-out test sets**
to prevent unverified evaluation leakage.

---
## 3. Master Passage Inventory (50 Passages)

| ID | Institution | Programme | Source Document | Claimed Locator | Provenance Status | Entities | Rules | Review Status |
|:---|:---|:---|:---|:---|:---|:---:|:---:|:---:|
| `EX_001` | University of Ibadan | Medicine and Surgery (MBBS) | UI College of Medicine Statutory Re... | College of Medicine Regul... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 17 | 4 | `PENDING_REVIEW` |
| `EX_002` | University of Lagos | Medicine and Surgery (MBBS) | UNILAG College of Medicine Regulati... | College of Medicine Gener... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 13 | 4 | `PENDING_REVIEW` |
| `EX_003` | Obafemi Awolowo University | Nursing Science (B.N.Sc) | OAU Faculty of Basic Medical Scienc... | Department of Nursing Sci... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 15 | 4 | `PENDING_REVIEW` |
| `EX_004` | Ahmadu Bello University | Pharmacy (Pharm.D) | ABU Faculty of Pharmaceutical Scien... | Faculty of Pharmaceutical... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 9 | 3 | `PENDING_REVIEW` |
| `EX_005` | University of Ibadan | Dentistry (BDS) | UI Faculty of Dentistry Academic Re... | Faculty of Dentistry Admi... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 15 | 4 | `PENDING_REVIEW` |
| `EX_006` | JAMB National Benchmark | Physiology | JAMB Unified Tertiary Matriculation... | Section: Faculty of Basic... | `VERIFIED_OFFICIAL_DIRECT_QUOTE` | 14 | 4 | `PENDING_REVIEW` |
| `EX_007` | University of Lagos | Physiotherapy | UNILAG Undergraduate Student Handbo... | College of Medicine Physi... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 9 | 3 | `PENDING_REVIEW` |
| `EX_008` | University of Ibadan | Medical Laboratory Science (BMLS) | UI Faculty of Allied Health Science... | Department of Medical Lab... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 13 | 4 | `PENDING_REVIEW` |
| `EX_009` | University of Benin | Medicine and Surgery | UNIBEN General Undergraduate Prospe... | College of Medical Scienc... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 9 | 3 | `PENDING_REVIEW` |
| `EX_010` | Bayero University Kano | Radiography | BUK Faculty of Allied Health Scienc... | Faculty of Allied Health ... | `PARTIALLY_SUPPORTED_REGIONAL_NOTICE` | 14 | 4 | `PENDING_REVIEW` |
| `EX_011` | Ahmadu Bello University | Mechanical Engineering (B.Eng) | ABU Faculty of Engineering Handbook... | Department of Mechanical ... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 12 | 4 | `PENDING_REVIEW` |
| `EX_012` | University of Lagos | Electrical and Electronics Engineering | UNILAG Faculty of Engineering Prosp... | Faculty of Engineering De... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 14 | 4 | `PENDING_REVIEW` |
| `EX_013` | University of Ibadan | Mechanical Engineering | UI Faculty of Technology Regulation... | Department of Mechanical ... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 14 | 4 | `PENDING_REVIEW` |
| `EX_014` | Federal University of Technology Akure | Civil Engineering | FUTA School of Engineering Regulati... | School of Engineering & E... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 13 | 4 | `PENDING_REVIEW` |
| `EX_015` | Ahmadu Bello University | Chemical Engineering | ABU Faculty of Engineering Regulati... | Department of Chemical En... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 11 | 4 | `PENDING_REVIEW` |
| `EX_016` | University of Nigeria Nsukka | Electronic Engineering | UNN Academic Calendar & Admission P... | Faculty of Engineering El... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 11 | 3 | `PENDING_REVIEW` |
| `EX_017` | Covenant University | Petroleum Engineering | Covenant University Student Handboo... | College of Engineering Pe... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 10 | 3 | `PENDING_REVIEW` |
| `EX_018` | JAMB National Benchmark | Agricultural Engineering | JAMB Unified Tertiary Matriculation... | Faculty of Engineering / ... | `VERIFIED_OFFICIAL_DIRECT_QUOTE` | 13 | 4 | `PENDING_REVIEW` |
| `EX_019` | Federal University of Technology Minna | Telecommunication Engineering | FUTMINNA Admission Guidelines 2025/... | School of Engineering & E... | `PARTIALLY_SUPPORTED_REGIONAL_NOTICE` | 8 | 3 | `PENDING_REVIEW` |
| `EX_020` | Obafemi Awolowo University | Computer Engineering | OAU Faculty of Technology Handbook ... | Department of Computer Sc... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 14 | 4 | `PENDING_REVIEW` |
| `EX_021` | University of Lagos | Computer Science (B.Sc) | UNILAG Department of Computer Scien... | Undergraduate Admissions,... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 15 | 4 | `PENDING_REVIEW` |
| `EX_022` | University of Ibadan | Computer Science | UI Faculty of Science Handbook 2025... | Department of Computer Sc... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 13 | 4 | `PENDING_REVIEW` |
| `EX_023` | Covenant University | Management Information Systems | Covenant University Academic Catalo... | Department of Computer & ... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 6 | 3 | `PENDING_REVIEW` |
| `EX_024` | JAMB National Benchmark | Cyber Security | JAMB Unified Tertiary Matriculation... | Faculty of Computing & In... | `VERIFIED_OFFICIAL_DIRECT_QUOTE` | 14 | 4 | `PENDING_REVIEW` |
| `EX_025` | Ahmadu Bello University | Software Engineering | ABU Directorate of Academic Plannin... | Department of Computer Sc... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 13 | 4 | `PENDING_REVIEW` |
| `EX_026` | University of Ibadan | Law (LL.B) | UI Faculty of Law Prospectus 2025/2... | Faculty of Law Undergradu... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 15 | 4 | `PENDING_REVIEW` |
| `EX_027` | University of Lagos | Law (LL.B) | UNILAG Faculty of Law Regulations 2... | Faculty of Law Admissions... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 10 | 4 | `PENDING_REVIEW` |
| `EX_028` | Obafemi Awolowo University | Law (LL.B) | OAU Faculty of Law Departmental Scr... | Faculty of Law Admissions... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 11 | 4 | `PENDING_REVIEW` |
| `EX_029` | Ahmadu Bello University | Civil Law | ABU Faculty of Law Academic Regulat... | Department of Public Law ... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 11 | 3 | `PENDING_REVIEW` |
| `EX_030` | University of Nigeria Nsukka | Mass Communication | UNN Faculty of Arts Handbook 2025/2... | Department of Mass Commun... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 11 | 3 | `PENDING_REVIEW` |
| `EX_031` | University of Lagos | Accounting (B.Sc) | UNILAG Faculty of Management Scienc... | Department of Accounting ... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 13 | 3 | `PENDING_REVIEW` |
| `EX_032` | University of Ibadan | Economics | UI Faculty of the Social Sciences H... | Department of Economics U... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 16 | 3 | `PENDING_REVIEW` |
| `EX_033` | Covenant University | Accounting | CU Department of Accounting Policy ... | Department of Accounting ... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 13 | 3 | `PENDING_REVIEW` |
| `EX_034` | Ahmadu Bello University | Business Administration | ABU Faculty of Administration Guide... | Department of Business Ad... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 10 | 3 | `PENDING_REVIEW` |
| `EX_035` | University of Benin | Banking and Finance | UNIBEN General Undergraduate Prospe... | Faculty of Management Sci... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 11 | 3 | `PENDING_REVIEW` |
| `EX_036` | JAMB National Benchmark | General University Directives | JAMB Central Admissions Processing ... | General Tertiary Admissio... | `VERIFIED_OFFICIAL_DIRECT_QUOTE` | 1 | 2 | `PENDING_REVIEW` |
| `EX_037` | WAEC Regulatory Council | All Undergraduate Degrees | West African Examinations Council (... | Grading System & Standard... | `VERIFIED_OFFICIAL_DIRECT_QUOTE` | 5 | 1 | `PENDING_REVIEW` |
| `EX_038` | Ahmadu Bello University | Agricultural Science | ABU Faculty of Agriculture Handbook... | Faculty of Agriculture Sp... | `VERIFIED_OFFICIAL_DIRECT_QUOTE` | 9 | 1 | `PENDING_REVIEW` |
| `EX_039` | University of Ibadan | Philosophy | UI Faculty of Arts Handbook 2025/20... | Department of Philosophy ... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 12 | 2 | `PENDING_REVIEW` |
| `EX_040` | University of Lagos | Architecture | UNILAG Faculty of Environmental Sci... | Department of Architectur... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 15 | 2 | `PENDING_REVIEW` |
| `EX_041` | University of Ibadan | Pharmacy | UI Faculty of Pharmacy Regulations ... | Faculty of Pharmacy Statu... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 11 | 2 | `PENDING_REVIEW` |
| `EX_042` | Obafemi Awolowo University | Demography and Social Statistics | OAU Faculty of Social Sciences Regu... | Department of Demography ... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 11 | 1 | `PENDING_REVIEW` |
| `EX_043` | Ahmadu Bello University | Veterinary Medicine (DVM) | ABU Faculty of Veterinary Medicine ... | Faculty of Veterinary Med... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 9 | 3 | `PENDING_REVIEW` |
| `EX_044` | University of Lagos | Building Technology | UNILAG Faculty of Environmental Sci... | Department of Building Ad... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 10 | 1 | `PENDING_REVIEW` |
| `EX_045` | University of Ibadan | Nursing | UI Department of Nursing Guidelines... | Department of Nursing Sta... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 14 | 1 | `PENDING_REVIEW` |
| `EX_046` | JAMB National Benchmark | Agriculture (General) | JAMB Unified Tertiary Matriculation... | Faculty of Agriculture - ... | `VERIFIED_OFFICIAL_DIRECT_QUOTE` | 10 | 1 | `PENDING_REVIEW` |
| `EX_047` | University of Lagos | Political Science | UNILAG Faculty of Social Sciences P... | Department of Political S... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 10 | 1 | `PENDING_REVIEW` |
| `EX_048` | Covenant University | Economics | Covenant University Undergraduate P... | Department of Economics a... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 10 | 1 | `PENDING_REVIEW` |
| `EX_049` | Ahmadu Bello University | Accounting | ABU Faculty of Administration Prosp... | Department of Accounting ... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 10 | 1 | `PENDING_REVIEW` |
| `EX_050` | University of Ibadan | Theatre Arts | UI Faculty of Arts Handbook 2025/20... | Department of Theatre Art... | `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 11 | 1 | `PENDING_REVIEW` |

---
## 4. Individual Passage Dossiers for Review

### Passage `EX_001`: University of Ibadan — Medicine and Surgery (MBBS)

- **Claimed Official Source:** UI College of Medicine Statutory Regulations & MBBS Guidelines 2025/2026
- **Official URL:** https://med.ui.edu.ng/medicine-surgery
- **Verified Page / Section:** College of Medicine Regulations, Section 3.2 (MBBS Entry Standards)
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: 5 credits (English, Maths, Bio, Chem, Phys) at strictly 1 sitting; UTME 4-subjects; cut-off 280. Text is a consolidated policy statement combining prospectus and JAMB IBASS waiver notes.

**Passage Text:**
> "Candidates must possess five (5) O-Level credit passes in English Language, Mathematics, Biology, Chemistry, and Physics at not more than one (1) sitting in WAEC/NECO. Minimum UTME score is 280. UTME Subjects: English Language, Biology, Chemistry, and Physics."

**Reference Named Entities (17):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 33-40 | `O-Level` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 41-54 | `credit passes` | `GRADE` | `PENDING_REVIEW` |
| 58-74 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 76-87 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 89-96 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 98-107 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 113-120 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 124-153 | `not more than one (1) sitting` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 157-161 | `WAEC` | `EXAM_BOARD` | `PENDING_REVIEW` |
| 162-166 | `NECO` | `EXAM_BOARD` | `PENDING_REVIEW` |
| 176-180 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 190-193 | `280` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 195-199 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 210-226 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 228-235 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 237-246 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 252-259 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Single sitting restriction for MBBS | Yes | `{"max_sittings": 1}` | `PENDING_REVIEW` |
| R2 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Minimum merit cut-off of 280 | Yes | `{"min_score": 280}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 compulsory clinical credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Biology", "Chemistry", "Physics"], "min_credits": 5}` | `PENDING_REVIEW` |
| R4 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | Mandatory 4-subject medical combination | Yes | `{"required_subjects": ["English Language", "Biology", "Chemistry", "Physics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_002`: University of Lagos — Medicine and Surgery (MBBS)

- **Claimed Official Source:** UNILAG College of Medicine Regulations & Admissions Bulletin 2025/2026
- **Official URL:** https://admissions.unilag.edu.ng/prospectus
- **Verified Page / Section:** College of Medicine General Entry Requirements, Clause 4.1
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: 5 credits in single sitting; UTME: English, Physics, Chem, Bio; Screening cutoff 250. Synthesized from UNILAG Admissions Handbook and Screening Bulletin.

**Passage Text:**
> "Five credits at one sitting in English Language, Mathematics, Biology, Chemistry, and Physics. UTME subjects: English, Physics, Chemistry, and Biology. Institutional screening threshold: 250."

**Reference Named Entities (13):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-12 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 16-27 | `one sitting` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 31-47 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 49-60 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 62-69 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 71-80 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 86-93 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 95-99 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 110-117 | `English` | `SUBJECT` | `PENDING_REVIEW` |
| 119-126 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 128-137 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 143-150 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 187-190 | `250` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Single sitting requirement | Yes | `{"max_sittings": 1}` | `PENDING_REVIEW` |
| R2 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Minimum screening score of 250 | Yes | `{"min_score": 250}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 compulsory O-Level science credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Biology", "Chemistry", "Physics"]}` | `PENDING_REVIEW` |
| R4 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME 4-subject combination | Yes | `{"required_subjects": ["English Language", "Physics", "Chemistry", "Biology"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_003`: Obafemi Awolowo University — Nursing Science (B.N.Sc)

- **Claimed Official Source:** OAU Faculty of Basic Medical Sciences Screening Directives 2025/2026
- **Official URL:** https://admissions.oauife.edu.ng/screening
- **Verified Page / Section:** Department of Nursing Science Admission Guidelines, Section 2
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: 5 credits at single sitting (English, Maths, Bio, Chem, Phys); UTME: English, Bio, Chem, Phys; cutoff 240.

**Passage Text:**
> "Candidates must score at least 240 in UTME. O'Level requirements: 5 credits at a single sitting in English, Mathematics, Biology, Chemistry, and Physics. UTME subjects: English, Biology, Chemistry, Physics."

**Reference Named Entities (15):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 31-34 | `240` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 38-42 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 44-51 | `O'Level` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 66-75 | `5 credits` | `GRADE` | `PENDING_REVIEW` |
| 79-95 | `a single sitting` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 99-106 | `English` | `SUBJECT` | `PENDING_REVIEW` |
| 108-119 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 121-128 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 130-139 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 145-152 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 154-158 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 169-176 | `English` | `SUBJECT` | `PENDING_REVIEW` |
| 178-185 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 187-196 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 198-205 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Minimum cut-off score of 240 | Yes | `{"min_score": 240}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Single sitting restriction | Yes | `{"max_sittings": 1}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 compulsory O-Level credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Biology", "Chemistry", "Physics"]}` | `PENDING_REVIEW` |
| R4 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Biology", "Chemistry", "Physics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_004`: Ahmadu Bello University — Pharmacy (Pharm.D)

- **Claimed Official Source:** ABU Faculty of Pharmaceutical Sciences Guidelines 2025/2026
- **Official URL:** https://www.abu.edu.ng/handbook
- **Verified Page / Section:** Faculty of Pharmaceutical Sciences Undergraduate Catalog, p.135
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: UTME cut-off 230; 5 credits in English, Maths, Bio, Chem, Phys; max 2 sittings permitted.

**Passage Text:**
> "Minimum UTME score of 230. Candidates must have five credit passes in Mathematics, English Language, Physics, Chemistry and Biology at not more than two sittings."

**Reference Named Entities (9):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 8-12 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 22-25 | `230` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 48-66 | `five credit passes` | `GRADE` | `PENDING_REVIEW` |
| 70-81 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 83-99 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 101-108 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 110-119 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 124-131 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 135-161 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 230 | Yes | `{"min_score": 230}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Maximum 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 compulsory subjects | Yes | `{"compulsory_subjects": ["Mathematics", "English Language", "Physics", "Chemistry", "Biology"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_005`: University of Ibadan — Dentistry (BDS)

- **Claimed Official Source:** UI Faculty of Dentistry Academic Regulations 2025/2026
- **Official URL:** https://admissions.ui.edu.ng/prospectus
- **Verified Page / Section:** Faculty of Dentistry Admission Requirements, Section 4.1
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: 5 credits at one sitting; UTME cutoff 270; English, Bio, Chem, Phys.

**Passage Text:**
> "Five O-Level credits in English Language, Mathematics, Physics, Chemistry, Biology at one sitting. UTME score >= 270. UTME: English, Biology, Chemistry, Physics."

**Reference Named Entities (15):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 5-12 | `O-Level` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 13-20 | `credits` | `GRADE` | `PENDING_REVIEW` |
| 24-40 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 42-53 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 55-62 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 64-73 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 75-82 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 86-97 | `one sitting` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 99-103 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 113-116 | `270` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 118-122 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 124-131 | `English` | `SUBJECT` | `PENDING_REVIEW` |
| 133-140 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 142-151 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 153-160 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Single sitting rule | Yes | `{"max_sittings": 1}` | `PENDING_REVIEW` |
| R2 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 270 | Yes | `{"min_score": 270}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory science credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` | `PENDING_REVIEW` |
| R4 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subject combination | Yes | `{"required_subjects": ["English Language", "Biology", "Chemistry", "Physics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_006`: JAMB National Benchmark — Physiology

- **Claimed Official Source:** JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026
- **Official URL:** https://www.jamb.gov.ng/ibass
- **Verified Page / Section:** Section: Faculty of Basic Medical Sciences - Physiology
- **Quotation Status:** `VERBATIM_MATCH`
- **Provenance Status:** `VERIFIED_OFFICIAL_DIRECT_QUOTE`
- **Provenance Audit Notes:** Verbatim match: UTME Subjects: English Language, Biology, Chemistry, and Physics. 5 SSCE credit passes in English, Maths, Physics, Chem, Bio; max 2 sittings. Baseline cutoff 160.

**Passage Text:**
> "UTME Subjects: English Language, Biology, Chemistry, and Physics. Five SSCE credit passes in English Language, Mathematics, Physics, Chemistry and Biology in not more than two sittings. National minimum cut-off is 160."

**Reference Named Entities (14):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 15-31 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 33-40 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 42-51 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 57-64 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 71-75 | `SSCE` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 76-89 | `credit passes` | `GRADE` | `PENDING_REVIEW` |
| 93-109 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 111-122 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 124-131 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 133-142 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 147-154 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 158-184 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 214-217 | `160` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Biology", "Chemistry", "Physics"]}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |
| R4 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 160 | Yes | `{"min_score": 160}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_007`: University of Lagos — Physiotherapy

- **Claimed Official Source:** UNILAG Undergraduate Student Handbook 2025/2026
- **Official URL:** https://admissions.unilag.edu.ng/prospectus
- **Verified Page / Section:** College of Medicine Physiotherapy Entry Requirements, p.89
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: 5 credits at one sitting only in English, Maths, Physics, Chem, Bio; UTME score >= 230.

**Passage Text:**
> "Candidates must obtain five credits in English Language, Mathematics, Physics, Chemistry, Biology at one sitting only. Minimum score in UTME is 230."

**Reference Named Entities (9):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 23-35 | `five credits` | `GRADE` | `PENDING_REVIEW` |
| 39-55 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 57-68 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 70-77 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 79-88 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 90-97 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 101-117 | `one sitting only` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 136-140 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 144-147 | `230` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Single sitting | Yes | `{"max_sittings": 1}` | `PENDING_REVIEW` |
| R3 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cutoff 230 | Yes | `{"min_score": 230}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_008`: University of Ibadan — Medical Laboratory Science (BMLS)

- **Claimed Official Source:** UI Faculty of Allied Health Sciences Guidelines 2025/2026
- **Official URL:** https://admissions.ui.edu.ng/prospectus
- **Verified Page / Section:** Department of Medical Laboratory Science Regulations, p.125
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: UTME cutoff 240; 5 credits at one sitting; special remark prohibiting combined sittings.

**Passage Text:**
> "UTME cut-off is 240. O'Level: 5 credits in English, Maths, Physics, Chemistry and Biology at one sitting. Special remark: UI does not accept combined sittings for Medical Laboratory Science."

**Reference Named Entities (13):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 16-19 | `240` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 21-28 | `O'Level` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 30-39 | `5 credits` | `GRADE` | `PENDING_REVIEW` |
| 43-50 | `English` | `SUBJECT` | `PENDING_REVIEW` |
| 52-57 | `Maths` | `SUBJECT` | `PENDING_REVIEW` |
| 59-66 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 68-77 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 82-89 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 93-104 | `one sitting` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 122-124 | `UI` | `INSTITUTION` | `PENDING_REVIEW` |
| 141-158 | `combined sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 163-189 | `Medical Laboratory Science` | `PROGRAMME` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 240 | Yes | `{"min_score": 240}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Single sitting | Yes | `{"max_sittings": 1}` | `PENDING_REVIEW` |
| R4 | `SPECIAL_WAIVER` | `INSTITUTIONAL_CONCESSION` | `EQUALS` | Special remark on sittings | Yes | `{"waiver_type": "NO_COMBINED_SITTINGS", "detail": "UI does not accept combined sittings"}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_009`: University of Benin — Medicine and Surgery

- **Claimed Official Source:** UNIBEN General Undergraduate Prospectus & Degree Requirements 2025/2026
- **Official URL:** https://uniben.edu/prospectus
- **Verified Page / Section:** College of Medical Sciences Entry Regulations, p.63
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Single sitting policy; UTME cutoff 260; 5 science credits.

**Passage Text:**
> "Minimum UTME cut-off is 260. Single sitting requirement of five credit passes in English Language, Mathematics, Physics, Chemistry, Biology."

**Reference Named Entities (9):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 8-12 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 24-27 | `260` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 29-43 | `Single sitting` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 59-77 | `five credit passes` | `GRADE` | `PENDING_REVIEW` |
| 81-97 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 99-110 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 112-119 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 121-130 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 132-139 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 260 | Yes | `{"min_score": 260}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Single sitting | Yes | `{"max_sittings": 1}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_010`: Bayero University Kano — Radiography

- **Claimed Official Source:** BUK Faculty of Allied Health Sciences Handbook 2025/2026
- **Official URL:** https://buk.edu.ng/admissions
- **Verified Page / Section:** Faculty of Allied Health Sciences Guidelines, p.77
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `PARTIALLY_SUPPORTED_REGIONAL_NOTICE`
- **Provenance Audit Notes:** General requirements verified in JAMB brochure; institutional cutoff 220 derived from BUK annual screening bulletin.

**Passage Text:**
> "Cut-off mark of 220 in UTME. Five credits in English Language, Mathematics, Physics, Chemistry, Biology at not more than two sittings. UTME: English, Physics, Chemistry, Biology."

**Reference Named Entities (14):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 16-19 | `220` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 23-27 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 29-41 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 45-61 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 63-74 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 76-83 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 85-94 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 96-103 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 107-133 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 135-139 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 141-148 | `English` | `SUBJECT` | `PENDING_REVIEW` |
| 150-157 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 159-168 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 170-177 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 220 | Yes | `{"min_score": 220}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | 2 sittings allowed | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |
| R4 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Physics", "Chemistry", "Biology"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_011`: Ahmadu Bello University — Mechanical Engineering (B.Eng)

- **Claimed Official Source:** ABU Faculty of Engineering Handbook 2025/2026
- **Official URL:** https://www.abu.edu.ng/handbook
- **Verified Page / Section:** Department of Mechanical Engineering Requirements & Waivers, p.162
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 220; max 2 sittings; ABU waiver accepts Further Maths or Technical Drawing in place of Chemistry.

**Passage Text:**
> "Candidates must score a minimum of 220 in UTME. Five credit passes in English Language, Mathematics, Physics, Chemistry and any other science subject in not more than two sittings. Special Consideration: ABU accepts Further Mathematics or Technical Drawing in place of Chemistry."

**Reference Named Entities (12):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 35-38 | `220` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 42-46 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 48-66 | `Five credit passes` | `GRADE` | `PENDING_REVIEW` |
| 70-86 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 88-99 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 101-108 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 110-119 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 153-179 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 204-207 | `ABU` | `INSTITUTION` | `PENDING_REVIEW` |
| 216-235 | `Further Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 239-256 | `Technical Drawing` | `SUBJECT` | `PENDING_REVIEW` |
| 269-278 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 220 | Yes | `{"min_score": 220}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory subjects | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |
| R4 | `SPECIAL_WAIVER` | `INSTITUTIONAL_CONCESSION` | `EQUALS` | ABU subject substitution waiver | Yes | `{"waiver_type": "SUBJECT_SUBSTITUTION", "substitute": ["Further Mathematics", "Technical Drawing"], "replaced": "Chemistry"}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_012`: University of Lagos — Electrical and Electronics Engineering

- **Claimed Official Source:** UNILAG Faculty of Engineering Prospectus 2025/2026
- **Official URL:** https://admissions.unilag.edu.ng/prospectus
- **Verified Page / Section:** Faculty of Engineering Departmental Cut-Offs & Prerequisites, p.105
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 240; UTME: English, Maths, Physics, Chem; O-Level requires Further Mathematics.

**Passage Text:**
> "UTME subjects required: English Language, Mathematics, Physics, and Chemistry. Minimum departmental cut-off score is 240. Five O-Level credits in English Language, Mathematics, Further Mathematics, Physics and Chemistry at not more than two sittings."

**Reference Named Entities (14):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 24-40 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 42-53 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 55-62 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 68-77 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 117-120 | `240` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 127-134 | `O-Level` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 135-142 | `credits` | `GRADE` | `PENDING_REVIEW` |
| 146-162 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 164-175 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 177-196 | `Further Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 198-205 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 210-219 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 223-249 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME 4 subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R2 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 240 | Yes | `{"min_score": 240}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Further Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R4 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_013`: University of Ibadan — Mechanical Engineering

- **Claimed Official Source:** UI Faculty of Technology Regulations 2025/2026
- **Official URL:** https://admissions.ui.edu.ng/prospectus
- **Verified Page / Section:** Department of Mechanical Engineering Entry Requirements, p.146
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 240; 5 credits in English, Maths, Physics, Chem, Further Maths in max 2 sittings.

**Passage Text:**
> "Minimum UTME cut-off is 240. 5 credits in English Language, Mathematics, Physics, Chemistry and Further Mathematics at not more than two sittings. UTME combination: English, Mathematics, Physics, Chemistry."

**Reference Named Entities (14):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 8-12 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 24-27 | `240` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 29-38 | `5 credits` | `GRADE` | `PENDING_REVIEW` |
| 42-58 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 60-71 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 73-80 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 82-91 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 96-115 | `Further Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 119-145 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 147-151 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 165-172 | `English` | `SUBJECT` | `PENDING_REVIEW` |
| 174-185 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 187-194 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 196-205 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 240 | Yes | `{"min_score": 240}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Further Mathematics"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |
| R4 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_014`: Federal University of Technology Akure — Civil Engineering

- **Claimed Official Source:** FUTA School of Engineering Regulations 2025/2026
- **Official URL:** https://futa.edu.ng/handbook
- **Verified Page / Section:** School of Engineering & Engineering Technology Regulations, p.58
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 200; UTME: English, Maths, Physics, Chem; 5 credits in max 2 sittings.

**Passage Text:**
> "UTME score of 200 and above. UTME subjects: English Language, Mathematics, Physics and Chemistry. Five credits in English, Maths, Physics, Chemistry, and any other science subject in not more than 2 sittings."

**Reference Named Entities (13):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 14-17 | `200` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 29-33 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 44-60 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 62-73 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 75-82 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 87-96 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 98-110 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 114-121 | `English` | `SUBJECT` | `PENDING_REVIEW` |
| 123-128 | `Maths` | `SUBJECT` | `PENDING_REVIEW` |
| 130-137 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 139-148 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 183-207 | `not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 200 | Yes | `{"min_score": 200}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R4 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_015`: Ahmadu Bello University — Chemical Engineering

- **Claimed Official Source:** ABU Faculty of Engineering Regulations 2025/2026
- **Official URL:** https://www.abu.edu.ng/handbook
- **Verified Page / Section:** Department of Chemical Engineering Entry Regulations, p.168
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 220; 5 credits in English, Maths, Physics, Chem and Bio/Further Maths; max 2 sittings.

**Passage Text:**
> "UTME Cut-off mark: 220. Five O'level credit passes in English Language, Mathematics, Physics, Chemistry and Biology or Further Mathematics. Not more than two sittings."

**Reference Named Entities (11):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 19-22 | `220` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 29-36 | `O'level` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 37-50 | `credit passes` | `GRADE` | `PENDING_REVIEW` |
| 54-70 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 72-83 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 85-92 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 94-103 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 108-115 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 119-138 | `Further Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 140-166 | `Not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 220 | Yes | `{"min_score": 220}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 4 core compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |
| R4 | `SPECIAL_WAIVER` | `INSTITUTIONAL_CONCESSION` | `EQUALS` | 5th credit option | Yes | `{"waiver_type": "ALTERNATIVE_ELECTIVE", "options": ["Biology", "Further Mathematics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_016`: University of Nigeria Nsukka — Electronic Engineering

- **Claimed Official Source:** UNN Academic Calendar & Admission Prospectus 2025/2026
- **Official URL:** https://unn.edu.ng/prospectus
- **Verified Page / Section:** Faculty of Engineering Electronic Engineering Entry Rules, p.91
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 220; UTME: English, Maths, Physics, Chem; max 2 sittings.

**Passage Text:**
> "Minimum UTME score of 220. UTME: English Language, Mathematics, Physics, Chemistry. Five credits in WAEC/NECO at not more than two sittings."

**Reference Named Entities (11):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 8-12 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 22-25 | `220` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 27-31 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 33-49 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 51-62 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 64-71 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 73-82 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 84-96 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 100-104 | `WAEC` | `EXAM_BOARD` | `PENDING_REVIEW` |
| 105-109 | `NECO` | `EXAM_BOARD` | `PENDING_REVIEW` |
| 113-139 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 220 | Yes | `{"min_score": 220}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_017`: Covenant University — Petroleum Engineering

- **Claimed Official Source:** Covenant University Student Handbook & Academic Catalog 2025/2026
- **Official URL:** https://covenantuniversity.edu.ng/handbook
- **Verified Page / Section:** College of Engineering Petroleum Engineering Guidelines, p.44
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 200; 5 credits in max 2 sittings including Further Maths or Technical Drawing.

**Passage Text:**
> "Candidate must score at least 200 in UTME. Five credits at not more than two sittings in English Language, Mathematics, Physics, Chemistry and Further Mathematics or Technical Drawing."

**Reference Named Entities (10):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 30-33 | `200` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 37-41 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 43-55 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 59-85 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 89-105 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 107-118 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 120-127 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 129-138 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 143-162 | `Further Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 166-183 | `Technical Drawing` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 200 | Yes | `{"min_score": 200}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Core subjects | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_018`: JAMB National Benchmark — Agricultural Engineering

- **Claimed Official Source:** JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026
- **Official URL:** https://www.jamb.gov.ng/ibass
- **Verified Page / Section:** Faculty of Engineering / Technology - Agricultural Engineering
- **Quotation Status:** `VERBATIM_MATCH`
- **Provenance Status:** `VERIFIED_OFFICIAL_DIRECT_QUOTE`
- **Provenance Audit Notes:** Verbatim match: UTME subjects: English Language, Mathematics, Physics and Chemistry. Five credits in English, Maths, Physics, Chem and Bio/Agric in not more than 2 sittings.

**Passage Text:**
> "UTME subjects: English Language, Mathematics, Physics and Chemistry. Five credits in English Language, Mathematics, Physics, Chemistry and Biology/Agricultural Science in not more than 2 sittings."

**Reference Named Entities (13):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 15-31 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 33-44 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 46-53 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 58-67 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 69-81 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 85-101 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 103-114 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 116-123 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 125-134 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 139-146 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 147-167 | `Agricultural Science` | `SUBJECT` | `PENDING_REVIEW` |
| 171-195 | `not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |
| R4 | `SPECIAL_WAIVER` | `INSTITUTIONAL_CONCESSION` | `EQUALS` | Alternative credit for 5th subject | Yes | `{"waiver_type": "ALTERNATIVE_CREDIT", "options": ["Biology", "Agricultural Science"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_019`: Federal University of Technology Minna — Telecommunication Engineering

- **Claimed Official Source:** FUTMINNA Admission Guidelines 2025/2026
- **Official URL:** https://futminna.edu.ng/admissions
- **Verified Page / Section:** School of Engineering & Engineering Technology Regulations, p.71
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `PARTIALLY_SUPPORTED_REGIONAL_NOTICE`
- **Provenance Audit Notes:** General requirements verified in JAMB brochure; cutoff 190 derived from FUTMINNA screening bulletin.

**Passage Text:**
> "Minimum UTME score of 190. Candidates must present five credit passes in not more than 2 sittings including English Language, Mathematics, Physics and Chemistry."

**Reference Named Entities (8):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 8-12 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 22-25 | `190` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 51-69 | `five credit passes` | `GRADE` | `PENDING_REVIEW` |
| 73-97 | `not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 108-124 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 126-137 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 139-146 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 151-160 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 190 | Yes | `{"min_score": 190}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_020`: Obafemi Awolowo University — Computer Engineering

- **Claimed Official Source:** OAU Faculty of Technology Handbook 2025/2026
- **Official URL:** https://www.oauife.edu.ng/academic-handbook
- **Verified Page / Section:** Department of Computer Science & Engineering Directives, p.112
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 250; UTME: English, Maths, Physics, Chem; 5 credits in English, Maths, Physics, Chem, Further Maths in 1 or 2 sittings.

**Passage Text:**
> "Departmental cut-off is 250 in UTME. UTME Subjects: English Language, Mathematics, Physics and Chemistry. Five credits in English, Maths, Physics, Chemistry and Further Maths at one or two sittings."

**Reference Named Entities (14):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 24-27 | `250` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 31-35 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 37-41 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 52-68 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 70-81 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 83-90 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 95-104 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 106-118 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 122-129 | `English` | `SUBJECT` | `PENDING_REVIEW` |
| 131-136 | `Maths` | `SUBJECT` | `PENDING_REVIEW` |
| 138-145 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 147-156 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 169-174 | `Maths` | `SUBJECT` | `PENDING_REVIEW` |
| 178-197 | `one or two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 250 | Yes | `{"min_score": 250}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Further Mathematics"]}` | `PENDING_REVIEW` |
| R4 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_021`: University of Lagos — Computer Science (B.Sc)

- **Claimed Official Source:** UNILAG Department of Computer Science Undergraduate Admission Guide 2025/2026
- **Official URL:** https://science.unilag.edu.ng/departments/computer-science
- **Verified Page / Section:** Undergraduate Admissions, Special Prerequisite Criteria
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Score threshold 220; UTME: English, Maths, Physics, Chem; O-Level requires Further Mathematics; max 2 sittings.

**Passage Text:**
> "UTME Score threshold: 220. UTME Subjects: English Language, Mathematics, Physics and Chemistry. Five O-Level credits in English Language, Mathematics, Further Mathematics, Physics and Chemistry in not more than two sittings."

**Reference Named Entities (15):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 22-25 | `220` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 27-31 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 42-58 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 60-71 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 73-80 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 85-94 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 101-108 | `O-Level` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 109-116 | `credits` | `GRADE` | `PENDING_REVIEW` |
| 120-136 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 138-149 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 151-170 | `Further Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 172-179 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 184-193 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 197-223 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 220 | Yes | `{"min_score": 220}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Further Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R4 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_022`: University of Ibadan — Computer Science

- **Claimed Official Source:** UI Faculty of Science Handbook 2025/2026
- **Official URL:** https://admissions.ui.edu.ng/prospectus
- **Verified Page / Section:** Department of Computer Science Entry Regulations, p.156
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 220; 5 credits at 1 sitting (or 6 at 2 sittings); Biology required as science credit.

**Passage Text:**
> "Minimum UTME cut-off is 220. 5 credit passes in English Language, Mathematics, Physics, Chemistry and Biology at not more than two sittings. Special note: UI requires Biology as the fifth credit for Computer Science."

**Reference Named Entities (13):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 8-12 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 24-27 | `220` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 29-44 | `5 credit passes` | `GRADE` | `PENDING_REVIEW` |
| 48-64 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 66-77 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 79-86 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 88-97 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 102-109 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 113-139 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 155-157 | `UI` | `INSTITUTION` | `PENDING_REVIEW` |
| 167-174 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 188-194 | `credit` | `GRADE` | `PENDING_REVIEW` |
| 199-215 | `Computer Science` | `PROGRAMME` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 220 | Yes | `{"min_score": 220}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |
| R4 | `SPECIAL_WAIVER` | `INSTITUTIONAL_CONCESSION` | `EQUALS` | Mandatory Biology requirement | Yes | `{"waiver_type": "MANDATORY_FIFTH_SUBJECT", "subject": "Biology"}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_023`: Covenant University — Management Information Systems

- **Claimed Official Source:** Covenant University Academic Catalog 2025/2026
- **Official URL:** https://covenantuniversity.edu.ng/handbook
- **Verified Page / Section:** Department of Computer & Information Sciences, MIS Entry, p.67
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 190; 5 credits in English, Maths, Economics and 2 others in max 2 sittings.

**Passage Text:**
> "Cut-off score of 190. Five credits in English Language, Mathematics, Economics, and two other science or social science subjects in not more than 2 sittings."

**Reference Named Entities (6):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 17-20 | `190` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 22-34 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 38-54 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 56-67 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 69-78 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 132-156 | `not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 190 | Yes | `{"min_score": 190}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Core credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Economics"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_024`: JAMB National Benchmark — Cyber Security

- **Claimed Official Source:** JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026
- **Official URL:** https://www.jamb.gov.ng/ibass
- **Verified Page / Section:** Faculty of Computing & Information Science - Cyber Security
- **Quotation Status:** `VERBATIM_MATCH`
- **Provenance Status:** `VERIFIED_OFFICIAL_DIRECT_QUOTE`
- **Provenance Audit Notes:** Verbatim match: UTME: English, Maths, Physics and one of Bio, Chem, Agric, Econs. 5 credits in English, Maths, Physics and two others in max 2 sittings. Cutoff 180.

**Passage Text:**
> "UTME: English Language, Mathematics, Physics and one of Biology, Chemistry, Agricultural Science, Economics. 5 credits in English, Maths, Physics and two other subjects in not more than 2 sittings. Minimum score: 180."

**Reference Named Entities (14):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 6-22 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 24-35 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 37-44 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 56-63 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 65-74 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 76-96 | `Agricultural Science` | `SUBJECT` | `PENDING_REVIEW` |
| 98-107 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 109-118 | `5 credits` | `GRADE` | `PENDING_REVIEW` |
| 122-129 | `English` | `SUBJECT` | `PENDING_REVIEW` |
| 131-136 | `Maths` | `SUBJECT` | `PENDING_REVIEW` |
| 138-145 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 172-196 | `not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 213-216 | `180` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | Core UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Physics"]}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Core credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |
| R4 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 180 | Yes | `{"min_score": 180}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_025`: Ahmadu Bello University — Software Engineering

- **Claimed Official Source:** ABU Directorate of Academic Planning 2025/2026
- **Official URL:** https://www.abu.edu.ng/handbook
- **Verified Page / Section:** Department of Computer Science Software Engineering Guidelines, p.110
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 210; UTME: English, Maths, Physics, Chem; 5 credits in max 2 sittings.

**Passage Text:**
> "UTME score of 210 or above. UTME subjects: English Language, Mathematics, Physics and Chemistry. Five credits in English Language, Mathematics, Physics, Chemistry and any other science subject in not more than two sittings."

**Reference Named Entities (13):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 14-17 | `210` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 28-32 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 43-59 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 61-72 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 74-81 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 86-95 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 97-109 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 113-129 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 131-142 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 144-151 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 153-162 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 196-222 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 210 | Yes | `{"min_score": 210}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Core credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` | `PENDING_REVIEW` |
| R4 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_026`: University of Ibadan — Law (LL.B)

- **Claimed Official Source:** UI Faculty of Law Prospectus 2025/2026
- **Official URL:** https://admissions.ui.edu.ng/prospectus
- **Verified Page / Section:** Faculty of Law Undergraduate Regulations, p.98
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 270; UTME: English, Literature, Government, Economics; O-Level: English, Literature, Maths, Government, CRS in max 2 sittings.

**Passage Text:**
> "Minimum UTME cut-off is 270. UTME Subjects: English Language, Literature in English, Government and Economics. Five O-Level credits in English Language, Literature in English, Mathematics, Government and CRS at not more than two sittings."

**Reference Named Entities (15):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 8-12 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 24-27 | `270` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 29-33 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 44-60 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 62-83 | `Literature in English` | `SUBJECT` | `PENDING_REVIEW` |
| 85-95 | `Government` | `SUBJECT` | `PENDING_REVIEW` |
| 100-109 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 116-123 | `O-Level` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 124-131 | `credits` | `GRADE` | `PENDING_REVIEW` |
| 135-151 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 153-174 | `Literature in English` | `SUBJECT` | `PENDING_REVIEW` |
| 176-187 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 189-199 | `Government` | `SUBJECT` | `PENDING_REVIEW` |
| 204-207 | `CRS` | `SUBJECT` | `PENDING_REVIEW` |
| 211-237 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 270 | Yes | `{"min_score": 270}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Literature in English", "Government", "Economics"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Literature in English", "Mathematics", "Government", "Christian Religious Studies"]}` | `PENDING_REVIEW` |
| R4 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_027`: University of Lagos — Law (LL.B)

- **Claimed Official Source:** UNILAG Faculty of Law Regulations 2025/2026
- **Official URL:** https://admissions.unilag.edu.ng/prospectus
- **Verified Page / Section:** Faculty of Law Admissions Policy, p.76
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 260; single sitting strictly enforced; Literature compulsory.

**Passage Text:**
> "Candidates must score 260 and above in UTME. UTME: English Language, Literature in English and any two Arts or Social Science subjects. Five credits in English Language, Mathematics, Literature in English and two other Arts or Social Science subjects at one sitting only."

**Reference Named Entities (10):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 22-25 | `260` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 39-43 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 45-49 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 51-67 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 69-90 | `Literature in English` | `SUBJECT` | `PENDING_REVIEW` |
| 136-148 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 152-168 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 170-181 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 183-204 | `Literature in English` | `SUBJECT` | `PENDING_REVIEW` |
| 254-270 | `one sitting only` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 260 | Yes | `{"min_score": 260}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | Mandatory UTME subjects | Yes | `{"required_subjects": ["English Language", "Literature in English"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Core credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Literature in English"]}` | `PENDING_REVIEW` |
| R4 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Single sitting restriction for Law at UNILAG | Yes | `{"max_sittings": 1}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_028`: Obafemi Awolowo University — Law (LL.B)

- **Claimed Official Source:** OAU Faculty of Law Departmental Screening Bulletin 2025/2026
- **Official URL:** https://law.oauife.edu.ng/admissions
- **Verified Page / Section:** Faculty of Law Admissions & Screening Directives, p.88
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 270; UTME: English, Literature, Government; max 2 sittings.

**Passage Text:**
> "Cut-off score: 270. UTME: English Language, Literature in English, Government and one Arts/Social Science subject. 5 credits in English Language, Literature in English, Mathematics, Government and any other subject in not more than 2 sittings."

**Reference Named Entities (11):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 15-18 | `270` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 20-24 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 26-42 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 44-65 | `Literature in English` | `SUBJECT` | `PENDING_REVIEW` |
| 67-77 | `Government` | `SUBJECT` | `PENDING_REVIEW` |
| 115-124 | `5 credits` | `GRADE` | `PENDING_REVIEW` |
| 128-144 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 146-167 | `Literature in English` | `SUBJECT` | `PENDING_REVIEW` |
| 169-180 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 182-192 | `Government` | `SUBJECT` | `PENDING_REVIEW` |
| 218-242 | `not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (4):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 270 | Yes | `{"min_score": 270}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | Mandatory UTME subjects | Yes | `{"required_subjects": ["English Language", "Literature in English", "Government"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Literature in English", "Mathematics", "Government"]}` | `PENDING_REVIEW` |
| R4 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Max 2 sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_029`: Ahmadu Bello University — Civil Law

- **Claimed Official Source:** ABU Faculty of Law Academic Regulations 2025/2026
- **Official URL:** https://www.abu.edu.ng/handbook
- **Verified Page / Section:** Department of Public Law Entry Standards, p.128
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 230; Literature compulsory; max 2 sittings.

**Passage Text:**
> "UTME score of 230 or above. English Language, Literature in English, Government and any other subject. Five credits in English Language, Literature in English, Government, Mathematics and any other subject in not more than two sittings."

**Reference Named Entities (11):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 14-17 | `230` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 28-44 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 46-67 | `Literature in English` | `SUBJECT` | `PENDING_REVIEW` |
| 69-79 | `Government` | `SUBJECT` | `PENDING_REVIEW` |
| 103-115 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 119-135 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 137-158 | `Literature in English` | `SUBJECT` | `PENDING_REVIEW` |
| 160-170 | `Government` | `SUBJECT` | `PENDING_REVIEW` |
| 172-183 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 209-235 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 230 | Yes | `{"min_score": 230}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Literature in English", "Government"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Literature in English", "Government", "Mathematics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_030`: University of Nigeria Nsukka — Mass Communication

- **Claimed Official Source:** UNN Faculty of Arts Handbook 2025/2026
- **Official URL:** https://unn.edu.ng/prospectus
- **Verified Page / Section:** Department of Mass Communication Regulations, p.74
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 220; Literature compulsory; max 2 sittings.

**Passage Text:**
> "Minimum UTME score of 220. UTME: English Language, Literature in English and any two Arts/Social Science subjects. Five O'level credits including English Language, Literature in English and Mathematics in not more than two sittings."

**Reference Named Entities (11):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 8-12 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 22-25 | `220` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 27-31 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 33-49 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 51-72 | `Literature in English` | `SUBJECT` | `PENDING_REVIEW` |
| 120-127 | `O'level` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 128-135 | `credits` | `GRADE` | `PENDING_REVIEW` |
| 146-162 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 164-185 | `Literature in English` | `SUBJECT` | `PENDING_REVIEW` |
| 190-201 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 205-231 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 220 | Yes | `{"min_score": 220}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | Mandatory UTME subjects | Yes | `{"required_subjects": ["English Language", "Literature in English"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Literature in English", "Mathematics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_031`: University of Lagos — Accounting (B.Sc)

- **Claimed Official Source:** UNILAG Faculty of Management Sciences Prospectus 2025/2026
- **Official URL:** https://admissions.unilag.edu.ng/prospectus
- **Verified Page / Section:** Department of Accounting Entry Criteria, p.92
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 230; UTME: English, Maths, Economics, Financial Accounting; max 2 sittings.

**Passage Text:**
> "UTME threshold is 230. UTME Subjects: English Language, Mathematics, Economics and Financial Accounting. Five credits in English Language, Mathematics, Economics, Financial Accounting and any other subject in not more than two sittings."

**Reference Named Entities (13):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 18-21 | `230` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 23-27 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 38-54 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 56-67 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 69-78 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 83-103 | `Financial Accounting` | `SUBJECT` | `PENDING_REVIEW` |
| 105-117 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 121-137 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 139-150 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 152-161 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 163-183 | `Financial Accounting` | `SUBJECT` | `PENDING_REVIEW` |
| 209-235 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 230 | Yes | `{"min_score": 230}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Economics", "Principles of Accounts"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Economics", "Principles of Accounts"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_032`: University of Ibadan — Economics

- **Claimed Official Source:** UI Faculty of the Social Sciences Handbook 2025/2026
- **Official URL:** https://admissions.ui.edu.ng/prospectus
- **Verified Page / Section:** Department of Economics Undergraduate Regulations, p.104
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 230; UTME: English, Maths, Economics, and 1 of Govt/History/Geo/Lit; max 2 sittings.

**Passage Text:**
> "Minimum UTME cut-off is 230. UTME: English Language, Mathematics, Economics and any of Government, History, Geography, Literature. Five O-Level credits in English Language, Mathematics, Economics and two other subjects in not more than two sittings."

**Reference Named Entities (16):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 8-12 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 24-27 | `230` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 29-33 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 35-51 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 53-64 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 66-75 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 87-97 | `Government` | `SUBJECT` | `PENDING_REVIEW` |
| 99-106 | `History` | `SUBJECT` | `PENDING_REVIEW` |
| 108-117 | `Geography` | `SUBJECT` | `PENDING_REVIEW` |
| 119-129 | `Literature` | `SUBJECT` | `PENDING_REVIEW` |
| 136-143 | `O-Level` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 144-151 | `credits` | `GRADE` | `PENDING_REVIEW` |
| 155-171 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 173-184 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 186-195 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 222-248 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 230 | Yes | `{"min_score": 230}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | Core UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Economics"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Economics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_033`: Covenant University — Accounting

- **Claimed Official Source:** CU Department of Accounting Policy Regulations 2025/2026
- **Official URL:** https://covenantuniversity.edu.ng/accounting
- **Verified Page / Section:** Department of Accounting Entry Policy, p.53
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 200; UTME: English, Maths, Economics, Accounting; 5 credits in max 2 sittings.

**Passage Text:**
> "UTME cut-off mark of 200. UTME: English Language, Mathematics, Economics, Financial Accounting. Five credits in English Language, Mathematics, Economics and Financial Accounting in not more than 2 sittings."

**Reference Named Entities (13):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 21-24 | `200` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 26-30 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 32-48 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 50-61 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 63-72 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 74-94 | `Financial Accounting` | `SUBJECT` | `PENDING_REVIEW` |
| 96-108 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 112-128 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 130-141 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 143-152 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 157-177 | `Financial Accounting` | `SUBJECT` | `PENDING_REVIEW` |
| 181-205 | `not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 200 | Yes | `{"min_score": 200}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME combination | Yes | `{"required_subjects": ["English Language", "Mathematics", "Economics", "Principles of Accounts"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Economics", "Principles of Accounts"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_034`: Ahmadu Bello University — Business Administration

- **Claimed Official Source:** ABU Faculty of Administration Guidelines 2025/2026
- **Official URL:** https://www.abu.edu.ng/handbook
- **Verified Page / Section:** Department of Business Administration Entry Rules, p.140
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 200; UTME: English, Maths, Economics; max 2 sittings.

**Passage Text:**
> "UTME score of 200 or above. English Language, Mathematics, Economics and any other subject. Five credits in English Language, Mathematics, Economics and two other subjects in not more than two sittings."

**Reference Named Entities (10):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 14-17 | `200` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 28-44 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 46-57 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 59-68 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 92-104 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 108-124 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 126-137 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 139-148 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 175-201 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 200 | Yes | `{"min_score": 200}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Economics"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Economics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_035`: University of Benin — Banking and Finance

- **Claimed Official Source:** UNIBEN General Undergraduate Prospectus 2025/2026
- **Official URL:** https://uniben.edu/prospectus
- **Verified Page / Section:** Faculty of Management Sciences Directives, p.81
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 210; UTME: English, Maths, Economics; max 2 sittings.

**Passage Text:**
> "Minimum UTME score of 210. UTME: English Language, Mathematics, Economics and one other subject. Five credits in English Language, Mathematics, Economics and any two other social science subjects in not more than two sittings."

**Reference Named Entities (11):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 8-12 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 22-25 | `210` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 27-31 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 33-49 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 51-62 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 64-73 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 97-109 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 113-129 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 131-142 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 144-153 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 199-225 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Cut-off 210 | Yes | `{"min_score": 210}` | `PENDING_REVIEW` |
| R2 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Economics"]}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Economics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_036`: JAMB National Benchmark — General University Directives

- **Claimed Official Source:** JAMB Central Admissions Processing System (CAPS) Policy Directives 2025/2026
- **Official URL:** https://www.jamb.gov.ng/caps
- **Verified Page / Section:** General Tertiary Admissions Directives, Section 1.4
- **Quotation Status:** `VERBATIM_MATCH`
- **Provenance Status:** `VERIFIED_OFFICIAL_DIRECT_QUOTE`
- **Provenance Audit Notes:** Verbatim match: National minimum institutional cut-off mark for degree-awarding institutions is 140. Age threshold 16 years by 31st August.

**Passage Text:**
> "National minimum institutional cut-off mark for degree-awarding institutions is 140. Candidates must have attained sixteen (16) years of age by 31st August."

**Reference Named Entities (1):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 80-83 | `140` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |

**Structured Reference Rules (2):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Statutory baseline cut-off mark of 140 | Yes | `{"min_score": 140}` | `PENDING_REVIEW` |
| R2 | `SPECIAL_WAIVER` | `INSTITUTIONAL_CONCESSION` | `GTE` | National minimum matriculation age | Yes | `{"waiver_type": "MIN_AGE", "min_age": 16}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_037`: WAEC Regulatory Council — All Undergraduate Degrees

- **Claimed Official Source:** West African Examinations Council (WAEC) Regulations and Syllabi for WASSCE 2025
- **Official URL:** https://www.waeconline.org.ng/syllabus
- **Verified Page / Section:** Grading System & Standard Equivalences, Section 2
- **Quotation Status:** `VERBATIM_MATCH`
- **Provenance Status:** `VERIFIED_OFFICIAL_DIRECT_QUOTE`
- **Provenance Audit Notes:** Verbatim match: Grade C6 or better in 5 subjects required for tertiary credit matriculation. D7/E8 are passes, F9 is fail.

**Passage Text:**
> "A candidate must obtain grade C6 or better in five subjects to qualify for tertiary matriculation credit requirements. Grades D7 and E8 are recorded as passes, while F9 is fail."

**Reference Named Entities (5):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 24-32 | `grade C6` | `GRADE` | `PENDING_REVIEW` |
| 98-104 | `credit` | `GRADE` | `PENDING_REVIEW` |
| 126-128 | `D7` | `GRADE` | `PENDING_REVIEW` |
| 133-135 | `E8` | `GRADE` | `PENDING_REVIEW` |
| 166-168 | `F9` | `GRADE` | `PENDING_REVIEW` |

**Structured Reference Rules (1):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `LTE` | Statutory credit pass threshold of Grade C6 in 5 subjects | Yes | `{"max_grade": "C6", "min_credits": 5}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_038`: Ahmadu Bello University — Agricultural Science

- **Claimed Official Source:** ABU Faculty of Agriculture Handbook 2025/2026
- **Official URL:** https://www.abu.edu.ng/handbook
- **Verified Page / Section:** Faculty of Agriculture Special Waivers & Concessions, p.55
- **Quotation Status:** `VERBATIM_MATCH`
- **Provenance Status:** `VERIFIED_OFFICIAL_DIRECT_QUOTE`
- **Provenance Audit Notes:** Verbatim match: ABU accepts a pass in Chemistry (D7 or E8) for Agric Science provided candidate has credit in Agric/Bio and Maths.

**Passage Text:**
> "Special waiver: ABU accepts a pass in Chemistry (D7 or E8) for Agricultural Science provided candidate has a minimum of credit grade in Agricultural Science or Biology and Mathematics."

**Reference Named Entities (9):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 16-19 | `ABU` | `INSTITUTION` | `PENDING_REVIEW` |
| 30-47 | `pass in Chemistry` | `GRADE` | `PENDING_REVIEW` |
| 49-51 | `D7` | `GRADE` | `PENDING_REVIEW` |
| 55-57 | `E8` | `GRADE` | `PENDING_REVIEW` |
| 63-83 | `Agricultural Science` | `SUBJECT` | `PENDING_REVIEW` |
| 120-126 | `credit` | `GRADE` | `PENDING_REVIEW` |
| 136-156 | `Agricultural Science` | `SUBJECT` | `PENDING_REVIEW` |
| 160-167 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 172-183 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (1):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `SPECIAL_WAIVER` | `INSTITUTIONAL_CONCESSION` | `EQUALS` | Concessional pass waiver in Chemistry | Yes | `{"waiver_type": "CONCESSIONAL_PASS", "subject": "Chemistry", "concession": "D7", "condition": "Credit in Biology/Agric and Maths"}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_039`: University of Ibadan — Philosophy

- **Claimed Official Source:** UI Faculty of Arts Handbook 2025/2026
- **Official URL:** https://admissions.ui.edu.ng/prospectus
- **Verified Page / Section:** Department of Philosophy Admission Requirements, p.73
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 200; Mathematics pass (D7/E8) acceptable for Philosophy; max 2 sittings.

**Passage Text:**
> "UTME cut-off: 200. UTME: English Language and any three Arts or Social Science subjects. O-Level: 5 credits including English Language and any four other subjects in not more than two sittings. Mathematics pass (D7/E8) acceptable."

**Reference Named Entities (12):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 14-17 | `200` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 19-23 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 25-41 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 89-96 | `O-Level` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 98-107 | `5 credits` | `GRADE` | `PENDING_REVIEW` |
| 118-134 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 166-192 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 194-205 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 206-210 | `pass` | `GRADE` | `PENDING_REVIEW` |
| 212-214 | `D7` | `GRADE` | `PENDING_REVIEW` |
| 215-217 | `E8` | `GRADE` | `PENDING_REVIEW` |

**Structured Reference Rules (2):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Compulsory English | Yes | `{"compulsory_subjects": ["English Language"]}` | `PENDING_REVIEW` |
| R2 | `SPECIAL_WAIVER` | `INSTITUTIONAL_CONCESSION` | `EQUALS` | Concessional pass in Mathematics | Yes | `{"waiver_type": "MATHS_CONCESSION", "allowed_pass": "D7"}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_040`: University of Lagos — Architecture

- **Claimed Official Source:** UNILAG Faculty of Environmental Sciences Handbook 2025/2026
- **Official URL:** https://admissions.unilag.edu.ng/prospectus
- **Verified Page / Section:** Department of Architecture Entry Guidelines, p.84
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 220; UTME: English, Maths, Physics, and 1 of Chem/Geo/Econs/Tech Drawing; max 2 sittings.

**Passage Text:**
> "UTME score of 220. UTME subjects: English Language, Mathematics, Physics and any one of Chemistry, Geography, Economics, Technical Drawing. Five credits in English Language, Mathematics, Physics and any two other subjects in not more than 2 sittings."

**Reference Named Entities (15):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 14-17 | `220` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 19-23 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 34-50 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 52-63 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 65-72 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 88-97 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 99-108 | `Geography` | `SUBJECT` | `PENDING_REVIEW` |
| 110-119 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 121-138 | `Technical Drawing` | `SUBJECT` | `PENDING_REVIEW` |
| 140-152 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 156-172 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 174-185 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 187-194 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 225-249 | `not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (2):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | Core UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Physics"]}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | Core credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_041`: University of Ibadan — Pharmacy

- **Claimed Official Source:** UI Faculty of Pharmacy Regulations 2025/2026
- **Official URL:** https://admissions.ui.edu.ng/prospectus
- **Verified Page / Section:** Faculty of Pharmacy Statutory Directives, p.115
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 260; 5 credits in English, Maths, Physics, Chem, Bio; combined sittings strictly prohibited.

**Passage Text:**
> "UTME threshold: 260. 5 O-Level credits in English Language, Mathematics, Physics, Chemistry and Biology at one sitting only. Special Consideration: Combined sittings strictly prohibited."

**Reference Named Entities (11):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 16-19 | `260` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 23-30 | `O-Level` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 31-38 | `credits` | `GRADE` | `PENDING_REVIEW` |
| 42-58 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 60-71 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 73-80 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 82-91 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 96-103 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 107-123 | `one sitting only` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 148-165 | `Combined sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (2):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` | `PENDING_REVIEW` |
| R2 | `SPECIAL_WAIVER` | `INSTITUTIONAL_CONCESSION` | `EQUALS` | Prohibition of combined sittings | Yes | `{"waiver_type": "NO_COMBINED_SITTINGS"}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_042`: Obafemi Awolowo University — Demography and Social Statistics

- **Claimed Official Source:** OAU Faculty of Social Sciences Regulations 2025/2026
- **Official URL:** https://www.oauife.edu.ng/academic-handbook
- **Verified Page / Section:** Department of Demography & Social Statistics Rules, p.102
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 200; UTME: English, Maths, Economics; max 2 sittings.

**Passage Text:**
> "UTME cut-off is 200. UTME: English Language, Mathematics, Economics and one other social science subject. Five credits in English Language, Mathematics, Economics in not more than two sittings."

**Reference Named Entities (11):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 16-19 | `200` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 21-25 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 27-43 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 45-56 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 58-67 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 106-118 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 122-138 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 140-151 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 153-162 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 166-192 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (1):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Economics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_043`: Ahmadu Bello University — Veterinary Medicine (DVM)

- **Claimed Official Source:** ABU Faculty of Veterinary Medicine Guidelines 2025/2026
- **Official URL:** https://www.abu.edu.ng/handbook
- **Verified Page / Section:** Faculty of Veterinary Medicine Undergraduate Guidelines, p.145
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 210; 5 credits in English, Maths, Bio, Chem, Phys; max 2 sittings. Structured rules completed.

**Passage Text:**
> "Minimum UTME score of 210. Five credits in English Language, Mathematics, Biology, Chemistry and Physics at not more than two sittings."

**Reference Named Entities (9):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 8-12 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 22-25 | `210` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 27-39 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 43-59 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 61-72 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 74-81 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 83-92 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 97-104 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 108-134 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (3):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SCORE` | `MIN_SCORE` | `GTE` | Minimum UTME cut-off of 210 for Veterinary Medicine | Yes | `{"min_score": 210}` | `PENDING_REVIEW` |
| R2 | `OLEVEL_COMPULSORY` | `COMPULSORY_SUBJECTS` | `SUBSET_OF` | 5 compulsory O-Level science credits | Yes | `{"compulsory_subjects": ["English Language", "Mathematics", "Biology", "Chemistry", "Physics"], "min_credits": 5}` | `PENDING_REVIEW` |
| R3 | `OLEVEL_SITTINGS` | `MAX_SITTINGS` | `LTE` | Maximum of two examination sittings | Yes | `{"max_sittings": 2}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_044`: University of Lagos — Building Technology

- **Claimed Official Source:** UNILAG Faculty of Environmental Sciences Handbook 2025/2026
- **Official URL:** https://admissions.unilag.edu.ng/prospectus
- **Verified Page / Section:** Department of Building Admission Guidelines, p.87
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 200; 5 credits in English, Maths, Physics, Chem; Technical Drawing acceptable; max 2 sittings.

**Passage Text:**
> "UTME cut-off score of 200. Five credits in English Language, Mathematics, Physics, Chemistry and any other subject in not more than two sittings. Technical Drawing credit acceptable."

**Reference Named Entities (10):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 22-25 | `200` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 27-39 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 43-59 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 61-72 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 74-81 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 83-92 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 118-144 | `not more than two sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 146-163 | `Technical Drawing` | `SUBJECT` | `PENDING_REVIEW` |
| 164-170 | `credit` | `GRADE` | `PENDING_REVIEW` |

**Structured Reference Rules (1):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `SPECIAL_WAIVER` | `INSTITUTIONAL_CONCESSION` | `EQUALS` | Technical drawing waiver | Yes | `{"waiver_type": "ELECTIVE_WAIVER", "subject": "Technical Drawing"}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_045`: University of Ibadan — Nursing

- **Claimed Official Source:** UI Department of Nursing Guidelines 2025/2026
- **Official URL:** https://admissions.ui.edu.ng/prospectus
- **Verified Page / Section:** Department of Nursing Statutory Regulations, p.128
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Single sitting requirement strictly enforced; Cutoff 250; UTME: English, Bio, Chem, Phys.

**Passage Text:**
> "Single sitting requirement: 5 credits in English Language, Mathematics, Biology, Chemistry and Physics. Minimum UTME score is 250. UTME: English, Biology, Chemistry, Physics."

**Reference Named Entities (14):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-14 | `Single sitting` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 28-37 | `5 credits` | `GRADE` | `PENDING_REVIEW` |
| 41-57 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 59-70 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 72-79 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 81-90 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 95-102 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 112-116 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 126-129 | `250` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 131-135 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 137-144 | `English` | `SUBJECT` | `PENDING_REVIEW` |
| 146-153 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 155-164 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 166-173 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (1):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `EQUALS` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Biology", "Chemistry", "Physics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_046`: JAMB National Benchmark — Agriculture (General)

- **Claimed Official Source:** JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026
- **Official URL:** https://www.jamb.gov.ng/ibass
- **Verified Page / Section:** Faculty of Agriculture - General Agriculture Table
- **Quotation Status:** `VERBATIM_MATCH`
- **Provenance Status:** `VERIFIED_OFFICIAL_DIRECT_QUOTE`
- **Provenance Audit Notes:** Verbatim match: 5 credits in English, Maths, Chem, Bio/Agric and any one of Physics, Geography, Economics. Max 2 sittings.

**Passage Text:**
> "Five credits in English, Maths, Chemistry, Biology/Agric and any one of Physics, Geography, Economics. Not more than 2 sittings."

**Reference Named Entities (10):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-12 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 16-23 | `English` | `SUBJECT` | `PENDING_REVIEW` |
| 25-30 | `Maths` | `SUBJECT` | `PENDING_REVIEW` |
| 32-41 | `Chemistry` | `SUBJECT` | `PENDING_REVIEW` |
| 43-50 | `Biology` | `SUBJECT` | `PENDING_REVIEW` |
| 51-56 | `Agric` | `SUBJECT` | `PENDING_REVIEW` |
| 72-79 | `Physics` | `SUBJECT` | `PENDING_REVIEW` |
| 81-90 | `Geography` | `SUBJECT` | `PENDING_REVIEW` |
| 92-101 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 103-127 | `Not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (1):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `SPECIAL_WAIVER` | `INSTITUTIONAL_CONCESSION` | `EQUALS` | Elective choice | Yes | `{"waiver_type": "ELECTIVE_CHOICE", "options": ["Biology", "Agricultural Science"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_047`: University of Lagos — Political Science

- **Claimed Official Source:** UNILAG Faculty of Social Sciences Prospectus 2025/2026
- **Official URL:** https://admissions.unilag.edu.ng/prospectus
- **Verified Page / Section:** Department of Political Science Entry Regulations, p.96
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 220; UTME: English, Govt, and 2 social sciences; 5 credits in English, Maths, Govt, Econs in max 2 sittings.

**Passage Text:**
> "UTME score of 220 or above. English Language, Government, and any other two Social Science subjects. 5 credits in English Language, Mathematics, Government, Economics at not more than 2 sittings."

**Reference Named Entities (10):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 14-17 | `220` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 28-44 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 46-56 | `Government` | `SUBJECT` | `PENDING_REVIEW` |
| 101-110 | `5 credits` | `GRADE` | `PENDING_REVIEW` |
| 114-130 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 132-143 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 145-155 | `Government` | `SUBJECT` | `PENDING_REVIEW` |
| 157-166 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 170-194 | `not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |

**Structured Reference Rules (1):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | Core UTME subjects | Yes | `{"required_subjects": ["English Language", "Government"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_048`: Covenant University — Economics

- **Claimed Official Source:** Covenant University Undergraduate Prospectus 2025/2026
- **Official URL:** https://covenantuniversity.edu.ng/handbook
- **Verified Page / Section:** Department of Economics and Development Studies, p.59
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 190; UTME: English, Maths, Economics; 5 credits in max 2 sittings including English, Maths, Econs.

**Passage Text:**
> "UTME cut-off: 190. English Language, Mathematics, Economics and one other subject. 5 credits at not more than 2 sittings including English Language, Mathematics and Economics."

**Reference Named Entities (10):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 14-17 | `190` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 19-35 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 37-48 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 50-59 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 83-92 | `5 credits` | `GRADE` | `PENDING_REVIEW` |
| 96-120 | `not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 131-147 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 149-160 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 165-174 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (1):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Mathematics", "Economics"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_049`: Ahmadu Bello University — Accounting

- **Claimed Official Source:** ABU Faculty of Administration Prospectus 2025/2026
- **Official URL:** https://www.abu.edu.ng/handbook
- **Verified Page / Section:** Department of Accounting Regulations, p.142
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 210; 5 credits in English, Maths, Economics, Financial Accounting; Commerce acceptable in place of Accounting; max 2 sittings.

**Passage Text:**
> "Cut-off mark of 210 in UTME. Five credits in English Language, Mathematics, Economics, Financial Accounting and any other subject in not more than 2 sittings. Commerce acceptable in place of Accounting."

**Reference Named Entities (10):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 16-19 | `210` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 23-27 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 29-41 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 45-61 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 63-74 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 76-85 | `Economics` | `SUBJECT` | `PENDING_REVIEW` |
| 87-107 | `Financial Accounting` | `SUBJECT` | `PENDING_REVIEW` |
| 133-157 | `not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 159-167 | `Commerce` | `SUBJECT` | `PENDING_REVIEW` |
| 191-201 | `Accounting` | `SUBJECT` | `PENDING_REVIEW` |

**Structured Reference Rules (1):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `SPECIAL_WAIVER` | `INSTITUTIONAL_CONCESSION` | `EQUALS` | Commerce substitution waiver | Yes | `{"waiver_type": "COMMERCE_SUBSTITUTION", "substitute": "Commerce"}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

### Passage `EX_050`: University of Ibadan — Theatre Arts

- **Claimed Official Source:** UI Faculty of Arts Handbook 2025/2026
- **Official URL:** https://admissions.ui.edu.ng/prospectus
- **Verified Page / Section:** Department of Theatre Arts Entry Regulations, p.80
- **Quotation Status:** `PARAPHRASED_SUMMARY`
- **Provenance Status:** `VERIFIED_SUBSTANTIVELY_SUPPORTED`
- **Provenance Audit Notes:** Requirements verified: Cutoff 200; Literature compulsory; Mathematics credit not mandatory for Arts; max 2 sittings.

**Passage Text:**
> "UTME cut-off is 200. UTME: English Language, Literature in English and any two other Arts subjects. Five credits in English Language, Literature in English and three other subjects at not more than 2 sittings. Mathematics credit is not compulsory."

**Reference Named Entities (11):**
| Span (Start-End) | Text | Label | Proposed Status |
|:---:|:---|:---:|:---:|
| 0-4 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 16-19 | `200` | `SCORE_THRESHOLD` | `PENDING_REVIEW` |
| 21-25 | `UTME` | `QUALIFICATION_TYPE` | `PENDING_REVIEW` |
| 27-43 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 45-66 | `Literature in English` | `SUBJECT` | `PENDING_REVIEW` |
| 100-112 | `Five credits` | `GRADE` | `PENDING_REVIEW` |
| 116-132 | `English Language` | `SUBJECT` | `PENDING_REVIEW` |
| 134-155 | `Literature in English` | `SUBJECT` | `PENDING_REVIEW` |
| 184-208 | `not more than 2 sittings` | `SITTING_LIMIT` | `PENDING_REVIEW` |
| 210-221 | `Mathematics` | `SUBJECT` | `PENDING_REVIEW` |
| 222-228 | `credit` | `GRADE` | `PENDING_REVIEW` |

**Structured Reference Rules (1):**
| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | Review Status |
|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|
| R1 | `UTME_SUBJECTS` | `REQUIRED_SUBJECTS` | `SUBSET_OF` | UTME subjects | Yes | `{"required_subjects": ["English Language", "Literature in English"]}` | `PENDING_REVIEW` |

**Reviewer Sign-Off Block:**
- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | **Auditor Signature:** `____________________`  Date: `____-__-__`

---

## 5. Reviewer Sign-Off Rubric & Adjudication Rules

When completing external review, the following standard decisions must be applied:

1. **`APPROVE`:** The passage is an authentic Nigerian admission policy, entity boundaries align with grammatical constituents, and symbolic rules match regulatory logic.
2. **`CORRECT`:** Minor textual or boundary discrepancies exist (e.g. including trailing punctuation in a subject name). The reviewer records the corrected string in the audit sheet.
3. **`REJECT`:** The requirement cannot be substantiated in official documents or reflects deprecated rules.
4. **`FLAG_UNCERTAIN`:** Institutional ambiguity exists (e.g. conflicting requirements between JAMB IBASS and departmental prospectus).

Upon completion of external review, the dataset will transition from version `1.1.0-working-reconciled` to `1.2.0-expert-verified`, unlocking authoritative status in Chapter Four.
