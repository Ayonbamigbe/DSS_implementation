#!/usr/bin/env python3
"""
NLP Policy Annotation Dataset Validator (EXP-01 Pre-requisite).

Enforces the 10-point verification checklist specified in Chapter Four Phase 2A:
1. JSON schema structure compliance
2. Unique passage (example) IDs
3. Valid source IDs matching policy_source_inventory.csv
4. Valid entity labels from canonical taxonomy
5. Character offset exactness (passage_text[start:end] == text)
6. Valid relation indices (head/tail within entity bounds)
7. Valid rule types, operators, and criteria
8. No missing required fields or empty text
9. No duplicate or near-duplicate passage texts
10. Source provenance and review status integrity

Reports all discrepancies without silently modifying reference annotations.
"""

import sys
import os
import json
import csv
from typing import Dict, Set, Any


VALID_ENTITY_LABELS = {
    "SUBJECT",
    "GRADE",
    "SCORE_THRESHOLD",
    "SITTING_LIMIT",
    "QUALIFICATION_TYPE",
    "EXAM_BOARD",
    "INSTITUTION",
    "PROGRAMME",
}

VALID_RELATION_TYPES = {
    "REQUIRES_SUBJECT",
    "MINIMUM_GRADE",
    "CUT_OFF_FOR",
    "MAX_SITTINGS_ALLOWED",
    "WAIVES_REQUIREMENT",
}

VALID_RULE_TYPES = {
    "UTME_SCORE",
    "UTME_SUBJECTS",
    "OLEVEL_COMPULSORY",
    "OLEVEL_SITTINGS",
    "SPECIAL_WAIVER",
}

VALID_OPERATORS = {
    "GTE",
    "LTE",
    "EQUALS",
    "SUBSET_OF",
    "IN_SET",
}

VALID_STATUSES = {
    "DRAFT",
    "PENDING_REVIEW",
    "VERIFIED",
    "REJECTED",
}


def load_source_inventory(inventory_path: str) -> Set[str]:
    """Loads all valid source IDs from policy_source_inventory.csv."""
    if not os.path.exists(inventory_path):
        raise FileNotFoundError(f"Source inventory not found at: {inventory_path}")
    source_ids = set()
    with open(inventory_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if "source_id" in row and row["source_id"].strip():
                source_ids.add(row["source_id"].strip())
    return source_ids


def validate_nlp_dataset(dataset_path: str, inventory_path: str) -> Dict[str, Any]:
    """Runs comprehensive validation over the NLP annotation dataset."""
    results = {
        "dataset_path": dataset_path,
        "valid": True,
        "total_passages": 0,
        "total_entities": 0,
        "total_relations": 0,
        "total_rules": 0,
        "errors": [],
        "warnings": [],
        "status_distribution": {},
        "entity_distribution": {},
        "rule_distribution": {},
        "source_coverage": set(),
    }

    # 1. Load Source Inventory
    try:
        valid_sources = load_source_inventory(inventory_path)
    except Exception as e:
        results["valid"] = False
        results["errors"].append(f"Failed to load source inventory: {str(e)}")
        return results

    # 2. Load JSON Dataset
    if not os.path.exists(dataset_path):
        results["valid"] = False
        results["errors"].append(f"Dataset file does not exist: {dataset_path}")
        return results

    try:
        with open(dataset_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        results["valid"] = False
        results["errors"].append(f"JSON syntax error in dataset: {str(e)}")
        return results

    # 3. Check Top-Level Structure
    if not isinstance(data, dict):
        results["valid"] = False
        results["errors"].append("Top-level dataset must be a JSON object.")
        return results

    if "dataset_metadata" not in data or "annotations" not in data:
        results["valid"] = False
        results["errors"].append("Missing 'dataset_metadata' or 'annotations' top-level keys.")
        return results

    meta = data["dataset_metadata"]
    req_meta = ["dataset_id", "version", "created_date", "lead_annotator", "annotation_guidelines_version"]
    for rm in req_meta:
        if rm not in meta or not str(meta[rm]).strip():
            results["errors"].append(f"Metadata missing or empty field: '{rm}'")
            results["valid"] = False

    annotations = data["annotations"]
    if not isinstance(annotations, list) or len(annotations) == 0:
        results["valid"] = False
        results["errors"].append("'annotations' must be a non-empty list of passage objects.")
        return results

    results["total_passages"] = len(annotations)

    seen_example_ids = set()
    seen_texts = set()

    # 4. Item-by-Item Validation
    for p_idx, item in enumerate(annotations):
        ctx = f"Passage [{p_idx + 1}] (ID: {item.get('example_id', 'UNKNOWN')})"

        # Required fields check
        req_item_fields = [
            "example_id", "document_id", "institution", "programme",
            "admission_cycle", "source_page", "passage_text", "entities",
            "relations", "structured_reference_rules", "annotator_id",
            "reviewer_id", "validation_status"
        ]
        for rf in req_item_fields:
            if rf not in item:
                results["errors"].append(f"{ctx}: Missing required field '{rf}'")
                results["valid"] = False

        # Unique ID Check
        eid = item.get("example_id", "")
        if not eid or not isinstance(eid, str):
            results["errors"].append(f"{ctx}: 'example_id' must be a non-empty string.")
            results["valid"] = False
        elif eid in seen_example_ids:
            results["errors"].append(f"{ctx}: Duplicate 'example_id' detected: '{eid}'")
            results["valid"] = False
        seen_example_ids.add(eid)

        # Source ID Verification
        doc_id = item.get("document_id", "")
        if doc_id not in valid_sources:
            results["errors"].append(
                f"{ctx}: Invalid 'document_id' '{doc_id}' not found in policy_source_inventory.csv"
            )
            results["valid"] = False
        else:
            results["source_coverage"].add(doc_id)

        # Validation Status Integrity
        vstatus = item.get("validation_status", "")
        if vstatus not in VALID_STATUSES:
            results["errors"].append(f"{ctx}: Invalid 'validation_status' '{vstatus}'")
            results["valid"] = False
        else:
            results["status_distribution"][vstatus] = results["status_distribution"].get(vstatus, 0) + 1

        # Passage Text Integrity & Duplicate Check
        text = item.get("passage_text", "")
        if not text or not isinstance(text, str) or len(text.strip()) < 15:
            results["errors"].append(f"{ctx}: 'passage_text' is empty or unrealistically short.")
            results["valid"] = False
        else:
            norm_text = " ".join(text.lower().split())
            if norm_text in seen_texts:
                results["warnings"].append(f"{ctx}: Near-duplicate passage text detected.")
            seen_texts.add(norm_text)

        # Validate Entities
        entities = item.get("entities", [])
        if not isinstance(entities, list):
            results["errors"].append(f"{ctx}: 'entities' must be a list.")
            results["valid"] = False
            entities = []

        results["total_entities"] += len(entities)

        for e_idx, ent in enumerate(entities):
            e_ctx = f"{ctx} Entity [{e_idx}] ('{ent.get('text', '')}')"
            req_e_fields = ["start_char", "end_char", "label", "text"]
            for ref in req_e_fields:
                if ref not in ent:
                    results["errors"].append(f"{e_ctx}: Missing field '{ref}'")
                    results["valid"] = False

            lbl = ent.get("label", "")
            if lbl not in VALID_ENTITY_LABELS:
                results["errors"].append(f"{e_ctx}: Unknown entity label '{lbl}'")
                results["valid"] = False
            else:
                results["entity_distribution"][lbl] = results["entity_distribution"].get(lbl, 0) + 1

            s_char = ent.get("start_char")
            e_char = ent.get("end_char")
            ent_text = ent.get("text", "")

            if not isinstance(s_char, int) or not isinstance(e_char, int):
                results["errors"].append(f"{e_ctx}: 'start_char' and 'end_char' must be integers.")
                results["valid"] = False
            elif s_char < 0 or e_char > len(text) or s_char >= e_char:
                results["errors"].append(
                    f"{e_ctx}: Invalid offsets [{s_char}:{e_char}] for text of length {len(text)}."
                )
                results["valid"] = False
            else:
                # Crucial exact slice check:
                sliced = text[s_char:e_char]
                if sliced != ent_text:
                    results["errors"].append(
                        f"{e_ctx}: Offset mismatch! Sliced text '{sliced}' != annotated text '{ent_text}' "
                        f"at [{s_char}:{e_char}]."
                    )
                    results["valid"] = False

        # Validate Relations
        relations = item.get("relations", [])
        if not isinstance(relations, list):
            results["errors"].append(f"{ctx}: 'relations' must be a list.")
            results["valid"] = False
            relations = []

        results["total_relations"] += len(relations)

        for r_idx, rel in enumerate(relations):
            r_ctx = f"{ctx} Relation [{r_idx}] ({rel.get('relation_type', '')})"
            rtype = rel.get("relation_type", "")
            if rtype not in VALID_RELATION_TYPES:
                results["errors"].append(f"{r_ctx}: Invalid relation_type '{rtype}'")
                results["valid"] = False

            h_idx = rel.get("head_entity_index")
            t_idx = rel.get("tail_entity_index")

            if not isinstance(h_idx, int) or not (0 <= h_idx < len(entities)):
                results["errors"].append(
                    f"{r_ctx}: head_entity_index '{h_idx}' out of bounds (0..{len(entities)-1})."
                )
                results["valid"] = False
            if not isinstance(t_idx, int) or not (0 <= t_idx < len(entities)):
                results["errors"].append(
                    f"{r_ctx}: tail_entity_index '{t_idx}' out of bounds (0..{len(entities)-1})."
                )
                results["valid"] = False

        # Validate Structured Reference Rules
        rules = item.get("structured_reference_rules", [])
        if not isinstance(rules, list):
            results["errors"].append(f"{ctx}: 'structured_reference_rules' must be a list.")
            results["valid"] = False
            rules = []

        results["total_rules"] += len(rules)

        for ru_idx, rule in enumerate(rules):
            ru_ctx = f"{ctx} Rule [{ru_idx}] ({rule.get('rule_type', '')})"
            rtype = rule.get("rule_type", "")
            if rtype not in VALID_RULE_TYPES:
                results["errors"].append(f"{ru_ctx}: Invalid rule_type '{rtype}'")
                results["valid"] = False
            else:
                results["rule_distribution"][rtype] = results["rule_distribution"].get(rtype, 0) + 1

            op = rule.get("operator", "")
            if op not in VALID_OPERATORS:
                results["errors"].append(f"{ru_ctx}: Invalid operator '{op}'")
                results["valid"] = False

            tval = rule.get("target_value")
            if not isinstance(tval, dict):
                results["errors"].append(f"{ru_ctx}: 'target_value' must be a dictionary object.")
                results["valid"] = False

    results["source_coverage"] = list(results["source_coverage"])
    if len(results["errors"]) > 0:
        results["valid"] = False

    return results


def main():
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
    default_dataset = os.path.join(repo_root, "data/gold_standard/nlp_policy_corpus_50_passages.json")
    default_inventory = os.path.join(repo_root, "docs/chapter4/policy_source_inventory.csv")

    dataset_path = sys.argv[1] if len(sys.argv) > 1 else default_dataset
    inventory_path = sys.argv[2] if len(sys.argv) > 2 else default_inventory

    print("=" * 78)
    print("  NLP POLICY ANNOTATION DATASET VALIDATOR (EXP-01)")
    print("=" * 78)
    print(f"Target Dataset File: {dataset_path}")
    print(f"Source Inventory:    {inventory_path}")
    print("-" * 78)

    res = validate_nlp_dataset(dataset_path, inventory_path)

    print(f"Dataset Validation Status: {'PASSED' if res['valid'] else 'FAILED'}")
    print(f"Total Passages Audited:   {res['total_passages']}")
    print(f"Total Entities Validated: {res['total_entities']}")
    print(f"Total Relations Checked:  {res['total_relations']}")
    print(f"Total Rules Formatted:    {res['total_rules']}")
    print(f"Unique Sources Covered:   {len(res['source_coverage'])}")

    print("\nAnnotation Status Distribution:")
    for k, v in res["status_distribution"].items():
        print(f"  • {k}: {v}")

    print("\nEntity Type Distribution:")
    for k, v in sorted(res["entity_distribution"].items(), key=lambda x: x[1], reverse=True):
        print(f"  • {k}: {v}")

    print("\nRule Type Distribution:")
    for k, v in sorted(res["rule_distribution"].items(), key=lambda x: x[1], reverse=True):
        print(f"  • {k}: {v}")

    if res["warnings"]:
        print(f"\nWarnings ({len(res['warnings'])}):")
        for w in res["warnings"][:10]:
            print(f"  [WARN] {w}")
        if len(res["warnings"]) > 10:
            print(f"  ... and {len(res['warnings']) - 10} more warnings.")

    if res["errors"]:
        print(f"\nErrors ({len(res['errors'])}):")
        for err in res["errors"][:25]:
            print(f"  [ERROR] {err}")
        if len(res["errors"]) > 25:
            print(f"  ... and {len(res['errors']) - 25} more errors.")
        sys.exit(1)
    else:
        print("\nAll 10 verification integrity checks passed successfully with 0 errors.")
        sys.exit(0)


if __name__ == "__main__":
    main()
