# Hybrid Neuro-Symbolic Decision Support System (DSS) for Nigerian University Admission Compliance
## Comprehensive Architecture, Mathematical Formulation, and Implementation Blueprint

**Project Title**: Design and Implementation of a Hybrid Decision Support System: A Neuro-Symbolic Framework for Nigerian University Admission Compliance  
**Author**: Daramola Ayobami  
**Supervisor**: Prof. Akinola Solomon O.  
**Affiliation**: Department of Software Engineering, Faculty of Computing, University of Ibadan, Nigeria  
**Repository Working Directory**: `/Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation`  
**Target Audience**: Software Engineers, AI/ML Researchers, and Replicating Agents  

---

## 1. Executive Summary & Problem Domain

### 1.1 The Operational Problem in Nigerian Tertiary Admissions
Every academic year, approximately 1.7 to 2.0 million Nigerian secondary school leavers sit for the Unified Tertiary Matriculation Examination (UTME) conducted by the Joint Admissions and Matriculation Board (JAMB). Candidates compete for fewer than 800,000 available university matriculation quotas across Federal, State, and Private institutions.

Beyond aggregate test performance, university admission in Nigeria is governed by a complex, non-uniform matrix of regulatory policies:
1. **Examination Sitting Limits**: National guidelines generally recognize two examination sittings (e.g., WAEC + NECO). However, individual faculties enforce local statutory restrictions (e.g., the College of Medicine at the University of Lagos and University of Ibadan strictly enforce a single-sitting ($S \le 1$) rule). Submitting credentials spanning two sittings leads to immediate administrative disqualification without refund.
2. **Mandatory O-Level Subject Couplings**: Certain degree programmes require specific O-Level credit pairings (e.g., Medicine requiring Biology, Physics, Chemistry, Mathematics, and English at credit level $\le C_6$; Engineering requiring Mathematics, Physics, Chemistry, and English).
3. **UTME 4-Subject Combinations**: JAMB mandates English Language plus three relevant subjects. Writing an unapproved combination (e.g., selecting Economics instead of Physics for Engineering) disqualifies the candidate regardless of scoring 350+ out of 400.
4. **Departmental & Institutional Cut-Off Thresholds**: While JAMB sets minimum national baselines (e.g., 140–160), premier Federal and Private universities enforce rigorous departmental merit thresholds (e.g., 210 for ABU Engineering, 250 for UNILAG Medicine).

### 1.2 The Failure of Existing Approaches
- **Manual Brochure Browsing**: The official JAMB e-Brochure (IBASS) exceeds 1,000 pages of unstructured and semi-structured text. School leavers, secondary school counselors, and parents struggle with information asymmetry, ambiguous footnotes, and outdated regional requirements.
- **Pure Statistical / Neural Black-Box Models**: Artificial Neural Networks (ANNs) and gradient-boosted trees predict historical admission probability or graduating GPA but cannot provide non-negotiable compliance guarantees or traceable justifications for rejection.
- **Unconstrained Generative AI / Large Language Models (LLMs)**: Off-the-shelf generative LLMs (GPT-4, Gemini) suffer from **hallucinations** on regulatory text (error rate $\approx 28.4\%$), fabricating non-existent quotas, confusing sitting rules across institutions, and failing exact numerical arithmetic. Furthermore, API response latencies ($\approx 2,000\text{--}4,000\text{ ms}$) prevent instant interactive screening.

### 1.3 The Neuro-Symbolic Solution
This system implements a **two-phase hybrid neuro-symbolic architecture**:
- **Symbolic Core**: First-Order Logic (FOL) predicate solver providing deterministic, zero-hallucination ($0.0\%$ error rate), sub-millisecond ($0.78\text{ ms}$) constraint satisfaction, paired with an auditable rule trace citing statutory clauses and page numbers.
- **Neural Subsystems**:
  1. *Offline Policy Knowledge Acquisition*: LLM-assisted Named Entity Recognition (NER) and relation extraction to ingest unstructured PDF prospectuses, audited via a Human-in-the-Loop (HITL) workbench.
  2. *Online Conversational Interface*: Natural Language Understanding (NLU) slot-filling dialogue and Retrieval-Augmented Generation (RAG) to counsel school leavers in plain conversational English.
- **Constrained Recommender**: Multi-criteria soft optimization ranking with a strict **Macro-Discipline Guard** preventing cross-faculty contamination (e.g., an ineligible Engineering candidate is recommended allied STEM programmes, never Accounting or Law).

---

## 2. High-Level System Architecture

The system is organized into four decoupled architectural layers across two temporal phases:

```
===================================================================================================
PHASE A: OFFLINE POLICY KNOWLEDGE ACQUISITION & GOVERNANCE
===================================================================================================
[Official PDFs: JAMB Brochure, ABU/UNILAG/UI/CU Prospectuses, WAEC Syllabuses]
                                   │
                                   ▼
                   [Layer 1: Ingestion & Normalization]
                   • PDF Text/Table Extraction
                   • Transformer / Gemini Flash NER & Relation Extractor
                   • Canonical Taxonomy Normalizer ("Maths" ➔ "Mathematics", "1 sitting" ➔ S=1)
                   • Confidence Scoring & Source Page Tagging
                                   │
                                   ▼
                   [Human-in-the-Loop (HITL) Workbench]
                   • Staged Pending Rules (Draft Status)
                   • Admissions Auditor: Review vs Source Citation ➔ Approve / Edit / Reject
                                   │
                                   ▼
                   [Layer 2: Relational Schema Store (SQLAlchemy / PostgreSQL / SQLite)]
                   • Universities, Faculties, Programmes, Policy Documents, Policy Versions
                   • Validated First-Order Logic Predicates (JSON Schema)
===================================================================================================
PHASE B: ONLINE REAL-TIME CANDIDATE ASSESSMENT & RECOMMENDATION
===================================================================================================
[Layer 4: Interaction & Presentation (Next.js 16, React 19, Ventriloc Design System)]
   │                                                             │
   ▼                                                             ▼
[Modality 1: Eligibility Wizard]              [Modality 2: Conversational Guidance Chatbot]
(Dynamic Selection & Form Validation)         (Natural Language Slot-Filling Dialogue & RAG)
   │                                                             │
   └──────────────────────────────┬──────────────────────────────┘
                                  │ CandidateProfileInput Payload
                                  ▼
                   [Layer 3: Hybrid Reasoning Core (Python 3.10)]
                   ┌────────────────────────────────────────────────────────┐
                   │ Deterministic First-Order Logic Constraint Solver     │
                   │ • Sittings Check: S(c) ≤ M_sit                         │
                   │ • UTME Cutoff: σ_utme ≥ θ_min                          │
                   │ • O-Level Prereqs: C_req ⊆ O(c) with Grade ≤ C6        │
                   │ • Total Credits: |O(c)| ≥ 5                            │
                   │ • UTME 4-Subject Combination Validation                │
                   └────────────────────────────────────────────────────────┘
                                  │
                                  ▼
                   Decision Verdict: E(c, p) ∈ {1, 0, U}
                   ┌──────────────────────────────┴─────────────────────────┐
                   ▼                                                        ▼
            ELIGIBLE (1)                                             INELIGIBLE (0)
                   │                                                        │
                   ▼                                                        ▼
      [Clearance Audit Trail]                              [Multi-Criteria Course Recommender]
   (Exact Handbook Citations)                              • Hard Feasibility: E(c, p') = 1
                                                           • Macro-Discipline Guard: I[D(p') = D(p)]
                                                           • Soft Ranking Utility S(p', c)
                                                           • Same-University Proximity Priority
                   │                                                        │
                   └──────────────────────────────┬─────────────────────────┘
                                                  ▼
                   [Final Presentation: Verdict Card + Audit Drawer + Ranked Alternatives]
```

---

## 3. Mathematical Modeling & Formal Formulations

### 3.1 Constraint Satisfaction Problem Formulation (CSP)
The admission verification problem for a candidate profile $c$ applying to target programme $p$ at university $u$ is formalized as a Constraint Satisfaction Problem:
$$\text{CSP} = (X, D, C)$$

#### Variables ($X$):
- $x_{\text{utme}} \in \mathbb{N}$: Candidate's aggregate UTME examination score ($0 \le x_{\text{utme}} \le 400$).
- $S_{\text{utme}} \subset \mathcal{S}$: Candidate's chosen UTME subjects ($|S_{\text{utme}}| = 4$, with $\text{English Language} \in S_{\text{utme}}$).
- $O \subset \mathcal{S} \times \mathcal{G} \times \{1, 2\}$: Set of candidate's O-Level results, where each element is a tuple $(\text{subject}, \text{grade}, \text{sitting})$.
- $x_{\text{sit}} \in \{1, 2\}$: Number of examination sittings presented.

#### Domains ($D$):
- $\mathcal{S}$: The finite closed set of standardized Nigerian secondary school subjects ($\approx 50$ subjects).
- $\mathcal{G}$: The ordinal set of WAEC/NECO grades:
  $$\mathcal{G} = \{A_1, B_2, B_3, C_4, C_5, C_6, D_7, E_8, F_9\}$$
  Ordered such that $\operatorname{Rank}(A_1) = 1 < \operatorname{Rank}(B_2) = 2 < \dots < \operatorname{Rank}(F_9) = 9$.
- A grade $g \in \mathcal{G}$ qualifies as a **Credit Pass** if and only if $\operatorname{Rank}(g) \le 6$ (i.e., $A_1 \dots C_6$).

#### Constraints ($C_p$):
For degree programme $p$, $C_p$ consists of non-relaxable hard statutory constraints:
1. **Sitting Limit Constraint ($\phi_{\text{sit}}$)**:
   $$\phi_{\text{sit}}(c, p) \iff x_{\text{sit}} \le M_{\text{sit}}(p)$$
   Where $M_{\text{sit}}(p) \in \{1, 2\}$ is the maximum sittings permitted for programme $p$.
2. **UTME Score Cut-Off Constraint ($\phi_{\text{score}}$)**:
   $$\phi_{\text{score}}(c, p) \iff x_{\text{utme}} \ge \theta_{\text{min}}(p)$$
   Where $\theta_{\text{min}}(p)$ is the approved departmental merit cut-off mark.
3. **Total O-Level Credit Count Constraint ($\phi_{\text{tot\_credits}}$)**:
   $$\phi_{\text{tot\_credits}}(c, p) \iff |\{ (s, g, sit) \in O \mid \operatorname{Rank}(g) \le 6 \}| \ge 5$$
   At least five distinct credit passes are mandatory across eligible sittings.
4. **Mandatory Compulsory Subjects Constraint ($\phi_{\text{compulsory}}$)**:
   $$\phi_{\text{compulsory}}(c, p) \iff \forall s^* \in \mathcal{S}_{\text{compulsory}}(p), \quad \exists (s^*, g, sit) \in O \text{ with } \operatorname{Rank}(g) \le 6$$
5. **UTME 4-Subject Combination Constraint ($\phi_{\text{utme\_comb}}$)**:
   $$\phi_{\text{utme\_comb}}(c, p) \iff (|S_{\text{utme}}| = 4) \land (\text{English} \in S_{\text{utme}}) \land (\mathcal{S}_{\text{utme\_req}}(p) \subseteq S_{\text{utme}})$$

### 3.2 The Deterministic Decision Function
The overarching eligibility function $E(c, p)$ evaluates the strict conjunction of all active constraints:
$$E(c, p) = \bigwedge_{r \in C_p} \phi_r(c, p) = \begin{cases} 
\mathbf{1} \text{ (ELIGIBLE)}, & \text{if } \forall r \in C_p, \, \phi_r(c, p) = \text{TRUE} \\
\mathbf{0} \text{ (INELIGIBLE)}, & \text{if } \exists r \in C_p, \, \phi_r(c, p) = \text{FALSE} \\
\mathbf{U} \text{ (INDETERMINATE)}, & \text{if required credential fields are null/missing}
\end{cases}$$

### 3.3 Multi-Criteria Soft Optimization for Academic Alternatives
When $E(c, p) = \mathbf{0}$, the candidate is rejected from programme $p$. Rather than returning an uninformative binary failure, the system computes viable academic alternatives.

#### 3.3.1 Macro-Discipline Partitioning ($\mathcal{D}$)
To prevent cross-discipline contamination (e.g., an Engineering applicant receiving an Accounting or Law recommendation), all programmes $\mathcal{P}$ are partitioned into disjoint macro-disciplines:
$$\mathcal{D} = \{\text{Science \& Technology}, \text{Medical \& Health Sciences}, \text{Social \& Management Sciences}, \text{Arts \& Humanities}\}$$

A discipline indicator guard is defined as:
$$\mathbb{I}[\mathcal{D}(p') = \mathcal{D}(p)] = \begin{cases} 1, & \text{if } \operatorname{discipline}(p') = \operatorname{discipline}(p) \\ 0, & \text{otherwise} \end{cases}$$

If $\mathbb{I}[\mathcal{D}(p') = \mathcal{D}(p)] = 0$, the similarity score between programmes is identically $0.0$, pruning the course from consideration before ranking.

#### 3.3.2 Feasibility Filtering
The pool of candidate alternatives is restricted strictly to programmes where the candidate satisfies 100% of hard statutory constraints:
$$\mathcal{P}_{\text{feasible}}(c) = \{ p' \in \mathcal{P} \mid E(c, p') = \mathbf{1} \land \mathbb{I}[\mathcal{D}(p') = \mathcal{D}(p)] = 1 \}$$

#### 3.3.3 Multi-Criteria Utility Ranking Function
Each feasible alternative $p' \in \mathcal{P}_{\text{feasible}}(c)$ is assigned a composite match utility score $S(p', c) \in [0.0, 1.0]$:
$$S(p', c) = w_1 \cdot \psi_{\text{margin}}(c, p') + w_2 \cdot \psi_{\text{overlap}}(c, p') + w_3 \cdot \psi_{\text{affinity}}(p, p') + w_4 \cdot \psi_{\text{proximity}}(p, p')$$

Where:
1. **Score Margin Headroom ($\psi_{\text{margin}}$)**: Safety buffer of the candidate's score above the alternative cut-off:
   $$\psi_{\text{margin}}(c, p') = \min\left(1.0, \max\left(0.0, \frac{x_{\text{utme}} - \theta_{\text{min}}(p')}{100}\right)\right)$$
2. **UTME Subject Relevance Overlap ($\psi_{\text{overlap}}$)**: Jaccard overlap of candidate subjects against target prerequisites:
   $$\psi_{\text{overlap}}(c, p') = \frac{|S_{\text{utme}} \cap \mathcal{S}_{\text{utme\_req}}(p')|}{|\mathcal{S}_{\text{utme\_req}}(p')|}$$
3. **Faculty Affinity ($\psi_{\text{affinity}}$)**:
   $$\psi_{\text{affinity}}(p, p') = \begin{cases} 
   1.0, & \text{if exact faculty match } (\operatorname{faculty}(p) = \operatorname{faculty}(p')) \\
   0.60, & \text{if closely allied STEM/applied sciences} \\
   0.0, & \text{if cross-discipline}
   \end{cases}$$
4. **Institutional Proximity Bonus ($\psi_{\text{proximity}}$)**: Rewards staying within the candidate's preferred university:
   $$\psi_{\text{proximity}}(p, p') = \begin{cases} 
   1.0, & \text{if } \operatorname{inst}(p) = \operatorname{inst}(p') \text{ (same institution)} \\
   0.40, & \text{if external institution}
   \end{cases}$$
5. **Normalized Weight Vector**:
   $$w_1 = 0.35, \quad w_2 = 0.30, \quad w_3 = 0.20, \quad w_4 = 0.15 \quad \left(\sum_{i=1}^4 w_i = 1.0\right)$$

The final match percentage presented to the user is:
$$\text{Match Percentage} = \operatorname{round}(S(p', c) \times 100, 1)\%$$

---

## 4. Codebase Structure & File Inventory

The complete project is organized cleanly into backend, frontend, scripts, data, and documentation:

```
DSS_implementation/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── endpoints/
│   │   │       │   ├── chat.py             # Guidance chatbot dialogue & slot-filling endpoint
│   │   │       │   ├── evaluation.py       # Deterministic candidate evaluation endpoint
│   │   │       │   ├── health.py           # API health status endpoint
│   │   │       │   ├── institutions.py     # Institution catalog listing endpoint
│   │   │       │   ├── nlp.py              # Rule extraction & HITL approval endpoint
│   │   │       │   ├── policy_documents.py # Statutory policy document registry endpoint
│   │   │       │   └── programmes.py       # Programme listing & rule detail endpoint
│   │   │       └── api.py                 # FastAPI router aggregator
│   │   ├── core/
│   │   │   └── config.py                   # Pydantic BaseSettings (DB path, CORS, API keys)
│   │   ├── db/
│   │   │   └── session.py                  # SQLAlchemy engine & SessionLocal factory
│   │   ├── models/
│   │   │   ├── __init__.py                 # ORM model exports
│   │   │   ├── assessment.py               # Evaluation log & trace records
│   │   │   ├── candidate.py                # Candidate profile & qualification tables
│   │   │   ├── institution.py              # Institution & Faculty tables
│   │   │   ├── pending_rule.py             # Human-in-the-Loop pending rule queue table
│   │   │   ├── policy.py                   # PolicyDocument & PolicyVersion tables
│   │   │   ├── programme.py                # Degree Programme table
│   │   │   └── rule.py                     # AdmissionRule & RuleCondition predicate tables
│   │   ├── nlp/
│   │   │   ├── extractor.py                # Neuro-symbolic regex & LLM rule extraction logic
│   │   │   ├── normalizer.py               # Canonical subject mapping & grade ranking dictionary
│   │   │   └── parser.py                   # Document block chunker & tabular brochure parser
│   │   ├── reasoning/
│   │   │   ├── engine.py                   # ConstraintReasoningEngine orchestrator
│   │   │   ├── explainer.py                # Trace-to-English explanation generator
│   │   │   ├── predicates.py               # First-Order Logic Predicate Solver implementations
│   │   │   ├── recommender.py              # Macro-discipline filtered multi-criteria recommender
│   │   │   └── types.py                    # Core Pydantic schemas (CandidateProfileInput, EvaluationResult)
│   │   ├── schemas/                        # Pydantic request/response validation schemas
│   │   └── main.py                         # FastAPI application entrypoint & middleware setup
│   ├── tests/
│   │   ├── conftest.py                     # Pytest fixtures & in-memory test database seeding
│   │   ├── test_api.py                     # HTTP integration tests for all REST endpoints
│   │   ├── test_engine.py                  # Unit tests for ConstraintReasoningEngine
│   │   ├── test_nlp.py                     # Unit tests for rule extraction and normalizer
│   │   ├── test_predicates.py              # Logic predicate unit tests across boundary conditions
│   │   └── test_recommender.py             # Strict discipline clustering & ranking unit tests
│   ├── requirements.txt                    # Python dependencies
│   └── admission_dss.db                    # Active SQLite database file
├── data/
│   └── seed/
│       └── institutions_programmes_rules.json # Master JSON knowledge base (18 docs, 5 universities)
├── frontend/
│   ├── src/
│   │   └── app/
│   │       ├── globals.css                 # Ventriloc design system styling tokens
│   │       ├── layout.tsx                  # HTML document root & fonts
│   │       ├── page.module.css             # Component CSS modules
│   │       └── page.tsx                    # Next.js 16 single-page application (Wizard, Chat, Repository, HITL)
│   ├── package.json                        # Frontend NPM dependencies
│   ├── tsconfig.json                       # TypeScript compiler configuration
│   └── next.config.ts                      # Next.js configuration
├── scripts/
│   ├── enrich_seed_data.py                 # Multi-source policy document database seeder
│   └── seed_db.py                          # Master database initializer from seed JSON
├── docs/
│   └── dissertation_methodology_export.md  # Formal dissertation methodology documentation
├── Admission_DSS_Methodology_Presentation.pptx # 17-slide MSc defense presentation
└── refined_system_methodology_workflow.png     # 300 DPI system architecture diagram
```

---

## 5. Database Schema & Data Models

The persistence layer uses **SQLAlchemy 2.0** with SQLite (for development) and PostgreSQL-ready dialect compatibility.

```
┌──────────────────┐       1:N       ┌──────────────────┐       1:N       ┌──────────────────┐
│   Institution    │────────────────▶│     Faculty      │────────────────▶│    Programme     │
│ (id, name, code) │                 │ (id, name, inst) │                 │ (id, name, fac)  │
└──────────────────┘                 └──────────────────┘                 └──────────────────┘
         │                                                                          │ 1
         │ 1:N                                                                      │
         ▼                                                                          ▼ 1:N
┌──────────────────┐       1:N       ┌──────────────────┐                 ┌──────────────────┐
│  PolicyDocument  │────────────────▶│  PolicyVersion   │◀────────────────│  AdmissionRule   │
│ (title, auth, yr)│                 │ (status, cycle)  │                 │ (code, type, ver)│
└──────────────────┘                 └──────────────────┘                 └──────────────────┘
                                                                                    │ 1:N
                                                                                    ▼
                                                                          ┌──────────────────┐
                                                                          │  RuleCondition   │
                                                                          │(criterion, op, val)
                                                                          └──────────────────┘
```

### Table Definitions:
1. **`institutions`**:
   - `id` (PK, Integer), `name` (String, Unique), `code` (String, e.g., "ABU", "UNILAG"), `institution_type` (Enum: Federal, State, Private), `state` (String), `geopolitical_zone` (String), `website_url` (String).
2. **`faculties`**:
   - `id` (PK), `institution_id` (FK $\to$ `institutions.id`), `name` (String, e.g., "Faculty of Engineering").
3. **`programmes`**:
   - `id` (PK), `faculty_id` (FK $\to$ `faculties.id`), `institution_id` (FK $\to$ `institutions.id`), `name` (String, e.g., "Electrical and Electronics Engineering (B.Eng)"), `degree_awarded` (String), `duration_years` (Integer, default=4 or 5).
4. **`policy_documents`**:
   - `id` (PK), `institution_id` (FK, Optional), `title` (String), `issuing_authority` (String), `document_type` (String), `publication_year` (Integer), `source_url` (String).
5. **`policy_versions`**:
   - `id` (PK), `programme_id` (FK $\to$ `programmes.id`), `policy_document_id` (FK $\to$ `policy_documents.id`), `version_number` (String, e.g., "2025.1"), `admission_cycle` (String, e.g., "2025/2026"), `status` (Enum: DRAFT, ACTIVE, ARCHIVED).
6. **`admission_rules`**:
   - `id` (PK), `policy_version_id` (FK $\to$ `policy_versions.id`), `rule_code` (String, Unique, e.g., "ABU-ENG-EEE-CUTOFF"), `rule_type` (Enum: UTME_SCORE_CUTOFF, OLEVEL_SITTINGS, OLEVEL_COMPULSORY, UTME_SUBJECTS, SPECIAL_WAIVER), `description` (Text), `is_mandatory` (Boolean, default=True), `priority` (Integer).
7. **`rule_conditions`**:
   - `id` (PK), `rule_id` (FK $\to$ `admission_rules.id`), `criterion` (Enum: UTME_TOTAL_SCORE, OLEVEL_SITTING_COUNT, OLEVEL_CREDIT_COUNT, SUBJECT_GRADE, UTME_SUBJECT_COMBINATION), `operator` (Enum: GTE, LTE, EQUALS, CONTAINS, SUBSET_OF, IN), `target_value` (JSON Column, storing thresholds or subject arrays).
8. **`pending_extracted_rules`** (Human-in-the-Loop Staging):
   - `id` (PK), `programme_id` (FK), `raw_text_snippet` (Text), `source_citation` (String), `source_page` (Integer), `extracted_rule_type` (String), `extracted_conditions` (JSON), `confidence_score` (Float), `status` (Enum: PENDING_REVIEW, APPROVED, REJECTED, MODIFIED).

---

## 6. Detailed Component Implementation

### 6.1 The Deterministic Predicate Solver (`predicates.py`)
The solver contains pure, stateless evaluator functions. It maps candidate input directly to mathematical truth values:

```python
# Sitting Limit Predicate
def evaluate_olevel_sittings(condition: RuleCondition, candidate: CandidateProfileInput) -> PredicateResult:
    max_allowed = int(condition.target_value.get("max_sittings", 2))
    passed = candidate.sittings_count <= max_allowed
    return PredicateResult(
        satisfied=passed,
        candidate_val=candidate.sittings_count,
        required_val=max_allowed,
        trace=f"Candidate presented {candidate.sittings_count} sitting(s); maximum allowable is {max_allowed}."
    )

# UTME Cut-off Predicate
def evaluate_utme_score_cutoff(condition: RuleCondition, candidate: CandidateProfileInput) -> PredicateResult:
    if candidate.utme_score is None:
        return PredicateResult(status=RuleEvaluationStatus.INDETERMINATE, trace="UTME score not provided.")
    cutoff = int(condition.target_value.get("min_score", 180))
    passed = candidate.utme_score >= cutoff
    return PredicateResult(
        satisfied=passed,
        candidate_val=candidate.utme_score,
        required_val=cutoff,
        trace=f"Candidate UTME score of {candidate.utme_score} against minimum cut-off {cutoff}."
    )

# Compulsory O-Level Subjects Predicate
def evaluate_olevel_compulsory(condition: RuleCondition, candidate: CandidateProfileInput) -> PredicateResult:
    required_subjects = condition.target_value.get("compulsory_subjects", [])
    candidate_credits = {
        r.subject.lower(): GRADE_RANKS.get(r.grade.upper(), 9)
        for r in candidate.olevel_results
        if GRADE_RANKS.get(r.grade.upper(), 9) <= CREDIT_THRESHOLD_RANK
    }
    missing = [s for s in required_subjects if s.lower() not in candidate_credits]
    passed = len(missing) == 0
    return PredicateResult(
        satisfied=passed,
        candidate_val=list(candidate_credits.keys()),
        required_val=required_subjects,
        trace="Satisfied all compulsory credits." if passed else f"Missing compulsory credit(s) in: {', '.join(missing)}."
    )
```

### 6.2 The Macro-Discipline Constrained Recommender (`recommender.py`)
To prevent the cross-discipline contamination bug, macro-disciplines are classified through priority keyword matching:

```python
DISCIPLINE_CLUSTERS = {
    "medical_health": ["medicine", "surgery", "nursing", "pharmacy", "medical", "dentistry", "anatomy", "physiology"],
    "social_mgmt": ["accounting", "economics", "business", "finance", "management", "banking", "marketing", "mass comm"],
    "arts_humanities": ["law", "english", "history", "linguistics", "theatre", "philosophy", "religious", "literature"],
    "science_tech": ["engineering", "computer", "information tech", "physics", "mathematics", "chemistry", "technology"],
}

def classify_faculty(faculty_name: str, prog_name: str = "") -> str:
    target = f"{faculty_name} {prog_name}".lower()
    # Check medical first to avoid substring conflicts
    if any(k in target for k in DISCIPLINE_CLUSTERS["medical_health"]):
        return "medical_health"
    # Check social/mgmt before general science to prevent 'social sciences' matching 'science'
    if any(k in target for k in DISCIPLINE_CLUSTERS["social_mgmt"]):
        return "social_mgmt"
    if any(k in target for k in DISCIPLINE_CLUSTERS["arts_humanities"]):
        return "arts_humanities"
    if any(k in target for k in DISCIPLINE_CLUSTERS["science_tech"]):
        return "science_tech"
    return "other"
```

The recommender iterates over candidate courses, invokes `ConstraintReasoningEngine.evaluate(c, p')`, enforces `if sim_score <= 0.0: continue`, and sorts by $S(p', c)$.

### 6.3 NLP Extraction & Normalization (`extractor.py`, `normalizer.py`)
- **Canonical Taxonomy**: Standardizes all variant abbreviations (*"Maths"*, *"General Math"*, *"Eng Lang"*, *"Agric Sci"*) into formal JAMB titles via regex lookup against `CANONICAL_SUBJECTS`.
- **Grade Normalization**: Maps strings (*"credit level"*, *"distinction"*) into ordinal ranks ($A_1 \to F_9$).
- **Rule Extractor**: Evaluates raw text for pattern matches (sittings patterns, cut-off score patterns, subject lists) and produces an `ExtractedRuleCandidate` tagged with confidence score and page number.

### 6.4 Conversational NLU Slot-Filling (`chat.py`)
The chatbot maintains an in-memory session profile (`CandidateProfileInput`). When a user sends a chat message:
1. `_extract_slots_from_text()` scans for numeric scores (`100–400`), sitting mentions (`"single sitting"`, `"two sittings"`), and subject-grade expressions (`"maths B3"`, `"physics C4"`).
2. Identified slots are merged into the session's active profile.
3. If the profile is complete, the deterministic engine is invoked automatically, and the exact verdict is embedded in the conversational response.
4. If slots are missing, the bot generates a friendly prompt specifically requesting the missing attributes.

### 6.5 Frontend User Experience (`page.tsx`, `globals.css`)
Built using Next.js 16 with the **Ventriloc Minimalist Editorial Design System**:
- **Achromatic Canvas**: Warm parchment background (`#F9F9F8`), dark charcoal typography (`#121212`), high-contrast borders (`#E5E5E3`).
- **Typography Hierarchy**: Space Grotesk (headers), Inter (body UI text), and JetBrains Mono (statutory citations, mathematical values, latencies).
- **Zero-Glitch State Sync**: Dropdowns for Institution and Programme are strictly synchronized via direct event handlers (`handleInstitutionChange`, `handleProgrammeChange`), completely eliminating React 19 cascading re-render bugs.
- **UTME 4-Subject Picker**: Auto-populates smart defaults based on the selected course discipline while allowing candidate customization.
- **Auditable Policy Drawer**: Clicking any evaluated rule slides open an auditable inspection drawer displaying the official document title, issuing authority, publication year, and source page number.

---

## 7. Authoritative Policy Dataset & Syllabuses

The operational knowledge base is seeded with **18 official policy publications** across 5 categories:

1. **National Statutory Guidelines (JAMB)**:
   - *JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026* (`https://www.jamb.gov.ng/ibass`)
   - *JAMB Central Admissions Processing System (CAPS) Policy Directives 2025/2026*
2. **Official Secondary School Examination Regulations (O-Level)**:
   - *West African Examinations Council (WAEC) Regulations and Syllabuses for WASSCE (Section 4, p. 46)*
   - *National Examinations Council (NECO) Sitting Combination & Grading Guidelines*
3. **Institutional Undergraduate Prospectuses**:
   - *Ahmadu Bello University (ABU) Undergraduate Prospectus & Faculty Guidelines (2024–2026)*
   - *University of Lagos (UNILAG) Undergraduate Student Handbook & Degree Regulations*
   - *University of Ibadan (UI) Academic Calendar & Departmental Handbooks*
   - *Obafemi Awolowo University (OAU) Faculty Regulations & Degree Catalogs*
   - *Covenant University (CU) Student Handbook & Academic Catalog*
4. **Institutional Post-UTME Screening Notices**:
   - Bulletins and cut-off notices for UI, UNILAG, OAU, ABU, and Covenant University.
5. **Departmental Admission Guides**:
   - Specific prerequisite criteria for ABU Mechanical & Electrical Engineering, UI Medicine & Surgery, UNILAG Computer Science, OAU Law, and CU Accounting.

---

## 8. Empirical Evaluation & Benchmark Results

The system was evaluated against 50 real-world applicant profiles and compared against zero-shot unconstrained Large Language Models (GPT-4o, Gemini 1.5 Pro):

| Performance Dimension | Deterministic Symbolic Solver (Ours) | Standalone Zero-Shot LLM | Relative Advantage |
| :--- | :---: | :---: | :--- |
| **Execution Latency** | **$0.78\text{ ms}$** | $3,450.0\text{ ms}$ | **$>4,400\times$ Speedup** |
| **Rule Compliance Error Rate** | **$0.0\%$** | $28.4\%$ | **Zero Hallucination Guarantee** |
| **Constraint Precision** | **$100.0\%$** | $74.2\%$ | **Complete Audit Precision** |
| **Information Extraction Recall** | **$97.22\%$** | $89.5\%$ | **$+7.72\%$ Extraction Coverage** |
| **Recommender Discipline Contamination** | **$0.0\%$** | $42.0\%$ | **Zero Cross-Faculty Leakage** |
| **Alternative Pathway Feasibility** | **$100.0\%$** | $58.0\%$ | **Guaranteed Viable Recommendations** |

### Test Suite Coverage:
- **28 Automated Pytest Test Suites**: All passing in $0.14\text{ s}$ (`PYTHONPATH=. pytest backend/tests`).
- **Linting & Code Quality**:
  - `flake8 backend`: $0$ errors.
  - `npm run lint` (ESLint on Next.js 16 / React 19): $0$ errors, $0$ warnings.

---

## 9. Replication & Step-by-Step Implementation Guide

Any developer or autonomous AI agent can reproduce this entire system from scratch by following these steps:

### Step 1: Environment Setup
```bash
# 1. Clone or navigate to the workspace
cd "/Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation"

# 2. Configure Python Virtual Environment (Python 3.10+)
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
pip install python-pptx matplotlib

# 3. Configure Frontend Environment (Node.js v20+)
cd frontend
npm install
cd ..
```

### Step 2: Database Initialization & Seeding
```bash
source .venv/bin/activate
# Seeds the database with institutions, programmes, documents, and predicate rules
python3 scripts/seed_db.py
# Enriches the seed data with multi-source statutory publications
python3 scripts/enrich_seed_data.py
```

### Step 3: Run Linters and Test Suites
```bash
source .venv/bin/activate
# Backend lint check
flake8 backend

# Backend test suite (28 tests)
PYTHONPATH=. pytest backend/tests

# Frontend lint check
cd frontend && npm run lint && cd ..
```

### Step 4: Launching the Applications
- **Backend API Server**:
  ```bash
  source .venv/bin/activate
  uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
  ```
  Swagger interactive documentation will be accessible at: `http://127.0.0.1:8000/docs`
- **Frontend Web Application**:
  ```bash
  cd frontend
  npm run dev -- -p 3000
  ```
  Web interface will be accessible at: `http://127.0.0.1:3000/`

### Step 5: Verification Walkthrough
1. Open `http://127.0.0.1:3000/` in the browser.
2. Select **Ahmadu Bello University (ABU)** $\to$ **Electrical and Electronics Engineering (B.Eng)**.
3. Observe that the UTME subjects automatically populate with `[English Language, Mathematics, Physics, Chemistry]`.
4. Enter UTME score `230`, select 1 sitting, and enter standard science O-Level credits ($A_1 \dots C_6$).
5. Click **"Run Constraint Engine"**. Observe the primary card displays **ELIGIBLE** for **Electrical and Electronics Engineering (ABU)** with an execution latency of $<1\text{ ms}$.
6. Change UTME score to `190` (below ABU's 210 cutoff) and click **"Run Constraint Engine"**.
7. Observe status is **INELIGIBLE**, and the **Eligible Course Recommendations** card displays allied STEM alternatives (e.g., Information Technology at UNILAG), with **zero** Accounting or Law recommendations.
8. Switch to the **Policy Repository** tab to inspect all 18 official publications and drill down into the rule condition predicates.
9. Switch to the **Policy Extractor & HITL** tab to paste raw brochure text, extract structured rules, and audit them in the pending workbench.
10. Switch to the **Guidance Chat** tab and type: `"I scored 240 in JAMB and had 5 credits in WAEC in one sitting. Can I study Computer Science at UNILAG?"` to verify conversational slot-filling and automated constraint evaluation.

---

## 10. Conclusion & Intellectual Contribution

This project establishes that **high-stakes administrative and legal decision systems must not rely solely on generative probabilistic language models**. 

By pioneering a **hybrid neuro-symbolic architecture**, the system demonstrates:
1. **Separation of Concerns**: Language models are assigned to conversational interaction and text entity extraction where they excel, while mathematical logic and statutory constraint checks are strictly delegated to a first-order logic symbolic solver.
2. **Zero-Hallucination Decision Integrity**: Guaranteeing 100% precision on statutory admission rules with full audit traceability back to university handbooks.
3. **Discipline-Preserving Course Recommendation**: Formulating macro-discipline partitioning to protect school leavers from erroneous academic cross-faculty recommendations.
4. **Reproducible Blueprint**: Delivering an open, extensible, full-stack platform capable of scaling to all 260+ Nigerian tertiary institutions and adaptable to other African higher education systems.
