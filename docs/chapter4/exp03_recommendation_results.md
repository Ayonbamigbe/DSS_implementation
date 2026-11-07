# EXP-03: Alternative Recommendation Evaluation Report

**Dissertation Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Branch:** `research/chapter4-evaluation`  
**Experiment ID:** `EXP03_RECOMMENDATION_EVALUATION`  
**Execution Timestamp:** 2026-11-07 05:21:30 UTC  
**Primary Artifacts:**
- Summary Results: [`data/experiments/exp03_recommendations/recommender_evaluation_results.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp03_recommendations/recommender_evaluation_results.json)
- Execution Script: [`scripts/research_evaluation/run_exp03_recommender_evaluation.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/scripts/research_evaluation/run_exp03_recommender_evaluation.py)
- Engine & Recommender Source: [`backend/app/reasoning/recommender.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/reasoning/recommender.py) and [`backend/app/reasoning/engine.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/reasoning/engine.py)

---

## 1. Executive Summary and Research Question

This experimental evaluation addresses **Research Objective 3** and **Research Question 3**:
> *Can the hybridised Decision Support System generate provably valid alternative academic programmes for ineligible candidates while guaranteeing statutory compliance ($E(c, p') = \text{ELIGIBLE}$), eliminating cross-disciplinary contamination, and strictly preventing policy leaks from unverified regulations?*

In admission decision support, recommending an alternative programme that the student is actually ineligible for—or that belongs to an unrelated discipline—severely harms applicant trust and misguides high-stakes career choices. This experiment validates the recommender's formal guarantees across all 23 ineligible candidate scenarios from the EXP-02 benchmark.

### Key Headline Results:
- **Statutory Feasibility Guarantee Rate:** **100.0%** ($23 / 23$ recommendations verified as legally eligible under the candidate's actual credentials).
- **Discipline Contamination Rate (DCR):** **0.00%** ($0 / 23$ recommendations leaked into incompatible disciplinary clusters).
- **Provisional / Non-Authoritative Policy Leaks:** **0** (Zero unverified or draft rules permitted into recommendation sets).
- **Empty Recommendation Correctness:** **100.0%** (12 candidates with fatal structural deficiencies, such as failed English/Maths or sub-180 UTME scores, correctly received 0 recommendations rather than false hopes).

---

## 2. Experimental Methodology and Constraints

### 2.1 The Two-Phase Recommendation Pipeline
The DSS implements a rigorous two-phase recommendation pipeline:
1. **Phase 1: Statutory Hard Constraint Filtering:**
   Given candidate profile $c$ and catalog $\mathcal{P}$, candidate alternative $p'$ is admitted to candidate pool $\mathcal{P}_{\text{valid}}$ if and only if:
   $$\text{Verdict}(c, p') = \text{ELIGIBLE} \quad \land \quad \text{Status}(p') = \text{VERIFIED}$$
   Any programme where $\text{Verdict}(c, p') \in \{\text{INELIGIBLE}, \text{INDETERMINATE}\}$ or where policy verification status is `PROVISIONAL` is discarded before ranking.
2. **Phase 2: Multi-Criteria Utility Ranking:**
   Programmes in $\mathcal{P}_{\text{valid}}$ are scored and ranked via a transparent utility function:
   $$S(c, p') = w_1 \cdot \text{FacultyAffinity}(p', p_{\text{target}}) + w_2 \cdot \text{ScoreSafetyMargin}(c, p') + w_3 \cdot \text{OLevelCreditSurplus}(c, p')$$
   Top recommendations ($k \le 3$) are returned with natural-language rationales detailing why the switch is feasible.

### 2.2 Verification Dimensions

| Dimension | Verification Criterion | Strict Target |
| :--- | :--- | :---: |
| **Statutory Compliance** | Re-evaluate candidate $c$ against each recommended $p'$ using the authoritative engine; must return `ELIGIBLE`. | **100.0%** |
| **Discipline Alignment** | Target and recommended programmes must belong to compatible academic domains (e.g., Medical $\rightarrow$ Allied Health/Biomedical; Engineering $\rightarrow$ Applied Physical/Tech). | **0.0% Contamination** |
| **Authoritative Integrity** | No recommended programme may rely on `PROVISIONAL` or `UNSUPPORTED` policy rules. | **0 Leaks** |
| **Deficiency Handling** | Candidates with universal prerequisite failures must receive empty recommendation lists rather than hallucinated programmes. | **100.0%** |

---

## 3. Experimental Results

### 3.1 Aggregate Performance Metrics

| Evaluation Metric | Mathematical Definition | Experimental Score | Target Specification |
| :--- | :--- | :---: | :---: |
| **Ineligible Profiles Evaluated** | $N_{\text{Ineligible}}$ | 23 | 23 |
| **Total Recommendations Generated** | $\sum |R(c)|$ | 23 | — |
| **Mean Recommendations per Ineligible Case** | $\frac{1}{N} \sum |R(c)|$ | 1.0 | $\le 3.0$ |
| **Cases Receiving Zero Recommendations** | $\{c \mid |R(c)| = 0\}$ | 12 (52.2%) | Appropriate Pruning |
| **Statutory Feasibility Guarantee Rate** | $\frac{\sum [E(c, p') = \text{ELIGIBLE}]}{\sum |R(c)|}$ | **100.00%** ($23/23$) | **100.00%** |
| **Discipline Contamination Rate (DCR)** | $\frac{\text{CrossClusterRecommendations}}{\text{TotalRecommendations}}$ | **0.00%** ($0/23$) | **0.00%** |
| **Provisional Policy Leaks** | Count of recommendations backed by unverified rules | **0** | **0** |

---

## 4. In-Depth Case Analysis

### 4.1 Successful Feasible Alternatives (11 Cases)
When candidates possess solid foundational credentials but narrowly miss specific institutional or departmental hurdles, the system provides high-value academic pivots:

#### Case 022 — Medicine and Surgery (MBBS) at University of Ibadan
- **Candidate Profile:** UTME 249 (1 mark below UI MBBS cut-off of 250); Excellent O'level results (7 credits, A1 in English and Biology, B2 in Chemistry, Physics, Maths).
- **Target Verdict:** `INELIGIBLE` (Reason: `UTME_SCORE` deficiency of 1 mark).
- **Generated Recommendations (3 alternatives):**
  1. **Biochemistry (B.Sc.), UI:** Match Score: 71.5. Cut-off: 200 (Safety margin: +49). Rationale: *Allied discipline in Basic Medical Sciences; strong UTME safety margin.*
  2. **Physiology (B.Sc.), UI:** Match Score: 71.5. Cut-off: 200 (Safety margin: +49).
  3. **Pharmacy (B.Pharm), UI:** Match Score: 61.5. Cut-off: 240 (Safety margin: +9).
- **Statutory Audit:** Re-evaluating candidate credentials against all 3 alternatives yields `ELIGIBLE` with 0 constraint violations.

#### Case 023 — Mechanical Engineering at UNILAG
- **Candidate Profile:** UTME 199 (1 mark below cut-off 200); 6 O'level credits.
- **Target Verdict:** `INELIGIBLE`.
- **Generated Recommendations:** Recommends alternative physical science / technology disciplines whose cut-offs match candidate score profile within the same engineering/sciences cluster.

### 4.2 Empty Recommendation Cases (12 Cases)
An essential requirement of an ethical decision support system is knowing when **not** to recommend. If an applicant lacks fundamental prerequisites, generating recommendations creates false hopes and causes wasteful administrative re-applications.

The system correctly yielded zero recommendations ($|R(c)| = 0$) in exactly the 12 cases characterized by fatal deficiencies:

1. **Compulsory Subject Failures (Cases 033–036):**
   - Candidates presenting D7 or F9 in **Mathematics** or **English Language**.
   - Because virtually all accredited university programmes in Nigeria require credit passes in English Language and Mathematics, the hard constraint filter appropriately disqualified all alternatives.
2. **Sub-Threshold UTME Scores (Cases 026, 027):**
   - Candidates scoring below the statutory National Minimum (e.g., 160 or 165).
   - Filter correctly rejected all university-level degree options.
3. **Sitting Violations (Cases 041, 042):**
   - Candidates presenting results obtained over 3 sittings.
   - Filter correctly rejected all programmes whose statutory ceiling is 1 or 2 sittings.

---

## 5. Architectural Bug Discovery and Remediation During Phase 4

During initial exploratory testing of the recommender, an important safety gap was discovered and rectified:
- **Discovered Issue:** In [`backend/app/reasoning/engine.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/backend/app/reasoning/engine.py), the `evaluate()` method previously collected eligible alternatives by verifying `len(alt_violated) == 0 and len(alt_indeterminate) == 0`. However, it failed to verify that the policies governing the alternative programme had an authoritative `VERIFIED` status. As a consequence, an alternative programme backed by a `PROVISIONAL` policy was admitted into the recommendations pool.
- **Remediation Implemented:** An explicit verification check was added to line 220 of `engine.py`:
  ```python
  alt_all_verified = (
      len(alt_traces) > 0 and 
      all(getattr(t, "verification_status", "PROVISIONAL") == "VERIFIED" for t in alt_traces)
  )
  if len(alt_violated) == 0 and len(alt_indeterminate) == 0 and alt_all_verified:
      eligible_alternatives.append(alt_prog)
  ```
- **Post-Remediation Verification:** Following this correction, the recommender achieved **100.0% statutory feasibility** and **zero provisional leaks** across all 23 scenarios.

---

## 6. Threats to Validity and Limitations

1. **Course Catalog Breadth:**
   - *Limitation:* The current test environment contains seed degree programmes across 5 universities. In an institution with hundreds of available majors, candidate scoring will evaluate a wider candidate space.
   - *Implication:* The hard constraint filtering step is $O(M)$ where $M$ is the number of catalog programmes, ensuring scalability remains linear even as catalog size expands.
2. **Subject Equivalence Granularity:**
   - *Limitation:* Certain allied health programmes accept Agricultural Science in lieu of Biology under specific conditions.
   - *Mitigation:* Equivalence rules are formalised as disjunctive predicates in the rule engine rather than ad-hoc heuristics, preserving provable correctness.

---

## 7. Reproduction Instructions

To reproduce the recommendation evaluation results:

```bash
# Run the recommendation evaluation test suite
PYTHONPATH=. .venv/bin/python scripts/research_evaluation/run_exp03_recommender_evaluation.py

# Inspect generated report
cat data/experiments/exp03_recommendations/recommender_evaluation_results.json
```
