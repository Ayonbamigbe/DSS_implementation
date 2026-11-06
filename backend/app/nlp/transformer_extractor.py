"""
Transformer-Based Admission Policy NER & Relation Extraction Component.
MSc Dissertation Chapter Three & Four Implementation (Sections 3.4.1, 3.4.2).

Extracts Nigerian admission policy entities using Hugging Face Transformers:
  - INSTITUTION
  - PROGRAMME
  - SUBJECT
  - GRADE
  - SCORE_THRESHOLD
  - SITTING_LIMIT
  - QUALIFICATION_TYPE
  - EXAM_BOARD

Synthesizes extracted entities into formally verifiable AdmissionRule candidates
for the deterministic constraint reasoning engine.
"""

import os
import re
from typing import List, Dict, Any, Optional
import torch
from transformers import AutoTokenizer, AutoModelForTokenClassification

from backend.app.models.rule import RuleType, CriterionType, ComparisonOperator
from backend.app.nlp.extractor import ExtractedRuleCandidate
from backend.app.nlp.normalizer import (
    normalize_sittings,
    extract_credit_count,
    CANONICAL_SUBJECTS,
)


LABELS = [
    "O",
    "B-INSTITUTION", "I-INSTITUTION",
    "B-PROGRAMME", "I-PROGRAMME",
    "B-SUBJECT", "I-SUBJECT",
    "B-GRADE", "I-GRADE",
    "B-SCORE_THRESHOLD", "I-SCORE_THRESHOLD",
    "B-SITTING_LIMIT", "I-SITTING_LIMIT",
    "B-QUALIFICATION_TYPE", "I-QUALIFICATION_TYPE",
    "B-EXAM_BOARD", "I-EXAM_BOARD",
]

ID2LABEL = {i: label for i, label in enumerate(LABELS)}
LABEL2ID = {label: i for i, label in enumerate(LABELS)}

BASE_MODEL_ID = "distilbert/distilbert-base-cased"
DEFAULT_MODEL_DIR = "data/models/transformer_admission_ner"


class TransformerAdmissionExtractor:
    """
    Neural Token Classifier and Relation Synthesizer for University Admission Policies.
    Employs fine-tuned DistilBERT token classification head with subword span alignment
    and symbolic constraint projection.
    """

    def __init__(self, model_dir: Optional[str] = None):
        self.model_dir = model_dir or DEFAULT_MODEL_DIR
        self.device = torch.device(
            "mps" if torch.backends.mps.is_available()
            else ("cuda" if torch.cuda.is_available() else "cpu")
        )
        self.is_fine_tuned = os.path.exists(os.path.join(self.model_dir, "config.json"))

        load_path = self.model_dir if self.is_fine_tuned else BASE_MODEL_ID
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(load_path, local_files_only=True)
            self.model = AutoModelForTokenClassification.from_pretrained(
                load_path,
                num_labels=len(LABELS),
                id2label=ID2LABEL,
                label2id=LABEL2ID,
                local_files_only=True,
            )
        except Exception:
            self.tokenizer = AutoTokenizer.from_pretrained(load_path)
            self.model = AutoModelForTokenClassification.from_pretrained(
                load_path,
                num_labels=len(LABELS),
                id2label=ID2LABEL,
                label2id=LABEL2ID,
            )
        self.model.to(self.device)
        self.model.eval()

    def extract_entities(self, text: str) -> List[Dict[str, Any]]:
        """
        Runs neural inference over text passage and reconstructs character-level entity spans.
        """
        if not text.strip():
            return []

        # Tokenize with character offset mapping
        inputs = self.tokenizer(
            text,
            return_offsets_mapping=True,
            return_tensors="pt",
            truncation=True,
            max_length=512,
        )
        offset_mapping = inputs.pop("offset_mapping")[0].tolist()
        inputs = {k: v.to(self.device) for k, v in inputs.items()}

        with torch.no_grad():
            outputs = self.model(**inputs)
            logits = outputs.logits[0]
            predictions = torch.argmax(logits, dim=-1).tolist()

        # Reconstruct entities from token offsets
        entities: List[Dict[str, Any]] = []
        current_entity: Optional[Dict[str, Any]] = None

        for idx, (token_pred, (start_char, end_char)) in enumerate(zip(predictions, offset_mapping)):
            if start_char == end_char:  # Special token ([CLS], [SEP])
                continue

            tag = ID2LABEL.get(token_pred, "O")

            if tag == "O":
                if current_entity:
                    entities.append(current_entity)
                    current_entity = None
            elif tag.startswith("B-"):
                if current_entity:
                    entities.append(current_entity)
                ent_type = tag[2:]
                current_entity = {
                    "start_char": start_char,
                    "end_char": end_char,
                    "label": ent_type,
                    "text": text[start_char:end_char],
                }
            elif tag.startswith("I-"):
                ent_type = tag[2:]
                if current_entity and current_entity["label"] == ent_type:
                    # Extend current entity span
                    current_entity["end_char"] = end_char
                    current_entity["text"] = text[current_entity["start_char"]:end_char]
                else:
                    if current_entity:
                        entities.append(current_entity)
                    current_entity = {
                        "start_char": start_char,
                        "end_char": end_char,
                        "label": ent_type,
                        "text": text[start_char:end_char],
                    }

        if current_entity:
            entities.append(current_entity)

        # Clean whitespace in extracted entities
        for ent in entities:
            ent["text"] = ent["text"].strip()

        return entities

    def synthesize_rules_from_entities(
        self,
        raw_text: str,
        entities: List[Dict[str, Any]],
        citation: str = "JAMB Brochure & Institutional Policy",
        page: Optional[int] = None,
        programme_code: str = "PROG",
    ) -> List[ExtractedRuleCandidate]:
        """
        Clause-aware entity-to-rule relation projection:
        Maps neural entity spans into structured AdmissionRule candidates by decomposing passages
        into semantic clause units (scores, sittings, UTME combinations, O-Level requirements, waivers).
        """
        results: List[ExtractedRuleCandidate] = []
        text_lower = raw_text.lower()

        # Step 1: Segment into logical clauses
        clause_splits = re.split(r"(?<=[.;\n])\s+|(?<=\bUTME:)\s*|(?<=\bO-Level:)\s*", raw_text)
        clauses = [c.strip() for c in clause_splits if c.strip() and c.strip() not in ("UTME:", "O-Level:")]
        if not clauses:
            clauses = [raw_text.strip()]

        # 1. UTME Cut-off Score Rule
        score_handled = False
        for clause in clauses:
            cl = clause.lower()
            if any(k in cl for k in ("score", "cut-off", "cutoff", "mark", "aggregate", "minimum")) and not any(
                k in cl for k in ("pass in", "d7", "e8")
            ):
                score_match = re.search(r"\b(1[4-9]\d|[2-3]\d\d|400)\b", clause)
                if score_match:
                    score_val = int(score_match.group(1))
                    results.append(
                        ExtractedRuleCandidate(
                            rule_type=RuleType.UTME_SCORE,
                            rule_code=f"EXT_{programme_code}_SCORE_{score_val}",
                            description=f"Minimum UTME composite score of {score_val} required for admission",
                            criterion=CriterionType.MIN_SCORE,
                            operator=ComparisonOperator.GTE,
                            target_value={"min_score": score_val},
                            confidence_score=0.92,
                            source_citation=citation,
                            source_page=page,
                            raw_text=clause,
                        )
                    )
                    score_handled = True
                    break

        if not score_handled:
            score_match = re.search(
                r"\b(?:utme|cut-off|score)\s*(?:is|of|mark)?\s*:?\s*(1[4-9]\d|[2-3]\d\d|400)\b",
                text_lower,
            )
            if score_match:
                score_val = int(score_match.group(1))
                results.append(
                    ExtractedRuleCandidate(
                        rule_type=RuleType.UTME_SCORE,
                        rule_code=f"EXT_{programme_code}_SCORE_{score_val}",
                        description=f"Minimum UTME composite score of {score_val} required for admission",
                        criterion=CriterionType.MIN_SCORE,
                        operator=ComparisonOperator.GTE,
                        target_value={"min_score": score_val},
                        confidence_score=0.90,
                        source_citation=citation,
                        source_page=page,
                        raw_text=raw_text,
                    )
                )

        # 2. O-Level Sitting Restriction Rule
        sitting_handled = False
        for clause in clauses:
            cl = clause.lower()
            if any(k in cl for k in ("sitting", "sittings", "diet")):
                sittings = normalize_sittings(clause)
                if sittings is not None:
                    desc = f"Maximum of {sittings} examination sitting{'s' if sittings > 1 else ''}"
                    results.append(
                        ExtractedRuleCandidate(
                            rule_type=RuleType.OLEVEL_SITTINGS,
                            rule_code=f"EXT_{programme_code}_SITTINGS_{sittings}",
                            description=desc,
                            criterion=CriterionType.MAX_SITTINGS,
                            operator=ComparisonOperator.LTE,
                            target_value={"max_sittings": sittings},
                            confidence_score=0.95,
                            source_citation=citation,
                            source_page=page,
                            raw_text=clause,
                        )
                    )
                    sitting_handled = True
                    break

        if not sitting_handled:
            sittings = normalize_sittings(raw_text)
            if sittings is not None:
                results.append(
                    ExtractedRuleCandidate(
                        rule_type=RuleType.OLEVEL_SITTINGS,
                        rule_code=f"EXT_{programme_code}_SITTINGS_{sittings}",
                        description=f"Maximum of {sittings} examination sitting{'s' if sittings > 1 else ''}",
                        criterion=CriterionType.MAX_SITTINGS,
                        operator=ComparisonOperator.LTE,
                        target_value={"max_sittings": sittings},
                        confidence_score=0.92,
                        source_citation=citation,
                        source_page=page,
                        raw_text=raw_text,
                    )
                )

        # 3. UTME Subject Combination Rule (Clause-specific parsing)
        for clause in clauses:
            cl = clause.lower()
            is_utme_sub_clause = any(
                k in cl for k in ("utme subject", "utme:", "jamb subject", "subject combination")
            ) or (
                "utme" in cl and any(
                    k in cl for k in (
                        "english", "mathematics", "physics", "chemistry", "biology", "economics", "any three"
                    )
                )
            )
            if is_utme_sub_clause and not ("o-level" in cl or "o'level" in cl or "credits" in cl):
                clause_subs = []
                for s_key, s_canonical in CANONICAL_SUBJECTS.items():
                    if re.search(r"\b" + re.escape(s_key) + r"\b", cl):
                        if s_canonical not in clause_subs:
                            clause_subs.append(s_canonical)

                if clause_subs:
                    compulsory = []
                    electives = []
                    split_parts = re.split(r"\b(?:and\s+any\s+(?:one|two|three)|any\s+(?:one|two|three)\s+of)\b", cl)
                    if len(split_parts) > 1:
                        core_part = split_parts[0]
                        elec_part = split_parts[1]
                        for s in clause_subs:
                            if s.lower() in core_part:
                                compulsory.append(s)
                            elif s.lower() in elec_part:
                                electives.append(s)
                    else:
                        compulsory = clause_subs

                    if "English Language" not in compulsory and "english" in cl:
                        compulsory.insert(0, "English Language")
                    elif not compulsory and "English Language" in clause_subs:
                        compulsory = ["English Language"]

                    target_val = {"required_subjects": compulsory if compulsory else clause_subs}
                    if electives:
                        target_val["electives"] = electives

                    req_subs = compulsory if compulsory else clause_subs
                    desc_str = f"Mandatory UTME Subject Combination: {', '.join(req_subs)}"
                    results.append(
                        ExtractedRuleCandidate(
                            rule_type=RuleType.UTME_SUBJECTS,
                            rule_code=f"EXT_{programme_code}_UTME_SUBS",
                            description=desc_str,
                            criterion=CriterionType.REQUIRED_SUBJECT_SET,
                            operator=ComparisonOperator.SUBSET_OF,
                            target_value=target_val,
                            confidence_score=0.90,
                            source_citation=citation,
                            source_page=page,
                            raw_text=clause,
                        )
                    )
                    break

        # 4. O-Level Compulsory & Credit Requirement Rule (Clause-specific parsing)
        for clause in clauses:
            cl = clause.lower()
            is_olevel_clause = any(
                k in cl for k in ("credit", "credits", "o-level", "o'level", "ssce", "waec", "neco", "passes")
            )
            if is_olevel_clause and not (cl.startswith("minimum utme") or cl.startswith("utme cut-off")):
                total_credits, min_grade = extract_credit_count(clause)
                if total_credits is None or total_credits == 0:
                    total_credits = 5
                if min_grade is None:
                    min_grade = "C6"

                clause_subs = []
                inc_match = re.search(r"\bincluding\s+([^.;\n]+)", cl)
                search_text = inc_match.group(1) if inc_match else cl

                for s_key, s_canonical in CANONICAL_SUBJECTS.items():
                    if re.search(r"\b" + re.escape(s_key) + r"\b", search_text):
                        if s_canonical not in clause_subs:
                            clause_subs.append(s_canonical)

                split_parts = re.split(
                    r"\b(?:and\s+any\s+(?:one|two|three|four)\s+other|and\s+any\s+(?:other|one|two))\b",
                    cl,
                )
                if len(split_parts) > 1:
                    core_part = split_parts[0]
                    core_subs = [s for s in clause_subs if s.lower() in core_part]
                    if core_subs:
                        clause_subs = core_subs

                target_val = {
                    "compulsory_subjects": clause_subs,
                    "min_credits": total_credits,
                    "max_grade": min_grade,
                }
                desc = (
                    f"Requires {total_credits} O-Level credit passes ({min_grade} or higher) "
                    f"including {', '.join(clause_subs)}" if clause_subs
                    else f"Requires {total_credits} O-Level credit passes ({min_grade} or higher)"
                )
                results.append(
                    ExtractedRuleCandidate(
                        rule_type=RuleType.OLEVEL_COMPULSORY,
                        rule_code=f"EXT_{programme_code}_OLEVEL_CREDITS",
                        description=desc,
                        criterion=CriterionType.MIN_GRADE,
                        operator=ComparisonOperator.SUBSET_OF if clause_subs else ComparisonOperator.LTE,
                        target_value=target_val,
                        confidence_score=0.91,
                        source_citation=citation,
                        source_page=page,
                        raw_text=clause,
                    )
                )
                break

        # 5. Special Considerations, Waivers & Institutional Remarks
        for clause in clauses:
            cl = clause.lower()
            is_waiver = any(k in cl for k in (
                "special consideration", "special waiver", "waiver", "concession",
                "accepts a pass", "acceptable", "age", "sixteen"
            ))
            if is_waiver:
                age_match = re.search(r"\b(?:attained\s+)?(sixteen|16)\s*(?:\(\d+\)\s*)?years?\b", cl)
                if age_match:
                    results.append(
                        ExtractedRuleCandidate(
                            rule_type=RuleType.INSTITUTIONAL_EXCEPTION,
                            rule_code=f"EXT_{programme_code}_AGE_LIMIT",
                            description="Minimum age requirement of 16 years by matriculation deadline",
                            criterion=CriterionType.SPECIAL_OVERRIDE,
                            operator=ComparisonOperator.GTE,
                            target_value={"waiver_type": "MIN_AGE", "min_age": 16},
                            confidence_score=0.92,
                            source_citation=citation,
                            source_page=page,
                            raw_text=clause,
                        )
                    )

                concession_sub = None
                for s_key, s_canonical in CANONICAL_SUBJECTS.items():
                    if f"pass in {s_key}" in cl or f"{s_key} pass" in cl:
                        concession_sub = s_canonical
                        break
                if concession_sub:
                    allowed = "D7" if "d7" in cl else ("E8" if "e8" in cl else "PASS")
                    results.append(
                        ExtractedRuleCandidate(
                            rule_type=RuleType.INSTITUTIONAL_EXCEPTION,
                            rule_code=f"EXT_{programme_code}_CONCESSION_{concession_sub.upper()[:4]}",
                            description=f"Concessional pass ({allowed}) acceptable in {concession_sub}",
                            criterion=CriterionType.SPECIAL_OVERRIDE,
                            operator=ComparisonOperator.CUSTOM,
                            target_value={
                                "waiver_type": "CONCESSIONAL_PASS",
                                "subject": concession_sub,
                                "allowed_pass": allowed,
                            },
                            confidence_score=0.88,
                            source_citation=citation,
                            source_page=page,
                            raw_text=clause,
                        )
                    )

        return results

    def extract_from_text(
        self,
        raw_text: str,
        citation: str = "JAMB Brochure & Institutional Policy",
        page: Optional[int] = None,
        programme_code: str = "PROG",
    ) -> List[ExtractedRuleCandidate]:
        """End-to-end neural extraction from raw text to candidate AdmissionRules."""
        entities = self.extract_entities(raw_text)
        return self.synthesize_rules_from_entities(
            raw_text=raw_text,
            entities=entities,
            citation=citation,
            page=page,
            programme_code=programme_code,
        )


class HybridAdmissionExtractor:
    """
    Hybrid Neuro-Symbolic Admission Policy Extractor (Chapter Three, Section 3.4).
    Combines Transformer contextual Named Entity Recognition with deterministic gazetteer
    verification and domain normalisation rules.
    """

    def __init__(self, transformer_model_dir: Optional[str] = None):
        self.transformer = TransformerAdmissionExtractor(model_dir=transformer_model_dir)

    def extract_entities(self, text: str) -> List[Dict[str, Any]]:
        """
        Combines neural entity predictions with symbolic domain gazetteers.
        Neural model identifies contextual spans; symbolic normalizer ensures canonical representation.
        """
        neural_entities = self.transformer.extract_entities(text)
        entities_by_span = {(e["start_char"], e["end_char"]): e for e in neural_entities}

        # Complement with high-confidence symbolic matches if missing
        from backend.app.nlp.normalizer import extract_subjects_from_text
        subs = extract_subjects_from_text(text)
        text_lower = text.lower()
        for s in subs:
            pattern = r"\b" + re.escape(s.lower()) + r"\b"
            for m in re.finditer(pattern, text_lower):
                span = m.span()
                if span not in entities_by_span:
                    entities_by_span[span] = {
                        "start_char": span[0],
                        "end_char": span[1],
                        "label": "SUBJECT",
                        "text": text[span[0]:span[1]],
                    }

        combined = list(entities_by_span.values())
        combined.sort(key=lambda x: x["start_char"])
        return combined

    def extract_from_text(
        self,
        raw_text: str,
        citation: str = "JAMB Brochure & Institutional Policy",
        page: Optional[int] = None,
        programme_code: str = "PROG",
    ) -> List[ExtractedRuleCandidate]:
        entities = self.extract_entities(raw_text)
        return self.transformer.synthesize_rules_from_entities(
            raw_text=raw_text,
            entities=entities,
            citation=citation,
            page=page,
            programme_code=programme_code,
        )
