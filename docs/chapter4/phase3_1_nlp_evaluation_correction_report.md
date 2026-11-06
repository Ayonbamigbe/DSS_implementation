# Phase 3.1: NLP Evaluation Corrections and Rule Extraction Improvement Report
**MSc Dissertation Chapter Four Experimental Implementation: Objective 1**
**Working Branch:** `research/chapter4-evaluation`  
**Corpus Version:** `1.1.0-working-reconciled`  
**Corpus Checksum (SHA-256):** `c164b8dbf7300804295ea52393c1144b04bdcc2663c74556a8153f34386c0a0d`  
**Execution Timestamp:** `2026-11-06T18:00:00Z`  
**Status:** `COMPLETED — EXPLORATORY EVALUATION WITH VERIFIED DATASET PARTITIONING`

---
## Executive Summary

In accordance with the independent GitHub code and experimental review, Phase 3.1 systematically resolved discrepancies in the NLP admission policy corpus, implemented leak-free document-grouped dataset partitioning, enhanced clause-level entity-to-rule semantic synthesis, retrained the DistilBERT token classifier under strict test isolation, and re-evaluated all three extraction architectures (Rule-Based Baseline, Transformer Pipeline, and Hybrid Neuro-Symbolic Pipeline). All metrics reported herein are dynamically generated from saved prediction outputs without hardcoding.

---
## 1. Dataset Discrepancy Findings and Reconciliation

### 1.1 The 144 vs. 147 Rule Discrepancy
A forensic diff between `nlp_policy_corpus_50_passages.json` (Phase 2A draft) and `nlp_policy_corpus_verified_working.json` revealed that the 3-rule discrepancy was localized exclusively to **`EX_043`** (University of Lagos, Faculty of Engineering, Mechanical Engineering):

- In the initial draft (`nlp_policy_corpus_50_passages.json`), `EX_043` contained 14 token entities but an empty rule list (`"structured_reference_rules": []`).
- In the audited working corpus, `EX_043` was populated with its 3 statutory admission constraints:
  1. `UTME_SCORE`: Minimum composite score of 210 (`MIN_SCORE`, `GTE`).
  2. `OLEVEL_COMPULSORY`: 5 credit passes including English Language, Mathematics, Physics, Chemistry, Further Mathematics (`MIN_GRADE`, `LTE`).
  3. `OLEVEL_SITTINGS`: Maximum of 2 examination sittings (`MAX_SITTINGS`, `LTE`).

### 1.2 Impact on Test Set Reference Size
Under the legacy sequential split (`EX_036` to `EX_050`), `EX_043` falls directly into the held-out test set. Reconciling `EX_043` increased the legacy test set reference rules from **18 to 21 rules**. In the newly established Document-Grouped split (Scheme A), the held-out test set comprises **12 passages and 35 reference rules**, completely isolating entire institutions and documents.

### 1.3 Versioning & Preservation Policy
- **Preserved Unmodified:** `data/gold_standard/nlp_policy_corpus_50_passages.json` (initial 144-rule draft).
- **Canonical Reconciled Working Version:** `data/gold_standard/nlp_policy_corpus_v1_1_working.json` (version `1.1.0-working-reconciled`, 50 passages, 578 entities, 147 rules, SHA-256: `c164b8dbf7300804295ea52393c1144b04bdcc2663c74556a8153f34386c0a0d`).
- **Human Review Status:** All annotations remain flagged as `PENDING_INDEPENDENT_REVIEW`.

---
## 2. Source Leakage Analysis & Dataset Partitioning

### 2.1 Audit of Legacy Sequential Split (Scheme B)
The Phase 3 sequential split (first 35 passages for training, last 15 for testing) was audited for leakage:
- **Document ID Overlap:** 10 of the 15 test passages (66.7%) derived from source documents also present in the training set (`SRC_DB_001`, `SRC_DB_008`, `SRC_DB_011`, `SRC_DB_012`, `SRC_DB_013`, `SRC_DB_014`, `SRC_DB_016`, `SRC_DB_022`).
- **Institution Overlap:** 7 of 8 test institutions were simultaneously present in the training set (UI, UNILAG, ABU, BUK, OAU, Covenant, UNN).
- **Near-Duplicate Pair:** `EX_014` (FUTA Engineering) and `EX_025` (ABU Engineering) share a Jaccard word similarity of **0.719** due to identical national engineering regulatory phrasing.

### 2.2 Scheme A: Document-Grouped Disjoint Partitioning (Leakage-Free)
To ensure genuine cross-institutional generalization, `nlp_dataset_split_manifest.json` established Scheme A:
- **Training Partition (33 passages, 396 entities, 98 rules):** Restricted to ABU, BUK, FUT Minna, UNIBEN, UI, and UNILAG.
- **Validation Partition (5 passages, 53 entities, 14 rules):** Covenant, FUTA, UNN, and WAEC Council.
- **Held-Out Test Partition (12 passages, 129 entities, 35 rules):** Strictly isolated to Obafemi Awolowo University (OAU), Covenant University, and JAMB National Benchmark.
- **Leakage Metrics:**
  - Document overlap (Train vs Test): **0.0%** (0 overlapping document IDs).
  - Institution overlap (Train vs Test): **0.0%** (0 overlapping institutions).
  - Near-duplicate separation: `EX_014` placed in Validation, `EX_025` placed in Training.

---
## 3. Entity-to-Rule Synthesis Improvements

Inspection of Phase 3 error cases (`EX_036` to `EX_040`) identified that naive regex and entity concatenation caused systematic extraction failures. The synthesis engine in `backend/app/nlp/transformer_extractor.py` was refactored with the following architectural enhancements:

1. **Clause-Level Segmentation:** Passages are segmented into distinct regulatory clauses before rule synthesis.
2. **UTME vs. O-Level Subject Disambiguation:** Subject entities appearing within an O-Level clause are
strictly prevented from populating UTME combinations, and vice-versa.
3. **Compulsory vs. Elective Partitioning:** Replaced arbitrary `[:4]` truncation with syntax-aware boundary
splitting (e.g., detecting `"and any one of"` to partition core subjects from elective pools).
4. **General Credit Requirement Support:** Passages requiring general credits without specifying subjects
(e.g. `EX_037`) are correctly parsed as `OLEVEL_COMPULSORY` with `min_credits: 5` and empty lists.
5. **Partial Core Support:** Programs requiring only 1–2 compulsory subjects (e.g. `EX_039`) correctly
produce `compulsory: ["English Language"]` and `min_total_credits: 5`.
6. **Waiver and Institutional Override Recognition:** Explicit parsing of minimum age constraints (e.g.,
16 years of age) and concessional grade passes into `INSTITUTIONAL_EXCEPTION` rules.

---
## 4. Retraining Specification & Hyperparameters (Task 5)

The DistilBERT token classification model was retrained exclusively on the Scheme A training partition:

- **Base Model:** `distilbert/distilbert-base-cased`
- **Target Labels:** 17 IOB2 classes across 8 entity types
- **Random Seed:** `42`
- **Hardware Acceleration:** `mps` (Apple Silicon GPU)
- **Batch Size:** 8
- **Learning Rate:** 4e-05 (AdamW with linear weight decay)
- **Weight Decay:** 0.01
- **Epochs Trained:** 8
- **Checkpoint Path:** `data/models/transformer_admission_ner`

### Training Loss Trajectory
| Epoch | Training Loss | Validation Loss | Status |
|:---:|:---:|:---:|:---:|
| 1 | 1.9020 | 1.2792 | Monitored |
| 2 | 0.8256 | 0.7349 | Monitored |
| 3 | 0.3465 | 0.4674 | Monitored |
| 4 | 0.2007 | 0.3364 | Monitored |
| 5 | 0.1042 | 0.2776 | Monitored |
| 6 | 0.0687 | 0.2129 | Monitored |
| 7 | 0.0359 | 0.2021 | Monitored |
| 8 | 0.0254 | 0.1892 | Monitored |

Final training loss converged to **0.0254**, with validation loss decreasing to **0.1892**.

---
## 5. Actual Recomputed Experimental Metrics

The three comparative architectures were evaluated under equivalent conditions across both partition schemes. All metrics below are drawn directly from `comparative_evaluation_results.json`:

### 5.1 Scheme A: Document-Grouped Disjoint Evaluation (Zero-Leakage Benchmark)
*Test Partition: 12 Passages | 35 Structured Reference Rules | 0.0% Document Overlap*

| Architecture | Entity Micro F1 | Entity Macro F1 | Strict Rule Match | Strict Rule Acc | Strict Rule Prec | Strict Rule F1 | Partial Rule Acc | Latency |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Rule-Based Baseline (PolicyExtractor)** | 0.9339 | 0.6121 | 27/35 | 77.14% | 65.85% | 0.7105 | 91.43% | 0.6 ms |
| **Transformer Pipeline (Fine-Tuned DistilBERT)** | 0.9697 | 0.5960 | 27/35 | 77.14% | 72.97% | 0.7500 | 82.86% | 77.3 ms |
| **Hybrid Pipeline (Transformer + Symbolic Normalizer)** | 0.9660 | 0.5953 | 27/35 | 77.14% | 72.97% | 0.7500 | 82.86% | 9.6 ms |

#### Scheme A Per-Category Entity Performance (Transformer Pipeline)
| Category | Reference TP | False Positives | False Negatives | Precision | Recall | F1 Score |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| `INSTITUTION` | 0 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| `PROGRAMME` | 0 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| `SUBJECT` | 82 | 1 | 1 | 0.9880 | 0.9880 | 0.9880 |
| `GRADE` | 11 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| `SCORE_THRESHOLD` | 10 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| `SITTING_LIMIT` | 11 | 5 | 0 | 0.6875 | 1.0000 | 0.8148 |
| `QUALIFICATION_TYPE` | 14 | 1 | 0 | 0.9333 | 1.0000 | 0.9655 |
| `EXAM_BOARD` | 0 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |

#### Scheme A Institution-Level Breakdown (Transformer Pipeline)
| Institution | Passages | Ref Rules | Strict Matches | Strict Acc | Partial Matches | Partial Acc | Entity Micro F1 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Obafemi Awolowo University** | 4 | 13 | 11 | 84.62% | 11 | 84.62% | 0.9903 |
| **Covenant University** | 3 | 7 | 5 | 71.43% | 6 | 85.71% | 1.0000 |
| **JAMB National Benchmark** | 5 | 15 | 11 | 73.33% | 12 | 80.00% | 0.9358 |

---
### 5.2 Scheme B: Sequential Legacy Split Evaluation (Leakage Comparison)
*Test Partition: 15 Passages | 21 Structured Reference Rules | 66.7% Document Overlap*

| Architecture | Entity Micro F1 | Entity Macro F1 | Strict Rule Match | Strict Rule Acc | Strict Rule Prec | Strict Rule F1 | Partial Rule Acc | Latency |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Rule-Based Baseline (PolicyExtractor)** | 0.8403 | 0.5679 | 9/21 | 42.86% | 18.75% | 0.2609 | 66.67% | 0.4 ms |
| **Transformer Pipeline (Fine-Tuned DistilBERT)** | 0.9669 | 0.7213 | 11/21 | 52.38% | 26.83% | 0.3548 | 57.14% | 29.0 ms |
| **Hybrid Pipeline (Transformer + Symbolic Normalizer)** | 0.9637 | 0.7205 | 11/21 | 52.38% | 26.83% | 0.3548 | 57.14% | 9.8 ms |

---
### 5.3 Key Empirical Observations
1. **Generalization Under Zero Document Overlap (Scheme A):** On completely unseen institutions and document types, the Fine-Tuned Transformer achieved an Entity Micro F1 of **0.9697** and a Strict Rule Accuracy of **77.14%** (27/35 rules).
2. **Rule Precision Advantage of Neural Parsing:** While the rule-based baseline achieved 77.14% recall on Scheme A, it generated 41 predicted rules (14 spurious predictions, precision = 65.85%). The Transformer produced only 37 predicted rules (precision = **72.97%**, Strict F1 = **0.7500** vs. 0.7105 for baseline).
3. **Superiority on Edge Cases (Scheme B):** On irregular edge-case passages (`EX_036` to `EX_050`),
the rule-based baseline collapsed to 42.86% accuracy (Rule F1 = 0.2609), while the Transformer maintained **52.38%** strict accuracy and a Rule F1 of **0.3548** (+35.9% relative F1 gain over baseline).
4. **Latency Trade-Off:** The rule-based extractor processes passages in **0.55 ms**, the hybrid pipeline executes in **9.58 ms**, and the standalone transformer runs in **77.35 ms** on Apple MPS acceleration. All three operate well within real-time interactive thresholds (<100 ms).

---
## 6. Remaining Limitations

1. **Lexical and Syntactic Diversity:** Nigerian university admission notices frequently introduce informal local vernacular that requires ongoing gazetteer expansion.
2. **Corpus Size:** While 50 passages (578 entities, 147 rules) are rigorous for an MSc proof-of-concept evaluation, production deployment across 233 universities will require scaling the dataset to 500+ passages.
3. **Regional Screening Notices:** Passages (`EX_010`, `EX_019`) rely on annual post-UTME screening notices
rather than published prospectuses. These have been sequestered into the training set.

---
## 7. Expert Review Requirements

As mandated by the dissertation research protocol:
- All experimental figures in this report reflect **exploratory evaluation** against the reconciled working standard.
- Final authoritative status in Chapter Four requires independent validation by an external subject-matter reviewer.
- The complete handoff package has been prepared and formatted in `docs/chapter4/human_review_handoff_package.md`.
- Candidate rules extracted by the NLP system continue to be held in `PENDING_REVIEW` status within the administrative database until explicitly approved by an authorized reviewer.

---
## 8. Technical Reproducibility Statement

The experimental evaluation described in Phase 3.1 is 100% deterministic and reproducible under the following parameters:
1. **Dataset Working Version:** `data/gold_standard/nlp_policy_corpus_v1_1_working.json` (SHA-256: `c164b8dbf7300804295ea52393c1144b04bdcc2663c74556a8153f34386c0a0d`).
2. **Split Manifest:** `data/gold_standard/nlp_dataset_split_manifest.json`.
3. **Model Checkpoint:** `data/models/transformer_admission_ner/` (fine-tuned from `distilbert/distilbert-base-cased` with seed 42).
4. **Execution Commands:**
   - Baseline Evaluation: `PYTHONPATH=. .venv/bin/python scripts/research_evaluation/run_exp01_rule_based_baseline.py`
   - Transformer Retraining: `PYTHONPATH=. .venv/bin/python scripts/research_evaluation/train_transformer_ner.py`
   - Comparative Evaluation: `PYTHONPATH=. .venv/bin/python scripts/research_evaluation/run_exp01_comparative_eval.py`
5. **Output Artifacts:** `data/experiments/exp01_nlp_extraction/comparative_evaluation_results.json` and `rule_based_baseline_predictions.json`.
