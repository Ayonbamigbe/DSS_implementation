# EXP-01: NLP Policy Extraction Experimental Protocol

**Project:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Candidate:** MSc Software Engineering Dissertation  
**Evaluation Objective:** Objective 1 — Evaluation of NLP-based extraction, normalisation, and formal representation of Nigerian university admission requirements  
**Methodological Alignment:** Chapter Three, Sections 3.4.1 (*Policy Knowledge Extraction and Transformation Architecture*), 3.4.2 (*Rule Normalisation and Constraint Representation*), and 3.6.2 (*NLP Extraction Evaluation Metrics*)  
**Experimental Status:** Phase 3 Implementation & Exploratory Pilot Evaluation  

---

## 1. Experimental Objectives

The primary objective of Experiment 1 (EXP-01) is to empirically evaluate and compare the automated extraction, entity recognition, and formal constraint synthesis of Nigerian university admission policy statements from authentic regulatory texts (the official JAMB IBASS brochure and university screening prospectuses).

Specifically, EXP-01 evaluates:
1. **Named Entity Recognition (NER) Accuracy:** Precision, Recall, and $F_1$-score across eight domain-specific admission entity categories.
2. **Rule Normalisation & Formal Representation:** Synthesizing unstructured entity spans into machine-readable `AdmissionRule` records conforming to the system's formal predicate logic schema.
3. **Architectural Comparison:** Comparative performance across three distinct pipelines:
   - *Baseline:* Deterministic gazetteer and regular expression pipeline (`PolicyExtractor`).
   - *Neural:* Fine-tuned Transformer token classification model (`DistilBERT`).
   - *Hybrid:* Neuro-symbolic pipeline combining neural span recognition with symbolic domain normalisation.
4. **Generalisation & Leakage Prevention:** Rigorous evaluation on a strictly held-out test split unseen during training or hyperparameter tuning.

---

## 2. Experimental Dataset & Split Protocol

### 2.1 Corpus Specification
- **Dataset File:** `data/gold_standard/nlp_policy_corpus_50_passages.json`
- **Total Authentic Passages:** 50
- **Total Reference Entity Annotations:** 578
- **Total Structured Reference Constraints:** 144
- **Curated Policy Sources:** Official JAMB IBASS Matriculation Brochure (2025/2026), University of Ibadan (UI), University of Lagos (UNILAG), Obafemi Awolowo University (OAU), Ahmadu Bello University (ABU), and Trinity University, Yaba.
- **Reviewer Status:** `1.0.0-draft` (`PENDING_REVIEW`). All performance figures reported herein represent an **exploratory pilot baseline**, pending multi-annotator inter-rater agreement (Cohen's Kappa) validation.

### 2.2 Leakage Prevention & Data Partitioning
To prevent data contamination and overly optimistic evaluation figures:
1. **Training & Domain Adaptation Split (35 Passages, 70%):**
   - Identifier Range: `EX_001` through `EX_035`
   - Total Reference Entities: 430
   - Total Reference Rules: 126
   - Purpose: Exclusively used for fine-tuning the Transformer token classification head.
2. **Held-Out Test Split (15 Passages, 30%):**
   - Identifier Range: `EX_036` through `EX_050`
   - Total Reference Entities: 148
   - Total Reference Rules: 18
   - Purpose: Exclusively used for the comparative evaluation between Rule-Based, Neural, and Hybrid models.
   - **Isolation Guarantee:** The test passages, their vocabulary, and their token spans are completely isolated from the model during training.

---

## 3. Entity & Rule Representation Taxonomy

### 3.1 Named Entity Categories (8 Classes)
| Entity Label | Description | Example Tokens from Corpus |
| :--- | :--- | :--- |
| `INSTITUTION` | Nigerian university or degree-awarding institution | "University of Ibadan", "OAU", "UNILAG" |
| `PROGRAMME` | Degree programme or discipline name | "Medicine and Surgery", "Accounting", "Civil Engineering" |
| `SUBJECT` | Secondary school or UTME academic subject | "English Language", "Mathematics", "Physics", "Biology" |
| `GRADE` | Minimum academic attainment or grade requirement | "credit passes", "credit", "distinction", "C6" |
| `SCORE_THRESHOLD` | Numerical aggregate score cut-off mark | "280", "200", "180" |
| `SITTING_LIMIT` | Permitted examination sittings restriction | "one (1) sitting", "not more than two sittings" |
| `QUALIFICATION_TYPE` | Educational credential or examination level | "O-Level", "SSCE", "UTME", "Direct Entry" |
| `EXAM_BOARD` | Official examination council or board | "WAEC", "NECO", "NABTEB", "JAMB" |

### 3.2 Formal Constraint Types
Conforming to the formal predicate schema defined in Chapter Three (Section 3.3.1):
1. `UTME_SCORE`: Minimum composite score threshold ($\text{UTME\_Score} \ge T$).
2. `OLEVEL_SITTINGS`: Sitting count restriction ($\text{Sittings} \le S_{\max}$).
3. `UTME_SUBJECTS`: Mandatory 4-subject combination ($\text{Subjects}_{\text{req}} \subseteq \text{UTME}_{\text{taken}}$).
4. `OLEVEL_COMPULSORY`: 5 credit passes including core subject prerequisites ($\text{PassedCredits}(C) \ge 5$).
5. `INSTITUTIONAL_EXCEPTION`: University-specific Senate derogation or special waiver.

---

## 4. Evaluation Metrics & Formulas

As specified in Chapter Three, Section 3.6.2, performance is measured using the following mathematical definitions:

### 4.1 Token-Level Entity Extraction Metrics
For each entity category $c \in C$:

$$\text{Precision}_c = \frac{\text{TP}_c}{\text{TP}_c + \text{FP}_c}$$

$$\text{Recall}_c = \frac{\text{TP}_c}{\text{TP}_c + \text{FN}_c}$$

$$F_{1,c} = \frac{2 \times \text{Precision}_c \times \text{Recall}_c}{\text{Precision}_c + \text{Recall}_c}$$

Where:
- $\text{TP}_c$ (True Positives): Extracted entity span matching the reference entity on both semantic label and span text / boundary overlap (character $\text{IoU} \ge 0.3$).
- $\text{FP}_c$ (False Positives): Extracted entity with no corresponding reference entity in the passage.
- $\text{FN}_c$ (False Negatives): Reference entity that the extraction pipeline failed to retrieve.

**Global Aggregation:**
- **Micro-Average $F_1$:** Computed globally over aggregated $\sum \text{TP}$, $\sum \text{FP}$, and $\sum \text{FN}$. Reflects token-weighted overall utility.
- **Macro-Average $F_1$:** Arithmetic mean of category-level $F_1$ scores: $\frac{1}{|C|} \sum_{c \in C} F_{1,c}$. Reflects unweighted category balance.

### 4.2 Full-Rule Exact-Match Accuracy
A predicted admission rule $R_{\text{pred}}$ matches a reference rule $R_{\text{ref}}$ if and only if all four structural components match:
1. $\text{RuleType}(R_{\text{pred}}) = \text{RuleType}(R_{\text{ref}})$
2. $\text{Criterion}(R_{\text{pred}}) = \text{Criterion}(R_{\text{ref}})$
3. $\text{Operator}(R_{\text{pred}}) = \text{Operator}(R_{\text{ref}})$
4. $\text{TargetValue}(R_{\text{pred}}) \equiv \text{TargetValue}(R_{\text{ref}})$ (matching score threshold, max sittings, or subject sets with Jaccard index $\ge 0.75$).

$$\text{Full-Rule Exact-Match Accuracy} = \frac{\text{Total Exact Rule Matches}}{\text{Total Reference Rules}}$$

---

## 5. Execution Environment & Reproducibility

- **Hardware Platform:** Apple Silicon M-series (MPS acceleration enabled)
- **Runtime Environment:** Python 3.10.8 virtual environment (`.venv`)
- **Key Dependencies:** PyTorch 2.14.1, Hugging Face Transformers 5.20.2, Scikit-learn 1.7.2, Seqeval 1.2.2
- **Reproducible Commands:**
  ```bash
  # 1. Run Rule-Based Baseline Evaluation (Full 50 passages)
  PYTHONPATH=. .venv/bin/python scripts/research_evaluation/run_exp01_rule_based_baseline.py

  # 2. Train / Fine-Tune Transformer Model (35 training passages)
  PYTHONPATH=. .venv/bin/python scripts/research_evaluation/train_transformer_ner.py

  # 3. Run Fair Comparative Evaluation (15 held-out test passages)
  PYTHONPATH=. .venv/bin/python scripts/research_evaluation/run_exp01_comparative_eval.py
  ```
