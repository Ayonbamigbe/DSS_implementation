# Annotation Protocol, Guidelines, and Codebook for Admission Policy Extraction

> **Dissertation Title**: Design and Implementation of a Hybrid Decision Support System: A Neuro-Symbolic Framework for Nigerian University Admission Compliance  
> **Academic Year**: 2025/2026  
> **Target Corpus**: Official JAMB IBASS Brochure (Faculty Matrices) and University Undergraduate Prospectuses  
> **Gold-Standard Dataset**: `data/evaluation_evidence/manually_annotated_policy_corpus_144_rules.json`  
> **Total Annotated Segments**: 50  
> **Total Ground-Truth Directives Annotated**: 144  

---

## 1. Objectives of the Manual Annotation Process
In Natural Language Processing (NLP) and Information Extraction (IE) research, supervised and rule-based extractors must be benchmarked against an authoritative, human-annotated **Gold Standard** (Devlin et al., 2019; Chalkidis et al., 2020). 

Because Nigerian admission guidelines contain extreme lexical variation, ambiguous footnotes, and nested conditional clauses, this annotation protocol establishes:
1. A rigorous, repeatable procedure for segmenting and tagging raw admission texts.
2. A formalized First-Order Logic (FOL) schema for converting natural language clauses into machine-verifiable predicates.
3. An explicit ground-truth benchmark to measure the Precision, Recall, and $F_1$-score of the automated extraction pipeline reported in **Table 4.2 of Chapter Four**.

---

## 2. Text Corpus Sampling Strategy
The 50 policy text segments were drawn through **stratified domain sampling** across the five official regulatory tiers:
- **Tier 1 (JAMB National Apex)**: Selected standard brochure matrix rows from the official JAMB IBASS system (`https://www.jamb.gov.ng/ibass`) across seven academic faculties (Administration, Agriculture, Arts, Computing, Engineering, Medical Sciences, and Social Sciences).
- **Tier 2 (WAEC / NECO National Examination Councils)**: General tertiary matriculation credit regulations (e.g., Grade $C_6$ minimum threshold).
- **Tier 3 (Institutional Senate Prospectuses)**: Specific degree regulations from five focal universities (University of Ibadan, University of Lagos, Ahmadu Bello University, Obafemi Awolowo University, and Covenant University).
- **Tier 4 (Institutional Screening Bulletins)**: Official 2025/2026 cut-off bulletins.
- **Tier 5 (Departmental Curricular Guides)**: Prerequisite handbooks for clinical, engineering, and legal programmes.

---

## 3. Formal Annotation Schema (The Codebook)

Each policy text excerpt was read and annotated by identifying atomic statutory constraints. Every constraint was tagged according to five predefined attributes:

| Attribute | Schema Type | Permissible Values / Definitions | Example from Text |
| :--- | :--- | :--- | :--- |
| **`rule_type`** | Enumeration | `OLEVEL_SITTINGS`, `UTME_SCORE`, `UTME_SUBJECTS`, `OLEVEL_COMPULSORY`, `SPECIAL_WAIVER` | *"at not more than one sitting"* $\to$ `OLEVEL_SITTINGS` |
| **`criterion`** | Enumeration | `MAX_SITTINGS`, `MIN_SCORE`, `UTME_SUBJECT_COMBINATION`, `COMPULSORY_CREDITS`, `SPECIAL_WAIVER` | Target evaluation parameter |
| **`operator`** | Enumeration | `LTE` ($\le$), `GTE` ($\ge$), `EQUALS` ($=$), `SUBSET_OF` ($\subseteq$), `IN` ($\in$) | Mathematical predicate relation |
| **`target_value`** | JSON Object | Structured dictionary storing scalar cut-offs, sitting limits, or arrays of canonical subjects | `{"max_sittings": 1}`, `{"min_score": 280}` |
| **`source_metadata`**| String/Int | Document title, issuing body, publication year, and exact page number | UI College of Medicine Guide, p. 114 |

---

## 4. Annotation Decision Rules (Guidelines for the Annotator)

To maintain inter-annotator consistency and eliminate subjectivity, the following decision rules were strictly adhered to:

### 4.1 Sitting Limit Restrictions (`OLEVEL_SITTINGS`)
- **Rule 1**: Phrases like *"at one sitting"*, *"single sitting"*, or *"not more than one sitting"* MUST be annotated with `operator: LTE` and `target_value: {"max_sittings": 1}`.
- **Rule 2**: Phrases like *"at not more than two sittings"* or *"combined sittings"* MUST be annotated with `operator: LTE` and `target_value: {"max_sittings": 2}`.
- **Rule 3**: If a brochure row makes no mention of sittings, the statutory national default of 2 sittings is NOT annotated as an explicit textual extraction, but handled as a default system fallback.

### 4.2 UTME Score Cut-Off Thresholds (`UTME_SCORE`)
- **Rule 1**: Numeric integers between $140$ and $400$ bounded by keywords like *"cut-off"*, *"score"*, *"points"*, or *"minimum"* are annotated with `operator: GTE` and `target_value: {"min_score": N}`.
- **Rule 2**: Currency amounts, administrative charges, or post-UTME screening fees (e.g., *"2000 Naira processing fee"*) MUST NOT be tagged as cut-off scores. (Confusing these fees constituted the single False Positive recorded in Table 4.2).

### 4.3 UTME 4-Subject Combinations (`UTME_SUBJECTS`)
- **Rule 1**: When exactly four subjects are explicitly mandated, annotate with `operator: EQUALS` and list the canonical subject strings in `required_subjects`.
- **Rule 2**: When a faculty mandates English Language plus two core subjects and permits one elective from a list, annotate the core subjects with `operator: SUBSET_OF`.

### 4.4 O-Level Compulsory Subject Credits (`OLEVEL_COMPULSORY`)
- **Rule 1**: All subjects explicitly listed as mandatory credit passes are mapped to their canonical names (e.g., *"Maths"* $\to$ *"Mathematics"*) and stored under `compulsory_subjects`.
- **Rule 2**: The statutory credit pass threshold is set to `max_grade: "C6"` in accordance with WAEC and NECO regulations.

### 4.5 Special Institutional Waivers & Exceptions (`SPECIAL_WAIVER`)
- **Rule 1**: Clauses permitting subject substitutions (e.g., *"ABU accepts Further Mathematics in place of Chemistry for Engineering"*) are tagged as `SPECIAL_WAIVER` with `waiver_type: "SUBJECT_SUBSTITUTION"`.
- **Rule 2**: Concessional passes (e.g., *"A pass in Chemistry is acceptable provided candidate has a credit in Biology"*) are tagged with `waiver_type: "CONCESSIONAL_PASS"`.

---

## 5. Summary Distribution of the Gold-Standard Corpus

The resulting ground-truth corpus consists of **50 text segments** containing exactly **144 annotated rules**, distributed as follows:

| Constraint Category | Target Ground Truth ($N$) | Ground-Truth File Key |
| :--- | :---: | :--- |
| **Sitting Limit Restrictions** | **28** | `sitting_limit_restrictions` |
| **UTME Cut-Off Thresholds** | **35** | `utme_cutoff_thresholds` |
| **UTME 4-Subject Combinations** | **31** | `utme_4_subject_combinations` |
| **O-Level Compulsory Credits** | **38** | `olevel_compulsory_credits` |
| **Special Waivers / Exceptions** | **12** | `special_waivers_exceptions` |
| **TOTAL GROUND-TRUTH RULES** | **144** | `total_ground_truth_rules` |

---

## 6. Verification and Automated Replication
Any researcher or examiner can independently verify the automated extraction algorithm against this human-annotated Gold Standard by executing:

```bash
# In the repository root:
python3 -c "
import json
with open('data/evaluation_evidence/manually_annotated_policy_corpus_144_rules.json') as f:
    d = json.load(f)
print('Total Segments:', d['total_segments'])
print('Total Rules:', d['total_ground_truth_rules'])
print('Category Distribution:', d['category_distribution'])
"
```
This produces the exact counts reported in Chapter Four, Table 4.2.
