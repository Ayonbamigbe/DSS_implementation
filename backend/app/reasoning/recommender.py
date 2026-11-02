from typing import List, Optional
from backend.app.reasoning.types import (
    CandidateProfileInput,
    RecommendedProgramme,
)


def classify_faculty(faculty_name: str) -> str:
    """Categorizes a faculty into its primary academic domain cluster."""
    fn = faculty_name.lower().strip()
    medical_keys = ["medical", "medicine", "health", "pharmacy", "nursing", "dentistry", "allied health"]
    if any(k in fn for k in medical_keys):
        return "medical_health"

    mgmt_keys = [
        "social science", "social sciences", "management", "administration",
        "business", "finance", "accounting", "economics",
    ]
    if any(k in fn for k in mgmt_keys):
        return "social_mgmt"

    arts_keys = ["law", "legal", "arts", "humanities", "languages", "linguistics"]
    if any(k in fn for k in arts_keys):
        return "arts_humanities"

    stem_keys = [
        "engineering", "technology", "computing", "computer", "science", "physical",
        "agriculture", "agricultural", "environmental", "basic medical",
    ]
    if any(k in fn for k in stem_keys):
        return "science_tech"
    return "other"


def compute_faculty_similarity(target_faculty: str, alternative_faculty: str) -> float:
    """Computes academic similarity between 0.0 and 1.0 based on discipline clusters."""
    tf = target_faculty.strip().lower()
    af = alternative_faculty.strip().lower()

    if tf == af:
        return 1.0

    c_target = classify_faculty(target_faculty)
    c_alt = classify_faculty(alternative_faculty)

    # Same academic cluster (e.g. Science and Engineering)
    if c_target != "other" and c_target == c_alt:
        return 0.75

    # Adjacent quantitative/scientific crossover: Science & Medicine
    if {c_target, c_alt} == {"science_tech", "medical_health"}:
        return 0.35

    # Completely incompatible academic tracks (e.g. Engineering <-> Accounting, Law <-> Science)
    return 0.0


def rank_recommendations(
    candidate: CandidateProfileInput,
    target_programme_id: int,
    target_faculty: str,
    eligible_programmes: List[dict],
    target_institution_id: Optional[int] = None,
    preferred_institution_type: Optional[str] = None,
    w1: float = 0.45,  # Faculty similarity weight
    w2: float = 0.25,  # Score buffer weight
    w3: float = 0.20,  # Same institution affinity weight
    w4: float = 0.10,  # Institution preference weight
) -> List[RecommendedProgramme]:
    """Ranks eligible alternative programmes using multi-criteria soft valued constraints.

    Ensures hard constraint invariant: ONLY programmes where E(c, p') == ELIGIBLE are passed in.
    Prunes academically incompatible disciplines (e.g. Engineering applicants are never recommended Accounting).
    """
    ranked: List[RecommendedProgramme] = []
    cand_score = candidate.utme_score or 200

    for prog in eligible_programmes:
        if prog["id"] == target_programme_id:
            continue

        alt_faculty = prog.get("faculty_name", "")
        min_score = prog.get("min_score", 180)
        inst_type = prog.get("institution_type", "Federal")
        alt_inst_id = prog.get("institution_id")

        # 1. Faculty Similarity (0..1)
        sim_score = compute_faculty_similarity(target_faculty, alt_faculty)

        # STRICT ACADEMIC DISCIPLINE FILTER:
        # Never recommend across completely incompatible academic tracks (e.g. Engineering -> Accounting/Law)
        if sim_score <= 0.0:
            continue

        # 2. Score Safety Margin (0..1)
        score_diff = cand_score - min_score
        score_margin = min(1.0, max(0.0, score_diff / 100.0))

        # 3. Same Institution Proximity (0..1)
        # Give strong priority to courses at the applicant's chosen institution
        same_inst_score = 1.0 if (target_institution_id and alt_inst_id == target_institution_id) else 0.4

        # 4. Preference Alignment (0..1)
        pref_score = 0.5
        if preferred_institution_type:
            if inst_type.lower() == preferred_institution_type.lower():
                pref_score = 1.0
            else:
                pref_score = 0.3

        # Multi-Criteria Valued CSP Score (0..100)
        total_score = ((w1 * sim_score) + (w2 * score_margin) + (w3 * same_inst_score) + (w4 * pref_score)) * 100.0

        rationale_parts = []
        if target_institution_id and alt_inst_id == target_institution_id:
            rationale_parts.append(f"Available at your selected university ({prog.get('institution_code')})")

        if sim_score >= 0.9:
            rationale_parts.append(f"Shares same faculty ({alt_faculty}) as your original choice")
        elif sim_score >= 0.7:
            rationale_parts.append(f"Closely allied discipline in {alt_faculty}")

        if score_diff >= 30:
            rationale_parts.append(f"Strong UTME safety margin (+{score_diff} above cut-off {min_score})")
        elif score_diff >= 0:
            rationale_parts.append(f"Meets cut-off score ({min_score})")

        ranked.append(
            RecommendedProgramme(
                programme_id=prog["id"],
                programme_name=prog["name"],
                faculty_name=alt_faculty,
                institution_id=prog["institution_id"],
                institution_name=prog["institution_name"],
                institution_code=prog["institution_code"],
                institution_type=inst_type,
                min_score=min_score,
                match_score=round(total_score, 1),
                rationale="; ".join(rationale_parts) + ".",
                satisfied_conditions_summary=prog.get("satisfied_summary", []),
            )
        )

    # Sort descending by match score
    ranked.sort(key=lambda x: x.match_score, reverse=True)
    return ranked
