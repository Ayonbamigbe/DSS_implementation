# EXP-01: Rule-Based NLP Policy Extraction Baseline Report

**Project:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Candidate:** MSc Software Engineering Dissertation  
**Experimental Stage:** Objective 1 — Baseline Evaluation (Chapter Four, Section 4.2)  
**Evaluated Artifact:** Deterministic Rule-Based Extractor (`backend/app/nlp/extractor.py` & `normalizer.py`)  
**Corpus:** `data/gold_standard/nlp_policy_corpus_50_passages.json` (50 Authentic Passages)  
**Status:** Pilot Exploratory Baseline (Corpus Annotations: `1.0.0-draft`, `PENDING_REVIEW`)  

---

## 1. Executive Summary

As formulated in Chapter Three (Section 3.4.1), the system's baseline NLP capability relies on a deterministic, gazetteer-driven, and regular expression pipeline (`PolicyExtractor`). This report documents the empirical baseline performance of this architecture across 50 authentic regulatory admission passages from Nigerian tertiary institutions and the official Joint Admissions and Matriculation Board (JAMB) IBASS brochure.

### Global Metric Highlights
- **Total Passages Evaluated:** 50
- **Total Reference Entities:** 578
- **Total Reference Constraints:** 144
- **Entity Extraction Micro-Averages:**
  - **Precision:** 0.9131 (91.31%)
  - **Recall:** 0.8910 (89.10%)
  - **$F_1$-Score:** **0.9019** (90.19%)
- **Entity Extraction Macro-Averages:**
  - **Precision:** 0.7456 (74.56%)
  - **Recall:** 0.7668 (76.68%)
  - **$F_1$-Score:** **0.7278** (72.78%)
- **Full-Rule Exact-Match Accuracy:** **79.17%** (114 out of 144 structured reference constraints exactly synthesized)

> [!NOTE]
> All metrics reported herein represent real experimental inference executed by `scripts/research_evaluation/run_exp01_rule_based_baseline.py` and serialized to `data/experiments/exp01_nlp_extraction/rule_based_baseline_predictions.json`. Because human expert attestation across multiple external reviewers remains `PENDING_REVIEW`, these figures are classified as an **exploratory pilot baseline**.

---

## 2. Category-by-Category Entity Performance

The table below details the performance of the rule-based baseline across the eight targeted entity categories:

| Entity Category | Reference Count | Extracted Count | TP | FP | FN | Precision | Recall | $F_1$-Score |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `SCORE_THRESHOLD` | 46 | 44 | 44 | 0 | 2 | **1.0000** | 0.9565 | **0.9778** |
| `SITTING_LIMIT` | 49 | 47 | 47 | 0 | 2 | **1.0000** | 0.9592 | **0.9792** |
| `QUALIFICATION_TYPE` | 80 | 80 | 80 | 0 | 0 | **1.0000** | **1.0000** | **1.0000** |
| `EXAM_BOARD` | 4 | 4 | 4 | 0 | 0 | **1.0000** | **1.0000** | **1.0000** |
| `SUBJECT` | 331 | 287 | 286 | 1 | 45 | **0.9965** | 0.8640 | **0.9256** |
| `GRADE` | 62 | 56 | 53 | 3 | 9 | 0.9464 | 0.8548 | **0.8983** |
| `PROGRAMME` | 2 | 46 | 1 | 45 | 1 | 0.0217 | 0.5000 | 0.0417 |
| `INSTITUTION` | 4 | 0 | 0 | 0 | 4 | 0.0000 | 0.0000 | 0.0000 |
| **Micro Total** | **578** | **564** | **515** | **49** | **63** | **0.9131** | **0.8910** | **0.9019** |
| **Macro Average** | — | — | — | — | — | **0.7456** | **0.7668** | **0.7278** |

---

## 3. Structural Rule Synthesis Performance

The baseline synthesizes candidate admission rules by combining recognized entities with syntactic clause patterns:

| Rule Type | Reference Rules | Correctly Synthesized | Exact Match Accuracy | Failure Modes Identified |
| :--- | :---: | :---: | :---: | :--- |
| `UTME_SCORE` | 46 | 44 | **95.65%** | Two complex composite cut-off clauses with non-standard phrasing ("merit benchmark not below 200"). |
| `OLEVEL_SITTINGS` | 49 | 47 | **95.92%** | Rare sitting phrasing ("at one sitting only") not captured by primary regex pattern. |
| `UTME_SUBJECTS` | 24 | 14 | **58.33%** | Complex elective clauses ("and any two from Science subjects") where elective sets were partially merged. |
| `OLEVEL_COMPULSORY` | 25 | 9 | **36.00%** | Multi-clause sentences combining compulsory core with department-specific alternative credit groups. |
| **Overall Rules** | **144** | **114** | **79.17%** | Syntactic ambiguity and multi-predicate dependency limitations. |

---

## 4. Error Analysis & Limitations of the Rule-Based Approach

The empirical results reveal distinct strengths and architectural limitations that substantiate the research design of Chapter Three:

### 4.1 Strengths of Deterministic Regex & Gazetteers
1. **High Precision on Structured Numerical & Lexical Formats:**
   Categories with rigid syntactic patterns (`SCORE_THRESHOLD`, `SITTING_LIMIT`, `QUALIFICATION_TYPE`, `EXAM_BOARD`) achieve near-perfect precision ($1.0000$) and high recall ($>0.95$). Regular expressions reliably recognize standardized token shapes (e.g. 3-digit score numbers between 140 and 400).
2. **Canonical Subject Disambiguation:**
   The domain gazetteer in `normalizer.py` correctly mapped colloquial subject variants ("lit in eng", "agric", "further maths", "crk") to canonical brochure names with $99.65\%$ precision.

### 4.2 Critical Failure Modes
1. **Severe Gazetteer Context Blindness (`PROGRAMME` & `INSTITUTION`):**
   - The rule-based extractor suffered an extreme False Positive rate on `PROGRAMME` ($45$ FPs), achieving an $F_1$ of only $0.0417$. The gazetteer matched programme names whenever common words appeared in general prose (e.g., matching "Law" or "Economics" as degree programmes when they were mentioned purely as O-Level subjects).
   - Furthermore, `INSTITUTION` achieved $0.0000$ recall because institutions were cited with varying abbreviations or subordinate clauses ("OAU Ile-Ife", "Great Ife", "ABU Zaria") not present in rigid string dictionaries.
2. **Subject Recall Gaps in Complex Clauses (45 False Negatives):**
   - Missed subjects occurred when policy texts used compound phrases ("any three of Physics, Chemistry, Biology and Agricultural Science") or departmental abbreviations that breached rigid token boundary assumptions.
3. **Multi-Constraint Combinatorial Failure in Full Rules:**
   - While individual entities were recognized with $90.19\%$ micro $F_1$, full-rule accuracy dropped to $79.17\%$. When a single passage contained both UTME and O-Level subject requirements, the rule-based extractor occasionally conflated subjects between the two qualifications.

---

## 5. Justification for Transformer-Based Architecture

These empirical findings provide quantitative justification for the neuro-symbolic hybrid architecture proposed in Chapter Three:
1. **Contextual Token Classification:** A Transformer architecture (e.g., fine-tuned `DistilBERT`) is required to distinguish when a word like "Economics" denotes an **academic subject** versus a **degree programme** based on surrounding syntactic context.
2. **Robust Boundary Span Recognition:** Neural representations can overcome rigid dictionary matching for institution and programme entity spans.
3. **Hybrid Complementarity:** The neural component must be coupled with the symbolic normalizer so that extracted token spans are mapped to deterministic constraint predicates without introducing generative hallucination into authoritative eligibility decisions.
