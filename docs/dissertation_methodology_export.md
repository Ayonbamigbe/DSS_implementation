# Methodology & Architecture Export: Hybrid Neuro-Symbolic Admission Decision Support System (DSS)

> **Document Type**: MSc Dissertation Methodology Contribution & Defence Presentation Guide  
> **Project Title**: Design and Implementation of a Hybrid Neuro-Symbolic Decision Support System for Nigerian Undergraduate University Admissions  
> **Target Sections**: Chapter Three (Research Methodology & System Design), Chapter Four (Implementation Details), and Oral Defence Slides  

---

## 1. Architectural Overview & Paradigm

Traditional university admission guidance systems rely either on brittle, manual decision trees or unconstrained Large Language Models (LLMs). While LLMs excel at natural language comprehension, they suffer from stochastic hallucinations, lack mathematical verifiability, and fail to cite binding legal regulations accurately.

This research formulates a **Hybrid Neuro-Symbolic Architecture** that decouples probabilistic language understanding from deterministic regulatory inference:
1. **Neural Component (Sub-symbolic)**: Natural Language Processing (NLP) parses unstructured brochure texts into candidate entities and powers conversational slot-filling for prospective applicants.
2. **Human-in-the-Loop (HITL) Safety Barrier**: Extracted rules are queued in an auditable verification register; unverified model outputs cannot enter the active inference repository.
3. **Symbolic Component (Constraint Satisfaction Engine)**: A deterministic First-Order Logic (FOL) solver evaluates applicant credentials against binding ground truth with zero hallucination, sub-millisecond execution latency, and mathematically sound audit trails.

### 1.1 Multi-Source Regulatory Publication Corpus (5 Authoritative Categories)

A critical empirical insight established in this dissertation is that **Nigerian university admission regulations are NOT solely defined by the JAMB Brochure**. Instead, the operational admission space is governed by a decentralized, multi-tiered hierarchy of five distinct regulatory publication categories:

| Tier | Publication Category | Issuing Authority | Scope & Governance Role | Example Regulatory Instrument |
| :---: | :--- | :--- | :--- | :--- |
| **Tier 1** | **National Tertiary Framework (`JAMB_BROCHURE`)** | Joint Admissions and Matriculation Board (JAMB) & NUC | Sets national minimum benchmark scores (e.g. 140/160/200), mandatory 4-subject combinations, and CAPS matriculation guidelines. | *JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026* |
| **Tier 2** | **University Academic Prospectuses (`UNIVERSITY_PROSPECTUS`)** | University Senate & Academic Boards | Defines institution-wide degree statutes, faculty credit configurations, and general academic regulations. | *University of Ibadan Undergraduate Academic Prospectus & Regulations 2025/2026* |
| **Tier 3** | **Post-UTME Screening Notices (`INSTITUTIONAL_SCREENING_NOTICE`)** | Institutional Admissions Committees | Establishes annual institutional cut-offs, strict sitting quotas (e.g. Medicine 1-sitting rule), and post-UTME screening eligibility thresholds. | *University of Lagos Post-UTME Screening & Admissions Guideline Bulletin 2025/2026* |
| **Tier 4** | **Departmental Handbooks (`DEPARTMENTAL_REQUIREMENTS`)** | Departmental Boards & Faculty Curriculum Committees | Specifies specialized prerequisite courses (e.g. mandatory Further Mathematics for CS or Engineering; Literature in English for Law). | *UNILAG Department of Computer Science Undergraduate Admission Guide 2025/2026* |
| **Tier 5** | **National Examination Guidance (`OLEVEL_EXAM_GUIDANCE`)** | WAEC, NECO, and NABTEB Examination Councils | Regulates sitting combination rules, syllabus equivalence, and certificate authenticity standards. | *West African Examinations Council (WAEC) Regulations and Syllabi for WASSCE 2025* |

#### Hierarchical Constraint Precedence (Lex Specialis)
When evaluating admission constraints, the symbolic reasoning engine resolves institutional specializations using the legal principle of *lex specialis derogat legi generali* (special provisions supersede general rules):
$$\mathcal{C}_p = \mathcal{C}_{\text{National}} \oplus \mathcal{C}_{\text{Institutional}} \oplus \mathcal{C}_{\text{Departmental}}$$
Where institutional and departmental criteria can tighten (raise cut-offs, restrict sittings, add mandatory subjects) but never relax statutory national baselines.

```mermaid
graph TD
    subgraph Multi-Source Authoritative Publications
        P1["Tier 1: JAMB Brochure & Guidelines"]
        P2["Tier 2: University Senate Prospectuses"]
        P3["Tier 3: Post-UTME Screening Notices"]
        P4["Tier 4: Departmental Prerequisite Handbooks"]
        P5["Tier 5: WAEC / NECO Exam Guidance"]
    end

    subgraph Neuro-Symbolic Ingestion & Verification
        P1 & P2 & P3 & P4 & P5 --> D["Domain NLP Parser & Entity Normalizer"]
        D --> E["Human-in-the-Loop Review Workbench"]
        E -->|Auditor Approved| G["Policy Repository (17 Authoritative Publications)"]
    end

    subgraph Symbolic Engine & Precedence Resolution
        G --> H["Hierarchical FOL Constraint Solver"]
        C["Candidate Credentials (UTME, O-Level, Sittings)"] --> H
        H --> I["Tri-State Decision: ELIGIBLE / INELIGIBLE / INDETERMINATE"]
        H --> J["Multi-Criteria Feasible Recommender"]
    end
```

---

## 2. Mathematical & Algorithmic Constraint Model

### 2.1 Formal Problem Definition
Let $\mathcal{U}$ be the universe of accredited Nigerian degree-awarding institutions, $\mathcal{P}$ be the set of accredited undergraduate programmes, and $\mathcal{S}$ be the closed vocabulary of 42 JAMB-recognized academic subjects.

A candidate applicant $c$ is defined as a tuple:
$$c = \langle S_{\text{utme}}, \sigma_{\text{utme}}, Q_{\text{olevel}}, k_{\text{sittings}}, \sigma_{\text{post_utme}} \rangle$$
Where:
- $S_{\text{utme}} \subset \mathcal{S}$ such that $|S_{\text{utme}}| = 4$ and $\text{English Language} \in S_{\text{utme}}$.
- $\sigma_{\text{utme}} \in [0, 400] \cap \mathbb{Z}$ is the candidate's aggregate UTME score.
- $Q_{\text{olevel}} = \{(s, g, k) \mid s \in \mathcal{S}, g \in \mathcal{G}, k \in \{1, 2\}\}$ is the set of O-Level sittings, where $\mathcal{G} = \{A_1, B_2, B_3, C_4, C_5, C_6, D_7, E_8, F_9\}$.
- $k_{\text{sittings}} \in \{1, 2\}$ is the total number of sittings presented.

### 2.2 Hard Constraint Set
For a target programme $p \in \mathcal{P}$, the regulatory policy document specifies a set of mandatory hard constraints $\mathcal{C}_p = \{c_{\text{score}}, c_{\text{utme\_subs}}, c_{\text{olevel\_comp}}, c_{\text{sittings}}, c_{\text{exceptions}}\}$:

1. **UTME Score Cut-Off Constraint**:
   $$c_{\text{score}}(c, p) = \begin{cases} 
   \text{Satisfied} & \text{if } \sigma_{\text{utme}} \ge \theta_{\text{min}}(p) \\
   \text{Violated} & \text{otherwise}
   \end{cases}$$

2. **UTME 4-Subject Combination Constraint**:
   $$c_{\text{utme\_subs}}(c, p) = \begin{cases}
   \text{Satisfied} & \text{if } S_{\text{req}}^{\text{comp}}(p) \subseteq S_{\text{utme}} \land |S_{\text{utme}} \cap S_{\text{req}}^{\text{elec}}(p)| \ge \kappa_{\text{elec}}(p) \\
   \text{Violated} & \text{otherwise}
   \end{cases}$$

3. **O-Level Compulsory Subject Credit Constraint**:
   $$c_{\text{olevel\_comp}}(c, p) = \begin{cases}
   \text{Satisfied} & \text{if } \forall s \in S_{\text{olevel}}^{\text{comp}}(p), \exists (s, g, k) \in Q_{\text{olevel}} : \operatorname{rank}(g) \le \operatorname{rank}(C_6) \\
   \text{Violated} & \text{otherwise}
   \end{cases}$$

4. **Sitting Restriction Constraint**:
   $$c_{\text{sittings}}(c, p) = \begin{cases}
   \text{Satisfied} & \text{if } k_{\text{sittings}} \le k_{\text{max}}(p) \\
   \text{Violated} & \text{otherwise}
   \end{cases}$$

5. **Institutional Exception & Waiver Evaluator**:
   $$c_{\text{exceptions}}(c, p) = \operatorname{EvalInstitutionalOverrides}(c, p)$$

### 2.3 Tri-State Decision Function
Unlike classical binary Boolean satisfiability, Nigerian admission regulations frequently encounter incomplete records. The overall verdict function $E(c, p)$ is therefore defined over Kleene strong tri-state logic $\mathbb{T} = \{\text{ELIGIBLE}, \text{INELIGIBLE}, \text{INDETERMINATE}\}$:

$$E(c, p) = \begin{cases}
\text{INELIGIBLE} & \text{if } \exists c_i \in \mathcal{C}_p : c_i(c) = \text{Violated} \\
\text{ELIGIBLE} & \text{if } \forall c_i \in \mathcal{C}_p : c_i(c) = \text{Satisfied} \\
\text{INDETERMINATE} & \text{if } (\forall c_i \in \mathcal{C}_p : c_i(c) \ne \text{Violated}) \land (\exists c_j \in \mathcal{C}_p : c_j(c) = \text{Indeterminate})
\end{cases}$$

---

## 3. Multi-Criteria Soft Optimization for Alternatives

When a candidate fails eligibility for target programme $p$ ($E(c, p) = \text{INELIGIBLE}$), the recommender evaluates the candidate against all candidate alternatives $p' \in \mathcal{P}$ where $E(c, p') = \text{ELIGIBLE}$. 

Feasible alternatives are ranked using a multi-criteria utility function $S(p', c) \in [0, 1]$:
$$S(p', c) = w_1 \cdot \text{ScoreMargin}(c, p') + w_2 \cdot \text{SubjectOverlap}(c, p') + w_3 \cdot \text{FacultyAffinity}(p, p')$$

Where:
- $\text{ScoreMargin}(c, p') = \min\left(1.0, \frac{\sigma_{\text{utme}} - \theta_{\text{min}}(p')}{100}\right)$ (Safety headroom above cutoff).
- $\text{SubjectOverlap}(c, p') = \frac{|S_{\text{utme}} \cap S_{\text{req}}(p')|}{4}$ (Jaccard relevance of UTME subjects).
- $\text{FacultyAffinity}(p, p') = 1.0$ if $\operatorname{faculty}(p) = \operatorname{faculty}(p')$, else $0.5$.
- Normalized weights: $w_1 = 0.40, w_2 = 0.35, w_3 = 0.25$.

---

## 4. NLP Information Extraction & Value Normalizer

The extraction pipeline converts unstructured text into standardized JSON schemas:
- **Canonical Subject Aliasing**: Maps non-standard abbreviations (*"Maths"*, *"Eng Lang"*, *"Bio"*, *"Chem"*, *"Further Maths"*, *"Agric Science"*, *"CRS/CRK"*) to official JAMB taxonomy.
- **Grade Normalization**: Maps textual grade phrases (*"credit pass"*, *"distinction"*, *"at credit level"*) into WAEC/NECO ordinal values ($A_1 \dots F_9$).
- **Sitting Parsing**: Normalizes expressions like *"at one single sitting"* $\rightarrow$ `max_sittings = 1`.
- **Confidence Scoring**: Assigns an extraction confidence score $s \in [0.0, 1.0]$ based on entity completeness and ambiguity.

---

## 5. Software Engineering Architecture & Technology Stack

| Layer | Technologies Selected | Justification |
| :--- | :--- | :--- |
| **Backend REST Core** | Python 3.10, FastAPI, Pydantic v2 | High asynchronous throughput, native OpenAPI/Swagger self-documentation, strict runtime schema validation. |
| **Data Persistence** | SQLAlchemy 2.0, SQLite (Prototype) / PostgreSQL | Relational integrity, foreign key cascades, JSON column support for complex predicate conditions. |
| **Reasoning Engine** | Custom First-Order Logic Predicate Solver | Deterministic execution ($< 1\,\text{ms}$ latency), zero hallucination, verifiable audit generation. |
| **Frontend Framework** | Next.js 16 (App Router), React 19, TypeScript | Server-Side Rendering (SSR), partial prefetching, type-safe API consumption. |
| **Design System** | Vanilla CSS (Ventriloc Editorial System) | 95% achromatic warm canvas, Space Grotesk / Inter / JetBrains Mono typography, sharp 0px actions, asymmetric 6px cards. |

---

## 6. Oral Presentation Structure (MSc Defence Outline)

### Slide 1: Title & Candidacy
- **Title**: A Hybrid Neuro-Symbolic Decision Support System for Nigerian University Admissions
- **Candidate & Supervisors**: Name, Matriculation, Department of Computer Science / Software Engineering

### Slide 2: Problem Statement & Motivation
- Thousands of Nigerian school leavers miss university admission due to obscure, non-uniform institutional regulations (sitting limits, mandatory O-Level pairings, UTME subject mismatches).
- Existing solutions are either manual, outdated PDF brochures or unconstrained LLMs that hallucinate admission verdicts and invent non-existent quotas.

### Slide 3: Research Aim & Objectives
- Design a formal mathematical constraint model reflecting official JAMB brochure policies.
- Build an NLP extraction pipeline with Human-in-the-Loop verification.
- Implement a deterministic reasoning engine with Kleene tri-state logic ($E \in \{\text{ELIGIBLE}, \text{INELIGIBLE}, \text{INDETERMINATE}\}$).
- Deploy an intuitive web interface for prospective students and admissions auditors.

### Slide 4: Hybrid Neuro-Symbolic Methodology
- Contrast purely neural (black box, hallucinating) vs. purely symbolic (brittle, poor at text).
- Present the hybrid architecture: Neural NLP for document ingestion & conversational dialogue; Symbolic solver for binding legal admission verdicts.

### Slide 5: Mathematical Formulation
- Detail candidate tuple $c = \langle S_{\text{utme}}, \sigma_{\text{utme}}, Q_{\text{olevel}}, k_{\text{sittings}} \rangle$.
- Show formal predicate definitions ($c_{\text{score}}$, $c_{\text{utme\_subs}}$, $c_{\text{olevel\_comp}}$, $c_{\text{sittings}}$).

### Slide 6: Zero-Hallucination Safety Protocol (HITL)
- Explain why LLM outputs cannot be committed directly to database.
- Demonstrate the `PendingExtractedRule` queue, confidence scoring, and auditor approval workflow.

### Slide 7: Software Implementation Highlights
- FastAPI asynchronous backend + Next.js frontend.
- Sub-millisecond constraint evaluation latency ($0.51\,\text{ms}$).
- Adherence to the Ventriloc editorial design system.

### Slide 8: Live Demonstration / Walkthrough
- Module 1: Conversational guidance chat with slot-filling.
- Module 2: Structured eligibility checker with transparent trace tables.
- Module 3: Policy repository with legal brochure citations.
- Module 4: NLP extraction and human approval workbench.

### Slide 9: Experimental Evaluation & Quality Assurance
- 27 automated unit & integration tests (100% pass rate).
- Automated browser E2E test verification with recorded media artifacts.
- Zero linting errors (`eslint` and `flake8`).

### Slide 10: Conclusion & National Scaling Roadmap
- Summary of dissertation contributions.
- Scaling from 5 benchmark universities (20 courses) to national scale via JAMB IBASS full ingestion.
