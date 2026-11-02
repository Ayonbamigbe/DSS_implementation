from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.core.config import settings
from backend.app.api.v1.router import api_router
from backend.app.db.session import engine, Base

# Ensure tables exist
Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Ensures database has essential institutional data upon initial cloud deployment."""
    from backend.app.db.session import SessionLocal
    from backend.app.models import Institution
    db = SessionLocal()
    try:
        inst_count = db.query(Institution).count()
        if inst_count == 0:
            print("[CLOUD-INIT] Empty database detected. Auto-seeding 233 universities & 2,123 programmes...")
            from scripts.national_university_extraction import run_national_extraction_pipeline
            run_national_extraction_pipeline()
            print("[CLOUD-INIT] Auto-seeding complete.")
    except Exception as e:
        print(f"[CLOUD-INIT] Database check note: {e}")
    finally:
        db.close()
    yield


app = FastAPI(
    title=settings.PROJECT_NAME,
    description=(
        "Hybrid Neuro-Symbolic Decision Support System for Nigerian University Admission Guidance. "
        "Evaluates candidate academic profiles against verified policy rules, produces auditable "
        "trace explanations, and generates alternative recommendations."
    ),
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url=f"{settings.API_V1_STR}/docs",
    redoc_url=f"{settings.API_V1_STR}/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_origin_regex=settings.CORS_ORIGIN_REGEX,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.API_V1_STR)


@app.get("/")
def root():
    return {
        "system": "Hybrid Admission DSS",
        "documentation": f"{settings.API_V1_STR}/docs",
        "health": f"{settings.API_V1_STR}/health",
    }
