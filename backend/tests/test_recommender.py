from backend.app.reasoning.recommender import (
    compute_faculty_similarity,
    rank_recommendations,
)
from backend.app.reasoning.explainer import generate_explanation
from backend.app.reasoning.types import (
    CandidateProfileInput,
    EvaluationVerdict,
    RuleEvaluationStatus,
    RuleTrace,
)


def test_compute_faculty_similarity():
    assert compute_faculty_similarity("Science", "science") == 1.0
    # Science and Engineering are in science_tech cluster
    assert compute_faculty_similarity("Science", "Engineering") == 0.75
    # Science and Arts are in incompatible clusters
    assert compute_faculty_similarity("Science", "Arts") == 0.0


def test_rank_recommendations():
    candidate = CandidateProfileInput(
        utme_score=250,
        sittings_count=1,
        preferred_institution_type="Federal",
    )
    eligible_programmes = [
        {
            "id": 2,
            "name": "Information Technology",
            "faculty_name": "Science",
            "institution_id": 1,
            "institution_name": "University of Lagos",
            "institution_code": "UNILAG",
            "institution_type": "Federal",
            "min_score": 190,
            "satisfied_summary": ["Passed all conditions"],
        },
        {
            "id": 3,
            "name": "Mechanical Engineering",
            "faculty_name": "Engineering",
            "institution_id": 1,
            "institution_name": "University of Lagos",
            "institution_code": "UNILAG",
            "institution_type": "Federal",
            "min_score": 200,
            "satisfied_summary": ["Passed all conditions"],
        },
        {
            "id": 4,
            "name": "Political Science",
            "faculty_name": "Social Sciences",
            "institution_id": 2,
            "institution_name": "Obafemi Awolowo University",
            "institution_code": "OAU",
            "institution_type": "Federal",
            "min_score": 200,
            "satisfied_summary": ["Passed all conditions"],
        },
    ]

    recs = rank_recommendations(
        candidate=candidate,
        target_programme_id=1,
        target_faculty="Science",
        eligible_programmes=eligible_programmes,
        target_institution_id=1,
        preferred_institution_type="Federal",
    )

    # Political Science must be pruned due to discipline incompatibility (0.0 similarity)
    assert len(recs) == 2
    # Information Technology should rank first due to higher faculty similarity (Science vs Science)
    assert recs[0].programme_name == "Information Technology"
    assert recs[1].programme_name == "Mechanical Engineering"
    assert recs[0].match_score > recs[1].match_score
    assert "Shares same faculty" in recs[0].rationale


def test_generate_explanation_indeterminate():
    traces = [
        RuleTrace(
            rule_code="TEST_SCORE",
            rule_type="UTME_SCORE",
            description="Score cut-off",
            status=RuleEvaluationStatus.INDETERMINATE,
            candidate_value=None,
            required_value=">= 200",
            trace_message="Score was not provided",
            policy_citation="JAMB Brochure p.10",
        )
    ]
    explanation = generate_explanation(
        verdict=EvaluationVerdict.INDETERMINATE,
        programme_name="Computer Science",
        institution_name="UNILAG",
        admission_cycle="2025/2026",
        traces=traces,
    )
    assert "INDETERMINATE" in explanation
    assert "Missing UTME_SCORE" in explanation
