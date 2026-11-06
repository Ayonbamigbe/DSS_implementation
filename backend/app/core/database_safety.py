"""
Database safety and test isolation fail-safe module.
Prevents automated tests and scripts from accidentally modifying operational or production databases.
"""

import os
import sys
import uuid
import shutil
from typing import Tuple


def is_test_environment() -> bool:
    """Detects whether code is executing within an automated test or evaluation context."""
    return (
        os.environ.get("TESTING") == "1"
        or os.environ.get("ENVIRONMENT", "").lower() in ("test", "testing")
        or "pytest" in sys.modules
    )


def verify_database_safety(db_url: str) -> None:
    """
    Fail-safe check that halts execution if automated tests are configured
    to connect to an operational or production database.
    """
    if not is_test_environment():
        return

    url_lower = db_url.lower()

    # Block operational local SQLite database
    if "admission_dss.db" in url_lower:
        raise RuntimeError(
            f"CRITICAL TEST ISOLATION FAIL-SAFE: Automated test suite attempted to connect to the "
            f"operational database ('{db_url}')! Tests must run strictly against an isolated "
            f"in-memory or temporary test database to prevent data corruption."
        )

    # Block production PostgreSQL identifiers
    production_indicators = (
        "aivencloud",
        "onrender.com",
        "render.com",
        "neon.tech",
        "amazonaws.com",
        "supabase",
        "prod",
        "production",
    )
    if any(ind in url_lower for ind in production_indicators):
        raise RuntimeError(
            f"CRITICAL TEST ISOLATION FAIL-SAFE: Automated test suite attempted to connect to a "
            f"production cloud database ('{db_url}')! Tests must never run against production infrastructure."
        )


def create_isolated_test_database(seed_baseline: bool = True) -> Tuple[str, str]:
    """
    Creates an isolated temporary SQLite database for test suites.
    Returns:
        (db_file_path, db_connection_url)
    """
    temp_id = uuid.uuid4().hex[:8]
    temp_path = f"/tmp/test_admission_dss_{temp_id}.db"
    temp_url = f"sqlite:///{temp_path}"

    # If operational DB exists and baseline seed requested, copy baseline catalog
    if seed_baseline and os.path.exists("admission_dss.db"):
        shutil.copyfile("admission_dss.db", temp_path)
    else:
        # Create empty file
        open(temp_path, "w").close()

    return temp_path, temp_url


def cleanup_isolated_test_database(db_file_path: str) -> None:
    """Safely removes an isolated temporary test database."""
    if db_file_path and os.path.exists(db_file_path) and "/tmp/test_" in db_file_path:
        try:
            os.remove(db_file_path)
        except OSError:
            pass
