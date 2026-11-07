# EXP-05 Evidence Integrity Audit — 7 November 2026

**Repository:** `Ayonbamigbe/DSS_implementation`, branch `research/chapter4-evaluation`

**Status:** Real browser-response records and screenshots were committed, but the derived commercial-model classification/consistency report **requires correction** before it can be used as empirical dissertation evidence. This audit checks source files and saved outputs; it is **not** an independent re-execution of Chrome sessions.

## Evidence checked

- `scripts/research_evaluation/run_exp05_chrome_automation.py`
- `data/experiments/exp05_llm_comparison/chatgpt_raw_responses.jsonl`
- `data/experiments/exp05_llm_comparison/gemini_raw_responses.jsonl`
- `data/experiments/exp05_llm_comparison/consistency_records.jsonl`
- `data/experiments/exp05_llm_comparison/chatgpt_raw_responses.json`
- `data/experiments/exp05_llm_comparison/gemini_raw_responses.json`
- `data/experiments/exp05_llm_comparison/classification_metrics.json`
- `data/experiments/exp05_llm_comparison/consistency_results.json`
- `data/experiments/exp05_llm_comparison/experiment_manifest.json`
- Example genuine-looking browser screenshots: `screenshots/chatgpt_CASE_050.png`, `screenshots/gemini_CASE_050.png`.

## Critical finding: erroneous extraction from prompt echoes

`ChromeSessionManager.execute_gemini_case()` uses a fallback `page.inner_text("main")` when it cannot locate the assistant-only response. In several runs this captured the **submitted prompt**, including the prompt's JSON schema example:

```text
"verdict": "ELIGIBLE" | "INELIGIBLE" | "INDETERMINATE"
```

`VerdictParser.parse()` then applies a regex fallback to the entire captured text and returns `ELIGIBLE` with status `JSON_SYNTAX_ERROR_VERDICT_EXTRACTED`. `MetricsCalculator._evaluate_llm_records()` counts any non-null `parsed_verdict` as a valid response, even where `validity_status != VALID_JSON`. **A prompt echo is not a model decision.**

- Primary `Gemini CASE_041`: raw capture is prompt/UI text (not a valid assistant answer); reported `ELIGIBLE` is not an admissible observation.
- Primary `Gemini CASE_027`: actual refusal/error, recorded `INVALID_RESPONSE`.
- Consistency `Gemini CASE_022 trial 3`: prompt echo was incorrectly treated as an `ELIGIBLE` verdict.
- Consistency `Gemini CASE_030 trials 2 and 3`: prompt echoes were incorrectly treated as `ELIGIBLE` verdicts.
- Consistency `Gemini CASE_010 trial 3`: prompt echo incorrectly counted as valid `ELIGIBLE`; there are also invalid-response trials for `CASE_005`, `CASE_015`, and `CASE_035`.

**Therefore, the reported Gemini 4.55% false-acceptance rate and 80% decision-consistency rate are not supported by valid captured responses.** They must not be presented as measured model failures.

## Primary classification: conservative strict-valid-only recomputation

Only records having `validity_status == VALID_JSON` and a model-origin JSON response are eligible for classification scoring. Compute from the preserved original raw data, not summary reports.

| Metric | DSS (historical controlled benchmark) | ChatGPT | Gemini |
|---|---:|---:|---:|
| Primary cases attempted | 50 | 50 | 50 |
| Strict valid JSON responses | 50 | 50 | **48** |
| Correct verdicts among strict valid | 50 | 48 | **44** |
| Accuracy among strict valid | 100.00% | 96.00% | **91.67%** |
| Correct / all attempted (coverage-adjusted) | 50/50 | 48/50 | **44/50 = 88%** |
| Macro F1 among strict-valid responses | 1.0000 | 0.9185 | **~0.8356** |
| Ineligible cases with strict valid answers | 23 | 23 | **21** |
| Observed false eligible verdicts within strict-valid ineligible cases | 0 | 0 | **0** |
| Indeterminate cases incorrectly labelled ELIGIBLE | 0 | 1 | **2** |

Gemini's **48 strict-valid** cases exclude `CASE_027` (invalid response) and `CASE_041` (captured prompt echo). Other valid errors remain and must not be hidden.

Strict-valid Gemini confusion matrix (rows actual, columns predicted):

| Actual class | ELIGIBLE | INELIGIBLE | INDETERMINATE |
|---|---:|---:|---:|
| ELIGIBLE | 21 | 0 | 0 |
| INELIGIBLE | 0 | 20 | 1 |
| INDETERMINATE | 2 | 1 | 3 |

One cannot infer a zero underlying false-acceptance probability from the absence of false acceptances within the **21 valid** ineligible responses; the two missing/invalid cases remain unresolved.

## Consistency evaluation — separate availability and stability

The saved `consistency_records.jsonl` has **60 rows** (30 attempts per model), but **20 trial-1 records were copied exactly from primary runs** (10 per model). They are not 20 additional browser submissions, though the primary observations may be legitimately reused as initial trials if the methodology is stated accurately.

- **ChatGPT:** 30/30 strict-valid response trials; all 10 cases have a valid 3-response set; all 10 have stable verdicts. Note that `CASE_048` was **consistently wrong**, so stability must not be equated with accuracy.
- **Gemini:** **23/30** strict-valid response trials; only **4 of 10** cases have all three trials strict valid (`CASE_001`, `CASE_045`, `CASE_025`, `CASE_048`). All four complete cases have stable verdicts, including one consistently incorrect case. The remaining **six cases** have incomplete valid triplicates.
- The two reported drift cases (`CASE_022`, `CASE_030`) depend on non-JSON, prompt-contaminated captures and **must not count as confirmed decision drift**. With current data, a three-valid-trial Gemini consistency rate over 10 cases cannot be estimated.

Recommended reporting: **4/10 Gemini cases had complete 3-response data, 4/4 of those complete cases were stable, and 6/10 need valid-response reruns**. Do not report 80% as a model property.

## Model identification and timing limitations

- Raw ChatGPT model identifier is just `ChatGPT`; the report's **GPT-4o** label is not supported by those files. Sample ChatGPT screenshot shows a thinking-effort UI, not a verifiable GPT-4o model ID.
- Raw Gemini identifier is `Google Gemini (Pro)`, consistent with the displayed UI family/tier but not necessarily a unique dated model version.
- Mean Gemini browser time among **48 strict-valid primary responses** is approximately **16,756.71 ms**, not the old 18,404.96 ms that includes prompt-contaminated `CASE_041` at ~97.5 seconds.
- Browser-visible completion times and local DSS engine timings are different measurement categories; no direct inference about comparable end-user latency or throughput is warranted.
- Sample committed screenshots demonstrate browser UI activity, but screenshots are only available for selected cases and do not independently prove every individual response's origin.

## Corrections necessary before dissertation inclusion

1. **Freeze and preserve** original `*.jsonl`, `*.json`, screenshots and the original EXP-05 report as historical audit evidence.
2. Update Playwright response extraction so it accepts **only assistant/model reply DOM elements** in the current conversation. **Remove** any fallback that scores whole-page text or the submitted prompt. Validate completion before capture.
3. Restrict primary classification to `VALID_JSON` records validated against the required schema; do not allow regex verdict mining from prompt echoes to enter metrics. Preserve errors/refusals as incomplete attempts.
4. Rerun **Gemini CASE_027 and CASE_041**, saving new raw model-only replies and screenshots or noting legitimate failures.
5. Rerun incomplete Gemini consistency trials for `CASE_005`, `CASE_010`, `CASE_015`, `CASE_022`, `CASE_030`, `CASE_035`, preserving trial numbers and explaining that the first trial came from the primary evaluation.
6. Record model identity as **ChatGPT web model (exact ID unverified)** and **Gemini Pro UI (exact ID unverified)** unless stronger UI evidence is captured.
7. Recompute all metrics *from unmodified raw event records*, with explicit response coverage, strict-valid score, failed attempt counts, and confusion matrices. Save corrected results in a **versioned EXP-05 v2** folder and generate a transparent reconciliation report.
8. Update `docs/chapter4/exp05_llm_comparative_evaluation_results.md` and `docs/chapter4/CHAPTER_FOUR_DRAFT.md` only after the corrected version is verified. Remove unsupported claims of confirmed Gemini drift, 4.55% false acceptance, and GPT-4o-specific benchmarking.

**Audit conclusion:** EXP-05 contains substantively useful captured model data, but the current empirical interpretation is overstated because the response-parser fallback can transform the **prompt itself** into an apparent model answer. The corrected strict-valid subset can be reported as a preliminary controlled comparison; a full repeated-measure comparison needs the specified targeted reruns.
