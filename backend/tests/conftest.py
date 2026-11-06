import os
import pytest

# Ensure all test executions enforce strict test isolation
os.environ["TESTING"] = "1"
os.environ["ENVIRONMENT"] = "test"
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from sqlalchemy import create_engine  # noqa: E402
from sqlalchemy.orm import sessionmaker  # noqa: E402
from sqlalchemy.pool import StaticPool  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from backend.app.db.session import Base, get_db  # noqa: E402
from backend.app.main import app  # noqa: E402
import backend.app.db.session as db_session_module  # noqa: E402
import scripts.seed_db as seed_db_module  # noqa: E402

TEST_DATABASE_URL = "sqlite:///:memory:"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


@pytest.fixture(scope="session")
def setup_database():
    Base.metadata.create_all(bind=test_engine)

    # Patch session & engine across modules
    db_session_module.engine = test_engine
    db_session_module.SessionLocal = TestingSessionLocal
    seed_db_module.engine = test_engine
    seed_db_module.SessionLocal = TestingSessionLocal

    seed_db_module.seed_database("data/seed/institutions_programmes_rules.json")

    # In test fixture: mark benchmark UNILAG CS rules as VERIFIED to support verified decision evaluation tests
    from backend.app.models.programme import Programme
    from backend.app.models.institution import Faculty, Institution
    db = TestingSessionLocal()
    unilag_cs = (
        db.query(Programme)
        .join(Faculty, Programme.faculty_id == Faculty.id)
        .join(Institution, Faculty.institution_id == Institution.id)
        .filter(Programme.name == "Computer Science", Institution.code == "UNILAG")
        .first()
    )
    if unilag_cs and unilag_cs.policy_versions:
        for pv in unilag_cs.policy_versions:
            for r in pv.rules:
                r.verification_status = "VERIFIED"
        db.commit()
    db.close()

    yield

    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture(scope="session")
def client(setup_database):
    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
