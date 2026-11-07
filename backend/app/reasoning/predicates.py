from typing import List, Dict, Any, Optional
from backend.app.reasoning.types import (
    RuleEvaluationStatus,
    RuleTrace,
    GRADE_RANKS,
    CREDIT_THRESHOLD_RANK,
    OLevelResultInput,
)


def normalize_subject_name(name: str) -> str:
    """Normalize subject names to standard casing and handle common synonyms."""
    clean = " ".join(name.strip().split())
    synonyms: Dict[str, str] = {
        "maths": "Mathematics",
        "math": "Mathematics",
        "english": "English Language",
        "eng": "English Language",
        "phys": "Physics",
        "chem": "Chemistry",
        "bio": "Biology",
        "agric": "Agricultural Science",
        "agric sci": "Agricultural Science",
        "agric science": "Agricultural Science",
        "crk": "Christian Religious Studies",
        "crs": "Christian Religious Studies",
        "irk": "Islamic Religious Studies",
        "irs": "Islamic Religious Studies",
        "govt": "Government",
        "lit": "Literature in English",
        "literature": "Literature in English",
        "econs": "Economics",
        "econ": "Economics",
        "geo": "Geography",
        "f/maths": "Further Mathematics",
        "further maths": "Further Mathematics",
    }
    return synonyms.get(clean.lower(), clean.title())


def check_utme_score(
    candidate_score: Optional[int],
    condition_data: Dict[str, Any],
    rule_code: str,
    description: str,
    citation: str,
    page: Optional[int] = None,
    document_title: Optional[str] = None,
    document_type: Optional[str] = None,
    issuing_authority: Optional[str] = None,
) -> RuleTrace:
    min_score = condition_data.get("min_score", 180)

    if candidate_score is None:
        return RuleTrace(
            rule_code=rule_code,
            rule_type="UTME_SCORE",
            description=description,
            status=RuleEvaluationStatus.INDETERMINATE,
            candidate_value=None,
            required_value=f"Score >= {min_score}",
            trace_message="UTME examination score has not been provided in candidate profile.",
            policy_citation=citation,
            source_page=page,
            document_title=document_title,
            document_type=document_type,
            issuing_authority=issuing_authority,
        )

    if candidate_score >= min_score:
        return RuleTrace(
            rule_code=rule_code,
            rule_type="UTME_SCORE",
            description=description,
            status=RuleEvaluationStatus.SATISFIED,
            candidate_value=candidate_score,
            required_value=f"Score >= {min_score}",
            trace_message=f"Candidate score of {candidate_score} meets or exceeds required minimum of {min_score}.",
            policy_citation=citation,
            source_page=page,
            document_title=document_title,
            document_type=document_type,
            issuing_authority=issuing_authority,
        )
    else:
        return RuleTrace(
            rule_code=rule_code,
            rule_type="UTME_SCORE",
            description=description,
            status=RuleEvaluationStatus.VIOLATED,
            candidate_value=candidate_score,
            required_value=f"Score >= {min_score}",
            trace_message=f"Candidate score of {candidate_score} is below the required minimum cut-off of {min_score}.",
            policy_citation=citation,
            source_page=page,
            document_title=document_title,
            document_type=document_type,
            issuing_authority=issuing_authority,
        )


def check_utme_subjects(
    candidate_subjects: Optional[List[str]],
    condition_data: Dict[str, Any],
    rule_code: str,
    description: str,
    citation: str,
    page: Optional[int] = None,
    document_title: Optional[str] = None,
    document_type: Optional[str] = None,
    issuing_authority: Optional[str] = None,
) -> RuleTrace:
    compulsory_raw = condition_data.get("compulsory", ["English Language"])
    electives_raw = condition_data.get("electives", [])
    min_electives = condition_data.get("min_electives", 0)

    compulsory = [normalize_subject_name(s) for s in compulsory_raw]
    electives = [normalize_subject_name(s) for s in electives_raw]

    if not candidate_subjects or len(candidate_subjects) < 4:
        return RuleTrace(
            rule_code=rule_code,
            rule_type="UTME_SUBJECTS",
            description=description,
            status=RuleEvaluationStatus.INDETERMINATE,
            candidate_value=candidate_subjects,
            required_value={"compulsory": compulsory, "electives": electives},
            trace_message="A complete 4-subject UTME combination was not provided.",
            policy_citation=citation,
            source_page=page,
            document_title=document_title,
            document_type=document_type,
            issuing_authority=issuing_authority,
        )

    candidate_norm = [normalize_subject_name(s) for s in candidate_subjects]
    cand_set = set(candidate_norm)

    missing_compulsory = [s for s in compulsory if s not in cand_set]
    matched_electives = [s for s in electives if s in cand_set]

    is_compulsory_met = len(missing_compulsory) == 0
    is_electives_met = len(matched_electives) >= min_electives if min_electives > 0 else True

    req_repr = f"Compulsory: {', '.join(compulsory)}"
    if electives:
        req_repr += f" plus any {min_electives} of [{', '.join(electives)}]"

    if is_compulsory_met and is_electives_met:
        return RuleTrace(
            rule_code=rule_code,
            rule_type="UTME_SUBJECTS",
            description=description,
            status=RuleEvaluationStatus.SATISFIED,
            candidate_value=candidate_norm,
            required_value=req_repr,
            trace_message=f"Candidate selected valid UTME combination: {', '.join(candidate_norm)}.",
            policy_citation=citation,
            source_page=page,
            document_title=document_title,
            document_type=document_type,
            issuing_authority=issuing_authority,
        )
    else:
        failure_reasons = []
        if missing_compulsory:
            failure_reasons.append(f"Missing compulsory subject(s): {', '.join(missing_compulsory)}")
        if not is_electives_met:
            failure_reasons.append(
                f"Requires {min_electives} of [{', '.join(electives)}], but found {len(matched_electives)}"
            )

        return RuleTrace(
            rule_code=rule_code,
            rule_type="UTME_SUBJECTS",
            description=description,
            status=RuleEvaluationStatus.VIOLATED,
            candidate_value=candidate_norm,
            required_value=req_repr,
            trace_message="; ".join(failure_reasons) + ".",
            policy_citation=citation,
            source_page=page,
            document_title=document_title,
            document_type=document_type,
            issuing_authority=issuing_authority,
        )


def check_olevel_requirements(
    candidate_qualifications: List[OLevelResultInput],
    condition_data: Dict[str, Any],
    rule_code: str,
    description: str,
    citation: str,
    sittings_count: int = 1,
    page: Optional[int] = None,
    document_title: Optional[str] = None,
    document_type: Optional[str] = None,
    issuing_authority: Optional[str] = None,
) -> RuleTrace:
    compulsory_raw = (
        condition_data.get("compulsory_subjects")
        or condition_data.get("subjects")
        or condition_data.get("compulsory")
        or []
    )
    electives_raw = (
        condition_data.get("electives")
        or condition_data.get("elective_subjects")
        or []
    )
    min_electives = condition_data.get("min_electives", 0)
    if electives_raw and "min_electives" not in condition_data:
        min_electives = 1

    # Canonical normalisation: support both min_credits and min_total_credits
    min_total_credits = condition_data.get("min_total_credits")
    if min_total_credits is None:
        min_total_credits = condition_data.get("min_credits", 5)

    max_sittings = condition_data.get("max_sittings", 2)
    min_grade_str = condition_data.get("min_grade", "C6")
    min_grade_rank = GRADE_RANKS.get(min_grade_str.upper(), CREDIT_THRESHOLD_RANK)

    compulsory_subjects = [normalize_subject_name(s) for s in compulsory_raw]
    electives = [normalize_subject_name(s) for s in electives_raw]

    if not candidate_qualifications:
        req_parts = [f"At least {min_total_credits} credits at <= {max_sittings} sittings"]
        if compulsory_subjects:
            req_parts.append(f"including {', '.join(compulsory_subjects)}")
        if electives and min_electives > 0:
            req_parts.append(f"plus at least {min_electives} of [{', '.join(electives)}]")
        return RuleTrace(
            rule_code=rule_code,
            rule_type="OLEVEL_COMPULSORY",
            description=description,
            status=RuleEvaluationStatus.INDETERMINATE,
            candidate_value=None,
            required_value="; ".join(req_parts),
            trace_message="No O-Level examination results were provided.",
            policy_citation=citation,
            source_page=page,
            document_title=document_title,
            document_type=document_type,
            issuing_authority=issuing_authority,
        )

    # Filter to grades within permitted sittings
    valid_qualifications = [q for q in candidate_qualifications if q.sitting_number <= max_sittings]

    # Map candidate subject to their best grade across sittings
    best_grades: Dict[str, str] = {}
    for q in valid_qualifications:
        norm_subj = normalize_subject_name(q.subject)
        grade_str = q.grade.strip().upper()
        grade_rank = GRADE_RANKS.get(grade_str, 9)

        if norm_subj not in best_grades:
            best_grades[norm_subj] = grade_str
        else:
            prev_rank = GRADE_RANKS.get(best_grades[norm_subj], 9)
            if grade_rank < prev_rank:
                best_grades[norm_subj] = grade_str

    # Subjects passed with credit (grade rank <= min_grade_rank or credit threshold)
    credit_subjects = {
        s: g for s, g in best_grades.items()
        if GRADE_RANKS.get(g, 9) <= min_grade_rank
    }
    total_credits = len(credit_subjects)

    missing_or_failed_compulsory = []
    for req_subj in compulsory_subjects:
        if req_subj not in best_grades:
            missing_or_failed_compulsory.append(f"{req_subj} (Missing)")
        else:
            achieved_grade = best_grades[req_subj]
            achieved_rank = GRADE_RANKS.get(achieved_grade, 9)
            if achieved_rank > min_grade_rank:
                missing_or_failed_compulsory.append(f"{req_subj} (Grade {achieved_grade} is below {min_grade_str})")

    # Evaluate allowed electives
    passed_electives = []
    if electives:
        for elec in electives:
            if elec in credit_subjects and elec not in compulsory_subjects:
                passed_electives.append(elec)

    has_enough_credits = total_credits >= min_total_credits
    all_compulsory_passed = len(missing_or_failed_compulsory) == 0
    all_electives_passed = (len(passed_electives) >= min_electives) if (electives and min_electives > 0) else True

    req_parts = [f"{min_total_credits} credits at <= {max_sittings} sittings"]
    if compulsory_subjects:
        req_parts.append(f"compulsory: [{', '.join(compulsory_subjects)}]")
    if electives and min_electives > 0:
        req_parts.append(f"at least {min_electives} elective(s) from [{', '.join(electives)}]")
    req_str = "; ".join(req_parts)

    if has_enough_credits and all_compulsory_passed and all_electives_passed:
        trace_msg = (
            f"Candidate satisfies O-Level condition with {total_credits} credits, "
            f"passed all compulsory subjects ({', '.join(compulsory_subjects)})"
        )
        if electives and min_electives > 0:
            trace_msg += f", and passed required elective(s) ({', '.join(passed_electives)})."
        else:
            trace_msg += "."

        return RuleTrace(
            rule_code=rule_code,
            rule_type="OLEVEL_COMPULSORY",
            description=description,
            status=RuleEvaluationStatus.SATISFIED,
            candidate_value={
                "total_credits": total_credits,
                "compulsory_grades": {s: best_grades.get(s, "N/A") for s in compulsory_subjects},
                "passed_electives": passed_electives,
            },
            required_value=req_str,
            trace_message=trace_msg,
            policy_citation=citation,
            source_page=page,
            document_title=document_title,
            document_type=document_type,
            issuing_authority=issuing_authority,
        )
    else:
        reasons = []
        if not has_enough_credits:
            reasons.append(f"Obtained {total_credits} credits, which is fewer than required {min_total_credits}")
        if missing_or_failed_compulsory:
            reasons.append(f"Unmet compulsory subjects: {', '.join(missing_or_failed_compulsory)}")
        if not all_electives_passed:
            reasons.append(
                f"Requires at least {min_electives} credit(s) from allowed electives [{', '.join(electives)}], "
                f"but found {len(passed_electives)} ({', '.join(passed_electives) if passed_electives else 'none'})"
            )

        return RuleTrace(
            rule_code=rule_code,
            rule_type="OLEVEL_COMPULSORY",
            description=description,
            status=RuleEvaluationStatus.VIOLATED,
            candidate_value={
                "total_credits": total_credits,
                "grades": best_grades,
                "passed_electives": passed_electives,
            },
            required_value=req_str,
            trace_message="; ".join(reasons) + ".",
            policy_citation=citation,
            source_page=page,
            document_title=document_title,
            document_type=document_type,
            issuing_authority=issuing_authority,
        )


def check_sittings(
    candidate_sittings: int,
    condition_data: Dict[str, Any],
    rule_code: str,
    description: str,
    citation: str,
    page: Optional[int] = None,
    document_title: Optional[str] = None,
    document_type: Optional[str] = None,
    issuing_authority: Optional[str] = None,
) -> RuleTrace:
    max_allowed = condition_data.get("max_sittings", 2)

    if candidate_sittings <= max_allowed:
        msg_sat = (
            f"Candidate's {candidate_sittings} sitting(s) is within the permitted limit of {max_allowed}."
        )
        return RuleTrace(
            rule_code=rule_code,
            rule_type="OLEVEL_SITTINGS",
            description=description,
            status=RuleEvaluationStatus.SATISFIED,
            candidate_value=candidate_sittings,
            required_value=f"<= {max_allowed} sitting(s)",
            trace_message=msg_sat,
            policy_citation=citation,
            source_page=page,
            document_title=document_title,
            document_type=document_type,
            issuing_authority=issuing_authority,
        )
    else:
        msg_vio = (
            f"Candidate used {candidate_sittings} sittings, but this programme strictly permits only {max_allowed}."
        )
        return RuleTrace(
            rule_code=rule_code,
            rule_type="OLEVEL_SITTINGS",
            description=description,
            status=RuleEvaluationStatus.VIOLATED,
            candidate_value=candidate_sittings,
            required_value=f"<= {max_allowed} sitting(s)",
            trace_message=msg_vio,
            policy_citation=citation,
            source_page=page,
            document_title=document_title,
            document_type=document_type,
            issuing_authority=issuing_authority,
        )


def check_institutional_exception(
    candidate: Any,
    condition_data: Dict[str, Any],
    rule_code: str,
    description: str,
    citation: str,
    rule_type: str = "INSTITUTIONAL_EXCEPTION",
    page: Optional[int] = None,
    document_title: Optional[str] = None,
    document_type: Optional[str] = None,
    issuing_authority: Optional[str] = None,
) -> RuleTrace:
    """
    Safely evaluates institutional exceptions, waivers, and statutory rules.
    If required candidate information is unavailable or the rule cannot be automatically
    evaluated, returns INDETERMINATE rather than treating it as satisfied.
    """
    cond = condition_data or {}
    waiver_type = cond.get("waiver_type") or cond.get("exception_type") or ""
    desc_lower = (description or "").lower()
    code_lower = (rule_code or "").lower()

    # 1. Statutory / Minimum Age Check
    is_age_rule = (
        waiver_type == "MIN_AGE"
        or "min_age" in cond
        or rule_type == "STATUTORY_AGE"
        or "minimum age" in desc_lower
        or "matriculation age" in desc_lower
        or "age" in code_lower
    )
    if is_age_rule:
        min_age = cond.get("min_age", 16)
        cand_age = (
            candidate.get_effective_age()
            if hasattr(candidate, "get_effective_age")
            else getattr(candidate, "age", None)
        )

        if cand_age is None:
            return RuleTrace(
                rule_code=rule_code,
                rule_type=rule_type,
                description=description,
                status=RuleEvaluationStatus.INDETERMINATE,
                candidate_value=None,
                required_value=f"Age >= {min_age}",
                trace_message=(
                    "Candidate age or date of birth has not been provided in candidate profile to verify minimum age."
                ),
                policy_citation=citation,
                source_page=page,
                document_title=document_title,
                document_type=document_type,
                issuing_authority=issuing_authority,
            )

        if cand_age >= min_age:
            return RuleTrace(
                rule_code=rule_code,
                rule_type=rule_type,
                description=description,
                status=RuleEvaluationStatus.SATISFIED,
                candidate_value=cand_age,
                required_value=f"Age >= {min_age}",
                trace_message=(
                    f"Candidate age of {cand_age} meets or exceeds required minimum matriculation age of {min_age}."
                ),
                policy_citation=citation,
                source_page=page,
                document_title=document_title,
                document_type=document_type,
                issuing_authority=issuing_authority,
            )
        else:
            return RuleTrace(
                rule_code=rule_code,
                rule_type=rule_type,
                description=description,
                status=RuleEvaluationStatus.VIOLATED,
                candidate_value=cand_age,
                required_value=f"Age >= {min_age}",
                trace_message=f"Candidate age of {cand_age} is below statutory minimum matriculation age of {min_age}.",
                policy_citation=citation,
                source_page=page,
                document_title=document_title,
                document_type=document_type,
                issuing_authority=issuing_authority,
            )

    # 2. Concessional Pass Check (e.g. Mathematics Pass D7/E8 accepted in lieu of credit)
    is_concessional = (
        waiver_type in ("CONCESSIONAL_PASS", "MATHS_CONCESSION")
        or "allowed_pass" in cond
        or "concession" in cond
    )
    if is_concessional:
        subject = normalize_subject_name(cond.get("subject", "Mathematics"))
        allowed_grade = (
            cond.get("allowed_pass") or cond.get("concession") or cond.get("min_grade") or "E8"
        ).strip().upper()
        allowed_rank = GRADE_RANKS.get(allowed_grade, 8)

        olevel_results = getattr(candidate, "olevel_results", None)
        if not olevel_results:
            return RuleTrace(
                rule_code=rule_code,
                rule_type=rule_type,
                description=description,
                status=RuleEvaluationStatus.INDETERMINATE,
                candidate_value=None,
                required_value=f"{subject} grade >= {allowed_grade}",
                trace_message="No O-Level results provided to evaluate concessional pass requirement.",
                policy_citation=citation,
                source_page=page,
                document_title=document_title,
                document_type=document_type,
                issuing_authority=issuing_authority,
            )

        best_subj_grade = None
        best_rank = 99
        for q in olevel_results:
            if normalize_subject_name(q.subject) == subject:
                r = GRADE_RANKS.get(q.grade.strip().upper(), 9)
                if r < best_rank:
                    best_rank = r
                    best_subj_grade = q.grade.strip().upper()

        if best_subj_grade is None:
            return RuleTrace(
                rule_code=rule_code,
                rule_type=rule_type,
                description=description,
                status=RuleEvaluationStatus.VIOLATED,
                candidate_value="Missing",
                required_value=f"{subject} grade >= {allowed_grade}",
                trace_message=(
                    f"Candidate has no result in {subject}; "
                    f"requires at least a concessional pass grade of {allowed_grade}."
                ),
                policy_citation=citation,
                source_page=page,
                document_title=document_title,
                document_type=document_type,
                issuing_authority=issuing_authority,
            )

        if best_rank <= allowed_rank:
            return RuleTrace(
                rule_code=rule_code,
                rule_type=rule_type,
                description=description,
                status=RuleEvaluationStatus.SATISFIED,
                candidate_value=best_subj_grade,
                required_value=f"{subject} grade >= {allowed_grade}",
                trace_message=(
                    f"Candidate achieved grade {best_subj_grade} in {subject}, "
                    f"satisfying concessional pass requirement ({allowed_grade} or better)."
                ),
                policy_citation=citation,
                source_page=page,
                document_title=document_title,
                document_type=document_type,
                issuing_authority=issuing_authority,
            )
        else:
            return RuleTrace(
                rule_code=rule_code,
                rule_type=rule_type,
                description=description,
                status=RuleEvaluationStatus.VIOLATED,
                candidate_value=best_subj_grade,
                required_value=f"{subject} grade >= {allowed_grade}",
                trace_message=(
                    f"Candidate achieved grade {best_subj_grade} in {subject}, "
                    f"which fails required concessional pass grade of {allowed_grade}."
                ),
                policy_citation=citation,
                source_page=page,
                document_title=document_title,
                document_type=document_type,
                issuing_authority=issuing_authority,
            )

    # 3. Unsupported or Complex Institutional Exception
    # Safe fallback: Never silently treat as satisfied! Return INDETERMINATE for manual review.
    return RuleTrace(
        rule_code=rule_code,
        rule_type=rule_type,
        description=description,
        status=RuleEvaluationStatus.INDETERMINATE,
        candidate_value="UNAVAILABLE",
        required_value=str(cond or description or "Institutional Requirement"),
        trace_message=(
            f"Institutional exception rule '{rule_code}' ({description or 'special remark'}) requires "
            f"manual institutional review or credentials unavailable in profile; marked INDETERMINATE."
        ),
        policy_citation=citation,
        source_page=page,
        document_title=document_title,
        document_type=document_type,
        issuing_authority=issuing_authority,
    )


def map_research_rule_to_production_schema(rule_dict: Dict[str, Any]) -> Dict[str, Any]:
    """
    Maps research corpus rule structures into the production admission rule schema.
    - Preserves SPECIAL_WAIVER as research classification while mapping production rule_type to INSTITUTIONAL_EXCEPTION.
    - Canonically normalises min_credits and min_total_credits.
    - Preserves verification_status (PROVISIONAL rules are never automatically changed to VERIFIED).
    """
    prod_rule = dict(rule_dict)
    raw_type = rule_dict.get("rule_type", "")
    cond = dict(rule_dict.get("condition") or rule_dict.get("target_value") or {})

    # 1. Rule Type Mapping
    if raw_type == "SPECIAL_WAIVER":
        prod_rule["rule_type"] = "INSTITUTIONAL_EXCEPTION"
        prod_rule["research_rule_type"] = "SPECIAL_WAIVER"
    elif raw_type in (
        "UTME_SCORE",
        "UTME_SUBJECTS",
        "OLEVEL_COMPULSORY",
        "OLEVEL_SITTINGS",
        "INSTITUTIONAL_EXCEPTION",
    ):
        prod_rule["rule_type"] = raw_type
    else:
        prod_rule["rule_type"] = raw_type

    # 2. Canonical Normalisation of O-Level condition fields
    if "min_credits" in cond and "min_total_credits" not in cond:
        cond["min_total_credits"] = cond["min_credits"]
    elif "min_total_credits" in cond and "min_credits" not in cond:
        cond["min_credits"] = cond["min_total_credits"]

    prod_rule["condition"] = cond

    # 3. Verification status preservation (never auto-promote to VERIFIED)
    status = rule_dict.get("verification_status", "PROVISIONAL") or "PROVISIONAL"
    prod_rule["verification_status"] = status

    return prod_rule
