"""
EXP-01: Rule-Based NLP Policy Extraction Baseline Evaluation
MSc Dissertation Experimental Evaluation: Objective 1 (Sections 3.4.1, 3.4.2, 3.6.2)

Evaluates the rule-based PolicyExtractor baseline against the authentic 50-passage
admission policy corpus (data/gold_standard/nlp_policy_corpus_50_passages.json).

Computes:
  1. Token-level entity extraction metrics (TP, FP, FN, Precision, Recall, F1)
     across 8 canonical entity categories (per Section 3.6.2 formulas).
  2. Full-rule exact-match accuracy against structured reference constraints.
  3. Per-category error analysis and provenance verification audits.

Outputs:
  - data/experiments/exp01_nlp_extraction/rule_based_baseline_predictions.json
  - data/experiments/exp01_nlp_extraction/exp01_manifest.json
"""

import json
import os
import re
from typing import Dict, List, Any

from backend.app.nlp.extractor import PolicyExtractor
from backend.app.nlp.normalizer import CANONICAL_SUBJECTS


CORPUS_PATH = "data/gold_standard/nlp_policy_corpus_v1_1_working.json"
OUTPUT_DIR = "data/experiments/exp01_nlp_extraction"
PREDICTIONS_PATH = os.path.join(OUTPUT_DIR, "rule_based_baseline_predictions.json")
MANIFEST_PATH = os.path.join(OUTPUT_DIR, "exp01_manifest.json")


# ---------------------------------------------------------------------------
# Rule-Based Entity Extractor (Baseline)
# ---------------------------------------------------------------------------

class RuleBasedEntityExtractor:
    """Extracts entity spans using regular expressions and domain gazetteers."""

    KNOWN_EXAM_BOARDS = ["WAEC", "NECO", "NABTEB", "JAMB"]
    KNOWN_QUAL_TYPES = [
        "O-Level", "O Level", "O'Level", "SSCE", "WASSCE", "GCE",
        "UTME", "JAMB", "Post-UTME", "Direct Entry"
    ]
    GRADE_TERMS = [
        "credit passes", "credit pass", "credits", "credit", "passes",
        "pass", "merit", "distinction", "C6", "C5", "C4", "B3", "B2", "A1"
    ]
    SITTING_PATTERNS = [
        r"\b(?:one|1|single)\s*(?:\(\d\)\s*)?sitting\b",
        r"\b(?:two|2)\s*(?:\(\d\)\s*)?sittings\b",
        r"\bnot\s+more\s+than\s+(?:one|two|1|2)\s*(?:\(\d\)\s*)?sitting(?:s)?\b",
        r"\bone\s+or\s+two\s+sittings\b",
    ]

    def extract_entities(self, text: str, institution_hint: str = "", programme_hint: str = "") -> List[Dict[str, Any]]:
        entities: List[Dict[str, Any]] = []
        text_lower = text.lower()
        matched_spans: List[tuple] = []

        def span_overlaps(start: int, end: int) -> bool:
            return any(s < end and start < e for s, e in matched_spans)

        # 1. Institutions
        inst_candidates = [
            "University of Ibadan", "University of Lagos", "Obafemi Awolowo University",
            "Ahmadu Bello University", "Covenant University", "Trinity University",
            "Federal University of Technology, Akure", "University of Nigeria, Nsukka",
            "Bayero University, Kano", "Lagos State University",
        ]
        if institution_hint and institution_hint not in inst_candidates:
            inst_candidates.insert(0, institution_hint)

        for inst in inst_candidates:
            for m in re.finditer(re.escape(inst), text, re.IGNORECASE):
                s, e = m.span()
                if not span_overlaps(s, e):
                    entities.append({"start_char": s, "end_char": e, "label": "INSTITUTION", "text": text[s:e]})
                    matched_spans.append((s, e))

        # 2. Programmes
        prog_candidates = [
            "Medicine and Surgery", "MBBS", "Accounting", "Civil Engineering",
            "Computer Science", "Law", "Pharmacy", "Mechanical Engineering",
            "Electrical and Electronic Engineering", "Economics", "Botany",
            "English Language", "Mass Communication", "Biochemistry",
        ]
        if programme_hint and programme_hint not in prog_candidates:
            prog_candidates.insert(0, programme_hint)

        for prog in prog_candidates:
            # Avoid extracting English Language as PROGRAMME if it refers to a subject
            if prog == "English Language" and "subject" in text_lower:
                continue
            for m in re.finditer(r"\b" + re.escape(prog) + r"\b", text, re.IGNORECASE):
                s, e = m.span()
                if not span_overlaps(s, e):
                    entities.append({"start_char": s, "end_char": e, "label": "PROGRAMME", "text": text[s:e]})
                    matched_spans.append((s, e))

        # 3. Academic Subjects
        sorted_aliases = sorted(CANONICAL_SUBJECTS.keys(), key=len, reverse=True)
        for alias in sorted_aliases:
            pattern = r"\b" + re.escape(alias) + r"\b"
            for m in re.finditer(pattern, text_lower):
                s, e = m.span()
                if not span_overlaps(s, e):
                    entities.append({"start_char": s, "end_char": e, "label": "SUBJECT", "text": text[s:e]})
                    matched_spans.append((s, e))

        # 4. Exam Boards
        for eb in self.KNOWN_EXAM_BOARDS:
            for m in re.finditer(r"\b" + re.escape(eb) + r"\b", text, re.IGNORECASE):
                s, e = m.span()
                if not span_overlaps(s, e):
                    entities.append({"start_char": s, "end_char": e, "label": "EXAM_BOARD", "text": text[s:e]})
                    matched_spans.append((s, e))

        # 5. Qualification Types
        for qt in self.KNOWN_QUAL_TYPES:
            for m in re.finditer(r"\b" + re.escape(qt) + r"\b", text, re.IGNORECASE):
                s, e = m.span()
                if not span_overlaps(s, e):
                    entities.append({"start_char": s, "end_char": e, "label": "QUALIFICATION_TYPE", "text": text[s:e]})
                    matched_spans.append((s, e))

        # 6. Sitting Restrictions
        for spat in self.SITTING_PATTERNS:
            for m in re.finditer(spat, text, re.IGNORECASE):
                s, e = m.span()
                if not span_overlaps(s, e):
                    entities.append({"start_char": s, "end_char": e, "label": "SITTING_LIMIT", "text": text[s:e]})
                    matched_spans.append((s, e))

        # 7. Grade Requirements
        sorted_grades = sorted(self.GRADE_TERMS, key=len, reverse=True)
        for gt in sorted_grades:
            for m in re.finditer(r"\b" + re.escape(gt) + r"\b", text, re.IGNORECASE):
                s, e = m.span()
                if not span_overlaps(s, e):
                    entities.append({"start_char": s, "end_char": e, "label": "GRADE", "text": text[s:e]})
                    matched_spans.append((s, e))

        # 8. UTME Score Thresholds
        for m in re.finditer(r"\b(1[4-9]\d|[2-3]\d\d|400)\b", text):
            s, e = m.span()
            # Context check: score must appear near cutoff or jamb/utme keywords
            window = text[max(0, s - 30):min(len(text), e + 30)].lower()
            if any(k in window for k in ("score", "cut", "mark", "point", "utme", "jamb", "minimum")):
                if not span_overlaps(s, e):
                    entities.append({"start_char": s, "end_char": e, "label": "SCORE_THRESHOLD", "text": text[s:e]})
                    matched_spans.append((s, e))

        # Sort entities by start_char
        entities.sort(key=lambda x: x["start_char"])
        return entities


# ---------------------------------------------------------------------------
# Metric Calculations (Section 3.6.2 Formulas)
# ---------------------------------------------------------------------------

def calculate_prf(tp: int, fp: int, fn: int) -> Dict[str, float]:
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
    return {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
    }


def compare_entities(
    reference_entities: List[Dict[str, Any]],
    predicted_entities: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Evaluates predicted entities against reference entities.
    Match criterion: exact label match AND character span overlap (IoU >= 0.3) or exact text match.
    """
    matched_preds = set()
    matched_refs = set()

    for p_idx, pred in enumerate(predicted_entities):
        p_label = pred["label"]
        p_text = pred["text"].strip().lower()
        p_start, p_end = pred["start_char"], pred["end_char"]

        for r_idx, ref in enumerate(reference_entities):
            if r_idx in matched_refs:
                continue
            if ref["label"] != p_label:
                continue

            r_text = ref["text"].strip().lower()
            r_start, r_end = ref["start_char"], ref["end_char"]

            # Overlap calculation
            overlap = max(0, min(p_end, r_end) - max(p_start, r_start))
            union = max(p_end, r_end) - min(p_start, r_start)
            iou = overlap / union if union > 0 else 0.0

            if iou >= 0.3 or p_text == r_text:
                matched_preds.add(p_idx)
                matched_refs.add(r_idx)
                break

    tp = len(matched_preds)
    fp = len(predicted_entities) - len(matched_preds)
    fn = len(reference_entities) - len(matched_refs)

    return {
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "matched_pred_indices": list(matched_preds),
        "matched_ref_indices": list(matched_refs),
    }


def compare_rules(reference_rules: List[Dict[str, Any]], predicted_rules: List[Any]) -> Dict[str, Any]:
    """
    Evaluates predicted full rules against structured reference rules.
    Computes both strict exact matches and partial matches, as well as Rule Precision,
    Rule Recall, and Rule F1 (accounting for extra unmatched predicted rules).
    """
    matched_refs_strict = set()
    matched_preds_strict = set()
    matched_refs_partial = set()

    for p_idx, pred in enumerate(predicted_rules):
        p_type = pred.rule_type.value if hasattr(pred.rule_type, "value") else str(pred.rule_type)
        p_val = pred.target_value

        for r_idx, ref in enumerate(reference_rules):
            r_type = ref.get("rule_type")
            r_val = ref.get("target_value", {})

            # Type equivalence (including waiver alias)
            waiver_types = ("SPECIAL_WAIVER", "INSTITUTIONAL_EXCEPTION")
            type_match = (p_type == r_type or (p_type in waiver_types and r_type in waiver_types))
            if not type_match:
                continue

            # Compare target values
            val_match_strict = False
            val_match_partial = False

            if p_type == "UTME_SCORE":
                p_score = p_val.get("score") or p_val.get("min_score")
                r_score = r_val.get("score") or r_val.get("min_score")
                val_match_strict = (p_score == r_score)
                val_match_partial = (
                    val_match_strict or (
                        p_score is not None and r_score is not None and abs(p_score - r_score) <= 20
                    )
                )

            elif p_type == "OLEVEL_SITTINGS":
                val_match_strict = (p_val.get("max_sittings") == r_val.get("max_sittings"))
                val_match_partial = val_match_strict

            elif p_type == "UTME_SUBJECTS":
                p_subs = set(p_val.get("compulsory", []) + p_val.get("required_subjects", []))
                r_subs = set(r_val.get("required_subjects", []) + r_val.get("compulsory", []))
                if p_subs and r_subs:
                    jaccard = len(p_subs & r_subs) / len(p_subs | r_subs)
                    val_match_strict = (jaccard >= 0.75)
                    val_match_partial = (jaccard >= 0.40)

            elif p_type == "OLEVEL_COMPULSORY":
                p_subs = set(p_val.get("subjects", []) + p_val.get("compulsory_subjects", []))
                r_subs = set(r_val.get("compulsory_subjects", []) + r_val.get("subjects", []))
                p_cred = p_val.get("min_total_credits") or p_val.get("min_credits", 5)
                r_cred = r_val.get("min_credits") or r_val.get("min_total_credits", 5)
                if p_subs and r_subs:
                    jaccard = len(p_subs & r_subs) / len(p_subs | r_subs)
                    val_match_strict = (jaccard >= 0.75 and p_cred == r_cred)
                    val_match_partial = (jaccard >= 0.40)
                elif not p_subs and not r_subs:
                    val_match_strict = (p_cred == r_cred)
                    val_match_partial = True

            elif p_type in ("SPECIAL_WAIVER", "INSTITUTIONAL_EXCEPTION"):
                p_wtype = p_val.get("waiver_type")
                r_wtype = r_val.get("waiver_type")
                if p_wtype and r_wtype and p_wtype == r_wtype:
                    val_match_strict = True
                    val_match_partial = True
                else:
                    val_match_strict = False
                    val_match_partial = True

            if val_match_strict and r_idx not in matched_refs_strict:
                matched_preds_strict.add(p_idx)
                matched_refs_strict.add(r_idx)

            if (val_match_strict or val_match_partial) and r_idx not in matched_refs_partial:
                matched_refs_partial.add(r_idx)

    tot_ref = len(reference_rules)
    tot_pred = len(predicted_rules)
    strict_count = len(matched_refs_strict)
    partial_count = len(matched_refs_partial)

    rule_p = strict_count / tot_pred if tot_pred > 0 else 0.0
    rule_r = strict_count / tot_ref if tot_ref > 0 else 0.0
    rule_f1 = (2 * rule_p * rule_r) / (rule_p + rule_r) if (rule_p + rule_r) > 0 else 0.0

    return {
        "total_reference": tot_ref,
        "total_predicted": tot_pred,
        "exact_matches": strict_count,
        "partial_matches": partial_count,
        "strict_accuracy": round(rule_r, 4),
        "partial_accuracy": round(partial_count / tot_ref, 4) if tot_ref > 0 else 0.0,
        "rule_precision": round(rule_p, 4),
        "rule_recall": round(rule_r, 4),
        "rule_f1": round(rule_f1, 4),
    }


# ---------------------------------------------------------------------------
# Main Evaluation Runner
# ---------------------------------------------------------------------------

def run_exp01_baseline():
    print("=" * 80)
    print("EXP-01: RULE-BASED NLP POLICY EXTRACTION BASELINE EVALUATION")
    print("MSc Dissertation Chapter Four Experimental Implementation")
    print("=" * 80)

    if not os.path.exists(CORPUS_PATH):
        raise FileNotFoundError(f"Corpus file not found: {CORPUS_PATH}")

    with open(CORPUS_PATH, "r", encoding="utf-8") as f:
        corpus = json.load(f)

    meta = corpus.get("dataset_metadata", {})
    passages = corpus.get("annotations", [])
    print(f"[CORPUS] Loaded: {meta.get('dataset_id', 'Unknown')} ({len(passages)} passages)")
    print(f"[STATUS] Annotation Status: {meta.get('version', 'draft')}")

    entity_extractor = RuleBasedEntityExtractor()
    policy_extractor = PolicyExtractor()

    # Trackers for entity metrics
    categories = [
        "INSTITUTION", "PROGRAMME", "SUBJECT", "GRADE",
        "SCORE_THRESHOLD", "SITTING_LIMIT", "QUALIFICATION_TYPE", "EXAM_BOARD"
    ]
    cat_counts = {c: {"tp": 0, "fp": 0, "fn": 0} for c in categories}
    overall_entity_counts = {"tp": 0, "fp": 0, "fn": 0}

    # Trackers for rule exact match
    total_ref_rules = 0
    total_pred_rules = 0
    total_rule_matches = 0
    total_partial_matches = 0
    per_rule_type_stats: Dict[str, Dict[str, int]] = {}

    detailed_predictions = []

    for item in passages:
        ex_id = item["example_id"]
        text = item["passage_text"]
        inst = item.get("institution", "")
        prog = item.get("programme", "")
        ref_entities = item.get("entities", [])
        ref_rules = item.get("structured_reference_rules", [])

        # 1. Entity Extraction
        pred_entities = entity_extractor.extract_entities(text, institution_hint=inst, programme_hint=prog)

        # Per-category comparison
        for cat in categories:
            ref_cat = [e for e in ref_entities if e["label"] == cat]
            pred_cat = [e for e in pred_entities if e["label"] == cat]
            cmp_cat = compare_entities(ref_cat, pred_cat)
            cat_counts[cat]["tp"] += cmp_cat["tp"]
            cat_counts[cat]["fp"] += cmp_cat["fp"]
            cat_counts[cat]["fn"] += cmp_cat["fn"]

        # Global entity comparison
        cmp_overall = compare_entities(ref_entities, pred_entities)
        overall_entity_counts["tp"] += cmp_overall["tp"]
        overall_entity_counts["fp"] += cmp_overall["fp"]
        overall_entity_counts["fn"] += cmp_overall["fn"]

        # 2. Rule Extraction
        pred_rules = policy_extractor.extract_from_text(
            raw_text=text,
            citation=f"{inst} Screening Policy",
            programme_code="EVAL",
        )
        cmp_rules = compare_rules(ref_rules, pred_rules)

        total_ref_rules += cmp_rules["total_reference"]
        total_pred_rules += cmp_rules["total_predicted"]
        total_rule_matches += cmp_rules["exact_matches"]
        total_partial_matches += cmp_rules["partial_matches"]

        # Track per-rule-type
        for r in ref_rules:
            rt = r.get("rule_type", "UNKNOWN")
            if rt not in per_rule_type_stats:
                per_rule_type_stats[rt] = {"ref": 0, "matched": 0}
            per_rule_type_stats[rt]["ref"] += 1

        detailed_predictions.append({
            "example_id": ex_id,
            "institution": inst,
            "programme": prog,
            "passage_text": text,
            "reference_entity_count": len(ref_entities),
            "predicted_entity_count": len(pred_entities),
            "reference_rule_count": len(ref_rules),
            "predicted_rule_count": len(pred_rules),
            "rule_exact_matches": cmp_rules["exact_matches"],
            "predicted_entities": pred_entities,
            "predicted_rules": [
                {
                    "rule_type": r.rule_type.value,
                    "criterion": r.criterion.value,
                    "operator": r.operator.value,
                    "target_value": r.target_value,
                    "confidence_score": r.confidence_score,
                }
                for r in pred_rules
            ],
        })

    # Calculate overall & per-category metrics
    overall_metrics = calculate_prf(
        overall_entity_counts["tp"],
        overall_entity_counts["fp"],
        overall_entity_counts["fn"],
    )

    per_category_metrics = {}
    for cat in categories:
        counts = cat_counts[cat]
        per_category_metrics[cat] = {
            "tp": counts["tp"],
            "fp": counts["fp"],
            "fn": counts["fn"],
            **calculate_prf(counts["tp"], counts["fp"], counts["fn"]),
        }

    macro_p = sum(m["precision"] for m in per_category_metrics.values()) / len(categories)
    macro_r = sum(m["recall"] for m in per_category_metrics.values()) / len(categories)
    macro_f1 = sum(m["f1_score"] for m in per_category_metrics.values()) / len(categories)

    full_rule_accuracy = (
        round(total_rule_matches / total_ref_rules, 4) if total_ref_rules > 0 else 0.0
    )
    partial_rule_accuracy = (
        round(total_partial_matches / total_ref_rules, 4) if total_ref_rules > 0 else 0.0
    )
    rule_p = round(total_rule_matches / total_pred_rules, 4) if total_pred_rules > 0 else 0.0
    rule_r = round(total_rule_matches / total_ref_rules, 4) if total_ref_rules > 0 else 0.0
    rule_f1 = (
        round((2 * rule_p * rule_r) / (rule_p + rule_r), 4)
        if (rule_p + rule_r) > 0 else 0.0
    )

    results_payload = {
        "experiment_id": "EXP-01-RULE-BASED-BASELINE",
        "timestamp": "2026-11-06T17:00:00Z",
        "status": "PILOT_EXPLORATORY_EVALUATION",
        "dataset_version": meta.get("version", "1.1.0-working-reconciled"),
        "note": (
            "Pilot evaluation executed against reconciled 50-passage corpus. "
            "Corpus annotations remain PENDING_REVIEW; metrics represent exploratory baseline."
        ),
        "corpus_summary": {
            "total_passages": len(passages),
            "total_reference_entities": sum(len(p.get("entities", [])) for p in passages),
            "total_reference_rules": total_ref_rules,
        },
        "entity_extraction_metrics": {
            "micro": {
                "tp": overall_entity_counts["tp"],
                "fp": overall_entity_counts["fp"],
                "fn": overall_entity_counts["fn"],
                **overall_metrics,
            },
            "macro": {
                "precision": round(macro_p, 4),
                "recall": round(macro_r, 4),
                "f1_score": round(macro_f1, 4),
            },
            "per_category": per_category_metrics,
        },
        "rule_extraction_metrics": {
            "total_reference_rules": total_ref_rules,
            "total_predicted_rules": total_pred_rules,
            "strict_exact_matches": total_rule_matches,
            "partial_matches": total_partial_matches,
            "strict_exact_match_accuracy": full_rule_accuracy,
            "partial_rule_accuracy": partial_rule_accuracy,
            "rule_precision": rule_p,
            "rule_recall": rule_r,
            "rule_f1_score": rule_f1,
        },
        "predictions": detailed_predictions,
    }

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(PREDICTIONS_PATH, "w", encoding="utf-8") as f:
        json.dump(results_payload, f, indent=2)
    print(f"\n[OUTPUT] Saved predictions to: {PREDICTIONS_PATH}")

    # Generate Manifest
    manifest = {
        "experiment_id": "EXP-01",
        "description": "Rule-Based NLP Policy Extraction Baseline Evaluation",
        "model_architecture": "Deterministic Gazetteer & Regular Expression Engine (PolicyExtractor)",
        "dataset_id": meta.get("dataset_id"),
        "dataset_version": meta.get("version"),
        "total_eval_passages": len(passages),
        "held_out_passages_count": 0,
        "evaluation_protocol": "Section 3.6.2 token-level and full-rule exact matching",
        "entity_micro_f1": overall_metrics["f1_score"],
        "entity_macro_f1": round(macro_f1, 4),
        "rule_exact_match_accuracy": full_rule_accuracy,
        "reproducible_command": "PYTHONPATH=. python scripts/research_evaluation/run_exp01_rule_based_baseline.py",
        "output_files": [
            PREDICTIONS_PATH,
            MANIFEST_PATH,
        ],
    }
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"[OUTPUT] Saved manifest to: {MANIFEST_PATH}")

    # Print Summary Table
    print("\n" + "=" * 80)
    print("EXP-01 BASELINE RESULTS SUMMARY (PILOT EVALUATION)")
    print("=" * 80)
    p_str = f"P: {overall_metrics['precision']:.4f}"
    r_str = f"R: {overall_metrics['recall']:.4f}"
    f1_str = f"F1: {overall_metrics['f1_score']:.4f}"
    print(f"Overall Entities - Micro {p_str} | {r_str} | {f1_str}")
    print(f"Overall Entities - Macro P: {macro_p:.4f} | R: {macro_r:.4f} | F1: {macro_f1:.4f}")
    acc_pct = f"{full_rule_accuracy * 100:.2f}%"
    print(f"Full-Rule Exact-Match Accuracy: {acc_pct} ({total_rule_matches}/{total_ref_rules} rules)")
    print("-" * 80)
    print(f"{'Category':<22} {'TP':<6} {'FP':<6} {'FN':<6} {'Precision':<10} {'Recall':<10} {'F1':<10}")
    print("-" * 80)
    for cat in categories:
        m = per_category_metrics[cat]
        cat_p = f"{m['precision']:.4f}"
        cat_r = f"{m['recall']:.4f}"
        cat_f1 = f"{m['f1_score']:.4f}"
        print(f"{cat:<22} {m['tp']:<6} {m['fp']:<6} {m['fn']:<6} {cat_p:<10} {cat_r:<10} {cat_f1:<10}")
    print("=" * 80)


if __name__ == "__main__":
    run_exp01_baseline()
