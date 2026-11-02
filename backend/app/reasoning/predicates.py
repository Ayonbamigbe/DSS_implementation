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
    compulsory_subjects_raw = condition_data.get("compulsory_subjects", [])
    min_total_credits = condition_data.get("min_total_credits", 5)
    max_sittings = condition_data.get("max_sittings", 2)
    min_grade_str = condition_data.get("min_grade", "C6")
    min_grade_rank = GRADE_RANKS.get(min_grade_str.upper(), CREDIT_THRESHOLD_RANK)

    compulsory_subjects = [normalize_subject_name(s) for s in compulsory_subjects_raw]

    if not candidate_qualifications:
        return RuleTrace(
            rule_code=rule_code,
            rule_type="OLEVEL_COMPULSORY",
            description=description,
            status=RuleEvaluationStatus.INDETERMINATE,
            candidate_value=None,
            required_value=f"At least {min_total_credits} credits including {', '.join(compulsory_subjects)}",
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
    total_credits = 0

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

    for subj, grd in best_grades.items():
        if GRADE_RANKS.get(grd, 9) <= CREDIT_THRESHOLD_RANK:
            total_credits += 1

    missing_or_failed_compulsory = []
    for req_subj in compulsory_subjects:
        if req_subj not in best_grades:
            missing_or_failed_compulsory.append(f"{req_subj} (Missing)")
        else:
            achieved_grade = best_grades[req_subj]
            achieved_rank = GRADE_RANKS.get(achieved_grade, 9)
            if achieved_rank > min_grade_rank:
                missing_or_failed_compulsory.append(f"{req_subj} (Grade {achieved_grade} is below {min_grade_str})")

    has_enough_credits = total_credits >= min_total_credits
    all_compulsory_passed = len(missing_or_failed_compulsory) == 0

    req_str = f"{min_total_credits} credits at <= {max_sittings} sittings, including: {', '.join(compulsory_subjects)}"

    if has_enough_credits and all_compulsory_passed:
        return RuleTrace(
            rule_code=rule_code,
            rule_type="OLEVEL_COMPULSORY",
            description=description,
            status=RuleEvaluationStatus.SATISFIED,
            candidate_value={
                "total_credits": total_credits,
                "compulsory_grades": {s: best_grades.get(s, "N/A") for s in compulsory_subjects},
            },
            required_value=req_str,
            trace_message=(
                f"Candidate satisfies O-Level condition with {total_credits} credits "
                f"and passed all compulsory subjects ({', '.join(compulsory_subjects)})."
            ),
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

        return RuleTrace(
            rule_code=rule_code,
            rule_type="OLEVEL_COMPULSORY",
            description=description,
            status=RuleEvaluationStatus.VIOLATED,
            candidate_value={
                "total_credits": total_credits,
                "grades": best_grades,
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
