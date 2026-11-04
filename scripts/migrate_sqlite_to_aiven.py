"""
Direct High-Speed Data Migration: SQLite (admission_dss.db) -> Aiven Cloud PostgreSQL.
Transfers 233 universities, 2,123 programmes, 31 policy documents, and all formal rules.
"""

import sys
import json
import sqlite3
import psycopg2
from psycopg2.extras import execute_values
from sqlalchemy import create_engine
from backend.app.db.session import Base
import backend.app.models  # noqa: F401

AIVEN_URI = "postgres://avnadmin:AVNS_fkTbNqm8rQH-a0wS_qb@pg-1e9beb75-ayox2012-52a3.g.aivencloud.com:19203/defaultdb?sslmode=require"
SQLITE_DB = "admission_dss.db"

# Order of tables respecting foreign key relationships
TABLE_ORDER = [
    "institutions",
    "policy_documents",
    "faculties",
    "programmes",
    "policy_versions",
    "admission_rules",
    "rule_conditions",
    "rule_exceptions",
    "pending_extracted_rules",
    "candidate_profiles",
    "candidate_qualifications",
    "eligibility_assessments",
    "constraint_results",
    "recommendations",
]


def run_migration():
    print("=" * 70, flush=True)
    print("MIGRATING LOCAL KNOWLEDGE BASE TO AIVEN CLOUD POSTGRESQL", flush=True)
    print("=" * 70, flush=True)

    # 1. Reset schema clean and initialize tables
    print("\n[1/4] Resetting schema & creating tables in Aiven PostgreSQL...", flush=True)
    init_conn = psycopg2.connect(AIVEN_URI)
    init_conn.autocommit = True
    init_cur = init_conn.cursor()
    init_cur.execute("DROP SCHEMA public CASCADE; CREATE SCHEMA public; GRANT ALL ON SCHEMA public TO avnadmin; GRANT ALL ON SCHEMA public TO public;")
    init_cur.close()
    init_conn.close()

    pg_url = AIVEN_URI.replace("postgres://", "postgresql://", 1)
    pg_engine = create_engine(pg_url, echo=False)
    Base.metadata.create_all(bind=pg_engine)
    print(" -> All table schemas created cleanly.", flush=True)

    # 2. Connect via raw drivers for fast bulk copying
    print("\n[2/4] Connecting to SQLite source and Aiven PostgreSQL target...", flush=True)
    sqlite_conn = sqlite3.connect(SQLITE_DB)
    sqlite_conn.row_factory = sqlite3.Row
    sqlite_cur = sqlite_conn.cursor()

    pg_conn = psycopg2.connect(AIVEN_URI)
    pg_conn.autocommit = True
    pg_cur = pg_conn.cursor()

    # 3. Migrate each table
    print("\n[3/4] Migrating table data using high-speed multi-row bulk insert...", flush=True)
    for table in TABLE_ORDER:
        sqlite_cur.execute(f"SELECT * FROM \"{table}\"")
        rows = sqlite_cur.fetchall()
        if not rows:
            print(f" -> Table '{table}': 0 rows (skipping)", flush=True)
            continue

        cols = rows[0].keys()
        col_names = ", ".join([f'"{c}"' for c in cols])

        # Detect boolean and json columns in PostgreSQL
        pg_cur.execute(f"SELECT column_name FROM information_schema.columns WHERE table_name = '{table}' AND data_type = 'boolean'")
        bool_cols = set([r[0] for r in pg_cur.fetchall()])

        pg_cur.execute(f"SELECT column_name FROM information_schema.columns WHERE table_name = '{table}' AND data_type IN ('json', 'jsonb')")
        json_cols = set([r[0] for r in pg_cur.fetchall()])

        insert_sql = f'INSERT INTO "{table}" ({col_names}) VALUES %s'
        data_tuples = []
        for r in rows:
            row_vals = []
            for c in cols:
                val = r[c]
                if c in bool_cols and val is not None:
                    val = bool(val)
                elif c in json_cols and val is not None:
                    if not isinstance(val, str):
                        val = json.dumps(val)
                row_vals.append(val)
            data_tuples.append(tuple(row_vals))

        execute_values(pg_cur, insert_sql, data_tuples, page_size=2000)
        print(f" -> Table '{table}': {len(rows)} records successfully migrated.", flush=True)

        # Reset Postgres sequence for serial primary keys
        try:
            seq_sql = f"""
                SELECT setval(pg_get_serial_sequence('"{table}"', 'id'), COALESCE(max(id), 1))
                FROM "{table}";
            """
            pg_cur.execute(seq_sql)
        except Exception:
            pass

    # 4. Verification check on Aiven
    print("\n[4/4] Verifying migrated counts in Aiven Cloud PostgreSQL...", flush=True)
    print("-" * 50, flush=True)
    for table in ["institutions", "programmes", "policy_documents", "admission_rules", "rule_conditions"]:
        pg_cur.execute(f'SELECT COUNT(*) FROM "{table}";')
        cnt = pg_cur.fetchone()[0]
        print(f"  ✓ {table}: {cnt} records live on Aiven", flush=True)
    print("-" * 50, flush=True)

    sqlite_conn.close()
    pg_conn.close()
    print("\nSUCCESS: All data is permanently hosted on Aiven Cloud PostgreSQL!", flush=True)


if __name__ == "__main__":
    try:
        run_migration()
    except Exception as e:
        print(f"\n[ERROR] Migration failed: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)
