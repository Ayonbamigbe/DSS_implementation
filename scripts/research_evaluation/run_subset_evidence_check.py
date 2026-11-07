#!/usr/bin/env python3
"""
Evaluate rule extraction against the repaired 11-passage source-supported subset.
Uses the authoritative compare_rules() one-to-one bipartite rule matcher from
backend.app.nlp.rule_matcher to ensure genuine strict and partial matching.
"""

import json
from backend.app.nlp.extractor import PolicyExtractor
from backend.app.nlp.rule_matcher import compare_rules


def evaluate_subset():
    subset_path = "data/gold_standard/nlp_policy_corpus_v1_2_source_supported_subset.json"
    with open(subset_path) as f:
        subset_data = json.load(f)

    extractor = PolicyExtractor()
    annotations = subset_data["annotations"]

    total_ref_rules = 0
    total_pred_rules = 0
    total_strict_matches = 0
    total_partial_matches = 0

    per_passage_results = []

    for ex in annotations:
        eid = ex["example_id"]
        text = ex["passage_text"]
        ref_rules = ex["structured_reference_rules"]

        # Run actual extraction inference
        pred_candidates = extractor.extract_from_text(text)

        # Genuine one-to-one bipartite rule comparison
        cmp_res = compare_rules(ref_rules, pred_candidates)

        total_ref_rules += cmp_res["total_reference"]
        total_pred_rules += cmp_res["total_predicted"]
        total_strict_matches += cmp_res["exact_matches"]
        total_partial_matches += cmp_res["partial_matches"]

        per_passage_results.append({
            "example_id": eid,
            "institution": ex["institution"],
            "programme": ex["programme"],
            "excerpt_type": ex.get("excerpt_type", "RESEARCHER_PARAPHRASE"),
            "ref_count": cmp_res["total_reference"],
            "pred_count": cmp_res["total_predicted"],
            "strict_matches": cmp_res["exact_matches"],
            "partial_matches": cmp_res["partial_matches"],
            "strict_f1": cmp_res["strict_f1"],
            "partial_f1": cmp_res["partial_f1"]
        })

    strict_precision = total_strict_matches / total_pred_rules if total_pred_rules > 0 else 0.0
    strict_recall = total_strict_matches / total_ref_rules if total_ref_rules > 0 else 0.0
    strict_f1 = (
        (2 * strict_precision * strict_recall) / (strict_precision + strict_recall)
        if (strict_precision + strict_recall) > 0 else 0.0
    )

    partial_precision = total_partial_matches / total_pred_rules if total_pred_rules > 0 else 0.0
    partial_recall = total_partial_matches / total_ref_rules if total_ref_rules > 0 else 0.0
    partial_f1 = (
        (2 * partial_precision * partial_recall) / (partial_precision + partial_recall)
        if (partial_precision + partial_recall) > 0 else 0.0
    )

    print("=" * 80)
    print("REPAIRED SOURCE-SUPPORTED SUBSET (11 PASSAGES) RULE EXTRACTION EVALUATION")
    print("Evaluator: Authoritative Bipartite One-to-One Rule Matcher (backend.app.nlp.rule_matcher)")
    print("=" * 80)
    print(f"Total Passages Evaluated: {len(annotations)}")
    print(f"Total Reference Rules:    {total_ref_rules}")
    print(f"Total Predicted Rules:    {total_pred_rules}")
    print("-" * 80)
    print("STRICT MATCHING METRICS (Exact Types, Operators, and Normalized Target Values):")
    print(f"  Strict Exact Matches:   {total_strict_matches} / {total_ref_rules} ({strict_recall * 100:.2f}%)")
    print(f"  Strict Precision:       {strict_precision:.4f}")
    print(f"  Strict Recall:          {strict_recall:.4f}")
    print(f"  Strict F1-Score:        {strict_f1:.4f}")
    print("-" * 80)
    print("PARTIAL MATCHING METRICS (Separately Tracked Overlap Metric):")
    print(f"  Partial Matches:        {total_partial_matches} / {total_ref_rules} ({partial_recall * 100:.2f}%)")
    print(f"  Partial Precision:      {partial_precision:.4f}")
    print(f"  Partial Recall:         {partial_recall:.4f}")
    print(f"  Partial F1-Score:       {partial_f1:.4f}")
    print("=" * 80)

    print("\nPER-PASSAGE EVALUATION SUMMARY:")
    for r in per_passage_results:
        print(
            f"  [{r['example_id']}] {r['institution']} - {r['programme']} ({r['excerpt_type']}): "
            f"Ref={r['ref_count']}, Pred={r['pred_count']}, Strict={r['strict_matches']}, "
            f"Partial={r['partial_matches']}, Strict_F1={r['strict_f1']:.2f}"
        )

    # Save recomputed metrics to JSON for Chapter 4 reporting
    recomputed_results = {
        "evaluation_name": "REPAIRED_SOURCE_SUPPORTED_SUBSET_EVALUATION",
        "dataset_path": subset_path,
        "evaluator": "backend.app.nlp.rule_matcher.compare_rules",
        "total_passages": len(annotations),
        "total_reference_rules": total_ref_rules,
        "total_predicted_rules": total_pred_rules,
        "strict_metrics": {
            "exact_matches": total_strict_matches,
            "precision": round(strict_precision, 4),
            "recall": round(strict_recall, 4),
            "f1_score": round(strict_f1, 4)
        },
        "partial_metrics": {
            "partial_matches": total_partial_matches,
            "precision": round(partial_precision, 4),
            "recall": round(partial_recall, 4),
            "f1_score": round(partial_f1, 4)
        },
        "per_passage_breakdown": per_passage_results
    }

    out_json = "data/experiments/exp01_nlp_extraction/subset_evidence_check_results.json"
    with open(out_json, "w") as f:
        json.dump(recomputed_results, f, indent=2)
    print(f"\nSaved recomputed results to {out_json}")


if __name__ == "__main__":
    evaluate_subset()
