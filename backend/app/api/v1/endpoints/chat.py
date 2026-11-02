import re
from typing import List, Optional, Dict, Any
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from backend.app.db.session import get_db
from backend.app.models import Programme, PolicyVersion, PolicyStatus
from backend.app.reasoning.types import (
    CandidateProfileInput,
    OLevelResultInput,
    EvaluationVerdict,
)
from backend.app.reasoning.engine import ConstraintReasoningEngine
from backend.app.api.v1.endpoints.evaluation import _build_rule_data, _get_active_catalog

router = APIRouter()


class ChatMessageRequest(BaseModel):
    message: str
    session_id: Optional[str] = "default_session"
    current_profile: Optional[CandidateProfileInput] = None
    target_programme_id: Optional[int] = None


class ChatMessageResponse(BaseModel):
    reply: str
    updated_profile: CandidateProfileInput
    target_programme_id: Optional[int] = None
    target_programme_name: Optional[str] = None
    evaluation: Optional[Dict[str, Any]] = None
    suggested_actions: List[str] = []


def _extract_slots_from_text(text: str, profile: CandidateProfileInput) -> CandidateProfileInput:
    """Extracts academic credentials from school leaver natural language input."""
    text_lower = text.lower()

    # 1. Extract UTME score (number between 100 and 400)
    score_match = re.search(
        r"\b(?:jamb|utme|scored|got|have|score)?\s*(?:of|is|:)?\s*([1-3][0-9]{2}|400)\b",
        text_lower,
    )
    if score_match:
        try:
            val = int(score_match.group(1))
            if 100 <= val <= 400:
                profile.utme_score = val
        except ValueError:
            pass

    # 2. Extract Sittings
    if "one sitting" in text_lower or "1 sitting" in text_lower or "single sitting" in text_lower:
        profile.sittings_count = 1
    elif "two sitting" in text_lower or "2 sitting" in text_lower or "combined" in text_lower:
        profile.sittings_count = 2

    # 3. Extract O-Level Grades (e.g. "maths B3", "english C4", "physics D7")
    subject_grade_pattern = (
        r"\b(maths?|english|physics|chemistry|biology|economics|literature|"
        r"government|crk|crs|irk|agric|geography)\s*[:=\-]?\s*([a-c][1-6]|[d-f][7-9])\b"
    )
    matches = re.findall(subject_grade_pattern, text_lower)

    existing_subjects = {q.subject.lower() for q in profile.olevel_results}
    name_map = {
        "math": "Mathematics",
        "maths": "Mathematics",
        "english": "English Language",
        "physics": "Physics",
        "chemistry": "Chemistry",
        "biology": "Biology",
        "economics": "Economics",
        "literature": "Literature in English",
        "government": "Government",
        "crk": "Christian Religious Studies",
        "crs": "Christian Religious Studies",
        "irk": "Islamic Religious Studies",
        "agric": "Agricultural Science",
        "geography": "Geography",
    }

    for subj_key, grade_val in matches:
        canonical_name = name_map.get(subj_key, subj_key.title())
        if canonical_name.lower() not in existing_subjects:
            profile.olevel_results.append(
                OLevelResultInput(
                    subject=canonical_name,
                    grade=grade_val.upper(),
                    sitting_number=profile.sittings_count,
                )
            )
            existing_subjects.add(canonical_name.lower())

    # 4. Extract UTME subjects if listed
    synonyms_to_standard = [
        (["english language", "english", "eng"], "English Language"),
        (["mathematics", "maths", "math"], "Mathematics"),
        (["physics", "phys"], "Physics"),
        (["chemistry", "chem"], "Chemistry"),
        (["biology", "bio"], "Biology"),
        (["economics", "econ", "econs"], "Economics"),
        (["government", "govt"], "Government"),
        (["literature in english", "literature", "lit"], "Literature in English"),
        (["christian religious studies", "crs", "crk"], "Christian Religious Studies"),
        (["geography", "geo"], "Geography"),
    ]
    found_utme = []
    for syn_list, canonical in synonyms_to_standard:
        if any(re.search(rf"\b{re.escape(syn)}\b", text_lower) for syn in syn_list):
            if canonical not in found_utme:
                found_utme.append(canonical)

    if len(found_utme) >= 4 and not profile.utme_subjects:
        profile.utme_subjects = found_utme[:4]

    return profile


@router.post("/message", response_model=ChatMessageResponse)
def handle_chat_message(request: ChatMessageRequest, db: Session = Depends(get_db)):
    profile = request.current_profile or CandidateProfileInput()
    profile = _extract_slots_from_text(request.message, profile)

    # Detect Programme Intent if not already set
    programme_id = request.target_programme_id
    prog_name = None

    if not programme_id:
        all_progs = db.query(Programme).all()
        for p in all_progs:
            # Check if programme name and/or institution mentioned
            if p.name.lower() in request.message.lower():
                inst_code = p.faculty.institution.code.lower()
                inst_name = p.faculty.institution.name.lower()
                if inst_code in request.message.lower() or inst_name in request.message.lower():
                    programme_id = p.id
                    break
        # Fallback to first matching programme name if university not mentioned
        if not programme_id:
            for p in all_progs:
                if p.name.lower() in request.message.lower():
                    programme_id = p.id
                    break

    target_prog = None
    if programme_id:
        target_prog = db.query(Programme).filter(Programme.id == programme_id).first()
        if target_prog:
            prog_name = f"{target_prog.name} ({target_prog.faculty.institution.code})"

    # Evaluate if we have a target programme and minimal credentials
    eval_result_dict = None
    suggested_actions = []

    if target_prog:
        active_pv = (
            db.query(PolicyVersion)
            .filter(
                PolicyVersion.programme_id == target_prog.id,
                PolicyVersion.status == PolicyStatus.ACTIVE,
            )
            .first()
        )
        if active_pv:
            rules_data = [_build_rule_data(r) for r in active_pv.rules]
            catalog = _get_active_catalog(db)
            eval_res = ConstraintReasoningEngine.evaluate(
                candidate=profile,
                programme_id=target_prog.id,
                programme_name=target_prog.name,
                faculty_name=target_prog.faculty.name,
                institution_name=target_prog.faculty.institution.name,
                admission_cycle=active_pv.admission_cycle,
                rules_data=rules_data,
                candidate_catalog=catalog,
            )
            eval_result_dict = eval_res.model_dump()

            if eval_res.verdict == EvaluationVerdict.ELIGIBLE:
                reply = (
                    f"Great news! Based on the official admission policy, you are **ELIGIBLE** for {target_prog.name} "
                    f"at {target_prog.faculty.institution.name}.\n\n"
                    f"All mandatory requirements have been satisfied based on {active_pv.admission_cycle} regulations."
                )
                suggested_actions = ["View Evaluation Audit Trail", "Check Alternative Options"]
            elif eval_res.verdict == EvaluationVerdict.INELIGIBLE:
                failed_points = [f"• {t.rule_type}: {t.trace_message}" for t in eval_res.violated_rules]
                failed_str = "\n".join(failed_points)
                alt_note = ""
                if eval_res.recommended_alternatives:
                    top_alt = eval_res.recommended_alternatives[0]
                    alt_note = (
                        f"\n\n**Recommended Alternative**: You are eligible for **{top_alt.programme_name}** at "
                        f"**{top_alt.institution_name}** ({top_alt.match_score}% match)."
                    )
                reply = (
                    f"According to the official admission rules, you do not currently qualify for {target_prog.name} "
                    f"at {target_prog.faculty.institution.name}.\n\n"
                    f"**Reason for ineligibility:**\n{failed_str}{alt_note}"
                )
                suggested_actions = ["Explore Eligible Alternatives", "Simulate What-If Improvements"]
            else:
                missing_points = [f"• {t.rule_type}: {t.trace_message}" for t in eval_res.indeterminate_rules]
                missing_str = "\n".join(missing_points)
                reply = (
                    f"I found the requirements for **{target_prog.name} at {target_prog.faculty.institution.name}**, "
                    f"but we need a bit more information to determine your eligibility:\n\n{missing_str}\n\n"
                    f"Could you please share these details?"
                )
                suggested_actions = ["Provide Missing Scores", "Select Different Course"]
    else:
        # Prompt user to specify course or credentials
        missing_parts = []
        if profile.utme_score is None:
            missing_parts.append("your UTME score")
        if not profile.olevel_results:
            missing_parts.append("your key O-Level subjects and grades")

        if missing_parts:
            details_req = " and ".join(missing_parts)
            reply = (
                "Hello! I am your University Admission Decision Support Assistant. "
                "To check your eligibility against official JAMB and university admission policies, "
                f"please tell me which course and university you are aiming for, along with {details_req}."
            )
        else:
            subj_count = len(profile.olevel_results)
            reply = (
                f"I've recorded your credentials: UTME Score: **{profile.utme_score}**, "
                f"O-Level: **{subj_count} subjects**. Which university and course would you like to check?"
            )
        suggested_actions = ["Check Computer Science at UNILAG", "Check Medicine at UI", "Check Law at OAU"]

    return ChatMessageResponse(
        reply=reply,
        updated_profile=profile,
        target_programme_id=programme_id,
        target_programme_name=prog_name,
        evaluation=eval_result_dict,
        suggested_actions=suggested_actions,
    )
