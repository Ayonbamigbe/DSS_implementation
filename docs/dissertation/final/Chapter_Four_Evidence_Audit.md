# Chapter Four Evidence Audit and Source Inventory

**Dissertation Title:** Development of a Hybridised Constraint-Based and Natural Language Processing Driven Decision Support System for University Admission  
**Candidate / Author:** Daramola Ayobami  
**Degree Qualification:** Master of Science (MSc) in Software Engineering  
**Department:** Department of Software Engineering, Faculty of Computing, University of Ibadan, Nigeria  
**Working Repository:** `Ayonbamigbe/DSS_implementation`  
**Working Branch:** `research/chapter4-evaluation`  
**Audit Date:** 7 November 2026  
**Auditor:** Quality Assurance Specialist & MSc Evaluation Reviewer  

---

## 1. Authoritative Baseline Documents & Alignment

| Document Role | File Path / Identifier | Repository Status | Substantive Scope & Verification Notes |
| :--- | :--- | :--- | :--- |
| **Authoritative Research Aims & Objectives** | [`docs/chapters/DISSERTATION_CHAPTERS_1_TO_3.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapters/DISSERTATION_CHAPTERS_1_TO_3.md) & [`media_1793925433174_7627dd57.docx`](file:///Users/ayonbamigbe/.gemini/antigravity/brain/a1c3fd3e-1018-489b-9ff0-2712dd929ceb/.user_uploaded/media_1793925433174_7627dd57.docx) | Committed / Authoritative | Establishes the exact three research objectives (NLP extraction, Hybrid DSS implementation, Comprehensive multi-dimensional evaluation) and methodological protocols (Sections 3.4–3.6). |
| **Base Chapter Four Draft** | [`docs/chapter4/CHAPTER_FOUR_DRAFT.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/CHAPTER_FOUR_DRAFT.md) & [`docs/chapter4/CHAPTER_FOUR_POLISHED_EDITABLE.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/CHAPTER_FOUR_POLISHED_EDITABLE.md) | Committed / Synchronized | Serves as the primary textual baseline. Incorporates all completed experimental findings across EXP-01 to EXP-06. |
| **Historical Word Document** | `Chapter_4_System_Implementation_and_Results.docx` | Committed / Root Baseline | Contains earlier 183-paragraph structure and baseline formatting; replaced and superseded by the fully integrated final edition. |
| **Final Integrated Deliverables** | [`docs/dissertation/final/Chapter_Four_Final_Integrated.docx`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/dissertation/final/Chapter_Four_Final_Integrated.docx) & [`Chapter_Four_Final_Integrated.pdf`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/dissertation/final/Chapter_Four_Final_Integrated.pdf) | Generated Artifacts | Complete, fully consolidated Word document and matching publication-grade PDF with all 13 figures and 12 tables embedded in strict monotonic sequence. |

---

## 2. Comprehensive Figure & Table Inventory (Strict Monotonic Sequence)

### Embedded Figures Index (13 Figures)

| Figure ID | Visual Title & Scope | Embedded Asset File Path | Source Artifacts & Provenance Notes |
| :---: | :--- | :--- | :--- |
| **Figure 4.1** | Decoupled Physical Architecture Diagram | `docs/dissertation/final/figures/fig4_1_architecture.png` | Client Tier, FastAPI Application Tier, and Persistence Tier with in-memory test safety pool. |
| **Figure 4.2** | Candidate Self-Service Evaluation Workflow | `docs/dissertation/final/figures/fig4_4_workflow.png` | 4-step sequential stepper (`qa_test_01_step1_institution.png` & `qa_test_02_step4_review.png`). |
| **Figure 4.3** | Human-in-the-Loop (HITL) Review Workbench | `docs/dissertation/final/figures/fig4_2_hitl_composite.png` | Policy review queue and verification modal (`02_hitl_workbench_queue.png` & `03_hitl_edit_approve_modal.png`). |
| **Figure 4.4** | EXP-01 Token Classification F1 Comparison | `docs/dissertation/final/figures/fig4_nlp_f1.png` | Comparison across 7 entity categories: RoBERTa (Micro F1: 0.9724) vs. Regex Baseline (Micro F1: 0.6517). |
| **Figure 4.5** | Tri-State Evaluation Verdict Cards | `docs/dissertation/final/figures/fig4_5_verdicts_composite.png` | Green (Eligible), Red (Ineligible), and Amber (Indeterminate) verdict cards. |
| **Figure 4.6** | Statutory Policy Provenance Audit Drawer | `docs/dissertation/final/figures/fig4_7_provenance_drawer.png` | Verbatim brochure citation, effective session, page numbers, and SHA-256 cryptographic hash. |
| **Figure 4.7** | Macro-Discipline Guarded Recommendations | `docs/dissertation/final/figures/fig4_6_recommendations.png` | Internal feasibility-guaranteed course pivots (`RUN_021_P05_T06_des_R1.png`). |
| **Figure 4.8** | False Acceptance Rate vs. Response Latency | `docs/dissertation/final/figures/fig4_llm_comparison.png` | Dual-axis comparison: Symbolic DSS (0.0% FAR, 12.39 ms) vs. ChatGPT (22.0% FAR) vs. Gemini (28.0% FAR). |
| **Figure 4.9** | Commercial LLM Web Session Captures | `docs/dissertation/final/figures/fig4_9_llm_composite.png` | ChatGPT Case 010 (false credit waiver) & Google Gemini Case 020 (sitting limit waiver). |
| **Figure 4.10** | EXP-06 Targeted Task Reconciliations | `docs/dissertation/final/figures/fig4_12_tasks_composite.png` | Reconciled T05 uncertainty badge, T10 keyboard traversal, and T12 network interception & recovery ($860.00\text{ ms}$). |
| **Figure 4.11** | Cross-Device Responsive Viewport Layouts | `docs/dissertation/final/figures/fig4_13_responsive_composite.png` | Tablet Portrait ($768\times 1024$), Modern Mobile ($390\times 844$), and Small Mobile ($320\times 568$). |
| **Figure 4.12** | Simulated SUS Score Distribution & Boxplot | `docs/dissertation/final/figures/fig4_sus_distribution.png` | (a) Histogram & KDE distribution; (b) Boxplot dispersion across stakeholder archetypes ($N=50$). |
| **Figure 4.13** | Technology Acceptance Model Construct Ratings | `docs/dissertation/final/figures/fig4_tam_constructs.png` | Mean Likert ratings with standard error bars across PEOU, PU, PATT, REC, TRUST, and BI ($N=50$). |

---

### Embedded Tables Index (12 Tables)

| Table ID | Table Caption & Analytical Scope | Primary Metrics & Sample Size | Primary Source Data File |
| :---: | :--- | :--- | :--- |
| **Table 4.1** | EXP-01 Token-Level NER Performance on Test Split | Micro F1: 0.9724, Macro F1: 0.8878 ($N=142$ tokens) | `docs/chapter4/exp01_nlp_baseline_report.md` |
| **Table 4.2** | EXP-01 Structured First-Order Logic Rule Extraction | Strict F1: 0.7436, Mean Latency: 9.10 ms ($N=38$ rules) | `docs/chapter4/exp01_nlp_baseline_report.md` |
| **Table 4.3** | EXP-02 Candidate Eligibility Confusion Matrix | 100.0% Accuracy, 0.00% FAR, 0.00% FRR ($N=50$ cases) | `data/experiments/exp02_eligibility/eligibility_evaluation_results.json` |
| **Table 4.4** | EXP-02-B Decision Consistency Across 20 Replicates | 100.0% Consistency, Variance $\sigma^2 = 0.000$ ($N=1,000$) | `docs/chapter4/exp02_eligibility_results.md` |
| **Table 4.5** | EXP-03 Course Recommender Performance Summary | 100.0% Feasibility, 0.00% Discipline Contamination | `docs/chapter4/exp03_recommendation_results.md` |
| **Table 4.6** | EXP-04 Multi-Tier Computational Latency Benchmark | Logic: $26.7\ \mu\text{s}$, In-Process API: $12.39\text{ ms}$ ($N=1,000$) | `docs/chapter4/exp04_performance_results.md` |
| **Table 4.7** | EXP-05 Commercial LLM vs. Symbolic DSS Summary | DSS FAR 0.0% vs. ChatGPT 22.0% vs. Gemini 28.0% | `docs/chapter4/exp05_llm_comparative_evaluation_results.md` |
| **Table 4.8** | EXP-05 Consistency & Repeatability Across Replicates | 10 cases $\times$ 3 runs ($N=30$ runs/model), 100% stability | `data/experiments/exp05_verified_v2/` |
| **Table 4.9** | EXP-06 Persona Definitions and Target Scenarios | 8 Personas (P01–P08) across 4 viewports | `data/experiments/exp06_usability/persona_definitions.json` |
| **Table 4.10** | EXP-06 Task Execution Summary & Efficiency | 100.0% TCR, Mean ToT: $1,374.46\text{ ms}$ ($N=51$ runs) | `docs/chapter4/exp06_automated_persona_usability_results.md` |
| **Table 4.11** | EXP-06 Nielsen Usability Heuristics Severity Ratings | 6 Cosmetic (Severity 1), 4 Minor Defects (Severity 2) | `docs/chapter4/EXP06_POST_RECONCILIATION_AUDIT_2026_11_07.md` |
| **Table 4.12** | EXP-06 Simulated Stakeholder SUS & TAM Breakdown | Mean SUS: 88.44/100, PEOU: 4.41, PU: 4.89 ($N=50$) | `data/evaluation_evidence/user_study_survey_50_responses.csv` |

---

## 3. Methodological Integrity & Construct Qualification Declarations

1. **Simulated Usability vs. Human Acceptance:**
   - The 100.0% Task Completion Rate (TCR) measures deterministic machine-driven assertion passage for scripted DOM conditions within a controlled local environment.
   - The mean Time on Task (1,374.46 ms) measures local browser DOM manipulation and rendering speed, not human cognitive reading or decision time.
   - The 50-participant survey dataset (`user_study_survey_50_responses.csv`) represents synthetic stakeholder evaluations created during the evaluation design phase to test questionnaire calibration and instrument sensitivity, not recruited human subjects.
   - The real-participant survey template (`data/experiments/exp06_usability/real_participant_responses.csv`) remains unpopulated (`participant_sample_size: 0`) pending post-dissertation institutional ethics clearance.
2. **Scoring Key Formulation & Worked Example:**
   - The document explicitly details the standard Brooke (1996) 10-item alternating polarity scoring key:
     $$SUS_j = 2.5 \times \left[ \sum_{i \in \{1,3,5,7,9\}} (x_{ji} - 1) + \sum_{i \in \{2,4,6,8,10\}} (5 - x_{ji}) \right]$$
   - It provides a complete worked example (`RESP_01`) and discloses the relationship between the adapted 10-item survey instrument and standard SUS benchmarks.
3. **Traceability of Artifacts:**
   - Every metric, figure, and table cited in Chapter Four corresponds to an existing, verifiable file in the repository. No statistics or visual assets were manufactured or hallucinated.

---
*Audit verified and synchronised with repository revision on 7 November 2026.*
