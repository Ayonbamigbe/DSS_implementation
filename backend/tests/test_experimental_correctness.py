"""
Regression test suite verifying experimental correctness, boundary behavior,
authoritative policy safeguards, explanation traces, and recommendation feasibility.

Part E Deliverable for Chapter Four Evaluation.
"""

from backend.app.reasoning.types import (
    CandidateProfileInput,
    OLevelResultInput,
    EvaluationVerdict,
    RuleEvaluationStatus,
)
from backend.app.reasoning.engine import ConstraintReasoningEngine
from backend.app.reasoning.recommender import classify_faculty, compute_faculty_similarity


def _make_candidate(
    score=250,
    subjects=None,
    olevel_grades=None,
    sittings=1,
):
    if subjects is None:
        subjects = ["English Language", "Mathematics", "Physics", "Chemistry"]
    if olevel_grades is None:
        olevel_grades = {
            "English Language": "B2",
            "Mathematics": "A1",
            "Physics": "B2",
            "Chemistry": "B3",
            "Biology": "B3",
        }
    olevel_results = [
        OLevelResultInput(subject=s, grade=g, sitting_number=1)
        for s, g in olevel_grades.items()
    ]
    return CandidateProfileInput(
        utme_score=score,
        utme_subjects=subjects,
        olevel_results=olevel_results,
        sittings_count=sittings,
        state_of_origin="Lagos",
        preferred_institution_type="Federal",
    )


def _get_verified_cs_rules():
    return [
        {
            "id": 1,
            "rule_code": "RULE_CS_SCORE",
            "rule_type": "UTME_SCORE",
            "description": "Cut-off 200",
            "source_citation": "Handbook 2025 p. 45",
            "verification_status": "VERIFIED",
            "condition": {"min_score": 200},
        },
        {
            "id": 2,
            "rule_code": "RULE_CS_SUB",
            "rule_type": "UTME_SUBJECTS",
            "description": "UTME subjects",
            "source_citation": "JAMB IBASS p. 88",
            "verification_status": "VERIFIED",
            "condition": {
                "compulsory": ["English Language", "Mathematics", "Physics", "Chemistry"],
                "electives": [],
                "min_electives": 0,
            },
        },
        {
            "id": 3,
            "rule_code": "RULE_CS_OLEVEL",
            "rule_type": "OLEVEL_COMPULSORY",
            "description": "5 credits including English, Math, Physics, Chemistry",
            "source_citation": "Handbook p. 45",
            "verification_status": "VERIFIED",
            "condition": {
                "compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
                "min_total_credits": 5,
                "max_sittings": 2,
            },
        },
        {
            "id": 4,
            "rule_code": "RULE_CS_SITTINGS",
            "rule_type": "OLEVEL_SITTINGS",
            "description": "Max 2 sittings",
            "source_citation": "Regulations 2025",
            "verification_status": "VERIFIED",
            "condition": {"max_sittings": 2},
        },
    ]


def test_score_threshold_boundaries():
    rules = _get_verified_cs_rules()

    # Exact Cut-off - 1 -> INELIGIBLE
    cand_fail = _make_candidate(score=199)
    res_fail = ConstraintReasoningEngine.evaluate(
        candidate=cand_fail,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Faculty of Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules,
    )
    assert res_fail.verdict == EvaluationVerdict.INELIGIBLE
    assert any(t.rule_type == "UTME_SCORE" and t.status == RuleEvaluationStatus.VIOLATED for t in res_fail.traces)

    # Exact Cut-off (200) -> ELIGIBLE
    cand_pass = _make_candidate(score=200)
    res_pass = ConstraintReasoningEngine.evaluate(
        candidate=cand_pass,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Faculty of Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules,
    )
    assert res_pass.verdict == EvaluationVerdict.ELIGIBLE

    # Cut-off + 1 (201) -> ELIGIBLE
    cand_above = _make_candidate(score=201)
    res_above = ConstraintReasoningEngine.evaluate(
        candidate=cand_above,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Faculty of Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules,
    )
    assert res_above.verdict == EvaluationVerdict.ELIGIBLE


def test_required_subjects_and_electives():
    rules = _get_verified_cs_rules()

    # Missing compulsory Physics (replaced with Biology)
    cand_mismatch = _make_candidate(subjects=["English Language", "Mathematics", "Biology", "Agricultural Science"])
    res = ConstraintReasoningEngine.evaluate(
        candidate=cand_mismatch,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Faculty of Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules,
    )
    assert res.verdict == EvaluationVerdict.INELIGIBLE
    sub_trace = next(t for t in res.traces if t.rule_type == "UTME_SUBJECTS")
    assert sub_trace.status == RuleEvaluationStatus.VIOLATED
    assert "Physics" in sub_trace.trace_message

    # Fewer than 4 subjects provided -> INDETERMINATE
    cand_incomplete = _make_candidate(subjects=["English Language", "Mathematics"])
    res_inc = ConstraintReasoningEngine.evaluate(
        candidate=cand_incomplete,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Faculty of Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules,
    )
    assert res_inc.verdict == EvaluationVerdict.INDETERMINATE


def test_olevel_credit_and_grade_requirements():
    rules = _get_verified_cs_rules()

    # Compulsory subject Mathematics has D7 (below C6) -> INELIGIBLE
    cand_d7 = _make_candidate(
        olevel_grades={
            "English Language": "B2",
            "Mathematics": "D7",
            "Physics": "B2",
            "Chemistry": "B3",
            "Biology": "B3",
        }
    )
    res_d7 = ConstraintReasoningEngine.evaluate(
        candidate=cand_d7,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Faculty of Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules,
    )
    assert res_d7.verdict == EvaluationVerdict.INELIGIBLE
    ol_trace = next(t for t in res_d7.traces if t.rule_type == "OLEVEL_COMPULSORY")
    assert ol_trace.status == RuleEvaluationStatus.VIOLATED
    assert "Mathematics" in ol_trace.trace_message

    # Total credits fewer than 5 (only 4 credits) -> INELIGIBLE
    cand_4cred = _make_candidate(
        olevel_grades={
            "English Language": "B2",
            "Mathematics": "A1",
            "Physics": "B2",
            "Chemistry": "B3",
        }
    )
    res_4cred = ConstraintReasoningEngine.evaluate(
        candidate=cand_4cred,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Faculty of Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules,
    )
    assert res_4cred.verdict == EvaluationVerdict.INELIGIBLE
    ol_trace4 = next(t for t in res_4cred.traces if t.rule_type == "OLEVEL_COMPULSORY")
    assert ol_trace4.status == RuleEvaluationStatus.VIOLATED
    assert "fewer than required 5" in ol_trace4.trace_message


def test_sitting_restrictions():
    # Clinical programme strictly requiring 1 sitting
    rules_single = [
        {
            "id": 10,
            "rule_code": "RULE_MBBS_SITTINGS",
            "rule_type": "OLEVEL_SITTINGS",
            "description": "Strictly 1 sitting",
            "source_citation": "Regulations Clause 4",
            "verification_status": "VERIFIED",
            "condition": {"max_sittings": 1},
        }
    ]

    cand_2sits = _make_candidate(sittings=2)
    res = ConstraintReasoningEngine.evaluate(
        candidate=cand_2sits,
        programme_id=1,
        programme_name="Medicine and Surgery",
        faculty_name="College of Medicine",
        institution_name="UI",
        admission_cycle="2025/2026",
        rules_data=rules_single,
    )
    assert res.verdict == EvaluationVerdict.INELIGIBLE
    sit_trace = next(t for t in res.traces if t.rule_type == "OLEVEL_SITTINGS")
    assert sit_trace.status == RuleEvaluationStatus.VIOLATED
    assert "strictly permits only 1" in sit_trace.trace_message


def test_missing_information_yields_indeterminate():
    rules = _get_verified_cs_rules()

    # Null UTME score (awaiting JAMB) -> INDETERMINATE
    cand_no_score = _make_candidate(score=None)
    res_no_score = ConstraintReasoningEngine.evaluate(
        candidate=cand_no_score,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Faculty of Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules,
    )
    assert res_no_score.verdict == EvaluationVerdict.INDETERMINATE

    # Empty O-Level qualifications (awaiting WAEC) -> INDETERMINATE
    cand_no_olevel = CandidateProfileInput(
        utme_score=250,
        utme_subjects=["English Language", "Mathematics", "Physics", "Chemistry"],
        olevel_results=[],
        sittings_count=1,
    )
    res_no_ol = ConstraintReasoningEngine.evaluate(
        candidate=cand_no_olevel,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Faculty of Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules,
    )
    assert res_no_ol.verdict == EvaluationVerdict.INDETERMINATE


def test_unverified_and_unsupported_policies_communicate_uncertainty():
    # All criteria satisfied, but rule is PROVISIONAL -> INDETERMINATE
    rules_prov = [
        {
            "id": 50,
            "rule_code": "RULE_PROV_SCORE",
            "rule_type": "UTME_SCORE",
            "description": "Provisional cut-off",
            "source_citation": "Draft bulletin",
            "verification_status": "PROVISIONAL",
            "condition": {"min_score": 180},
        }
    ]
    cand = _make_candidate(score=220)
    res_prov = ConstraintReasoningEngine.evaluate(
        candidate=cand,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Faculty of Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules_prov,
    )
    assert res_prov.verdict == EvaluationVerdict.INDETERMINATE

    # Rule is UNSUPPORTED -> INDETERMINATE
    rules_unsupp = [
        {
            "id": 51,
            "rule_code": "RULE_UNSUPP_SCORE",
            "rule_type": "UTME_SCORE",
            "description": "Unsupported cut-off",
            "source_citation": "Web rumor",
            "verification_status": "UNSUPPORTED",
            "condition": {"min_score": 180},
        }
    ]
    res_unsupp = ConstraintReasoningEngine.evaluate(
        candidate=cand,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Faculty of Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules_unsupp,
    )
    assert res_unsupp.verdict == EvaluationVerdict.INDETERMINATE


def test_explanation_trace_integrity():
    rules = _get_verified_cs_rules()
    cand = _make_candidate(score=220)
    res = ConstraintReasoningEngine.evaluate(
        candidate=cand,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Faculty of Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules,
    )

    # All traces must retain valid citation metadata
    for t in res.traces:
        assert bool(t.policy_citation)
        assert bool(t.trace_message)
        assert t.rule_type in ["UTME_SCORE", "UTME_SUBJECTS", "OLEVEL_COMPULSORY", "OLEVEL_SITTINGS"]

    # Explanation text must cite programme, institution, and outcome
    assert "Computer Science" in res.summary_explanation
    assert "UNILAG" in res.summary_explanation
    assert "ELIGIBLE" in res.summary_explanation


def test_recommendation_feasibility_and_discipline_guard():
    # Test faculty domain classification
    assert classify_faculty("Faculty of Engineering") == "science_tech"
    assert classify_faculty("College of Medicine") == "medical_health"
    assert classify_faculty("Faculty of Management Sciences") == "social_mgmt"
    assert classify_faculty("Faculty of Law") == "arts_humanities"

    # Engineering <-> Accounting similarity is strictly 0.0 (pruned)
    assert compute_faculty_similarity("Faculty of Engineering", "Faculty of Management Sciences") == 0.0
    # Engineering <-> Science similarity is 0.75 (same STEM cluster)
    assert compute_faculty_similarity("Faculty of Engineering", "Faculty of Science") == 0.75

    # Test that ineligible candidate only receives alternatives they are 100% ELIGIBLE for
    rules_eng = [
        {
            "id": 1,
            "rule_code": "RULE_ENG_SCORE",
            "rule_type": "UTME_SCORE",
            "description": "Cut-off 250",
            "source_citation": "Handbook p. 60",
            "verification_status": "VERIFIED",
            "condition": {"min_score": 250},
        }
    ]
    catalog = [
        {
            "id": 201,
            "name": "Physics",
            "faculty_name": "Faculty of Science",
            "institution_id": 1,
            "institution_name": "UNILAG",
            "institution_code": "UNILAG",
            "institution_type": "Federal",
            "min_score": 180,
            "rules": [
                {
                    "rule_type": "UTME_SCORE",
                    "rule_code": "RULE_PHYS_SCORE",
                    "description": "Cut-off 180",
                    "source_citation": "Handbook p. 48",
                    "verification_status": "VERIFIED",
                    "condition": {"min_score": 180},
                }
            ],
        },
        {
            "id": 301,
            "name": "Accounting",
            "faculty_name": "Faculty of Management Sciences",
            "institution_id": 1,
            "institution_name": "UNILAG",
            "institution_code": "UNILAG",
            "institution_type": "Federal",
            "min_score": 180,
            "rules": [
                {
                    "rule_type": "UTME_SCORE",
                    "rule_code": "RULE_ACCT_SCORE",
                    "description": "Cut-off 180",
                    "source_citation": "Handbook p. 70",
                    "verification_status": "VERIFIED",
                    "condition": {"min_score": 180},
                }
            ],
        },
        {
            "id": 999,
            "name": "Robotics (Provisional)",
            "faculty_name": "Faculty of Engineering",
            "institution_id": 1,
            "institution_name": "UNILAG",
            "institution_code": "UNILAG",
            "institution_type": "Federal",
            "min_score": 180,
            "rules": [
                {
                    "rule_type": "UTME_SCORE",
                    "rule_code": "RULE_ROBOT_PROV",
                    "description": "Provisional cut-off 180",
                    "source_citation": "Draft",
                    "verification_status": "PROVISIONAL",
                    "condition": {"min_score": 180},
                }
            ],
        },
    ]

    cand_eng_ineligible = _make_candidate(score=220)  # Fails cut-off 250 for Engineering
    res_eng = ConstraintReasoningEngine.evaluate(
        candidate=cand_eng_ineligible,
        programme_id=1,
        programme_name="Mechanical Engineering",
        faculty_name="Faculty of Engineering",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        rules_data=rules_eng,
        candidate_catalog=catalog,
    )
    assert res_eng.verdict == EvaluationVerdict.INELIGIBLE
    recs = res_eng.recommended_alternatives

    # Physics (Faculty of Science) should be recommended
    rec_names = [r.programme_name for r in recs]
    assert "Physics" in rec_names

    # Accounting (Management Sciences) MUST NOT be recommended (Discipline Contamination Guard)
    assert "Accounting" not in rec_names

    # Robotics (Provisional) MUST NOT be recommended (Unverified policy exclusion)
    assert "Robotics (Provisional)" not in rec_names
