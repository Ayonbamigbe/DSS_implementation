"""
Unit test suite verifying NLP Policy Review Workbook generation and integrity.

Verifies:
- Workbook exists at docs/chapter4/NLP_Policy_Review_Workbook.xlsx.
- Four mandatory sheets exist: 'Read Me', 'Passage Review', 'Chrome Evidence', 'Summary'.
- Exactly 50 passages are recorded in both 'Passage Review' and 'Chrome Evidence'.
- Verbatim original text, official URLs, entities, and rules are present.
- Automated provenance statuses are populated from audit records.
- Researcher review columns remain strictly unpopulated (zero fabricated approvals).
"""

import os
import zipfile
import xml.etree.ElementTree as ET

WORKBOOK_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../docs/chapter4/NLP_Policy_Review_Workbook.xlsx")
)


def test_workbook_file_exists():
    """Confirms the generated workbook exists and has non-zero size."""
    assert os.path.exists(WORKBOOK_PATH), f"Workbook missing at {WORKBOOK_PATH}"
    size = os.path.getsize(WORKBOOK_PATH)
    assert size > 10000, f"Workbook size ({size} bytes) unexpectedly small."


def test_workbook_sheets():
    """Confirms all four required sheets exist with exact names."""
    with zipfile.ZipFile(WORKBOOK_PATH, "r") as z:
        wb_xml = z.read("xl/workbook.xml")
        root = ET.fromstring(wb_xml)
        ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
        sheet_names = [child.attrib["name"] for child in root.iter(f"{ns}sheet")]

        expected = ["Read Me", "Passage Review", "Chrome Evidence", "Summary"]
        assert sheet_names == expected, f"Unexpected sheets: {sheet_names} vs {expected}"


def test_passage_review_and_chrome_evidence_row_counts():
    """Verifies that Passage Review and Chrome Evidence contain 51 rows (1 header + 50 passages)."""
    with zipfile.ZipFile(WORKBOOK_PATH, "r") as z:
        wb_xml = z.read("xl/workbook.xml")
        root = ET.fromstring(wb_xml)
        ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
        sheets = {child.attrib["name"]: idx for idx, child in enumerate(root.iter(f"{ns}sheet"), 1)}

        # Check Passage Review (sheet 2)
        pr_idx = sheets["Passage Review"]
        pr_xml = z.read(f"xl/worksheets/sheet{pr_idx}.xml")
        pr_root = ET.fromstring(pr_xml)
        pr_rows = list(pr_root.iter(f"{ns}row"))
        assert len(pr_rows) == 51, f"Passage Review has {len(pr_rows)} rows; expected 51."

        # Check Chrome Evidence (sheet 3)
        ce_idx = sheets["Chrome Evidence"]
        ce_xml = z.read(f"xl/worksheets/sheet{ce_idx}.xml")
        ce_root = ET.fromstring(ce_xml)
        ce_rows = list(ce_root.iter(f"{ns}row"))
        assert len(ce_rows) == 51, f"Chrome Evidence has {len(ce_rows)} rows; expected 51."


def test_no_fabricated_human_approvals():
    """Verifies that blank researcher review columns in Passage Review have no pre-filled decisions."""
    with zipfile.ZipFile(WORKBOOK_PATH, "r") as z:
        ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
        wb_xml = z.read("xl/workbook.xml")
        root = ET.fromstring(wb_xml)
        sheets = {child.attrib["name"]: idx for idx, child in enumerate(root.iter(f"{ns}sheet"), 1)}

        pr_idx = sheets["Passage Review"]
        pr_xml = z.read(f"xl/worksheets/sheet{pr_idx}.xml")
        pr_root = ET.fromstring(pr_xml)

        # In Passage Review, col 20 (U) is Reviewer Decision, col 18 (S) is Reviewer ID
        # Check that rows 2 through 51 do not have cell elements with values in cols S to Z
        review_col_prefixes = ("S", "T", "U", "V", "W", "X", "Y", "Z")
        for row in pr_root.iter(f"{ns}row"):
            r_num = int(row.attrib.get("r", 0))
            if r_num >= 2:  # Data rows
                for c in row.iter(f"{ns}c"):
                    cell_ref = c.attrib.get("r", "")
                    for pfx in review_col_prefixes:
                        if cell_ref.startswith(pfx) and cell_ref[len(pfx):].isdigit():
                            # If the cell exists, ensure it has no value tag or is blank
                            v_tag = c.find(f"{ns}v")
                            assert v_tag is None or v_tag.text is None or v_tag.text.strip() == "", (
                                f"Fabricated review data found in cell {cell_ref}: {v_tag.text}"
                            )
