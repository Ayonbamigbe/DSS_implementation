# EXP-06 Post-Reconciliation Evidence Audit — 7 November 2026

**Scope:** Independent reading and cross-check of committed experiment code, CSV/JSON results and four targeted screenshots on `research/chapter4-evaluation`. The browser experiments were not re-executed by this audit.

## Supported outcomes

- **51/51** scripted Playwright task rows have `SUCCESS` status. Reconciled mean machine-run duration **1,374.46 ms**, median **1,404.95 ms**. These are automated browser interaction times **not human time-on-task**.
- Eight scripted personas, 12 task types and four viewport sizes are represented.
- `reconciled_T05_indeterminate_verdict.png` shows a UI Pharmacy result with **ADDITIONAL INFORMATION REQUIRED** and provisional policy warnings; the specific T05 uncertainty scenario was genuinely improved.
- `reconciled_T12_network_failure.png` and `reconciled_T12_recovery_success.png` show a visible network-error banner and later successful evaluation. The reconciliation runner uses Playwright `page.route("**/api/v1/evaluate", ...abort...)` and then removes the route to retry. **One** T12 scenario was genuinely tested with an injected failure; the two other original T12 records remain ordinary successful assessment flows. Do not claim 3/3 independently injected network failures.
- The revised T10 handler exercises Tab, Shift+Tab, keyboard typing and Enter, and shows a rendered verdict. **However**, institution/programme selections are still made with Playwright `select_option()`, and Step 3 O'Level values rely on existing defaults. It is not a complete all-fields, no-programmatic-input keyboard-only test.
- `real_participant_responses.csv` contains only headers; `human_acceptance_metrics.json` has `participant_sample_size=0`. The automated testing does **not** establish SUS or TAM results.

## Critical inconsistency: accessibility report versus raw JSON

`data/experiments/exp06_usability/accessibility_findings.json` has **32 planned screen × viewport observations**: **29 completed DOM scans** and **3 admin-portal timeouts** on tablet, mobile and small mobile.

Across 29 completed scans, aggregated recorded form-control metrics are:
- `form_controls_total`: **73**
- `form_controls_labelled`: **16**
- **57 controls not counted as labelled by the audit's own method**

Examples: on each viewport, Wizard Step 2 lists **1/5** labelled controls and Step 3 **1/11**; desktop admin portal lists **0/1**. The written report's claim of **100% form control labelling** contradicts these saved measurements. This may reflect genuine missing accessible names **or limitations in the custom DOM inspector**; do not claim all 57 are proven accessibility violations without examining actual computed accessible names with axe-core/manual inspection.

The raw audit recorded **126 instances** where interactive elements measured less than 24px in one dimension across the repeated screen/viewport scans. These are **flagged measurements, not 126 necessarily distinct WCAG failures** because elements recur across views and WCAG 2.5.8 allows specific exceptions. Examine actual targets and spacing before classifying violations.

The 29 successfully captured screens reported no root-level horizontal overflow. This does not establish full WCAG AA conformance or prove every component is visible.

The `admin_portal` accessibility step timed out on three of four viewports. These failures must be disclosed rather than counted as completed accessibility coverage.

## Further limitations in supporting artifacts

- The old full-run CSV still links to `data/experiments/exp06_usability/traces/*.zip`, but sampled trace ZIPs were not accessible in GitHub. Reconciliation produced screenshots for T05/T10/T12 but did not restore the original full trace archive.
- The historical admin `RUN_040_P08_T11_des_R1.png` returns empty content from GitHub. Do not cite it as a viewable screenshot; recover it locally or provide another valid source.
- `browser_console_errors.json` records two console error messages from the intentional network abort and zero page exceptions. Report expected simulated error messages separately from unexpected console errors.
- The severity ratings in `heuristic_evaluation.json` are a **researcher-authored ten-item inspection rubric** populated by `run_evidence_based_heuristic_evaluation()`; they are not independent expert ratings or automatically discovered failures. Treat the results as *researcher-led heuristic assessment* with recommended changes, and verify any particularly consequential defect in a targeted check.
- Some controlled fixtures change selected DB rules to `VERIFIED` for testing. Do not present this as external university source validation.

## Most defensible dissertation claims today

1. The implemented UI successfully completed **51/51 scripted browser assertions** in the tested, seeded local configuration.
2. The updated average automated duration was **1.374 s** per heterogeneous scripted task (not end-user perceived task time).
3. Four score-entry correction scenarios and one genuine API-abort/retry scenario demonstrate limited error-handling behaviours.
4. A dedicated provisional-rule case visibly produces an indeterminate result with an explanation.
5. Automation documented responsive viewports, keyboard navigation elements and accessibility issues, **not blanket WCAG 2.2 AA compliance**.
6. Ten researcher-authored heuristic observations identified 6 cosmetic and 4 minor items; these are neither independent ratings nor automated usability scores.
7. No actual participant user-acceptance or SUS/TAM score is available.

**Next actions before final Chapter Four:** Correct the report's false 100% form-labelling claim; state only one network-abort scenario; qualify keyboard coverage; disclose the three admin timeouts; fix or clearly exclude missing trace and admin screenshot citations. If the university specifically requires *human user acceptance*, recruit and collect genuine volunteer responses separately rather than presenting personas as human participants.
