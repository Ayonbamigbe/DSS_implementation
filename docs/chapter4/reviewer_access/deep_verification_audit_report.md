# Deep official-source verification audit: all 50 passages / 147 admission rules

**Research date:** 7 November 2026  
**Repository:** `Ayonbamigbe/DSS_implementation`, branch `research/chapter4-evaluation`  
**Basis:** Version `1.1.0-working-reconciled` (50 original draft passages; 147 reference rule objects).  
**Scope:** Document discovery, public-source accessibility research, and preliminary rule-by-rule corroboration. **Not independent human annotation/expert approval.**

## Deliverables
- `deep_source_verification_50.csv`: every EX_001–EX_050 with university, programme, 1–3 official URLs, publication year, relevant programme section/page, rule-status codes, exact discrepancies and remaining gaps.
- `deep_rule_verification_147.csv`: each existing reference rule (147 total), its structured value, evidence classification, source URL, and review status.
- `researched_official_source_catalog.csv`: 28 official source entries; source/year/access status. **Source URL being real does not establish that every requirement is correct or current.**

## Outcome

**All 50 passages were assessed, but zero were marked independently expert-approved.** Five passages have some official evidence for each of their **existing** structured rules, but this does **not** establish verbatim accuracy, complete rule coverage, correct admission-cycle provenance, or comprehensive expert verification.

| Passage-level assessment | Count |
|---|---:|
| Only partial support | 24 |
| At least one rule contradicted by a same-cycle official source | 9 |
| Conflict with older or undated official requirements | 11 |
| Other-cycle-only institutional material | 1 |
| Some official support found for each currently encoded rule (not necessarily 2025-specific) | 5 |
| **Total** | **50** |

| Individual rule evidence classification | Count |
|---|---:|
| Supported by a programme-specific 2025 publication | 8 |
| Supported by a general 2025 institutional rule | 14 |
| Official programme documentation but applicability to 2025 unconfirmed | 25 |
| Partial support / incompletely formalised | 11 |
| Contradicted by same-cycle primary publication | 12 |
| Conflict with older or undated institution source | 16 |
| No direct support for the exact assertion | 58 |
| Only a different admission-cycle publication found | 1 |
| Rule misclassified or redundant | 2 |
| **Total** | **147** |

**Interpretation:** 22 of 147 draft rules have specifically identified 2025-era primary-source support, though none has independent expert approval. Twenty-eight publications/official sources were catalogued, but some are inaccessible, undated, historical, or dynamic; the source catalog labels such limitations. This is **not** a 22-rule final gold standard: the source/subject associations and complete rule objects still require researcher sign-off.

## Key directly examined source publications and material discrepancies

1. **UNILAG:** Official 2025/26 programme-requirements PDF (28 pages) directly enumerates Medicine & Surgery, Physiotherapy, Electrical/Electronic Engineering, Computer Science, Law, Accounting, Architecture, Building, and Political Science. Several draft entries require correction of elective options and sitting limits; the subject tables do not imply the draft's numerical *raw UTME* cut-offs.  
   https://unilag.edu.ng/wp-content/uploads/2025/05/2025-2026-Admission-Requirement-New-UPDATED.pdf
2. **ABU:** Academic Affairs / Registrar 20-page programme-requirements PDF covers Pharmacy, Mechanical/Chemical Engineering, Agriculture, Veterinary Medicine, Law and Business disciplines. The issuing year is not established as 2025/26, so 2025 cycle applicability must be established independently. Draft Mechanical Engineering Chemistry substitution, Agricultural Science Chemistry grade concession, and overly restrictive Business/Law rules conflict with this publication.  
   https://portal.abu.edu.ng/requirement/new_abu_admissions_requirements.pdf
3. **OAU:** Official programme requirements are identifiable in a **2023** 23-page PDF. Nursing UTME subjects and credits, Engineering, Demography, and Law can be compared with its tables, but it cannot by itself certify 2025/26 admission cycle or departmental cut-offs.  
   https://oauife.edu.ng/wp-content/uploads/2023/05/OAU-ILE-IFE-Admission-Requiremants-into-Part-1-and-DE-for-Faculties-1.pdf
4. **UI:** An institutional programme requirements page supports discipline-specific subject combinations and exceptions (year of publication unclear); UI 2025/26 admission notice supports general entry rules including the College of Medicine / Pharmacy single-sitting provision. Its 2025 cut-off PDF is **aggregate merit screening**, not raw UTME /400.  
   https://ui.edu.ng/content/advertisement-course-requirements  
   https://ui.edu.ng/news/post-utme-direct-entry-screening-prospective-candidates-20252026-admission-exercise  
   https://admissions.ui.edu.ng/uploadedfilefolder/2025-26_UI_admission_cutoff_marks.pdf
5. **UNN:** Departmental pages give specific Electronic Engineering and Mass Communication requirements. Mass Communication requires a **Mathematics pass**; it should not automatically be labelled a compulsory Mathematics **credit**. Year-specific 2025 thresholds remain unsubstantiated.  
   https://engineering.unn.edu.ng/electronic-engineering-admission-requirements/  
   https://masscomm.unn.edu.ng/admission-requirement/
6. **Covenant:** Petroleum Engineering official page requires English, Mathematics, Physics, Chemistry **and one of** Further Mathematics, Biology, or Technical Drawing; the draft formalisation omits the fifth-subject choice. Current pages' 2025/26 policy versions are not established; the available 2026 prospectus is not proof of 2025 rules.  
   https://pet.covenantuniversity.edu.ng/index.php/study/program
7. **BUKAT:** 2025 Radiography score of **190**, against draft **220** (EX_010).  
   https://mybuk2.buk.edu.ng/bukat2025/eligibility.php
8. **FUT Minna:** 2025/26 Telecommunications Engineering score **170**, against draft **190** (EX_019).  
   https://eportal.futminna.edu.ng/upase_screening/cut_off_new22.html
9. **JAMB:** National 2025/26 university minimum score **150**, not 140 as EX_036; qualifying age is **16 by 30 September 2025** instead of 31 August (the draft age rule itself omits its deadline). National screening minimum is **not** an individual programme's entry cutoff.  
   https://www.jamb.gov.ng/Bulletin/2025/JAMBulletin_14-07-2025.pdf  
   https://jamb.gov.ng/FAQ
10. **UNIBEN:** Medicine and Banking/Finance official programme pages surfaced in public search but direct-open timed out in the audit environment. Treat as **unresolved accessibility**, not independently verified programme evidence.  
    https://medicine.uniben.edu/entry-requirements/  
    https://mgtsci.uniben.edu/banking-and-finance/

## Extra annotation problems

- Some draft passages describe more conditions than they formally encode. See `extraction_coverage_warning` in the 50-case CSV: the warning column flags 20 cases, for example EX_039, EX_040, EX_041–EX_050. An officially supported prose statement does not equal a complete machine-readable reference rule.
- Citation page numbers in the draft often correspond to invented/unavailable prospectuses. **Do not retain those numbers** as a reference to newly discovered PDFs; use the actual printed/PDF page from the new source, and identify which it is.
- Certain programme names or minimum scores have changed between cycles, while the corpus assumes 2025/26. Do not silently substitute a 2023 or 2026 requirement into a 2025/26 row.
- The JAMB IBASS eligibility checker is interactive/dynamic; it can corroborate some current requirements when manually operated, but is not itself a year-stamped archived PDF excerpt.
- The UNILAG, ABU, OAU, JAMB and UI PDFs were examined via rendered page screenshots where the browsing environment permitted. No bulk PDF documents were saved inside this private repository; only source URLs and findings are recorded.

## What the researcher needs to do for academically defensible EXP-01

1. For each proposed verified rule, open the official source, inspect the **actual** programme row or policy clause and save the evidence location plus real reviewer sign-off in the separate research-review dataset.
2. Remove or correct contradicted rules; reformalise elective options, admission year, sitting constraints, score scale, and omitted rules. A `rule status = supported by general 2025 rule` does not establish other parts of that example.
3. Freeze a **new versioned** source-corrected corpus. Do not change `nlp_policy_corpus_v1_1_working.json` or silently overwrite the earlier pilot prediction files.
4. Retrain/evaluate only under an explicit leakage-safe protocol appropriate for the **verified subset size**. It may be too small for reliable NER generalisation; say so explicitly and keep the 50-passage results as exploratory.
5. In the dissertation, call the process `researcher-led official-source corroboration`. Expert-approved/adjudicated status needs an actual qualified reviewer; none is recorded in this exercise.

**Bottom line:** This is a comprehensive passage-by-passage **source investigation**, not 50 fully verified primary-source examples. Multiple original rules are contradicted and most exact programme-specific 2025 claims remain unsubstantiated. The matrix makes the gaps explicit rather than inventing missing proof.
