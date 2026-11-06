from backend.app.nlp.normalizer import (
    normalize_subject,
    extract_subjects_from_text,
    normalize_sittings,
    extract_score_threshold,
)
from backend.app.nlp.extractor import policy_extractor
from backend.app.nlp.parser import document_parser, BrochureRowInput


def test_normalizer_subjects():
    assert normalize_subject("Maths") == "Mathematics"
    assert normalize_subject("math") == "Mathematics"
    assert normalize_subject("chem") == "Chemistry"
    assert normalize_subject("phys") == "Physics"
    assert normalize_subject("eng lang") == "English Language"
    assert normalize_subject("crs") == "Christian Religious Studies"


def test_normalizer_extract_subjects_from_text():
    text = "Requires credit passes in English, Mathematics, Physics, Chemistry, and Further Maths."
    subs = extract_subjects_from_text(text)
    assert "English Language" in subs
    assert "Mathematics" in subs
    assert "Physics" in subs
    assert "Chemistry" in subs
    assert "Further Mathematics" in subs


def test_normalizer_sittings_and_scores():
    assert normalize_sittings("Candidate must pass in one sitting only.") == 1
    assert normalize_sittings("Acceptable in not more than two sittings.") == 2
    assert normalize_sittings("No restrictions specified") is None

    assert extract_score_threshold("Candidate must have a minimum score of 200 in UTME.") == 200
    assert extract_score_threshold("Cut-off mark is 250.") == 250


def test_policy_extractor_rules():
    text = (
        "UTME Subjects: English Language, Mathematics, Physics and Chemistry. "
        "Five credit passes in O-Level in not more than one sitting including English, Mathematics, Physics. "
        "Minimum UTME score of 200 required."
    )
    candidates = policy_extractor.extract_from_text(text, citation="JAMB Test Brochure", page=10, programme_code="TEST")
    assert len(candidates) >= 3

    types = [c.rule_type.value for c in candidates]
    assert "OLEVEL_SITTINGS" in types
    assert "UTME_SCORE" in types
    assert "UTME_SUBJECTS" in types or "OLEVEL_COMPULSORY" in types


def test_document_parser_brochure_row():
    row = BrochureRowInput(
        programme_name="Mechanical Engineering",
        utme_requirements=(
            "Five credit passes including English Language, Mathematics, Physics, Chemistry in one sitting"
        ),
        special_remarks="UI requires 6 credits at one sitting for Engineering",
        source_citation="JAMB Engineering Brochure 2025",
        source_page=45,
    )
    candidates = document_parser.parse_brochure_row(row)
    assert len(candidates) >= 2


def test_api_nlp_extract_and_workflow(client):
    # 1. Extract rules
    extract_payload = {
        "raw_text": (
            "UTME Subjects: English Language, Mathematics, Physics, Chemistry. "
            "Requires five credits in one sitting including English, Maths, Physics, Chemistry, Biology. "
            "Minimum UTME score of 220."
        ),
        "citation": "JAMB Brochure 2025/2026, p. 95",
        "source_page": 95,
        "programme_id": 1,
        "auto_queue": True,
    }
    resp = client.post("/api/v1/nlp/extract", json=extract_payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["count"] >= 2
    first_candidate = data["candidates"][0]
    pending_id = first_candidate["pending_rule_id"]
    assert pending_id is not None

    # 2. Get pending rules list
    list_resp = client.get("/api/v1/nlp/pending")
    assert list_resp.status_code == 200
    pending_list = list_resp.json()
    assert len(pending_list) > 0
    match = next((item for item in pending_list if item["id"] == pending_id), None)
    assert match is not None
    assert match["status"] == "PENDING_REVIEW"

    # 3. Verify unauthenticated approval is blocked with 401
    unauth_resp = client.post(
        f"/api/v1/nlp/pending/{pending_id}/approve",
        json={"notes": "Attempt without auth", "is_mandatory": True},
    )
    assert unauth_resp.status_code == 401

    # Authenticate as admin
    login_resp = client.post("/api/v1/auth/login", json={"passcode": "dss-staff-key-2026"})
    assert login_resp.status_code == 200
    token = login_resp.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Approve with valid auth token
    approve_resp = client.post(
        f"/api/v1/nlp/pending/{pending_id}/approve",
        headers=headers,
        json={
            "notes": "Approved by automated testing suite",
            "is_mandatory": True,
            "evidence_confirmed": True,
            "source_citation": "JAMB Brochure 2025/2026, p. 95",
            "source_page": 95,
        },
    )
    assert approve_resp.status_code == 200
    approved_item = approve_resp.json()
    assert approved_item["status"] == "APPROVED"
    assert approved_item["approved_rule_id"] is not None

    # 4. Reject the second candidate if exists
    if data["count"] > 1:
        second_id = data["candidates"][1]["pending_rule_id"]
        # Verify unauthenticated rejection is blocked
        unauth_rej = client.post(
            f"/api/v1/nlp/pending/{second_id}/reject",
            json={"reason": "Attempt without auth"},
        )
        assert unauth_rej.status_code == 401

        # Reject with valid auth token
        reject_resp = client.post(
            f"/api/v1/nlp/pending/{second_id}/reject",
            headers=headers,
            json={"reason": "Rejected during automated test run"},
        )
        assert reject_resp.status_code == 200
        rejected_item = reject_resp.json()
        assert rejected_item["status"] == "REJECTED"
