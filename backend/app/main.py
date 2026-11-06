from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from backend.app.core.config import settings
from backend.app.api.v1.router import api_router
from backend.app.db.session import engine, Base

# Ensure tables exist
Base.metadata.create_all(bind=engine)


def ensure_schema_migrations():
    """Runs non-destructive, idempotent column additions for PostgreSQL & SQLite."""
    try:
        from sqlalchemy import inspect, text
        inspector = inspect(engine)
        if "admission_rules" in inspector.get_table_names():
            columns = [col["name"] for col in inspector.get_columns("admission_rules")]
            if "verification_status" not in columns:
                print("[MIGRATION] Adding missing column 'verification_status' to admission_rules...")
                with engine.connect() as conn:
                    conn.execute(
                        text(
                            "ALTER TABLE admission_rules "
                            "ADD COLUMN verification_status VARCHAR(50) DEFAULT 'PROVISIONAL'"
                        )
                    )
                    conn.commit()
                print("[MIGRATION] 'verification_status' column added successfully.")
    except Exception as e:
        print(f"[MIGRATION-NOTE] Schema migration check: {e}")


ensure_schema_migrations()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Ensures server binds port immediately, while ensuring data exists in background."""
    import asyncio

    def background_data_check():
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
            else:
                print(f"[CLOUD-INIT] Database active with {inst_count} verified universities.")
        except Exception as e:
            print(f"[CLOUD-INIT] Database check note: {e}")
        finally:
            db.close()

    # Yield immediately so Uvicorn opens the port in <200ms and Render passes port scanning
    try:
        loop = asyncio.get_running_loop()
        loop.run_in_executor(None, background_data_check)
    except Exception as e:
        print(f"[STARTUP] Non-blocking init note: {e}")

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


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    import traceback
    traceback.print_exc()
    origin = request.headers.get("origin") or "*"
    return JSONResponse(
        status_code=500,
        content={"detail": f"Internal Server Error: {str(exc)}"},
        headers={
            "Access-Control-Allow-Origin": origin,
            "Access-Control-Allow-Credentials": "true",
            "Access-Control-Allow-Methods": "*",
            "Access-Control-Allow-Headers": "*",
        },
    )

app.include_router(api_router, prefix=settings.API_V1_STR)


@app.get("/")
def root():
    return {
        "system": "Hybrid Admission DSS",
        "documentation": f"{settings.API_V1_STR}/docs",
        "health": f"{settings.API_V1_STR}/health",
    }
