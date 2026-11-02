import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient
from backend.app.db.session import Base, get_db
from backend.app.main import app
import backend.app.db.session as db_session_module
import scripts.seed_db as seed_db_module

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
