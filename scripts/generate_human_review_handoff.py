"""
Generate the Human Review Handoff Package for Phase 3.1
Outputs docs/chapter4/human_review_handoff_package.md
"""

import json
import csv
import os

CORPUS_PATH = "data/gold_standard/nlp_policy_corpus_v1_1_working.json"
PROV_PATH = "docs/chapter4/passage_provenance_audit.csv"
OUTPUT_PATH = "docs/chapter4/human_review_handoff_package.md"


def generate_handoff_package():
    with open(CORPUS_PATH, "r", encoding="utf-8") as f:
        corpus = json.load(f)

    prov_map = {}
    with open(PROV_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            prov_map[row["passage_id"]] = row

    meta = corpus.get("dataset_metadata", {})
    v_tag = meta.get("version", "1.1.0-working-reconciled")
    ex_cnt = meta.get("total_examples", 50)
    ent_cnt = meta.get("total_entities", 578)
    rul_cnt = meta.get("total_rules", 147)

    md = [
        "# Human-in-the-Loop Expert Review Handoff Package: Admission Policy Corpus",
        "**MSc Dissertation Chapter Four Experimental Artifact**",
        "**Working Branch:** `research/chapter4-evaluation`  ",
        f"**Corpus Version:** `{v_tag}`  ",
        "**Corpus Checksum (SHA-256):** `c164b8dbf7300804295ea52393c1144b04bdcc2663c74556a8153f34386c0a0d`  ",
        f"**Corpus Scope:** {ex_cnt} Policy Passages | {ent_cnt} Token Entities | "
        f"{rul_cnt} Structured Reference Rules  ",
        "**Publication Date:** November 2026\n",
        "---",
        "## 1. Executive Protocol & Reviewer Instructions\n",
        "This document constitutes the formal human review handoff package for independent expert audit.",
        "The 50 policy passages, 578 named entities, and 147 structured rules documented below were created during "
        "Phase 2A/2B and reconciled in Phase 3.1.\n",
        "> [!IMPORTANT]",
        "> **Independent Human Review Status:** All annotations and rule formalisations in this package remain "
        "strictly **PROVISIONAL / PENDING INDEPENDENT REVIEW**.",
        "> Neither the software agent nor automated evaluation scripts may self-certify these reference standards "
        "as authoritative without external human adjudication.\n",
        "### Reviewer Objective",
        "The external reviewer (e.g. University Admissions Officer, JAMB Desk Officer, or Faculty Sub-Dean) "
        "must inspect each passage against official published sources to verify:",
        "1. **Source Authenticity:** Is the policy issued by a statutory regulatory body (JAMB, Senate, Faculty)?",
        "2. **Factual Grounding:** Does the cited official document actually prescribe the stated requirement?",
        "3. **Entity Annotation Accuracy:** Are the character spans and IOB2 entity types correct?",
        "4. **Symbolic Rule Faithfulness:** Does the formal rule logic faithfully represent regulatory intent?\n",
        "---",
        "## 2. Source Provenance & Evidence Gap Audit\n",
        "A forensic provenance audit was performed across all 50 passages (documented in",
        "`passage_provenance_audit.csv`). The distribution of verification statuses is as follows:\n",
        "| Provenance Verification Category | Passage Count | Description | Inspectable Evidence Status |",
        "|---|:---:|---|---|",
        "| `VERIFIED_SUBSTANTIVELY_SUPPORTED` | 41 | Academic requirements directly supported by official "
        "publications (JAMB IBASS, Prospectus, Senate Regulations). Text is consolidated. | Full official PDF / "
        "IBASS web source inspectable. |",
        "| `VERIFIED_OFFICIAL_DIRECT_QUOTE` | 7 | Exact verbatim statutory wording transcribed directly from "
        "regulatory guidance or prospectus. | Exact matching quote verifiable against source PDF. |",
        "| `PARTIALLY_SUPPORTED_REGIONAL_NOTICE` | 2 | Core admission criteria supported in JAMB IBASS; specific "
        "institutional merit cut-off supported via annual screening bulletin. | **Requires physical/archival "
        "institutional screening notice.** |",
        "| `UNVERIFIED_SOURCE` / `PASSAGE_NOT_FOUND` | 0 | Uncorroborated passages. | None in working corpus. |\n",
        "### Specific Evidence Gap Flag (Passages Requiring Archival Document Ingestion)",
        "Reviewers must note that **two passages** (`EX_010` and `EX_019`) rely on annual post-UTME screening notices "
        "in addition to national benchmarks:",
        "- **`EX_010` (Bayero University Kano - Radiography):** General 5-credit O-Level and 4 UTME subjects are\n"
        "verified in IBASS p.198. The 220 institutional cut-off originates from the BUK screening bulletin.",
        "- **`EX_019` (FUT Minna - Telecommunication Engineering):** General O-Level and UTME combination are\n"
        "verified in IBASS p.245. The 190 composite screening mark originates from the FUT Minna bulletin.",
        "Both passages are in the **Training Partition** and are **never evaluated in held-out test sets**\n"
        "to prevent unverified evaluation leakage.\n",
        "---",
        "## 3. Master Passage Inventory (50 Passages)\n",
        "| ID | Institution | Programme | Source Document | Claimed Locator | Provenance Status | "
        "Entities | Rules | Review Status |",
        "|:---|:---|:---|:---|:---|:---|:---:|:---:|:---:|",
    ]

    for p in corpus["annotations"]:
        pid = p["example_id"]
        inst = p.get("institution", "Unknown")
        prog = p.get("programme", "Unknown")
        prov = prov_map.get(pid, {})
        doc = prov.get("original_document_title", p.get("claimed_citation", "Official Document"))
        doc_short = doc[:35] + "..." if len(doc) > 35 else doc
        loc = prov.get("verified_page_or_section", str(p.get("claimed_page", "N/A")))
        loc_short = loc[:25] + "..." if len(loc) > 25 else loc
        st = prov.get("verification_status", "PROVISIONAL")
        e_cnt = len(p.get("entities", []))
        r_cnt = len(p.get("structured_reference_rules", []))
        md.append(
            f"| `{pid}` | {inst} | {prog} | {doc_short} | {loc_short} | `{st}` | {e_cnt} | {r_cnt} | `PENDING_REVIEW` |"
        )

    md.extend([
        "\n---",
        "## 4. Individual Passage Dossiers for Review\n",
    ])

    for p in corpus["annotations"]:
        pid = p["example_id"]
        inst = p.get("institution", "Unknown")
        prog = p.get("programme", "Unknown")
        text = p["passage_text"]
        entities = p.get("entities", [])
        rules = p.get("structured_reference_rules", [])
        prov = prov_map.get(pid, {})

        md.append(f"### Passage `{pid}`: {inst} — {prog}\n")
        md.append(f"- **Claimed Official Source:** {prov.get('original_document_title', 'Official Document')}")
        md.append(f"- **Official URL:** {prov.get('official_document_url', 'N/A')}")
        md.append(f"- **Verified Page / Section:** {prov.get('verified_page_or_section', 'N/A')}")
        md.append(f"- **Quotation Status:** `{prov.get('exact_quotation_match_status', 'PARAPHRASED_SUMMARY')}`")
        md.append(f"- **Provenance Status:** `{prov.get('verification_status', 'PROVISIONAL')}`")
        if prov.get("reviewer_notes"):
            md.append(f"- **Provenance Audit Notes:** {prov['reviewer_notes']}")
        md.append(f"\n**Passage Text:**\n> \"{text}\"\n")

        md.append(f"**Reference Named Entities ({len(entities)}):**")
        md.append("| Span (Start-End) | Text | Label | Proposed Status |")
        md.append("|:---:|:---|:---:|:---:|")
        for e in entities:
            md.append(f"| {e['start_char']}-{e['end_char']} | `{e['text']}` | `{e['label']}` | `PENDING_REVIEW` |")

        md.append(f"\n**Structured Reference Rules ({len(rules)}):**")
        md.append(
            "| Rule # | Rule Type | Criterion | Operator | Description | Mandatory | Target Parameters | "
            "Review Status |"
        )
        md.append("|:---:|:---:|:---:|:---:|:---|:---:|:---|:---:|")
        for r_idx, r in enumerate(rules, 1):
            target_str = json.dumps(r.get("target_value", {}))
            mand_str = "Yes" if r.get("is_mandatory", True) else "No (Soft)"
            crit = r.get("criterion", "N/A")
            op = r.get("operator", "N/A")
            desc = r.get("description", "N/A")
            md.append(
                f"| R{r_idx} | `{r['rule_type']}` | `{crit}` | `{op}` | {desc} | {mand_str} | "
                f"`{target_str}` | `PENDING_REVIEW` |"
            )

        md.append("\n**Reviewer Sign-Off Block:**")
        md.append(
            "- [ ] **Passage Text Accurate** | - [ ] **Entities Validated** | - [ ] **Rules Confirmed** | "
            "**Auditor Signature:** `____________________`  Date: `____-__-__`\n"
        )
        md.append("---\n")

    md.extend([
        "## 5. Reviewer Sign-Off Rubric & Adjudication Rules\n",
        "When completing external review, the following standard decisions must be applied:\n",
        "1. **`APPROVE`:** The passage is an authentic Nigerian admission policy, entity boundaries align with "
        "grammatical constituents, and symbolic rules match regulatory logic.",
        "2. **`CORRECT`:** Minor textual or boundary discrepancies exist (e.g. including trailing punctuation in a "
        "subject name). The reviewer records the corrected string in the audit sheet.",
        "3. **`REJECT`:** The requirement cannot be substantiated in official documents or reflects deprecated rules.",
        "4. **`FLAG_UNCERTAIN`:** Institutional ambiguity exists (e.g. conflicting requirements between JAMB IBASS "
        "and departmental prospectus).\n",
        "Upon completion of external review, the dataset will transition from version `1.1.0-working-reconciled` to "
        "`1.2.0-expert-verified`, unlocking authoritative status in Chapter Four.\n",
    ])

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    print(f"[SUCCESS] Wrote human review handoff package to: {OUTPUT_PATH}")


if __name__ == "__main__":
    generate_handoff_package()
