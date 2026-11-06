import pytest


@pytest.fixture
def admin_headers(client):
    """Obtains a valid JWT/bearer auth token for testing administrative endpoints."""
    login_resp = client.post("/api/v1/auth/login", json={"passcode": "dss-staff-key-2026"})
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

    # Failure with revoked legacy passcode
    legacy_resp = client.post("/api/v1/auth/login", json={"passcode": "admission-dss-admin"})
    assert legacy_resp.status_code == 401

    # Success with rotated passcode
    good_resp = client.post("/api/v1/auth/login", json={"passcode": "dss-staff-key-2026"})
    assert good_resp.status_code == 200
    data = good_resp.json()
    assert "access_token" in data
    assert data["role"] == "ADMIN"
    assert data["token_type"] == "bearer"

    # Success with password and username
    pwd_resp = client.post(
        "/api/v1/auth/login",
        json={"username": "admin", "password": "dss-adm-SecurePass#2026"},
    )
    assert pwd_resp.status_code == 200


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
            "citation": "JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026, p. 45",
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
        "evidence_confirmed": True,
        "source_citation": "JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026, p. 45",
        "source_page": 45,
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
    assert "JAMB Unified Tertiary Matriculation" in committed_rule["source_citation"]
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
            "citation": "JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026, p. 12",
            "source_page": 12,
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
        json={
            "notes": "First approval",
            "evidence_confirmed": True,
            "source_citation": "JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026, p. 12",
            "source_page": 12,
        },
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


def test_production_configuration_validation():
    """Phase 2C.1: Tests that weak or default secrets are strictly rejected in production environment."""
    from backend.app.core.config import Settings
    import pydantic

    # 1. Reject default/weak secret key
    with pytest.raises(pydantic.ValidationError, match="CRITICAL SECURITY CONFIGURATION ERROR: SECRET_KEY"):
        Settings(
            ENVIRONMENT="production",
            SECRET_KEY="weak",
            ADMIN_PASSWORD="StrongProductionPassword#2026",
            ADMIN_PASSCODE="StrongStaffKey#2026",
        )

    # 2. Reject short secret key (< 32 chars)
    with pytest.raises(pydantic.ValidationError, match="CRITICAL SECURITY CONFIGURATION ERROR: SECRET_KEY"):
        Settings(
            ENVIRONMENT="production",
            SECRET_KEY="short-secret-key-too-small",
            ADMIN_PASSWORD="StrongProductionPassword#2026",
            ADMIN_PASSCODE="StrongStaffKey#2026",
        )

    # 3. Reject default admin password
    with pytest.raises(pydantic.ValidationError, match="CRITICAL SECURITY CONFIGURATION ERROR: ADMIN_PASSWORD"):
        Settings(
            ENVIRONMENT="production",
            SECRET_KEY="production-crypto-signing-token-v1-998877665544332211",
            ADMIN_PASSWORD="dss-adm-SecurePass#2026",
            ADMIN_PASSCODE="StrongStaffKey#2026",
        )

    # 4. Reject default admin passcode
    with pytest.raises(pydantic.ValidationError, match="CRITICAL SECURITY CONFIGURATION ERROR: ADMIN_PASSCODE"):
        Settings(
            ENVIRONMENT="production",
            SECRET_KEY="production-crypto-signing-token-v1-998877665544332211",
            ADMIN_PASSWORD="StrongProductionVaultKey#2026",
            ADMIN_PASSCODE="dss-staff-key-2026",
        )

    # 5. Valid production configuration succeeds
    valid_prod = Settings(
        ENVIRONMENT="production",
        SECRET_KEY="production-crypto-signing-token-v1-998877665544332211",
        ADMIN_PASSWORD="CustomVeryStrongVaultKey#2026",
        ADMIN_PASSCODE="CustomVeryStrongStaffPin#2026",
    )
    assert valid_prod.ENVIRONMENT == "production"


def test_token_validation_malformed_expired_and_claims(client):
    """Phase 2C.1: Tests rejection of malformed tokens, expired tokens, missing sub/role, and forged signatures."""
    import base64
    import hashlib
    import hmac
    import json
    import time
    from backend.app.core.config import settings
    from backend.app.core.security import create_access_token

    # 1. Malformed token string
    bad_fmt_resp = client.get("/api/v1/auth/me", headers={"Authorization": "Bearer not-a-valid-jwt"})
    assert bad_fmt_resp.status_code == 401
    assert "Invalid authentication token" in bad_fmt_resp.json()["detail"]

    # 2. Expired token (created with -10 minutes expiration)
    expired_tok = create_access_token(data={"sub": "admin", "role": "ADMIN"}, expires_minutes=-10)
    exp_resp = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {expired_tok}"})
    assert exp_resp.status_code == 401
    assert "expired" in exp_resp.json()["detail"].lower()

    # 3. Missing sub claim
    now = int(time.time())
    raw_no_sub = json.dumps({"role": "ADMIN", "exp": now + 900, "iat": now}, separators=(",", ":")).encode("utf-8")
    b64_no_sub = base64.urlsafe_b64encode(raw_no_sub).decode("utf-8").rstrip("=")
    sig_no_sub = hmac.new(settings.SECRET_KEY.encode("utf-8"), b64_no_sub.encode("utf-8"), hashlib.sha256).hexdigest()
    no_sub_tok = f"{b64_no_sub}.{sig_no_sub}"
    no_sub_resp = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {no_sub_tok}"})
    assert no_sub_resp.status_code == 401
    assert "missing valid subject" in no_sub_resp.json()["detail"].lower()

    # 4. Non-admin role claim (e.g. STUDENT)
    student_tok = create_access_token(data={"sub": "candidate_123", "role": "STUDENT"}, expires_minutes=15)
    stud_resp = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {student_tok}"})
    assert stud_resp.status_code == 403
    assert "administrative role" in stud_resp.json()["detail"].lower()

    # 5. Tampered signature
    valid_tok = create_access_token(data={"sub": "admin", "role": "ADMIN"}, expires_minutes=15)
    parts = valid_tok.split(".")
    tampered_tok = f"{parts[0]}.{parts[1][:-4]}abcd"
    tamp_resp = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {tampered_tok}"})
    assert tamp_resp.status_code == 401
    assert "signature" in tamp_resp.json()["detail"].lower()


def test_token_revocation_and_logout(client):
    """Phase 2C.1: Tests token revocation upon explicit administrative logout."""
    login_resp = client.post("/api/v1/auth/login", json={"passcode": "dss-staff-key-2026"})
    assert login_resp.status_code == 200
    token = login_resp.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Verify access works before logout
    me_resp = client.get("/api/v1/auth/me", headers=headers)
    assert me_resp.status_code == 200

    # Call logout
    logout_resp = client.post("/api/v1/auth/logout", headers=headers)
    assert logout_resp.status_code == 200
    assert "successfully terminated" in logout_resp.json()["message"].lower()

    # Subsequent access with same token is revoked and blocked
    post_logout_resp = client.get("/api/v1/auth/me", headers=headers)
    assert post_logout_resp.status_code == 401
    assert "revoked" in post_logout_resp.json()["detail"].lower()


def test_policy_document_and_version_associations(client, admin_headers):
    """Phase 2C.1: Tests strict validation of document existence, institution compatibility, and cycle matching."""
    # 1. Create a pending candidate
    ext_resp = client.post(
        "/api/v1/nlp/extract",
        json={
            "raw_text": "Candidates must obtain at least 230 in UTME for Medical Laboratory Science.",
            "citation": "Official Policy 2025, p. 15",
            "source_page": 15,
            "programme_id": 1,
            "auto_queue": True,
        },
    )
    assert ext_resp.status_code == 200
    pending_id = ext_resp.json()["candidates"][0]["pending_rule_id"]

    # 2. Reject non-existent document_id
    bad_doc_resp = client.post(
        f"/api/v1/nlp/pending/{pending_id}/approve",
        headers=admin_headers,
        json={"notes": "Bad doc test", "document_id": 999999},
    )
    assert bad_doc_resp.status_code == 422
    assert "invalid or non-existent policy document" in bad_doc_resp.json()["detail"].lower()

    # 3. Reject institutional document mismatch (e.g. UNILAG document on UI programme)
    docs_resp = client.get("/api/v1/policy-documents")
    assert docs_resp.status_code == 200
    docs = docs_resp.json()
    non_ui_doc = next(
        (
            d for d in docs
            if "unilag" in (d.get("title") or "").lower()
            or "lagos" in (d.get("issuing_authority") or "").lower()
        ),
        None,
    )
    if non_ui_doc:
        mismatch_resp = client.post(
            f"/api/v1/nlp/pending/{pending_id}/approve",
            headers=admin_headers,
            json={"notes": "Mismatch test", "document_id": non_ui_doc["id"]},
        )
        assert mismatch_resp.status_code == 422
        assert "institutional mismatch" in mismatch_resp.json()["detail"].lower()

    # 4. Reject admission cycle mismatch
    cycle_mismatch_resp = client.post(
        f"/api/v1/nlp/pending/{pending_id}/approve",
        headers=admin_headers,
        json={"notes": "Cycle mismatch test", "admission_cycle": "1999/2000"},
    )
    assert cycle_mismatch_resp.status_code == 422
    assert "contradicts active policy version cycle" in cycle_mismatch_resp.json()["detail"]


def test_evidence_based_provisional_vs_verified_status(client, admin_headers):
    """Phase 2C.1: Tests that rules default to PROVISIONAL unless primary source evidence is confirmed."""
    # 1. Unconfirmed evidence defaults to PROVISIONAL
    ext1 = client.post(
        "/api/v1/nlp/extract",
        json={
            "raw_text": "Candidates must obtain at least 210 in UTME for Zoology.",
            "citation": "JAMB Brochure 2025/2026, p. 88",
            "source_page": 88,
            "programme_id": 1,
            "auto_queue": True,
        },
    )
    assert ext1.status_code == 200
    p_id_1 = ext1.json()["candidates"][0]["pending_rule_id"]

    appr1 = client.post(
        f"/api/v1/nlp/pending/{p_id_1}/approve",
        headers=admin_headers,
        json={
            "notes": "Reviewed without primary evidence checklist",
            "evidence_confirmed": False,
        },
    )
    assert appr1.status_code == 200
    data1 = appr1.json()
    assert data1["status"] == "APPROVED"
    assert "Audited as PROVISIONAL" in data1["reviewer_notes"]
    assert "Pending Evidence: Auditor did not confirm primary source evidence inspection" in data1["reviewer_notes"]

    # 2. Confirmed evidence with verified publication assigns VERIFIED
    ext2 = client.post(
        "/api/v1/nlp/extract",
        json={
            "raw_text": "Requires at least 245 in UTME with Mathematics for Statistics.",
            "citation": "JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026, p. 89",
            "source_page": 89,
            "programme_id": 1,
            "auto_queue": True,
        },
    )
    assert ext2.status_code == 200
    p_id_2 = ext2.json()["candidates"][0]["pending_rule_id"]

    appr2 = client.post(
        f"/api/v1/nlp/pending/{p_id_2}/approve",
        headers=admin_headers,
        json={
            "notes": "Primary evidence fully confirmed against official IBASS brochure",
            "evidence_confirmed": True,
            "source_citation": "JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026, p. 89",
            "source_page": 89,
        },
    )
    assert appr2.status_code == 200
    data2 = appr2.json()
    assert data2["status"] == "APPROVED"
    assert "Audited as VERIFIED" in data2["reviewer_notes"]
    assert "Evidence Verified: True" in data2["reviewer_notes"]


def test_correction_history_tracking(client, admin_headers):
    """Phase 2C.1: Tests that parameter overrides are explicitly tracked in reviewer notes audit trail."""
    ext = client.post(
        "/api/v1/nlp/extract",
        json={
            "raw_text": "Minimum UTME score of 260 required for Botany.",
            "citation": "JAMB Brochure 2025/2026, p. 92",
            "source_page": 92,
            "programme_id": 1,
            "auto_queue": True,
        },
    )
    assert ext.status_code == 200
    p_id = ext.json()["candidates"][0]["pending_rule_id"]

    # Override score parameter from 260 to 275
    appr = client.post(
        f"/api/v1/nlp/pending/{p_id}/approve",
        headers=admin_headers,
        json={
            "notes": "Score elevated by Departmental Academic Board",
            "modified_conditions": {
                "criterion": "MIN_SCORE",
                "operator": "GTE",
                "target_value": {"min_score": 275},
            },
            "evidence_confirmed": True,
            "source_citation": "JAMB Brochure 2025/2026, p. 92",
            "source_page": 92,
        },
    )
    assert appr.status_code == 200
    data = appr.json()
    assert "Condition Override:" in data["reviewer_notes"]
    assert '"min_score": 275' in data["reviewer_notes"]


def test_test_runner_isolation_and_instance_identity(client):
    """Phase 3 Task 1: Asserts dynamic port allocation, database safety, and instance identity verification."""
    from backend.app.core.database_safety import (
        find_free_port,
        verify_database_safety,
        verify_test_runner_isolation,
    )

    # 1. Port allocation returns a valid positive integer port
    port = find_free_port()
    assert isinstance(port, int)
    assert 1024 < port < 65535

    # 2. Database safety blocks operational database connections in test environment
    import pytest
    with pytest.raises(RuntimeError, match="CRITICAL TEST ISOLATION FAIL-SAFE"):
        verify_database_safety("sqlite:///./admission_dss.db")

    with pytest.raises(RuntimeError, match="CRITICAL TEST ISOLATION FAIL-SAFE"):
        verify_database_safety("postgresql://user:pass@ep-cool-db.aivencloud.com:5432/defaultdb")

    # 3. Instance identity check succeeds with matching instance ID against /health
    health_resp = client.get("/api/v1/health")
    assert health_resp.status_code == 200
    actual_instance_id = health_resp.json()["instance_id"]
    assert actual_instance_id.startswith("dss_inst_")

    # 4. Instance identity check raises RuntimeError on mismatched instance ID
    err_match = "TEST RUNNER ISOLATION BREACH: Test runner connected to wrong server instance"
    with pytest.raises(RuntimeError, match=err_match):
        import json
        from unittest.mock import patch, MagicMock
        with patch("urllib.request.urlopen") as mock_open:
            mock_ctx = MagicMock()
            mock_ctx.__enter__.return_value.read.return_value = json.dumps({
                "status": "healthy",
                "instance_id": "different_instance_9999",
                "environment": "test",
                "testing_mode": True,
            }).encode("utf-8")
            mock_open.return_value = mock_ctx
            verify_test_runner_isolation("http://127.0.0.1:8999/api/v1", "expected_instance_1111")


def test_prevent_misleading_verified_on_arbitrary_snippet(client, admin_headers):
    """Phase 3 Task 1: Asserts that arbitrary filler text fails Tier 4 corroboration and remains PROVISIONAL."""
    from backend.app.models.pending_rule import PendingExtractedRule, PendingStatus
    from backend.app.models.rule import RuleType
    from backend.app.db.session import SessionLocal

    # 1. Create a pending rule candidate with arbitrary non-corroborating text
    db = SessionLocal()
    pending = PendingExtractedRule(
        raw_text_snippet="The quick brown fox jumps over the lazy dog repeatedly without mentioning any criteria.",
        source_citation="Official Policy Document Volume 1, p. 12",
        source_page=12,
        programme_id=1,
        extracted_rule_type=RuleType.UTME_SCORE,
        extracted_rule_code="TEST_ARBITRARY_SCORE",
        description="Minimum UTME score requirement",
        extracted_conditions={
            "criterion": "MIN_SCORE",
            "operator": "GTE",
            "target_value": {"min_score": 220},
        },
        confidence_score=0.9,
        status=PendingStatus.PENDING_REVIEW,
    )
    db.add(pending)
    db.commit()
    db.refresh(pending)
    p_id = pending.id
    db.close()

    # Attempt to approve with reviewer attestation (evidence_confirmed=True)
    appr = client.post(
        f"/api/v1/nlp/pending/{p_id}/approve",
        headers=admin_headers,
        json={
            "notes": "Reviewer attestation provided",
            "evidence_confirmed": True,
            "source_citation": "JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026, p. 12",
            "source_page": 12,
        },
    )
    assert appr.status_code == 200
    data = appr.json()
    # Must NOT be VERIFIED! Must be downgraded to PROVISIONAL because snippet fails substantive corroboration
    assert "Audited as PROVISIONAL" in data["reviewer_notes"]
    assert "Tier 4" in data["reviewer_notes"]

    # 2. In contrast, when the snippet authentically corroborates the rule condition
    good_text = (
        "Minimum UTME aggregate cut-off score of 220 points required for admission consideration in Botany."
    )
    db = SessionLocal()
    pending_good = PendingExtractedRule(
        raw_text_snippet=good_text,
        source_citation="JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026, p. 12",
        source_page=12,
        programme_id=1,
        extracted_rule_type=RuleType.UTME_SCORE,
        extracted_rule_code="TEST_VALID_SCORE",
        description="Minimum UTME score requirement",
        extracted_conditions={
            "criterion": "MIN_SCORE",
            "operator": "GTE",
            "target_value": {"min_score": 220},
        },
        confidence_score=0.9,
        status=PendingStatus.PENDING_REVIEW,
    )
    db.add(pending_good)
    db.commit()
    db.refresh(pending_good)
    good_id = pending_good.id
    db.close()

    appr_good = client.post(
        f"/api/v1/nlp/pending/{good_id}/approve",
        headers=admin_headers,
        json={
            "notes": "Verified against authentic primary source text",
            "evidence_confirmed": True,
            "source_citation": "JAMB Unified Tertiary Matriculation Examination Brochure (IBASS) 2025/2026, p. 12",
            "source_page": 12,
        },
    )
    assert appr_good.status_code == 200
    data_good = appr_good.json()
    assert "Audited as VERIFIED" in data_good["reviewer_notes"]
    assert "Evidence Verified: True" in data_good["reviewer_notes"]
