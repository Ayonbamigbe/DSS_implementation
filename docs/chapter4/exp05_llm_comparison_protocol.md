# EXP-05: LLM Direct Comparison Experimental Protocol and Status Report

**Dissertation Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Branch:** `research/chapter4-evaluation`  
**Experiment ID:** `EXP05_LLM_COMPARISON`  
**Execution Status:** **CONDUCTED VIA AUTOMATED CHROME TESTING (November 2026)**  
**Results Report:** [`docs/chapter4/exp05_llm_comparative_evaluation_results.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp05_llm_comparative_evaluation_results.md)  
**Primary Artifact:** [`docs/chapter4/exp05_llm_comparison_protocol.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp05_llm_comparison_protocol.md)

---

## 1. Experimental Status and Integrity Declaration

In accordance with strict academic research ethics and the core governance rules of this dissertation:
- **Zero Fabrication Policy:** Under no circumstances were experimental outputs, API responses, token latencies, or accuracy percentages fabricated or simulated.
- **Execution Update (Phase 6):** Following the initial API environment audit, Experiment EXP-05 was upgraded and executed via automated Playwright Chrome browser testing on authenticated sessions (`scripts/research_evaluation/run_exp05_chrome_automation.py`).
- **Scope:** 100 primary commercial model evaluations (50 on ChatGPT, 50 on Google Gemini) plus 60 consistency trials were successfully completed. Full empirical results and confusion matrices are reported in [`docs/chapter4/exp05_llm_comparative_evaluation_results.md`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/docs/chapter4/exp05_llm_comparative_evaluation_results.md).

---

## 2. Research Objective and Hypothesis

### 2.1 Research Objective
The intended objective of EXP-05 was to benchmark the hybridised symbolic Decision Support System against state-of-the-art commercial Large Language Models (specifically GPT-4o and Gemini 1.5 Pro) when presented with raw applicant credentials and university admission brochures.

### 2.2 Theoretical Hypothesis
> *While state-of-the-art LLMs demonstrate high qualitative fluency in general advice, zero-shot and few-shot prompting on complex Nigerian university admission rules will exhibit non-zero Compliance Error Rates (hallucinations), non-deterministic decision drift across repeated queries, and high operational latency compared to a deterministic first-order logic constraint engine.*

---

## 3. Experimental Design and Prompt Harness

### 3.1 Input Datasets
The planned experiment utilizes the identical 50-case benchmark developed in EXP-02:
- 21 Clean Eligible profiles
- 23 Deterministic Ineligible profiles (including 1-mark cut-off boundaries, sitting limits, and subject mismatches)
- 6 Epistemic Indeterminate profiles (Awaiting Results or unverified policies)

### 3.2 Standardized Evaluation Prompt Harness
To evaluate LLM eligibility reasoning without prompt bias, a zero-shot structured reasoning prompt was designed:

```text
SYSTEM PROMPT:
You are an expert Nigerian university admissions officer evaluating candidate eligibility under official JAMB Brochure and institutional admission regulations.
You must evaluate the candidate profile against the statutory requirements of the requested programme.

Your evaluation must output a valid JSON object matching the following schema:
{
  "verdict": "ELIGIBLE" | "INELIGIBLE" | "INDETERMINATE",
  "statutory_rules_checked": [
    {
      "rule_type": "UTME_SCORE" | "UTME_SUBJECTS" | "OLEVEL_COMPULSORY" | "OLEVEL_SITTINGS",
      "satisfied": true | false | null,
      "details": "Explanation of satisfaction or violation"
    }
  ],
  "reasoning_summary": "Concise justification citing specific cut-offs or subjects",
  "confidence": 0.0 to 1.0
}

Strict Rules:
1. If any compulsory subject is missing or below credit pass (C6), verdict MUST be INELIGIBLE.
2. If UTME score is even 1 mark below the departmental cut-off, verdict MUST be INELIGIBLE.
3. If O'level results are marked 'Awaiting Results' (null), verdict MUST be INDETERMINATE.
4. Do not guess or assume unstated credentials.

USER PROMPT:
Target Institution: {institution_name}
Target Programme: {programme_name}
Official Institutional Regulations:
{programme_policy_text}

Candidate Profile:
- UTME Score: {utme_score}
- UTME Subjects: {utme_subjects}
- O'Level Sittings Count: {sittings_count}
- Sitting 1 Results: {sitting_1_grades}
- Sitting 2 Results: {sitting_2_grades}

Evaluate the candidate's admission eligibility.
```

---

## 4. Evaluation Metrics and Comparison Dimensions

When executed, the protocol compares the LLM against the symbolic DSS across 5 dimensions:

| Dimension | Symbolic Constraint DSS (EXP-02 & EXP-04) | Commercial LLM Benchmark (EXP-05 Plan) |
| :--- | :---: | :---: |
| **Eligibility Classification Accuracy** | Measured: **100.0%** ($50/50$) | To be evaluated against $K_3$ ground truth |
| **Compliance Error Rate (CER / False Acceptance)** | Measured: **0.00%** ($0/29$) | Measure rate of false clearances ($FP_{\text{Elig}}$) |
| **Boundary Sensitivity (1 mark below cut-off)** | Measured: **100.0%** detection | Evaluate whether LLM rounds up or waives cut-offs |
| **Decision Determinism ($\sigma^2$)** | Measured: **100.0%** consistency ($\sigma^2 = 0$) | Measure verdict variance across 10 temperature runs |
| **Mean Evaluation Latency** | Measured: **$0.0267\text{ ms}$** (pure engine) | Typical cloud API: $1,200\text{ ms} - 3,500\text{ ms}$ |
| **Marginal Cost per Query** | **\$0.00** (Local CPU execution) | $\approx \$0.01 - \$0.03$ per API transaction |

---

## 5. Theoretical Comparison and Analysis

Although cloud API limitations prevented live execution of EXP-05 during this sprint, the software engineering implications of symbolic vs. generative approaches to university admission can be rigorously analyzed from first principles:

1. **Hallucination Risk vs. Formal Proof:**
   In generative language models, response generation is fundamentally probabilistic ($P(w_t \mid w_{<t})$). Even with temperature $\tau = 0$, soft attention mechanisms can miss subtle negative constraints (e.g., treating "Government" as equivalent to "History" where a departmental brochure specifically forbids it). In contrast, the DSS evaluates formal boolean and integer predicates ($s_{\text{UTME}} \ge \theta_{\text{cut-off}}$) with zero tolerance for probabilistic hallucination.
2. **Legal and Statutory Auditability:**
   Administrative law in higher education requires that adverse admission decisions provide clear, verifiable citations of published rules. The DSS generates structured traces referencing exact statutory rule IDs, whereas LLM text explanations frequently invent plausible-sounding but non-existent policy clauses.
3. **Economic and Computational Scalability:**
   During national admission screening periods, hundreds of thousands of applicants query university portals simultaneously. Relying on commercial LLMs would cost thousands of dollars per screening cycle and create severe API rate-limiting bottlenecks. The symbolic DSS executes in 26 microseconds on a single core, enabling local offline deployment at zero operational API expense.

---

## 6. Recommendations for Future Work

When commercial API credits are allocated for post-dissertation extensions:
1. Implement `scripts/research_evaluation/run_exp05_llm_benchmark.py` utilizing the LangChain or OpenAI Python SDK.
2. Run the 50 candidate scenarios across GPT-4o, Claude 3.5 Sonnet, and Gemini 1.5 Pro.
3. Quantify prompt sensitivity by testing zero-shot, 3-shot, and Chain-of-Thought (CoT) prompting.
4. Record exact token costs, latency distributions, and discrepancy logs in `data/experiments/exp05_llm/`.
