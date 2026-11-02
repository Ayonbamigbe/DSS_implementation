import re
from typing import List, Dict, Optional
from pydantic import BaseModel
from backend.app.nlp.extractor import policy_extractor, ExtractedRuleCandidate


class BrochureRowInput(BaseModel):
    programme_name: str
    programme_code: Optional[str] = None
    institution_name: Optional[str] = None
    institution_code: Optional[str] = None
    utme_requirements: Optional[str] = None
    utme_subjects: Optional[str] = None
    special_remarks: Optional[str] = None
    source_citation: str = "JAMB Brochure 2025/2026"
    source_page: Optional[int] = None


class DocumentBlockParser:
    """
    Parser for segmented JAMB brochure entries and departmental prospectuses.
    """

    def parse_brochure_row(self, row: BrochureRowInput) -> List[ExtractedRuleCandidate]:
        """Parse a structured or semi-structured brochure row into rule candidates."""
        candidates: List[ExtractedRuleCandidate] = []
        prog_code = row.programme_code or re.sub(r"[^\w]", "", row.programme_name).upper()[:8]

        # 1. Parse UTME O-Level requirements text
        if row.utme_requirements:
            req_candidates = policy_extractor.extract_from_text(
                raw_text=row.utme_requirements,
                citation=row.source_citation,
                page=row.source_page,
                programme_code=prog_code,
            )
            candidates.extend(req_candidates)

        # 2. Parse UTME 4-subject combination text
        if row.utme_subjects:
            sub_candidates = policy_extractor.extract_from_text(
                raw_text=row.utme_subjects,
                citation=row.source_citation,
                page=row.source_page,
                programme_code=prog_code,
            )
            candidates.extend(sub_candidates)

        # 3. Parse Special Consideration / Waiver Remarks
        if row.special_remarks:
            remark_sentences = [
                s.strip() for s in re.split(r"(?<=[.;\n])\s+", row.special_remarks) if len(s.strip()) > 10
            ]
            for s in remark_sentences:
                rem_candidates = policy_extractor.extract_from_text(
                    raw_text=s,
                    citation=row.source_citation,
                    page=row.source_page,
                    programme_code=prog_code,
                )
                candidates.extend(rem_candidates)

        return candidates

    def parse_freeform_document(
        self,
        text: str,
        citation: str = "JAMB Brochure 2025/2026",
        page: Optional[int] = None,
        default_programme_code: str = "GEN",
    ) -> List[ExtractedRuleCandidate]:
        """
        Parse freeform policy text by segmenting into paragraphs or labeled sections:
        e.g., 'UTME Subjects:', 'O-Level Requirements:', 'Special Considerations:'.
        """
        candidates: List[ExtractedRuleCandidate] = []
        sections: Dict[str, str] = {}

        # Check for section markers
        pattern = (
            r"(?i)(UTME Requirements?|O-?Level Requirements?|"
            r"UTME Subjects?|Special Considerations?|Waivers?|Cut-off Marks?):"
        )
        splits = re.split(pattern, text)

        if len(splits) > 1:
            for i in range(1, len(splits), 2):
                header = splits[i].strip()
                content = splits[i + 1].strip() if i + 1 < len(splits) else ""
                sections[header] = content

            for sec_name, sec_content in sections.items():
                sec_candidates = policy_extractor.extract_from_text(
                    raw_text=sec_content,
                    citation=citation,
                    page=page,
                    programme_code=default_programme_code,
                )
                candidates.extend(sec_candidates)
        else:
            # Fallback: process paragraphs
            paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
            if not paragraphs:
                paragraphs = [text.strip()]

            for p in paragraphs:
                candidates.extend(
                    policy_extractor.extract_from_text(
                        raw_text=p,
                        citation=citation,
                        page=page,
                        programme_code=default_programme_code,
                    )
                )

        # Deduplicate candidates with identical rule_code
        unique_candidates: List[ExtractedRuleCandidate] = []
        seen_codes = set()
        for c in candidates:
            if c.rule_code not in seen_codes:
                unique_candidates.append(c)
                seen_codes.add(c.rule_code)

        return unique_candidates


document_parser = DocumentBlockParser()
