import re
from typing import Optional, List, Tuple


CANONICAL_SUBJECTS = {
    "english language": "English Language",
    "english": "English Language",
    "eng": "English Language",
    "eng lang": "English Language",
    "use of english": "English Language",
    "mathematics": "Mathematics",
    "maths": "Mathematics",
    "math": "Mathematics",
    "general mathematics": "Mathematics",
    "physics": "Physics",
    "phys": "Physics",
    "chemistry": "Chemistry",
    "chem": "Chemistry",
    "biology": "Biology",
    "bio": "Biology",
    "economics": "Economics",
    "econ": "Economics",
    "econs": "Economics",
    "literature in english": "Literature in English",
    "literature": "Literature in English",
    "lit in eng": "Literature in English",
    "government": "Government",
    "govt": "Government",
    "christian religious studies": "Christian Religious Studies",
    "crs": "Christian Religious Studies",
    "crk": "Christian Religious Studies",
    "christian religious knowledge": "Christian Religious Studies",
    "islamic religious studies": "Islamic Religious Studies",
    "irs": "Islamic Religious Studies",
    "irk": "Islamic Religious Studies",
    "islamic religious knowledge": "Islamic Religious Studies",
    "agricultural science": "Agricultural Science",
    "agric": "Agricultural Science",
    "agric sci": "Agricultural Science",
    "geography": "Geography",
    "geog": "Geography",
    "further mathematics": "Further Mathematics",
    "further maths": "Further Mathematics",
    "commerce": "Commerce",
    "comm": "Commerce",
    "principles of accounts": "Principles of Accounts",
    "financial accounting": "Principles of Accounts",
    "accounting": "Principles of Accounts",
    "accounts": "Principles of Accounts",
    "civic education": "Civic Education",
    "french": "French",
    "yoruba": "Yoruba",
    "hausa": "Hausa",
    "igbo": "Igbo",
    "history": "History",
    "technical drawing": "Technical Drawing",
    "td": "Technical Drawing",
}

GRADE_HIERARCHY = {
    "A1": 1,
    "B2": 2,
    "B3": 3,
    "C4": 4,
    "C5": 5,
    "C6": 6,
    "D7": 7,
    "E8": 8,
    "F9": 9,
}


def normalize_subject(name: str) -> Optional[str]:
    """Normalize a subject name string to the standard canonical JAMB brochure subject name."""
    clean = re.sub(r"[^\w\s]", "", name.strip().lower())
    clean = re.sub(r"\s+", " ", clean)
    return CANONICAL_SUBJECTS.get(clean, None)


def extract_subjects_from_text(text: str) -> List[str]:
    """Find all mentioned canonical subjects in a string snippet."""
    found: List[str] = []
    text_lower = text.lower()

    # Sort dictionary keys by descending length to match "further mathematics" before "mathematics"
    sorted_aliases = sorted(CANONICAL_SUBJECTS.keys(), key=len, reverse=True)

    matched_indices = []
    for alias in sorted_aliases:
        pattern = r"\b" + re.escape(alias) + r"\b"
        for m in re.finditer(pattern, text_lower):
            start, end = m.span()
            # Ensure not overlapping with an already matched longer alias
            if not any(s <= start and end <= e for s, e in matched_indices):
                canonical = CANONICAL_SUBJECTS[alias]
                if canonical not in found:
                    found.append(canonical)
                matched_indices.append((start, end))

    return found


def normalize_grade(grade_str: str) -> str:
    """Normalize grade input into standard WAEC/NECO grade (A1-F9). Defaults to C6 for credit pass."""
    g = grade_str.strip().upper()
    if g in GRADE_HIERARCHY:
        return g
    if "CREDIT" in g or "CREDITS" in g:
        return "C6"
    if "DISTINCTION" in g:
        return "A1"
    if "PASS" in g:
        return "E8"
    return "C6"


def normalize_sittings(text: str) -> Optional[int]:
    """Extract max allowed sittings from phrasing like 'one sitting' or 'not more than two sittings'."""
    text_lower = text.lower()
    if re.search(r"\b(one sitting|single sitting|1 sitting|only one sitting)\b", text_lower):
        return 1
    if re.search(r"\b(two sittings|2 sittings|not more than two sittings|at most two sittings)\b", text_lower):
        return 2
    return None


def extract_score_threshold(text: str) -> Optional[int]:
    """Extract UTME cutoff/score threshold from text (e.g. 'minimum score of 200')."""
    m = re.search(r"\b(?:score of|cutoff of|cut-off of|minimum of|at least)\s*(\d{3})\b", text, re.IGNORECASE)
    if m:
        val = int(m.group(1))
        if 100 <= val <= 400:
            return val
    # Fallback: scan for any standalone 3-digit score between 140 and 400
    standalone = re.findall(r"\b(1[4-9]\d|2\d\d|3\d\d)\b", text)
    if standalone:
        return int(standalone[0])
    return None


def extract_credit_count(text: str) -> Tuple[int, str]:
    """Extract required number of credits and minimum grade (e.g., 'Five credit passes')."""
    count = 5  # default in Nigerian university admission
    min_grade = "C6"

    text_lower = text.lower()
    if "five" in text_lower or " 5 " in text_lower or "5 credit" in text_lower:
        count = 5
    elif "six" in text_lower or " 6 " in text_lower:
        count = 6
    elif "four" in text_lower or " 4 " in text_lower:
        count = 4

    return count, min_grade
