# Admission Policy Review — Open Directly from GitHub / Antigravity

These files were added so you do **not** need to download artifacts from ChatGPT.

## Files
- `policy_review_50.csv`: 50 passages with official-URL claims, entity spans, formalized draft rules, blank independent expert fields and researcher review columns.
- `../../../../scripts/research_evaluation/chrome_policy_audit.py`: Chrome/Chromium evidence checker.

## Google Sheets without ChatGPT downloads
1. In Antigravity, open `docs/chapter4/reviewer_access/policy_review_50.csv`.
2. Copy its data or locate the file using your computer's file manager.
3. Open https://sheets.new, then **File > Import > Upload** and select the local CSV. Choose *Replace current sheet*.
4. The result is stored in your Google Drive. Use *Share* to copy your own Google Sheets URL.

## Chrome evidence capture
From the repository root:
```bash
python -m pip install playwright
python -m playwright install chromium
python scripts/research_evaluation/chrome_policy_audit.py --headed --limit 3
python scripts/research_evaluation/chrome_policy_audit.py --headed
```
Results appear in `docs/chapter4/reviewer_access/chrome_check_results.csv`. Screenshots and HTML text snapshots appear under `evidence/`. Run this in your local environment; no automation has been executed on your behalf.

**Important:** A successful URL load or text match is not proof that a policy rule is valid, and must not be called independent human expert approval. Human review columns are intentionally blank/pending. Existing claims from the prior provenance audit are labelled *not verified*.
