def test_health_endpoint(client):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["database"] == "connected"


def test_list_institutions(client):
    response = client.get("/api/v1/institutions")
    assert response.status_code == 200
    institutions = response.json()
    assert len(institutions) >= 5
    codes = [i["code"] for i in institutions]
    assert "UNILAG" in codes
    assert "UI" in codes


def test_list_programmes(client):
    response = client.get("/api/v1/programmes")
    assert response.status_code == 200
    programmes = response.json()
    assert len(programmes) >= 5
    names = [p["name"] for p in programmes]
    assert "Computer Science" in names


def test_evaluate_candidate_api_eligible(client):
    # Find Computer Science at UNILAG
    progs_resp = client.get("/api/v1/programmes?search=Computer Science")
    assert progs_resp.status_code == 200
    progs = progs_resp.json()
    unilag_cs = next(p for p in progs if p["institution_code"] == "UNILAG")

    payload = {
        "programme_id": unilag_cs["id"],
        "utme_score": 245,
        "utme_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
        "sittings_count": 1,
        "olevel_results": [
            {"subject": "English Language", "grade": "B3", "sitting_number": 1},
            {"subject": "Mathematics", "grade": "A1", "sitting_number": 1},
            {"subject": "Physics", "grade": "B2", "sitting_number": 1},
            {"subject": "Chemistry", "grade": "C4", "sitting_number": 1},
            {"subject": "Biology", "grade": "C5", "sitting_number": 1},
        ],
    }

    resp = client.post("/api/v1/evaluate", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["verdict"] == "ELIGIBLE"
    assert len(data["violated_rules"]) == 0
    assert len(data["satisfied_rules"]) > 0
    assert "JAMB Brochure" in data["summary_explanation"]
    assert data["assessment_id"] is not None

    # Verify assessment audit retrieval
    audit_resp = client.get(f"/api/v1/assessments/{data['assessment_id']}")
    assert audit_resp.status_code == 200
    audit_data = audit_resp.json()
    assert audit_data["verdict"] == "ELIGIBLE"


def test_evaluate_candidate_api_ineligible_with_recommendations(client):
    # Candidate with D7 in Physics applying for UNILAG CS
    progs_resp = client.get("/api/v1/programmes?search=Computer Science")
    progs = progs_resp.json()
    unilag_cs = next(p for p in progs if p["institution_code"] == "UNILAG")

    payload = {
        "programme_id": unilag_cs["id"],
        "utme_score": 215,
        "utme_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
        "sittings_count": 1,
        "olevel_results": [
            {"subject": "English Language", "grade": "C4", "sitting_number": 1},
            {"subject": "Mathematics", "grade": "B3", "sitting_number": 1},
            {"subject": "Physics", "grade": "D7", "sitting_number": 1},  # Fails credit check
            {"subject": "Chemistry", "grade": "C5", "sitting_number": 1},
            {"subject": "Biology", "grade": "C6", "sitting_number": 1},
        ],
    }

    resp = client.post("/api/v1/evaluate", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["verdict"] == "INELIGIBLE"
    assert len(data["violated_rules"]) >= 1


def test_chat_slot_filling_and_guidance(client):
    msg = (
        "I scored 230 in JAMB and had Maths B3, English C4, Physics B2, Chemistry C5, Biology C6. "
        "Can I study Computer Science at UNILAG?"
    )
    chat_payload = {"message": msg}

    resp = client.post("/api/v1/chat/message", json=chat_payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["updated_profile"]["utme_score"] == 230
    assert len(data["updated_profile"]["olevel_results"]) >= 4
    assert data["target_programme_name"] is not None
    assert "ELIGIBLE" in data["reply"]


def test_list_policy_documents(client):
    response = client.get("/api/v1/policy-documents")
    assert response.status_code == 200
    docs = response.json()
    assert len(docs) >= 15
    types = {d["document_type"] for d in docs}
    assert "JAMB Brochure & Guidelines" in types
    assert "University Prospectus" in types
    assert "Institutional Screening Notice" in types
    assert "Departmental Admission Requirements" in types
    assert "Official O-Level Examination Guidance" in types

    # Test filtering by category
    jamb_resp = client.get("/api/v1/policy-documents?document_type=JAMB%20Brochure%20%26%20Guidelines")
    assert jamb_resp.status_code == 200
    jamb_docs = jamb_resp.json()
    assert all(d["document_type"] == "JAMB Brochure & Guidelines" for d in jamb_docs)
    assert len(jamb_docs) >= 1
