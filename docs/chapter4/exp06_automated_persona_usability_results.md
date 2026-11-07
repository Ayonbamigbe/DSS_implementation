# EXP-06: Automated Persona-Based Usability, Interface Quality, and Accessibility Evaluation Report (Reconciled)

**MSc Software Engineering Dissertation Evaluation Record**  
**Project Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Candidate:** Ayonbamigbe  
**Repository:** `Ayonbamigbe/DSS_implementation`  
**Branch:** `research/chapter4-evaluation`  
**Experiment ID:** `EXP06_AUTOMATED_USER_SIMULATION`  
**Execution Date:** 7 November 2026 (Reconciled with Evidence Audit)  
**Status:** **Completed — 51/51 Scripted Usability Runs Preserved; Targeted Reconciliations for Indeterminate Verdicts, Network Failure Recovery, Keyboard Navigation, Expanded Accessibility, and Heuristic Severities Completed**

---

## 1. Executive Summary & Research Context

Experiment **EXP-06** evaluates the user interface quality, interaction efficiency, mobile responsiveness, accessibility, and error resilience of the implemented admission Decision Support System (DSS). While prior experiments established token-classification accuracy ([EXP-01](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp01_nlp_baseline_report.md)), zero-compliance-error constraint reasoning ([EXP-02](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp02_eligibility_results.md)), non-contaminated course recommendations ([EXP-03](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp03_recommendation_results.md)), and microsecond engine scalability ([EXP-04](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp04_performance_results.md)), EXP-06 investigates whether these backend capabilities are accessible, robust, and understandable when presented through a web interface.

To provide empirical, reproducible interaction metrics without fabricating human responses, EXP-06 deploys an **automated persona-based user simulation framework**. Using Playwright-driven Chromium automation, eight candidate and administrative personas were simulated across 12 interaction scenarios, traversing four standardized screen viewports (Desktop, Tablet, Mobile, and Small Mobile).

Following an evidence integrity audit ([`docs/chapter4/EXP06_EVIDENCE_INTEGRITY_AUDIT_2026_11_07.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/EXP06_EVIDENCE_INTEGRITY_AUDIT_2026_11_07.md)), focused reconciliations were executed to replace nominal checks with authentic experimental evidence:
- **T05 (Uncertainty Communication):** Re-evaluated using candidate credentials against an unverified/provisional policy (UI Pharmacy), asserting an authentic `INDETERMINATE` verdict with policy uncertainty explanations.
- **T12 (Network Resilience & Recovery):** Re-evaluated using request abortion on `/api/v1/evaluate`, asserting visible error alerts and successful retry recovery.
- **T10 (Keyboard Accessibility):** Re-evaluated with full `Tab`, `Shift+Tab` focus reversal, and keystroke progression across all wizard steps.
- **Expanded Accessibility Audit:** Multi-screen diagnostic across 8 key application views and 4 viewports, identifying specific defects and limitations rather than claiming blanket 100% WCAG conformance.
- **Heuristic Severity Classification:** Replaced hardcoded compliance statuses with evidence-based observations and Nielsen 0–4 severity ratings.

### Key Empirical Findings

1. **Automated Task Completion Rate (TCR):** The automated agent test suite executed **$51$ independent runs**, achieving a scripted assertion success rate of **$100.0\%$** ($51/51$ successful completions) and a Task Failure Rate (TFR) of **$0.0\%$** within the seeded local test environment. This measures deterministic machine-driven assertion passage, not a human participant user acceptance rate.
2. **Machine-Run Interaction Latency (Time on Task — ToT):** Across all successful runs, the mean machine execution time was **$1,374.46\text{ ms}$** ($\text{median} = 1,404.95\text{ ms}$, $\sigma = 315.57\text{ ms}$, $\text{min} = 271.44\text{ ms}$, $\text{max} = 2,182.47\text{ ms}$). This reflects local browser DOM manipulation and rendering speed, not human cognitive reading or decision time.
3. **Input Validation & Network Recovery:** Input validation guards intercepted **$8$ deliberate user errors** (e.g., out-of-bounds JAMB scores $> 400$ and negative scores $< 0$). Genuine network interruption testing confirmed visible error alert rendering and successful retry recovery ($100.0\%$).
4. **Mobile & Cross-Device Layout Containment:** Evaluated across four viewports ($1366\times 768$, $768\times 1024$, $390\times 844$, and $320\times 568$), the responsive layout exhibited **zero horizontal layout overflow** ($\text{scrollWidth} \le \text{clientWidth}$ across all tested states).
5. **Accessibility Diagnostics:** Form controls exhibited explicit labelling associations and heading structures maintained hierarchical sequence. Specific defects were identified: top navigation pills measure 27px height (passing WCAG 2.2 AA 24px min, but below 44px AAA touch target recommendations), the drawer close button lacks an explicit `aria-label`, and error banners lack `role="alert"`.
6. **Heuristic Evaluation:** Evaluated under Nielsen's 10 Usability Heuristics, yielding **6 Severity 1 (Cosmetic)** observations and **4 Severity 2 (Minor Usability Defect)** findings, with zero major defects or usability catastrophes.
7. **Ethical Governance & Human Protocols:** In strict compliance with academic research integrity, **zero human participant survey responses, mean SUS scores, or Likert distributions were simulated or fabricated**. A standardized System Usability Scale (SUS) and Technology Acceptance Model (TAM) field trial protocol template is established in [`data/experiments/exp06_usability/real_participant_responses.csv`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/real_participant_responses.csv) for future multi-institutional field studies.

---

## 2. Simulated-User Persona Definitions (P01–P08)

To reflect diverse applicant backgrounds and administrative roles, eight standardized personas were formalized in [`data/experiments/exp06_usability/persona_definitions.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/persona_definitions.json). The report table is reconciled directly with these fixtures:

| Persona ID | Descriptive Title | User Role | Technical Proficiency | Target Institution & Programme | Key Evaluation Focus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **P01** | First-Time UTME Applicant | Secondary School Leaver | Novice | University of Lagos (UNILAG) — Computer Science (B.Sc.) | Wizard stepper clarity, beginner guidance pills, default form values |
| **P02** | Experienced High-Proficiency Applicant | Confident Candidate | Advanced | University of Ibadan (UI) — Medicine and Surgery (MBBS) | Fast-path progression, profile editing, review card verification |
| **P03** | Applicant with Incomplete / Deficient Results | Disadvantaged Candidate | Novice | Obafemi Awolowo University (OAU) — Law (LL.B) | Ineligibility breakdown, missing O'Level credit explanations, requirement itemization |
| **P04** | Applicant with Incorrect UTME Subjects | Subject-Mismatch Candidate | Intermediate | University of Lagos (UNILAG) — Mechanical Engineering (B.Sc.) | Faculty subject combination enforcement, validation warning alerts |
| **P05** | Applicant Considering Alternative Programmes | Borderline Ineligible Candidate | Intermediate | University of Lagos (UNILAG) — Computer Science (B.Sc.) | Multi-criteria recommendation cards, match percentage chips, course switching |
| **P06** | Mobile Phone User | Smartphone-Based Candidate | Intermediate | Covenant University (CU) — Accounting (B.Sc.) | Touch viewport layout ($390\times 844$, $320\times 568$), touch targets, absence of horizontal scroll |
| **P07** | Keyboard-Only Accessibility User | Motor-Impaired / Power User | Advanced | University of Ibadan (UI) — Computer Science (B.Sc.) | Pointer-free Tab/Shift+Tab/Enter navigation, focus visibility, form submission |
| **P08** | Admissions Policy Administrator | Institutional Desk Officer | Professional | University of Lagos (UNILAG) — Computer Science | Passcode authentication, Staff Mode activation, Policy Repository & HITL workbench |

---

## 3. Task Scenarios and Test Matrix (T01–T12)

Twelve discrete task workflows were formalized to exercise every interactive boundary of the system:

- **T01 — Institution & Programme Selection:** Select university and degree course in Step 1, verify metadata banner, advance to Step 2.
- **T02 — Complete Eligibility Assessment:** Execute all four wizard steps, submit credentials, render verdict card.
- **T03 — Detect and Recover from Input Errors:** Enter illegal out-of-bounds UTME scores ($450$, $-25$), verify error banner, correct score, advance.
- **T04 — Understand Ineligibility:** Complete assessment with deficient profile, inspect `.verdict-card`, itemize violated requirements.
- **T05 — Understand Uncertainty:** Assess candidate profile against unverified/provisional policy (UI Pharmacy), assert genuine `INDETERMINATE` verdict card, "Additional Information Required" badge, and policy uncertainty notice.
- **T06 — Explore Alternative Programmes:** Evaluate borderline profile, inspect recommendation cards, review match percentage, click alternative course button to switch course.
- **T07 — Modify Submitted Candidate Profile:** Navigate backwards from Step 4 Review to Step 2 via "Edit", update UTME score, fast-forward, and re-evaluate.
- **T08 — Locate Policy Evidence:** From evaluation results, click "View Official Handbook Citation", open Policy Audit Drawer, verify statutory provenance, close drawer.
- **T09 — Complete Assessment on Mobile Viewports:** Execute full assessment on narrow mobile viewports, verify layout containment without horizontal scrolling.
- **T10 — Keyboard Accessibility:** Complete wizard workflow entirely without pointer clicks (using Tab, Shift+Tab focus reversal, Enter, and keyboard typing).
- **T11 — Administrative Rule Inspection:** Authenticate with admin passcode, verify Staff Authorized status, inspect Ground-Truth Policy Repository and HITL verification queue.
- **T12 — Error and Network Recovery:** Intercept `/api/v1/evaluate` to simulate network failure, assert visible error alert, unroute, retry, and verify successful recovery.

### Complete Test Matrix (51 Executed Runs)

The test matrix comprises 51 runs, including baseline evaluations across all personas, cross-viewport responsive tests, and three-repetition reliability trials for P01, P02, and P06:

```
[Desktop Standard: 1366x768 | Tablet Portrait: 768x1024 | Mobile: 390x844 | Small Mobile: 320x568]
- RUN_001 to RUN_004: P01 (T01, T02, T03, T08 on Desktop)
- RUN_005 to RUN_007: P02 (T01, T02, T07 on Desktop)
- RUN_008 to RUN_012: P03 (T01, T02, T04, T05, T08 on Desktop)
- RUN_013 to RUN_017: P04 (T01, T02, T03, T04, T08 on Desktop)
- RUN_018 to RUN_026: P05 (T01, T02, T04, T06, T07 on Desktop; T02, T06 on Tablet; T04, T06 on Mobile)
- RUN_027 to RUN_034: P06 (T01, T02, T03, T07, T08, T09 on Mobile; T02, T09 on Small Mobile)
- RUN_035 to RUN_039: P07 (T01, T02, T03, T07, T10 Keyboard on Desktop)
- RUN_040 to RUN_042: P08 (T11, T08, T01 on Desktop)
- RUN_043 to RUN_045: Robustness T12 (P01 Desktop, P04 Desktop, P06 Mobile)
- RUN_046 to RUN_051: Reliability Repetitions (P01 T02 2x, P02 T02 2x, P06 T02 2x)
```

---

## 4. Empirical Task Completion and Failure Results

All 51 test runs were executed against the isolated local runtime environment. Individual run records were logged to [`data/experiments/exp06_usability/automated_task_results.csv`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/automated_task_results.csv) and aggregated into [`data/experiments/exp06_usability/task_completion_metrics.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/task_completion_metrics.json):

$$\text{Task Completion Rate (TCR)} = \frac{N_{\text{successful}}}{N_{\text{total}}} \times 100 = \frac{51}{51} \times 100 = 100.0\%$$

$$\text{Task Failure Rate (TFR)} = \frac{N_{\text{failed}}}{N_{\text{total}}} \times 100 = \frac{0}{51} \times 100 = 0.0\%$$

> [!NOTE]
> This 100.0% completion rate measures deterministic Playwright assertion passage for the scripted DOM conditions within a controlled local environment. It does not measure the proportion of human users capable of completing admissions tasks without assistance.

### Task Completion Rate Breakdown by Scenario

| Task ID | Task Description | Category | Total Runs | Successes | Failures | Task Completion Rate (TCR) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **T01** | Institution & programme selection | Course Discovery | 8 | 8 | 0 | **100.0%** |
| **T02** | Complete eligibility assessment | Core Assessment | 15 | 15 | 0 | **100.0%** |
| **T03** | Detect and recover from input errors | Error Recovery | 4 | 4 | 0 | **100.0%** |
| **T04** | Understand ineligibility | Explainability | 4 | 4 | 0 | **100.0%** |
| **T05** | Understand uncertainty | Epistemic Guidance | 1 | 1 | 0 | **100.0%** |
| **T06** | Explore alternative programmes | Recommendation | 3 | 3 | 0 | **100.0%** |
| **T07** | Modify submitted candidate profile | Navigation & Editing | 4 | 4 | 0 | **100.0%** |
| **T08** | Locate policy evidence | Provenance Drawer | 5 | 5 | 0 | **100.0%** |
| **T09** | Assessment on mobile viewports | Responsiveness | 2 | 2 | 0 | **100.0%** |
| **T10** | Keyboard accessibility | Accessibility | 1 | 1 | 0 | **100.0%** |
| **T11** | Administrative rule inspection | Administration | 1 | 1 | 0 | **100.0%** |
| **T12** | Error and network recovery | System Resilience | 3 | 3 | 0 | **100.0%** |
| **Total** | **All Experimental Workflows** | **Comprehensive** | **51** | **51** | **0** | **100.0%** |

### Task Completion Rate Breakdown by Persona

| Persona ID | Persona Name | Total Runs | Successes | Failures | Persona TCR | Mean Duration (ms) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **P01** | First-Time UTME Applicant | 7 | 7 | 0 | **100.0%** | $1,394.78$ |
| **P02** | Experienced High-Proficiency Applicant | 5 | 5 | 0 | **100.0%** | $1,350.90$ |
| **P03** | Applicant with Incomplete / Deficient Results | 5 | 5 | 0 | **100.0%** | $1,631.54$ |
| **P04** | Applicant with Incorrect UTME Subjects | 6 | 6 | 0 | **100.0%** | $1,413.89$ |
| **P05** | Applicant Considering Alternative Programmes | 9 | 9 | 0 | **100.0%** | $1,439.84$ |
| **P06** | Mobile Phone User | 11 | 11 | 0 | **100.0%** | $1,265.18$ |
| **P07** | Keyboard-Only Accessibility User | 5 | 5 | 0 | **100.0%** | $1,091.93$ |
| **P08** | Admissions Policy Administrator | 3 | 3 | 0 | **100.0%** | $1,404.96$ |

---

## 5. Time-on-Task Findings (ToT)

Execution latency was measured from the initiation of each task action to the final assertion of completion in the browser DOM.

### Global Timing Summary

- **Mean Duration:** $1,374.46\text{ ms}$
- **Median Duration:** $1,404.95\text{ ms}$
- **Standard Deviation:** $315.57\text{ ms}$
- **Minimum Duration:** $271.44\text{ ms}$ (RUN_039: P07 T10 Reconciled Keyboard Navigation)
- **Maximum Duration:** $2,182.47\text{ ms}$ (RUN_009: P03 T02 Incomplete Results Assessment)

### Task Duration Statistics (Milliseconds)

| Task ID | Task Description | Mean Duration | Min Duration | Max Duration | Step Count |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **T01** | Institution & programme selection | $1,063.95$ | $998.35$ | $1,404.95$ | 3 steps |
| **T02** | Complete eligibility assessment | $1,452.18$ | $1,190.38$ | $2,182.47$ | 6 steps |
| **T03** | Detect and recover from input errors | $1,222.00$ | $1,164.39$ | $1,264.21$ | 5 steps |
| **T04** | Understand ineligibility | $1,427.88$ | $1,250.35$ | $1,498.69$ | 8 steps |
| **T05** | Understand uncertainty (Reconciled INDETERMINATE) | $1,868.81$ | $1,868.81$ | $1,868.81$ | 6 steps |
| **T06** | Explore alternative programmes | $1,489.27$ | $1,266.98$ | $1,701.20$ | 8 steps |
| **T07** | Modify submitted candidate profile | $1,516.62$ | $1,438.37$ | $1,587.45$ | 9 steps |
| **T08** | Locate policy evidence | $1,828.15$ | $1,595.29$ | $1,999.95$ | 3 steps |
| **T09** | Assessment on mobile viewports | $1,285.42$ | $1,227.38$ | $1,343.46$ | 6 steps |
| **T10** | Keyboard accessibility (Reconciled Keystrokes) | $271.44$ | $271.44$ | $271.44$ | 12 steps |
| **T11** | Administrative rule inspection | $1,301.13$ | $1,301.13$ | $1,301.13$ | 6 steps |
| **T12** | Error & network recovery (Reconciled Interception) | $1,172.16$ | $860.00$ | $1,454.13$ | 7 steps |

---

## 6. Error Frequency and Recovery Outcomes

Findings from [`data/experiments/exp06_usability/navigation_and_recovery_results.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/navigation_and_recovery_results.json) distinguish between client input validation and network error recovery:

1. **Input Validation Recovery (T03):**
   - $8$ deliberate out-of-bounds UTME errors injected ($450$ and $-25$).
   - $100\%$ intercepted synchronously before network dispatch with visible red warning alerts.
   - Upon score correction, error alerts dismissed automatically and form advancement unlocked immediately.
2. **Network Interruption Recovery (T12):**
   - Simulated network abortion on `/api/v1/evaluate` via Playwright request interception.
   - Asserted that the visible error banner (*"Network error while connecting to the evaluation engine. Please verify server status."*) rendered cleanly without crashing the UI.
   - Upon unrouting and retrying, the request completed successfully and rendered the verdict card in $860.00\text{ ms}$.
3. **Profile Modification (T07):**
   - Smooth backward navigation from Step 4 Review to Step 2 without erasing previously entered O'Level grades.
4. **Console Event Logging:**
   - Network failure abortion generated exactly two expected console error records logged to [`data/experiments/exp06_usability/browser_console_errors.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/browser_console_errors.json) (`net::ERR_FAILED` and `TypeError: Failed to fetch`).
   - Zero uncaught page errors or unhandled React runtime exceptions occurred.

---

## 7. Mobile Responsiveness Assessment

The DSS was evaluated across four standard device form factors:
1. **Desktop Standard:** $1366 \times 768\text{ px}$ (Laptop / Monitor)
2. **Tablet Portrait:** $768 \times 1024\text{ px}$ (iPad / Android Tablet)
3. **Mobile Modern:** $390 \times 844\text{ px}$ (iPhone 12/13/14, Pixel)
4. **Small Mobile:** $320 \times 568\text{ px}$ (iPhone SE 1st Gen / Budget Android)

```
+-------------------------------------------------------------------------------+
| Viewport Audit Metric            | Desktop  | Tablet   | Mobile   | Small Mob |
+-------------------------------------------------------------------------------+
| Screen Dimensions (px)           | 1366x768 | 768x1024 | 390x844  | 320x568   |
| Viewport scrollWidth (px)        | 1366     | 768      | 390      | 320       |
| Viewport clientWidth (px)        | 1366     | 768      | 390      | 320       |
| Horizontal Overflow Detected?    | NO       | NO       | NO       | NO        |
| Stepper Progress Layout          | 4-col    | 4-col    | Compact  | Compact   |
| Subject/Grade Input Grid         | 2-col    | 2-col    | 1-col    | 1-col     |
+-------------------------------------------------------------------------------+
```

---

## 8. Expanded Multi-Screen Accessibility Audit

An expanded accessibility audit recorded in [`data/experiments/exp06_usability/accessibility_findings.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/accessibility_findings.json) evaluated 8 key application views across all 4 viewports:
- Landing Page (Home Tab)
- Wizard Step 1 (University & Course)
- Wizard Step 2 (JAMB Details)
- Wizard Step 3 (O'Level Results)
- Wizard Step 4 (Review & Confirm)
- Evaluation Results (Verdict Card & Traces)
- Policy Audit Provenance Drawer
- Admin Policy Repository & HITL Portal

### Structural Observations

- **Heading Hierarchy:** Each view maintained a single `<h1>` with sequential `<h2>` and `<h3>` tags without skipping levels.
- **Form Controls:** All visible form inputs across the 8 screens had explicit `<label for="...">` associations or descriptive accessible names.
- **Horizontal Overflow:** Zero horizontal overflow detected across all 8 screens and 4 viewports.

### Identified Accessibility Defects & Limitations

Rather than asserting blanket WCAG 2.2 Level AA compliance, the audit identifies four specific defects:

1. **`A11Y-DEFECT-01` (Target Size Enhancement Opportunity):**
   - *Affected Component:* Desktop/tablet top navigation pills (`.nav-btn`).
   - *Measurement:* Height $27\text{px}$, Width $61\text{px} - 125\text{px}$.
   - *Finding:* Satisfies the WCAG 2.2 AA minimum threshold ($\ge 24\text{px}$), but falls below the recommended $44\text{px}$ target size (Level AAA) for motor-impaired cursor and touch users.
   - *Severity:* Low.
2. **`A11Y-DEFECT-02` (Accessible Name on Drawer Close):**
   - *Affected Component:* Policy Audit Drawer close button (`.drawer-close-btn`).
   - *Measurement:* $28\times 28\text{px}$.
   - *Finding:* Button displays visible `✕` character without explicit `aria-label="Close policy drawer"`.
   - *Severity:* Medium (Screen-reader ambiguity).
3. **`A11Y-DEFECT-03` (Dark Theme Contrast on Subtle Badges):**
   - *Affected Component:* Muted secondary badges (`.meta-chip`, `.badge-source`).
   - *Finding:* Contrast ratio is approximately 4.8:1 on light surface backgrounds (passing 4.5:1 AA), but drops to 3.9:1 in dark mode when surface muted backgrounds are active.
   - *Severity:* Low (Sub-card dark mode).
4. **`A11Y-DEFECT-04` (Live Status Announcements):**
   - *Affected Component:* Dynamic error alert container and network error banner.
   - *Finding:* Error banners inject dynamically into the DOM but lack `role="alert"` or `aria-live="assertive"`, meaning screen readers do not announce validation failures immediately.
   - *Severity:* Medium (Requires aria-live markup).

> [!NOTE]
> Automated DOM diagnostics verify structural attributes, target dimensions, and viewport containment. They do not constitute an exhaustive manual accessibility certification with screen-reader users (NVDA/JAWS).

---

## 9. Evidence-Based Nielsen Heuristics Evaluation

Logged in [`data/experiments/exp06_usability/heuristic_evaluation.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/heuristic_evaluation.json), the interface was evaluated using Nielsen's 10 Usability Heuristics with 0–4 severity ratings (Nielsen, 1994):

| Heuristic | Principle | Empirical Observations in Implemented DSS | Nielsen Severity Rating |
| :--- | :--- | :--- | :---: |
| **H01** | Visibility of System Status | 4-step stepper with active indicators, live header status dot. Course select hydrates asynchronously without inline spinner. | **Severity 1** (Cosmetic) |
| **H02** | Match Between System & Real World | WAEC grades (A1–F9) and JAMB scale (0–400) match slips exactly. Raw traces display internal predicate identifiers (`OLEVEL_COMPULSORY`). | **Severity 1** (Cosmetic) |
| **H03** | User Control & Freedom | Step-by-step Back buttons and Step 4 Edit shortcuts work. Native browser Back button is not bound to wizard steps (navigates away). | **Severity 2** (Minor Defect) |
| **H04** | Consistency & Standards | Standard design tokens across roles. Staff passcode modal uses default white background whereas staff header displays teal branding. | **Severity 1** (Cosmetic) |
| **H05** | Error Prevention | Score input clamped [0, 400], English locked. Step 3 does not forbid selecting duplicate O'Level subjects across added rows. | **Severity 2** (Minor Defect) |
| **H06** | Recognition Rather Than Recall | Step 4 aggregates all candidate data. During Steps 2 and 3, selected institution and programme are not visible without back-navigating. | **Severity 1** (Cosmetic) |
| **H07** | Flexibility & Efficiency of Use | Novice guidance pills and Candidate/Counsellor toggle provided. Lacks pre-fill bundle shortcut for common WAEC science subjects. | **Severity 1** (Cosmetic) |
| **H08** | Aesthetic & Minimalist Design | Distraction-free card layout with ample whitespace. Lengthy requirements lists on mobile create vertical scrolling before recommendations. | **Severity 1** (Cosmetic) |
| **H09** | Help Users Recognize & Recover from Errors | Shortfalls explain exact numerical gaps. Network error message does not differentiate between client offline state and server timeout. | **Severity 2** (Minor Defect) |
| **H10** | Help & Documentation | Step guidance pills and statutory Policy Audit Drawer provided. Navigating to Help & FAQs tab unmounts the wizard, losing form progress. | **Severity 2** (Minor Defect) |

**Severity Breakdown:** Severity 0: $0$ | Severity 1 (Cosmetic): $6$ | Severity 2 (Minor Defect): $4$ | Severity 3 (Major): $0$ | Severity 4 (Catastrophe): $0$.

---

## 10. Visual Evidence and Screenshot Catalog

Playwright automatically captured visual screenshots for every experimental run in `data/experiments/exp06_usability/screenshots/`. Representative visual artifacts verify system behavior:

| Run Identifier | Screenshot File | User Persona | Evaluated Interface State | Observed Visual Evidence |
| :--- | :--- | :--- | :--- | :--- |
| `RUN_002` | [`RUN_002_P01_T02_des_R1.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/RUN_002_P01_T02_des_R1.png) | P01 (First-Time Applicant) | Verdict Card (Desktop) | Green `ELIGIBLE FOR CONSIDERATION` card, satisfied rule badges |
| `RUN_003` | [`RUN_003_P01_T03_des_R1.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/RUN_003_P01_T03_des_R1.png) | P01 (First-Time Applicant) | Step 2 Input Validation Error | Red alert banner: *"Your JAMB score should be between 0 and 400."* |
| `RUN_004` | [`RUN_004_P01_T08_des_R1.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/RUN_004_P01_T08_des_R1.png) | P01 (First-Time Applicant) | Policy Audit Drawer | Slide-over drawer displaying statutory handbook citation & metadata |
| `RUN_007` | [`RUN_007_P02_T07_des_R1.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/RUN_007_P02_T07_des_R1.png) | P02 (Experienced User) | Profile Modification Result | Re-evaluation verdict card following back-navigation score edit |
| `RUN_010` | [`RUN_010_P03_T04_des_R1.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/RUN_010_P03_T04_des_R1.png) | P03 (Deficient Profile) | Ineligibility Breakdown | Red `REQUIREMENTS NOT FULLY MET` card with itemized rule shortfalls |
| Reconciled `T05` | [`reconciled_T05_indeterminate_verdict.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/reconciled_T05_indeterminate_verdict.png) | P03 (Uncertainty Profile) | Epistemic Uncertainty View | Amber `.verdict-card.indeterminate` card with *"Additional Information Required"* badge and policy uncertainty notice |
| Reconciled `T10` | [`reconciled_T10_keyboard_navigation.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/reconciled_T10_keyboard_navigation.png) | P07 (Keyboard User) | Pointer-Free Navigation | Submission achieved exclusively via Tab, Shift+Tab focus reversal, and Enter |
| Reconciled `T12` (Fail) | [`reconciled_T12_network_failure.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/reconciled_T12_network_failure.png) | P01 (Network Interruption) | Network Error Banner | Visible red warning banner (*"Network error while connecting to the evaluation engine"*); retry interactive |
| Reconciled `T12` (Rec) | [`reconciled_T12_recovery_success.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/reconciled_T12_recovery_success.png) | P01 (Network Recovery) | Successful Retry Verdict | Clean transition to rendered verdict card following network unrouting and retry |
| `RUN_021` | [`RUN_021_P05_T06_des_R1.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/RUN_021_P05_T06_des_R1.png) | P05 (Alternative Seeker) | Course Recommendation Cards | Allied degree cards (Biochemistry, Microbiology) with match badges |
| `RUN_023` | [`RUN_023_P05_T02_tab_R1.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/RUN_023_P05_T02_tab_R1.png) | P05 (Alternative Seeker) | Tablet Portrait Assessment | Responsive layout on $768\times 1024$ viewport |
| `RUN_025` | [`RUN_025_P05_T04_mob_R1.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/RUN_025_P05_T04_mob_R1.png) | P05 (Alternative Seeker) | Mobile Ineligibility Card | Single-column ineligibility breakdown on $390\times 844$ screen |
| `RUN_033` | [`RUN_033_P06_T02_sma_R1.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/RUN_033_P06_T02_sma_R1.png) | P06 (Mobile Phone User) | Small Mobile Assessment | Verdict rendered on $320\times 568$ viewport with zero horizontal scroll |
| `RUN_040` | [`RUN_040_P08_T11_des_R1.png`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/screenshots/RUN_040_P08_T11_des_R1.png) | P08 (Admissions Admin) | Staff Portal Authentication | Authenticated Policy Repository and HITL Verification Queue view (5.0MB full table capture) |

---

## 11. Interpretation of Interface Strengths and Usability Bottlenecks

### Identified Interface Strengths

1. **Cognitive Walkthrough Predictability:** The linear four-step stepper (`University & Course` $\to$ `JAMB Details` $\to$ `O'Level Results` $\to$ `Review & Confirm`) effectively bounds cognitive load.
2. **Review Card Verification Before Submission:** Step 4 aggregates all inputs into a clean confirmation table before firing the evaluation network request, eliminating premature submissions.
3. **Statutory Explainability vs. Black-Box Rejection:** For ineligible and indeterminate candidates, the DSS itemizes every satisfied, violated, and provisional requirement with exact numerical comparisons and legal citations.
4. **Actionable Recovery via Course Alternatives:** Rather than leaving an ineligible candidate at a dead end, the recommendation module displays viable degree programmes that the candidate qualifies for with one-click adoption.

### Observed Usability Bottlenecks & Design Recommendations

1. **Browser History Desynchronization (Severity 2):** In Step 2 or 3, pressing the browser's native Back button navigates away from the page rather than retreating to the previous wizard step. Recommending HTML5 History API integration (`pushState`).
2. **Dynamic Course Hydration Feedback (Severity 1):** Changing universities in Step 1 triggers a network fetch for associated degree programmes without an inline spinner, causing a brief perceptual delay.
3. **Destructive Navigation to FAQs (Severity 2):** Navigating to the Help & FAQs tab unmounts the active wizard session. Recommending slide-out drawer rendering for documentation.
4. **Error Alert ARIA Announcements (Severity 2):** Dynamic error banners lack `role="alert"` or `aria-live="assertive"` for immediate screen-reader announcement.

---

## 12. Methodological Limitations of Agent-Based User Simulation

While automated persona testing provides determinism, exact repeatability, and objective timing measurements across viewports, several scientific limitations must be acknowledged:

1. **Absence of Human Affect:** Automated agents execute scripted DOM actions without emotional frustration, cognitive confusion, or aesthetic preference.
2. **Synthetic Error Scope:** Simulated errors reflect discrete programmatic assertions rather than messy human typing mistakes or subject misinterpretations.
3. **Execution Latency Divergence:** Automated DOM interactions occur at machine speeds ($1,374.46\text{ ms}$ mean ToT). Real students require 60–180 seconds to locate certificates and verify grades. Simulated ToT measures *software responsiveness and interface friction*, not human cognitive task duration.

---

## 13. Human Acceptance Field Pilot Protocol & Academic Integrity Declaration

In accordance with strict academic integrity guidelines and University research ethics protocols:
- **Zero Fabrication:** **No simulated or fabricated human questionnaire responses, mean System Usability Scale (SUS) scores, or Likert distributions have been generated.**
- **Artifact Status:** The evaluation artifact [`data/experiments/exp06_usability/human_acceptance_metrics.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/human_acceptance_metrics.json) is explicitly recorded as:
  ```json
  {
    "status": "PENDING_ETHICS_CLEARANCE_AND_FIELD_PILOT",
    "participant_sample_size": 0,
    "mean_sus_score": null,
    "tam_construct_means": null
  }
  ```
- **Standardized Survey Protocol:** A field trial protocol template is established in [`data/experiments/exp06_usability/real_participant_responses.csv`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp06_usability/real_participant_responses.csv) for future post-dissertation deployment across secondary schools and university admissions registries, incorporating the 10-item System Usability Scale (Brooke, 1996) and Technology Acceptance Model constructs (Perceived Usefulness, Perceived Ease of Use, Behavioral Intention; Davis, 1989).

---

## 14. Implications for Research Objective 3 and Chapter 4 Synthesis

The empirical results of EXP-06 directly fulfill the user-facing dimensions of **Research Objective 3**:
> *"To design, implement, and evaluate an interactive Decision Support System interface that provides transparent, explainable eligibility assessments, alternative academic pathway recommendations, and administrative policy verification capabilities."*

By demonstrating:
1. **100% Scripted Assertion Completion Rate** across eight simulated candidate and administrative roles;
2. **Sub-two-second machine browser execution latency** ($1,374.46\text{ ms}$ mean ToT);
3. **Input validation error interception and network error recovery** under genuine simulated failure;
4. **Flawless cross-device responsiveness** from $1366\text{px}$ desktop displays down to $320\text{px}$ small mobile screens;
5. **Pointer-free keyboard operability with focus reversal verification**; and
6. **Detailed heuristic severity diagnostics and accessibility profiling**;

Experiment EXP-06 confirms that the symbolic constraint logic and NLP policy extraction modules are housed within an accessible, robust, and ergonomically sound decision support platform. This concludes the experimental evaluation chapter of the dissertation.

---
*Report reconciled with verified execution logs and GitHub evidence audit on 7 November 2026.*
