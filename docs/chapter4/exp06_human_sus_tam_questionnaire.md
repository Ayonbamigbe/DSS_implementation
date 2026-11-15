# EXP-06 Human-Participant Questionnaire (SUS + TAM-informed)

**Study:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission

**Purpose:** Collect genuine adult users' perceived usability, usefulness, ease of use, trust and intention to use after they have tried the DSS. A research prototype is not an official university admission decision.

**Eligibility and voluntary consent:** Only people aged 18 or older should complete this standard adult survey; participation is voluntary. Do not record names, emails, passwords, student IDs or real grades. Ask for consent and filter out non-consenting/ineligible entries. Results must be reported as genuine human observations only.

## A. About your experience

- Anonymous participant code (optional): ______________
- Role: Prospective applicant (18+) / current university student / counsellor / admission staff / other adult
- Device: smartphone / laptop or desktop / tablet
- Familiarity with admission requirements: beginner / some experience / experienced

## B. Attempt these tasks using fictional sample credentials

For each task mark: Completed independently / Completed with help / Partly completed / Could not complete / Not attempted.

1. Select institution and programme, enter a fictional UTME/O'Level profile, and check eligibility.
2. Find the verdict explanation and any displayed policy/source information.
3. Change a candidate detail or inspect suggested alternatives.

## C. Standard System Usability Scale (SUS)

Answer **all 10** using the same 5-point scale: 1 Strongly disagree; 2 Disagree; 3 Neutral; 4 Agree; 5 Strongly agree.

1. I think that I would like to use this system frequently.
2. I found the system unnecessarily complex.
3. I thought the system was easy to use.
4. I think that I would need the support of a technical person to be able to use this system.
5. I found the various functions in this system were well integrated.
6. I thought there was too much inconsistency in this system.
7. I would imagine that most people would learn to use this system very quickly.
8. I found the system very cumbersome to use.
9. I felt very confident using the system.
10. I needed to learn a lot of things before I could get going with this system.

## D. TAM-informed acceptance and trust items

Same 1–5 scale. Mark **N/A** where the referenced feature was not seen. These are *project-adapted items*, not the original validated Davis instrument.

- **PU1.** The DSS helps me check the stated admission requirements efficiently.
- **PU2.** The alternative-programme suggestions would help me explore suitable courses.
- **PU3.** Using the DSS would reduce the time I spend searching through admission guidelines.
- **PEOU1.** Entering UTME and O'Level details into the DSS is straightforward.
- **PEOU2.** It is easy to move between the assessment steps and the results.
- **TR1.** The explanations help me understand why the DSS gave its verdict.
- **TR2.** The displayed policy references make it easier to check the basis of a verdict.
- **TR3.** The interface makes it clear when a requirement cannot be verified or information is missing.
- **BI1.** I would consider using this DSS for admission guidance before making an application decision.

**Subscales:** PU1–PU3 = perceived usefulness; PEOU1–2 = ease of use; TR1–3 = transparency/trust; BI1 = intention to use.

## E. Optional feedback

1. What did you find easiest or most helpful?
2. What was confusing, difficult or missing?
3. What one change would improve the DSS most?

## Researcher-only scoring and interpretation

Calculate SUS for **complete genuine human responses only**: for odd SUS items, contribution = response − 1; for even items, contribution = 5 − response. Sum all ten contributions and multiply by **2.5**. The score ranges 0–100 points, **not a percentage**. Analyse TAM construct means from applicable non-N/A responses; report sample size separately for every construct.

**Never count Playwright personas, bots or researcher test submissions as real participants.** Do not assert user acceptance when no real respondent data exist. Use the empty `data/experiments/exp06_usability/real_participant_responses.csv` only after actual eligible adult responses are collected.

**Sources:** Brooke, J. (1996), *SUS: A quick and dirty usability scale*. In *Usability Evaluation in Industry* (pp. 189–194). https://doi.org/10.1201/9781498710411 ; Davis, F. D. (1989), *Perceived usefulness, perceived ease of use, and user acceptance of information technology*, MIS Quarterly, 13(3), 319–340. https://doi.org/10.2307/249008 .

## F. Google Forms Deployment & Live Analysis Integration

To deploy this questionnaire to Google Forms and link it back to the research repository:

1. **Deploy to Google Forms (Takes ~15 seconds):**
   - Open [script.google.com](https://script.google.com).
   - Click **+ New project**.
   - Copy and paste the script from [`scripts/research_evaluation/Create_DSS_Google_Form.gs`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/scripts/research_evaluation/Create_DSS_Google_Form.gs) (or [`docs/chapter4/Create_DSS_Google_Form.gs`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/Create_DSS_Google_Form.gs)).
   - Click **Save**, then click **Run** (`createDSSGoogleForm`).
   - Review permissions (Google Drive / Form creation authorization).
   - In the Execution Log, copy:
     - **Public Respondent URL:** Share this link with human participants.
     - **Direct CSV Export URL:** Connects directly to the repository analysis script.

2. **Automated Analysis & Sync:**
   To pull responses directly from Google Sheets and compute all SUS & TAM metrics:
   ```bash
   .venv/bin/python scripts/research_evaluation/sync_and_analyse_user_study.py \
       --url "https://docs.google.com/spreadsheets/d/<SPREADSHEET_ID>/export?format=csv" \
       --generate-plots
   ```
   Alternatively, if you download the responses CSV from Google Forms:
   ```bash
   .venv/bin/python scripts/research_evaluation/sync_and_analyse_user_study.py \
       --csv path/to/downloaded_responses.csv \
       --generate-plots
   ```

3. **Generated Evidence Artifacts:**
   The sync script automatically generates:
   - Clean, standardized dataset: `data/experiments/exp06_usability/real_participant_responses.csv`
   - Verified metric JSON: `data/experiments/exp06_usability/human_acceptance_metrics.json`
   - Detailed academic report: `docs/chapter4/exp06_real_user_study_results.md`
   - High-resolution distribution figures: `docs/dissertation/final/figures/fig4_real_sus_distribution.png` and `fig4_real_tam_constructs.png`
