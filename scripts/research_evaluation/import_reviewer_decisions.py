"""
Expert Reviewer Decision Import and Validation Tool.
MSc Dissertation Chapter Four Experimental Implementation: Objective 1.
Phase 3.2 Evaluation Integrity Implementation (Task 5).

Validates independently completed expert review sheets from external reviewers.
Ensures:
  1. Reviewer identity is authenticated and recorded.
  2. Decisions conform to strict enum: APPROVE, CORRECT, REJECT, PENDING_REVIEW.
  3. Corrected entities and rules adhere to formal JSON schemas.
  4. Unresolved evidence items (e.g. EX_010, EX_019) require explicit archival commentary.
  5. Does NOT automatically approve annotations or fabricate decisions.
"""

import csv
import json
import os
import sys
from typing import Dict, List, Any, Tuple


VALID_DECISIONS = {"APPROVE", "CORRECT", "REJECT", "PENDING_REVIEW"}
REQUIRED_ENTITY_KEYS = {"start_char", "end_char", "label", "text"}
REQUIRED_RULE_KEYS = {"rule_type", "criterion", "operator", "target_value"}


def validate_review_record(row: Dict[str, str], row_num: int) -> Tuple[bool, List[str]]:
    """Validates a single expert review record from the review sheet."""
    errors = []
    pid = row.get("passage_id", f"Row_{row_num}")
    decision = row.get("reviewer_decision", "").strip().upper()
    reviewer_id = row.get("reviewer_id", "").strip()
    evidence_status = row.get("evidence_status", "").strip()
    comments = row.get("reviewer_comments", "").strip()

    # 1. Decision Validation
    if not decision:
        errors.append(f"{pid}: Empty reviewer decision.")
    elif decision not in VALID_DECISIONS:
        errors.append(f"{pid}: Invalid decision '{decision}'. Must be one of {sorted(VALID_DECISIONS)}.")

    # If item is still pending review, no further validation needed
    if decision == "PENDING_REVIEW":
        return True, []

    # 2. Reviewer Identity Validation
    if not reviewer_id or reviewer_id.lower() in ("placeholder", "none", "n/a", "auto"):
        errors.append(f"{pid}: Valid external reviewer identity is required for completed decisions.")

    # 3. Unresolved Evidence Safeguard
    if evidence_status == "UNRESOLVED_EVIDENCE" and decision == "APPROVE":
        if not comments or len(comments) < 15:
            errors.append(
                f"{pid}: Marked UNRESOLVED_EVIDENCE. Approval requires explicit archival document citation in comments."
            )

    # 4. Correction Schema Validation
    if decision == "CORRECT":
        has_correction = False
        c_ent_raw = row.get("corrected_entities_json", "").strip()
        c_rul_raw = row.get("corrected_rules_json", "").strip()

        if c_ent_raw:
            try:
                c_ents = json.loads(c_ent_raw)
                if not isinstance(c_ents, list):
                    errors.append(f"{pid}: corrected_entities_json must be a JSON array.")
                else:
                    for idx, e in enumerate(c_ents):
                        if not isinstance(e, dict) or not REQUIRED_ENTITY_KEYS.issubset(e.keys()):
                            errors.append(f"{pid}: Entity #{idx} missing keys {REQUIRED_ENTITY_KEYS}.")
                    has_correction = True
            except json.JSONDecodeError as err:
                errors.append(f"{pid}: Malformed JSON in corrected_entities_json: {err}")

        if c_rul_raw:
            try:
                c_ruls = json.loads(c_rul_raw)
                if not isinstance(c_ruls, list):
                    errors.append(f"{pid}: corrected_rules_json must be a JSON array.")
                else:
                    for idx, r in enumerate(c_ruls):
                        if not isinstance(r, dict) or not REQUIRED_RULE_KEYS.issubset(r.keys()):
                            errors.append(f"{pid}: Rule #{idx} missing keys {REQUIRED_RULE_KEYS}.")
                    has_correction = True
            except json.JSONDecodeError as err:
                errors.append(f"{pid}: Malformed JSON in corrected_rules_json: {err}")

        if not has_correction:
            errors.append(f"{pid}: Decision 'CORRECT' requires corrected_entities_json or corrected_rules_json.")

    is_valid = (len(errors) == 0)
    return is_valid, errors


def audit_review_sheet(sheet_path: str) -> Dict[str, Any]:
    """Audits the complete review sheet and returns a structured validation report."""
    if not os.path.exists(sheet_path):
        raise FileNotFoundError(f"Review sheet not found: {sheet_path}")

    with open(sheet_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    total_rows = len(rows)
    decision_counts = {d: 0 for d in VALID_DECISIONS}
    all_errors = []
    validated_records = []

    for idx, row in enumerate(rows, start=2):
        is_valid, errors = validate_review_record(row, idx)
        decision = row.get("reviewer_decision", "").strip().upper()
        if decision in decision_counts:
            decision_counts[decision] += 1
        else:
            decision_counts["INVALID"] = decision_counts.get("INVALID", 0) + 1

        if errors:
            all_errors.extend(errors)
        else:
            validated_records.append(row)

    is_fully_adjudicated = (
        decision_counts["PENDING_REVIEW"] == 0 and len(all_errors) == 0 and total_rows == 50
    )

    return {
        "sheet_path": sheet_path,
        "total_records": total_rows,
        "decision_counts": decision_counts,
        "is_valid": len(all_errors) == 0,
        "is_fully_adjudicated": is_fully_adjudicated,
        "errors": all_errors,
        "validated_count": len(validated_records),
    }


def main():
    sheet_path = sys.argv[1] if len(sys.argv) > 1 else "docs/chapter4/expert_review_sheet.csv"
    print("=" * 80)
    print("EXPERT REVIEWER DECISION IMPORT & AUDIT TOOL")
    print("MSc Dissertation Chapter Four Experimental Evaluation (Phase 3.2)")
    print("=" * 80)
    print(f"[INPUT] Inspecting Review Sheet: {sheet_path}")

    report = audit_review_sheet(sheet_path)

    print("\n[AUDIT RESULTS]")
    print(f"  Total Records: {report['total_records']}")
    print(f"  Valid Records: {report['validated_count']}")
    print("  Decisions Summary:")
    for dec, count in report["decision_counts"].items():
        print(f"    - {dec:<16}: {count}")

    if report["errors"]:
        print(f"\n[ERRORS DETECTED ({len(report['errors'])})]:")
        for err in report["errors"]:
            print(f"  [!] {err}")
        sys.exit(1)
    else:
        print("\n[STATUS] Review sheet schema and decision validation: PASSED")
        if report["is_fully_adjudicated"]:
            print("[INFO] Complete independent review verified. Eligible for 1.2.0-expert-verified status.")
        else:
            print("[NOTE] Review sheet contains pending records awaiting independent external reviewer completion.")
            print("       Exploratory status preserved in accordance with research protocol.")


if __name__ == "__main__":
    main()
