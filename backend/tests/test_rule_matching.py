"""
Unit Tests for Admission Policy Rule Matching Integrity.
MSc Dissertation Chapter Four Experimental Verification: Objective 1.
Phase 3.2 Evaluation Integrity Implementation (Task 1).

Tests genuine strict matching, one-to-one bipartite matching invariants,
separately tracked partial metrics, and rejection of flawed heuristics (e.g. Jaccard 0.75).
"""

from backend.app.models.rule import RuleType, CriterionType, ComparisonOperator
from backend.app.nlp.extractor import ExtractedRuleCandidate
from backend.app.nlp.rule_matcher import (
    compare_rules,
    match_rule_pair,
    normalize_criterion,
    normalize_operator,
)


def _make_candidate(
    rule_type: RuleType,
    criterion: CriterionType,
    operator: ComparisonOperator,
    target_value: dict,
    rule_code: str = "EXT_RULE",
    desc: str = "Test candidate description",
) -> ExtractedRuleCandidate:
    return ExtractedRuleCandidate(
        rule_type=rule_type,
        rule_code=rule_code,
        description=desc,
        criterion=criterion,
        operator=operator,
        target_value=target_value,
        confidence_score=0.95,
        source_citation="Test Regulation",
        source_page=1,
        raw_text="Test regulation passage text",
    )


def test_exact_rule_match_succeeds():
    """Validates that exact identical rules match strictly across all 5 canonical rule types."""
    # 1. UTME_SCORE
    pred_score = _make_candidate(
        RuleType.UTME_SCORE, CriterionType.MIN_SCORE, ComparisonOperator.GTE, {"min_score": 200}
    )
    ref_score = {
        "rule_type": "UTME_SCORE",
        "criterion": "MIN_SCORE",
        "operator": "GTE",
        "target_value": {"min_score": 200},
    }
    strict, partial = match_rule_pair(pred_score, ref_score)
    assert strict is True
    assert partial is True

    # 2. OLEVEL_SITTINGS
    pred_sit = _make_candidate(
        RuleType.OLEVEL_SITTINGS, CriterionType.MAX_SITTINGS, ComparisonOperator.LTE, {"max_sittings": 2}
    )
    ref_sit = {
        "rule_type": "OLEVEL_SITTINGS",
        "criterion": "MAX_SITTINGS",
        "operator": "LTE",
        "target_value": {"max_sittings": 2},
    }
    strict, partial = match_rule_pair(pred_sit, ref_sit)
    assert strict is True
    assert partial is True

    # 3. UTME_SUBJECTS
    subs = ["English Language", "Mathematics", "Physics", "Chemistry"]
    pred_sub = _make_candidate(
        RuleType.UTME_SUBJECTS, CriterionType.REQUIRED_SUBJECT_SET, ComparisonOperator.SUBSET_OF,
        {"required_subjects": subs}
    )
    ref_sub = {
        "rule_type": "UTME_SUBJECTS",
        "criterion": "REQUIRED_SUBJECTS",
        "operator": "SUBSET_OF",
        "target_value": {"required_subjects": subs},
    }
    strict, partial = match_rule_pair(pred_sub, ref_sub)
    assert strict is True
    assert partial is True

    # 4. OLEVEL_COMPULSORY
    pred_ol = _make_candidate(
        RuleType.OLEVEL_COMPULSORY, CriterionType.MIN_GRADE, ComparisonOperator.SUBSET_OF,
        {"compulsory_subjects": subs, "min_credits": 5, "max_grade": "C6"}
    )
    ref_ol = {
        "rule_type": "OLEVEL_COMPULSORY",
        "criterion": "COMPULSORY_SUBJECTS",
        "operator": "SUBSET_OF",
        "target_value": {"compulsory_subjects": subs, "min_credits": 5, "max_grade": "C6"},
    }
    strict, partial = match_rule_pair(pred_ol, ref_ol)
    assert strict is True
    assert partial is True

    # 5. INSTITUTIONAL_EXCEPTION
    pred_exc = _make_candidate(
        RuleType.INSTITUTIONAL_EXCEPTION, CriterionType.SPECIAL_OVERRIDE, ComparisonOperator.CUSTOM,
        {"waiver_type": "MIN_AGE", "min_age": 16}
    )
    ref_exc = {
        "rule_type": "SPECIAL_WAIVER",
        "criterion": "INSTITUTIONAL_CONCESSION",
        "operator": "EQUALS",
        "target_value": {"waiver_type": "MIN_AGE", "min_age": 16},
    }
    strict, partial = match_rule_pair(pred_exc, ref_exc)
    assert strict is True
    assert partial is True


def test_incorrect_subjects_fails_strict():
    """
    Critical validation requirement: Jaccard similarity of 0.75 (3 out of 4 subjects)
    must strictly FAIL exact matching, while registering as a partial match.
    """
    ref_subs = ["English Language", "Mathematics", "Physics", "Chemistry"]
    # Predicted replaces Chemistry with Biology (Intersection 3, Union 5 -> Jaccard 0.60 to 0.75)
    pred_subs = ["English Language", "Mathematics", "Physics", "Biology"]

    pred = _make_candidate(
        RuleType.UTME_SUBJECTS, CriterionType.REQUIRED_SUBJECT_SET, ComparisonOperator.SUBSET_OF,
        {"required_subjects": pred_subs}
    )
    ref = {
        "rule_type": "UTME_SUBJECTS",
        "criterion": "REQUIRED_SUBJECTS",
        "operator": "SUBSET_OF",
        "target_value": {"required_subjects": ref_subs},
    }

    strict, partial = match_rule_pair(pred, ref)
    assert strict is False, "Jaccard 0.75 must NEVER count as strict equality"
    assert partial is True, "3/4 subject overlap must register as a partial match"


def test_incorrect_thresholds():
    """Validates that score and sitting deviations are strictly rejected."""
    # Score 210 vs 200 (within 20 points -> strict False, partial True)
    pred_close = _make_candidate(
        RuleType.UTME_SCORE, CriterionType.MIN_SCORE, ComparisonOperator.GTE, {"min_score": 210}
    )
    ref_score = {
        "rule_type": "UTME_SCORE",
        "criterion": "MIN_SCORE",
        "operator": "GTE",
        "target_value": {"min_score": 200},
    }
    strict, partial = match_rule_pair(pred_close, ref_score)
    assert strict is False
    assert partial is True

    # Score 250 vs 200 (diff 50 > 20 -> strict False, partial False)
    pred_far = _make_candidate(
        RuleType.UTME_SCORE, CriterionType.MIN_SCORE, ComparisonOperator.GTE, {"min_score": 250}
    )
    strict, partial = match_rule_pair(pred_far, ref_score)
    assert strict is False
    assert partial is False

    # Sitting 1 vs 2 (strict False, partial False)
    pred_sit = _make_candidate(
        RuleType.OLEVEL_SITTINGS, CriterionType.MAX_SITTINGS, ComparisonOperator.LTE, {"max_sittings": 1}
    )
    ref_sit = {
        "rule_type": "OLEVEL_SITTINGS",
        "criterion": "MAX_SITTINGS",
        "operator": "LTE",
        "target_value": {"max_sittings": 2},
    }
    strict, partial = match_rule_pair(pred_sit, ref_sit)
    assert strict is False
    assert partial is False


def test_incorrect_operators_fails():
    """Validates that incompatible or contradictory comparison operators fail matching."""
    # Score rule with LTE instead of GTE (e.g. inverted logic)
    pred_inv = _make_candidate(
        RuleType.UTME_SCORE, CriterionType.MIN_SCORE, ComparisonOperator.LTE, {"min_score": 200}
    )
    ref_score = {
        "rule_type": "UTME_SCORE",
        "criterion": "MIN_SCORE",
        "operator": "GTE",
        "target_value": {"min_score": 200},
    }
    strict, partial = match_rule_pair(pred_inv, ref_score)
    assert strict is False
    assert partial is False

    # Sitting rule with GTE instead of LTE
    pred_sit_inv = _make_candidate(
        RuleType.OLEVEL_SITTINGS, CriterionType.MAX_SITTINGS, ComparisonOperator.GTE, {"max_sittings": 2}
    )
    ref_sit = {
        "rule_type": "OLEVEL_SITTINGS",
        "criterion": "MAX_SITTINGS",
        "operator": "LTE",
        "target_value": {"max_sittings": 2},
    }
    strict, partial = match_rule_pair(pred_sit_inv, ref_sit)
    assert strict is False
    assert partial is False


def test_missing_requirements_fails():
    """Validates that omitting compulsory subjects or credits fails strict matching."""
    subs_5 = ["English Language", "Mathematics", "Physics", "Chemistry", "Biology"]
    subs_4 = ["English Language", "Mathematics", "Physics", "Chemistry"]

    # 4 subjects instead of 5
    pred_miss_sub = _make_candidate(
        RuleType.OLEVEL_COMPULSORY, CriterionType.MIN_GRADE, ComparisonOperator.SUBSET_OF,
        {"compulsory_subjects": subs_4, "min_credits": 5, "max_grade": "C6"}
    )
    ref_ol = {
        "rule_type": "OLEVEL_COMPULSORY",
        "criterion": "COMPULSORY_SUBJECTS",
        "operator": "SUBSET_OF",
        "target_value": {"compulsory_subjects": subs_5, "min_credits": 5, "max_grade": "C6"},
    }
    strict, partial = match_rule_pair(pred_miss_sub, ref_ol)
    assert strict is False
    assert partial is True  # 4/5 Jaccard is 0.80 -> partial match holds

    # 4 credits instead of 5
    pred_miss_cred = _make_candidate(
        RuleType.OLEVEL_COMPULSORY, CriterionType.MIN_GRADE, ComparisonOperator.SUBSET_OF,
        {"compulsory_subjects": subs_5, "min_credits": 4, "max_grade": "C6"}
    )
    strict, partial = match_rule_pair(pred_miss_cred, ref_ol)
    assert strict is False
    assert partial is True  # Diff = 1 and subjects match -> partial holds


def test_duplicate_predictions_one_to_one():
    """
    Tests one-to-one matching invariant:
    If a system outputs two identical predicted rules for a single reference rule,
    only ONE match is granted, and the duplicate penalizes precision.
    """
    ref_rules = [
        {
            "rule_type": "UTME_SCORE",
            "criterion": "MIN_SCORE",
            "operator": "GTE",
            "target_value": {"min_score": 200},
        }
    ]

    pred_1 = _make_candidate(
        RuleType.UTME_SCORE, CriterionType.MIN_SCORE, ComparisonOperator.GTE, {"min_score": 200},
        rule_code="PRED_SCORE_1"
    )
    pred_2 = _make_candidate(
        RuleType.UTME_SCORE, CriterionType.MIN_SCORE, ComparisonOperator.GTE, {"min_score": 200},
        rule_code="PRED_SCORE_2"
    )

    result = compare_rules(ref_rules, [pred_1, pred_2])

    assert result["total_reference"] == 1
    assert result["total_predicted"] == 2
    assert result["exact_matches"] == 1, "Duplicate prediction must NOT double-count matches"
    assert result["strict_recall"] == 1.0
    assert result["strict_precision"] == 0.5, "Unmatched duplicate prediction must lower precision"
    assert result["strict_f1"] == 0.6667


def test_alternative_subject_clauses():
    """Validates matching of alternative elective subject clauses."""
    compulsory = ["English Language", "Mathematics"]
    electives_ref = ["Biology", "Agricultural Science"]

    ref_rule = {
        "rule_type": "UTME_SUBJECTS",
        "criterion": "REQUIRED_SUBJECTS",
        "operator": "SUBSET_OF",
        "target_value": {
            "required_subjects": compulsory,
            "electives": electives_ref,
            "min_electives": 1,
        },
    }

    # Case A: Exact compulsory and exact electives -> Strict Match
    pred_exact = _make_candidate(
        RuleType.UTME_SUBJECTS, CriterionType.REQUIRED_SUBJECT_SET, ComparisonOperator.SUBSET_OF,
        {"required_subjects": compulsory, "electives": electives_ref, "min_electives": 1}
    )
    strict, partial = match_rule_pair(pred_exact, ref_rule)
    assert strict is True
    assert partial is True

    # Case B: Correct compulsory but wrong electives -> Strict False, Partial True
    pred_wrong_elec = _make_candidate(
        RuleType.UTME_SUBJECTS, CriterionType.REQUIRED_SUBJECT_SET, ComparisonOperator.SUBSET_OF,
        {"required_subjects": compulsory, "electives": ["Physics", "Chemistry"], "min_electives": 1}
    )
    strict, partial = match_rule_pair(pred_wrong_elec, ref_rule)
    assert strict is False, "Different elective alternatives must fail strict equality"
    assert partial is True, "Core subject overlap of 50% qualifies for partial match"


def test_criterion_mismatch_fails():
    """Validates that rules with differing criteria fail matching."""
    pred = _make_candidate(
        RuleType.UTME_SCORE, CriterionType.MAX_SITTINGS, ComparisonOperator.GTE, {"min_score": 200}
    )
    ref = {
        "rule_type": "UTME_SCORE",
        "criterion": "MIN_SCORE",
        "operator": "GTE",
        "target_value": {"min_score": 200},
    }
    strict, partial = match_rule_pair(pred, ref)
    assert strict is False
    assert partial is False


def test_normalization_helpers():
    """Validates criterion and operator normalization helpers."""
    assert normalize_criterion("REQUIRED_SUBJECT_SET") == "REQUIRED_SUBJECTS"
    assert normalize_criterion("REQUIRED_SUBJECTS") == "REQUIRED_SUBJECTS"
    assert normalize_criterion("CriterionType.MIN_GRADE") == "OLEVEL_REQUIREMENT"
    assert normalize_criterion("COMPULSORY_SUBJECTS") == "OLEVEL_REQUIREMENT"
    assert normalize_criterion("INSTITUTIONAL_CONCESSION") == "SPECIAL_OVERRIDE"
    assert normalize_operator("ComparisonOperator.GTE") == "GTE"
    assert normalize_operator("gte") == "GTE"


def test_mathematics_pass_concession_distinguished_from_compulsory_credit():
    """
    Validates that a Mathematics pass concession (e.g. UNN Mass Comm) is represented
    as a SPECIAL_WAIVER and does NOT match a compulsory credit pass rule.
    """
    # 1. Compulsory credit rule (requiring credit in Mathematics)
    pred_credit = _make_candidate(
        RuleType.OLEVEL_COMPULSORY, CriterionType.MIN_GRADE, ComparisonOperator.LTE,
        {"compulsory_subjects": ["English Language", "Literature in English", "Mathematics"], "min_credits": 5}
    )
    # 2. Concessional pass rule (allowing pass in Mathematics)
    ref_concession = {
        "rule_type": "SPECIAL_WAIVER",
        "criterion": "SPECIAL_OVERRIDE",
        "operator": "EQUALS",
        "target_value": {
            "waiver_type": "CONCESSIONAL_PASS",
            "subject": "Mathematics",
            "allowed_pass": "E8"
        }
    }
    strict, partial = match_rule_pair(pred_credit, ref_concession)
    assert strict is False, "Compulsory credit rule must not match a concessional pass waiver"
    assert partial is False


def test_elective_subject_group_exact_requirements():
    """
    Validates that elective subject groups in O-Level require exact matching
    of electives list and min_electives count.
    """
    comp = ["English Language", "Mathematics", "Physics"]
    ref_rule = {
        "rule_type": "OLEVEL_COMPULSORY",
        "criterion": "COMPULSORY_SUBJECTS",
        "operator": "SUBSET_OF",
        "target_value": {
            "compulsory_subjects": comp,
            "electives": ["Fine Art", "Technical Drawing"],
            "min_electives": 1,
            "min_credits": 5,
            "min_grade": "C6"
        }
    }

    # Exactly matching candidate
    pred_matching = _make_candidate(
        RuleType.OLEVEL_COMPULSORY, CriterionType.MIN_GRADE, ComparisonOperator.LTE,
        {
            "compulsory_subjects": comp,
            "electives": ["Fine Art", "Technical Drawing"],
            "min_electives": 1,
            "min_credits": 5,
            "min_grade": "C6"
        }
    )
    strict, partial = match_rule_pair(pred_matching, ref_rule)
    assert strict is True
    assert partial is True

    # Candidate with different electives fails strict matching
    pred_diff_elec = _make_candidate(
        RuleType.OLEVEL_COMPULSORY, CriterionType.MIN_GRADE, ComparisonOperator.LTE,
        {
            "compulsory_subjects": comp,
            "electives": ["Biology", "Chemistry"],
            "min_electives": 1,
            "min_credits": 5,
            "min_grade": "C6"
        }
    )
    strict_diff, partial_diff = match_rule_pair(pred_diff_elec, ref_rule)
    assert strict_diff is False


def test_ordinary_electives_not_confused_with_waivers():
    """
    Validates that ordinary elective options (e.g. Technical Drawing for Building)
    encoded in OLEVEL_COMPULSORY do NOT match a SPECIAL_WAIVER.
    """
    pred_olevel = _make_candidate(
        RuleType.OLEVEL_COMPULSORY, CriterionType.MIN_GRADE, ComparisonOperator.LTE,
        {
            "compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
            "electives": ["Technical Drawing", "Building Construction"],
            "min_electives": 1,
            "min_credits": 5
        }
    )
    ref_waiver = {
        "rule_type": "SPECIAL_WAIVER",
        "criterion": "INSTITUTIONAL_CONCESSION",
        "operator": "EQUALS",
        "target_value": {"waiver_type": "ELECTIVE_WAIVER", "subject": "Technical Drawing"}
    }
    strict, partial = match_rule_pair(pred_olevel, ref_waiver)
    assert strict is False, "Ordinary elective in OLEVEL_COMPULSORY must not match SPECIAL_WAIVER"
    assert partial is False
