from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional

from backend.app.db.session import get_db
from backend.app.models.policy import PolicyDocument
from backend.app.models.rule import AdmissionRule
from backend.app.schemas.policy import PolicyDocumentOut

router = APIRouter()


@router.get("", response_model=List[PolicyDocumentOut], include_in_schema=False)
@router.get("/", response_model=List[PolicyDocumentOut])
def list_policy_documents(
    document_type: Optional[str] = Query(None, description="Filter by document type/category"),
    issuing_authority: Optional[str] = Query(None, description="Filter by issuing authority"),
    db: Session = Depends(get_db),
):
    """
    Retrieve authoritative admission policy publications and regulatory sources.
    Includes national brochures, university prospectuses, screening notices,
    departmental guidelines, and O-Level regulatory guidance.
    """
    query = db.query(PolicyDocument)
    if document_type:
        query = query.filter(PolicyDocument.document_type == document_type)
    if issuing_authority:
        query = query.filter(PolicyDocument.issuing_authority.ilike(f"%{issuing_authority}%"))

    docs = query.order_by(PolicyDocument.publication_year.desc(), PolicyDocument.title.asc()).all()

    results: List[PolicyDocumentOut] = []
    for doc in docs:
        rule_count = db.query(func.count(AdmissionRule.id)).filter(AdmissionRule.document_id == doc.id).scalar() or 0
        results.append(
            PolicyDocumentOut(
                id=doc.id,
                title=doc.title,
                issuing_authority=doc.issuing_authority,
                document_type=doc.document_type,
                publication_year=doc.publication_year,
                source_url=doc.source_url,
                created_at=doc.created_at,
                rule_count=rule_count,
            )
        )
    return results
