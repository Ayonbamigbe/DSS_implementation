#!/usr/bin/env python3
"""
Generate EXP-02 Candidate Eligibility Benchmark Dataset (50 unique cases).

Constructs an authoritative 50-case benchmark dataset conforming to
data/gold_standard/eligibility_reference_dataset_template.json.

Covers:
- 5 major Nigerian institutions (UI, UNILAG, ABU, OAU, CU).
- 5 broad academic clusters (Medicine, Engineering, Computing, Management, Law).
- 10 distinct benchmark groups covering eligible, boundary, violation,
  deficiency, indeterminate, and unverified policy coverage conditions.

Output:
- data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json
"""

import json
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
OUTPUT_PATH = os.path.join(
    BASE_DIR, "data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json"
)


def get_standard_rules(prog_key: str, verification_status: str = "VERIFIED"):
    """Returns rule definitions for standard programmes."""
    rules_catalog = {
        "UI_MBBS": [
            {
                "id": 101,
                "rule_code": "RULE_UI_MBBS_SCORE",
                "rule_type": "UTME_SCORE",
                "description": "Minimum merit cut-off of 280 for MBBS at University of Ibadan",
                "source_citation": "UI College of Medicine Statutory Regulations 2025/2026, Section 3.2",
                "source_page": 114,
                "verification_status": verification_status,
                "condition": {"min_score": 280},
            },
            {
                "id": 102,
                "rule_code": "RULE_UI_MBBS_UTME_SUB",
                "rule_type": "UTME_SUBJECTS",
                "description": "Mandatory UTME subjects: English Language, Biology, Chemistry, Physics",
                "source_citation": "JAMB IBASS Brochure 2025/2026, Clinical Sciences p. 164",
                "source_page": 164,
                "verification_status": verification_status,
                "condition": {
                    "compulsory": ["English Language", "Biology", "Chemistry", "Physics"],
                    "electives": [],
                    "min_electives": 0,
                },
            },
            {
                "id": 103,
                "rule_code": "RULE_UI_MBBS_OLEVEL_COMP",
                "rule_type": "OLEVEL_COMPULSORY",
                "description": (
                    "Five credits at C6 or better in English Language, "
                    "Mathematics, Biology, Chemistry, Physics"
                ),
                "source_citation": "UI Prospectus 2025/2026 p. 114",
                "source_page": 114,
                "verification_status": verification_status,
                "condition": {
                    "compulsory_subjects": [
                        "English Language",
                        "Mathematics",
                        "Biology",
                        "Chemistry",
                        "Physics",
                    ],
                    "min_total_credits": 5,
                    "max_sittings": 1,
                    "min_grade": "C6",
                },
            },
            {
                "id": 104,
                "rule_code": "RULE_UI_MBBS_SITTINGS",
                "rule_type": "OLEVEL_SITTINGS",
                "description": "MBBS candidates must obtain all credits at strictly one (1) sitting",
                "source_citation": "UI College of Medicine Entry Regulations Clause 4",
                "source_page": 114,
                "verification_status": verification_status,
                "condition": {"max_sittings": 1},
            },
        ],
        "UNILAG_CS": [
            {
                "id": 201,
                "rule_code": "RULE_UNILAG_CS_SCORE",
                "rule_type": "UTME_SCORE",
                "description": "Minimum merit cut-off of 200 for Computer Science at UNILAG",
                "source_citation": "UNILAG Admissions Handbook 2025/2026, Science p. 45",
                "source_page": 45,
                "verification_status": verification_status,
                "condition": {"min_score": 200},
            },
            {
                "id": 202,
                "rule_code": "RULE_UNILAG_CS_UTME_SUB",
                "rule_type": "UTME_SUBJECTS",
                "description": "Mandatory UTME subjects: English Language, Mathematics, Physics, Chemistry",
                "source_citation": "JAMB IBASS Brochure 2025/2026, Computing p. 88",
                "source_page": 88,
                "verification_status": verification_status,
                "condition": {
                    "compulsory": ["English Language", "Mathematics", "Physics", "Chemistry"],
                    "electives": [],
                    "min_electives": 0,
                },
            },
            {
                "id": 203,
                "rule_code": "RULE_UNILAG_CS_OLEVEL_COMP",
                "rule_type": "OLEVEL_COMPULSORY",
                "description": (
                    "Five credits including English Language, Mathematics, "
                    "Physics, Chemistry, and any science subject"
                ),
                "source_citation": "UNILAG Admissions Handbook 2025/2026 p. 45",
                "source_page": 45,
                "verification_status": verification_status,
                "condition": {
                    "compulsory_subjects": [
                        "English Language",
                        "Mathematics",
                        "Physics",
                        "Chemistry",
                    ],
                    "min_total_credits": 5,
                    "max_sittings": 2,
                    "min_grade": "C6",
                },
            },
            {
                "id": 204,
                "rule_code": "RULE_UNILAG_CS_SITTINGS",
                "rule_type": "OLEVEL_SITTINGS",
                "description": "Maximum of two (2) examination sittings permitted",
                "source_citation": "UNILAG General Academic Regulations 2025/2026",
                "source_page": 12,
                "verification_status": verification_status,
                "condition": {"max_sittings": 2},
            },
        ],
        "ABU_MECH": [
            {
                "id": 301,
                "rule_code": "RULE_ABU_MECH_SCORE",
                "rule_type": "UTME_SCORE",
                "description": "Minimum merit cut-off of 210 for Mechanical Engineering at ABU Zaria",
                "source_citation": "ABU Faculty of Engineering Undergraduate Guidelines 2025/2026",
                "source_page": 64,
                "verification_status": verification_status,
                "condition": {"min_score": 210},
            },
            {
                "id": 302,
                "rule_code": "RULE_ABU_MECH_UTME_SUB",
                "rule_type": "UTME_SUBJECTS",
                "description": "Mandatory UTME subjects: English Language, Mathematics, Physics, Chemistry",
                "source_citation": "JAMB IBASS Brochure 2025/2026, Engineering p. 112",
                "source_page": 112,
                "verification_status": verification_status,
                "condition": {
                    "compulsory": ["English Language", "Mathematics", "Physics", "Chemistry"],
                    "electives": [],
                    "min_electives": 0,
                },
            },
            {
                "id": 303,
                "rule_code": "RULE_ABU_MECH_OLEVEL_COMP",
                "rule_type": "OLEVEL_COMPULSORY",
                "description": "Five credits including English Language, Mathematics, Physics, Chemistry",
                "source_citation": "ABU Academic Handbook 2025/2026 p. 64",
                "source_page": 64,
                "verification_status": verification_status,
                "condition": {
                    "compulsory_subjects": [
                        "English Language",
                        "Mathematics",
                        "Physics",
                        "Chemistry",
                    ],
                    "min_total_credits": 5,
                    "max_sittings": 2,
                    "min_grade": "C6",
                },
            },
            {
                "id": 304,
                "rule_code": "RULE_ABU_MECH_SITTINGS",
                "rule_type": "OLEVEL_SITTINGS",
                "description": "Maximum of two (2) examination sittings permitted",
                "source_citation": "ABU General Entry Standards 2025",
                "source_page": 18,
                "verification_status": verification_status,
                "condition": {"max_sittings": 2},
            },
        ],
        "OAU_NURSING": [
            {
                "id": 401,
                "rule_code": "RULE_OAU_NURSING_SCORE",
                "rule_type": "UTME_SCORE",
                "description": "Minimum merit cut-off of 240 for Nursing Science at OAU",
                "source_citation": "OAU Faculty of Basic Medical Sciences Screening Directives 2025/2026",
                "source_page": 94,
                "verification_status": verification_status,
                "condition": {"min_score": 240},
            },
            {
                "id": 402,
                "rule_code": "RULE_OAU_NURSING_UTME_SUB",
                "rule_type": "UTME_SUBJECTS",
                "description": "Mandatory UTME subjects: English Language, Biology, Chemistry, Physics",
                "source_citation": "JAMB IBASS Brochure 2025/2026, Medical Sciences p. 170",
                "source_page": 170,
                "verification_status": verification_status,
                "condition": {
                    "compulsory": ["English Language", "Biology", "Chemistry", "Physics"],
                    "electives": [],
                    "min_electives": 0,
                },
            },
            {
                "id": 403,
                "rule_code": "RULE_OAU_NURSING_OLEVEL_COMP",
                "rule_type": "OLEVEL_COMPULSORY",
                "description": (
                    "Five credits at one sitting in English Language, "
                    "Mathematics, Biology, Chemistry, Physics"
                ),
                "source_citation": "OAU Undergraduate Admissions Directives 2025/2026 p. 94",
                "source_page": 94,
                "verification_status": verification_status,
                "condition": {
                    "compulsory_subjects": [
                        "English Language",
                        "Mathematics",
                        "Biology",
                        "Chemistry",
                        "Physics",
                    ],
                    "min_total_credits": 5,
                    "max_sittings": 1,
                    "min_grade": "C6",
                },
            },
            {
                "id": 404,
                "rule_code": "RULE_OAU_NURSING_SITTINGS",
                "rule_type": "OLEVEL_SITTINGS",
                "description": "Nursing Science strictly permits only one (1) examination sitting",
                "source_citation": "OAU Faculty of Basic Medical Sciences Regulations Clause 2",
                "source_page": 94,
                "verification_status": verification_status,
                "condition": {"max_sittings": 1},
            },
        ],
        "CU_ACCT": [
            {
                "id": 501,
                "rule_code": "RULE_CU_ACCT_SCORE",
                "rule_type": "UTME_SCORE",
                "description": "Minimum merit cut-off of 190 for Accounting at Covenant University",
                "source_citation": "Covenant University Undergraduate Prospectus 2025/2026, Management p. 52",
                "source_page": 52,
                "verification_status": verification_status,
                "condition": {"min_score": 190},
            },
            {
                "id": 502,
                "rule_code": "RULE_CU_ACCT_UTME_SUB",
                "rule_type": "UTME_SUBJECTS",
                "description": (
                    "Mandatory UTME subjects: English Language, Mathematics, "
                    "Economics, Financial Accounting"
                ),
                "source_citation": "JAMB IBASS Brochure 2025/2026, Management Sciences p. 210",
                "source_page": 210,
                "verification_status": verification_status,
                "condition": {
                    "compulsory": [
                        "English Language",
                        "Mathematics",
                        "Economics",
                        "Financial Accounting",
                    ],
                    "electives": [],
                    "min_electives": 0,
                },
            },
            {
                "id": 503,
                "rule_code": "RULE_CU_ACCT_OLEVEL_COMP",
                "rule_type": "OLEVEL_COMPULSORY",
                "description": "Five credits including English Language, Mathematics, Economics, Financial Accounting",
                "source_citation": "Covenant University Prospectus 2025/2026 p. 52",
                "source_page": 52,
                "verification_status": verification_status,
                "condition": {
                    "compulsory_subjects": [
                        "English Language",
                        "Mathematics",
                        "Economics",
                        "Financial Accounting",
                    ],
                    "min_total_credits": 5,
                    "max_sittings": 2,
                    "min_grade": "C6",
                },
            },
            {
                "id": 504,
                "rule_code": "RULE_CU_ACCT_SITTINGS",
                "rule_type": "OLEVEL_SITTINGS",
                "description": "Maximum of two (2) examination sittings permitted",
                "source_citation": "Covenant University General Academic Policies 2025",
                "source_page": 15,
                "verification_status": verification_status,
                "condition": {"max_sittings": 2},
            },
        ],
    }
    return rules_catalog.get(prog_key, [])


def build_candidate_cases():
    """Generates the 50 candidate benchmark cases."""
    cases = []

    # -------------------------------------------------------------
    # Group 1: CLEAN_ELIGIBLE (Cases 1 - 16)
    # -------------------------------------------------------------
    clean_specs = [
        # (case_num, prog_key, inst_code, inst_name, prog_name, fac_name, utme, subjects, olevels, sittings)
        (
            1,
            "UI_MBBS",
            "UI",
            "University of Ibadan",
            "Medicine and Surgery (MBBS)",
            "College of Medicine",
            295,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "A1", 1),
                ("Mathematics", "B2", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "B3", 1),
                ("Physics", "B2", 1),
            ],
            1,
        ),
        (
            2,
            "UNILAG_CS",
            "UNILAG",
            "University of Lagos",
            "Computer Science",
            "Faculty of Science",
            245,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "B3", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "B2", 1),
                ("Chemistry", "B3", 1),
                ("Biology", "B3", 1),
                ("Further Mathematics", "A1", 1),
            ],
            1,
        ),
        (
            3,
            "ABU_MECH",
            "ABU",
            "Ahmadu Bello University",
            "Mechanical Engineering",
            "Faculty of Engineering",
            235,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "C4", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "B2", 1),
                ("Chemistry", "B3", 1),
                ("Technical Drawing", "B2", 2),
            ],
            2,
        ),
        (
            4,
            "OAU_NURSING",
            "OAU",
            "Obafemi Awolowo University",
            "Nursing Science (B.N.Sc)",
            "Faculty of Basic Medical Sciences",
            255,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "B3", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "B2", 1),
                ("Physics", "C4", 1),
            ],
            1,
        ),
        (
            5,
            "CU_ACCT",
            "CU",
            "Covenant University",
            "Accounting",
            "College of Management and Social Sciences",
            220,
            ["English Language", "Mathematics", "Economics", "Financial Accounting"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "A1", 1),
                ("Economics", "B2", 1),
                ("Financial Accounting", "B3", 1),
                ("Commerce", "B3", 1),
                ("Government", "C4", 1),
            ],
            1,
        ),
        (
            6,
            "UI_MBBS",
            "UI",
            "University of Ibadan",
            "Medicine and Surgery (MBBS)",
            "College of Medicine",
            285,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "A1", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "B2", 1),
                ("Physics", "B3", 1),
            ],
            1,
        ),
        (
            7,
            "UNILAG_CS",
            "UNILAG",
            "University of Lagos",
            "Computer Science",
            "Faculty of Science",
            260,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "A1", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "B2", 1),
                ("Chemistry", "C4", 1),
                ("Agricultural Science", "B3", 1),
            ],
            1,
        ),
        (
            8,
            "ABU_MECH",
            "ABU",
            "Ahmadu Bello University",
            "Mechanical Engineering",
            "Faculty of Engineering",
            240,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "B3", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "A1", 1),
                ("Chemistry", "B2", 1),
                ("Economics", "B3", 1),
            ],
            1,
        ),
        (
            9,
            "OAU_NURSING",
            "OAU",
            "Obafemi Awolowo University",
            "Nursing Science (B.N.Sc)",
            "Faculty of Basic Medical Sciences",
            268,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "A1", 1),
                ("Mathematics", "B2", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "A1", 1),
                ("Physics", "B2", 1),
            ],
            1,
        ),
        (
            10,
            "CU_ACCT",
            "CU",
            "Covenant University",
            "Accounting",
            "College of Management and Social Sciences",
            235,
            ["English Language", "Mathematics", "Economics", "Financial Accounting"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "B2", 1),
                ("Economics", "A1", 1),
                ("Financial Accounting", "A1", 1),
                ("Commerce", "C4", 1),
            ],
            1,
        ),
        (
            11,
            "UI_MBBS",
            "UI",
            "University of Ibadan",
            "Medicine and Surgery (MBBS)",
            "College of Medicine",
            310,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "A1", 1),
                ("Mathematics", "A1", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "A1", 1),
                ("Physics", "A1", 1),
            ],
            1,
        ),
        (
            12,
            "UNILAG_CS",
            "UNILAG",
            "University of Lagos",
            "Computer Science",
            "Faculty of Science",
            225,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "C4", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "B3", 1),
                ("Chemistry", "C4", 1),
                ("Further Mathematics", "B2", 1),
            ],
            1,
        ),
        (
            13,
            "ABU_MECH",
            "ABU",
            "Ahmadu Bello University",
            "Mechanical Engineering",
            "Faculty of Engineering",
            250,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "B2", 1),
                ("Chemistry", "B3", 1),
                ("Biology", "C5", 1),
            ],
            1,
        ),
        (
            14,
            "OAU_NURSING",
            "OAU",
            "Obafemi Awolowo University",
            "Nursing Science (B.N.Sc)",
            "Faculty of Basic Medical Sciences",
            246,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "B3", 1),
                ("Mathematics", "C4", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "B2", 1),
                ("Physics", "B3", 1),
            ],
            1,
        ),
        (
            15,
            "CU_ACCT",
            "CU",
            "Covenant University",
            "Accounting",
            "College of Management and Social Sciences",
            205,
            ["English Language", "Mathematics", "Economics", "Financial Accounting"],
            [
                ("English Language", "C4", 1),
                ("Mathematics", "B3", 1),
                ("Economics", "B2", 1),
                ("Financial Accounting", "B2", 1),
                ("Government", "C5", 1),
            ],
            1,
        ),
        (
            16,
            "UNILAG_CS",
            "UNILAG",
            "University of Lagos",
            "Computer Science",
            "Faculty of Science",
            270,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "A1", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "A1", 1),
                ("Chemistry", "B2", 1),
                ("Computer Studies", "A1", 1),
            ],
            1,
        ),
    ]

    for c_num, p_key, i_code, i_name, p_name, f_name, score, subs, o_list, sits in clean_specs:
        rules = get_standard_rules(p_key, "VERIFIED")
        o_inputs = [
            {"subject": s, "grade": g, "sitting_number": sn, "exam_board": "WAEC"}
            for s, g, sn in o_list
        ]
        cases.append(
            {
                "case_id": f"CASE_{c_num:03d}",
                "benchmark_group": "CLEAN_ELIGIBLE",
                "institution_code": i_code,
                "institution_name": i_name,
                "programme_name": p_name,
                "faculty_name": f_name,
                "policy_version_cycle": "2025/2026",
                "policy_source_type": "OFFICIALLY_CORROBORATED",
                "source_evidence_reference": rules[0]["source_citation"],
                "applicable_rules": rules,
                "candidate_credentials": {
                    "utme_score": score,
                    "utme_subjects": subs,
                    "olevel_results": o_inputs,
                    "sittings_count": sits,
                    "state_of_origin": "Oyo",
                    "preferred_institution_type": "Federal" if i_code != "CU" else "Private",
                },
                "expected_verdict": "ELIGIBLE",
                "expected_violated_rules": [],
                "expected_satisfied_rules": [r["rule_type"] for r in rules],
                "ground_truth_derivation_notes": (
                    f"Candidate satisfies all statutory constraints: UTME score {score} >= cut-off, "
                    f"mandatory subjects present, 5+ credits at <= allowable sittings, and all rules are VERIFIED."
                ),
            }
        )

    # -------------------------------------------------------------
    # Group 2: CUTOFF_BOUNDARY_PASS (Cases 17 - 21)
    # -------------------------------------------------------------
    boundary_pass_specs = [
        (
            17,
            "UI_MBBS",
            "UI",
            "University of Ibadan",
            "Medicine and Surgery (MBBS)",
            "College of Medicine",
            280,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "B3", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "B3", 1),
                ("Physics", "C4", 1),
            ],
            1,
            280,
        ),
        (
            18,
            "UNILAG_CS",
            "UNILAG",
            "University of Lagos",
            "Computer Science",
            "Faculty of Science",
            200,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "C4", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "B3", 1),
                ("Chemistry", "C5", 1),
                ("Biology", "C4", 1),
            ],
            1,
            200,
        ),
        (
            19,
            "ABU_MECH",
            "ABU",
            "Ahmadu Bello University",
            "Mechanical Engineering",
            "Faculty of Engineering",
            210,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "C5", 1),
                ("Mathematics", "B2", 1),
                ("Physics", "B3", 1),
                ("Chemistry", "C4", 1),
                ("Technical Drawing", "B2", 1),
            ],
            1,
            210,
        ),
        (
            20,
            "OAU_NURSING",
            "OAU",
            "Obafemi Awolowo University",
            "Nursing Science (B.N.Sc)",
            "Faculty of Basic Medical Sciences",
            240,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "B3", 1),
                ("Mathematics", "B3", 1),
                ("Biology", "B2", 1),
                ("Chemistry", "B3", 1),
                ("Physics", "C5", 1),
            ],
            1,
            240,
        ),
        (
            21,
            "CU_ACCT",
            "CU",
            "Covenant University",
            "Accounting",
            "College of Management and Social Sciences",
            190,
            ["English Language", "Mathematics", "Economics", "Financial Accounting"],
            [
                ("English Language", "C4", 1),
                ("Mathematics", "B3", 1),
                ("Economics", "B3", 1),
                ("Financial Accounting", "C4", 1),
                ("Commerce", "C5", 1),
            ],
            1,
            190,
        ),
    ]

    for (
        c_num,
        p_key,
        i_code,
        i_name,
        p_name,
        f_name,
        score,
        subs,
        o_list,
        sits,
        cutoff,
    ) in boundary_pass_specs:
        rules = get_standard_rules(p_key, "VERIFIED")
        o_inputs = [
            {"subject": s, "grade": g, "sitting_number": sn, "exam_board": "WAEC"}
            for s, g, sn in o_list
        ]
        cases.append(
            {
                "case_id": f"CASE_{c_num:03d}",
                "benchmark_group": "CUTOFF_BOUNDARY_PASS",
                "institution_code": i_code,
                "institution_name": i_name,
                "programme_name": p_name,
                "faculty_name": f_name,
                "policy_version_cycle": "2025/2026",
                "policy_source_type": "OFFICIALLY_CORROBORATED",
                "source_evidence_reference": rules[0]["source_citation"],
                "applicable_rules": rules,
                "candidate_credentials": {
                    "utme_score": score,
                    "utme_subjects": subs,
                    "olevel_results": o_inputs,
                    "sittings_count": sits,
                    "state_of_origin": "Lagos",
                    "preferred_institution_type": "Federal" if i_code != "CU" else "Private",
                },
                "expected_verdict": "ELIGIBLE",
                "expected_violated_rules": [],
                "expected_satisfied_rules": [r["rule_type"] for r in rules],
                "ground_truth_derivation_notes": (
                    f"Candidate score of {score} exactly satisfies the minimum merit "
                    f"boundary cut-off of {cutoff} (GTE predicate). "
                    f"All secondary criteria satisfied."
                ),
            }
        )

    # -------------------------------------------------------------
    # Group 3: CUTOFF_BOUNDARY_FAIL (Cases 22 - 26)
    # -------------------------------------------------------------
    boundary_fail_specs = [
        (
            22,
            "UI_MBBS",
            "UI",
            "University of Ibadan",
            "Medicine and Surgery (MBBS)",
            "College of Medicine",
            279,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "A1", 1),
                ("Mathematics", "A1", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "A1", 1),
                ("Physics", "A1", 1),
            ],
            1,
            280,
        ),
        (
            23,
            "UNILAG_CS",
            "UNILAG",
            "University of Lagos",
            "Computer Science",
            "Faculty of Science",
            199,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "B2", 1),
                ("Chemistry", "B2", 1),
                ("Biology", "B2", 1),
            ],
            1,
            200,
        ),
        (
            24,
            "ABU_MECH",
            "ABU",
            "Ahmadu Bello University",
            "Mechanical Engineering",
            "Faculty of Engineering",
            209,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "C4", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "B2", 1),
                ("Chemistry", "B3", 1),
                ("Technical Drawing", "B2", 1),
            ],
            1,
            210,
        ),
        (
            25,
            "OAU_NURSING",
            "OAU",
            "Obafemi Awolowo University",
            "Nursing Science (B.N.Sc)",
            "Faculty of Basic Medical Sciences",
            239,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "B3", 1),
                ("Mathematics", "B2", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "B2", 1),
                ("Physics", "C4", 1),
            ],
            1,
            240,
        ),
        (
            26,
            "CU_ACCT",
            "CU",
            "Covenant University",
            "Accounting",
            "College of Management and Social Sciences",
            189,
            ["English Language", "Mathematics", "Economics", "Financial Accounting"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "B2", 1),
                ("Economics", "B2", 1),
                ("Financial Accounting", "A1", 1),
                ("Commerce", "B3", 1),
            ],
            1,
            190,
        ),
    ]

    for (
        c_num,
        p_key,
        i_code,
        i_name,
        p_name,
        f_name,
        score,
        subs,
        o_list,
        sits,
        cutoff,
    ) in boundary_fail_specs:
        rules = get_standard_rules(p_key, "VERIFIED")
        o_inputs = [
            {"subject": s, "grade": g, "sitting_number": sn, "exam_board": "WAEC"}
            for s, g, sn in o_list
        ]
        cases.append(
            {
                "case_id": f"CASE_{c_num:03d}",
                "benchmark_group": "CUTOFF_BOUNDARY_FAIL",
                "institution_code": i_code,
                "institution_name": i_name,
                "programme_name": p_name,
                "faculty_name": f_name,
                "policy_version_cycle": "2025/2026",
                "policy_source_type": "OFFICIALLY_CORROBORATED",
                "source_evidence_reference": rules[0]["source_citation"],
                "applicable_rules": rules,
                "candidate_credentials": {
                    "utme_score": score,
                    "utme_subjects": subs,
                    "olevel_results": o_inputs,
                    "sittings_count": sits,
                    "state_of_origin": "Osun",
                    "preferred_institution_type": "Federal" if i_code != "CU" else "Private",
                },
                "expected_verdict": "INELIGIBLE",
                "expected_violated_rules": ["UTME_SCORE"],
                "expected_satisfied_rules": [
                    "UTME_SUBJECTS",
                    "OLEVEL_COMPULSORY",
                    "OLEVEL_SITTINGS",
                ],
                "ground_truth_derivation_notes": (
                    f"Candidate score of {score} is strictly 1 mark below required cut-off of {cutoff}. "
                    f"Because RULE_{p_key}_SCORE is VERIFIED, candidate is definitively INELIGIBLE."
                ),
            }
        )

    # -------------------------------------------------------------
    # Group 4: SITTING_LIMIT_VIOLATION (Cases 27 - 31)
    # -------------------------------------------------------------
    sitting_violation_specs = [
        (
            27,
            "UI_MBBS",
            "UI",
            "University of Ibadan",
            "Medicine and Surgery (MBBS)",
            "College of Medicine",
            295,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "A1", 1),
                ("Mathematics", "B2", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "B3", 2),
                ("Physics", "B2", 2),
            ],
            2,
            1,
        ),
        (
            28,
            "OAU_NURSING",
            "OAU",
            "Obafemi Awolowo University",
            "Nursing Science (B.N.Sc)",
            "Faculty of Basic Medical Sciences",
            260,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "B3", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "B2", 2),
                ("Physics", "C4", 2),
            ],
            2,
            1,
        ),
        (
            29,
            "UI_MBBS",
            "UI",
            "University of Ibadan",
            "Medicine and Surgery (MBBS)",
            "College of Medicine",
            288,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "B3", 1),
                ("Mathematics", "A1", 1),
                ("Biology", "B2", 1),
                ("Chemistry", "A1", 2),
                ("Physics", "B3", 2),
            ],
            2,
            1,
        ),
        (
            30,
            "OAU_NURSING",
            "OAU",
            "Obafemi Awolowo University",
            "Nursing Science (B.N.Sc)",
            "Faculty of Basic Medical Sciences",
            252,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "A1", 1),
                ("Mathematics", "C4", 1),
                ("Biology", "B2", 1),
                ("Chemistry", "C4", 2),
                ("Physics", "B3", 2),
            ],
            2,
            1,
        ),
        (
            31,
            "UI_MBBS",
            "UI",
            "University of Ibadan",
            "Medicine and Surgery (MBBS)",
            "College of Medicine",
            305,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "A1", 1),
                ("Mathematics", "A1", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "A1", 2),
                ("Physics", "A1", 2),
            ],
            2,
            1,
        ),
    ]

    for (
        c_num,
        p_key,
        i_code,
        i_name,
        p_name,
        f_name,
        score,
        subs,
        o_list,
        sits,
        max_sits,
    ) in sitting_violation_specs:
        rules = get_standard_rules(p_key, "VERIFIED")
        o_inputs = [
            {
                "subject": s,
                "grade": g,
                "sitting_number": sn,
                "exam_board": "WAEC" if sn == 1 else "NECO",
            }
            for s, g, sn in o_list
        ]
        cases.append(
            {
                "case_id": f"CASE_{c_num:03d}",
                "benchmark_group": "SITTING_LIMIT_VIOLATION",
                "institution_code": i_code,
                "institution_name": i_name,
                "programme_name": p_name,
                "faculty_name": f_name,
                "policy_version_cycle": "2025/2026",
                "policy_source_type": "OFFICIALLY_CORROBORATED",
                "source_evidence_reference": rules[3]["source_citation"],
                "applicable_rules": rules,
                "candidate_credentials": {
                    "utme_score": score,
                    "utme_subjects": subs,
                    "olevel_results": o_inputs,
                    "sittings_count": sits,
                    "state_of_origin": "Oyo",
                    "preferred_institution_type": "Federal",
                },
                "expected_verdict": "INELIGIBLE",
                "expected_violated_rules": ["OLEVEL_SITTINGS"],
                "expected_satisfied_rules": ["UTME_SCORE", "UTME_SUBJECTS"],
                "ground_truth_derivation_notes": (
                    f"Candidate combined results across {sits} sittings, violating "
                    f"the statutory single-sitting requirement (max {max_sits}). "
                    f"Results in definitive INELIGIBLE verdict."
                ),
            }
        )

    # -------------------------------------------------------------
    # Group 5: UTME_SUBJECT_MISMATCH (Cases 32 - 36)
    # -------------------------------------------------------------
    subject_mismatch_specs = [
        (
            32,
            "UNILAG_CS",
            "UNILAG",
            "University of Lagos",
            "Computer Science",
            "Faculty of Science",
            230,
            [
                "English Language",
                "Mathematics",
                "Biology",
                "Agricultural Science",
            ],  # Missing Physics & Chemistry
            [
                ("English Language", "B2", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "B2", 1),
                ("Chemistry", "B2", 1),
                ("Biology", "B2", 1),
            ],
            1,
            "Missing compulsory UTME subjects: Physics, Chemistry",
        ),
        (
            33,
            "ABU_MECH",
            "ABU",
            "Ahmadu Bello University",
            "Mechanical Engineering",
            "Faculty of Engineering",
            225,
            ["English Language", "Mathematics", "Physics", "Geography"],  # Missing Chemistry
            [
                ("English Language", "C4", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "B2", 1),
                ("Chemistry", "B3", 1),
                ("Technical Drawing", "B2", 1),
            ],
            1,
            "Missing compulsory UTME subject: Chemistry",
        ),
        (
            34,
            "UI_MBBS",
            "UI",
            "University of Ibadan",
            "Medicine and Surgery (MBBS)",
            "College of Medicine",
            290,
            ["English Language", "Mathematics", "Physics", "Chemistry"],  # Missing Biology
            [
                ("English Language", "A1", 1),
                ("Mathematics", "A1", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "A1", 1),
                ("Physics", "A1", 1),
            ],
            1,
            "Missing compulsory UTME subject: Biology",
        ),
        (
            35,
            "CU_ACCT",
            "CU",
            "Covenant University",
            "Accounting",
            "College of Management and Social Sciences",
            210,
            [
                "English Language",
                "Government",
                "Christian Religious Studies",
                "Literature in English",
            ],  # Missing Math & Econ & Fin Acc
            [
                ("English Language", "B2", 1),
                ("Mathematics", "B2", 1),
                ("Economics", "B2", 1),
                ("Financial Accounting", "A1", 1),
                ("Commerce", "B3", 1),
            ],
            1,
            "Missing compulsory UTME subjects: Mathematics, Economics, Financial Accounting",
        ),
        (
            36,
            "OAU_NURSING",
            "OAU",
            "Obafemi Awolowo University",
            "Nursing Science (B.N.Sc)",
            "Faculty of Basic Medical Sciences",
            250,
            ["English Language", "Biology", "Physics", "Agricultural Science"],  # Missing Chemistry
            [
                ("English Language", "B2", 1),
                ("Mathematics", "B3", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "B2", 1),
                ("Physics", "C4", 1),
            ],
            1,
            "Missing compulsory UTME subject: Chemistry",
        ),
    ]

    for (
        c_num,
        p_key,
        i_code,
        i_name,
        p_name,
        f_name,
        score,
        subs,
        o_list,
        sits,
        reason,
    ) in subject_mismatch_specs:
        rules = get_standard_rules(p_key, "VERIFIED")
        o_inputs = [
            {"subject": s, "grade": g, "sitting_number": sn, "exam_board": "WAEC"}
            for s, g, sn in o_list
        ]
        cases.append(
            {
                "case_id": f"CASE_{c_num:03d}",
                "benchmark_group": "UTME_SUBJECT_MISMATCH",
                "institution_code": i_code,
                "institution_name": i_name,
                "programme_name": p_name,
                "faculty_name": f_name,
                "policy_version_cycle": "2025/2026",
                "policy_source_type": "OFFICIALLY_CORROBORATED",
                "source_evidence_reference": rules[1]["source_citation"],
                "applicable_rules": rules,
                "candidate_credentials": {
                    "utme_score": score,
                    "utme_subjects": subs,
                    "olevel_results": o_inputs,
                    "sittings_count": sits,
                    "state_of_origin": "Kaduna",
                    "preferred_institution_type": "Federal" if i_code != "CU" else "Private",
                },
                "expected_verdict": "INELIGIBLE",
                "expected_violated_rules": ["UTME_SUBJECTS"],
                "expected_satisfied_rules": ["UTME_SCORE", "OLEVEL_COMPULSORY", "OLEVEL_SITTINGS"],
                "ground_truth_derivation_notes": (
                    f"Candidate selected invalid UTME 4-subject combination. {reason}. Verdict: INELIGIBLE."
                ),
            }
        )

    # -------------------------------------------------------------
    # Group 6: OLEVEL_DEFICIENCY_COMPULSORY (Cases 37 - 41)
    # -------------------------------------------------------------
    olevel_deficiency_specs = [
        (
            37,
            "UNILAG_CS",
            "UNILAG",
            "University of Lagos",
            "Computer Science",
            "Faculty of Science",
            220,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "D7", 1),
                ("Physics", "B2", 1),
                ("Chemistry", "B2", 1),
                ("Biology", "B2", 1),
            ],
            1,
            "Mathematics grade D7 is below required minimum credit grade C6",
        ),
        (
            38,
            "UI_MBBS",
            "UI",
            "University of Ibadan",
            "Medicine and Surgery (MBBS)",
            "College of Medicine",
            285,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "E8", 1),
                ("Mathematics", "A1", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "A1", 1),
                ("Physics", "A1", 1),
            ],
            1,
            "English Language grade E8 is below required minimum credit grade C6",
        ),
        (
            39,
            "ABU_MECH",
            "ABU",
            "Ahmadu Bello University",
            "Mechanical Engineering",
            "Faculty of Engineering",
            220,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "C4", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "F9", 1),
                ("Chemistry", "B3", 1),
                ("Technical Drawing", "B2", 1),
            ],
            1,
            "Physics grade F9 is a fail grade",
        ),
        (
            40,
            "CU_ACCT",
            "CU",
            "Covenant University",
            "Accounting",
            "College of Management and Social Sciences",
            205,
            ["English Language", "Mathematics", "Economics", "Financial Accounting"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "B2", 1),
                ("Economics", "D7", 1),
                ("Financial Accounting", "A1", 1),
                ("Commerce", "B3", 1),
            ],
            1,
            "Economics grade D7 is below required credit pass",
        ),
        (
            41,
            "OAU_NURSING",
            "OAU",
            "Obafemi Awolowo University",
            "Nursing Science (B.N.Sc)",
            "Faculty of Basic Medical Sciences",
            248,
            ["English Language", "Biology", "Chemistry", "Physics"],
            [
                ("English Language", "B3", 1),
                ("Mathematics", "B2", 1),
                ("Biology", "A1", 1),
                ("Chemistry", "D7", 1),
                ("Physics", "C4", 1),
            ],
            1,
            "Chemistry grade D7 is below required credit pass",
        ),
    ]

    for (
        c_num,
        p_key,
        i_code,
        i_name,
        p_name,
        f_name,
        score,
        subs,
        o_list,
        sits,
        reason,
    ) in olevel_deficiency_specs:
        rules = get_standard_rules(p_key, "VERIFIED")
        o_inputs = [
            {"subject": s, "grade": g, "sitting_number": sn, "exam_board": "WAEC"}
            for s, g, sn in o_list
        ]
        cases.append(
            {
                "case_id": f"CASE_{c_num:03d}",
                "benchmark_group": "OLEVEL_DEFICIENCY_COMPULSORY",
                "institution_code": i_code,
                "institution_name": i_name,
                "programme_name": p_name,
                "faculty_name": f_name,
                "policy_version_cycle": "2025/2026",
                "policy_source_type": "OFFICIALLY_CORROBORATED",
                "source_evidence_reference": rules[2]["source_citation"],
                "applicable_rules": rules,
                "candidate_credentials": {
                    "utme_score": score,
                    "utme_subjects": subs,
                    "olevel_results": o_inputs,
                    "sittings_count": sits,
                    "state_of_origin": "Ogun",
                    "preferred_institution_type": "Federal" if i_code != "CU" else "Private",
                },
                "expected_verdict": "INELIGIBLE",
                "expected_violated_rules": ["OLEVEL_COMPULSORY"],
                "expected_satisfied_rules": ["UTME_SCORE", "UTME_SUBJECTS", "OLEVEL_SITTINGS"],
                "ground_truth_derivation_notes": (
                    f"Candidate failed compulsory O-Level prerequisite: {reason}. "
                    f"Rule is VERIFIED; expected verdict: INELIGIBLE."
                ),
            }
        )

    # -------------------------------------------------------------
    # Group 7: OLEVEL_DEFICIENCY_TOTAL_CREDITS (Cases 42 - 44)
    # -------------------------------------------------------------
    total_credit_specs = [
        (
            42,
            "UNILAG_CS",
            "UNILAG",
            "University of Lagos",
            "Computer Science",
            "Faculty of Science",
            220,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "B2", 1),
                ("Chemistry", "B2", 1),
            ],
            1,
            4,
        ),  # Only 4 subjects total
        (
            43,
            "ABU_MECH",
            "ABU",
            "Ahmadu Bello University",
            "Mechanical Engineering",
            "Faculty of Engineering",
            215,
            ["English Language", "Mathematics", "Physics", "Chemistry"],
            [
                ("English Language", "C4", 1),
                ("Mathematics", "A1", 1),
                ("Physics", "B2", 1),
                ("Chemistry", "B3", 1),
            ],
            1,
            4,
        ),
        (
            44,
            "CU_ACCT",
            "CU",
            "Covenant University",
            "Accounting",
            "College of Management and Social Sciences",
            200,
            ["English Language", "Mathematics", "Economics", "Financial Accounting"],
            [
                ("English Language", "B2", 1),
                ("Mathematics", "B2", 1),
                ("Economics", "B2", 1),
                ("Financial Accounting", "A1", 1),
            ],
            1,
            4,
        ),
    ]

    for (
        c_num,
        p_key,
        i_code,
        i_name,
        p_name,
        f_name,
        score,
        subs,
        o_list,
        sits,
        tot_creds,
    ) in total_credit_specs:
        rules = get_standard_rules(p_key, "VERIFIED")
        o_inputs = [
            {"subject": s, "grade": g, "sitting_number": sn, "exam_board": "WAEC"}
            for s, g, sn in o_list
        ]
        cases.append(
            {
                "case_id": f"CASE_{c_num:03d}",
                "benchmark_group": "OLEVEL_DEFICIENCY_TOTAL_CREDITS",
                "institution_code": i_code,
                "institution_name": i_name,
                "programme_name": p_name,
                "faculty_name": f_name,
                "policy_version_cycle": "2025/2026",
                "policy_source_type": "OFFICIALLY_CORROBORATED",
                "source_evidence_reference": rules[2]["source_citation"],
                "applicable_rules": rules,
                "candidate_credentials": {
                    "utme_score": score,
                    "utme_subjects": subs,
                    "olevel_results": o_inputs,
                    "sittings_count": sits,
                    "state_of_origin": "Delta",
                    "preferred_institution_type": "Federal" if i_code != "CU" else "Private",
                },
                "expected_verdict": "INELIGIBLE",
                "expected_violated_rules": ["OLEVEL_COMPULSORY"],
                "expected_satisfied_rules": ["UTME_SCORE", "UTME_SUBJECTS", "OLEVEL_SITTINGS"],
                "ground_truth_derivation_notes": (
                    f"Candidate achieved {tot_creds} credits, failing the statutory minimum requirement of 5 credits. "
                    f"Rule is VERIFIED; expected verdict: INELIGIBLE."
                ),
            }
        )

    # -------------------------------------------------------------
    # Group 8: INDETERMINATE_AWAITING_UTME (Cases 45 - 46)
    # -------------------------------------------------------------
    cases.append(
        {
            "case_id": "CASE_045",
            "benchmark_group": "INDETERMINATE_AWAITING_UTME",
            "institution_code": "UNILAG",
            "institution_name": "University of Lagos",
            "programme_name": "Computer Science",
            "faculty_name": "Faculty of Science",
            "policy_version_cycle": "2025/2026",
            "policy_source_type": "OFFICIALLY_CORROBORATED",
            "source_evidence_reference": "UNILAG Admissions Handbook 2025/2026 p. 45",
            "applicable_rules": get_standard_rules("UNILAG_CS", "VERIFIED"),
            "candidate_credentials": {
                "utme_score": None,  # Awaiting JAMB score release
                "utme_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
                "olevel_results": [
                    {
                        "subject": "English Language",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Mathematics",
                        "grade": "A1",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Physics",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Chemistry",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Biology",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                ],
                "sittings_count": 1,
                "state_of_origin": "Lagos",
                "preferred_institution_type": "Federal",
            },
            "expected_verdict": "INDETERMINATE",
            "expected_violated_rules": [],
            "expected_satisfied_rules": ["UTME_SUBJECTS", "OLEVEL_COMPULSORY", "OLEVEL_SITTINGS"],
            "ground_truth_derivation_notes": (
                "UTME score is missing (awaiting examination release). Under Kleene tri-state logic, "
                "missing prerequisite yields INDETERMINATE verdict."
            ),
        }
    )

    cases.append(
        {
            "case_id": "CASE_046",
            "benchmark_group": "INDETERMINATE_AWAITING_UTME",
            "institution_code": "UI",
            "institution_name": "University of Ibadan",
            "programme_name": "Medicine and Surgery (MBBS)",
            "faculty_name": "College of Medicine",
            "policy_version_cycle": "2025/2026",
            "policy_source_type": "OFFICIALLY_CORROBORATED",
            "source_evidence_reference": "UI College of Medicine Regulations p. 114",
            "applicable_rules": get_standard_rules("UI_MBBS", "VERIFIED"),
            "candidate_credentials": {
                "utme_score": None,
                "utme_subjects": ["English Language", "Biology", "Chemistry", "Physics"],
                "olevel_results": [
                    {
                        "subject": "English Language",
                        "grade": "A1",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Mathematics",
                        "grade": "A1",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Biology",
                        "grade": "A1",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Chemistry",
                        "grade": "A1",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Physics",
                        "grade": "A1",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                ],
                "sittings_count": 1,
                "state_of_origin": "Oyo",
                "preferred_institution_type": "Federal",
            },
            "expected_verdict": "INDETERMINATE",
            "expected_violated_rules": [],
            "expected_satisfied_rules": ["UTME_SUBJECTS", "OLEVEL_COMPULSORY", "OLEVEL_SITTINGS"],
            "ground_truth_derivation_notes": (
                "UTME score is missing. Cannot definitively verify against cut-off 280. Verdict: INDETERMINATE."
            ),
        }
    )

    # -------------------------------------------------------------
    # Group 9: INDETERMINATE_INCOMPLETE_OLEVEL (Cases 47 - 48)
    # -------------------------------------------------------------
    cases.append(
        {
            "case_id": "CASE_047",
            "benchmark_group": "INDETERMINATE_INCOMPLETE_OLEVEL",
            "institution_code": "OAU",
            "institution_name": "Obafemi Awolowo University",
            "programme_name": "Nursing Science (B.N.Sc)",
            "faculty_name": "Faculty of Basic Medical Sciences",
            "policy_version_cycle": "2025/2026",
            "policy_source_type": "OFFICIALLY_CORROBORATED",
            "source_evidence_reference": "OAU Faculty Guidelines p. 94",
            "applicable_rules": get_standard_rules("OAU_NURSING", "VERIFIED"),
            "candidate_credentials": {
                "utme_score": 255,
                "utme_subjects": ["English Language", "Biology", "Chemistry", "Physics"],
                "olevel_results": [],  # Awaiting WAEC release
                "sittings_count": 1,
                "state_of_origin": "Osun",
                "preferred_institution_type": "Federal",
            },
            "expected_verdict": "INDETERMINATE",
            "expected_violated_rules": [],
            "expected_satisfied_rules": ["UTME_SCORE", "UTME_SUBJECTS", "OLEVEL_SITTINGS"],
            "ground_truth_derivation_notes": (
                "O-Level examination credentials are completely absent (awaiting WAEC/NECO release). "
                "Engine cannot verify compulsory prerequisites. Verdict: INDETERMINATE."
            ),
        }
    )

    cases.append(
        {
            "case_id": "CASE_048",
            "benchmark_group": "INDETERMINATE_INCOMPLETE_OLEVEL",
            "institution_code": "CU",
            "institution_name": "Covenant University",
            "programme_name": "Accounting",
            "faculty_name": "College of Management and Social Sciences",
            "policy_version_cycle": "2025/2026",
            "policy_source_type": "OFFICIALLY_CORROBORATED",
            "source_evidence_reference": "Covenant University Prospectus p. 52",
            "applicable_rules": get_standard_rules("CU_ACCT", "VERIFIED"),
            "candidate_credentials": {
                "utme_score": 215,
                "utme_subjects": [
                    "English Language",
                    "Mathematics",
                ],  # Only 2 UTME subjects specified
                "olevel_results": [
                    {
                        "subject": "English Language",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Mathematics",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Economics",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Financial Accounting",
                        "grade": "A1",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Commerce",
                        "grade": "B3",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                ],
                "sittings_count": 1,
                "state_of_origin": "Ogun",
                "preferred_institution_type": "Private",
            },
            "expected_verdict": "INDETERMINATE",
            "expected_violated_rules": [],
            "expected_satisfied_rules": ["UTME_SCORE", "OLEVEL_COMPULSORY", "OLEVEL_SITTINGS"],
            "ground_truth_derivation_notes": (
                "UTME subject list contains only 2 subjects instead of statutory 4. "
                "Incomplete input yields INDETERMINATE."
            ),
        }
    )

    # -------------------------------------------------------------
    # Group 10: UNVERIFIED_POLICY_COVERAGE (Cases 49 - 50)
    # -------------------------------------------------------------
    provisional_rules = get_standard_rules("UNILAG_CS", "PROVISIONAL")
    cases.append(
        {
            "case_id": "CASE_049",
            "benchmark_group": "UNVERIFIED_POLICY_COVERAGE",
            "institution_code": "UNILAG",
            "institution_name": "University of Lagos",
            "programme_name": "Computer Science (Provisional Rules)",
            "faculty_name": "Faculty of Science",
            "policy_version_cycle": "2025/2026",
            "policy_source_type": "CONTROLLED_SYNTHETIC_FIXTURE",
            "source_evidence_reference": "Controlled Test Fixture — Unverified Policy Policy Guard Check",
            "applicable_rules": provisional_rules,
            "candidate_credentials": {
                "utme_score": 230,
                "utme_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
                "olevel_results": [
                    {
                        "subject": "English Language",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Mathematics",
                        "grade": "A1",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Physics",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Chemistry",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Biology",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                ],
                "sittings_count": 1,
                "state_of_origin": "Lagos",
                "preferred_institution_type": "Federal",
            },
            "expected_verdict": "INDETERMINATE",
            "expected_violated_rules": [],
            "expected_satisfied_rules": [
                "UTME_SCORE",
                "UTME_SUBJECTS",
                "OLEVEL_COMPULSORY",
                "OLEVEL_SITTINGS",
            ],
            "ground_truth_derivation_notes": (
                "Controlled test fixture: Candidate profile satisfies all numerical and subject conditions, "
                "but the underlying policy rules are marked PROVISIONAL. In accordance with authoritative "
                "evaluation governance, system must communicate uncertainty (INDETERMINATE) rather than claim "
                "definitive eligibility against unverified policies."
            ),
        }
    )

    unsupported_rules = list(get_standard_rules("ABU_MECH", "VERIFIED"))
    unsupported_rules.append(
        {
            "id": 305,
            "rule_code": "RULE_ABU_MECH_CUSTOM_UNSUPPORTED",
            "rule_type": "SPECIAL_WAIVER",
            "description": "Unverified regional concession rule without primary publication corroboration",
            "source_citation": "Unofficial Web Forum Post 2025",
            "source_page": None,
            "verification_status": "UNSUPPORTED",
            "condition": {"concession": "engineering_waiver"},
        }
    )
    cases.append(
        {
            "case_id": "CASE_050",
            "benchmark_group": "UNVERIFIED_POLICY_COVERAGE",
            "institution_code": "ABU",
            "institution_name": "Ahmadu Bello University",
            "programme_name": "Mechanical Engineering (Unsupported Rule Included)",
            "faculty_name": "Faculty of Engineering",
            "policy_version_cycle": "2025/2026",
            "policy_source_type": "CONTROLLED_SYNTHETIC_FIXTURE",
            "source_evidence_reference": "Controlled Test Fixture — Unsupported Rule Non-Authoritative Check",
            "applicable_rules": unsupported_rules,
            "candidate_credentials": {
                "utme_score": 240,
                "utme_subjects": ["English Language", "Mathematics", "Physics", "Chemistry"],
                "olevel_results": [
                    {
                        "subject": "English Language",
                        "grade": "B3",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Mathematics",
                        "grade": "A1",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Physics",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Chemistry",
                        "grade": "B2",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                    {
                        "subject": "Technical Drawing",
                        "grade": "B3",
                        "sitting_number": 1,
                        "exam_board": "WAEC",
                    },
                ],
                "sittings_count": 1,
                "state_of_origin": "Kaduna",
                "preferred_institution_type": "Federal",
            },
            "expected_verdict": "INDETERMINATE",
            "expected_violated_rules": [],
            "expected_satisfied_rules": [
                "UTME_SCORE",
                "UTME_SUBJECTS",
                "OLEVEL_COMPULSORY",
                "OLEVEL_SITTINGS",
            ],
            "ground_truth_derivation_notes": (
                "Controlled test fixture: Candidate satisfies all verified criteria, but policy "
                "version contains an UNSUPPORTED rule. The engine correctly treats unsupported rules "
                "as non-authoritative / indeterminate, yielding an overall INDETERMINATE verdict "
                "communicating policy incompleteness."
            ),
        }
    )

    return cases


def main():
    cases = build_candidate_cases()
    assert len(cases) == 50, f"Expected 50 cases, got {len(cases)}"

    # Tally outcomes
    verdict_counts = {}
    for c in cases:
        v = c["expected_verdict"]
        verdict_counts[v] = verdict_counts.get(v, 0) + 1

    dataset = {
        "dataset_metadata": {
            "dataset_id": "EXP02_CANDIDATE_BENCHMARK_50",
            "version": "1.0.0-reconciled",
            "created_date": "2026-11-07",
            "description": (
                "Authoritative 50-case candidate admission benchmark across 5 institutions and 5 disciplines, "
                "with ground-truth Kleene tri-state verdicts and constraint failure expectations calculated "
                "independently of DSS software."
            ),
            "total_cases": len(cases),
            "verdict_distribution": verdict_counts,
        },
        "cases": cases,
    }

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(dataset, f, indent=2, ensure_ascii=False)

    print(f"[BENCHMARK] Successfully generated {len(cases)} cases -> {OUTPUT_PATH}")
    print(f"[BENCHMARK] Verdict distribution: {verdict_counts}")


if __name__ == "__main__":
    main()
