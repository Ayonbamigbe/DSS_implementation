from backend.app.reasoning.engine import ConstraintReasoningEngine
from backend.app.reasoning.types import (
    CandidateProfileInput,
    OLevelResultInput,
    EvaluationVerdict,
)


def test_engine_fully_eligible_candidate():
    candidate = CandidateProfileInput(
        utme_score=260,
        utme_subjects=["English Language", "Mathematics", "Physics", "Chemistry"],
        sittings_count=1,
        olevel_results=[
            OLevelResultInput(subject="English Language", grade="B3"),
            OLevelResultInput(subject="Mathematics", grade="A1"),
            OLevelResultInput(subject="Physics", grade="B2"),
            OLevelResultInput(subject="Chemistry", grade="C4"),
            OLevelResultInput(subject="Biology", grade="C5"),
        ],
    )
    rules_data = [
        {
            "rule_code": "CS_SCORE",
            "rule_type": "UTME_SCORE",
            "description": "Cut-off 200",
            "source_citation": "JAMB Brochure p.10",
            "condition": {"min_score": 200},
        },
        {
            "rule_code": "CS_SUBJ",
            "rule_type": "UTME_SUBJECTS",
            "description": "UTME subjects",
            "source_citation": "JAMB Brochure p.10",
            "condition": {"compulsory": ["English Language", "Mathematics", "Physics", "Chemistry"]},
        },
        {
            "rule_code": "CS_OLEVEL",
            "rule_type": "OLEVEL_COMPULSORY",
            "description": "O-Level credits",
            "source_citation": "JAMB Brochure p.10",
            "condition": {
                "compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
                "min_grade": "C6",
                "min_total_credits": 5,
                "max_sittings": 2,
            },
        },
    ]

    result = ConstraintReasoningEngine.evaluate(
        candidate=candidate,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Science",
        institution_name="University of Lagos",
        admission_cycle="2025/2026",
        rules_data=rules_data,
    )

    assert result.verdict == EvaluationVerdict.ELIGIBLE
    assert len(result.satisfied_rules) == 3
    assert len(result.violated_rules) == 0
    assert "ELIGIBLE" in result.summary_explanation


def test_engine_ineligible_due_to_score():
    candidate = CandidateProfileInput(
        utme_score=185,  # Below 200
        utme_subjects=["English Language", "Mathematics", "Physics", "Chemistry"],
        sittings_count=1,
        olevel_results=[
            OLevelResultInput(subject="English Language", grade="B3"),
            OLevelResultInput(subject="Mathematics", grade="A1"),
            OLevelResultInput(subject="Physics", grade="B2"),
            OLevelResultInput(subject="Chemistry", grade="C4"),
            OLevelResultInput(subject="Biology", grade="C5"),
        ],
    )
    rules_data = [
        {
            "rule_code": "CS_SCORE",
            "rule_type": "UTME_SCORE",
            "description": "Cut-off 200",
            "source_citation": "JAMB Brochure p.10",
            "condition": {"min_score": 200},
        }
    ]

    result = ConstraintReasoningEngine.evaluate(
        candidate=candidate,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Science",
        institution_name="University of Lagos",
        admission_cycle="2025/2026",
        rules_data=rules_data,
    )

    assert result.verdict == EvaluationVerdict.INELIGIBLE
    assert len(result.violated_rules) == 1
    assert "INELIGIBLE" in result.summary_explanation


def test_engine_indeterminate_due_to_missing_score():
    candidate = CandidateProfileInput(
        utme_score=None,  # Missing score
        utme_subjects=["English Language", "Mathematics", "Physics", "Chemistry"],
        sittings_count=1,
        olevel_results=[],
    )
    rules_data = [
        {
            "rule_code": "CS_SCORE",
            "rule_type": "UTME_SCORE",
            "description": "Cut-off 200",
            "source_citation": "JAMB Brochure p.10",
            "condition": {"min_score": 200},
        }
    ]

    result = ConstraintReasoningEngine.evaluate(
        candidate=candidate,
        programme_id=1,
        programme_name="Computer Science",
        faculty_name="Science",
        institution_name="University of Lagos",
        admission_cycle="2025/2026",
        rules_data=rules_data,
    )

    assert result.verdict == EvaluationVerdict.INDETERMINATE
    assert len(result.indeterminate_rules) == 1
    assert "INDETERMINATE" in result.summary_explanation
