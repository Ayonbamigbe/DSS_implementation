from backend.app.reasoning.predicates import (
    normalize_subject_name,
    check_utme_score,
    check_utme_subjects,
    check_olevel_requirements,
    check_sittings,
)
from backend.app.reasoning.types import (
    RuleEvaluationStatus,
    OLevelResultInput,
)


def test_normalize_subject_name():
    assert normalize_subject_name("maths") == "Mathematics"
    assert normalize_subject_name("eng") == "English Language"
    assert normalize_subject_name("PHYS") == "Physics"
    assert normalize_subject_name("crk") == "Christian Religious Studies"
    assert normalize_subject_name("Economics") == "Economics"


def test_check_utme_score_satisfied():
    trace = check_utme_score(
        candidate_score=240,
        condition_data={"min_score": 200},
        rule_code="TEST_SCORE",
        description="UTME Cut-off",
        citation="JAMB Brochure p.10",
    )
    assert trace.status == RuleEvaluationStatus.SATISFIED
    assert trace.candidate_value == 240
    assert "meets or exceeds" in trace.trace_message


def test_check_utme_score_violated():
    trace = check_utme_score(
        candidate_score=195,
        condition_data={"min_score": 200},
        rule_code="TEST_SCORE",
        description="UTME Cut-off",
        citation="JAMB Brochure p.10",
    )
    assert trace.status == RuleEvaluationStatus.VIOLATED
    assert "below the required minimum" in trace.trace_message


def test_check_utme_score_indeterminate():
    trace = check_utme_score(
        candidate_score=None,
        condition_data={"min_score": 200},
        rule_code="TEST_SCORE",
        description="UTME Cut-off",
        citation="JAMB Brochure p.10",
    )
    assert trace.status == RuleEvaluationStatus.INDETERMINATE
    assert "not been provided" in trace.trace_message


def test_check_utme_subjects_satisfied():
    trace = check_utme_subjects(
        candidate_subjects=["English Language", "Mathematics", "Physics", "Chemistry"],
        condition_data={
            "compulsory": ["English Language", "Mathematics", "Physics"],
            "electives": ["Chemistry", "Biology"],
            "min_electives": 1,
        },
        rule_code="TEST_SUBJ",
        description="UTME Subjects",
        citation="JAMB Brochure p.15",
    )
    assert trace.status == RuleEvaluationStatus.SATISFIED


def test_check_utme_subjects_missing_compulsory():
    trace = check_utme_subjects(
        candidate_subjects=["English Language", "Biology", "Economics", "Geography"],
        condition_data={
            "compulsory": ["English Language", "Mathematics", "Physics"],
            "electives": [],
            "min_electives": 0,
        },
        rule_code="TEST_SUBJ",
        description="UTME Subjects",
        citation="JAMB Brochure p.15",
    )
    assert trace.status == RuleEvaluationStatus.VIOLATED
    assert "Missing compulsory subject(s)" in trace.trace_message


def test_check_olevel_requirements_all_passed():
    qualifications = [
        OLevelResultInput(subject="English Language", grade="B3", sitting_number=1),
        OLevelResultInput(subject="Mathematics", grade="A1", sitting_number=1),
        OLevelResultInput(subject="Physics", grade="B2", sitting_number=1),
        OLevelResultInput(subject="Chemistry", grade="C4", sitting_number=1),
        OLevelResultInput(subject="Biology", grade="C5", sitting_number=1),
    ]
    trace = check_olevel_requirements(
        candidate_qualifications=qualifications,
        condition_data={
            "compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
            "min_grade": "C6",
            "min_total_credits": 5,
            "max_sittings": 2,
        },
        rule_code="TEST_OLEVEL",
        description="O-Level requirements",
        citation="WAEC Regulations",
    )
    assert trace.status == RuleEvaluationStatus.SATISFIED


def test_check_olevel_requirements_grade_failure():
    qualifications = [
        OLevelResultInput(subject="English Language", grade="B3", sitting_number=1),
        OLevelResultInput(subject="Mathematics", grade="A1", sitting_number=1),
        OLevelResultInput(subject="Physics", grade="D7", sitting_number=1),  # D7 is fail for credit
        OLevelResultInput(subject="Chemistry", grade="C4", sitting_number=1),
        OLevelResultInput(subject="Biology", grade="C5", sitting_number=1),
    ]
    trace = check_olevel_requirements(
        candidate_qualifications=qualifications,
        condition_data={
            "compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
            "min_grade": "C6",
            "min_total_credits": 5,
            "max_sittings": 2,
        },
        rule_code="TEST_OLEVEL",
        description="O-Level requirements",
        citation="WAEC Regulations",
    )
    assert trace.status == RuleEvaluationStatus.VIOLATED
    assert "Physics (Grade D7 is below C6)" in trace.trace_message


def test_check_sittings():
    trace_sat = check_sittings(
        candidate_sittings=1,
        condition_data={"max_sittings": 1},
        rule_code="TEST_SIT",
        description="Sitting limit",
        citation="UI Prospectus",
    )
    assert trace_sat.status == RuleEvaluationStatus.SATISFIED

    trace_vio = check_sittings(
        candidate_sittings=2,
        condition_data={"max_sittings": 1},
        rule_code="TEST_SIT",
        description="Sitting limit",
        citation="UI Prospectus",
    )
    assert trace_vio.status == RuleEvaluationStatus.VIOLATED
