import json
import os
from backend.app.db.session import engine, SessionLocal, Base
from backend.app.models import (
    Institution,
    Faculty,
    Programme,
    PolicyDocument,
    PolicyVersion,
    PolicyStatus,
    AdmissionRule,
    RuleCondition,
    RuleType,
    CriterionType,
    ComparisonOperator,
)


def seed_database(seed_file_path: str = "data/seed/institutions_programmes_rules.json"):
    print("Creating all database tables...")
    Base.metadata.create_all(bind=engine)

    if not os.path.exists(seed_file_path):
        raise FileNotFoundError(f"Seed file not found: {seed_file_path}")

    with open(seed_file_path, "r") as f:
        data = json.load(f)

    db = SessionLocal()
    try:
        # Check if already seeded
        if db.query(Institution).count() > 0:
            print("Database already contains institutions. Skipping re-seed.")
            return

        print("Seeding Policy Documents...")
        doc_map = {}
        for doc_data in data.get("policy_documents", []):
            doc = PolicyDocument(
                title=doc_data["title"],
                issuing_authority=doc_data["issuing_authority"],
                document_type=doc_data["document_type"],
                publication_year=doc_data["publication_year"],
                source_url=doc_data.get("source_url"),
            )
            db.add(doc)
            db.flush()
            doc_map[doc.title] = doc

        primary_doc = list(doc_map.values())[0] if doc_map else None

        print("Seeding Institutions...")
        inst_map = {}
        for inst_data in data.get("institutions", []):
            inst = Institution(
                name=inst_data["name"],
                code=inst_data["code"],
                institution_type=inst_data["institution_type"],
                state=inst_data["state"],
                geopolitical_zone=inst_data["geopolitical_zone"],
                website_url=inst_data.get("website_url"),
            )
            db.add(inst)
            db.flush()
            inst_map[inst.code] = inst

        print("Seeding Faculties, Programmes, and Admission Rules...")
        faculty_map = {}

        for item in data.get("catalog", []):
            inst_code = item["institution_code"]
            inst = inst_map.get(inst_code)
            if not inst:
                continue

            fac_key = (inst.id, item["faculty_name"])
            if fac_key not in faculty_map:
                fac = Faculty(
                    institution_id=inst.id,
                    name=item["faculty_name"],
                    code=item.get("faculty_code", "FAC"),
                )
                db.add(fac)
                db.flush()
                faculty_map[fac_key] = fac
            else:
                fac = faculty_map[fac_key]

            prog = Programme(
                faculty_id=fac.id,
                name=item["programme_name"],
                degree_awarded=item.get("degree", "B.Sc"),
                duration_years=item.get("duration", 4),
            )
            db.add(prog)
            db.flush()

            # Create PolicyVersion
            policy_version = PolicyVersion(
                programme_id=prog.id,
                document_id=primary_doc.id if primary_doc else 1,
                admission_cycle=item.get("admission_cycle", "2025/2026"),
                version_tag="v1.0",
                status=PolicyStatus.ACTIVE,
            )
            db.add(policy_version)
            db.flush()

            # Create AdmissionRules & Conditions
            for r_data in item.get("rules", []):
                rule = AdmissionRule(
                    policy_version_id=policy_version.id,
                    rule_type=RuleType(r_data["rule_type"]),
                    rule_code=r_data["rule_code"],
                    description=r_data["description"],
                    is_mandatory=True,
                    source_citation=r_data["source_citation"],
                    source_page=r_data.get("source_page"),
                )
                db.add(rule)
                db.flush()

                cond_data = r_data.get("condition", {})
                crit_map = {
                    "UTME_SCORE": CriterionType.MIN_SCORE,
                    "UTME_SUBJECTS": CriterionType.REQUIRED_SUBJECT_SET,
                    "OLEVEL_COMPULSORY": CriterionType.MIN_GRADE,
                    "OLEVEL_SITTINGS": CriterionType.MAX_SITTINGS,
                }
                op_map = {
                    "UTME_SCORE": ComparisonOperator.GTE,
                    "UTME_SUBJECTS": ComparisonOperator.SUBSET_OF,
                    "OLEVEL_COMPULSORY": ComparisonOperator.LTE,
                    "OLEVEL_SITTINGS": ComparisonOperator.LTE,
                }

                condition = RuleCondition(
                    rule_id=rule.id,
                    criterion=crit_map.get(r_data["rule_type"], CriterionType.MIN_SCORE),
                    operator=op_map.get(r_data["rule_type"], ComparisonOperator.GTE),
                    target_value=cond_data,
                )
                db.add(condition)

        db.commit()
        print("Database seeded successfully with verified policy rules!")
    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
        raise e
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
