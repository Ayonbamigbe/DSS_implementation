from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from backend.app.core.config import settings
from backend.app.db.session import get_db

router = APIRouter()


@router.get("/health")
def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        db_status = "connected"
        engine_name = str(db.bind.dialect.name)
        from backend.app.models import Institution
        inst_count = db.query(Institution).count()
    except Exception as e:
        db_status = f"unhealthy: {str(e)}"
        engine_name = "unknown"
        inst_count = 0

    return {
        "status": "healthy",
        "system": "Hybrid Admission DSS",
        "database": db_status,
        "engine": engine_name,
        "institutions_count": inst_count,
        "version": "1.0.0",
        "instance_id": settings.INSTANCE_ID,
        "environment": settings.ENVIRONMENT,
        "testing_mode": bool(settings.TESTING),
    }
