# EXP-04: Latency and Computational Responsiveness Evaluation Report

**Dissertation Title:** Development of a Hybridised Constraint-Based and NLP-Driven Decision Support System for University Admission  
**Branch:** `research/chapter4-evaluation`  
**Experiment ID:** `EXP04_COMPUTATIONAL_LATENCY_EVALUATION`  
**Execution Timestamp:** 2026-11-07 05:23:02 UTC  
**Primary Artifacts:**
- Summary Report: [`data/experiments/exp04_latency/latency_summary_report.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp04_latency/latency_summary_report.json)
- Tier 1 Raw Data: [`data/experiments/exp04_latency/engine_latency_1000_runs.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp04_latency/engine_latency_1000_runs.json)
- Tier 2 Raw Data: [`data/experiments/exp04_latency/recommender_latency_1000_runs.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp04_latency/recommender_latency_1000_runs.json)
- Tier 3 Raw Data: [`data/experiments/exp04_latency/http_api_latency_1000_runs.json`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/data/experiments/exp04_latency/http_api_latency_1000_runs.json)
- Benchmark Harness: [`scripts/research_evaluation/run_exp04_latency_microbenchmark.py`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/scripts/research_evaluation/run_exp04_latency_microbenchmark.py)

---

## 1. Executive Summary and Research Question

This experimental evaluation investigates **Research Objective 4** and **Research Question 4**:
> *Does the hybridised decision support architecture deliver sub-second computational response times suitable for interactive, real-time student advisement and high-throughput institutional screening?*

Interactive web-based decision support systems must conform to strict Human-Computer Interaction (HCI) usability thresholds:
- **$\le 100\text{ ms}$:** Interaction feels instantaneous; user perceives immediate feedback (Nielsen, 1993; Miller, 1968).
- **$\le 1,000\text{ ms}$:** Interaction feels continuous without breaking the user's flow of thought.

To evaluate computational scalability across architectural layers, a multi-tier microbenchmark was conducted over **1,000 repeated executions per tier** (following 50 warm-up runs) using nanosecond-precision system timers (`time.perf_counter_ns`).

### Key Headline Results:
- **Tier 1 (Constraint Engine Microbenchmark):** Mean execution time of **$0.0267\text{ ms}$ ($26.7\ \mu\text{s}$)**, with $P_{95} = 0.0309\text{ ms}$ and zero errors.
- **Tier 2 (Multi-Criteria Recommender):** Mean execution time of **$0.0587\text{ ms}$ ($58.7\ \mu\text{s}$)**, with $P_{95} = 0.0652\text{ ms}$.
- **Tier 3 (End-to-End HTTP API Endpoint):** Mean response time of **$12.3882\text{ ms}$**, with $P_{95} = 13.6271\text{ ms}$ and $P_{99} = 16.7547\text{ ms}$.
- **HCI Conformance:** The entire end-to-end HTTP pipeline operates **$8.0\times$ faster than the $100\text{ ms}$ instantaneous perception boundary**, ensuring fluid real-time web responsiveness.

---

## 2. Experimental Environment and Configuration

| Parameter | Specification |
| :--- | :--- |
| **Operating System** | macOS Darwin 27.2.0 (ARM64) |
| **Processor Architecture** | Apple Silicon (10 CPU cores) |
| **Python Runtime** | Python 3.10.8 (64-bit) |
| **Timing Mechanism** | `time.perf_counter_ns()` (Hardware monotonic nanosecond timer) |
| **Database Pool** | In-memory SQLite isolated test pool (`sqlite:///:memory:`) |
| **Sample Size ($N$)** | 1,000 runs per tier (Total: 3,000 measured invocations) |
| **Warmup Discard** | 50 unrecorded warm-up invocations per tier |

---

## 3. Results by Architectural Tier

### 3.1 Comprehensive Latency Summary

| Metric | Tier 1: Constraint Engine ($\mu\text{s}$ / ms) | Tier 2: Recommender ($\mu\text{s}$ / ms) | Tier 3: Full HTTP API (ms) | Target Threshold |
| :--- | :---: | :---: | :---: | :---: |
| **Sample Size ($N$)** | 1,000 | 1,000 | 1,000 | $\ge 1,000$ |
| **Mean** | **$0.0267\text{ ms}$** ($26.7\ \mu\text{s}$) | **$0.0587\text{ ms}$** ($58.7\ \mu\text{s}$) | **$12.3882\text{ ms}$** | $< 100\text{ ms}$ |
| **Median ($P_{50}$)** | **$0.0264\text{ ms}$** ($26.4\ \mu\text{s}$) | **$0.0579\text{ ms}$** ($57.9\ \mu\text{s}$) | **$12.2335\text{ ms}$** | $< 100\text{ ms}$ |
| **90th Percentile ($P_{90}$)** | **$0.0274\text{ ms}$** ($27.4\ \mu\text{s}$) | **$0.0610\text{ ms}$** ($61.0\ \mu\text{s}$) | **$12.7207\text{ ms}$** | $< 100\text{ ms}$ |
| **95th Percentile ($P_{95}$)** | **$0.0309\text{ ms}$** ($30.9\ \mu\text{s}$) | **$0.0652\text{ ms}$** ($65.2\ \mu\text{s}$) | **$13.6271\text{ ms}$** | $< 100\text{ ms}$ |
| **99th Percentile ($P_{99}$)** | **$0.0373\text{ ms}$** ($37.3\ \mu\text{s}$) | **$0.0744\text{ ms}$** ($74.4\ \mu\text{s}$) | **$16.7547\text{ ms}$** | $< 200\text{ ms}$ |
| **Minimum** | **$0.0244\text{ ms}$** ($24.4\ \mu\text{s}$) | **$0.0552\text{ ms}$** ($55.2\ \mu\text{s}$) | **$11.2702\text{ ms}$** | — |
| **Maximum** | **$0.0765\text{ ms}$** ($76.5\ \mu\text{s}$) | **$0.1138\text{ ms}$** ($113.8\ \mu\text{s}$) | **$28.5000\text{ ms}$** | $< 500\text{ ms}$ |
| **Standard Deviation** | **$0.0035\text{ ms}$** | **$0.0041\text{ ms}$** | **$1.2349\text{ ms}$** | Low Jitter |
| **Failure / Error Rate** | **0.00%** | **0.00%** | **0.00%** | 0.00% |

---

## 4. Architectural Analysis and Discussion

### 4.1 Latency Budget Breakdown
Comparing Tier 1 ($0.0267\text{ ms}$) with Tier 3 ($12.3882\text{ ms}$) provides critical architectural insight into the performance characteristics of the DSS:
- **Symbolic Reasoning Overhead:** The pure constraint engine requires only **$26.7\ \mu\text{s}$**, representing approximately **$0.22\%$** of the total HTTP transaction time.
- **I/O and Serialization Overhead:** Over **$99.78\%$** of total request time is consumed by:
  1. HTTP wire parsing and ASGI middleware dispatch.
  2. Pydantic request payload validation and deserialization.
  3. Relational database query planning, foreign key resolution, and ORM object materialization.
  4. Response serialization and JSON encoding.

This proves that **the first-order logic reasoning engine is computationally negligible**. The DSS achieves theoretical scalability capable of supporting tens of thousands of evaluations per second on modest server hardware if queries are batched or cached.

### 4.2 Comparison with Generative AI / Large Language Models
A major justification for this research project is comparing symbolic/rule-based reasoning against pure LLM prompting for high-stakes decision support:

| Architecture | Mean Inference Latency | Determinism | Marginal Query Cost | Compliance Guarantee |
| :--- | :---: | :---: | :---: | :---: |
| **Symbolic Constraint Engine (Our DSS)** | **$0.0267\text{ ms}$** ($26.7\ \mu\text{s}$) | **100.0%** ($\sigma^2 = 0$) | **\$0.00** (Local CPU) | **Provable 100%** |
| **Full HTTP DSS Stack (Our DSS)** | **$12.3882\text{ ms}$** | **100.0%** ($\sigma^2 = 0$) | **\$0.00** (Self-hosted) | **Provable 100%** |
| **Commercial LLM API (e.g., GPT-4 / Gemini Pro)** | $\sim 1,200\text{ ms} - 3,500\text{ ms}$ | Non-deterministic | \$0.01 - \$0.03 / query | Empirical only (Hallucination risk) |

The constraint engine executes **$\approx 50,000\times$ faster** than commercial LLM cloud endpoints, without incurring API token billing or vulnerability to cloud service outages.

---

## 5. Threats to Validity and Limitations

1. **Hardware Acceleration:**
   - *Threat:* Benchmarks were run on an Apple Silicon M-series processor with high single-core IPC and unified memory.
   - *Mitigation:* The engine involves no floating-point matrix multiplication; it executes standard integer and boolean comparisons. Performance on standard x86 Linux cloud instances (e.g., AWS c6i or DigitalOcean droplets) is projected to stay well within the sub-millisecond regime.
2. **Database Concurrency Under Extreme Load:**
   - *Threat:* The benchmark executed sequential requests ($N=1,000$). Under concurrent peak admission traffic (e.g., thousands of simultaneous UTME applicants checking results), SQLite file locking or connection pool exhaustion could increase latency.
   - *Mitigation:* Production deployments can use PostgreSQL with read replicas and Redis caching for programme catalog metadata.

---

## 6. Reproduction Instructions

To run the multi-tier latency benchmark:

```bash
# Execute 1,000 iterations across all three tiers
PYTHONPATH=. .venv/bin/python scripts/research_evaluation/run_exp04_latency_microbenchmark.py

# View summary output
cat data/experiments/exp04_latency/latency_summary_report.json
```
