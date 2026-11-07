# Phase 5: Final Policy Dataset Integrity and Formal Rule Audit

**Dissertation Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Branch:** `research/chapter4-evaluation`  
**Date:** 7 November 2026  
**Auditor / Author:** Ayonbamigbe (MSc Software Engineering Candidate)  
**Primary Artifacts:**
- Full Source-Corrected Policy Corpus: [`data/gold_standard/nlp_policy_corpus_v1_2_source_corrected.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/gold_standard/nlp_policy_corpus_v1_2_source_corrected.json) (SHA256: `20db6e786c4c601daf8d6786d50914dd4c326786ea1981dd14f82c5236e9b048`)
- Repaired Source-Supported Subset: [`data/gold_standard/nlp_policy_corpus_v1_2_source_supported_subset.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/gold_standard/nlp_policy_corpus_v1_2_source_supported_subset.json) (SHA256: `8427545e58d9b74006966a5bc5eb116cda50fe7b4a8d6660e30944afa26bacc7`)
- Strict Bipartite Rule Matcher: [`backend/app/nlp/rule_matcher.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/nlp/rule_matcher.py)
- Subset Evidence Check Harness: [`scripts/research_evaluation/run_subset_evidence_check.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/scripts/research_evaluation/run_subset_evidence_check.py)
- Subset Evaluation Results: [`data/experiments/exp01_nlp_extraction/subset_evidence_check_results.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp01_nlp_extraction/subset_evidence_check_results.json)

---

## 1. Formal Rule Representation Corrections

Following a comprehensive GitHub review of the Phase 5 draft corpus, a rigorous structural audit was performed across all 50 passages and their structured reference rules. Specific attention was directed to correcting schema misalignments where rule types, elective clauses, or concessional passes were inaccurately modeled.

### 1.1 Concessional Pass vs. Compulsory Credit (`EX_030` — UNN Mass Communication)
- **Defect in Prior Draft:** Mathematics was listed in `compulsory_subjects` under an `OLEVEL_COMPULSORY` rule requiring a credit pass (Grade C6 or higher).
- **Official Policy Corroboration:** The University of Nigeria, Nsukka (UNN) Department of Mass Communication explicitly permits a **pass in Mathematics** (Grade D7 or E8) rather than requiring a credit.
- **Formal Correction Applied:** In `v1.2`, Mathematics was removed from `compulsory_subjects` (which now correctly requires only English Language and Literature in English). The Mathematics pass requirement is formally encoded as a `SPECIAL_WAIVER` rule with `waiver_type: "CONCESSIONAL_PASS"` specifying `minimum_grade: "E8"`. In downstream constraint evaluation, this ensures candidates with D7 or E8 in Mathematics are not falsely flagged as ineligible.

### 1.2 Ordinary Elective Subject Groups vs. Special Waivers (`EX_044`, `EX_046`)
- **Defect in Prior Draft:** In `EX_044` (UNILAG Building Technology) and `EX_046` (JAMB Agriculture), alternative elective options (e.g. Technical Drawing or Agricultural Science) were incorrectly represented as `SPECIAL_WAIVER` rules.
- **Official Policy Corroboration:** UNILAG 2025/26 Requirements PDF (p. 17) and JAMB regulations specify that these are standard elective options, not discretionary administrative waivers.
- **Formal Correction Applied:** Elective requirements are now formalized directly inside the `OLEVEL_COMPULSORY` rule schema using `elective_subjects` and `min_electives: 1`. Waivers are strictly reserved for genuine regulatory concessions (such as grade relaxations or institutional sitting exemptions).

### 1.3 Exact Elective Specifications and Counts (`EX_021`, `EX_031`, `EX_033`, `EX_040`, `EX_047`)
- **`EX_021` (UNILAG Computer Science):** The draft previously required Chemistry as a mandatory UTME subject. Official UNILAG guidelines (p. 23) require English Language, Mathematics, Physics, and **Chemistry OR Biology**. Corrected to specify `compulsory_subjects: ["English Language", "Mathematics", "Physics"]` with `elective_subjects: ["Chemistry", "Biology"]` and `min_electives: 1` in both O-Level and UTME rules.
- **`EX_031` (UNILAG Accounting):** The draft asserted Financial Accounting was mandatory in UTME. Official guidelines (p. 19) state Financial Accounting is an optional elective. Corrected to require English Language, Mathematics, Economics, and one elective chosen from Arts, Science, or Social Sciences.
- **`EX_033` (Covenant Accounting):** Financial Accounting was corrected from a mandatory constraint to an elective alongside Commerce and Government.
- **`EX_040` (UNILAG Architecture):** O-Level electives were updated to explicitly require Fine Art or Technical Drawing (`min_electives: 1`) alongside compulsory English, Mathematics, and Physics.
- **`EX_047` (UNILAG Political Science):** O-Level electives were formalized as Economics or Geography (`min_electives: 1`) alongside compulsory English and Government.

### 1.4 Sitting Restrictions Formally Assigned to Appropriate Rules
- Across UNILAG programmes (`EX_002`, `EX_007`, `EX_021`, `EX_027`, `EX_031`, `EX_040`, `EX_044`, `EX_047`) and University of Ibadan clinical/pharmacy programmes (`EX_001`, `EX_005`, `EX_008`, `EX_041`), institutional policy strictly mandates that all required O-Level credits must be obtained at **a single sitting**.
- Rather than overloading `OLEVEL_COMPULSORY` with an ad-hoc sitting property, each single-sitting constraint is formalized as an explicit, separate `OLEVEL_SITTINGS` rule with `operator: "<="`, `target_value: 1`, and `applicable_cycle: "2025/2026"`.

### 1.5 Screening Minimums vs. Departmental Final Cut-offs
- The distinction between raw UTME statutory screening minimums and composite merit screening aggregates was strictly enforced.
- In `EX_002` (UNILAG MBBS) and `EX_007` (UNILAG Physiotherapy), the original text claimed an "institutional screening threshold: 250" or "230". Official 2025 UNILAG screening publications confirm that the statutory minimum to participate in screening is 200, whereas higher cut-offs are composite post-screening merit scores. In the repaired subset, unsupported raw score claims were removed completely from the excerpt.

---

## 2. Repaired Source-Supported Subset: Contents and Status

The source-supported analysis subset (`data/gold_standard/nlp_policy_corpus_v1_2_source_supported_subset.json`) was completely repaired to eliminate uncorroborated text statements.

### 2.1 Provenance and Excerpt Typology
Each passage in the subset is assigned an explicit `excerpt_type` and `evidence_provenance`:

| ID | Institution | Programme | Excerpt Type | Evidence Provenance | Retained Rules |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **`EX_002`** | University of Lagos | Medicine & Surgery (MBBS) | `RESEARCHER_PARAPHRASE_OF_OFFICIAL_SOURCE_TABLE` | `SAME_CYCLE_OFFICIAL_SUPPORT` | 3 |
| **`EX_007`** | University of Lagos | Physiotherapy | `RESEARCHER_PARAPHRASE_OF_OFFICIAL_SOURCE_TABLE` | `SAME_CYCLE_OFFICIAL_SUPPORT` | 3 |
| **`EX_010`** | Bayero University Kano | Radiography | `CONFIRMED_OFFICIAL_PUBLICATION_EXCERPT` | `SAME_CYCLE_OFFICIAL_SUPPORT` | 1 |
| **`EX_019`** | FUT Minna | Telecommunication Eng. | `CONFIRMED_OFFICIAL_PUBLICATION_EXCERPT` | `SAME_CYCLE_OFFICIAL_SUPPORT` | 2 |
| **`EX_021`** | University of Lagos | Computer Science (B.Sc) | `RESEARCHER_PARAPHRASE_OF_OFFICIAL_SOURCE_TABLE` | `SAME_CYCLE_OFFICIAL_SUPPORT` | 3 |
| **`EX_027`** | University of Lagos | Law (LL.B) | `RESEARCHER_PARAPHRASE_OF_OFFICIAL_SOURCE_TABLE` | `SAME_CYCLE_OFFICIAL_SUPPORT` | 3 |
| **`EX_031`** | University of Lagos | Accounting (B.Sc) | `RESEARCHER_PARAPHRASE_OF_OFFICIAL_SOURCE_TABLE` | `SAME_CYCLE_OFFICIAL_SUPPORT` | 3 |
| **`EX_036`** | JAMB National Benchmark | General University Directives | `CONFIRMED_OFFICIAL_PUBLICATION_EXCERPT` | `SAME_CYCLE_OFFICIAL_SUPPORT` | 2 |
| **`EX_041`** | University of Ibadan | Pharmacy | `RESEARCHER_PARAPHRASE_OF_OFFICIAL_SOURCE_TABLE` | `OFFICIAL_BUT_UNDATED_PROGRAMME_EVIDENCE` | 2 |
| **`EX_045`** | University of Ibadan | Nursing | `RESEARCHER_PARAPHRASE_OF_OFFICIAL_SOURCE_TABLE` | `OFFICIAL_BUT_UNDATED_PROGRAMME_EVIDENCE` | 1 |
| **`EX_050`** | University of Ibadan | Theatre Arts | `RESEARCHER_PARAPHRASE_OF_OFFICIAL_SOURCE_TABLE` | `OFFICIAL_BUT_UNDATED_PROGRAMME_EVIDENCE` | 1 |
| **Total** | **5 Institutions** | **11 Programmes** | **3 Confirmed Excerpts / 8 Paraphrases** | **8 Same-Cycle / 3 Undated** | **24** |

### 2.2 Preservation of Original Unmodified Text
For full transparency and historical auditability, each passage in the subset contains:
- `original_unmodified_passage_text`: The initial draft text containing historical wording and previous claims.
- `passage_text`: The clean, repaired evidence-supported excerpt stripped of all uncorroborated numerical claims.

### 2.3 Independent Expert Review Status
In adherence to the research non-fabrication rule:
- All 11 passages are explicitly recorded with:
  ```json
  "independent_expert_approval": "NOT_REVIEWED",
  "researcher_review_status": "RESEARCHER_SOURCE_CORROBORATED_PENDING_EXTERNAL_EXPERT_REVIEW"
  ```
- No simulated or assumed admissions officer sign-offs exist.

---

## 3. Corrected NLP Subset Evaluation Metrics

The subset evidence check was re-executed using the authoritative bipartite one-to-one rule matcher implemented in [`backend/app/nlp/rule_matcher.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/nlp/rule_matcher.py).

### 3.1 Strict vs. Partial Matching Specification
- **Strict Matching:** Enforces exact equality across rule type, criterion, operator, normalized numerical target value, compulsory subjects, elective alternatives, credit grade requirements, and sitting limits. Jaccard similarity is strictly forbidden for strict equality.
- **Partial Matching:** Reported as an independent diagnostic metric reflecting rule overlap and category identification.

### 3.2 Recomputed Empirical Results (Saved to `subset_evidence_check_results.json`)

| Evaluation Dimension | Value | Methodological Basis |
| :--- | :---: | :--- |
| **Total Passages Evaluated** | 11 | Complete source-supported subset |
| **Total Reference Rules** | 24 | Formally verified constraints in repaired excerpts |
| **Total Candidate Predicted Rules** | 22 | Rules extracted by production extraction pipeline |
| **Strict Exact Matches** | **14 / 24 (58.33%)** | Exact one-to-one bipartite match |
| **Strict Precision** | **0.6364** (14 / 22) | Fraction of predicted rules matching reference |
| **Strict Recall** | **0.5833** (14 / 24) | Fraction of reference rules successfully extracted |
| **Strict F1-Score** | **0.6087** | Harmonic mean of strict precision and recall |
| **Partial Matches** | **19 / 24 (79.17%)** | Diagnostic structural overlap matches |
| **Partial Precision** | **0.8636** (19 / 22) | Predicted rules capturing core constraint |
| **Partial Recall** | **0.7917** (19 / 24) | Reference rules identified by extractor |
| **Partial F1-Score** | **0.8261** | Harmonic mean of partial precision and recall |

### 3.3 Per-Passage Strict Match Summary
- **Perfect Match ($F_1 = 1.00$):**
  - `EX_010` (BUK Radiography): Ref=1, Pred=1, Strict=1 ($F_1 = 1.00$)
  - `EX_019` (FUT Minna Telecommunication Engineering): Ref=2, Pred=2, Strict=2 ($F_1 = 1.00$)
  - `EX_041` (UI Pharmacy): Ref=2, Pred=2, Strict=2 ($F_1 = 1.00$)
  - `EX_045` (UI Nursing): Ref=1, Pred=1, Strict=1 ($F_1 = 1.00$)
- **High Agreement ($F_1 = 0.67$):**
  - `EX_002` (UNILAG MBBS): Ref=3, Pred=3, Strict=2 ($F_1 = 0.67$)
  - `EX_007` (UNILAG Physiotherapy): Ref=3, Pred=3, Strict=2 ($F_1 = 0.67$)
  - `EX_036` (JAMB Benchmark): Ref=2, Pred=1, Strict=1 ($F_1 = 0.67$)
- **Moderate Agreement ($F_1 = 0.33$):**
  - `EX_021` (UNILAG Computer Science): Ref=3, Pred=3, Strict=1 ($F_1 = 0.33$) — Strict matcher penalised predicted rule where elective list formatting differed from reference elective schema.
  - `EX_027` (UNILAG Law): Ref=3, Pred=3, Strict=1 ($F_1 = 0.33$) — Broad "any three Arts/Social Science" clause extracted as partial subject set.
  - `EX_031` (UNILAG Accounting): Ref=3, Pred=3, Strict=1 ($F_1 = 0.33$) — Elective credit alternatives parsed with differing candidate grouping.
- **Extractor Miss ($F_1 = 0.00$):**
  - `EX_050` (UI Theatre Arts): Ref=1, Pred=0, Strict=0 ($F_1 = 0.00$) — Complex humanities prose failed pattern trigger.

---

## 4. Annotation Consistency and Automated Validation Results

All dataset integrity checks were executed and passed without errors:

1. **Character Offset and Entity Boundary Integrity:**
   - Script: [`scripts/research_evaluation/validate_source_corrected_corpus.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/scripts/research_evaluation/validate_source_corrected_corpus.py)
   - Results for `nlp_policy_corpus_v1_2_source_corrected.json`: **0 errors, 0 warnings** across 50 passages and 580 entities.
   - Results for `nlp_policy_corpus_v1_2_source_supported_subset.json`: **0 errors, 0 warnings** across 11 passages and 81 entities.
   - Confirmed that every entity `start_char:end_char` exactly slices the text to yield the annotated substring.
2. **Rule Matcher Regression Tests:**
   - Script: [`backend/tests/test_rule_matching.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/tests/test_rule_matching.py)
   - 12 comprehensive unit tests covering:
     - Strict rejection of Jaccard similarity $< 1.0$ for subjects.
     - Strict rejection of differing threshold values and relational operators.
     - Distinction between concessional passes (`CONCESSIONAL_PASS`, D7/E8) and compulsory credit passes (`OLEVEL_COMPULSORY`).
     - Exact elective group matching (`elective_subjects` and `min_electives`).
     - Rejection of ordinary electives confused with administrative waivers.
     - One-to-one bipartite matching preventing duplicate prediction exploitation.
   - Result: **12 / 12 passed in 0.02s**.
3. **Reasoning Engine Regression Suite:**
   - Result: **81 / 81 backend tests passed** across predicates, recommendation engine, graph traversal, and API endpoints.

---

## 5. Remaining Unsupported and Undated Evidence

A transparent accounting of uncorroborated evidence is documented in accordance with dissertation standards:

1. **Institution-Level Discrepancies:**
   - **Obafemi Awolowo University (OAU, `EX_003`, `EX_020`, `EX_028`, `EX_042`):** Primary documentation available to researchers is the 2023 Requirements Brochure. While core subject combinations are historically stable, raw departmental cut-offs cannot be formally cited as 2025/2026 regulations without contemporary gazettes.
   - **Ahmadu Bello University (ABU, `EX_004`, `EX_011`, `EX_015`, `EX_025`, `EX_029`, `EX_034`, `EX_038`, `EX_043`, `EX_049`):** The available 2025/2026 Student Handbook contains general institutional regulations but omits programme-specific raw UTME cut-off tables.
   - **University of Benin (UNIBEN, `EX_009`, `EX_035`):** Official departmental pages timed out during automated Playwright crawl audits.
   - **Covenant University (`EX_017`, `EX_023`, `EX_033`, `EX_048`):** Online documentation lacks confirmed 2025/2026 cycle timestamps.
2. **General Policy Limitations:**
   - Raw scores exceeding 200 in federal university clinical programmes (MBBS, Dentistry, Pharmacy) reflect composite post-UTME screening merit aggregates ($[0, 100]$ points) rather than raw JAMB scores ($[0, 400]$).

---

## 6. Preservation of Historical Experimental Outputs

In strict compliance with dissertation reproducibility and research integrity requirements:
- **Historical Datasets Unmodified:**
  - `data/gold_standard/nlp_policy_corpus_50_passages.json` (SHA256 preserved).
  - `data/gold_standard/nlp_policy_corpus_v1_1_working.json` (SHA256 preserved).
- **Previous Experimental Output Logs Unmodified:**
  - `data/experiments/exp01_nlp_extraction/` exploratory results, DistilBERT model weights (`models/distilbert_ner_research/`), and evaluation metrics remain completely intact.
- **Role of the 50-Passage Dataset in Chapter Four:**
  - The 50-passage evaluation is presented explicitly as an **exploratory pilot evaluation** demonstrating the feasibility of neural NER and rule extraction under noisy, real-world admission policy prose.
  - The repaired 11-passage subset serves as the **rigorous evidence-checking standard** demonstrating verifiable extraction against primary regulatory documents.
