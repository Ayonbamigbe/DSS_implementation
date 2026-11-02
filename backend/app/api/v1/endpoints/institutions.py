from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from backend.app.db.session import get_db
from backend.app.models import Institution
from backend.app.schemas.institution import InstitutionBase, InstitutionDetail

router = APIRouter()


@router.get("", response_model=List[InstitutionBase])
def list_institutions(
    institution_type: Optional[str] = Query(None, description="Filter by Federal, State, Private"),
    state: Optional[str] = Query(None, description="Filter by state"),
    db: Session = Depends(get_db),
):
    query = db.query(Institution)
    if institution_type:
        query = query.filter(Institution.institution_type.ilike(institution_type))
    if state:
        query = query.filter(Institution.state.ilike(state))
    return query.order_by(Institution.name).all()


@router.get("/{institution_id}", response_model=InstitutionDetail)
def get_institution(institution_id: int, db: Session = Depends(get_db)):
    inst = db.query(Institution).filter(Institution.id == institution_id).first()
    if not inst:
        raise HTTPException(status_code=404, detail="Institution not found")
    return inst
