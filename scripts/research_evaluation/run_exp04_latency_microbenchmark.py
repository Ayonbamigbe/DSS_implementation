#!/usr/bin/env python3
"""
EXP-04 Latency Micro-Benchmark Runner (1,000 runs per component).

Evaluates the computational latency and execution scalability across three tiers:
1. Constraint Reasoning Engine (pure symbolic inference micro-benchmark).
2. Multi-Criteria Recommendation Processing (rank_recommendations).
3. Full HTTP Eligibility API Endpoint (client-server round-trip via FastAPI).

Protocol:
- Controlled workload with 50 warm-up runs to prime Python VM and CPU caches.
- 1,000 measured iterations using high-resolution time.perf_counter_ns().
- Calculates Mean, Median (P50), P90, P95, P99, Min, Max, and Standard Deviation.
- Captures full hardware, OS, and software configuration.
- Saves raw timing arrays for 100% empirical reproducibility.

Outputs:
- data/experiments/exp04_latency/latency_summary_report.json
- data/experiments/exp04_latency/engine_latency_1000_runs.json
- data/experiments/exp04_latency/recommender_latency_1000_runs.json
- data/experiments/exp04_latency/http_api_latency_1000_runs.json
"""

import json
import math
import os
import platform
import sys
import time

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# Enforce test isolation before database imports
os.environ["TESTING"] = "1"
os.environ["ENVIRONMENT"] = "test"
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from sqlalchemy import create_engine  # noqa: E402
from sqlalchemy.orm import sessionmaker  # noqa: E402
from sqlalchemy.pool import StaticPool  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from backend.app.reasoning.types import (  # noqa: E402
    CandidateProfileInput,
    OLevelResultInput,
)
from backend.app.reasoning.engine import ConstraintReasoningEngine  # noqa: E402
from backend.app.reasoning.recommender import rank_recommendations  # noqa: E402
from backend.app.db.session import Base, get_db  # noqa: E402
from backend.app.main import app  # noqa: E402
import backend.app.db.session as db_session_module  # noqa: E402
import scripts.seed_db as seed_db_module  # noqa: E402

OUTPUT_DIR = os.path.join(BASE_DIR, "data/experiments/exp04_latency")
SUMMARY_PATH = os.path.join(OUTPUT_DIR, "latency_summary_report.json")
ENGINE_RAW_PATH = os.path.join(OUTPUT_DIR, "engine_latency_1000_runs.json")
REC_RAW_PATH = os.path.join(OUTPUT_DIR, "recommender_latency_1000_runs.json")
HTTP_RAW_PATH = os.path.join(OUTPUT_DIR, "http_api_latency_1000_runs.json")


def setup_isolated_test_client():
    """Builds an isolated in-memory test database and returns a TestClient."""
    test_engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(
        autocommit=False, autoflush=False, bind=test_engine
    )
    Base.metadata.create_all(bind=test_engine)

    db_session_module.engine = test_engine
    db_session_module.SessionLocal = TestingSessionLocal
    seed_db_module.engine = test_engine
    seed_db_module.SessionLocal = TestingSessionLocal
    seed_db_module.seed_database("data/seed/institutions_programmes_rules.json")

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    return TestClient(app)


def compute_distribution_statistics(latencies_ms):
    """Computes distribution statistics from an array of latencies in milliseconds."""
    n = len(latencies_ms)
    if n == 0:
        return {}

    sorted_vals = sorted(latencies_ms)
    mean_val = sum(sorted_vals) / n
    variance = sum((x - mean_val) ** 2 for x in sorted_vals) / n
    std_dev = math.sqrt(variance)

    def percentile(p):
        k = (n - 1) * (p / 100.0)
        f = math.floor(k)
        c = math.ceil(k)
        if f == c:
            return sorted_vals[int(k)]
        return sorted_vals[int(f)] * (c - k) + sorted_vals[int(c)] * (k - f)

    return {
        "sample_size": n,
        "mean_ms": round(mean_val, 4),
        "median_ms": round(percentile(50), 4),
        "p90_ms": round(percentile(90), 4),
        "p95_ms": round(percentile(95), 4),
        "p99_ms": round(percentile(99), 4),
        "min_ms": round(sorted_vals[0], 4),
        "max_ms": round(sorted_vals[-1], 4),
        "std_dev_ms": round(std_dev, 4),
    }


def run_latency_benchmarks():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    N_RUNS = 1000
    N_WARMUP = 50

    print("=" * 65)
    print("EXP-04: COMPUTATIONAL LATENCY & SCALABILITY MICRO-BENCHMARK")
    print(f"Iterations: {N_RUNS} runs per benchmark (Warm-up: {N_WARMUP} runs)")
    print("=" * 65)

    # Standard candidate test profile
    candidate = CandidateProfileInput(
        utme_score=265,
        utme_subjects=["English Language", "Mathematics", "Physics", "Chemistry"],
        olevel_results=[
            OLevelResultInput(subject="English Language", grade="B2", sitting_number=1),
            OLevelResultInput(subject="Mathematics", grade="A1", sitting_number=1),
            OLevelResultInput(subject="Physics", grade="B2", sitting_number=1),
            OLevelResultInput(subject="Chemistry", grade="B3", sitting_number=1),
            OLevelResultInput(subject="Biology", grade="B3", sitting_number=1),
        ],
        sittings_count=1,
        state_of_origin="Lagos",
        preferred_institution_type="Federal",
    )

    test_rules = [
        {
            "id": 1,
            "rule_code": "RULE_BENCHMARK_SCORE",
            "rule_type": "UTME_SCORE",
            "description": "Cut-off score 200",
            "source_citation": "JAMB IBASS 2025",
            "verification_status": "VERIFIED",
            "condition": {"min_score": 200},
        },
        {
            "id": 2,
            "rule_code": "RULE_BENCHMARK_UTME_SUB",
            "rule_type": "UTME_SUBJECTS",
            "description": "UTME subjects",
            "source_citation": "JAMB IBASS 2025",
            "verification_status": "VERIFIED",
            "condition": {
                "compulsory": ["English Language", "Mathematics", "Physics", "Chemistry"],
                "electives": [],
                "min_electives": 0,
            },
        },
        {
            "id": 3,
            "rule_code": "RULE_BENCHMARK_OLEVEL",
            "rule_type": "OLEVEL_COMPULSORY",
            "description": "5 credits",
            "source_citation": "Brochure 2025",
            "verification_status": "VERIFIED",
            "condition": {
                "compulsory_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
                "min_total_credits": 5,
                "max_sittings": 2,
            },
        },
        {
            "id": 4,
            "rule_code": "RULE_BENCHMARK_SITTINGS",
            "rule_type": "OLEVEL_SITTINGS",
            "description": "Max 2 sittings",
            "source_citation": "Brochure 2025",
            "verification_status": "VERIFIED",
            "condition": {"max_sittings": 2},
        },
    ]

    # -------------------------------------------------------------
    # 1. Constraint Reasoning Engine Pure Latency Benchmark
    # -------------------------------------------------------------
    print("\n[TIER 1] Benchmarking Constraint Reasoning Engine (pure symbolic inference)...")
    for _ in range(N_WARMUP):
        ConstraintReasoningEngine.evaluate(
            candidate=candidate,
            programme_id=1,
            programme_name="Computer Science",
            faculty_name="Faculty of Science",
            institution_name="University of Lagos",
            admission_cycle="2025/2026",
            rules_data=test_rules,
        )

    engine_timings = []
    engine_errors = 0
    for _ in range(N_RUNS):
        t0 = time.perf_counter_ns()
        try:
            ConstraintReasoningEngine.evaluate(
                candidate=candidate,
                programme_id=1,
                programme_name="Computer Science",
                faculty_name="Faculty of Science",
                institution_name="University of Lagos",
                admission_cycle="2025/2026",
                rules_data=test_rules,
            )
            t_diff_ms = (time.perf_counter_ns() - t0) / 1_000_000.0
            engine_timings.append(t_diff_ms)
        except Exception:
            engine_errors += 1

    engine_stats = compute_distribution_statistics(engine_timings)
    engine_stats["error_rate_pct"] = (engine_errors / N_RUNS) * 100.0
    print(f"  Mean: {engine_stats['mean_ms']} ms | Median: {engine_stats['median_ms']} ms")
    print(f"  P95: {engine_stats['p95_ms']} ms | P99: {engine_stats['p99_ms']} ms | Max: {engine_stats['max_ms']} ms")

    # -------------------------------------------------------------
    # 2. Multi-Criteria Recommender Latency Benchmark
    # -------------------------------------------------------------
    print("\n[TIER 2] Benchmarking Multi-Criteria Recommender (rank_recommendations)...")
    eligible_pool = [
        {
            "id": i,
            "name": f"Programme {i}",
            "faculty_name": "Faculty of Science" if i % 2 == 0 else "Faculty of Engineering",
            "institution_id": 1 if i % 3 == 0 else 2,
            "institution_name": "University of Lagos",
            "institution_code": "UNILAG",
            "institution_type": "Federal",
            "min_score": 180 + (i % 30),
            "satisfied_summary": ["Passed UTME", "Passed O-Level"],
        }
        for i in range(1, 21)  # 20 candidate courses
    ]

    for _ in range(N_WARMUP):
        rank_recommendations(
            candidate=candidate,
            target_programme_id=999,
            target_faculty="Faculty of Science",
            eligible_programmes=eligible_pool,
            target_institution_id=1,
            preferred_institution_type="Federal",
        )

    rec_timings = []
    rec_errors = 0
    for _ in range(N_RUNS):
        t0 = time.perf_counter_ns()
        try:
            rank_recommendations(
                candidate=candidate,
                target_programme_id=999,
                target_faculty="Faculty of Science",
                eligible_programmes=eligible_pool,
                target_institution_id=1,
                preferred_institution_type="Federal",
            )
            t_diff_ms = (time.perf_counter_ns() - t0) / 1_000_000.0
            rec_timings.append(t_diff_ms)
        except Exception:
            rec_errors += 1

    rec_stats = compute_distribution_statistics(rec_timings)
    rec_stats["error_rate_pct"] = (rec_errors / N_RUNS) * 100.0
    print(f"  Mean: {rec_stats['mean_ms']} ms | Median: {rec_stats['median_ms']} ms")
    print(f"  P95: {rec_stats['p95_ms']} ms | P99: {rec_stats['p99_ms']} ms | Max: {rec_stats['max_ms']} ms")

    # -------------------------------------------------------------
    # 3. Full HTTP Eligibility API Latency Benchmark (FastAPI TestClient)
    # -------------------------------------------------------------
    print("\n[TIER 3] Benchmarking Full HTTP API Endpoint (POST /api/v1/evaluate)...")
    client = setup_isolated_test_client()

    http_payload = {
        "programme_id": 1,
        "utme_score": 265,
        "utme_subjects": ["English Language", "Biology", "Chemistry", "Physics"],
        "sittings_count": 1,
        "olevel_results": [
            {"subject": "English Language", "grade": "B2", "sitting_number": 1},
            {"subject": "Mathematics", "grade": "A1", "sitting_number": 1},
            {"subject": "Biology", "grade": "A1", "sitting_number": 1},
            {"subject": "Chemistry", "grade": "B3", "sitting_number": 1},
            {"subject": "Physics", "grade": "B2", "sitting_number": 1},
        ],
    }

    for _ in range(N_WARMUP):
        client.post("/api/v1/evaluate", json=http_payload)

    http_timings = []
    http_errors = 0
    for _ in range(N_RUNS):
        t0 = time.perf_counter_ns()
        try:
            resp = client.post("/api/v1/evaluate", json=http_payload)
            t_diff_ms = (time.perf_counter_ns() - t0) / 1_000_000.0
            if resp.status_code == 200:
                http_timings.append(t_diff_ms)
            else:
                http_errors += 1
        except Exception:
            http_errors += 1

    http_stats = compute_distribution_statistics(http_timings)
    http_stats["error_rate_pct"] = (http_errors / N_RUNS) * 100.0
    print(f"  Mean: {http_stats['mean_ms']} ms | Median: {http_stats['median_ms']} ms")
    print(f"  P95: {http_stats['p95_ms']} ms | P99: {http_stats['p99_ms']} ms | Max: {http_stats['max_ms']} ms")

    # -------------------------------------------------------------
    # Save All Raw and Aggregated Data
    # -------------------------------------------------------------
    system_meta = {
        "os": platform.system(),
        "os_release": platform.release(),
        "os_version": platform.version(),
        "architecture": platform.machine(),
        "processor": platform.processor(),
        "python_version": platform.python_version(),
        "cpu_count": os.cpu_count(),
    }

    summary_report = {
        "experiment_id": "EXP04_COMPUTATIONAL_LATENCY_EVALUATION",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "protocol": {
            "repetitions_per_benchmark": N_RUNS,
            "warmup_runs": N_WARMUP,
            "timer": "time.perf_counter_ns",
            "database": "sqlite:///:memory: (isolated test pool)",
        },
        "system_configuration": system_meta,
        "results": {
            "tier1_constraint_engine": engine_stats,
            "tier2_multi_criteria_recommender": rec_stats,
            "tier3_full_http_endpoint": http_stats,
        },
    }

    with open(SUMMARY_PATH, "w", encoding="utf-8") as f:
        json.dump(summary_report, f, indent=2)

    with open(ENGINE_RAW_PATH, "w", encoding="utf-8") as f:
        json.dump({"benchmark": "tier1_constraint_engine", "raw_timings_ms": engine_timings}, f)

    with open(REC_RAW_PATH, "w", encoding="utf-8") as f:
        json.dump({"benchmark": "tier2_recommender", "raw_timings_ms": rec_timings}, f)

    with open(HTTP_RAW_PATH, "w", encoding="utf-8") as f:
        json.dump({"benchmark": "tier3_http_endpoint", "raw_timings_ms": http_timings}, f)

    print("\n" + "=" * 65)
    print("EXP-04 BENCHMARK COMPLETED SUCCESSFULLY")
    print(f"Summary Report: {SUMMARY_PATH}")
    print(f"Raw Timings: {OUTPUT_DIR}/")
    print("=" * 65)


if __name__ == "__main__":
    run_latency_benchmarks()
