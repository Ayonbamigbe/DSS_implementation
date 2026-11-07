# EXP-05 V2 Reconciliation Changelog & Audit Manifest

**Generated Date:** 2026-11-07T12:47:25.720101+00:00
**Reference Audit Document:** `docs/chapter4/EXP05_EVIDENCE_INTEGRITY_AUDIT_2026_11_07.md`

## Summary of Evidence Integrity Actions

1. **Historical Evidence Preserved:** The original EXP-05 dataset remains frozen under `data/experiments/exp05_llm_comparison/` as primary historical audit evidence.
2. **Strict Verdict Parser Enforced:** `VerdictParser` was updated to require schema-conforming JSON (`validity_status == 'VALID_JSON'`). Any regex mining from prompt schema examples or unstructured text was strictly eliminated.
3. **DOM Selector Guard:** Fallback to `page.inner_text('main')` was eliminated to prevent accidental capture of submitted prompts when assistant streaming takes longer than expected.
4. **Model Identifiers Corrected:** Model labels were conservatively updated to `ChatGPT (Web UI, exact version unverified)` and `Google Gemini (Web UI, exact snapshot unverified)` in accordance with academic reporting standards.
5. **Excluded Defective Primary Records:**
   - `CASE_027` (Gemini): Transient refusal ('I encountered an error...') marked `INVALID_RESPONSE` in v1.
   - `CASE_041` (Gemini): Prompt echo captured during timeout; falsely parsed as ELIGIBLE in v1.
6. **Excluded Incomplete Consistency Trials (7 trials):**
   - `CASE_005` Trial 3: Transient error response in v1.
   - `CASE_010` Trial 3: Prompt echo in v1.
   - `CASE_015` Trial 3: Transient error response in v1.
   - `CASE_022` Trial 3: Prompt echo in v1.
   - `CASE_030` Trials 2 & 3: Prompt echoes in v1.
   - `CASE_035` Trial 2: Transient refusal in v1.
7. **Live Targeted Reruns:** All 2 primary cases and 7 consistency trials are executed via authenticated Chrome sessions to establish genuine model decisions and complete 3-trial triplicates.
