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
    normalize_subject,
    normalize_sittings,
    extract_credit_count,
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
        Entity-to-rule relation projection: Maps neural entity spans into structured AdmissionRule candidates.
        """
        results: List[ExtractedRuleCandidate] = []
        text_lower = raw_text.lower()

        # Group entities by label
        entities_by_label: Dict[str, List[Dict[str, Any]]] = {}
        for ent in entities:
            entities_by_label.setdefault(ent["label"], []).append(ent)

        # 1. UTME Cut-off Score Rule
        score_ents = entities_by_label.get("SCORE_THRESHOLD", [])
        if score_ents:
            for sent in score_ents:
                score_str = re.sub(r"[^\d]", "", sent["text"])
                if score_str and score_str.isdigit():
                    score_val = int(score_str)
                    if 140 <= score_val <= 400:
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
                                raw_text=raw_text,
                            )
                        )
                        break

        # 2. O-Level Sitting Restriction Rule
        sitting_ents = entities_by_label.get("SITTING_LIMIT", [])
        if sitting_ents:
            s_text = sitting_ents[0]["text"]
            sittings = normalize_sittings(s_text)
            if sittings is not None:
                results.append(
                    ExtractedRuleCandidate(
                        rule_type=RuleType.OLEVEL_SITTINGS,
                        rule_code=f"EXT_{programme_code}_SITTINGS_{sittings}",
                        description=f"Candidate qualifications accepted in maximum of {sittings} sitting(s)",
                        criterion=CriterionType.MAX_SITTINGS,
                        operator=ComparisonOperator.LTE,
                        target_value={"max_sittings": sittings},
                        confidence_score=0.95,
                        source_citation=citation,
                        source_page=page,
                        raw_text=raw_text,
                    )
                )

        # 3. Subject-Related Rules (UTME vs O-Level Partitioning)
        subject_ents = entities_by_label.get("SUBJECT", [])
        if subject_ents:
            normalized_subjects = []
            for sent in subject_ents:
                norm = normalize_subject(sent["text"])
                if norm and norm not in normalized_subjects:
                    normalized_subjects.append(norm)

            if normalized_subjects:
                # Check for O-Level context
                has_olevel = (
                    "QUALIFICATION_TYPE" in entities_by_label
                    or any(k in text_lower for k in ("credit", "credits", "o-level", "ssce", "waec", "neco"))
                )
                if has_olevel and len(normalized_subjects) >= 3:
                    total_credits, min_grade = extract_credit_count(raw_text)
                    results.append(
                        ExtractedRuleCandidate(
                            rule_type=RuleType.OLEVEL_COMPULSORY,
                            rule_code=f"EXT_{programme_code}_OLEVEL_COMP",
                            description=(
                                f"Requires minimum {total_credits} credit passes ({min_grade} or higher) "
                                f"including: {', '.join(normalized_subjects)}"
                            ),
                            criterion=CriterionType.MIN_GRADE,
                            operator=ComparisonOperator.LTE,
                            target_value={
                                "compulsory_subjects": normalized_subjects,
                                "min_grade": min_grade,
                                "min_credits": total_credits,
                            },
                            confidence_score=0.89,
                            source_citation=citation,
                            source_page=page,
                            raw_text=raw_text,
                        )
                    )

                # Check for UTME Subject context
                has_utme = any(k in text_lower for k in ("utme", "jamb", "plus english", "subject combination"))
                if has_utme and len(normalized_subjects) >= 3:
                    utme_subs = list(normalized_subjects)
                    if "English Language" not in utme_subs:
                        utme_subs.insert(0, "English Language")
                    results.append(
                        ExtractedRuleCandidate(
                            rule_type=RuleType.UTME_SUBJECTS,
                            rule_code=f"EXT_{programme_code}_UTME_SUBS",
                            description=f"Mandatory UTME Subject Combination: {', '.join(utme_subs[:4])}",
                            criterion=CriterionType.REQUIRED_SUBJECT_SET,
                            operator=ComparisonOperator.SUBSET_OF,
                            target_value={"required_subjects": utme_subs[:4]},
                            confidence_score=0.88,
                            source_citation=citation,
                            source_page=page,
                            raw_text=raw_text,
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
