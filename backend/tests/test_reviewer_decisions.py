"""
Unit Tests for Expert Reviewer Decision Import and Validation.
MSc Dissertation Chapter Four Experimental Verification: Objective 1.
Phase 3.2 Evaluation Integrity Implementation (Task 5).
"""

from scripts.research_evaluation.import_reviewer_decisions import (
    validate_review_record,
    audit_review_sheet,
)


def test_pending_review_is_valid():
    row = {
        "passage_id": "EX_001",
        "reviewer_decision": "PENDING_REVIEW",
        "reviewer_id": "",
        "evidence_status": "VERIFIED_DOCUMENT_AVAILABLE",
        "reviewer_comments": "",
    }
    is_valid, errors = validate_review_record(row, 2)
    assert is_valid is True
    assert len(errors) == 0


def test_approved_decision_requires_reviewer_id():
    # Blank reviewer_id
    row_no_id = {
        "passage_id": "EX_001",
        "reviewer_decision": "APPROVE",
        "reviewer_id": "",
        "evidence_status": "VERIFIED_DOCUMENT_AVAILABLE",
    }
    is_valid, errors = validate_review_record(row_no_id, 2)
    assert is_valid is False
    assert any("Valid external reviewer identity" in e for e in errors)

    # Valid reviewer_id
    row_with_id = {
        "passage_id": "EX_001",
        "reviewer_decision": "APPROVE",
        "reviewer_id": "DR_ADMISSIONS_OFFICER_UI",
        "evidence_status": "VERIFIED_DOCUMENT_AVAILABLE",
    }
    is_valid, errors = validate_review_record(row_with_id, 2)
    assert is_valid is True
    assert len(errors) == 0


def test_unresolved_evidence_approval_requires_comments():
    # Unresolved evidence approved without explanation
    row_unresolved = {
        "passage_id": "EX_010",
        "reviewer_decision": "APPROVE",
        "reviewer_id": "DR_ADMISSIONS_OFFICER_BUK",
        "evidence_status": "UNRESOLVED_EVIDENCE",
        "reviewer_comments": "",
    }
    is_valid, errors = validate_review_record(row_unresolved, 2)
    assert is_valid is False
    assert any("UNRESOLVED_EVIDENCE" in e for e in errors)

    # Unresolved evidence approved with verified archival bulletin citation
    row_resolved = {
        "passage_id": "EX_010",
        "reviewer_decision": "APPROVE",
        "reviewer_id": "DR_ADMISSIONS_OFFICER_BUK",
        "evidence_status": "UNRESOLVED_EVIDENCE",
        "reviewer_comments": "Verified against physical BUK 2025/2026 Screening Bulletin, Academic Planning Unit p.12",
    }
    is_valid, errors = validate_review_record(row_resolved, 2)
    assert is_valid is True
    assert len(errors) == 0


def test_correct_decision_schema_validation():
    # CORRECT decision without any corrected JSON
    row_no_json = {
        "passage_id": "EX_002",
        "reviewer_decision": "CORRECT",
        "reviewer_id": "REVIEWER_UNILAG",
        "evidence_status": "VERIFIED_DOCUMENT_AVAILABLE",
        "corrected_entities_json": "",
        "corrected_rules_json": "",
    }
    is_valid, errors = validate_review_record(row_no_json, 2)
    assert is_valid is False
    assert any("requires corrected_entities_json or corrected_rules_json" in e for e in errors)

    # CORRECT decision with malformed JSON
    row_bad_json = {
        "passage_id": "EX_002",
        "reviewer_decision": "CORRECT",
        "reviewer_id": "REVIEWER_UNILAG",
        "evidence_status": "VERIFIED_DOCUMENT_AVAILABLE",
        "corrected_entities_json": "{not valid json",
    }
    is_valid, errors = validate_review_record(row_bad_json, 2)
    assert is_valid is False
    assert any("Malformed JSON" in e for e in errors)

    # CORRECT decision with valid schema
    row_valid_json = {
        "passage_id": "EX_002",
        "reviewer_decision": "CORRECT",
        "reviewer_id": "REVIEWER_UNILAG",
        "evidence_status": "VERIFIED_DOCUMENT_AVAILABLE",
        "corrected_entities_json": (
            '[{"start_char": 0, "end_char": 16, "label": "SUBJECT", "text": "English Language"}]'
        ),
    }
    is_valid, errors = validate_review_record(row_valid_json, 2)
    assert is_valid is True
    assert len(errors) == 0


def test_invalid_decision_rejected():
    row_bad = {
        "passage_id": "EX_003",
        "reviewer_decision": "MAYBE_VALID",
        "reviewer_id": "REVIEWER_OAU",
    }
    is_valid, errors = validate_review_record(row_bad, 2)
    assert is_valid is False
    assert any("Invalid decision" in e for e in errors)


def test_audit_review_sheet_file():
    sheet_path = "docs/chapter4/expert_review_sheet.csv"
    report = audit_review_sheet(sheet_path)
    assert report["total_records"] == 50
    assert report["is_valid"] is True
    assert report["decision_counts"]["PENDING_REVIEW"] == 50
    assert report["is_fully_adjudicated"] is False
