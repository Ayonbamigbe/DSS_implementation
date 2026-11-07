# EXP-06: User Acceptance Testing Protocol and Researcher Walkthrough Report

**Dissertation Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Branch:** `research/chapter4-evaluation`  
**Experiment ID:** `EXP06_USER_ACCEPTANCE_EVALUATION`  
**Status:** **Researcher-Led Expert Usability Audit Completed; Field Participant Survey Protocol Defined (Zero Fabricated Participant Data)**  
**Primary Artifact:** [`docs/chapter4/exp06_usability_protocol_and_walkthrough.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp06_usability_protocol_and_walkthrough.md)

---

## 1. Ethical Governance and Scope Declaration

In strict compliance with research governance guidelines:
- **No Simulated or Fabricated Human Data:** In the absence of an authorized, multi-institutional ethics board clearance and completed external participant cohorts, **no participant survey responses, mean SUS scores, or Likert distributions have been fabricated or simulated**.
- **Scope of This Report:** This report documents:
  1. The formal **System Usability Scale (SUS)** and **Technology Acceptance Model (TAM)** evaluation protocol designed for post-pilot empirical field studies.
  2. The comprehensive **Researcher-Led Expert Walkthrough** and cognitive inspection across all primary user interfaces of the DSS.
  3. The heuristic usability audit assessing compliance with Nielsen's 10 Usability Heuristics.

---

## 2. User Evaluation Protocol Design

### 2.1 Target Stakeholder Cohorts
The evaluation protocol targets three distinct stakeholder groups critical to Nigerian university admissions:

| Cohort | Target Profile | Key Evaluation Focus | Planned Sample Size |
| :--- | :--- | :--- | :---: |
| **Cohort 1: Prospective Students** | Secondary school leavers & UTME applicants | Cognitive clarity of eligibility verdicts, intelligibility of O'level requirement breakdowns, actionable guidance of alternative recommendations. | $N = 30$ |
| **Cohort 2: University Admissions Officers** | Desk officers from registry/academic planning | Transparency of rule citations, policy provenance verification, ability to audit engine traces, confidence in zero false acceptances. | $N = 10$ |
| **Cohort 3: Academic Guidance Counselors** | Secondary school counselors and educational advisers | Utility of alternative course pathways, avoidance of cross-faculty contamination, support for career counseling. | $N = 10$ |

---

### 2.2 Standardized Usability Instrument: System Usability Scale (SUS)
The protocol adopts the standard 10-item System Usability Scale (Brooke, 1996), scored on a 5-point Likert scale (1 = Strongly Disagree to 5 = Strongly Agree):

1. *I think that I would like to use this decision support system frequently.*
2. *I found the system unnecessarily complex.*
3. *I thought the system was easy to use.*
4. *I think that I would need the support of a technical person to be able to use this system.*
5. *I found the various functions in this system were well integrated.*
6. *I thought there was too much inconsistency in this system.*
7. *I would imagine that most people would learn to use this system very quickly.*
8. *I found the system very cumbersome to use.*
9. *I felt very confident using the system.*
10. *I needed to learn a lot of things before I could get going with this system.*

*Scoring Formulation:*
$$\text{SUS Score} = 2.5 \times \left( \sum_{i \in \text{odd}} (R_i - 1) + \sum_{j \in \text{even}} (5 - R_j) \right)$$
Benchmark acceptance threshold: $\text{SUS} \ge 68.0$ (above average) and $\text{SUS} \ge 80.0$ (excellent).

---

### 2.3 Technology Acceptance Model (TAM) Constructs
To evaluate user trust and adoption intent, 4 TAM constructs (Davis, 1989) are operationalized:

1. **Perceived Usefulness (PU):**
   - *PU1:* Using the DSS enables me to determine admission eligibility much more rapidly than reading printed brochures.
   - *PU2:* The alternative course recommendations help me discover viable degree options I would have overlooked.
   - *PU3:* The system reduces the risk of making futile university applications.
2. **Perceived Ease of Use (PEOU):**
   - *PEOU1:* Entering my UTME and O'level grades into the system is clear and straightforward.
   - *PEOU2:* Navigating between evaluation results and alternative recommendations is effortless.
3. **Perceived Algorithmic Transparency & Trust (PATT):**
   - *PATT1:* The explanations clearly cite the official institutional rules that justified the decision.
   - *PATT2:* I trust the system's eligibility verdict because it shows the exact criteria satisfied or violated.
   - *PATT3:* I feel confident that the system does not give arbitrary or hallucinatory advice.
4. **Behavioral Intention to Use (BI):**
   - *BI1:* If available, I would use this system prior to submitting my official JAMB change-of-course form.

---

## 3. Researcher-Led Expert Walkthrough

To validate the interface prior to field trials, a cognitive walkthrough was conducted by the researcher following the primary user journeys:

### Journey 1: Candidate Eligibility Evaluation Flow
- **Entry & Input:**
  The student navigates to the `/evaluate` interface. The input form provides structured fields for UTME score (numeric), UTME subjects (multi-select with typeahead), sitting count (1 or 2), and subject-by-subject O'level grade selectors (A1 through F9).
- **Client-Side Validation:**
  Inputs are validated prior to submission (e.g., verifying exactly 4 UTME subjects are chosen, and at least 5 O'level subjects are entered).
- **Execution & Feedback:**
  Upon clicking "Evaluate Eligibility", the full HTTP API responds in approximately $12\text{ ms}$. The UI renders a high-visibility status banner:
  - `ELIGIBLE` $\rightarrow$ Green badge with congratulatory confirmation and safety margin indicator.
  - `INELIGIBLE` $\rightarrow$ Red badge with itemized failure chips (e.g., "Deficient UTME Score: 249 / 250 required").
  - `INDETERMINATE` $\rightarrow$ Amber badge explaining epistemic uncertainty (e.g., "Awaiting Results: Provide verified O'level grades for conclusive evaluation").
- **Auditability / Explanation Inspection:**
  Expanding the "Reasoning Trace" accordion exposes the exact first-order logic predicates checked, the statutory citation reference, and the source document version.

### Journey 2: Ineligible Alternative Exploration Flow
- When an `INELIGIBLE` verdict is rendered, the interface dynamically displays the "Recommended Feasible Alternatives" section.
- Candidates see up to 3 alternative degree programmes within the same faculty/cluster.
- Each recommendation card displays:
  - Programme Name & Faculty.
  - Compatibility Match Score (e.g., 71.5%).
  - Concise Natural-Language Rationale (e.g., *"Closely allied discipline in Faculty of Basic Medical Sciences; Strong UTME safety margin (+49 above cut-off 200)."*).
- **Pruning Verification:** When a student enters failing English or Mathematics grades, the recommendations panel correctly displays an informative banner: *"No statutory alternatives available based on your current O'level profile. A minimum credit pass in English Language and Mathematics is universally required across all accredited university programmes."*

### Journey 3: Administrative Policy Verification Flow
- The administrator logs into the `/admin` portal (protected by role-based authentication and secure session tokens).
- The Policy Verification dashboard displays all extracted rules with their current lifecycle status (`PROVISIONAL`, `VERIFIED`, `REJECTED`, `UNSUPPORTED`).
- Clicking on a `PROVISIONAL` rule brings up the side-by-side verification modal:
  - Left pane: Original raw text extracted from the university brochure or regulatory bulletin.
  - Right pane: Formalized rule predicate (e.g., `UTME_SCORE >= 200`, `SUBJECTS_REQUIRED = [Mathematics, Physics, Chemistry]`).
  - Source Attestation: Displaying verified source URL, publication year, and reviewer attestation fields.
- The administrator can attest and transition the rule to `VERIFIED`, immediately enabling the rule to influence live candidate evaluations.

---

## 4. Heuristic Usability Audit Findings

The cognitive walkthrough evaluated the interface against Nielsen's 10 Usability Heuristics:

| Heuristic | Assessment in DSS | Status |
| :--- | :--- | :---: |
| **1. Visibility of System Status** | Instantaneous evaluation ($12\text{ ms}$) leaves no perceptible delay. Tri-state status banners (Green/Red/Amber) provide immediate clarity. | Satisfied |
| **2. Match Between System and Real World** | Grade terminology strictly matches West African Examinations Council (WAEC/NECO) conventions (A1, B2, B3, C4, C5, C6, D7, E8, F9). | Satisfied |
| **3. User Control and Freedom** | Candidates can adjust individual grades or change target programmes without reloading the application. | Satisfied |
| **4. Consistency and Standards** | Unified color coding, typography, and card patterns maintained across candidate and administrative views. | Satisfied |
| **5. Error Prevention** | Form prevents illegal grade submissions (e.g., entering numerical scores instead of WAEC letter grades). | Satisfied |
| **6. Recognition Rather Than Recall** | All mandatory subjects and cut-offs are explicitly itemized on the results screen. | Satisfied |
| **7. Flexibility and Efficiency of Use** | Single-click alternative exploration; keyboard navigable dropdowns. | Satisfied |
| **8. Aesthetic and Minimalist Design** | Clean, distraction-free cards focusing strictly on eligibility criteria and recommendations. | Satisfied |
| **9. Help Users Recognize Errors** | Violations explicitly state the shortfall (e.g., *"Scored 199 in UTME; 200 required"*). | Satisfied |
| **10. Help and Documentation** | Tooltips explain sitting restrictions, awaiting results policies, and rule confidence ratings. | Satisfied |

---

## 5. Field Trial Protocol Execution Plan

When institutional research ethics committee approval is granted for post-dissertation deployment:
1. **Recruitment:** Recruit 30 secondary school leavers through regional pre-university coaching centres in Lagos and Ibadan.
2. **Task Performance:** Each participant performs 3 standardized evaluation tasks (checking eligibility for a dream course, investigating a borderline profile, and exploring alternatives).
3. **Survey Administration:** Administer the 10-item SUS and 10-item TAM questionnaire immediately following task completion.
4. **Data Aggregation:** Compute mean SUS, standard deviation, and Cronbach's alpha ($\alpha \ge 0.70$) for construct reliability.
