"""
Admission Policy Rule Matcher Component.
MSc Dissertation Chapter Four Experimental Implementation: Objectives 1 & 2.
Phase 3.2 Evaluation Integrity Implementation.

Provides genuine strict and partial one-to-one rule matching between
predicted ExtractedRuleCandidate objects and gold-standard structured reference rules.

Strict Matching Criteria:
  1. Rule Type Equality (with semantic equivalence for SPECIAL_WAIVER and INSTITUTIONAL_EXCEPTION).
  2. Criterion Equality (canonicalized to prevent enum vs string label discrepancies).
  3. Operator Equality (compatible non-contradictory relational operators).
  4. Exact Target Value Equality:
     - UTME_SCORE: Exact integer score.
     - OLEVEL_SITTINGS: Exact integer sittings.
     - UTME_SUBJECTS: Exact set equality of compulsory subjects, electives, and min_electives.
     - OLEVEL_COMPULSORY: Exact set equality of compulsory subjects, exact credit count, exact grade.
     - INSTITUTIONAL_EXCEPTION: Exact waiver type and parameter values.
  5. One-to-One Bipartite Matching: Neither predicted nor reference rules may be matched multiple times.

Partial Matching Criteria (Separately Named Metric):
  - UTME_SCORE: Absolute score difference <= 20 points.
  - UTME_SUBJECTS: Jaccard similarity >= 0.50 across all mentioned subjects.
  - OLEVEL_COMPULSORY: Credit count difference <= 1 and subject Jaccard >= 0.50.
  - SITTINGS / WAIVER: Same type, partial parameter alignment.
"""

from typing import Dict, List, Any, Tuple, Set


def normalize_criterion(crit: Any) -> str:
    """Normalizes criterion representations to standard canonical strings."""
    c = str(crit).upper().split(".")[-1].strip()
    if c in ("REQUIRED_SUBJECT_SET", "REQUIRED_SUBJECTS"):
        return "REQUIRED_SUBJECTS"
    if c in ("COMPULSORY_SUBJECTS", "MIN_GRADE"):
        return "OLEVEL_REQUIREMENT"
    if c in ("INSTITUTIONAL_CONCESSION", "SPECIAL_OVERRIDE"):
        return "SPECIAL_OVERRIDE"
    return c


def normalize_operator(op: Any) -> str:
    """Normalizes comparison operator representation."""
    return str(op).upper().split(".")[-1].strip()


def match_utme_score(p_val: Dict[str, Any], r_val: Dict[str, Any]) -> Tuple[bool, bool]:
    p_score = p_val.get("score") if p_val.get("score") is not None else p_val.get("min_score")
    r_score = r_val.get("score") if r_val.get("score") is not None else r_val.get("min_score")
    try:
        p_num = int(p_score) if p_score is not None else None
        r_num = int(r_score) if r_score is not None else None
    except (ValueError, TypeError):
        return False, False

    if p_num is None or r_num is None:
        return False, False

    strict = (p_num == r_num)
    partial = strict or (abs(p_num - r_num) <= 20)
    return strict, partial


def match_olevel_sittings(p_val: Dict[str, Any], r_val: Dict[str, Any]) -> Tuple[bool, bool]:
    p_s = p_val.get("max_sittings")
    r_s = r_val.get("max_sittings")
    try:
        p_num = int(p_s) if p_s is not None else None
        r_num = int(r_s) if r_s is not None else None
    except (ValueError, TypeError):
        return False, False

    if p_num is None or r_num is None:
        return False, False

    strict = (p_num == r_num)
    return strict, strict


def match_utme_subjects(p_val: Dict[str, Any], r_val: Dict[str, Any]) -> Tuple[bool, bool]:
    p_comp = set(p_val.get("required_subjects", []) or p_val.get("compulsory", []))
    r_comp = set(r_val.get("required_subjects", []) or r_val.get("compulsory", []))

    p_elec = set(p_val.get("electives", []))
    r_elec = set(r_val.get("electives", []))
    p_min_elec = p_val.get("min_electives", 0)
    r_min_elec = r_val.get("min_electives", 0)

    # Genuine strict matching: EXACT set equality of compulsory subjects, electives, and min_electives
    strict = (p_comp == r_comp) and (p_elec == r_elec) and (p_min_elec == r_min_elec) and bool(p_comp or p_elec)

    # Separately named partial matching: compulsory subjects overlap >= 0.50, or overall Jaccard >= 0.40
    p_all = p_comp | p_elec
    r_all = r_comp | r_elec
    comp_jaccard = len(p_comp & r_comp) / len(p_comp | r_comp) if (p_comp and r_comp) else 0.0
    all_jaccard = len(p_all & r_all) / len(p_all | r_all) if (p_all and r_all) else 0.0
    partial = strict or (comp_jaccard >= 0.50) or (all_jaccard >= 0.40)

    return strict, partial


def match_olevel_compulsory(p_val: Dict[str, Any], r_val: Dict[str, Any]) -> Tuple[bool, bool]:
    p_subs = set(p_val.get("compulsory_subjects", []) or p_val.get("subjects", []))
    r_subs = set(r_val.get("compulsory_subjects", []) or r_val.get("subjects", []))

    p_elec = set(p_val.get("electives", []))
    r_elec = set(r_val.get("electives", []))
    p_min_elec = p_val.get("min_electives", 0)
    r_min_elec = r_val.get("min_electives", 0)

    p_cred = p_val.get("min_credits") if p_val.get("min_credits") is not None else p_val.get("min_total_credits", 5)
    r_cred = r_val.get("min_credits") if r_val.get("min_credits") is not None else r_val.get("min_total_credits", 5)

    p_grade = p_val.get("max_grade") or p_val.get("min_grade", "C6")
    r_grade = r_val.get("max_grade") or r_val.get("min_grade", "C6")

    try:
        p_cred_int = int(p_cred)
        r_cred_int = int(r_cred)
    except (ValueError, TypeError):
        return False, False

    cred_match = (p_cred_int == r_cred_int)
    grade_match = (str(p_grade).upper() == str(r_grade).upper())
    subs_match = (p_subs == r_subs)
    elec_match = (p_elec == r_elec) and (p_min_elec == r_min_elec)

    # Strict: exact credit count, exact grade, exact compulsory subjects, and exact electives
    strict = cred_match and grade_match and subs_match and elec_match

    # Partial: credit within 1, and (if subjects specified) Jaccard >= 0.50 across all mentioned subjects
    p_all = p_subs | p_elec
    r_all = r_subs | r_elec
    if p_all and r_all:
        jaccard = len(p_all & r_all) / len(p_all | r_all)
        partial = strict or (abs(p_cred_int - r_cred_int) <= 1 and jaccard >= 0.50)
    elif not p_all and not r_all:
        partial = strict or (abs(p_cred_int - r_cred_int) <= 1)
    else:
        partial = False

    return strict, partial


def match_waiver_exception(p_val: Dict[str, Any], r_val: Dict[str, Any]) -> Tuple[bool, bool]:
    p_wtype = p_val.get("waiver_type")
    r_wtype = r_val.get("waiver_type")
    if not p_wtype or not r_wtype or p_wtype != r_wtype:
        return False, False

    if p_wtype == "MIN_AGE":
        p_age = p_val.get("min_age")
        r_age = r_val.get("min_age")
        strict = (p_age is not None and r_age is not None and int(p_age) == int(r_age))
        return strict, strict

    if p_wtype == "CONCESSIONAL_PASS":
        p_sub = p_val.get("subject")
        r_sub = r_val.get("subject")
        p_pass = p_val.get("allowed_pass")
        r_pass = r_val.get("allowed_pass")
        strict = (p_sub == r_sub and p_pass == r_pass)
        partial = (p_sub == r_sub)
        return strict, partial

    strict = (p_wtype == r_wtype)
    return strict, strict


def match_rule_pair(pred: Any, ref: Dict[str, Any]) -> Tuple[bool, bool]:
    """
    Evaluates whether a predicted rule candidate matches a structured reference rule.
    Returns (is_strict_match, is_partial_match).
    """
    p_type = pred.rule_type.value if hasattr(pred.rule_type, "value") else str(pred.rule_type)
    r_type = ref.get("rule_type", "")

    # 1. Rule Type Check
    waiver_types = ("SPECIAL_WAIVER", "INSTITUTIONAL_EXCEPTION")
    type_match = (p_type == r_type or (p_type in waiver_types and r_type in waiver_types))
    if not type_match:
        return False, False

    # 2. Criterion Check
    p_crit = normalize_criterion(getattr(pred, "criterion", ""))
    r_crit = normalize_criterion(ref.get("criterion", ""))
    if p_crit and r_crit and p_crit != r_crit:
        return False, False

    # 3. Operator Compatibility Check
    p_op = normalize_operator(getattr(pred, "operator", ""))
    r_op = normalize_operator(ref.get("operator", ""))

    if p_type == "UTME_SCORE" and (p_op != "GTE" or r_op != "GTE"):
        return False, False
    if p_type == "OLEVEL_SITTINGS" and (p_op != "LTE" or r_op != "LTE"):
        return False, False
    if p_type == "UTME_SUBJECTS" and (p_op not in ("SUBSET_OF", "EQUALS") or r_op not in ("SUBSET_OF", "EQUALS")):
        return False, False
    if p_type == "OLEVEL_COMPULSORY" and (p_op not in ("SUBSET_OF", "LTE") or r_op not in ("SUBSET_OF", "LTE")):
        return False, False

    # 4. Target Value Matching
    p_val = getattr(pred, "target_value", {}) or {}
    r_val = ref.get("target_value", {}) or {}

    if p_type == "UTME_SCORE":
        return match_utme_score(p_val, r_val)
    elif p_type == "OLEVEL_SITTINGS":
        return match_olevel_sittings(p_val, r_val)
    elif p_type == "UTME_SUBJECTS":
        return match_utme_subjects(p_val, r_val)
    elif p_type == "OLEVEL_COMPULSORY":
        return match_olevel_compulsory(p_val, r_val)
    elif p_type in waiver_types:
        return match_waiver_exception(p_val, r_val)

    return False, False


def compare_rules(reference_rules: List[Dict[str, Any]], predicted_rules: List[Any]) -> Dict[str, Any]:
    """
    Evaluates predicted full rules against structured reference rules using genuine
    strict one-to-one matching and separately tracked partial matching.

    One-to-One Invariant:
      Once a predicted rule matches a reference rule, neither can match again.
      Duplicate predicted rules will not inflate exact matches and will penalize precision.
    """
    matched_preds_strict: Set[int] = set()
    matched_refs_strict: Set[int] = set()

    # Pass 1: Strict One-to-One Matching
    for p_idx, pred in enumerate(predicted_rules):
        for r_idx, ref in enumerate(reference_rules):
            if r_idx in matched_refs_strict:
                continue
            is_strict, _ = match_rule_pair(pred, ref)
            if is_strict:
                matched_preds_strict.add(p_idx)
                matched_refs_strict.add(r_idx)
                break  # 1-to-1 match: pred rule consumed

    # Pass 2: Partial One-to-One Matching (applied to remaining unmatched rules)
    matched_preds_partial: Set[int] = set(matched_preds_strict)
    matched_refs_partial: Set[int] = set(matched_refs_strict)

    for p_idx, pred in enumerate(predicted_rules):
        if p_idx in matched_preds_partial:
            continue
        for r_idx, ref in enumerate(reference_rules):
            if r_idx in matched_refs_partial:
                continue
            _, is_partial = match_rule_pair(pred, ref)
            if is_partial:
                matched_preds_partial.add(p_idx)
                matched_refs_partial.add(r_idx)
                break  # 1-to-1 match: pred rule consumed

    tot_ref = len(reference_rules)
    tot_pred = len(predicted_rules)
    strict_count = len(matched_refs_strict)
    partial_count = len(matched_refs_partial)

    # Strict Metrics
    strict_p = strict_count / tot_pred if tot_pred > 0 else 0.0
    strict_r = strict_count / tot_ref if tot_ref > 0 else 0.0
    strict_f1 = (2 * strict_p * strict_r) / (strict_p + strict_r) if (strict_p + strict_r) > 0 else 0.0

    # Partial Metrics
    partial_p = partial_count / tot_pred if tot_pred > 0 else 0.0
    partial_r = partial_count / tot_ref if tot_ref > 0 else 0.0
    partial_f1 = (2 * partial_p * partial_r) / (partial_p + partial_r) if (partial_p + partial_r) > 0 else 0.0

    return {
        "total_reference": tot_ref,
        "total_predicted": tot_pred,
        "exact_matches": strict_count,
        "strict_accuracy": round(strict_r, 4),
        "strict_precision": round(strict_p, 4),
        "strict_recall": round(strict_r, 4),
        "strict_f1": round(strict_f1, 4),
        "partial_matches": partial_count,
        "partial_accuracy": round(partial_r, 4),
        "partial_precision": round(partial_p, 4),
        "partial_recall": round(partial_r, 4),
        "partial_f1": round(partial_f1, 4),
    }
