"""
Targeted regression tests for DSS runtime compatibility, O-Level elective reasoning,
canonical normalisation, institutional exceptions, minimum age enforcement,
and prevention of false ELIGIBLE verdicts caused by skipped rules.
"""

from backend.app.reasoning.types import (
    CandidateProfileInput,
    OLevelResultInput,
    EvaluationVerdict,
    RuleEvaluationStatus,
)
from backend.app.reasoning.predicates import (
    check_olevel_requirements,
    check_utme_subjects,
    check_institutional_exception,
    map_research_rule_to_production_schema,
)
from backend.app.reasoning.engine import ConstraintReasoningEngine


def _make_candidate(
    score=250,
    subjects=None,
    olevel_grades=None,
    sittings=1,
    age=17,
    dob=None,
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
        age=age,
        date_of_birth=dob,
    )


# ---------------------------------------------------------------------------
# 1. Valid Chemistry Elective & Valid Biology Alternative
# ---------------------------------------------------------------------------
def test_valid_chemistry_elective():
    """Verify that a valid Chemistry elective satisfies the elective condition."""
    qualifications = [
        OLevelResultInput(subject="English Language", grade="B2"),
        OLevelResultInput(subject="Mathematics", grade="A1"),
        OLevelResultInput(subject="Physics", grade="B2"),
        OLevelResultInput(subject="Further Mathematics", grade="B3"),
        OLevelResultInput(subject="Chemistry", grade="C4"),
    ]
    condition = {
        "compulsory_subjects": ["English Language", "Mathematics", "Physics", "Further Mathematics"],
        "electives": ["Chemistry", "Biology"],
        "min_electives": 1,
        "min_total_credits": 5,
        "min_grade": "C6",
    }
    trace = check_olevel_requirements(
        candidate_qualifications=qualifications,
        condition_data=condition,
        rule_code="TEST_CS_CHEM_ELEC",
        description="Computer Science O-Level",
        citation="UNILAG 2025 brochure p.23",
    )
    assert trace.status == RuleEvaluationStatus.SATISFIED
    assert "Chemistry" in trace.candidate_value["passed_electives"]
    assert "satisfies O-Level condition" in trace.trace_message


def test_valid_biology_alternative():
    """Verify that Biology satisfies the elective alternative in lieu of Chemistry."""
    qualifications = [
        OLevelResultInput(subject="English Language", grade="B2"),
        OLevelResultInput(subject="Mathematics", grade="A1"),
        OLevelResultInput(subject="Physics", grade="B2"),
        OLevelResultInput(subject="Further Mathematics", grade="B3"),
        OLevelResultInput(subject="Biology", grade="C4"),
    ]
    condition = {
        "compulsory_subjects": ["English Language", "Mathematics", "Physics", "Further Mathematics"],
        "electives": ["Chemistry", "Biology"],
        "min_electives": 1,
        "min_total_credits": 5,
        "min_grade": "C6",
    }
    trace = check_olevel_requirements(
        candidate_qualifications=qualifications,
        condition_data=condition,
        rule_code="TEST_CS_BIO_ELEC",
        description="Computer Science O-Level",
        citation="UNILAG 2025 brochure p.23",
    )
    assert trace.status == RuleEvaluationStatus.SATISFIED
    assert "Biology" in trace.candidate_value["passed_electives"]


# ---------------------------------------------------------------------------
# 2. Invalid Fifth O-Level Elective & Insufficient Elective Count
# ---------------------------------------------------------------------------
def test_invalid_fifth_olevel_elective():
    """Verify that an unapproved fifth subject fails the required elective clause."""
    qualifications = [
        OLevelResultInput(subject="English Language", grade="B2"),
        OLevelResultInput(subject="Mathematics", grade="A1"),
        OLevelResultInput(subject="Physics", grade="B2"),
        OLevelResultInput(subject="Further Mathematics", grade="B3"),
        OLevelResultInput(subject="Geography", grade="C4"),  # Geography not in [Chemistry, Biology]
    ]
    condition = {
        "compulsory_subjects": ["English Language", "Mathematics", "Physics", "Further Mathematics"],
        "electives": ["Chemistry", "Biology"],
        "min_electives": 1,
        "min_total_credits": 5,
        "min_grade": "C6",
    }
    trace = check_olevel_requirements(
        candidate_qualifications=qualifications,
        condition_data=condition,
        rule_code="TEST_CS_INVALID_ELEC",
        description="Computer Science O-Level",
        citation="UNILAG 2025 brochure p.23",
    )
    assert trace.status == RuleEvaluationStatus.VIOLATED
    expected_msg = "Requires at least 1 credit(s) from allowed electives [Chemistry, Biology], but found 0"
    assert expected_msg in trace.trace_message


def test_insufficient_elective_count():
    """Verify that having fewer electives than required fails even with 5 total credits."""
    qualifications = [
        OLevelResultInput(subject="English Language", grade="B2"),
        OLevelResultInput(subject="Mathematics", grade="A1"),
        OLevelResultInput(subject="Economics", grade="B3"),
        OLevelResultInput(subject="Financial Accounting", grade="C4"),  # 1 elective
        OLevelResultInput(subject="Music", grade="C5"),  # Not in allowed electives
    ]
    condition = {
        "compulsory_subjects": ["English Language", "Mathematics", "Economics"],
        "electives": ["Financial Accounting", "Commerce", "Government", "Geography"],
        "min_electives": 2,
        "min_total_credits": 5,
        "min_grade": "C6",
    }
    trace = check_olevel_requirements(
        candidate_qualifications=qualifications,
        condition_data=condition,
        rule_code="TEST_ACCT_INSUFF_ELEC",
        description="Accounting O-Level",
        citation="UNILAG 2025 brochure p.19",
    )
    assert trace.status == RuleEvaluationStatus.VIOLATED
    assert "Requires at least 2 credit(s) from allowed electives" in trace.trace_message
    assert "but found 1" in trace.trace_message


def test_exactly_five_credits_with_invalid_subject():
    """Verify that having exactly 5 credits fails when the fifth subject is unapproved."""
    qualifications = [
        OLevelResultInput(subject="English Language", grade="B2"),
        OLevelResultInput(subject="Mathematics", grade="A1"),
        OLevelResultInput(subject="Physics", grade="B2"),
        OLevelResultInput(subject="Chemistry", grade="B3"),
        OLevelResultInput(subject="Christian Religious Studies", grade="C4"),  # CRS not in Building electives
    ]
    condition = {
        "compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
        "electives": ["Technical Drawing", "Building Construction", "Economics", "Geography"],
        "min_electives": 1,
        "min_credits": 5,  # Tests min_credits canonical normalisation
        "min_grade": "C6",
    }
    trace = check_olevel_requirements(
        candidate_qualifications=qualifications,
        condition_data=condition,
        rule_code="TEST_BLD_INVALID_SUBJ",
        description="Building Technology O-Level",
        citation="UNILAG 2025 brochure p.17",
    )
    assert trace.status == RuleEvaluationStatus.VIOLATED
    assert "Requires at least 1 credit(s) from allowed electives" in trace.trace_message


# ---------------------------------------------------------------------------
# 3. Valid and Invalid UTME Combinations
# ---------------------------------------------------------------------------
def test_valid_and_invalid_utme_combinations():
    """Verify UTME combinations with compulsory subjects and elective alternatives."""
    cond = {
        "compulsory": ["English Language", "Mathematics", "Physics"],
        "electives": ["Chemistry", "Biology"],
        "min_electives": 1,
    }

    # Valid with Chemistry
    trace_chem = check_utme_subjects(
        candidate_subjects=["English Language", "Mathematics", "Physics", "Chemistry"],
        condition_data=cond,
        rule_code="UTME_TEST",
        description="UTME Subjects",
        citation="JAMB IBASS",
    )
    assert trace_chem.status == RuleEvaluationStatus.SATISFIED

    # Valid with Biology
    trace_bio = check_utme_subjects(
        candidate_subjects=["English Language", "Mathematics", "Physics", "Biology"],
        condition_data=cond,
        rule_code="UTME_TEST",
        description="UTME Subjects",
        citation="JAMB IBASS",
    )
    assert trace_bio.status == RuleEvaluationStatus.SATISFIED

    # Invalid: unapproved elective (Literature in English)
    trace_lit = check_utme_subjects(
        candidate_subjects=["English Language", "Mathematics", "Physics", "Literature in English"],
        condition_data=cond,
        rule_code="UTME_TEST",
        description="UTME Subjects",
        citation="JAMB IBASS",
    )
    assert trace_lit.status == RuleEvaluationStatus.VIOLATED
    assert "Requires 1 of [Chemistry, Biology]" in trace_lit.trace_message

    # Incomplete: fewer than 4 subjects
    trace_incomp = check_utme_subjects(
        candidate_subjects=["English Language", "Mathematics", "Physics"],
        condition_data=cond,
        rule_code="UTME_TEST",
        description="UTME Subjects",
        citation="JAMB IBASS",
    )
    assert trace_incomp.status == RuleEvaluationStatus.INDETERMINATE


# ---------------------------------------------------------------------------
# 4. Mathematics Pass vs Credit Requirements (UNN Mass Comm Concession)
# ---------------------------------------------------------------------------
def test_mathematics_pass_versus_credit_requirements():
    """
    Verify distinction between compulsory credit (C6) and concessional pass (D7/E8).
    """
    cand = _make_candidate(
        olevel_grades={
            "English Language": "B2",
            "Literature in English": "B3",
            "Government": "C4",
            "Economics": "C5",
            "Christian Religious Studies": "C6",
            "Mathematics": "D7",  # Pass, not credit
        }
    )

    # 4A. Standard Compulsory Credit Rule -> VIOLATED because D7 < C6
    std_rules = [
        {
            "id": 1,
            "rule_code": "STD_OLEVEL",
            "rule_type": "OLEVEL_COMPULSORY",
            "description": "Compulsory credits including Mathematics",
            "source_citation": "Standard Regulations",
            "verification_status": "VERIFIED",
            "condition": {
                "compulsory_subjects": ["English Language", "Mathematics"],
                "min_total_credits": 5,
                "min_grade": "C6",
            },
        }
    ]
    res_std = ConstraintReasoningEngine.evaluate(
        candidate=cand,
        programme_id=1,
        programme_name="General Programme",
        faculty_name="Faculty of Arts",
        institution_name="UNN",
        admission_cycle="2025/2026",
        rules_data=std_rules,
    )
    assert res_std.verdict == EvaluationVerdict.INELIGIBLE
    assert any("Mathematics (Grade D7 is below C6)" in t.trace_message for t in res_std.traces)

    # 4B. UNN Mass Comm Concessional Pass Rule -> ELIGIBLE because D7 meets E8 concession
    unn_rules = [
        {
            "id": 10,
            "rule_code": "UNN_MC_SCORE",
            "rule_type": "UTME_SCORE",
            "description": "UTME Cut-off 200",
            "source_citation": "UNN Prospectus",
            "verification_status": "VERIFIED",
            "condition": {"min_score": 200},
        },
        {
            "id": 11,
            "rule_code": "UNN_MC_OLEVEL",
            "rule_type": "OLEVEL_COMPULSORY",
            "description": "Five credits including English and Literature",
            "source_citation": "UNN Department of Mass Communication",
            "verification_status": "VERIFIED",
            "condition": {
                "compulsory_subjects": ["English Language", "Literature in English"],
                "min_total_credits": 5,
                "min_grade": "C6",
            },
        },
        {
            "id": 12,
            "rule_code": "UNN_MC_MATHS_WAIVER",
            "rule_type": "INSTITUTIONAL_EXCEPTION",
            "description": "Concessional pass in Mathematics (D7/E8 accepted)",
            "source_citation": "UNN Department of Mass Communication",
            "verification_status": "VERIFIED",
            "condition": {
                "waiver_type": "CONCESSIONAL_PASS",
                "subject": "Mathematics",
                "allowed_pass": "E8",
            },
        },
    ]
    res_unn = ConstraintReasoningEngine.evaluate(
        candidate=cand,
        programme_id=2,
        programme_name="Mass Communication",
        faculty_name="Faculty of Arts",
        institution_name="University of Nigeria, Nsukka",
        admission_cycle="2025/2026",
        rules_data=unn_rules,
    )
    assert res_unn.verdict == EvaluationVerdict.ELIGIBLE
    waiver_trace = next(t for t in res_unn.traces if t.rule_code == "UNN_MC_MATHS_WAIVER")
    assert waiver_trace.status == RuleEvaluationStatus.SATISFIED
    assert "satisfying concessional pass requirement" in waiver_trace.trace_message

    # 4C. Candidate with F9 in Mathematics -> INELIGIBLE under concession
    cand_f9 = _make_candidate(
        olevel_grades={
            "English Language": "B2",
            "Literature in English": "B3",
            "Government": "C4",
            "Economics": "C5",
            "Christian Religious Studies": "C6",
            "Mathematics": "F9",  # Complete Fail
        }
    )
    res_f9 = ConstraintReasoningEngine.evaluate(
        candidate=cand_f9,
        programme_id=2,
        programme_name="Mass Communication",
        faculty_name="Faculty of Arts",
        institution_name="University of Nigeria, Nsukka",
        admission_cycle="2025/2026",
        rules_data=unn_rules,
    )
    assert res_f9.verdict == EvaluationVerdict.INELIGIBLE
    f9_trace = next(t for t in res_f9.traces if t.rule_code == "UNN_MC_MATHS_WAIVER")
    assert f9_trace.status == RuleEvaluationStatus.VIOLATED
    assert "fails required concessional pass grade of E8" in f9_trace.trace_message


# ---------------------------------------------------------------------------
# 5. Unsupported Institutional Exception
# ---------------------------------------------------------------------------
def test_unsupported_institutional_exception():
    """
    Verify that an unresolvable or custom institutional exception yields INDETERMINATE,
    preventing unwarranted automated acceptance.
    """
    cand = _make_candidate()
    trace = check_institutional_exception(
        candidate=cand,
        condition_data={"waiver_type": "DE_FACULTY_BOARD_APPROVAL", "requires_interview": True},
        rule_code="EXC_UNSUPPORTED",
        description="Direct entry interview waiver requires Dean sign-off",
        citation="Faculty Regulations p.5",
        rule_type="INSTITUTIONAL_EXCEPTION",
    )
    assert trace.status == RuleEvaluationStatus.INDETERMINATE
    assert "requires manual institutional review" in trace.trace_message


# ---------------------------------------------------------------------------
# 6. Minimum Age Rules: Missing Age, Underage, and Satisfied
# ---------------------------------------------------------------------------
def test_missing_age_or_date_of_birth():
    """Verify that minimum-age rules are never skipped and return INDETERMINATE if age is missing."""
    rule = {
        "waiver_type": "MIN_AGE",
        "min_age": 16,
    }

    # Missing age -> INDETERMINATE
    cand_no_age = _make_candidate(age=None, dob=None)
    trace_no_age = check_institutional_exception(
        candidate=cand_no_age,
        condition_data=rule,
        rule_code="AGE_16_RULE",
        description="National minimum matriculation age 16",
        citation="JAMB Policy Bulletin p.13",
        rule_type="INSTITUTIONAL_EXCEPTION",
    )
    assert trace_no_age.status == RuleEvaluationStatus.INDETERMINATE
    assert "Candidate age or date of birth has not been provided" in trace_no_age.trace_message

    # Underage (15) -> VIOLATED
    cand_underage = _make_candidate(age=15)
    trace_underage = check_institutional_exception(
        candidate=cand_underage,
        condition_data=rule,
        rule_code="AGE_16_RULE",
        description="National minimum matriculation age 16",
        citation="JAMB Policy Bulletin p.13",
        rule_type="INSTITUTIONAL_EXCEPTION",
    )
    assert trace_underage.status == RuleEvaluationStatus.VIOLATED
    assert "is below statutory minimum" in trace_underage.trace_message

    # Satisfied (16) -> SATISFIED
    cand_ok = _make_candidate(age=16)
    trace_ok = check_institutional_exception(
        candidate=cand_ok,
        condition_data=rule,
        rule_code="AGE_16_RULE",
        description="National minimum matriculation age 16",
        citation="JAMB Policy Bulletin p.13",
        rule_type="INSTITUTIONAL_EXCEPTION",
    )
    assert trace_ok.status == RuleEvaluationStatus.SATISFIED
    assert "meets or exceeds" in trace_ok.trace_message

    # Satisfied via date of birth calculation
    cand_dob_ok = _make_candidate(age=None, dob="2009-01-15")  # Age 16 on 2025-09-30
    trace_dob_ok = check_institutional_exception(
        candidate=cand_dob_ok,
        condition_data=rule,
        rule_code="AGE_16_RULE",
        description="National minimum matriculation age 16",
        citation="JAMB Policy Bulletin p.13",
        rule_type="INSTITUTIONAL_EXCEPTION",
    )
    assert trace_dob_ok.status == RuleEvaluationStatus.SATISFIED


# ---------------------------------------------------------------------------
# 7. Rule-Schema Compatibility & Provisional Safeguards
# ---------------------------------------------------------------------------
def test_rule_schema_compatibility():
    """
    Verify mapping from research schema (SPECIAL_WAIVER, min_credits) to production schema
    (INSTITUTIONAL_EXCEPTION, min_total_credits) and preservation of PROVISIONAL status.
    """
    research_rule = {
        "rule_code": "EX_036_WAIVER",
        "rule_type": "SPECIAL_WAIVER",
        "criterion": "INSTITUTIONAL_CONCESSION",
        "operator": "GTE",
        "condition": {"waiver_type": "MIN_AGE", "min_age": 16, "min_credits": 5},
        "verification_status": "PROVISIONAL",
        "description": "Research waiver rule",
    }
    prod_rule = map_research_rule_to_production_schema(research_rule)
    assert prod_rule["rule_type"] == "INSTITUTIONAL_EXCEPTION"
    assert prod_rule["research_rule_type"] == "SPECIAL_WAIVER"
    assert prod_rule["condition"]["min_total_credits"] == 5
    assert prod_rule["condition"]["min_credits"] == 5
    assert prod_rule["verification_status"] == "PROVISIONAL", "Must never automatically promote to VERIFIED"


# ---------------------------------------------------------------------------
# 8. No False ELIGIBLE Verdict Caused by Skipped Rules
# ---------------------------------------------------------------------------
def test_no_false_eligible_verdict_caused_by_skipped_rules():
    """
    Ensure that an unhandled or custom rule type is NOT silently dropped by the engine.
    Instead, it must generate an INDETERMINATE trace and prevent a false ELIGIBLE verdict.
    """
    cand = _make_candidate(score=280)
    rules_with_custom = [
        {
            "id": 1,
            "rule_code": "SCORE_OK",
            "rule_type": "UTME_SCORE",
            "description": "Cut-off 200",
            "source_citation": "Handbook",
            "verification_status": "VERIFIED",
            "condition": {"min_score": 200},
        },
        {
            "id": 2,
            "rule_code": "SUBJ_OK",
            "rule_type": "UTME_SUBJECTS",
            "description": "UTME Subjects",
            "source_citation": "Handbook",
            "verification_status": "VERIFIED",
            "condition": {"compulsory": ["English Language", "Mathematics", "Physics", "Chemistry"]},
        },
        {
            "id": 3,
            "rule_code": "OLEVEL_OK",
            "rule_type": "OLEVEL_COMPULSORY",
            "description": "O-Level Credits",
            "source_citation": "Handbook",
            "verification_status": "VERIFIED",
            "condition": {
                "compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
                "min_total_credits": 5,
            },
        },
        {
            "id": 4,
            "rule_code": "CUSTOM_SECURITY_CLEARANCE",
            "rule_type": "CUSTOM_SECURITY_CLEARANCE_UNSUPPORTED",
            "description": "Candidate must possess verified security vetting clearance",
            "source_citation": "Special Directive",
            "verification_status": "VERIFIED",
            "condition": {"clearance_level": "LEVEL_1"},
        },
    ]

    result = ConstraintReasoningEngine.evaluate(
        candidate=cand,
        programme_id=1,
        programme_name="Special Defense Programme",
        faculty_name="Faculty of Science",
        institution_name="NDA",
        admission_cycle="2025/2026",
        rules_data=rules_with_custom,
    )

    # Must NOT be ELIGIBLE because rule #4 cannot be evaluated
    assert result.verdict == EvaluationVerdict.INDETERMINATE, "Skipped/unsupported rule must NEVER yield ELIGIBLE"
    unsupported_trace = next(t for t in result.traces if t.rule_code == "CUSTOM_SECURITY_CLEARANCE")
    assert unsupported_trace.status == RuleEvaluationStatus.INDETERMINATE
    assert "has unsupported type" in unsupported_trace.trace_message
