# Independent Annotation Review Workbook (EXP-01 Pre-requisite)

**Dataset**: `data/gold_standard/nlp_policy_corpus_verified_working.json`
**Provenance Evidence**: `docs/chapter4/passage_provenance_audit.csv`
**Date Generated**: 2026-11-06
**Review Status**: **Open for Independent Human Validation**

---

## 1. Reviewer Instructions
For each passage below, qualified admissions evaluators must:
1. Verify that the **Passage Text** correctly reflects the cited **Source Document**.
2. Inspect the **Draft Entity Spans** for correctness (exact token boundaries).
3. Inspect the **Draft Constraint Rules** (Type, Operator, Target Value).
4. Record your determination (`APPROVED`, `MODIFIED`, or `REJECTED`) and notes in the review table.

---

## 2. Passage Review Entries (50 Passages)

### EX_001: University of Ibadan — Medicine and Surgery (MBBS)
- **Source**: UI College of Medicine Statutory Regulations & MBBS Guidelines 2025/2026 (College of Medicine Regulations, Section 3.2 (MBBS Entry Standards))
- **Official Portal**: [https://med.ui.edu.ng/medicine-surgery](https://med.ui.edu.ng/medicine-surgery)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Candidates must possess five (5) O-Level credit passes in English Language, Mathematics, Biology, Chemistry, and Physics at not more than one (1) sitting in WAEC/NECO. Minimum UTME score is 280. UTME Subjects: English Language, Biology, Chemistry, and Physics."

- **Draft Entity Spans (17 total)**:
  - `[QUALIFICATION_TYPE]`: "O-Level" (offsets: 33–40)
  - `[GRADE]`: "credit passes" (offsets: 41–54)
  - `[SUBJECT]`: "English Language" (offsets: 58–74)
  - `[SUBJECT]`: "Mathematics" (offsets: 76–87)
  - `[SUBJECT]`: "Biology" (offsets: 89–96)
  - `[SUBJECT]`: "Chemistry" (offsets: 98–107)
  - *(and 11 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 1}` — *Single sitting restriction for MBBS*
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 280}` — *Minimum merit cut-off of 280*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Biology", "Chemistry", "Physics"], "min_credits": 5}` — *5 compulsory clinical credits*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Biology", "Chemistry", "Physics"]}` — *Mandatory 4-subject medical combination*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_002: University of Lagos — Medicine and Surgery (MBBS)
- **Source**: UNILAG College of Medicine Regulations & Admissions Bulletin 2025/2026 (College of Medicine General Entry Requirements, Clause 4.1)
- **Official Portal**: [https://admissions.unilag.edu.ng/prospectus](https://admissions.unilag.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Five credits at one sitting in English Language, Mathematics, Biology, Chemistry, and Physics. UTME subjects: English, Physics, Chemistry, and Biology. Institutional screening threshold: 250."

- **Draft Entity Spans (13 total)**:
  - `[GRADE]`: "Five credits" (offsets: 0–12)
  - `[SITTING_LIMIT]`: "one sitting" (offsets: 16–27)
  - `[SUBJECT]`: "English Language" (offsets: 31–47)
  - `[SUBJECT]`: "Mathematics" (offsets: 49–60)
  - `[SUBJECT]`: "Biology" (offsets: 62–69)
  - `[SUBJECT]`: "Chemistry" (offsets: 71–80)
  - *(and 7 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 1}` — *Single sitting requirement*
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 250}` — *Minimum screening score of 250*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Biology", "Chemistry", "Physics"]}` — *5 compulsory O-Level science credits*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Physics", "Chemistry", "Biology"]}` — *UTME 4-subject combination*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_003: Obafemi Awolowo University — Nursing Science (B.N.Sc)
- **Source**: OAU Faculty of Basic Medical Sciences Screening Directives 2025/2026 (Department of Nursing Science Admission Guidelines, Section 2)
- **Official Portal**: [https://admissions.oauife.edu.ng/screening](https://admissions.oauife.edu.ng/screening)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Candidates must score at least 240 in UTME. O'Level requirements: 5 credits at a single sitting in English, Mathematics, Biology, Chemistry, and Physics. UTME subjects: English, Biology, Chemistry, Physics."

- **Draft Entity Spans (15 total)**:
  - `[SCORE_THRESHOLD]`: "240" (offsets: 31–34)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 38–42)
  - `[QUALIFICATION_TYPE]`: "O'Level" (offsets: 44–51)
  - `[GRADE]`: "5 credits" (offsets: 66–75)
  - `[SITTING_LIMIT]`: "a single sitting" (offsets: 79–95)
  - `[SUBJECT]`: "English" (offsets: 99–106)
  - *(and 9 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 240}` — *Minimum cut-off score of 240*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 1}` — *Single sitting restriction*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Biology", "Chemistry", "Physics"]}` — *5 compulsory O-Level credits*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Biology", "Chemistry", "Physics"]}` — *UTME subjects*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_004: Ahmadu Bello University — Pharmacy (Pharm.D)
- **Source**: ABU Faculty of Pharmaceutical Sciences Guidelines 2025/2026 (Faculty of Pharmaceutical Sciences Undergraduate Catalog, p.135)
- **Official Portal**: [https://www.abu.edu.ng/handbook](https://www.abu.edu.ng/handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Minimum UTME score of 230. Candidates must have five credit passes in Mathematics, English Language, Physics, Chemistry and Biology at not more than two sittings."

- **Draft Entity Spans (9 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 8–12)
  - `[SCORE_THRESHOLD]`: "230" (offsets: 22–25)
  - `[GRADE]`: "five credit passes" (offsets: 48–66)
  - `[SUBJECT]`: "Mathematics" (offsets: 70–81)
  - `[SUBJECT]`: "English Language" (offsets: 83–99)
  - `[SUBJECT]`: "Physics" (offsets: 101–108)
  - *(and 3 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 230}` — *Cut-off 230*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Maximum 2 sittings*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["Mathematics", "English Language", "Physics", "Chemistry", "Biology"]}` — *5 compulsory subjects*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_005: University of Ibadan — Dentistry (BDS)
- **Source**: UI Faculty of Dentistry Academic Regulations 2025/2026 (Faculty of Dentistry Admission Requirements, Section 4.1)
- **Official Portal**: [https://admissions.ui.edu.ng/prospectus](https://admissions.ui.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Five O-Level credits in English Language, Mathematics, Physics, Chemistry, Biology at one sitting. UTME score >= 270. UTME: English, Biology, Chemistry, Physics."

- **Draft Entity Spans (15 total)**:
  - `[QUALIFICATION_TYPE]`: "O-Level" (offsets: 5–12)
  - `[GRADE]`: "credits" (offsets: 13–20)
  - `[SUBJECT]`: "English Language" (offsets: 24–40)
  - `[SUBJECT]`: "Mathematics" (offsets: 42–53)
  - `[SUBJECT]`: "Physics" (offsets: 55–62)
  - `[SUBJECT]`: "Chemistry" (offsets: 64–73)
  - *(and 9 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 1}` — *Single sitting rule*
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 270}` — *Cut-off 270*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` — *Compulsory science credits*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Biology", "Chemistry", "Physics"]}` — *UTME subject combination*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_006: JAMB National Benchmark — Physiology
- **Source**: JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026 (Section: Faculty of Basic Medical Sciences - Physiology)
- **Official Portal**: [https://www.jamb.gov.ng/ibass](https://www.jamb.gov.ng/ibass)
- **Quotation Status**: `VERBATIM_MATCH`
- **Passage Text**:
  > "UTME Subjects: English Language, Biology, Chemistry, and Physics. Five SSCE credit passes in English Language, Mathematics, Physics, Chemistry and Biology in not more than two sittings. National minimum cut-off is 160."

- **Draft Entity Spans (14 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SUBJECT]`: "English Language" (offsets: 15–31)
  - `[SUBJECT]`: "Biology" (offsets: 33–40)
  - `[SUBJECT]`: "Chemistry" (offsets: 42–51)
  - `[SUBJECT]`: "Physics" (offsets: 57–64)
  - `[QUALIFICATION_TYPE]`: "SSCE" (offsets: 71–75)
  - *(and 8 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Biology", "Chemistry", "Physics"]}` — *UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` — *5 compulsory credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 160}` — *Cut-off 160*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_007: University of Lagos — Physiotherapy
- **Source**: UNILAG Undergraduate Student Handbook 2025/2026 (College of Medicine Physiotherapy Entry Requirements, p.89)
- **Official Portal**: [https://admissions.unilag.edu.ng/prospectus](https://admissions.unilag.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Candidates must obtain five credits in English Language, Mathematics, Physics, Chemistry, Biology at one sitting only. Minimum score in UTME is 230."

- **Draft Entity Spans (9 total)**:
  - `[GRADE]`: "five credits" (offsets: 23–35)
  - `[SUBJECT]`: "English Language" (offsets: 39–55)
  - `[SUBJECT]`: "Mathematics" (offsets: 57–68)
  - `[SUBJECT]`: "Physics" (offsets: 70–77)
  - `[SUBJECT]`: "Chemistry" (offsets: 79–88)
  - `[SUBJECT]`: "Biology" (offsets: 90–97)
  - *(and 3 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` — *5 compulsory credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 1}` — *Single sitting*
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 230}` — *Cutoff 230*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_008: University of Ibadan — Medical Laboratory Science (BMLS)
- **Source**: UI Faculty of Allied Health Sciences Guidelines 2025/2026 (Department of Medical Laboratory Science Regulations, p.125)
- **Official Portal**: [https://admissions.ui.edu.ng/prospectus](https://admissions.ui.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME cut-off is 240. O'Level: 5 credits in English, Maths, Physics, Chemistry and Biology at one sitting. Special remark: UI does not accept combined sittings for Medical Laboratory Science."

- **Draft Entity Spans (13 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "240" (offsets: 16–19)
  - `[QUALIFICATION_TYPE]`: "O'Level" (offsets: 21–28)
  - `[GRADE]`: "5 credits" (offsets: 30–39)
  - `[SUBJECT]`: "English" (offsets: 43–50)
  - `[SUBJECT]`: "Maths" (offsets: 52–57)
  - *(and 7 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 240}` — *Cut-off 240*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` — *5 compulsory credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 1}` — *Single sitting*
  - `SPECIAL_WAIVER`: INSTITUTIONAL_CONCESSION EQUALS `{"waiver_type": "NO_COMBINED_SITTINGS", "detail": "UI does not accept combined sittings"}` — *Special remark on sittings*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_009: University of Benin — Medicine and Surgery
- **Source**: UNIBEN General Undergraduate Prospectus & Degree Requirements 2025/2026 (College of Medical Sciences Entry Regulations, p.63)
- **Official Portal**: [https://uniben.edu/prospectus](https://uniben.edu/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Minimum UTME cut-off is 260. Single sitting requirement of five credit passes in English Language, Mathematics, Physics, Chemistry, Biology."

- **Draft Entity Spans (9 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 8–12)
  - `[SCORE_THRESHOLD]`: "260" (offsets: 24–27)
  - `[SITTING_LIMIT]`: "Single sitting" (offsets: 29–43)
  - `[GRADE]`: "five credit passes" (offsets: 59–77)
  - `[SUBJECT]`: "English Language" (offsets: 81–97)
  - `[SUBJECT]`: "Mathematics" (offsets: 99–110)
  - *(and 3 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 260}` — *Cut-off 260*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 1}` — *Single sitting*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` — *5 credits*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_010: Bayero University Kano — Radiography
- **Source**: BUK Faculty of Allied Health Sciences Handbook 2025/2026 (Faculty of Allied Health Sciences Guidelines, p.77)
- **Official Portal**: [https://buk.edu.ng/admissions](https://buk.edu.ng/admissions)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Cut-off mark of 220 in UTME. Five credits in English Language, Mathematics, Physics, Chemistry, Biology at not more than two sittings. UTME: English, Physics, Chemistry, Biology."

- **Draft Entity Spans (14 total)**:
  - `[SCORE_THRESHOLD]`: "220" (offsets: 16–19)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 23–27)
  - `[GRADE]`: "Five credits" (offsets: 29–41)
  - `[SUBJECT]`: "English Language" (offsets: 45–61)
  - `[SUBJECT]`: "Mathematics" (offsets: 63–74)
  - `[SUBJECT]`: "Physics" (offsets: 76–83)
  - *(and 8 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 220}` — *Cut-off 220*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` — *5 credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *2 sittings allowed*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Physics", "Chemistry", "Biology"]}` — *UTME subjects*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_011: Ahmadu Bello University — Mechanical Engineering (B.Eng)
- **Source**: ABU Faculty of Engineering Handbook 2025/2026 (Department of Mechanical Engineering Requirements & Waivers, p.162)
- **Official Portal**: [https://www.abu.edu.ng/handbook](https://www.abu.edu.ng/handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Candidates must score a minimum of 220 in UTME. Five credit passes in English Language, Mathematics, Physics, Chemistry and any other science subject in not more than two sittings. Special Consideration: ABU accepts Further Mathematics or Technical Drawing in place of Chemistry."

- **Draft Entity Spans (12 total)**:
  - `[SCORE_THRESHOLD]`: "220" (offsets: 35–38)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 42–46)
  - `[GRADE]`: "Five credit passes" (offsets: 48–66)
  - `[SUBJECT]`: "English Language" (offsets: 70–86)
  - `[SUBJECT]`: "Mathematics" (offsets: 88–99)
  - `[SUBJECT]`: "Physics" (offsets: 101–108)
  - *(and 6 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 220}` — *Cut-off 220*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *Compulsory subjects*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*
  - `SPECIAL_WAIVER`: INSTITUTIONAL_CONCESSION EQUALS `{"waiver_type": "SUBJECT_SUBSTITUTION", "substitute": ["Further Mathematics", "Technical Drawing"], "replaced": "Chemistry"}` — *ABU subject substitution waiver*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_012: University of Lagos — Electrical and Electronics Engineering
- **Source**: UNILAG Faculty of Engineering Prospectus 2025/2026 (Faculty of Engineering Departmental Cut-Offs & Prerequisites, p.105)
- **Official Portal**: [https://admissions.unilag.edu.ng/prospectus](https://admissions.unilag.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME subjects required: English Language, Mathematics, Physics, and Chemistry. Minimum departmental cut-off score is 240. Five O-Level credits in English Language, Mathematics, Further Mathematics, Physics and Chemistry at not more than two sittings."

- **Draft Entity Spans (14 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SUBJECT]`: "English Language" (offsets: 24–40)
  - `[SUBJECT]`: "Mathematics" (offsets: 42–53)
  - `[SUBJECT]`: "Physics" (offsets: 55–62)
  - `[SUBJECT]`: "Chemistry" (offsets: 68–77)
  - `[SCORE_THRESHOLD]`: "240" (offsets: 117–120)
  - *(and 8 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *UTME 4 subjects*
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 240}` — *Cut-off 240*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Further Mathematics", "Physics", "Chemistry"]}` — *5 compulsory credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_013: University of Ibadan — Mechanical Engineering
- **Source**: UI Faculty of Technology Regulations 2025/2026 (Department of Mechanical Engineering Entry Requirements, p.146)
- **Official Portal**: [https://admissions.ui.edu.ng/prospectus](https://admissions.ui.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Minimum UTME cut-off is 240. 5 credits in English Language, Mathematics, Physics, Chemistry and Further Mathematics at not more than two sittings. UTME combination: English, Mathematics, Physics, Chemistry."

- **Draft Entity Spans (14 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 8–12)
  - `[SCORE_THRESHOLD]`: "240" (offsets: 24–27)
  - `[GRADE]`: "5 credits" (offsets: 29–38)
  - `[SUBJECT]`: "English Language" (offsets: 42–58)
  - `[SUBJECT]`: "Mathematics" (offsets: 60–71)
  - `[SUBJECT]`: "Physics" (offsets: 73–80)
  - *(and 8 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 240}` — *Cut-off 240*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Further Mathematics"]}` — *5 compulsory credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *UTME subjects*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_014: Federal University of Technology Akure — Civil Engineering
- **Source**: FUTA School of Engineering Regulations 2025/2026 (School of Engineering & Engineering Technology Regulations, p.58)
- **Official Portal**: [https://futa.edu.ng/handbook](https://futa.edu.ng/handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME score of 200 and above. UTME subjects: English Language, Mathematics, Physics and Chemistry. Five credits in English, Maths, Physics, Chemistry, and any other science subject in not more than 2 sittings."

- **Draft Entity Spans (13 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "200" (offsets: 14–17)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 29–33)
  - `[SUBJECT]`: "English Language" (offsets: 44–60)
  - `[SUBJECT]`: "Mathematics" (offsets: 62–73)
  - `[SUBJECT]`: "Physics" (offsets: 75–82)
  - *(and 7 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 200}` — *Cut-off 200*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *Compulsory credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_015: Ahmadu Bello University — Chemical Engineering
- **Source**: ABU Faculty of Engineering Regulations 2025/2026 (Department of Chemical Engineering Entry Regulations, p.168)
- **Official Portal**: [https://www.abu.edu.ng/handbook](https://www.abu.edu.ng/handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME Cut-off mark: 220. Five O'level credit passes in English Language, Mathematics, Physics, Chemistry and Biology or Further Mathematics. Not more than two sittings."

- **Draft Entity Spans (11 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "220" (offsets: 19–22)
  - `[QUALIFICATION_TYPE]`: "O'level" (offsets: 29–36)
  - `[GRADE]`: "credit passes" (offsets: 37–50)
  - `[SUBJECT]`: "English Language" (offsets: 54–70)
  - `[SUBJECT]`: "Mathematics" (offsets: 72–83)
  - *(and 5 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 220}` — *Cut-off 220*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *4 core compulsory credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*
  - `SPECIAL_WAIVER`: INSTITUTIONAL_CONCESSION EQUALS `{"waiver_type": "ALTERNATIVE_ELECTIVE", "options": ["Biology", "Further Mathematics"]}` — *5th credit option*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_016: University of Nigeria Nsukka — Electronic Engineering
- **Source**: UNN Academic Calendar & Admission Prospectus 2025/2026 (Faculty of Engineering Electronic Engineering Entry Rules, p.91)
- **Official Portal**: [https://unn.edu.ng/prospectus](https://unn.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Minimum UTME score of 220. UTME: English Language, Mathematics, Physics, Chemistry. Five credits in WAEC/NECO at not more than two sittings."

- **Draft Entity Spans (11 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 8–12)
  - `[SCORE_THRESHOLD]`: "220" (offsets: 22–25)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 27–31)
  - `[SUBJECT]`: "English Language" (offsets: 33–49)
  - `[SUBJECT]`: "Mathematics" (offsets: 51–62)
  - `[SUBJECT]`: "Physics" (offsets: 64–71)
  - *(and 5 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 220}` — *Cut-off 220*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *UTME subjects*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_017: Covenant University — Petroleum Engineering
- **Source**: Covenant University Student Handbook & Academic Catalog 2025/2026 (College of Engineering Petroleum Engineering Guidelines, p.44)
- **Official Portal**: [https://covenantuniversity.edu.ng/handbook](https://covenantuniversity.edu.ng/handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Candidate must score at least 200 in UTME. Five credits at not more than two sittings in English Language, Mathematics, Physics, Chemistry and Further Mathematics or Technical Drawing."

- **Draft Entity Spans (10 total)**:
  - `[SCORE_THRESHOLD]`: "200" (offsets: 30–33)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 37–41)
  - `[GRADE]`: "Five credits" (offsets: 43–55)
  - `[SITTING_LIMIT]`: "not more than two sittings" (offsets: 59–85)
  - `[SUBJECT]`: "English Language" (offsets: 89–105)
  - `[SUBJECT]`: "Mathematics" (offsets: 107–118)
  - *(and 4 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 200}` — *Cut-off 200*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *Core subjects*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_018: JAMB National Benchmark — Agricultural Engineering
- **Source**: JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026 (Faculty of Engineering / Technology - Agricultural Engineering)
- **Official Portal**: [https://www.jamb.gov.ng/ibass](https://www.jamb.gov.ng/ibass)
- **Quotation Status**: `VERBATIM_MATCH`
- **Passage Text**:
  > "UTME subjects: English Language, Mathematics, Physics and Chemistry. Five credits in English Language, Mathematics, Physics, Chemistry and Biology/Agricultural Science in not more than 2 sittings."

- **Draft Entity Spans (13 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SUBJECT]`: "English Language" (offsets: 15–31)
  - `[SUBJECT]`: "Mathematics" (offsets: 33–44)
  - `[SUBJECT]`: "Physics" (offsets: 46–53)
  - `[SUBJECT]`: "Chemistry" (offsets: 58–67)
  - `[GRADE]`: "Five credits" (offsets: 69–81)
  - *(and 7 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *Compulsory credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*
  - `SPECIAL_WAIVER`: INSTITUTIONAL_CONCESSION EQUALS `{"waiver_type": "ALTERNATIVE_CREDIT", "options": ["Biology", "Agricultural Science"]}` — *Alternative credit for 5th subject*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_019: Federal University of Technology Minna — Telecommunication Engineering
- **Source**: FUTMINNA Admission Guidelines 2025/2026 (School of Engineering & Engineering Technology Regulations, p.71)
- **Official Portal**: [https://futminna.edu.ng/admissions](https://futminna.edu.ng/admissions)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Minimum UTME score of 190. Candidates must present five credit passes in not more than 2 sittings including English Language, Mathematics, Physics and Chemistry."

- **Draft Entity Spans (8 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 8–12)
  - `[SCORE_THRESHOLD]`: "190" (offsets: 22–25)
  - `[GRADE]`: "five credit passes" (offsets: 51–69)
  - `[SITTING_LIMIT]`: "not more than 2 sittings" (offsets: 73–97)
  - `[SUBJECT]`: "English Language" (offsets: 108–124)
  - `[SUBJECT]`: "Mathematics" (offsets: 126–137)
  - *(and 2 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 190}` — *Cut-off 190*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *Compulsory credits*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_020: Obafemi Awolowo University — Computer Engineering
- **Source**: OAU Faculty of Technology Handbook 2025/2026 (Department of Computer Science & Engineering Directives, p.112)
- **Official Portal**: [https://www.oauife.edu.ng/academic-handbook](https://www.oauife.edu.ng/academic-handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Departmental cut-off is 250 in UTME. UTME Subjects: English Language, Mathematics, Physics and Chemistry. Five credits in English, Maths, Physics, Chemistry and Further Maths at one or two sittings."

- **Draft Entity Spans (14 total)**:
  - `[SCORE_THRESHOLD]`: "250" (offsets: 24–27)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 31–35)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 37–41)
  - `[SUBJECT]`: "English Language" (offsets: 52–68)
  - `[SUBJECT]`: "Mathematics" (offsets: 70–81)
  - `[SUBJECT]`: "Physics" (offsets: 83–90)
  - *(and 8 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 250}` — *Cut-off 250*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Further Mathematics"]}` — *5 credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_021: University of Lagos — Computer Science (B.Sc)
- **Source**: UNILAG Department of Computer Science Undergraduate Admission Guide 2025/2026 (Undergraduate Admissions, Special Prerequisite Criteria)
- **Official Portal**: [https://science.unilag.edu.ng/departments/computer-science](https://science.unilag.edu.ng/departments/computer-science)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME Score threshold: 220. UTME Subjects: English Language, Mathematics, Physics and Chemistry. Five O-Level credits in English Language, Mathematics, Further Mathematics, Physics and Chemistry in not more than two sittings."

- **Draft Entity Spans (15 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "220" (offsets: 22–25)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 27–31)
  - `[SUBJECT]`: "English Language" (offsets: 42–58)
  - `[SUBJECT]`: "Mathematics" (offsets: 60–71)
  - `[SUBJECT]`: "Physics" (offsets: 73–80)
  - *(and 9 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 220}` — *Cut-off 220*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Further Mathematics", "Physics", "Chemistry"]}` — *5 credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_022: University of Ibadan — Computer Science
- **Source**: UI Faculty of Science Handbook 2025/2026 (Department of Computer Science Entry Regulations, p.156)
- **Official Portal**: [https://admissions.ui.edu.ng/prospectus](https://admissions.ui.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Minimum UTME cut-off is 220. 5 credit passes in English Language, Mathematics, Physics, Chemistry and Biology at not more than two sittings. Special note: UI requires Biology as the fifth credit for Computer Science."

- **Draft Entity Spans (13 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 8–12)
  - `[SCORE_THRESHOLD]`: "220" (offsets: 24–27)
  - `[GRADE]`: "5 credit passes" (offsets: 29–44)
  - `[SUBJECT]`: "English Language" (offsets: 48–64)
  - `[SUBJECT]`: "Mathematics" (offsets: 66–77)
  - `[SUBJECT]`: "Physics" (offsets: 79–86)
  - *(and 7 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 220}` — *Cut-off 220*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` — *5 credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*
  - `SPECIAL_WAIVER`: INSTITUTIONAL_CONCESSION EQUALS `{"waiver_type": "MANDATORY_FIFTH_SUBJECT", "subject": "Biology"}` — *Mandatory Biology requirement*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_023: Covenant University — Management Information Systems
- **Source**: Covenant University Academic Catalog 2025/2026 (Department of Computer & Information Sciences, MIS Entry, p.67)
- **Official Portal**: [https://covenantuniversity.edu.ng/handbook](https://covenantuniversity.edu.ng/handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Cut-off score of 190. Five credits in English Language, Mathematics, Economics, and two other science or social science subjects in not more than 2 sittings."

- **Draft Entity Spans (6 total)**:
  - `[SCORE_THRESHOLD]`: "190" (offsets: 17–20)
  - `[GRADE]`: "Five credits" (offsets: 22–34)
  - `[SUBJECT]`: "English Language" (offsets: 38–54)
  - `[SUBJECT]`: "Mathematics" (offsets: 56–67)
  - `[SUBJECT]`: "Economics" (offsets: 69–78)
  - `[SITTING_LIMIT]`: "not more than 2 sittings" (offsets: 132–156)

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 190}` — *Cut-off 190*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Economics"]}` — *Core credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_024: JAMB National Benchmark — Cyber Security
- **Source**: JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026 (Faculty of Computing & Information Science - Cyber Security)
- **Official Portal**: [https://www.jamb.gov.ng/ibass](https://www.jamb.gov.ng/ibass)
- **Quotation Status**: `VERBATIM_MATCH`
- **Passage Text**:
  > "UTME: English Language, Mathematics, Physics and one of Biology, Chemistry, Agricultural Science, Economics. 5 credits in English, Maths, Physics and two other subjects in not more than 2 sittings. Minimum score: 180."

- **Draft Entity Spans (14 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SUBJECT]`: "English Language" (offsets: 6–22)
  - `[SUBJECT]`: "Mathematics" (offsets: 24–35)
  - `[SUBJECT]`: "Physics" (offsets: 37–44)
  - `[SUBJECT]`: "Biology" (offsets: 56–63)
  - `[SUBJECT]`: "Chemistry" (offsets: 65–74)
  - *(and 8 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Mathematics", "Physics"]}` — *Core UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics"]}` — *Core credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 180}` — *Cut-off 180*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_025: Ahmadu Bello University — Software Engineering
- **Source**: ABU Directorate of Academic Planning 2025/2026 (Department of Computer Science Software Engineering Guidelines, p.110)
- **Official Portal**: [https://www.abu.edu.ng/handbook](https://www.abu.edu.ng/handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME score of 210 or above. UTME subjects: English Language, Mathematics, Physics and Chemistry. Five credits in English Language, Mathematics, Physics, Chemistry and any other science subject in not more than two sittings."

- **Draft Entity Spans (13 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "210" (offsets: 14–17)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 28–32)
  - `[SUBJECT]`: "English Language" (offsets: 43–59)
  - `[SUBJECT]`: "Mathematics" (offsets: 61–72)
  - `[SUBJECT]`: "Physics" (offsets: 74–81)
  - *(and 7 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 210}` — *Cut-off 210*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"]}` — *Core credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_026: University of Ibadan — Law (LL.B)
- **Source**: UI Faculty of Law Prospectus 2025/2026 (Faculty of Law Undergraduate Regulations, p.98)
- **Official Portal**: [https://admissions.ui.edu.ng/prospectus](https://admissions.ui.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Minimum UTME cut-off is 270. UTME Subjects: English Language, Literature in English, Government and Economics. Five O-Level credits in English Language, Literature in English, Mathematics, Government and CRS at not more than two sittings."

- **Draft Entity Spans (15 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 8–12)
  - `[SCORE_THRESHOLD]`: "270" (offsets: 24–27)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 29–33)
  - `[SUBJECT]`: "English Language" (offsets: 44–60)
  - `[SUBJECT]`: "Literature in English" (offsets: 62–83)
  - `[SUBJECT]`: "Government" (offsets: 85–95)
  - *(and 9 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 270}` — *Cut-off 270*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Literature in English", "Government", "Economics"]}` — *UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Literature in English", "Mathematics", "Government", "Christian Religious Studies"]}` — *5 compulsory credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_027: University of Lagos — Law (LL.B)
- **Source**: UNILAG Faculty of Law Regulations 2025/2026 (Faculty of Law Admissions Policy, p.76)
- **Official Portal**: [https://admissions.unilag.edu.ng/prospectus](https://admissions.unilag.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Candidates must score 260 and above in UTME. UTME: English Language, Literature in English and any two Arts or Social Science subjects. Five credits in English Language, Mathematics, Literature in English and two other Arts or Social Science subjects at one sitting only."

- **Draft Entity Spans (10 total)**:
  - `[SCORE_THRESHOLD]`: "260" (offsets: 22–25)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 39–43)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 45–49)
  - `[SUBJECT]`: "English Language" (offsets: 51–67)
  - `[SUBJECT]`: "Literature in English" (offsets: 69–90)
  - `[GRADE]`: "Five credits" (offsets: 136–148)
  - *(and 4 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 260}` — *Cut-off 260*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Literature in English"]}` — *Mandatory UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Literature in English"]}` — *Core credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 1}` — *Single sitting restriction for Law at UNILAG*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_028: Obafemi Awolowo University — Law (LL.B)
- **Source**: OAU Faculty of Law Departmental Screening Bulletin 2025/2026 (Faculty of Law Admissions & Screening Directives, p.88)
- **Official Portal**: [https://law.oauife.edu.ng/admissions](https://law.oauife.edu.ng/admissions)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Cut-off score: 270. UTME: English Language, Literature in English, Government and one Arts/Social Science subject. 5 credits in English Language, Literature in English, Mathematics, Government and any other subject in not more than 2 sittings."

- **Draft Entity Spans (11 total)**:
  - `[SCORE_THRESHOLD]`: "270" (offsets: 15–18)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 20–24)
  - `[SUBJECT]`: "English Language" (offsets: 26–42)
  - `[SUBJECT]`: "Literature in English" (offsets: 44–65)
  - `[SUBJECT]`: "Government" (offsets: 67–77)
  - `[GRADE]`: "5 credits" (offsets: 115–124)
  - *(and 5 more entities)*

- **Draft Constraint Rules (4 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 270}` — *Cut-off 270*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Literature in English", "Government"]}` — *Mandatory UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Literature in English", "Mathematics", "Government"]}` — *Compulsory credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Max 2 sittings*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_029: Ahmadu Bello University — Civil Law
- **Source**: ABU Faculty of Law Academic Regulations 2025/2026 (Department of Public Law Entry Standards, p.128)
- **Official Portal**: [https://www.abu.edu.ng/handbook](https://www.abu.edu.ng/handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME score of 230 or above. English Language, Literature in English, Government and any other subject. Five credits in English Language, Literature in English, Government, Mathematics and any other subject in not more than two sittings."

- **Draft Entity Spans (11 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "230" (offsets: 14–17)
  - `[SUBJECT]`: "English Language" (offsets: 28–44)
  - `[SUBJECT]`: "Literature in English" (offsets: 46–67)
  - `[SUBJECT]`: "Government" (offsets: 69–79)
  - `[GRADE]`: "Five credits" (offsets: 103–115)
  - *(and 5 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 230}` — *Cut-off 230*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Literature in English", "Government"]}` — *UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Literature in English", "Government", "Mathematics"]}` — *Compulsory credits*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_030: University of Nigeria Nsukka — Mass Communication
- **Source**: UNN Faculty of Arts Handbook 2025/2026 (Department of Mass Communication Regulations, p.74)
- **Official Portal**: [https://unn.edu.ng/prospectus](https://unn.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Minimum UTME score of 220. UTME: English Language, Literature in English and any two Arts/Social Science subjects. Five O'level credits including English Language, Literature in English and Mathematics in not more than two sittings."

- **Draft Entity Spans (11 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 8–12)
  - `[SCORE_THRESHOLD]`: "220" (offsets: 22–25)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 27–31)
  - `[SUBJECT]`: "English Language" (offsets: 33–49)
  - `[SUBJECT]`: "Literature in English" (offsets: 51–72)
  - `[QUALIFICATION_TYPE]`: "O'level" (offsets: 120–127)
  - *(and 5 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 220}` — *Cut-off 220*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Literature in English"]}` — *Mandatory UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Literature in English", "Mathematics"]}` — *Compulsory credits*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_031: University of Lagos — Accounting (B.Sc)
- **Source**: UNILAG Faculty of Management Sciences Prospectus 2025/2026 (Department of Accounting Entry Criteria, p.92)
- **Official Portal**: [https://admissions.unilag.edu.ng/prospectus](https://admissions.unilag.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME threshold is 230. UTME Subjects: English Language, Mathematics, Economics and Financial Accounting. Five credits in English Language, Mathematics, Economics, Financial Accounting and any other subject in not more than two sittings."

- **Draft Entity Spans (13 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "230" (offsets: 18–21)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 23–27)
  - `[SUBJECT]`: "English Language" (offsets: 38–54)
  - `[SUBJECT]`: "Mathematics" (offsets: 56–67)
  - `[SUBJECT]`: "Economics" (offsets: 69–78)
  - *(and 7 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 230}` — *Cut-off 230*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Mathematics", "Economics", "Principles of Accounts"]}` — *UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Economics", "Principles of Accounts"]}` — *Compulsory credits*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_032: University of Ibadan — Economics
- **Source**: UI Faculty of the Social Sciences Handbook 2025/2026 (Department of Economics Undergraduate Regulations, p.104)
- **Official Portal**: [https://admissions.ui.edu.ng/prospectus](https://admissions.ui.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Minimum UTME cut-off is 230. UTME: English Language, Mathematics, Economics and any of Government, History, Geography, Literature. Five O-Level credits in English Language, Mathematics, Economics and two other subjects in not more than two sittings."

- **Draft Entity Spans (16 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 8–12)
  - `[SCORE_THRESHOLD]`: "230" (offsets: 24–27)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 29–33)
  - `[SUBJECT]`: "English Language" (offsets: 35–51)
  - `[SUBJECT]`: "Mathematics" (offsets: 53–64)
  - `[SUBJECT]`: "Economics" (offsets: 66–75)
  - *(and 10 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 230}` — *Cut-off 230*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Mathematics", "Economics"]}` — *Core UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Economics"]}` — *Compulsory credits*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_033: Covenant University — Accounting
- **Source**: CU Department of Accounting Policy Regulations 2025/2026 (Department of Accounting Entry Policy, p.53)
- **Official Portal**: [https://covenantuniversity.edu.ng/accounting](https://covenantuniversity.edu.ng/accounting)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME cut-off mark of 200. UTME: English Language, Mathematics, Economics, Financial Accounting. Five credits in English Language, Mathematics, Economics and Financial Accounting in not more than 2 sittings."

- **Draft Entity Spans (13 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "200" (offsets: 21–24)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 26–30)
  - `[SUBJECT]`: "English Language" (offsets: 32–48)
  - `[SUBJECT]`: "Mathematics" (offsets: 50–61)
  - `[SUBJECT]`: "Economics" (offsets: 63–72)
  - *(and 7 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 200}` — *Cut-off 200*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Mathematics", "Economics", "Principles of Accounts"]}` — *UTME combination*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Economics", "Principles of Accounts"]}` — *Compulsory credits*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_034: Ahmadu Bello University — Business Administration
- **Source**: ABU Faculty of Administration Guidelines 2025/2026 (Department of Business Administration Entry Rules, p.140)
- **Official Portal**: [https://www.abu.edu.ng/handbook](https://www.abu.edu.ng/handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME score of 200 or above. English Language, Mathematics, Economics and any other subject. Five credits in English Language, Mathematics, Economics and two other subjects in not more than two sittings."

- **Draft Entity Spans (10 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "200" (offsets: 14–17)
  - `[SUBJECT]`: "English Language" (offsets: 28–44)
  - `[SUBJECT]`: "Mathematics" (offsets: 46–57)
  - `[SUBJECT]`: "Economics" (offsets: 59–68)
  - `[GRADE]`: "Five credits" (offsets: 92–104)
  - *(and 4 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 200}` — *Cut-off 200*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Mathematics", "Economics"]}` — *UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Economics"]}` — *Compulsory credits*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_035: University of Benin — Banking and Finance
- **Source**: UNIBEN General Undergraduate Prospectus 2025/2026 (Faculty of Management Sciences Directives, p.81)
- **Official Portal**: [https://uniben.edu/prospectus](https://uniben.edu/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Minimum UTME score of 210. UTME: English Language, Mathematics, Economics and one other subject. Five credits in English Language, Mathematics, Economics and any two other social science subjects in not more than two sittings."

- **Draft Entity Spans (11 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 8–12)
  - `[SCORE_THRESHOLD]`: "210" (offsets: 22–25)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 27–31)
  - `[SUBJECT]`: "English Language" (offsets: 33–49)
  - `[SUBJECT]`: "Mathematics" (offsets: 51–62)
  - `[SUBJECT]`: "Economics" (offsets: 64–73)
  - *(and 5 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 210}` — *Cut-off 210*
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Mathematics", "Economics"]}` — *UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Economics"]}` — *Compulsory credits*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_036: JAMB National Benchmark — General University Directives
- **Source**: JAMB Central Admissions Processing System (CAPS) Policy Directives 2025/2026 (General Tertiary Admissions Directives, Section 1.4)
- **Official Portal**: [https://www.jamb.gov.ng/caps](https://www.jamb.gov.ng/caps)
- **Quotation Status**: `VERBATIM_MATCH`
- **Passage Text**:
  > "National minimum institutional cut-off mark for degree-awarding institutions is 140. Candidates must have attained sixteen (16) years of age by 31st August."

- **Draft Entity Spans (1 total)**:
  - `[SCORE_THRESHOLD]`: "140" (offsets: 80–83)

- **Draft Constraint Rules (2 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 140}` — *Statutory baseline cut-off mark of 140*
  - `SPECIAL_WAIVER`: INSTITUTIONAL_CONCESSION GTE `{"waiver_type": "MIN_AGE", "min_age": 16}` — *National minimum matriculation age*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_037: WAEC Regulatory Council — All Undergraduate Degrees
- **Source**: West African Examinations Council (WAEC) Regulations and Syllabi for WASSCE 2025 (Grading System & Standard Equivalences, Section 2)
- **Official Portal**: [https://www.waeconline.org.ng/syllabus](https://www.waeconline.org.ng/syllabus)
- **Quotation Status**: `VERBATIM_MATCH`
- **Passage Text**:
  > "A candidate must obtain grade C6 or better in five subjects to qualify for tertiary matriculation credit requirements. Grades D7 and E8 are recorded as passes, while F9 is fail."

- **Draft Entity Spans (5 total)**:
  - `[GRADE]`: "grade C6" (offsets: 24–32)
  - `[GRADE]`: "credit" (offsets: 98–104)
  - `[GRADE]`: "D7" (offsets: 126–128)
  - `[GRADE]`: "E8" (offsets: 133–135)
  - `[GRADE]`: "F9" (offsets: 166–168)

- **Draft Constraint Rules (1 total)**:
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS LTE `{"max_grade": "C6", "min_credits": 5}` — *Statutory credit pass threshold of Grade C6 in 5 subjects*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_038: Ahmadu Bello University — Agricultural Science
- **Source**: ABU Faculty of Agriculture Handbook 2025/2026 (Faculty of Agriculture Special Waivers & Concessions, p.55)
- **Official Portal**: [https://www.abu.edu.ng/handbook](https://www.abu.edu.ng/handbook)
- **Quotation Status**: `VERBATIM_MATCH`
- **Passage Text**:
  > "Special waiver: ABU accepts a pass in Chemistry (D7 or E8) for Agricultural Science provided candidate has a minimum of credit grade in Agricultural Science or Biology and Mathematics."

- **Draft Entity Spans (9 total)**:
  - `[INSTITUTION]`: "ABU" (offsets: 16–19)
  - `[GRADE]`: "pass in Chemistry" (offsets: 30–47)
  - `[GRADE]`: "D7" (offsets: 49–51)
  - `[GRADE]`: "E8" (offsets: 55–57)
  - `[SUBJECT]`: "Agricultural Science" (offsets: 63–83)
  - `[GRADE]`: "credit" (offsets: 120–126)
  - *(and 3 more entities)*

- **Draft Constraint Rules (1 total)**:
  - `SPECIAL_WAIVER`: INSTITUTIONAL_CONCESSION EQUALS `{"waiver_type": "CONCESSIONAL_PASS", "subject": "Chemistry", "concession": "D7", "condition": "Credit in Biology/Agric and Maths"}` — *Concessional pass waiver in Chemistry*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_039: University of Ibadan — Philosophy
- **Source**: UI Faculty of Arts Handbook 2025/2026 (Department of Philosophy Admission Requirements, p.73)
- **Official Portal**: [https://admissions.ui.edu.ng/prospectus](https://admissions.ui.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME cut-off: 200. UTME: English Language and any three Arts or Social Science subjects. O-Level: 5 credits including English Language and any four other subjects in not more than two sittings. Mathematics pass (D7/E8) acceptable."

- **Draft Entity Spans (12 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "200" (offsets: 14–17)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 19–23)
  - `[SUBJECT]`: "English Language" (offsets: 25–41)
  - `[QUALIFICATION_TYPE]`: "O-Level" (offsets: 89–96)
  - `[GRADE]`: "5 credits" (offsets: 98–107)
  - *(and 6 more entities)*

- **Draft Constraint Rules (2 total)**:
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language"]}` — *Compulsory English*
  - `SPECIAL_WAIVER`: INSTITUTIONAL_CONCESSION EQUALS `{"waiver_type": "MATHS_CONCESSION", "allowed_pass": "D7"}` — *Concessional pass in Mathematics*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_040: University of Lagos — Architecture
- **Source**: UNILAG Faculty of Environmental Sciences Handbook 2025/2026 (Department of Architecture Entry Guidelines, p.84)
- **Official Portal**: [https://admissions.unilag.edu.ng/prospectus](https://admissions.unilag.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME score of 220. UTME subjects: English Language, Mathematics, Physics and any one of Chemistry, Geography, Economics, Technical Drawing. Five credits in English Language, Mathematics, Physics and any two other subjects in not more than 2 sittings."

- **Draft Entity Spans (15 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "220" (offsets: 14–17)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 19–23)
  - `[SUBJECT]`: "English Language" (offsets: 34–50)
  - `[SUBJECT]`: "Mathematics" (offsets: 52–63)
  - `[SUBJECT]`: "Physics" (offsets: 65–72)
  - *(and 9 more entities)*

- **Draft Constraint Rules (2 total)**:
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Mathematics", "Physics"]}` — *Core UTME subjects*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics"]}` — *Core credits*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_041: University of Ibadan — Pharmacy
- **Source**: UI Faculty of Pharmacy Regulations 2025/2026 (Faculty of Pharmacy Statutory Directives, p.115)
- **Official Portal**: [https://admissions.ui.edu.ng/prospectus](https://admissions.ui.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME threshold: 260. 5 O-Level credits in English Language, Mathematics, Physics, Chemistry and Biology at one sitting only. Special Consideration: Combined sittings strictly prohibited."

- **Draft Entity Spans (11 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "260" (offsets: 16–19)
  - `[QUALIFICATION_TYPE]`: "O-Level" (offsets: 23–30)
  - `[GRADE]`: "credits" (offsets: 31–38)
  - `[SUBJECT]`: "English Language" (offsets: 42–58)
  - `[SUBJECT]`: "Mathematics" (offsets: 60–71)
  - *(and 5 more entities)*

- **Draft Constraint Rules (2 total)**:
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]}` — *5 credits*
  - `SPECIAL_WAIVER`: INSTITUTIONAL_CONCESSION EQUALS `{"waiver_type": "NO_COMBINED_SITTINGS"}` — *Prohibition of combined sittings*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_042: Obafemi Awolowo University — Demography and Social Statistics
- **Source**: OAU Faculty of Social Sciences Regulations 2025/2026 (Department of Demography & Social Statistics Rules, p.102)
- **Official Portal**: [https://www.oauife.edu.ng/academic-handbook](https://www.oauife.edu.ng/academic-handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME cut-off is 200. UTME: English Language, Mathematics, Economics and one other social science subject. Five credits in English Language, Mathematics, Economics in not more than two sittings."

- **Draft Entity Spans (11 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "200" (offsets: 16–19)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 21–25)
  - `[SUBJECT]`: "English Language" (offsets: 27–43)
  - `[SUBJECT]`: "Mathematics" (offsets: 45–56)
  - `[SUBJECT]`: "Economics" (offsets: 58–67)
  - *(and 5 more entities)*

- **Draft Constraint Rules (1 total)**:
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Mathematics", "Economics"]}` — *UTME subjects*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_043: Ahmadu Bello University — Veterinary Medicine (DVM)
- **Source**: ABU Faculty of Veterinary Medicine Guidelines 2025/2026 (Faculty of Veterinary Medicine Undergraduate Guidelines, p.145)
- **Official Portal**: [https://www.abu.edu.ng/handbook](https://www.abu.edu.ng/handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Minimum UTME score of 210. Five credits in English Language, Mathematics, Biology, Chemistry and Physics at not more than two sittings."

- **Draft Entity Spans (9 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 8–12)
  - `[SCORE_THRESHOLD]`: "210" (offsets: 22–25)
  - `[GRADE]`: "Five credits" (offsets: 27–39)
  - `[SUBJECT]`: "English Language" (offsets: 43–59)
  - `[SUBJECT]`: "Mathematics" (offsets: 61–72)
  - `[SUBJECT]`: "Biology" (offsets: 74–81)
  - *(and 3 more entities)*

- **Draft Constraint Rules (3 total)**:
  - `UTME_SCORE`: MIN_SCORE GTE `{"min_score": 210}` — *Minimum UTME cut-off of 210 for Veterinary Medicine*
  - `OLEVEL_COMPULSORY`: COMPULSORY_SUBJECTS SUBSET_OF `{"compulsory_subjects": ["English Language", "Mathematics", "Biology", "Chemistry", "Physics"], "min_credits": 5}` — *5 compulsory O-Level science credits*
  - `OLEVEL_SITTINGS`: MAX_SITTINGS LTE `{"max_sittings": 2}` — *Maximum of two examination sittings*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_044: University of Lagos — Building Technology
- **Source**: UNILAG Faculty of Environmental Sciences Handbook 2025/2026 (Department of Building Admission Guidelines, p.87)
- **Official Portal**: [https://admissions.unilag.edu.ng/prospectus](https://admissions.unilag.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME cut-off score of 200. Five credits in English Language, Mathematics, Physics, Chemistry and any other subject in not more than two sittings. Technical Drawing credit acceptable."

- **Draft Entity Spans (10 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "200" (offsets: 22–25)
  - `[GRADE]`: "Five credits" (offsets: 27–39)
  - `[SUBJECT]`: "English Language" (offsets: 43–59)
  - `[SUBJECT]`: "Mathematics" (offsets: 61–72)
  - `[SUBJECT]`: "Physics" (offsets: 74–81)
  - *(and 4 more entities)*

- **Draft Constraint Rules (1 total)**:
  - `SPECIAL_WAIVER`: INSTITUTIONAL_CONCESSION EQUALS `{"waiver_type": "ELECTIVE_WAIVER", "subject": "Technical Drawing"}` — *Technical drawing waiver*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_045: University of Ibadan — Nursing
- **Source**: UI Department of Nursing Guidelines 2025/2026 (Department of Nursing Statutory Regulations, p.128)
- **Official Portal**: [https://admissions.ui.edu.ng/prospectus](https://admissions.ui.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Single sitting requirement: 5 credits in English Language, Mathematics, Biology, Chemistry and Physics. Minimum UTME score is 250. UTME: English, Biology, Chemistry, Physics."

- **Draft Entity Spans (14 total)**:
  - `[SITTING_LIMIT]`: "Single sitting" (offsets: 0–14)
  - `[GRADE]`: "5 credits" (offsets: 28–37)
  - `[SUBJECT]`: "English Language" (offsets: 41–57)
  - `[SUBJECT]`: "Mathematics" (offsets: 59–70)
  - `[SUBJECT]`: "Biology" (offsets: 72–79)
  - `[SUBJECT]`: "Chemistry" (offsets: 81–90)
  - *(and 8 more entities)*

- **Draft Constraint Rules (1 total)**:
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS EQUALS `{"required_subjects": ["English Language", "Biology", "Chemistry", "Physics"]}` — *UTME subjects*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_046: JAMB National Benchmark — Agriculture (General)
- **Source**: JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026 (Faculty of Agriculture - General Agriculture Table)
- **Official Portal**: [https://www.jamb.gov.ng/ibass](https://www.jamb.gov.ng/ibass)
- **Quotation Status**: `VERBATIM_MATCH`
- **Passage Text**:
  > "Five credits in English, Maths, Chemistry, Biology/Agric and any one of Physics, Geography, Economics. Not more than 2 sittings."

- **Draft Entity Spans (10 total)**:
  - `[GRADE]`: "Five credits" (offsets: 0–12)
  - `[SUBJECT]`: "English" (offsets: 16–23)
  - `[SUBJECT]`: "Maths" (offsets: 25–30)
  - `[SUBJECT]`: "Chemistry" (offsets: 32–41)
  - `[SUBJECT]`: "Biology" (offsets: 43–50)
  - `[SUBJECT]`: "Agric" (offsets: 51–56)
  - *(and 4 more entities)*

- **Draft Constraint Rules (1 total)**:
  - `SPECIAL_WAIVER`: INSTITUTIONAL_CONCESSION EQUALS `{"waiver_type": "ELECTIVE_CHOICE", "options": ["Biology", "Agricultural Science"]}` — *Elective choice*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_047: University of Lagos — Political Science
- **Source**: UNILAG Faculty of Social Sciences Prospectus 2025/2026 (Department of Political Science Entry Regulations, p.96)
- **Official Portal**: [https://admissions.unilag.edu.ng/prospectus](https://admissions.unilag.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME score of 220 or above. English Language, Government, and any other two Social Science subjects. 5 credits in English Language, Mathematics, Government, Economics at not more than 2 sittings."

- **Draft Entity Spans (10 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "220" (offsets: 14–17)
  - `[SUBJECT]`: "English Language" (offsets: 28–44)
  - `[SUBJECT]`: "Government" (offsets: 46–56)
  - `[GRADE]`: "5 credits" (offsets: 101–110)
  - `[SUBJECT]`: "English Language" (offsets: 114–130)
  - *(and 4 more entities)*

- **Draft Constraint Rules (1 total)**:
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Government"]}` — *Core UTME subjects*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_048: Covenant University — Economics
- **Source**: Covenant University Undergraduate Prospectus 2025/2026 (Department of Economics and Development Studies, p.59)
- **Official Portal**: [https://covenantuniversity.edu.ng/handbook](https://covenantuniversity.edu.ng/handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME cut-off: 190. English Language, Mathematics, Economics and one other subject. 5 credits at not more than 2 sittings including English Language, Mathematics and Economics."

- **Draft Entity Spans (10 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "190" (offsets: 14–17)
  - `[SUBJECT]`: "English Language" (offsets: 19–35)
  - `[SUBJECT]`: "Mathematics" (offsets: 37–48)
  - `[SUBJECT]`: "Economics" (offsets: 50–59)
  - `[GRADE]`: "5 credits" (offsets: 83–92)
  - *(and 4 more entities)*

- **Draft Constraint Rules (1 total)**:
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Mathematics", "Economics"]}` — *UTME subjects*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_049: Ahmadu Bello University — Accounting
- **Source**: ABU Faculty of Administration Prospectus 2025/2026 (Department of Accounting Regulations, p.142)
- **Official Portal**: [https://www.abu.edu.ng/handbook](https://www.abu.edu.ng/handbook)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "Cut-off mark of 210 in UTME. Five credits in English Language, Mathematics, Economics, Financial Accounting and any other subject in not more than 2 sittings. Commerce acceptable in place of Accounting."

- **Draft Entity Spans (10 total)**:
  - `[SCORE_THRESHOLD]`: "210" (offsets: 16–19)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 23–27)
  - `[GRADE]`: "Five credits" (offsets: 29–41)
  - `[SUBJECT]`: "English Language" (offsets: 45–61)
  - `[SUBJECT]`: "Mathematics" (offsets: 63–74)
  - `[SUBJECT]`: "Economics" (offsets: 76–85)
  - *(and 4 more entities)*

- **Draft Constraint Rules (1 total)**:
  - `SPECIAL_WAIVER`: INSTITUTIONAL_CONCESSION EQUALS `{"waiver_type": "COMMERCE_SUBSTITUTION", "substitute": "Commerce"}` — *Commerce substitution waiver*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

### EX_050: University of Ibadan — Theatre Arts
- **Source**: UI Faculty of Arts Handbook 2025/2026 (Department of Theatre Arts Entry Regulations, p.80)
- **Official Portal**: [https://admissions.ui.edu.ng/prospectus](https://admissions.ui.edu.ng/prospectus)
- **Quotation Status**: `PARAPHRASED_SUMMARY`
- **Passage Text**:
  > "UTME cut-off is 200. UTME: English Language, Literature in English and any two other Arts subjects. Five credits in English Language, Literature in English and three other subjects at not more than 2 sittings. Mathematics credit is not compulsory."

- **Draft Entity Spans (11 total)**:
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 0–4)
  - `[SCORE_THRESHOLD]`: "200" (offsets: 16–19)
  - `[QUALIFICATION_TYPE]`: "UTME" (offsets: 21–25)
  - `[SUBJECT]`: "English Language" (offsets: 27–43)
  - `[SUBJECT]`: "Literature in English" (offsets: 45–66)
  - `[GRADE]`: "Five credits" (offsets: 100–112)
  - *(and 5 more entities)*

- **Draft Constraint Rules (1 total)**:
  - `UTME_SUBJECTS`: REQUIRED_SUBJECTS SUBSET_OF `{"required_subjects": ["English Language", "Literature in English"]}` — *UTME subjects*

```
Reviewer Decision: [ ] APPROVED   [ ] MODIFIED   [ ] REJECTED
Reviewer Notes:
```

---

