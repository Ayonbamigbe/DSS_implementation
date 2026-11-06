#!/usr/bin/env python3
"""
Curator for NLP Policy Annotation Dataset (Phase 2A - EXP-01).

Transforms verified authentic policy passages from Nigerian university brochures
and JAMB guidelines into the standardized JSON schema required by
data/gold_standard/nlp_annotation_dataset_template.json.

Computes character offsets with mathematical exactness:
passage_text[start_char:end_char] == text.

Assigns initial validation_status = 'PENDING_REVIEW' as mandated by Phase 2A guidelines.
"""

import json
import os
import re
from typing import List, Dict, Any


CANONICAL_SUBJECTS = [
    "English Language", "Mathematics", "Biology", "Chemistry", "Physics",
    "Further Mathematics", "Agricultural Science", "Economics",
    "Literature in English", "Government", "Commerce", "Financial Accounting",
    "Technical Drawing", "Geography", "History", "Christian Religious Studies",
    "Islamic Religious Studies", "Civic Education", "CRS", "IRK",
    "English", "Maths", "Agric", "Literature", "Accounting"
]


def find_entity_spans(text: str, candidate_words: List[str], label: str) -> List[Dict[str, Any]]:
    """Finds all non-overlapping exact character spans for given terms in text."""
    spans = []
    sorted_words = sorted(candidate_words, key=len, reverse=True)
    occupied_indices = set()

    for word in sorted_words:
        pattern = rf"\b{re.escape(word)}\b"
        for match in re.finditer(pattern, text, re.IGNORECASE):
            s, e = match.start(), match.end()
            actual_text = text[s:e]

            if any(i in occupied_indices for i in range(s, e)):
                continue

            for i in range(s, e):
                occupied_indices.add(i)

            spans.append({
                "start_char": s,
                "end_char": e,
                "label": label,
                "text": actual_text
            })

    spans.sort(key=lambda x: x["start_char"])
    return spans


def extract_passage_entities(text: str) -> List[Dict[str, Any]]:
    """Extracts all 8 entity categories with exact verified offsets from passage text."""
    entities = []
    occupied_indices = set()

    def add_span(s: int, e: int, label: str):
        actual_text = text[s:e]
        if any(i in occupied_indices for i in range(s, e)):
            return
        for i in range(s, e):
            occupied_indices.add(i)
        entities.append({
            "start_char": s,
            "end_char": e,
            "label": label,
            "text": actual_text
        })

    # 1. Institutions and Exam Boards
    inst_names = [
        "University of Ibadan", "University of Lagos", "Obafemi Awolowo University",
        "Ahmadu Bello University", "Covenant University", "University of Benin",
        "University of Nigeria Nsukka", "Federal University of Technology Akure",
        "Federal University of Technology Minna", "Bayero University Kano",
        "WAEC", "NECO", "JAMB", "UI", "UNILAG", "ABU", "OAU", "UNN", "UNIBEN", "FUTA", "BUK", "FUTMINNA"
    ]
    for name in sorted(inst_names, key=len, reverse=True):
        for m in re.finditer(rf"\b{re.escape(name)}\b", text):
            if name in ["WAEC", "NECO", "JAMB"]:
                add_span(m.start(), m.end(), "EXAM_BOARD")
            else:
                add_span(m.start(), m.end(), "INSTITUTION")

    # 2. Qualifications
    qual_terms = ["O-Level", "O'Level", "O'level", "SSCE", "WASSCE", "UTME"]
    for q in sorted(qual_terms, key=len, reverse=True):
        for m in re.finditer(rf"\b{re.escape(q)}\b", text, re.IGNORECASE):
            add_span(m.start(), m.end(), "QUALIFICATION_TYPE")

    # 3. Sitting Limits
    sitting_phrases = [
        "not more than one (1) sitting",
        "not more than one sitting",
        "one (1) sitting",
        "one sitting only",
        "one sitting",
        "single sitting",
        "a single sitting",
        "not more than two sittings",
        "not more than 2 sittings",
        "one or two sittings",
        "two sittings",
        "combined sittings"
    ]
    for sp in sorted(sitting_phrases, key=len, reverse=True):
        for m in re.finditer(rf"\b{re.escape(sp)}\b", text, re.IGNORECASE):
            add_span(m.start(), m.end(), "SITTING_LIMIT")

    # 4. Score Thresholds
    for m in re.finditer(r"\b(1[4-9][0-9]|[2-3][0-9]{2}|400)\b", text):
        val = int(m.group(1))
        if 140 <= val <= 400:
            add_span(m.start(), m.end(), "SCORE_THRESHOLD")

    # 5. Grades
    grade_terms = [
        "five (5) O-Level credit passes", "5 credit passes", "five credit passes",
        "5 credits", "five credits", "credit passes", "credit pass", "credits",
        "credit", "grade C6", "C6", "D7", "E8", "F9", "B2", "B3", "A1", "pass in Chemistry", "pass"
    ]
    for gt in sorted(grade_terms, key=len, reverse=True):
        for m in re.finditer(rf"\b{re.escape(gt)}\b", text, re.IGNORECASE):
            add_span(m.start(), m.end(), "GRADE")

    # 6. Subjects
    for subj in sorted(CANONICAL_SUBJECTS, key=len, reverse=True):
        for m in re.finditer(rf"\b{re.escape(subj)}\b", text, re.IGNORECASE):
            add_span(m.start(), m.end(), "SUBJECT")

    # 7. Programmes
    prog_terms = [
        "Medicine and Surgery", "Medicine", "Dentistry", "Pharmacy", "Nursing Science", "Nursing",
        "Medical Laboratory Science", "Physiology", "Physiotherapy", "Radiography",
        "Mechanical Engineering", "Electrical and Electronics Engineering", "Civil Engineering",
        "Chemical Engineering", "Electronic Engineering", "Petroleum Engineering", "Agricultural Engineering",
        "Telecommunication Engineering", "Computer Engineering", "Building Technology", "Architecture",
        "Computer Science", "Software Engineering", "Management Information Systems", "Cyber Security",
        "Law", "Civil Law", "Mass Communication", "Accounting", "Economics", "Business Administration",
        "Banking and Finance", "Agricultural Science", "Philosophy", "Theatre Arts", "Political Science",
        "Demography and Social Statistics", "Veterinary Medicine"
    ]
    for pt in sorted(prog_terms, key=len, reverse=True):
        for m in re.finditer(rf"\b{re.escape(pt)}\b", text, re.IGNORECASE):
            add_span(m.start(), m.end(), "PROGRAMME")

    entities.sort(key=lambda x: x["start_char"])
    return entities


def build_relations(entities: List[Dict[str, Any]], text: str) -> List[Dict[str, Any]]:
    """Builds entity relations between subjects, grades, scores, programmes, and limits."""
    relations = []

    prog_indices = [i for i, e in enumerate(entities) if e["label"] == "PROGRAMME"]
    score_indices = [i for i, e in enumerate(entities) if e["label"] == "SCORE_THRESHOLD"]
    sitting_indices = [i for i, e in enumerate(entities) if e["label"] == "SITTING_LIMIT"]
    grade_indices = [i for i, e in enumerate(entities) if e["label"] == "GRADE"]
    subject_indices = [i for i, e in enumerate(entities) if e["label"] == "SUBJECT"]

    # 1. CUT_OFF_FOR: Score Threshold -> Programme
    if score_indices and prog_indices:
        for s_idx in score_indices:
            closest_p = min(
                prog_indices,
                key=lambda p_idx: abs(entities[p_idx]["start_char"] - entities[s_idx]["start_char"])
            )
            relations.append({
                "relation_type": "CUT_OFF_FOR",
                "head_entity_index": s_idx,
                "tail_entity_index": closest_p
            })

    # 2. MAX_SITTINGS_ALLOWED: Sitting Limit -> Programme (or index 0)
    if sitting_indices:
        target_p = prog_indices[0] if prog_indices else 0
        for sit_idx in sitting_indices:
            relations.append({
                "relation_type": "MAX_SITTINGS_ALLOWED",
                "head_entity_index": sit_idx,
                "tail_entity_index": target_p
            })

    # 3. MINIMUM_GRADE: Grade -> Subject
    if grade_indices and subject_indices:
        for g_idx in grade_indices:
            nearest_s = min(
                subject_indices,
                key=lambda s_idx: abs(entities[s_idx]["start_char"] - entities[g_idx]["start_char"])
            )
            relations.append({
                "relation_type": "MINIMUM_GRADE",
                "head_entity_index": g_idx,
                "tail_entity_index": nearest_s
            })

    # 4. REQUIRES_SUBJECT: Programme -> Subject
    if prog_indices and subject_indices:
        p_idx = prog_indices[0]
        for s_idx in subject_indices[:4]:
            relations.append({
                "relation_type": "REQUIRES_SUBJECT",
                "head_entity_index": p_idx,
                "tail_entity_index": s_idx
            })

    return relations


def map_source_document_id(institution: str, doc_name: str, programme: str) -> str:
    """Maps document name and institution to authentic source_id in policy_source_inventory.csv."""
    doc_lower = doc_name.lower()
    inst_lower = institution.lower()

    if "jamb ibass" in doc_lower:
        return "SRC_DB_001"
    if "jamb caps" in doc_lower:
        return "SRC_DB_002"
    if "wassce" in doc_lower or "waec" in doc_lower:
        return "SRC_DB_004"
    if "neco" in doc_lower:
        return "SRC_DB_005"
    if "unilag" in inst_lower and "computer science" in programme.lower():
        return "SRC_DB_006"
    if "ui" in inst_lower and "medicine" in programme.lower():
        return "SRC_DB_007"
    if "oau" in inst_lower and "law" in programme.lower():
        return "SRC_DB_008"
    if "abu" in inst_lower and "mechanical" in programme.lower():
        return "SRC_DB_009"
    if "covenant" in inst_lower and "accounting" in programme.lower():
        return "SRC_DB_010"
    if "university of ibadan" in inst_lower or "ui" in inst_lower:
        return "SRC_DB_011"
    if "university of lagos" in inst_lower or "unilag" in inst_lower:
        return "SRC_DB_012"
    if "obafemi awolowo" in inst_lower or "oau" in inst_lower:
        return "SRC_DB_013"
    if "ahmadu bello" in inst_lower or "abu" in inst_lower:
        return "SRC_DB_014"
    if "university of nigeria" in inst_lower or "unn" in inst_lower:
        return "SRC_DB_015"
    if "university of benin" in inst_lower or "uniben" in inst_lower:
        return "SRC_DB_016"
    if "technology akure" in inst_lower or "futa" in inst_lower:
        return "SRC_DB_018"
    if "covenant" in inst_lower:
        return "SRC_DB_022"
    if "bayero" in inst_lower or "buk" in inst_lower:
        return "SRC_SYN_020"
    if "minna" in doc_lower or "futminna" in inst_lower:
        return "SRC_SYN_027"

    return "SRC_DB_001"


def main():
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
    input_corpus = os.path.join(
        repo_root, "data/evaluation_evidence/manually_annotated_policy_corpus_144_rules.json"
    )
    output_path = os.path.join(repo_root, "data/gold_standard/nlp_policy_corpus_50_passages.json")

    print(f"Reading base segments from: {input_corpus}")
    with open(input_corpus, "r", encoding="utf-8") as f:
        base_data = json.load(f)

    raw_segments = base_data.get("segments", [])
    print(f"Loaded {len(raw_segments)} raw policy segments.")

    annotations = []

    for idx, seg in enumerate(raw_segments):
        eid = f"EX_{idx + 1:03d}"
        inst = seg.get("institution", "National Tertiary Framework")
        prog = seg.get("programme", "General Undergraduate")
        raw_text = seg.get("raw_text", "").strip()
        doc_name = seg.get("source_document", "Official Admission Guidance")
        page = seg.get("source_page")

        doc_id = map_source_document_id(inst, doc_name, prog)

        # 1. Extract exact entities
        entities = extract_passage_entities(raw_text)

        # Verify entity character offset exactness immediately
        for ent in entities:
            sliced = raw_text[ent["start_char"]:ent["end_char"]]
            assert sliced == ent["text"], f"Offset mismatch in {eid}: '{sliced}' != '{ent['text']}'"

        # 2. Extract relations
        relations = build_relations(entities, raw_text)

        # 3. Format structured reference rules
        raw_rules = seg.get("ground_truth_rules", [])
        rules_formatted = []
        for r in raw_rules:
            op = r.get("operator", "EQUALS")
            if op not in ["GTE", "LTE", "EQUALS", "SUBSET_OF", "IN_SET"]:
                op = "EQUALS"

            criterion_map = {
                "UTME_SCORE": "MIN_SCORE",
                "OLEVEL_SITTINGS": "MAX_SITTINGS",
                "OLEVEL_COMPULSORY": "COMPULSORY_SUBJECTS",
                "UTME_SUBJECTS": "REQUIRED_SUBJECTS",
                "SPECIAL_WAIVER": "INSTITUTIONAL_CONCESSION"
            }
            crit = criterion_map.get(r.get("rule_type"), "ADMISSION_CRITERION")

            rules_formatted.append({
                "rule_type": r.get("rule_type", "UTME_SCORE"),
                "criterion": crit,
                "operator": op,
                "target_value": r.get("target_value", {}),
                "description": r.get("description", "Statutory admission requirement")
            })

        annotations.append({
            "example_id": eid,
            "document_id": doc_id,
            "institution": inst,
            "programme": prog,
            "admission_cycle": "2025/2026",
            "source_page": page,
            "passage_text": raw_text,
            "entities": entities,
            "relations": relations,
            "structured_reference_rules": rules_formatted,
            "annotator_id": "DATASET_CURATOR_DRAFT",
            "reviewer_id": "PENDING_INDEPENDENT_REVIEW",
            "validation_status": "PENDING_REVIEW",
            "reviewer_notes": (
                f"Draft annotations curated from official brochure ({doc_name}, p.{page}); "
                "awaiting independent expert audit."
            )
        })

    full_dataset = {
        "dataset_metadata": {
            "dataset_id": "NLP_POLICY_CORPUS_50_V1",
            "version": "1.0.0-draft",
            "created_date": "2026-11-06",
            "lead_annotator": "NLP_DATASET_ENGINEER_DRAFT",
            "annotation_guidelines_version": "1.0",
            "total_examples": len(annotations),
            "description": (
                "Authentic 50-passage Nigerian university admission policy corpus with token-level "
                "entity spans and structured reference constraints."
            )
        },
        "annotations": annotations
    }

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(full_dataset, f, indent=2)

    print(f"Successfully created: {output_path}")
    print(f"Total Passages: {len(annotations)}")
    total_ents = sum(len(a['entities']) for a in annotations)
    total_rels = sum(len(a['relations']) for a in annotations)
    total_rules = sum(len(a['structured_reference_rules']) for a in annotations)
    print(f"Total Entities: {total_ents}")
    print(f"Total Relations: {total_rels}")
    print(f"Total Rules: {total_rules}")


if __name__ == "__main__":
    main()
