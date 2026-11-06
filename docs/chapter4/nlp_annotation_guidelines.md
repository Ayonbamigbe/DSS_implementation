# NLP Policy Annotation Guidelines & Human Review Protocols (EXP-01)

**Document Type**: Research Data Annotation Manual & Verification Protocol  
**Project**: Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Target Experiment**: EXP-01 (NLP Policy Rule Extraction and Normalisation Accuracy)  
**Corpus**: `data/gold_standard/nlp_policy_corpus_50_passages.json`  
**Guidelines Version**: 1.0  
**Date**: November 2026  
**Status**: Authoritative Protocol for Independent Reviewers  

---

## 1. Overview and Purpose

These guidelines define the standardized annotation schema and decision rules for human reviewers evaluating admission requirement passages extracted from official Nigerian tertiary documents (JAMB IBASS brochures, university academic prospectuses, faculty handbooks, and Post-UTME screening notices).

The purpose of this annotation effort is to establish an unassailable **Gold-Standard Evaluation Dataset** for the dissertation's **Objective 1** and **Experiment EXP-01** (as specified in Chapter Three, Section 3.6.2). The dataset provides token-level entity spans, semantic relations, and structured constraint representations to benchmark the system's NLP extraction pipeline.

---

## 2. Entity Annotation Schema & Taxonomy

Reviewers must verify that token spans are annotated using the following closed taxonomy of 8 entity categories. Spans must cover exact characters without including surrounding punctuation (e.g. commas, periods) unless part of an official acronym.

```
┌────────────────────┬─────────────────────────────────────────────────────────────┬──────────────────────────────────────────┐
│ Entity Label       │ Definition & Semantic Scope                                 │ Canonical Examples in Corpus             │
├────────────────────┼─────────────────────────────────────────────────────────────┼──────────────────────────────────────────┤
│ SUBJECT            │ Official secondary school or UTME academic subject name.    │ "Mathematics", "English Language", "Bio" │
│ GRADE              │ Performance tier or required academic pass level.           │ "credit passes", "grade C6", "D7", "pass"│
│ SCORE_THRESHOLD    │ Numerical examination cutoff mark (0–400).                  │ "280", "250", "220", "200", "160"        │
│ SITTING_LIMIT      │ Statutory limitation on accepted examination sittings.      │ "one sitting", "not more than 2 sittings"│
│ QUALIFICATION_TYPE │ Academic examination or credential framework.               │ "O-Level", "SSCE", "WASSCE", "UTME"      │
│ EXAM_BOARD         │ National examining or matriculation council.                │ "JAMB", "WAEC", "NECO"                   │
│ INSTITUTION        │ University or degree-awarding tertiary institution.         │ "University of Ibadan", "UNILAG", "ABU"  │
│ PROGRAMME          │ Undergraduate academic degree course.                       │ "Medicine and Surgery", "Computer Science"│
└────────────────────┴─────────────────────────────────────────────────────────────┴──────────────────────────────────────────┘
```

### Character Offset Exactness Rule
Every entity record must satisfy the programmatic identity:
$$\text{passage\_text}[\text{start\_char} : \text{end\_char}] == \text{text}$$
If a discrepancy is identified (e.g. whitespace trailing inside a span), the reviewer must adjust `start_char` or `end_char` to restore character exactness.

---

## 3. Relation Annotation Schema

Relations bind extracted entities into semantic assertions prior to constraint formalization. Reviewers must check for 5 valid relation types:

1. **`REQUIRES_SUBJECT`** (`PROGRAMME` or `QUALIFICATION_TYPE` $\to$ `SUBJECT`):  
   Links a degree course or examination level to a compulsory subject.  
   *Example*: `Medicine and Surgery` $\to$ `Biology`.
2. **`MINIMUM_GRADE`** (`GRADE` $\to$ `SUBJECT`):  
   Links an O-Level grade requirement to the subject it governs.  
   *Example*: `credit passes` $\to$ `Mathematics`.
3. **`CUT_OFF_FOR`** (`SCORE_THRESHOLD` $\to$ `PROGRAMME` or `INSTITUTION`):  
   Binds a numerical score threshold to a specific academic course or university baseline.  
   *Example*: `280` $\to$ `Medicine and Surgery`.
4. **`MAX_SITTINGS_ALLOWED`** (`SITTING_LIMIT` $\to$ `PROGRAMME` or `QUALIFICATION_TYPE`):  
   Associates a sitting quota with a target degree course.  
   *Example*: `one (1) sitting` $\to$ `Medicine and Surgery`.
5. **`WAIVES_REQUIREMENT`** (`SPECIAL_WAIVER` $\to$ `SUBJECT` or `GRADE`):  
   Specifies an institutional concession or subject substitution.  
   *Example*: "ABU accepts pass in Chemistry" $\to$ `Chemistry`.

---

## 4. Structured Reference Constraint Representation

Reviewers must ensure that every text passage is translated into one or more structured First-Order Logic (FOL) constraints conforming to the dissertation's constraint satisfaction model:

### A. UTME Cut-Off Rule (`UTME_SCORE`)
- **Criterion**: `MIN_SCORE`
- **Operator**: `GTE` ($\ge$)
- **Target Value**: `{"min_score": integer}`
- *Example*: UTME score $\ge 220$ for Computer Science at UNILAG.

### B. Sitting Limit Rule (`OLEVEL_SITTINGS`)
- **Criterion**: `MAX_SITTINGS`
- **Operator**: `LTE` ($\le$)
- **Target Value**: `{"max_sittings": 1}` or `{"max_sittings": 2}`
- *Example*: Strict single-sitting rule for College of Medicine.

### C. Compulsory O-Level Credits (`OLEVEL_COMPULSORY`)
- **Criterion**: `COMPULSORY_SUBJECTS`
- **Operator**: `SUBSET_OF` ($\subseteq$)
- **Target Value**: `{"compulsory_subjects": [list of strings], "min_credits": 5}`
- *Example*: Minimum 5 credits in English, Maths, Biology, Chemistry, Physics.

### D. UTME 4-Subject Combination (`UTME_SUBJECTS`)
- **Criterion**: `REQUIRED_SUBJECTS`
- **Operator**: `EQUALS` ($=$)
- **Target Value**: `{"required_subjects": [4 subjects including English Language]}`
- *Example*: English Language, Physics, Chemistry, Biology.

### E. Special Waiver / Concession (`SPECIAL_WAIVER`)
- **Criterion**: `INSTITUTIONAL_CONCESSION`
- **Operator**: `IN_SET` or `EQUALS`
- **Target Value**: `{"concession_type": string, "substitute_subject": string, "conditions": string}`
- *Example*: ABU accepts Further Maths in place of Chemistry for Agricultural Engineering.

---

## 5. Handling Complex & Edge-Case Policy Language

### 5.1 Alternative Subjects ("One of...", "or...", "any other science subject")
- *Rule*: When policy text states *"Physics, Chemistry, and any one of Biology, Geography, or Economics"*, the primary compulsory subjects are tagged as `OLEVEL_COMPULSORY` with operator `SUBSET_OF`, while the elective options are documented in the rule description and target value under `"elective_options": ["Biology", "Geography", "Economics"]`.

### 5.2 Single-Sitting Faculty Exclusions
- *Rule*: If an institutional guideline states that Medicine, Pharmacy, or Law accepts only one sitting while other faculties accept two, the reviewer must ensure the sitting rule is assigned to that specific programme with `max_sittings: 1`.

### 5.3 Ambiguous or Missing Cut-Offs
- *Rule*: If a departmental text snippet specifies compulsory O-Level subjects but omits the numerical UTME score, reviewers must **not** invent a cut-off mark. Only encode the rules directly supported by the excerpt.

### 5.4 Grade Terminology Equivalence
- In Nigerian secondary education, "credit" or "credit pass" corresponds to WAEC/NECO grades $A_1, B_2, B_3, C_4, C_5, C_6$.
- "Pass" corresponds to $D_7$ or $E_8$.
- "Fail" corresponds to $F_9$.
- If text states *"Five credits"*, `min_grade` is normalized to `C6`.

---

## 6. Review Workflow and Passage Queue

All 50 curated passages are currently in status `PENDING_REVIEW`. Qualified admissions evaluators and independent researchers must inspect each passage in the review queue below:

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                   INDEPENDENT ANNOTATION REVIEW QUEUE (50 PASSAGES)              │
├─────────┬──────────────────────────────┬─────────────────────────────┬───────────┤
│ ID      │ Institution                  │ Programme                   │ Status    │
├─────────┼──────────────────────────────┼─────────────────────────────┼───────────┤
│ EX_001  │ University of Ibadan         │ Medicine and Surgery (MBBS) │ PENDING   │
│ EX_002  │ University of Lagos          │ Medicine and Surgery (MBBS) │ PENDING   │
│ EX_003  │ Obafemi Awolowo University   │ Nursing Science (B.N.Sc)    │ PENDING   │
│ EX_004  │ Ahmadu Bello University      │ Pharmacy (Pharm.D)          │ PENDING   │
│ EX_005  │ University of Ibadan         │ Dentistry (BDS)             │ PENDING   │
│ EX_006  │ JAMB National Benchmark      │ Physiology                  │ PENDING   │
│ EX_007  │ University of Lagos          │ Physiotherapy               │ PENDING   │
│ EX_008  │ University of Ibadan         │ Medical Laboratory Science  │ PENDING   │
│ EX_009  │ University of Benin          │ Medicine and Surgery        │ PENDING   │
│ EX_010  │ Bayero University Kano       │ Radiography                 │ PENDING   │
│ EX_011  │ Ahmadu Bello University      │ Mechanical Engineering      │ PENDING   │
│ EX_012  │ University of Lagos          │ Electrical & Electronics Eng│ PENDING   │
│ EX_013  │ University of Ibadan         │ Mechanical Engineering      │ PENDING   │
│ EX_014  │ FUTA                         │ Civil Engineering           │ PENDING   │
│ EX_015  │ Ahmadu Bello University      │ Chemical Engineering        │ PENDING   │
│ EX_016  │ University of Nigeria Nsukka │ Electronic Engineering      │ PENDING   │
│ EX_017  │ Covenant University          │ Petroleum Engineering       │ PENDING   │
│ EX_018  │ JAMB National Benchmark      │ Agricultural Engineering    │ PENDING   │
│ EX_019  │ FUTMINNA                     │ Telecommunication Eng       │ PENDING   │
│ EX_020  │ Obafemi Awolowo University   │ Computer Engineering        │ PENDING   │
│ EX_021  │ University of Lagos          │ Computer Science (B.Sc)     │ PENDING   │
│ EX_022  │ University of Ibadan         │ Computer Science            │ PENDING   │
│ EX_023  │ Covenant University          │ MIS                         │ PENDING   │
│ EX_024  │ JAMB National Benchmark      │ Cyber Security              │ PENDING   │
│ EX_025  │ Ahmadu Bello University      │ Software Engineering        │ PENDING   │
│ EX_026  │ University of Ibadan         │ Law (LL.B)                  │ PENDING   │
│ EX_027  │ University of Lagos          │ Law (LL.B)                  │ PENDING   │
│ EX_028  │ Obafemi Awolowo University   │ Law (LL.B)                  │ PENDING   │
│ EX_029  │ Ahmadu Bello University      │ Civil Law                   │ PENDING   │
│ EX_030  │ University of Nigeria Nsukka │ Mass Communication          │ PENDING   │
│ EX_031  │ University of Lagos          │ Accounting (B.Sc)           │ PENDING   │
│ EX_032  │ University of Ibadan         │ Economics                   │ PENDING   │
│ EX_033  │ Covenant University          │ Accounting                  │ PENDING   │
│ EX_034  │ Ahmadu Bello University      │ Business Administration     │ PENDING   │
│ EX_035  │ University of Benin          │ Banking and Finance         │ PENDING   │
│ EX_036  │ JAMB National Benchmark      │ General University Cut-Off  │ PENDING   │
│ EX_037  │ WAEC Regulatory Council      │ General Credit Definition   │ PENDING   │
│ EX_038  │ Ahmadu Bello University      │ Agricultural Science Waiver │ PENDING   │
│ EX_039  │ University of Ibadan         │ Philosophy                  │ PENDING   │
│ EX_040  │ University of Lagos          │ Architecture                │ PENDING   │
│ EX_041  │ University of Ibadan         │ Pharmacy                    │ PENDING   │
│ EX_042  │ Obafemi Awolowo University   │ Demography & Social Stats   │ PENDING   │
│ EX_043  │ Ahmadu Bello University      │ Veterinary Medicine (DVM)   │ PENDING   │
│ EX_044  │ University of Lagos          │ Building Technology         │ PENDING   │
│ EX_045  │ University of Ibadan         │ Nursing                     │ PENDING   │
│ EX_046  │ JAMB National Benchmark      │ Agriculture (General)       │ PENDING   │
│ EX_047  │ University of Lagos          │ Political Science           │ PENDING   │
│ EX_048  │ Covenant University          │ Economics                   │ PENDING   │
│ EX_049  │ Ahmadu Bello University      │ Accounting                  │ PENDING   │
│ EX_050  │ University of Ibadan         │ Theatre Arts                │ PENDING   │
└─────────┴──────────────────────────────┴─────────────────────────────┴───────────┘
```

### Reviewer Sign-Off Rules
1. Once reviewed and verified, change `validation_status` to `"VERIFIED"`.
2. Enter reviewer's institutional email or unique ID in `reviewer_id`.
3. Add any clarifying rationale in `reviewer_notes`.
4. Run `python scripts/research_evaluation/validate_nlp_annotations.py` to ensure schema integrity remains 100% compliant before committing to the experimental baseline.

