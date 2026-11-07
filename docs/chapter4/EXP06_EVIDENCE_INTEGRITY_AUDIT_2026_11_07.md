# EXP-06 Evidence Integrity Audit — 7 November 2026

**Basis:** `scripts/research_evaluation/run_exp06_automated_usability.py`, `data/experiments/exp06_usability/`, `docs/chapter4/exp06_automated_persona_usability_results.md`. This is a GitHub source-and-artifact audit, not an independent replay of all Chrome tests.

## Findings supported by recorded evidence

- The repository contains a Playwright runner using the actual Next.js interface and a separately launched FastAPI test backend with an isolated SQLite copy.
- `automated_task_results.csv` contains **51 rows**: all **51 marked SUCCESS**. Independent recalculation from the rows gives **mean recorded duration 1,404.1178 ms** (reported 1,404.12 ms), median **1,437.45 ms**, range **998.35–2,182.47 ms**, **8 deliberate input validation errors**, and mean **5.7255 script-labelled steps**. The descriptive summary arithmetic is consistent.
- The 51 checks span eight scripted personas, 12 task IDs and four viewports; 15 checks concern the four-step eligibility assessment. Three additional repeat tasks were run twice each (nine observations counting the first runs).
- Sample screenshots `RUN_002_P01_T02_des_R1.png`, `RUN_009_P03_T02_des_R1.png`, and `RUN_051_P06_T02_mob_R3.png` visibly show actual candidate-facing forms, credentials, verdict cards and rule explanations. This supports that substantive browser interactions occurred, while not independently validating every task.
- `real_participant_responses.csv` contains a **header only** and `human_acceptance_metrics.json` explicitly records **participant_sample_size: 0**, with SUS and TAM results null. No genuine human acceptance score has been measured.

## Material report-to-evidence discrepancies

### 1. Reported task completion versus true construct measured

`TCR = 51/51 = 100%` measures **scripted assertion success** for the specific checked selectors/conditions, not the proportion of human users able to complete a task. Do not call this a participant user acceptance rate. The 1.404 s mean is **machine-driven Playwright time-on-task in a local test environment**, not human time to complete admission evaluation.

### 2. Persona descriptions do not match the actual fixtures

`persona_definitions.json` defines **P01 = UNILAG Computer Science**, **P02 = UI Medicine & Surgery**, and **P03 = OAU Law**. The report table instead identifies P01 as UI Medicine, P02 as UI Computer Science, and P03 as UNIBEN Mechanical Engineering. Correct the report from the committed persona definitions rather than altering historical logs.

### 3. T05 did not evaluate the intended INDETERMINATE flow

The only `T05` task (`RUN_011_P03_T05_des_R1`) reported **REQUIREMENTS NOT FULLY MET** rather than an indeterminate outcome. The handler only checks that some `.req-source` elements exist. It does not assert an indeterminate verdict or test whether the missing-information message is understood. Accordingly `T05` cannot substantiate successful uncertainty communication.

### 4. T12 does not test recovery from a simulated network failure

`run_task_t12()` runs a normal eligibility evaluation to completion and returns `recovery_success=True` without intercepting, delaying, disconnecting or failing any request. Thus **7/7 recovery evaluations** includes three T12 nominal happy-path runs, and is not evidence of network error recovery. Four T03 invalid-score correction tasks are supported by dedicated assertions. Revise metrics to distinguish **input validation recovery** from **network/server recovery not yet tested**.

### 5. Keyboard test does not establish fully keyboard-only completion

`run_task_t10()` uses Playwright `page.select_option()`, `page.focus()` and `.fill()` programmatic DOM interactions; it does not traverse all fields using actual Tab/Shift+Tab and type/select all O'Level grade inputs. Although `page.keyboard.press("Enter")` is exercised, do not call this complete keyboard-only accessibility validation. Test real keyboard sequences separately.

### 6. WCAG/heuristic compliance is overstated

`accessibility_findings.json` records **four controls below 24 px on desktop and four on tablet**; its own Boolean `wcag_22_aa_compliance` is **false for desktop and tablet**. The audited mobile and small-mobile initial wizard views had no sub-24px controls and no document-level horizontal overflow. Those limited checks do not establish full WCAG 2.2 AA compliance, even on mobile.

The form-control audit inspects **only two inputs on the then-visible wizard step**, not every field across all four steps or all pages. The code uses custom DOM checks, not a completed axe-core audit or manual WCAG assessment.

`run_heuristic_evaluation()` creates a list of ten dicts with `compliance_status: "COMPLIANT"` **hardcoded before testing**. Hence `10/10` is a declaration in code, not ten independently scored usability observations. Reclassify as an **implementation feature checklist**, remove the percent-compliance claim, and record actual evidence/defects by heuristic.

### 7. Incomplete evidence exports

The CSV references 51 Playwright trace ZIP paths; sampled trace files for `RUN_002`, `RUN_009`, `RUN_040` and `RUN_051` were **not found on the GitHub branch**. They might remain available locally, but are not currently verifiable from the repo.

The recorded admin `RUN_040_P08_T11_des_R1.png` returns **zero base64 content** from GitHub while `automated_task_results.csv` reports **one console error** for the run. Check the original artifact, commit a nonempty screenshot and record the console error type rather than claiming zero browser errors.

### 8. Controlled-fixture authority is not genuine policy validation

The test runner explicitly sets selected `admission_rules.verification_status = 'VERIFIED'` in the isolated test database to exercise candidate UI flows. This is acceptable for a **controlled software fixture** only. It is not independent verification of the exact university requirements displayed in the screenshots.

## Correct, defensible interpretation at present

- **Automated interface regression:** 51/51 scripted task assertions passed in the saved run; 0 failures were recorded. This validates a particular set of deterministic machine interactions with a seeded local environment.
- **Machine-run time-on-task:** mean 1.404 s across task types, not a human usability duration.
- **Input validation:** 8 deliberate out-of-range score errors were rejected in four T03 scenarios with corrected scores accepted.
- **Responsive layout:** initial wizard views showed no document-level horizontal overflow at the four tested sizes; this is not full responsive/accessibility certification.
- **Heuristics:** interface features are documented, but 10/10 scored compliance has **not been independently measured**.
- **User acceptance:** 0 human respondents; SUS/TAM scores unavailable.

## Targeted corrections before Chapter Four

1. Preserve the original raw CSV/JSON/screenshots; produce `exp06_v2` with corrected, accurately named outcomes and clear denominators.
2. Run a **true INDETERMINATE** case, asserting both the verdict and the displayed missing/uncertain information.
3. Perform actual browser network-failure injection (Playwright `page.route()` or temporary backend outage) and verify visible error/retry/recovery behaviour. Do not conflate this with score validation.
4. Run full keyboard-only navigation using Tab/Shift+Tab and real keystrokes from entry to result, and record any blocker.
5. Run an accessibility checker across **every wizard step and results panel** plus manual exception-aware review. Report defects; do not assert blanket WCAG conformity.
6. Capture actual heuristic observation records, with severity and supporting screenshot; remove unconditional `COMPLIANT` scores.
7. Export nonempty screenshots and Playwright traces for the test cases being cited. Report any console/page errors.
8. Correct persona identities in the narrative. Retain explicit distinction between scripted agent task completion and **human** SUS/TAM acceptance scores; do not create fake responses.
9. For actual user acceptance, conduct a small real participant study using the prepared, empty survey instrument (subject to your institution's applicable procedures). Keep it separate from this automation.

**Audit verdict:** EXP-06 **has genuine automated browser-based interaction evidence**, but the current written 100% heuristic/WCAG/recovery claims are not supported by the underlying checks. Report only the supported regression metrics until the targeted checks are done.
