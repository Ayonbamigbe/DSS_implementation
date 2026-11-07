#!/usr/bin/env python3
"""
Automated validation of Source-Corrected Policy Corpus v1.2.
Verifies:
  1. Character offset exactness: passage_text[start:end] == text
  2. Entity label validity against the 8-class taxonomy
  3. Structured rule validity, operators, and schemas
  4. Non-fabrication check: researcher vs expert status
  5. Official source attribution: non-empty URL and document title
"""

import json
import sys

ALLOWED_LABELS = {
    "SUBJECT",
    "GRADE",
    "SCORE_THRESHOLD",
    "SITTING_LIMIT",
    "QUALIFICATION_TYPE",
    "EXAM_BOARD",
    "INSTITUTION",
    "PROGRAMME"
}

ALLOWED_RULE_TYPES = {
    "UTME_SCORE",
    "UTME_SUBJECTS",
    "OLEVEL_COMPULSORY",
    "OLEVEL_SITTINGS",
    "SPECIAL_WAIVER"
}

ALLOWED_OPERATORS = {"GTE", "LTE", "EQUALS", "SUBSET_OF", "IN_SET"}


def validate_corpus(filepath):
    print(f"\nValidating: {filepath}")
    with open(filepath) as f:
        data = json.load(f)

    meta = data.get("dataset_metadata", {})
    annotations = data.get("annotations", [])
    print(f"Dataset ID: {meta.get('dataset_id')}")
    print(f"Version: {meta.get('version')}")
    print(f"Total Passages: {len(annotations)}")

    errors = []
    warnings = []

    total_entities = 0
    total_rules = 0

    for idx, ex in enumerate(annotations):
        eid = ex.get("example_id", f"INDEX_{idx}")
        p_text = ex.get("passage_text", "")

        # 1. Check passage text
        if not p_text or len(p_text.strip()) == 0:
            errors.append(f"[{eid}] Missing or empty passage_text")

        # 2. Check source attribution
        if not ex.get("primary_official_source_url"):
            warnings.append(f"[{eid}] Missing primary_official_source_url")
        if not ex.get("official_publication_title"):
            warnings.append(f"[{eid}] Missing official_publication_title")

        # 3. Check non-fabrication of expert reviews
        if ex.get("independent_expert_approval") != "NOT_REVIEWED":
            errors.append(f"[{eid}] Fabricated expert approval detected: {ex.get('independent_expert_approval')}")

        # 4. Check entity offsets
        for e_idx, ent in enumerate(ex.get("entities", [])):
            total_entities += 1
            s = ent.get("start_char")
            e = ent.get("end_char")
            lbl = ent.get("label")
            txt = ent.get("text")

            if lbl not in ALLOWED_LABELS:
                errors.append(f"[{eid}] Entity #{e_idx} invalid label: {lbl}")

            if s is None or e is None or s < 0 or e > len(p_text) or s >= e:
                errors.append(f"[{eid}] Entity #{e_idx} invalid span: ({s}, {e}) on text len {len(p_text)}")
                continue

            extracted = p_text[s:e]
            if extracted != txt:
                errors.append(f"[{eid}] Entity #{e_idx} offset mismatch: expected '{txt}', got '{extracted}'")

        # 5. Check structured reference rules
        for r_idx, r in enumerate(ex.get("structured_reference_rules", [])):
            total_rules += 1
            rtype = r.get("rule_type")
            op = r.get("operator")
            tval = r.get("target_value")

            if rtype not in ALLOWED_RULE_TYPES:
                errors.append(f"[{eid}] Rule #{r_idx} invalid rule_type: {rtype}")

            if op not in ALLOWED_OPERATORS:
                errors.append(f"[{eid}] Rule #{r_idx} invalid operator: {op}")

            if not isinstance(tval, dict) or len(tval) == 0:
                errors.append(f"[{eid}] Rule #{r_idx} invalid target_value: {tval}")

            # Specific operator/type sanity
            if rtype == "UTME_SCORE" and op != "GTE":
                errors.append(f"[{eid}] Rule #{r_idx} UTME_SCORE should use GTE operator, got {op}")
            if rtype == "OLEVEL_SITTINGS" and op != "LTE":
                errors.append(f"[{eid}] Rule #{r_idx} OLEVEL_SITTINGS should use LTE operator, got {op}")

    print(f"Checked {len(annotations)} passages, {total_entities} entities, {total_rules} structured rules.")
    print(f"Total Errors: {len(errors)}")
    print(f"Total Warnings: {len(warnings)}")

    if errors:
        print("\nERRORS ENCOUNTERED:")
        for err in errors[:20]:
            print(f"  - {err}")
        return False
    else:
        print("ALL INTEGRITY AND ANNOTATION OFFSET CHECKS PASSED PERFECTLY!")
        return True


if __name__ == "__main__":
    v1_2_ok = validate_corpus("data/gold_standard/nlp_policy_corpus_v1_2_source_corrected.json")
    subset_ok = validate_corpus("data/gold_standard/nlp_policy_corpus_v1_2_source_supported_subset.json")
    if not (v1_2_ok and subset_ok):
        sys.exit(1)
