import time
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from backend.app.db.session import get_db
from backend.app.models import Programme, Faculty, Institution, PolicyVersion, PolicyStatus
from backend.app.schemas.programme import ProgrammeBase, ProgrammeDetailOut, AdmissionRuleOut, RuleConditionOut

router = APIRouter()

# In-memory cache for all programmes to eliminate multi-second remote database query latency
_PROGRAMMES_CACHE: Optional[List[ProgrammeBase]] = None
_PROGRAMMES_CACHE_TIME: float = 0.0


def invalidate_programmes_cache():
    """Invalidates the in-memory programmes list cache when programmes or rules change."""
    global _PROGRAMMES_CACHE, _PROGRAMMES_CACHE_TIME
    _PROGRAMMES_CACHE = None
    _PROGRAMMES_CACHE_TIME = 0.0


@router.get("", response_model=List[ProgrammeBase])
def list_programmes(
    institution_id: Optional[int] = Query(None, description="Filter by institution ID"),
    faculty_id: Optional[int] = Query(None, description="Filter by faculty ID"),
    search: Optional[str] = Query(None, description="Search by programme name"),
    db: Session = Depends(get_db),
):
    global _PROGRAMMES_CACHE, _PROGRAMMES_CACHE_TIME
    now = time.time()

    # Serve from in-memory cache if available and fresh (1 hour TTL)
    if _PROGRAMMES_CACHE is not None and (now - _PROGRAMMES_CACHE_TIME < 3600):
        cached = _PROGRAMMES_CACHE
        if institution_id:
            cached = [p for p in cached if p.institution_id == institution_id]
        if faculty_id:
            cached = [p for p in cached if p.faculty_id == faculty_id]
        if search:
            s_lower = search.lower()
            cached = [p for p in cached if s_lower in p.name.lower()]
        return cached

    query = (
        db.query(Programme, Faculty, Institution)
        .join(Faculty, Programme.faculty_id == Faculty.id)
        .join(Institution, Faculty.institution_id == Institution.id)
    )

    rows = query.order_by(Programme.name).all()
    if not rows:
        return []

    prog_ids = [prog.id for prog, _, _ in rows]

    # Pre-fetch active UTME_SCORE cut-offs in a single bulk query (avoids N+1 query latency)
    from backend.app.models.rule import AdmissionRule, RuleCondition, RuleType
    rules_query = (
        db.query(PolicyVersion.programme_id, RuleCondition.target_value)
        .join(AdmissionRule, AdmissionRule.policy_version_id == PolicyVersion.id)
        .join(RuleCondition, RuleCondition.rule_id == AdmissionRule.id)
        .filter(
            PolicyVersion.programme_id.in_(prog_ids),
            PolicyVersion.status == PolicyStatus.ACTIVE,
            AdmissionRule.rule_type == RuleType.UTME_SCORE,
        )
        .all()
    )
    score_map = {}
    for pid, target_val in rules_query:
        if isinstance(target_val, dict) and "min_score" in target_val:
            score_map[pid] = target_val["min_score"]

    results = []
    for prog, fac, inst in rows:
        min_score = score_map.get(prog.id, 180)
        results.append(
            ProgrammeBase(
                id=prog.id,
                name=prog.name,
                degree_awarded=prog.degree_awarded,
                duration_years=prog.duration_years,
                faculty_id=fac.id,
                faculty_name=fac.name,
                institution_id=inst.id,
                institution_name=inst.name,
                institution_code=inst.code,
                institution_type=inst.institution_type,
                min_score=min_score,
            )
        )

    _PROGRAMMES_CACHE = results
    _PROGRAMMES_CACHE_TIME = now

    filtered = results
    if institution_id:
        filtered = [p for p in filtered if p.institution_id == institution_id]
    if faculty_id:
        filtered = [p for p in filtered if p.faculty_id == faculty_id]
    if search:
        s_lower = search.lower()
        filtered = [p for p in filtered if s_lower in p.name.lower()]
    return filtered


@router.get("/{programme_id}", response_model=ProgrammeDetailOut)
def get_programme_detail(programme_id: int, db: Session = Depends(get_db)):
    prog_tuple = (
        db.query(Programme, Faculty, Institution)
        .join(Faculty, Programme.faculty_id == Faculty.id)
        .join(Institution, Faculty.institution_id == Institution.id)
        .filter(Programme.id == programme_id)
        .first()
    )
    if not prog_tuple:
        raise HTTPException(status_code=404, detail="Programme not found")

    prog, fac, inst = prog_tuple

    active_pv = (
        db.query(PolicyVersion)
        .filter(
            PolicyVersion.programme_id == prog.id,
            PolicyVersion.status == PolicyStatus.ACTIVE,
        )
        .first()
    )

    rules_out = []
    cycle = "2025/2026"
    min_score = 180

    if active_pv:
        cycle = active_pv.admission_cycle
        for r in active_pv.rules:
            conds_out = [
                RuleConditionOut(
                    criterion=c.criterion.value,
                    operator=c.operator.value,
                    target_value=c.target_value,
                )
                for c in r.conditions
            ]
            if r.rule_type.value == "UTME_SCORE" and r.conditions:
                tv = r.conditions[0].target_value
                if isinstance(tv, dict):
                    min_score = tv.get("min_score") or tv.get("score") or 180
                elif isinstance(tv, (int, float)):
                    min_score = int(tv)
                else:
                    min_score = 180

            doc = r.document or (active_pv.document if active_pv else None)
            doc_title = doc.title if doc else None
            doc_type = doc.document_type if doc else None
            doc_auth = doc.issuing_authority if doc else None
            source_url = doc.source_url if doc else None
            v_status = getattr(r, "verification_status", "PROVISIONAL") or "PROVISIONAL"

            rules_out.append(
                AdmissionRuleOut(
                    id=r.id,
                    rule_code=r.rule_code,
                    rule_type=r.rule_type.value,
                    description=r.description,
                    is_mandatory=r.is_mandatory,
                    source_citation=r.source_citation,
                    source_page=r.source_page,
                    document_title=doc_title,
                    document_type=doc_type,
                    issuing_authority=doc_auth,
                    source_url=source_url,
                    verification_status=v_status,
                    conditions=conds_out,
                )
            )

    return ProgrammeDetailOut(
        id=prog.id,
        name=prog.name,
        degree_awarded=prog.degree_awarded,
        duration_years=prog.duration_years,
        faculty_id=fac.id,
        faculty_name=fac.name,
        institution_id=inst.id,
        institution_name=inst.name,
        institution_code=inst.code,
        institution_type=inst.institution_type,
        min_score=min_score,
        admission_cycle=cycle,
        rules=rules_out,
    )
