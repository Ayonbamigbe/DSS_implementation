import time
from typing import List, Dict, Any, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload, selectinload
from backend.app.db.session import get_db
from backend.app.models import (
    Programme,
    Faculty,
    PolicyVersion,
    PolicyStatus,
    CandidateProfile,
    CandidateQualification,
    EligibilityAssessment,
    ConstraintResult,
    Recommendation,
    VerdictStatus,
    ConstraintStatus,
)
from backend.app.models.rule import AdmissionRule
from backend.app.schemas.evaluation import (
    EvaluateCandidateRequest,
    EvaluateCandidateResponse,
)
from backend.app.reasoning.types import (
    CandidateProfileInput,
    RuleEvaluationStatus,
)
from backend.app.reasoning.engine import ConstraintReasoningEngine

router = APIRouter()

# In-memory cached catalog to eliminate N+1 round-trip queries over remote cloud PostgreSQL
_ACTIVE_CATALOG_CACHE: Optional[List[Dict[str, Any]]] = None
_CACHE_TIMESTAMP: float = 0.0


def invalidate_catalog_cache():
    """Invalidates the in-memory catalog cache when policy rules are modified."""
    global _ACTIVE_CATALOG_CACHE, _CACHE_TIMESTAMP
    _ACTIVE_CATALOG_CACHE = None
    _CACHE_TIMESTAMP = 0.0


def _build_rule_data(rule):
    cond = rule.conditions[0].target_value if rule.conditions else {}
    doc = rule.document or (rule.policy_version.document if rule.policy_version else None)
    return {
        "id": rule.id,
        "policy_version_id": rule.policy_version_id,
        "rule_code": rule.rule_code,
        "rule_type": rule.rule_type.value,
        "description": rule.description,
        "source_citation": rule.source_citation,
        "source_page": rule.source_page,
        "document_title": doc.title if doc else None,
        "document_type": doc.document_type if doc else None,
        "issuing_authority": doc.issuing_authority if doc else None,
        "source_url": doc.source_url if doc else None,
        "verification_status": getattr(rule, "verification_status", "PROVISIONAL") or "PROVISIONAL",
        "condition": cond,
    }


def _get_active_catalog(db: Session) -> List[Dict[str, Any]]:
    global _ACTIVE_CATALOG_CACHE, _CACHE_TIMESTAMP
    now = time.time()
    # Cache is valid for 1 hour unless invalidated
    if _ACTIVE_CATALOG_CACHE is not None and (now - _CACHE_TIMESTAMP < 3600):
        return _ACTIVE_CATALOG_CACHE

    pvs = (
        db.query(PolicyVersion)
        .filter(PolicyVersion.status == PolicyStatus.ACTIVE)
        .options(
            joinedload(PolicyVersion.programme)
            .joinedload(Programme.faculty)
            .joinedload(Faculty.institution),
            selectinload(PolicyVersion.rules).selectinload(AdmissionRule.conditions),
            selectinload(PolicyVersion.rules).joinedload(AdmissionRule.document),
        )
        .all()
    )
    catalog = []
    for pv in pvs:
        prog = pv.programme
        if not prog or not prog.faculty:
            continue
        fac = prog.faculty
        inst = fac.institution
        rules = [_build_rule_data(r) for r in pv.rules]
        min_score = 180
        for r in pv.rules:
            if r.rule_type.value == "UTME_SCORE" and r.conditions:
                min_score = r.conditions[0].target_value.get("min_score", 180)

        catalog.append(
            {
                "id": prog.id,
                "name": prog.name,
                "faculty_name": fac.name,
                "institution_id": inst.id if inst else None,
                "institution_name": inst.name if inst else None,
                "institution_code": inst.code if inst else None,
                "institution_type": inst.institution_type if inst else "Federal",
                "min_score": min_score,
                "rules": rules,
            }
        )

    _ACTIVE_CATALOG_CACHE = catalog
    _CACHE_TIMESTAMP = now
    return catalog


@router.post("/evaluate", response_model=EvaluateCandidateResponse)
def evaluate_candidate(
    request: EvaluateCandidateRequest,
    db: Session = Depends(get_db),
):
    # 1. Fetch Target Programme & Policy using eager joins
    prog = (
        db.query(Programme)
        .options(joinedload(Programme.faculty).joinedload(Faculty.institution))
        .filter(Programme.id == request.programme_id)
        .first()
    )
    if not prog:
        raise HTTPException(status_code=404, detail="Target programme not found")

    fac = prog.faculty
    inst = fac.institution if fac else None
    if not fac or not inst:
        raise HTTPException(status_code=404, detail="Programme faculty or institution not found")

    active_pv = (
        db.query(PolicyVersion)
        .options(
            joinedload(PolicyVersion.rules).joinedload(AdmissionRule.conditions),
            joinedload(PolicyVersion.rules).joinedload(AdmissionRule.document),
        )
        .filter(
            PolicyVersion.programme_id == prog.id,
            PolicyVersion.status == PolicyStatus.ACTIVE,
        )
        .first()
    )
    if not active_pv:
        raise HTTPException(
            status_code=400,
            detail="No active policy version found for this programme.",
        )

    rules_data = [_build_rule_data(r) for r in active_pv.rules]

    # 2. Assemble Candidate Input for Reasoning Engine
    candidate_input = CandidateProfileInput(
        utme_score=request.utme_score,
        utme_subjects=request.utme_subjects,
        olevel_results=request.olevel_results,
        sittings_count=request.sittings_count,
        state_of_origin=request.state_of_origin,
        preferred_institution_type=request.preferred_institution_type,
        age=request.age,
        date_of_birth=request.date_of_birth,
    )

    # 3. Check preliminary target satisfaction: only load full catalog if candidate is ineligible
    target_traces = ConstraintReasoningEngine.evaluate_programme_rules(candidate_input, rules_data)
    is_ineligible = any(t.status == RuleEvaluationStatus.VIOLATED for t in target_traces)

    catalog = _get_active_catalog(db) if is_ineligible else None

    # 4. Execute Symbolic Constraint Engine
    result = ConstraintReasoningEngine.evaluate(
        candidate=candidate_input,
        programme_id=prog.id,
        programme_name=prog.name,
        faculty_name=fac.name,
        institution_name=inst.name,
        admission_cycle=active_pv.admission_cycle,
        rules_data=rules_data,
        candidate_catalog=catalog,
        institution_id=inst.id,
        policy_version_id=active_pv.id,
    )

    # 4. Save Candidate Profile and Assessment for Audit Logging
    db_profile = CandidateProfile(
        session_id=request.session_id,
        utme_score=request.utme_score,
        utme_subjects=request.utme_subjects,
        sittings_count=request.sittings_count,
        state_of_origin=request.state_of_origin,
    )
    db.add(db_profile)
    db.flush()

    for q in request.olevel_results:
        db_qual = CandidateQualification(
            profile_id=db_profile.id,
            subject=q.subject,
            grade=q.grade,
            sitting_number=q.sitting_number,
            exam_board=q.exam_board or "WAEC",
        )
        db.add(db_qual)

    db_verdict = VerdictStatus(result.verdict.value)
    db_assessment = EligibilityAssessment(
        profile_id=db_profile.id,
        programme_id=prog.id,
        policy_version_id=active_pv.id,
        verdict=db_verdict,
        summary_explanation=result.summary_explanation,
        execution_time_ms=result.execution_time_ms,
    )
    db.add(db_assessment)
    db.flush()

    # Save individual constraint traces
    rule_map = {r.rule_code: r.id for r in active_pv.rules}
    for trace in result.traces:
        rule_id = rule_map.get(trace.rule_code)
        if rule_id:
            c_res = ConstraintResult(
                assessment_id=db_assessment.id,
                rule_id=rule_id,
                status=ConstraintStatus(trace.status.value),
                candidate_value=trace.candidate_value,
                required_value=trace.required_value,
                rule_trace_text=trace.trace_message,
                policy_citation=trace.policy_citation,
            )
            db.add(c_res)

    # Save recommendations if any
    for rec in result.recommended_alternatives:
        db_rec = Recommendation(
            assessment_id=db_assessment.id,
            alternative_programme_id=rec.programme_id,
            match_score=rec.match_score,
            rationale=rec.rationale,
        )
        db.add(db_rec)

    db.commit()

    return EvaluateCandidateResponse(
        assessment_id=db_assessment.id,
        verdict=result.verdict,
        programme_id=prog.id,
        programme_name=prog.name,
        faculty_name=fac.name,
        institution_name=inst.name,
        institution_code=inst.code,
        admission_cycle=active_pv.admission_cycle,
        policy_version_id=active_pv.id,
        contributing_rule_ids=[r["id"] for r in rules_data if "id" in r],
        summary_explanation=result.summary_explanation,
        traces=result.traces,
        satisfied_rules=result.satisfied_rules,
        violated_rules=result.violated_rules,
        indeterminate_rules=result.indeterminate_rules,
        recommended_alternatives=result.recommended_alternatives,
        execution_time_ms=result.execution_time_ms,
    )


@router.get("/assessments/{assessment_id}")
def get_assessment(assessment_id: int, db: Session = Depends(get_db)):
    assessment = db.query(EligibilityAssessment).filter(EligibilityAssessment.id == assessment_id).first()
    if not assessment:
        raise HTTPException(status_code=404, detail="Assessment not found")

    return {
        "assessment_id": assessment.id,
        "programme_name": assessment.programme.name,
        "institution_name": assessment.programme.faculty.institution.name,
        "verdict": assessment.verdict.value,
        "explanation": assessment.summary_explanation,
        "execution_time_ms": assessment.execution_time_ms,
        "created_at": assessment.created_at,
        "trace_results": [
            {
                "rule_type": cr.rule.rule_type.value,
                "status": cr.status.value,
                "trace_message": cr.rule_trace_text,
                "policy_citation": cr.policy_citation,
            }
            for cr in assessment.constraint_results
        ],
        "recommendations": [
            {
                "programme_name": rec.alternative_programme.name,
                "institution_name": rec.alternative_programme.faculty.institution.name,
                "match_score": rec.match_score,
                "rationale": rec.rationale,
            }
            for rec in assessment.recommendations
        ],
    }
