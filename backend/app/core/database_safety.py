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


def find_free_port() -> int:
    """Finds an unused, available TCP port on localhost for isolated test server binding."""
    import socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        s.listen(1)
        port = s.getsockname()[1]
    return port


def verify_test_runner_isolation(api_base_url: str, expected_instance_id: str) -> None:
    """
    Verifies that an automated test runner connects strictly to its own dedicated
    test backend instance by querying /health and validating instance ID and testing mode.
    Raises RuntimeError if instance mismatch, production environment, or unverified instance detected.
    """
    import urllib.request
    import json

    health_url = f"{api_base_url.rstrip('/')}/health"
    try:
        req = urllib.request.Request(health_url, headers={"User-Agent": "DSS-Isolation-Guard/1.0"})
        with urllib.request.urlopen(req, timeout=4.0) as resp:
            data = json.loads(resp.read().decode())
    except Exception as e:
        raise RuntimeError(
            f"TEST RUNNER ISOLATION FAILURE: Unable to contact test instance at {health_url}: {e}"
        )

    actual_inst_id = data.get("instance_id")
    if actual_inst_id != expected_instance_id:
        raise RuntimeError(
            f"TEST RUNNER ISOLATION BREACH: Test runner connected to wrong server instance! "
            f"Expected instance '{expected_instance_id}', but connected to '{actual_inst_id}'. "
            f"Possible port collision with operational or background daemon server."
        )

    if not data.get("testing_mode") and data.get("environment") != "test":
        raise RuntimeError(
            f"TEST RUNNER ISOLATION BREACH: Connected instance is not running in test mode! "
            f"Environment reported: '{data.get('environment')}'. Aborting immediately."
        )
