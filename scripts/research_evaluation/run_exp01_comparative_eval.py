"""
EXP-01: Fair Comparative NLP Extraction Evaluation
MSc Dissertation Chapter Four Experimental Implementation: Objective 1
Phase 3.1 Corrected Implementation

Compares three admission policy extraction architectures on both:
  - Scheme A (Document-Grouped Disjoint Test Split): Zero inter-split document/institution overlap.
  - Scheme B (Sequential Legacy Test Split): Direct comparison against Phase 3 showing leakage impact.

Architectures evaluated:
  1. Rule-Based Baseline (PolicyExtractor & Gazetteers)
  2. Fine-Tuned Transformer Pipeline (DistilBERT Admission NER & Clause Synthesis)
  3. Hybrid Neuro-Symbolic Pipeline (Transformer NER + Symbolic Normalization)

Metrics Calculated:
  - Entity-level Micro Precision, Recall, F1
  - Entity-level Macro Precision, Recall, F1
  - Per-Category TP, FP, FN, P, R, F1 (8 classes)
  - Strict Rule Exact-Match (Precision, Recall, F1, Accuracy)
  - Partial Rule Match (Precision, Recall, F1, Accuracy)
  - Breakdown by Source Institution / Document
"""

import json
import os
import time
from typing import Dict, List, Any

from backend.app.nlp.extractor import PolicyExtractor
from backend.app.nlp.transformer_extractor import (
    TransformerAdmissionExtractor,
    HybridAdmissionExtractor,
    DEFAULT_MODEL_DIR,
)
from scripts.research_evaluation.run_exp01_rule_based_baseline import (
    RuleBasedEntityExtractor,
    compare_entities,
    compare_rules,
    calculate_prf,
)

CORPUS_PATH = "data/gold_standard/nlp_policy_corpus_v1_1_working.json"
MANIFEST_PATH = "data/gold_standard/nlp_dataset_split_manifest.json"
OUTPUT_DIR = "data/experiments/exp01_nlp_extraction"
COMPARATIVE_RESULTS_PATH = os.path.join(OUTPUT_DIR, "comparative_evaluation_results.json")

CATEGORIES = [
    "INSTITUTION",
    "PROGRAMME",
    "SUBJECT",
    "GRADE",
    "SCORE_THRESHOLD",
    "SITTING_LIMIT",
    "QUALIFICATION_TYPE",
    "EXAM_BOARD",
]


def evaluate_system_on_passages(
    name: str,
    entity_extractor: Any,
    rule_extractor: Any,
    passages: List[Dict[str, Any]],
    categories: List[str] = CATEGORIES,
) -> Dict[str, Any]:
    print(f"\n  [EVALUATING] {name} on {len(passages)} passages...")
    start_time = time.time()

    cat_counts = {c: {"tp": 0, "fp": 0, "fn": 0} for c in categories}
    overall_counts = {"tp": 0, "fp": 0, "fn": 0}

    total_ref_rules = 0
    total_pred_rules = 0
    total_strict_matches = 0
    total_partial_matches = 0

    per_passage_results = []
    institution_buckets: Dict[str, Dict[str, Any]] = {}

    for item in passages:
        ex_id = item["example_id"]
        text = item["passage_text"]
        inst = item.get("institution", "Unknown Institution")
        prog = item.get("programme", "Unknown Programme")
        ref_entities = item.get("entities", [])
        ref_rules = item.get("structured_reference_rules", [])

        if inst not in institution_buckets:
            institution_buckets[inst] = {
                "passage_count": 0,
                "ref_entities": 0,
                "entity_tp": 0,
                "entity_fp": 0,
                "entity_fn": 0,
                "ref_rules": 0,
                "pred_rules": 0,
                "strict_rule_matches": 0,
                "partial_rule_matches": 0,
            }
        inst_b = institution_buckets[inst]
        inst_b["passage_count"] += 1
        inst_b["ref_entities"] += len(ref_entities)
        inst_b["ref_rules"] += len(ref_rules)

        # 1. Entity Extraction
        if hasattr(entity_extractor, "extract_entities"):
            if "institution_hint" in entity_extractor.extract_entities.__code__.co_varnames:
                pred_entities = entity_extractor.extract_entities(text, institution_hint=inst, programme_hint=prog)
            else:
                pred_entities = entity_extractor.extract_entities(text)
        else:
            pred_entities = []

        # Per-category matching
        for cat in categories:
            ref_cat = [e for e in ref_entities if e["label"] == cat]
            pred_cat = [e for e in pred_entities if e["label"] == cat]
            cmp_cat = compare_entities(ref_cat, pred_cat)
            cat_counts[cat]["tp"] += cmp_cat["tp"]
            cat_counts[cat]["fp"] += cmp_cat["fp"]
            cat_counts[cat]["fn"] += cmp_cat["fn"]

        # Overall entity matching
        cmp_all = compare_entities(ref_entities, pred_entities)
        overall_counts["tp"] += cmp_all["tp"]
        overall_counts["fp"] += cmp_all["fp"]
        overall_counts["fn"] += cmp_all["fn"]

        inst_b["entity_tp"] += cmp_all["tp"]
        inst_b["entity_fp"] += cmp_all["fp"]
        inst_b["entity_fn"] += cmp_all["fn"]

        # 2. Rule Extraction
        pred_rules = rule_extractor.extract_from_text(
            raw_text=text,
            citation=f"{inst} Screening Policy",
            programme_code="EVAL",
        )
        cmp_rules = compare_rules(ref_rules, pred_rules)

        total_ref_rules += cmp_rules["total_reference"]
        total_pred_rules += cmp_rules["total_predicted"]
        total_strict_matches += cmp_rules["exact_matches"]
        total_partial_matches += cmp_rules["partial_matches"]

        inst_b["pred_rules"] += cmp_rules["total_predicted"]
        inst_b["strict_rule_matches"] += cmp_rules["exact_matches"]
        inst_b["partial_rule_matches"] += cmp_rules["partial_matches"]

        per_passage_results.append({
            "example_id": ex_id,
            "institution": inst,
            "programme": prog,
            "ref_entity_count": len(ref_entities),
            "pred_entity_count": len(pred_entities),
            "entity_tp": cmp_all["tp"],
            "entity_fp": cmp_all["fp"],
            "entity_fn": cmp_all["fn"],
            "ref_rule_count": len(ref_rules),
            "pred_rule_count": len(pred_rules),
            "strict_exact_matches": cmp_rules["exact_matches"],
            "partial_matches": cmp_rules["partial_matches"],
        })

    elapsed = time.time() - start_time
    latency_per_passage_ms = round((elapsed / len(passages)) * 1000, 2) if passages else 0.0

    # Entity PRF
    overall_prf = calculate_prf(overall_counts["tp"], overall_counts["fp"], overall_counts["fn"])

    per_cat_prf = {}
    for cat in categories:
        counts = cat_counts[cat]
        per_cat_prf[cat] = {
            "tp": counts["tp"],
            "fp": counts["fp"],
            "fn": counts["fn"],
            **calculate_prf(counts["tp"], counts["fp"], counts["fn"]),
        }

    macro_p = sum(m["precision"] for m in per_cat_prf.values()) / len(categories) if categories else 0.0
    macro_r = sum(m["recall"] for m in per_cat_prf.values()) / len(categories) if categories else 0.0
    macro_f1 = sum(m["f1_score"] for m in per_cat_prf.values()) / len(categories) if categories else 0.0

    # Strict Rule PRF
    strict_p = total_strict_matches / total_pred_rules if total_pred_rules > 0 else 0.0
    strict_r = total_strict_matches / total_ref_rules if total_ref_rules > 0 else 0.0
    strict_f1 = (2 * strict_p * strict_r) / (strict_p + strict_r) if (strict_p + strict_r) > 0 else 0.0
    strict_acc = total_strict_matches / total_ref_rules if total_ref_rules > 0 else 0.0

    # Partial Rule PRF
    partial_p = total_partial_matches / total_pred_rules if total_pred_rules > 0 else 0.0
    partial_r = total_partial_matches / total_ref_rules if total_ref_rules > 0 else 0.0
    partial_f1 = (2 * partial_p * partial_r) / (partial_p + partial_r) if (partial_p + partial_r) > 0 else 0.0
    partial_acc = total_partial_matches / total_ref_rules if total_ref_rules > 0 else 0.0

    # Institution-level breakdown
    inst_breakdown = {}
    for inst_name, b in institution_buckets.items():
        e_prf = calculate_prf(b["entity_tp"], b["entity_fp"], b["entity_fn"])
        s_acc = b["strict_rule_matches"] / b["ref_rules"] if b["ref_rules"] > 0 else 0.0
        p_acc = b["partial_rule_matches"] / b["ref_rules"] if b["ref_rules"] > 0 else 0.0
        inst_breakdown[inst_name] = {
            "passage_count": b["passage_count"],
            "ref_entities": b["ref_entities"],
            "entity_micro_f1": e_prf["f1_score"],
            "ref_rules": b["ref_rules"],
            "pred_rules": b["pred_rules"],
            "strict_exact_matches": b["strict_rule_matches"],
            "strict_accuracy": round(s_acc, 4),
            "partial_exact_matches": b["partial_rule_matches"],
            "partial_accuracy": round(p_acc, 4),
        }

    return {
        "system_name": name,
        "elapsed_seconds": round(elapsed, 3),
        "latency_per_passage_ms": latency_per_passage_ms,
        "entity_metrics": {
            "micro": {
                "tp": overall_counts["tp"],
                "fp": overall_counts["fp"],
                "fn": overall_counts["fn"],
                **overall_prf,
            },
            "macro": {
                "precision": round(macro_p, 4),
                "recall": round(macro_r, 4),
                "f1_score": round(macro_f1, 4),
            },
            "per_category": per_cat_prf,
        },
        "rule_metrics": {
            "total_reference_rules": total_ref_rules,
            "total_predicted_rules": total_pred_rules,
            "strict_exact_matches": total_strict_matches,
            "strict_precision": round(strict_p, 4),
            "strict_recall": round(strict_r, 4),
            "strict_f1": round(strict_f1, 4),
            "strict_accuracy": round(strict_acc, 4),
            "partial_matches": total_partial_matches,
            "partial_precision": round(partial_p, 4),
            "partial_recall": round(partial_r, 4),
            "partial_f1": round(partial_f1, 4),
            "partial_accuracy": round(partial_acc, 4),
        },
        "institution_breakdown": inst_breakdown,
        "per_passage_summary": per_passage_results,
    }


def run_comparative_evaluation():
    print("=" * 80)
    print("EXP-01 COMPARATIVE NLP EXTRACTION EVALUATION (PHASE 3.1 RECONCILED)")
    print("MSc Dissertation Chapter Four Experimental Implementation: Objective 1")
    print("=" * 80)

    # 1. Load Reconciled Working Corpus
    with open(CORPUS_PATH, "r", encoding="utf-8") as f:
        corpus = json.load(f)

    all_passages_map = {p["example_id"]: p for p in corpus.get("annotations", [])}

    # 2. Load Split Manifest
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    scheme_a_test_ids = manifest["partition_schemes"]["scheme_a_document_grouped"]["test"]["passage_ids"]
    scheme_b_test_ids = manifest["partition_schemes"]["scheme_b_sequential_legacy"]["test"]["passage_ids"]

    scheme_a_test_passages = [all_passages_map[pid] for pid in scheme_a_test_ids if pid in all_passages_map]
    scheme_b_test_passages = [all_passages_map[pid] for pid in scheme_b_test_ids if pid in all_passages_map]

    a_rule_cnt = sum(len(p.get('structured_reference_rules', [])) for p in scheme_a_test_passages)
    b_rule_cnt = sum(len(p.get('structured_reference_rules', [])) for p in scheme_b_test_passages)
    print("\n[PARTITIONS LOADED]")
    print(f"  Scheme A (Document-Grouped): {len(scheme_a_test_passages)} test passages, {a_rule_cnt} rules")
    print(f"  Scheme B (Sequential Legacy): {len(scheme_b_test_passages)} test passages, {b_rule_cnt} rules")

    # 3. Initialize Extractors
    rule_entity_extractor = RuleBasedEntityExtractor()
    rule_policy_extractor = PolicyExtractor()

    transformer_extractor = TransformerAdmissionExtractor(model_dir=DEFAULT_MODEL_DIR)
    hybrid_extractor = HybridAdmissionExtractor(transformer_model_dir=DEFAULT_MODEL_DIR)

    # 4. Evaluate Scheme A (Document-Grouped Disjoint Test Set)
    print("\n" + "=" * 80)
    print("SCHEME A: DOCUMENT-GROUPED DISJOINT TEST EVALUATION (ZERO LEAKAGE)")
    print("=" * 80)

    res_a_rule = evaluate_system_on_passages(
        "Rule-Based Baseline (PolicyExtractor)",
        rule_entity_extractor,
        rule_policy_extractor,
        scheme_a_test_passages,
    )

    res_a_trans = evaluate_system_on_passages(
        "Transformer Pipeline (Fine-Tuned DistilBERT)",
        transformer_extractor,
        transformer_extractor,
        scheme_a_test_passages,
    )

    res_a_hybrid = evaluate_system_on_passages(
        "Hybrid Pipeline (Transformer + Symbolic Normalizer)",
        hybrid_extractor,
        hybrid_extractor,
        scheme_a_test_passages,
    )

    # 5. Evaluate Scheme B (Sequential Legacy Test Set)
    print("\n" + "=" * 80)
    print("SCHEME B: SEQUENTIAL LEGACY TEST EVALUATION (FOR LEAKAGE AUDIT)")
    print("=" * 80)

    res_b_rule = evaluate_system_on_passages(
        "Rule-Based Baseline (PolicyExtractor)",
        rule_entity_extractor,
        rule_policy_extractor,
        scheme_b_test_passages,
    )

    res_b_trans = evaluate_system_on_passages(
        "Transformer Pipeline (Fine-Tuned DistilBERT)",
        transformer_extractor,
        transformer_extractor,
        scheme_b_test_passages,
    )

    res_b_hybrid = evaluate_system_on_passages(
        "Hybrid Pipeline (Transformer + Symbolic Normalizer)",
        hybrid_extractor,
        hybrid_extractor,
        scheme_b_test_passages,
    )

    # 6. Save Complete Comparative Payload
    comparative_payload = {
        "experiment_id": "EXP-01-COMPARATIVE-EVALUATION-PHASE3.1",
        "corpus_version": corpus.get("corpus_metadata", {}).get("corpus_version", "1.1.0-working-reconciled"),
        "corpus_sha256": manifest.get("dataset_sha256"),
        "timestamp": "2026-11-06T18:00:00Z",
        "partitions": {
            "scheme_a_document_grouped": {
                "description": "Zero inter-split document overlap test partition.",
                "test_passage_count": len(scheme_a_test_passages),
                "test_rule_count": sum(len(p.get("structured_reference_rules", [])) for p in scheme_a_test_passages),
                "systems": [res_a_rule, res_a_trans, res_a_hybrid],
            },
            "scheme_b_sequential_legacy": {
                "description": "Sequential legacy split (EX_036 to EX_050) exhibiting 66.7% document leakage.",
                "test_passage_count": len(scheme_b_test_passages),
                "test_rule_count": sum(len(p.get("structured_reference_rules", [])) for p in scheme_b_test_passages),
                "systems": [res_b_rule, res_b_trans, res_b_hybrid],
            },
        },
    }

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(COMPARATIVE_RESULTS_PATH, "w", encoding="utf-8") as f:
        json.dump(comparative_payload, f, indent=2)
    print(f"\n[OUTPUT] Saved comparative results to: {COMPARATIVE_RESULTS_PATH}")

    # 7. Print Comparative Tables
    title_a = f"SCHEME A: DOCUMENT-GROUPED DISJOINT TEST ({len(scheme_a_test_passages)} Passages, {a_rule_cnt} Rules)"
    title_b = f"SCHEME B: SEQUENTIAL LEGACY TEST ({len(scheme_b_test_passages)} Passages, {b_rule_cnt} Rules)"
    schemes_to_print = [
        ("Scheme A", title_a, [res_a_rule, res_a_trans, res_a_hybrid]),
        ("Scheme B", title_b, [res_b_rule, res_b_trans, res_b_hybrid]),
    ]
    for scheme_key, scheme_title, res_list in schemes_to_print:
        print("\n" + "=" * 110)
        print(scheme_title)
        print("=" * 110)
        header_str = (
            f"{'System Architecture':<40} {'Entity Micro F1':<16} "
            f"{'Entity Macro F1':<16} {'Strict Rule Acc':<16} {'Partial Rule Acc':<18} {'Latency':<8}"
        )
        print(header_str)
        print("-" * 110)
        for res in res_list:
            em = res["entity_metrics"]
            rm = res["rule_metrics"]
            print(
                f"{res['system_name']:<40} "
                f"{em['micro']['f1_score']:<16.4f} "
                f"{em['macro']['f1_score']:<16.4f} "
                f"{rm['strict_accuracy'] * 100:<15.2f}% "
                f"{rm['partial_accuracy'] * 100:<17.2f}% "
                f"{res['latency_per_passage_ms']:<7.1f}ms"
            )
        print("=" * 110)


if __name__ == "__main__":
    run_comparative_evaluation()
