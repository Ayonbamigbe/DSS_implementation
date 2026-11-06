import pytest


@pytest.fixture
def admin_headers(client):
    """Obtains a valid JWT/bearer auth token for testing administrative endpoints."""
    login_resp = client.post("/api/v1/auth/login", json={"passcode": "admission-dss-admin"})
    assert login_resp.status_code == 200
    token = login_resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_auth_login_success_and_failure(client):
    """Tests administrative authentication, credential verification, and token issuance."""
    # Failure with incorrect passcode
    bad_resp = client.post("/api/v1/auth/login", json={"passcode": "wrong_password"})
    assert bad_resp.status_code == 401

    # Failure with empty payload
    empty_resp = client.post("/api/v1/auth/login", json={})
    assert empty_resp.status_code == 400

    # Success with default passcode
    good_resp = client.post("/api/v1/auth/login", json={"passcode": "admission-dss-admin"})
    assert good_resp.status_code == 200
    data = good_resp.json()
    assert "access_token" in data
    assert data["role"] == "ADMIN"
    assert data["token_type"] == "bearer"


def test_auth_me_endpoint(client, admin_headers):
    """Tests verifying current user profile with bearer token."""
    # Unauthenticated
    unauth_resp = client.get("/api/v1/auth/me")
    assert unauth_resp.status_code == 401

    # Authenticated
    resp = client.get("/api/v1/auth/me", headers=admin_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert data["username"] == "admin"
    assert data["role"] == "ADMIN"
    assert "rule:approve" in data["permissions"]


def test_inspect_rules_correct_programme_and_fields(client):
    """Task 7.1 & 7.2: Tests that inspecting rules retrieves the correct programme and its active rules."""
    # Programme 1 should exist from seed
    resp = client.get("/api/v1/programmes/1")
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == 1
    assert "name" in data
    assert "faculty_name" in data
    assert "institution_name" in data
    assert "admission_cycle" in data
    assert isinstance(data["rules"], list)

    for rule in data["rules"]:
        assert "rule_code" in rule
        assert "rule_type" in rule
        assert "description" in rule
        assert "source_citation" in rule
        assert "verification_status" in rule
        assert isinstance(rule["conditions"], list)


def test_inspect_rules_invalid_programme_error(client):
    """Task 7.3 & 7.4: Tests that querying an invalid programme ID returns a meaningful 404 error."""
    resp = client.get("/api/v1/programmes/999999")
    assert resp.status_code == 404
    err = resp.json()
    assert "detail" in err
    assert "not found" in err["detail"].lower()


def test_hitl_pending_rule_review_and_listing(client):
    """Task 7.5: Tests that pending rules can be reviewed and listed."""
    resp = client.get("/api/v1/nlp/pending")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)


def test_unauthenticated_approval_and_rejection_blocked(client):
    """Task 7.10: Tests that unauthenticated users cannot approve, reject, or modify rules."""
    # Create a pending rule candidate
    extract_resp = client.post(
        "/api/v1/nlp/extract",
        json={
            "raw_text": "Candidates must obtain at least 200 in UTME for Computer Science.",
            "citation": "JAMB Brochure 2025/2026, p. 110",
            "programme_id": 1,
            "auto_queue": True,
        },
    )
    assert extract_resp.status_code == 200
    pending_id = extract_resp.json()["candidates"][0]["pending_rule_id"]

    # Try approve without auth
    appr_no_auth = client.post(
        f"/api/v1/nlp/pending/{pending_id}/approve",
        json={"notes": "No auth attempt"},
    )
    assert appr_no_auth.status_code == 401

    # Try reject without auth
    rej_no_auth = client.post(
        f"/api/v1/nlp/pending/{pending_id}/reject",
        json={"reason": "No auth attempt"},
    )
    assert rej_no_auth.status_code == 401

    # Try update without auth
    upd_no_auth = client.put(
        f"/api/v1/nlp/pending/{pending_id}",
        json={"description": "No auth modification"},
    )
    assert upd_no_auth.status_code == 401


def test_edit_and_approve_rule_workflow(client, admin_headers):
    """Task 7.6 & 7.13: Tests editing extracted rule parameters and approving it as a VERIFIED rule."""
    extract_resp = client.post(
        "/api/v1/nlp/extract",
        json={
            "raw_text": "UTME Cut-off mark of 215 required for Civil Engineering with 5 credits.",
            "citation": "UNILAG Faculty of Engineering Prospectus 2025, p. 45",
            "source_page": 45,
            "programme_id": 1,
            "auto_queue": True,
        },
    )
    assert extract_resp.status_code == 200
    pending_id = extract_resp.json()["candidates"][0]["pending_rule_id"]

    # Edit & Approve with corrected parameters
    edit_payload = {
        "programme_id": 1,
        "modified_rule_type": "UTME_SCORE",
        "modified_conditions": {
            "criterion": "MIN_SCORE",
            "operator": "GTE",
            "target_value": {"min_score": 220},  # Corrected from 215 to 220
        },
        "notes": "Audited against Faculty Senate Circular 2025/08",
        "is_mandatory": True,
    }

    appr_resp = client.post(
        f"/api/v1/nlp/pending/{pending_id}/approve",
        headers=admin_headers,
        json=edit_payload,
    )
    assert appr_resp.status_code == 200
    appr_data = appr_resp.json()
    assert appr_data["status"] == "APPROVED"
    assert appr_data["approved_rule_id"] is not None
    assert "Audited against Faculty Senate Circular" in appr_data["reviewer_notes"]

    # Verify that the committed active rule in database is marked VERIFIED via programme rules endpoint
    prog_resp = client.get("/api/v1/programmes/1")
    assert prog_resp.status_code == 200
    prog_rules = prog_resp.json()["rules"]
    committed_rule = next((r for r in prog_rules if r["id"] == appr_data["approved_rule_id"]), None)
    assert committed_rule is not None
    assert committed_rule["verification_status"] == "VERIFIED"
    assert "UNILAG Faculty of Engineering" in committed_rule["source_citation"]
    assert committed_rule["source_page"] == 45


def test_rejected_rules_remain_inactive(client, admin_headers):
    """Task 7.7: Tests that rejected rules remain marked REJECTED and do not activate in repository."""
    extract_resp = client.post(
        "/api/v1/nlp/extract",
        json={
            "raw_text": "Special waiver test rule for rejection.",
            "citation": "JAMB Bulletin 2025",
            "programme_id": 1,
            "auto_queue": True,
        },
    )
    assert extract_resp.status_code == 200
    pending_id = extract_resp.json()["candidates"][0]["pending_rule_id"]

    reject_resp = client.post(
        f"/api/v1/nlp/pending/{pending_id}/reject",
        headers=admin_headers,
        json={"reason": "Inaccurate extraction: does not match senate criteria."},
    )
    assert reject_resp.status_code == 200
    assert reject_resp.json()["status"] == "REJECTED"

    # Verify no active rule was created and status is REJECTED
    list_resp = client.get("/api/v1/nlp/pending")
    assert list_resp.status_code == 200
    pending_item = next(r for r in list_resp.json() if r["id"] == pending_id)
    assert pending_item["status"] == "REJECTED"
    assert pending_item["approved_rule_id"] is None


def test_duplicate_approval_prevented(client, admin_headers):
    """Task 7.8: Tests that duplicate approval of an already-approved rule is blocked."""
    extract_resp = client.post(
        "/api/v1/nlp/extract",
        json={
            "raw_text": "UTME Cut-off mark of 205 required for Agricultural Science.",
            "citation": "ABU Prospectus 2025, p. 12",
            "programme_id": 1,
            "auto_queue": True,
        },
    )
    assert extract_resp.status_code == 200
    pending_id = extract_resp.json()["candidates"][0]["pending_rule_id"]

    # First approval succeeds
    appr1 = client.post(
        f"/api/v1/nlp/pending/{pending_id}/approve",
        headers=admin_headers,
        json={"notes": "First approval"},
    )
    assert appr1.status_code == 200

    # Second approval fails with 400
    appr2 = client.post(
        f"/api/v1/nlp/pending/{pending_id}/approve",
        headers=admin_headers,
        json={"notes": "Duplicate approval attempt"},
    )
    assert appr2.status_code == 400
    assert "already been approved" in appr2.json()["detail"]


def test_approval_without_programme_rejected(client, admin_headers):
    """Task 7.9: Tests that approval without an explicit target programme is blocked."""
    # Create unassigned candidate
    extract_resp = client.post(
        "/api/v1/nlp/extract",
        json={
            "raw_text": "UTME Cut-off score of 200 required for unnamed course.",
            "citation": "General Circular 2025",
            "programme_id": None,  # Unassigned
            "auto_queue": True,
        },
    )
    assert extract_resp.status_code == 200
    pending_id = extract_resp.json()["candidates"][0]["pending_rule_id"]

    # Attempt approve without supplying programme_id
    appr_resp = client.post(
        f"/api/v1/nlp/pending/{pending_id}/approve",
        headers=admin_headers,
        json={"notes": "Attempt without programme"},
    )
    assert appr_resp.status_code == 400
    assert "programme association" in appr_resp.json()["detail"].lower()


def test_rule_cannot_be_attached_to_unrelated_programme(client, admin_headers):
    """Task 7.11: Tests that specifying an invalid or non-existent programme ID fails gracefully."""
    extract_resp = client.post(
        "/api/v1/nlp/extract",
        json={
            "raw_text": "Sitting limitation of at most 2 sittings.",
            "citation": "JAMB Guidelines 2025",
            "programme_id": None,
            "auto_queue": True,
        },
    )
    assert extract_resp.status_code == 200
    pending_id = extract_resp.json()["candidates"][0]["pending_rule_id"]

    appr_resp = client.post(
        f"/api/v1/nlp/pending/{pending_id}/approve",
        headers=admin_headers,
        json={"programme_id": 999999, "notes": "Attaching to fake programme"},
    )
    assert appr_resp.status_code == 400
    assert "does not exist" in appr_resp.json()["detail"].lower()


def test_approval_semantic_validation_and_atomicity(client, admin_headers):
    """Task 7.12: Tests that invalid condition parameters (e.g. score out of bounds) trigger validation failure."""
    extract_resp = client.post(
        "/api/v1/nlp/extract",
        json={
            "raw_text": "Minimum UTME score of 200 required for Computer Science.",
            "citation": "JAMB Brochure 2025",
            "programme_id": 1,
            "auto_queue": True,
        },
    )
    assert extract_resp.status_code == 200
    pending_id = extract_resp.json()["candidates"][0]["pending_rule_id"]

    # Invalid score 550 (UTME max is 400)
    bad_score_resp = client.post(
        f"/api/v1/nlp/pending/{pending_id}/approve",
        headers=admin_headers,
        json={
            "programme_id": 1,
            "modified_rule_type": "UTME_SCORE",
            "modified_conditions": {
                "criterion": "MIN_SCORE",
                "operator": "GTE",
                "target_value": {"min_score": 550},
            },
        },
    )
    assert bad_score_resp.status_code == 422
    assert "between 100 and 400" in bad_score_resp.json()["detail"]

    # Check that pending rule is still PENDING_REVIEW (atomic rollback)
    list_resp = client.get("/api/v1/nlp/pending")
    assert list_resp.status_code == 200
    pending_item = next(r for r in list_resp.json() if r["id"] == pending_id)
    assert pending_item["status"] == "PENDING_REVIEW"
    assert pending_item["approved_rule_id"] is None


def test_student_eligibility_and_candidate_features_remain_functional(client):
    """Task 7.14 & 7.15: Tests that candidate evaluation, health, institutions, and chat remain functional."""
    # Health
    assert client.get("/api/v1/health").status_code == 200

    # Institutions
    inst_resp = client.get("/api/v1/institutions")
    assert inst_resp.status_code == 200
    assert len(inst_resp.json()) > 0

    # Programmes
    prog_resp = client.get("/api/v1/programmes")
    assert prog_resp.status_code == 200
    assert len(prog_resp.json()) > 0

    # Evaluate candidate
    eval_resp = client.post(
        "/api/v1/evaluate",
        json={
            "programme_id": 1,
            "utme_score": 280,
            "utme_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
            "sittings_count": 1,
            "olevel_results": [
                {"subject": "English Language", "grade": "B3", "sitting_number": 1},
                {"subject": "Mathematics", "grade": "A1", "sitting_number": 1},
                {"subject": "Physics", "grade": "B2", "sitting_number": 1},
                {"subject": "Chemistry", "grade": "B3", "sitting_number": 1},
                {"subject": "Biology", "grade": "B3", "sitting_number": 1},
            ],
        },
    )
    assert eval_resp.status_code == 200
    eval_data = eval_resp.json()
    assert eval_data["verdict"] in ("ELIGIBLE", "INELIGIBLE", "INDETERMINATE")
    assert "traces" in eval_data
    assert len(eval_data["traces"]) > 0

    # Check trace includes verification status
    for trace in eval_data["traces"]:
        assert "verification_status" in trace
