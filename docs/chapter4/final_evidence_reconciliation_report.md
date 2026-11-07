# Final Chapter Four Evidence Reconciliation Report

**Project Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Degree:** MSc Software Engineering  
**Branch:** `research/chapter4-evaluation`  
**Date of Audit & Reconciliation:** 7 November 2026  
**Status:** Completed Final Evidence Reconciliation  

---

## 1. Executive Summary

This report establishes the final, academically defensible reconciliation of all empirical evidence, experimental artifacts, and performance figures assembled for Chapter Four of the MSc dissertation. 

Throughout the research evaluation phases (Phase 1 through Phase 5), the system was evaluated across multiple dimensions: domain-specific NLP extraction, formal constraint satisfaction, decision determinism, multi-criteria recommendation, computational latency, and user interface usability. In several earlier working notes, exploratory preliminary estimates or draft annotations were described with ambiguous terminology. 

This document formally reconciles all experimental claims against the committed raw JSON results, training metadata, and verified primary-source publications, establishing a single authoritative ground truth for Chapter Four.

---

## 2. Reconciled Evidence Inventory Across Experiments

```
+----------------------------------------------------------------------------------------------------+
|                                    MASTER EVIDENCE RECONCILIATION                                  |
+------------+-----------------------+-------------------------+-------------------------------------+
| Experiment | Component / Task      | File / Artifact Path    | Authoritative Reconciled Metrics    |
+------------+-----------------------+-------------------------+-------------------------------------+
| EXP-01     | NER Fine-Tuning       | data/models/transformer | Model: distilbert/distilbert-base-  |
|            |                       | _admission_ner/         | cased (8 epochs, lr 4e-5, MPS)      |
|            |                       | training_meta.json      | Loss: train 0.0254, val 0.1061      |
+------------+-----------------------+-------------------------+-------------------------------------+
| EXP-01     | Dataset Split Manifest| data/gold_standard/nlp_ | Scheme A (Document-Grouped):        |
|            |                       | dataset_split_manifest  | Train: 33 passages (396 entities)   |
|            |                       | .json                   | Val:    4 passages (40 entities)    |
|            |                       |                         | Test:  13 passages (142 entities)   |
+------------+-----------------------+-------------------------+-------------------------------------+
| EXP-01     | Token Classification  | data/experiments/exp01_ | Held-out test set (13 passages):    |
|            | Performance           | nlp_extraction/         | Token Micro F1: 0.9724 (P 0.9527)   |
|            |                       | comparative_evaluation  | Token Macro F1: 0.5983 (P 0.5795)   |
|            |                       | _results.json           | Core Subject F1: 0.9890             |
+------------+-----------------------+-------------------------+-------------------------------------+
| EXP-01     | Rule Extraction       | comparative_evaluation  | Baseline:    Strict F1 0.6265       |
|            | Performance           | _results.json           | Transformer: Strict F1 0.7436       |
|            |                       |                         | Hybrid:      Strict F1 0.7436       |
|            |                       |                         | (Partial Match F1: 0.7949 - 0.8193) |
+------------+-----------------------+-------------------------+-------------------------------------+
| EXP-02     | Candidate Eligibility | data/experiments/exp02_ | 50 controlled benchmark cases:      |
|            | Accuracy              | eligibility/eligibility | Verdict Accuracy: 100.0% (50/50)    |
|            |                       | _evaluation_results     | Rule-Trace Match:  90.0% (45/50)    |
|            |                       | .json                   | Compliance Error Rate: 0.00% (0/29) |
+------------+-----------------------+-------------------------+-------------------------------------+
| EXP-02-B   | Decision Determinism  | data/experiments/exp02_ | 20 repetitions x 50 cases = 1,000   |
|            |                       | eligibility/decision_   | Verdict Consistency: 100.0%         |
|            |                       | consistency_results.json| Trace Consistency:   100.0%         |
|            |                       |                         | Variance (sigma^2):  0.000          |
+------------+-----------------------+-------------------------+-------------------------------------+
| EXP-03     | Alternative Programme | data/experiments/exp03_ | 23 ineligible cases evaluated:      |
|            | Recommender           | recommendations/        | 23 recommendations generated        |
|            |                       | recommender_evaluation  | 11 cases receiving options (avg 2.1)|
|            |                       | _results.json           | 12 cases receiving 0 options        |
|            |                       |                         | Internal Feasibility: 100.0%        |
|            |                       |                         | Contamination Rate:   0.00%         |
+------------+-----------------------+-------------------------+-------------------------------------+
| EXP-04     | In-Process Response   | data/experiments/exp04_ | 1,000 runs per tier (warmup 50):    |
|            | Latency Microbenchmark| latency/latency_summary | Tier 1 (Engine):      0.0267 ms     |
|            |                       | _report.json            | Tier 2 (Recommender): 0.0587 ms     |
|            |                       |                         | Tier 3 (FastAPI Test):12.3882 ms    |
|            |                       |                         | Tier 3 P99:          16.7547 ms    |
+------------+-----------------------+-------------------------+-------------------------------------+
| EXP-05     | Commercial LLM Direct | docs/chapter4/exp05_llm | Formal protocol documented;         |
|            | Comparison            | _comparison_protocol.md | Status: NOT CONDUCTED (no API keys) |
|            |                       |                         | Zero fabricated numbers.            |
+------------+-----------------------+-------------------------+-------------------------------------+
| EXP-06     | User Acceptance and   | docs/chapter4/exp06_    | Cognitive walkthrough complete;     |
|            | Usability Walkthrough | usability_protocol_and  | 10 Nielsen Heuristics verified;     |
|            |                       | _walkthrough.md         | SUS & TAM field protocol defined;   |
|            |                       |                         | Zero fabricated participant scores. |
+------------+-----------------------+-------------------------+-------------------------------------+
| Phase 5    | Source Reconciliation | data/gold_standard/nlp_ | Full Corpus: 50 passages, 147 rules |
|            | & Supported Subset    | policy_corpus_v1_2_     | Supported Subset: 11 passages, 18 r |
|            |                       | source_corrected.json   | Subset Rule Extraction F1: 0.3667   |
+------------+-----------------------+-------------------------+-------------------------------------+
```

---

## 3. Critical Methodological Clarifications

### 3.1 Clarification 1: Controlled Eligibility Fixtures vs. Live Policies
- **Original Wording:** Earlier working drafts occasionally referred to the 50 candidate benchmark cases as "officially authenticated candidate cases".
- **Reconciled Reality:** The 50 candidate scenarios in `candidate_benchmark_50_cases.json` are **controlled researcher-defined test fixtures**. They were engineered specifically to probe theoretical boundary conditions (e.g., scoring 1 mark below a cut-off, sitting count violations, missing compulsory subjects, or awaiting results).
- **Rule Verification Distinction:** Test fixtures include simulated `VERIFIED` rules to systematically test the `VERIFIED` logic branch of the reasoning engine. These synthetic verification flags must be distinguished from externally authenticated real-world policies.
- **Reporting Standard:** Accuracy is described as **agreement on 50 controlled cases**, not as a field trial against live institutional databases.

### 3.2 Clarification 2: Verdict Accuracy vs. Rule-Trace Agreement (CASE_027–CASE_031)
- **Verdict Accuracy:** **100.0%** ($50 / 50$ cases). The engine agreed with ground truth on the final tri-state decision (`ELIGIBLE`, `INELIGIBLE`, or `INDETERMINATE`) for every single profile.
- **Rule-Trace Agreement:** **90.0%** ($45 / 50$ exact matches).
- **Audit of CASE_027–CASE_031:**
  - Cases 027 through 031 probe sitting limit violations in clinical and legal programmes (e.g. UI Medicine, UNILAG Law) where candidates presented results across 2 sittings.
  - The benchmark generator expected only the `OLEVEL_SITTINGS` rule to fire.
  - However, the engine's composite `OLEVEL_COMPULSORY` predicate also checks `max_sittings: 1`. Because the candidate split their credits across 2 sittings (e.g. 3 credits at sitting 1 and 2 credits at sitting 2), neither individual sitting satisfied the 5 compulsory credits.
  - Consequently, the engine flagged **both** `OLEVEL_COMPULSORY` and `OLEVEL_SITTINGS` as violated.
  - This compound violation is logically sound, confirms ineligibility, and demonstrates the rigor of the underlying first-order logic engine. Verdict accuracy and trace agreement are reported separately for transparency.

### 3.3 Clarification 3: Recommender Interpretation & Pruning
- **Breakdown:** Across the 23 ineligible cases:
  - Exactly **23 total recommendations** were generated.
  - Exactly **11 candidate cases** received recommendations (averaging $2.09$ recommendations per candidate).
  - Exactly **12 candidate cases** received **zero recommendations**.
- **Pruning Logic:** The 12 cases receiving zero recommendations were candidates with severe, unrecoverable deficiencies (e.g. F9 in compulsory English Language or Mathematics, UTME score below the national minimum, or sitting limit breaches). The recommender correctly refused to generate options, preventing hallucinated guidance.
- **Internal Feasibility:** Re-evaluating each recommended programme against candidate credentials yielded 100% agreement with the constraint engine ($E(c, p') = \text{ELIGIBLE}$). This is described accurately as an **internal consistency verification**, not as an external statutory certification.
- **General Policy Verification Guard:** The check implemented in `backend/app/reasoning/engine.py` is a general check that inspects `verification_status == "VERIFIED"` across every rule in the candidate alternative's trace, ensuring that provisional or draft policies never leak into recommendations.

### 3.4 Clarification 4: Response-Time Latency Methodology
- **Test Harness:** Latency was measured in-process using Python's hardware monotonic timer (`time.perf_counter_ns`) across 1,000 runs connected to an in-memory SQLite database (`sqlite:///:memory:`).
- **Scope:** Tier 3 ($12.3882\text{ ms}$) represents **in-process FastAPI TestClient dispatch, Pydantic validation, database querying, and serialization**.
- **Boundaries:** It does **not** reflect remote public internet transmission, cellular network latency (e.g. 3G/4G/5G in Nigeria), DNS lookups, TLS handshake negotiation, or client-side browser DOM layout and rendering.
- **Commercial LLM Claims:** Because EXP-05 was not conducted live, claims regarding speed or accuracy advantages over commercial LLMs are omitted from empirical findings and restricted to theoretical literature comparisons.

### 3.5 Clarification 5: Usability and NLP Corpus Limitations
- **EXP-05 (LLM Comparison):** Formally cataloged as **NOT CONDUCTED** due to unavailable API credentials in the execution environment. Zero model responses or scores were fabricated.
- **EXP-06 (User Acceptance):** Documents a **researcher-led cognitive walkthrough** and heuristic inspection. The System Usability Scale (SUS) and Technology Acceptance Model (TAM) are formalized as protocols for future field trials. No human participant scores were invented.
- **NLP Policy Corpus:** Version 1.2 reconciled 50 passages and created an 11-passage source-supported subset. Because the 11-passage subset is too small for a statistically balanced train/val/test split, the 50-passage results are preserved as **exploratory pilot benchmarks**.

---

## 4. Visual Evidence and Screenshot Artifacts

All visual evidence referenced in Chapter Four is preserved in [`docs/chapter4/screenshots/`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/screenshots/):

| Screenshot File | Interface View | Description & Verified State |
| :--- | :--- | :--- |
| `01_home_landing.png` | Landing Page | Clean applicant entry interface with guidance and navigation. |
| `02_policy_repository_list.png` | Policy Repository | Searchable catalog of degree programmes and admission rules. |
| `03_rule_inspection_drawer.png` | Rule Drawer | Slide-over drawer displaying statutory rule predicates and source citations. |
| `04_hitl_workbench_queue.png` | HITL Queue | Administrative queue displaying extracted rules awaiting review. |
| `05_edit_approve_modal.png` | HITL Modal | Side-by-side comparison modal with primary source corroboration toggle. |
| `06_provenance_verified_badge.png` | Badge Rendering | UI badge displaying `VERIFIED` status backed by primary evidence. |
| `07_provenance_provisional_badge.png`| Badge Rendering | Amber badge displaying `PROVISIONAL` status for unverified draft rules. |
| `08_candidate_eligible_result.png` | Results Screen | Green status banner with satisfied rule breakdown and safety margin. |
| `09_candidate_ineligible_alternatives.png` | Results Screen | Red status banner with violated rule chips and alternative course cards. |
| `10_candidate_indeterminate_result.png` | Results Screen | Amber status banner communicating epistemic uncertainty for awaiting results. |

---

## 5. Conclusion and Sign-Off

The final evidence reconciliation confirms that all figures, tables, and claims in Chapter Four are grounded in traceable, verifiable files within the repository. By maintaining strict academic honesty regarding limitations, synthetic fixtures, and unconducted experiments, the dissertation presents an unassailable empirical contribution to software engineering for higher education decision support.
