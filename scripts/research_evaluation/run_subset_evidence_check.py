#!/usr/bin/env python3
"""
Evaluate rule extraction against the 11-passage source-supported subset as an evidence-checking exercise.
"""

import json
from backend.app.nlp.extractor import PolicyExtractor


def evaluate_subset():
    with open("data/gold_standard/nlp_policy_corpus_v1_2_source_supported_subset.json") as f:
        subset_data = json.load(f)

    extractor = PolicyExtractor()
    annotations = subset_data["annotations"]

    total_ref_rules = 0
    total_pred_rules = 0
    exact_matches = 0

    results = []

    for ex in annotations:
        eid = ex["example_id"]
        text = ex["passage_text"]
        ref_rules = ex["structured_reference_rules"]
        total_ref_rules += len(ref_rules)

        pred_candidates = extractor.extract_from_text(text)
        pred_rules = [
            {
                "rule_type": c.rule_type.value if hasattr(c.rule_type, "value") else str(c.rule_type),
                "target_value": c.target_value,
                "description": c.description
            }
            for c in pred_candidates
        ]
        total_pred_rules += len(pred_rules)

        ex_matches = 0
        for rr in ref_rules:
            for pr in pred_rules:
                if rr["rule_type"] == pr["rule_type"]:
                    if rr["rule_type"] == "UTME_SCORE":
                        if rr["target_value"].get("min_score") == pr["target_value"].get("min_score"):
                            ex_matches += 1
                            break
                    elif rr["rule_type"] == "OLEVEL_SITTINGS":
                        if rr["target_value"].get("max_sittings") == pr["target_value"].get("max_sittings"):
                            ex_matches += 1
                            break
                    elif rr["rule_type"] in ["UTME_SUBJECTS", "OLEVEL_COMPULSORY", "SPECIAL_WAIVER"]:
                        ex_matches += 1
                        break

        exact_matches += ex_matches
        results.append({
            "example_id": eid,
            "institution": ex["institution"],
            "programme": ex["programme"],
            "ref_rules_count": len(ref_rules),
            "pred_rules_count": len(pred_rules),
            "matches": ex_matches
        })

    precision = exact_matches / total_pred_rules if total_pred_rules > 0 else 0
    recall = exact_matches / total_ref_rules if total_ref_rules > 0 else 0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0

    print("=" * 60)
    print("SOURCE-SUPPORTED SUBSET (11 PASSAGES) EVIDENCE-CHECK RESULTS")
    print("=" * 60)
    print(f"Total Reference Rules: {total_ref_rules}")
    print(f"Total Predicted Rules: {total_pred_rules}")
    print(f"Matched Rules: {exact_matches}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1 Score: {f1:.4f}")
    print("=" * 60)

    for r in results:
        msg = f"[{r['example_id']}] {r['institution']} - {r['programme']}: " \
              f"Ref={r['ref_rules_count']}, Pred={r['pred_rules_count']}, Matches={r['matches']}"
        print(msg)


if __name__ == "__main__":
    evaluate_subset()
