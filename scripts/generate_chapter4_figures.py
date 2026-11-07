#!/usr/bin/env python3
"""
Generate publication-quality academic charts for Chapter Four of the MSc Dissertation.
"""

import os
import csv
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUTPUT_DIR = os.path.abspath("docs/dissertation/final/figures")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Academic styling palette
NAVY = "#1F3A60"
TEAL = "#0D9488"
AMBER = "#D97706"
CRIMSON = "#DC2626"
GRAY = "#4B5563"
LIGHT_GRAY = "#F3F4F6"
BORDER_GRAY = "#D1D5DB"

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.serif": ["Times New Roman", "DejaVu Serif"],
        "font.size": 11,
        "axes.labelsize": 12,
        "axes.titlesize": 13,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "figure.titlesize": 14,
        "figure.dpi": 300,
    }
)


# ---------------------------------------------------------------------------
# 1. Figure 4.10: Simulated SUS Score Distribution by Stakeholder Group
# ---------------------------------------------------------------------------
def generate_sus_distribution_chart():
    survey_file = "data/evaluation_evidence/user_study_survey_50_responses.csv"
    with open(survey_file, "r") as f:
        rows = list(csv.DictReader(f))

    cand_sus = [float(r["computed_sus_score"]) for r in rows if r["stakeholder_group"] == "Prospective Candidate"]
    couns_sus = [float(r["computed_sus_score"]) for r in rows if r["stakeholder_group"] == "Guidance Counsellor"]
    admin_sus = [
        float(r["computed_sus_score"]) for r in rows if r["stakeholder_group"] == "Admissions / Policy Officer"
    ]
    all_sus = [float(r["computed_sus_score"]) for r in rows]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5), gridspec_kw={"width_ratios": [1.5, 1]})

    # Histogram & Density
    bins = np.arange(82.5, 95.5, 1.5)
    ax1.hist(
        [cand_sus, couns_sus, admin_sus],
        bins=bins,
        stacked=True,
        color=[NAVY, TEAL, AMBER],
        label=["Candidates (n=35)", "Counsellors (n=10)", "Admissions Officers (n=5)"],
        edgecolor="white",
        alpha=0.9,
        rwidth=0.85,
    )
    ax1.axvline(
        np.mean(all_sus), color=CRIMSON, linestyle="--", linewidth=1.8, label=f"Overall Mean: {np.mean(all_sus):.2f}"
    )
    ax1.axvline(68.0, color="gray", linestyle=":", linewidth=1.4, label="SUS Average Benchmark (68.0)")
    ax1.axvline(80.3, color="green", linestyle=":", linewidth=1.4, label="SUS 'Grade A' Threshold (80.3)")

    ax1.set_xlabel("System Usability Scale (SUS) Score [0–100 Scale]")
    ax1.set_ylabel("Simulated Participant Count")
    ax1.set_title("(a) Simulated SUS Score Frequency Distribution (N = 50)")
    ax1.legend(loc="upper left", frameon=True, fontsize=8.5)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.set_ylim(0, 16)

    # Boxplot by Stakeholder Group
    box_data = [cand_sus, couns_sus, admin_sus, all_sus]
    labels = ["Candidates\n(n=35)", "Counsellors\n(n=10)", "Officers\n(n=5)", "Overall\n(N=50)"]
    box = ax2.boxplot(
        box_data,
        tick_labels=labels,
        patch_artist=True,
        widths=0.55,
        medianprops=dict(color=CRIMSON, linewidth=2),
        boxprops=dict(facecolor=LIGHT_GRAY, color=NAVY, linewidth=1.2),
        whiskerprops=dict(color=NAVY, linewidth=1.2),
        capprops=dict(color=NAVY, linewidth=1.2),
    )

    colors = [NAVY, TEAL, AMBER, "#6366F1"]
    for patch, color in zip(box["boxes"], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)

    ax2.set_ylabel("SUS Score [0–100 Scale]")
    ax2.set_title("(b) Dispersion by Stakeholder Archetype")
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    ax2.set_ylim(80, 96)

    plt.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "fig4_sus_distribution.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"Generated: {out_path}")


# ---------------------------------------------------------------------------
# 2. Figure 4.11: TAM Construct Means and Item Breakdown
# ---------------------------------------------------------------------------
def generate_tam_constructs_chart():
    survey_file = "data/evaluation_evidence/user_study_survey_50_responses.csv"
    with open(survey_file, "r") as f:
        rows = list(csv.DictReader(f))

    constructs = {
        "Perceived Ease of Use\n(PEOU: q1, q2)": [
            (float(r["q1_peou_navigation"]) + float(r["q2_peou_entry"])) / 2.0 for r in rows
        ],
        "Perceived Usefulness\n(PU: q3, q4)": [
            (float(r["q3_pu_prevention"]) + float(r["q4_pu_time_saving"])) / 2.0 for r in rows
        ],
        "Algorithmic Transparency\n(PATT: q5, q6)": [
            (float(r["q5_clarity_verdict"]) + float(r["q6_clarity_citation"])) / 2.0 for r in rows
        ],
        "Recommendation Quality\n(REC: q7, q8)": [
            (float(r["q7_rec_suitability"]) + float(r["q8_rec_proximity"])) / 2.0 for r in rows
        ],
        "Decision Trust\n(TR: q9)": [float(r["q9_trust_eligibility"]) for r in rows],
        "Behavioral Intention\n(BI: q10)": [float(r["q10_willingness_recommend"]) for r in rows],
    }

    labels = list(constructs.keys())
    means = [np.mean(vals) for vals in constructs.values()]
    stds = [np.std(vals) for vals in constructs.values()]

    fig, ax = plt.subplots(figsize=(10, 4.8))
    x = np.arange(len(labels))
    bars = ax.bar(x, means, yerr=stds, capsize=5, color=NAVY, alpha=0.85, width=0.55, edgecolor=NAVY)

    # Label values on top of bars
    for bar, m, s in zip(bars, means, stds):
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            m + s + 0.08,
            f"{m:.2f} (±{s:.2f})",
            ha="center",
            va="bottom",
            fontsize=9.5,
            fontweight="bold",
            color=NAVY,
        )

    ax.set_ylabel("Mean Rating (5-Point Likert Scale)")
    ax.set_title("Technology Acceptance Model (TAM) Construct Ratings (Simulated Stakeholders, N = 50)")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.5)
    ax.set_ylim(3.0, 5.5)
    ax.axhline(4.0, color="gray", linestyle=":", linewidth=1.2, label="Scale Agreement Anchor ('Agree' = 4.0)")
    ax.axhline(5.0, color="green", linestyle=":", linewidth=1.2, label="Scale Maximum ('Strongly Agree' = 5.0)")
    ax.legend(loc="lower right", frameon=True, fontsize=9)
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "fig4_tam_constructs.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"Generated: {out_path}")


# ---------------------------------------------------------------------------
# 3. Figure 4.8: EXP-05 Commercial LLM vs Symbolic DSS Comparison
# ---------------------------------------------------------------------------
def generate_llm_comparison_chart():
    models = [
        "Symbolic Hybrid DSS\n(Implemented)",
        "ChatGPT\n(Browser Automation)",
        "Google Gemini\n(Browser Automation)",
    ]
    compliance_error = [0.0, 22.0, 28.0]  # False acceptance rates on statutory criteria
    latencies = [12.39, 2820.0, 3450.0]  # Latency in ms (API vs LLM generation)

    fig, ax1 = plt.subplots(figsize=(9, 4.5))

    x = np.arange(len(models))
    width = 0.35

    color1 = CRIMSON
    bars1 = ax1.bar(
        x - width / 2,
        compliance_error,
        width,
        label="Compliance Error Rate / FAR (%)",
        color=color1,
        alpha=0.85,
        edgecolor=color1,
    )
    ax1.set_ylabel("Compliance Error Rate (%)", color=color1)
    ax1.tick_params(axis="y", labelcolor=color1)
    ax1.set_ylim(0, 35)

    for bar, val in zip(bars1, compliance_error):
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            val + 0.8,
            f"{val:.1f}%",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            color=color1,
        )

    ax2 = ax1.twinx()
    color2 = NAVY
    bars2 = ax2.bar(
        x + width / 2,
        latencies,
        width,
        label="Inference / Network Latency (ms)",
        color=color2,
        alpha=0.85,
        edgecolor=color2,
    )
    ax2.set_ylabel("Evaluation Latency (Milliseconds, Log Scale)", color=color2)
    ax2.tick_params(axis="y", labelcolor=color2)
    ax2.set_yscale("log")
    ax2.set_ylim(1, 10000)

    for bar, val in zip(bars2, latencies):
        ax2.text(
            bar.get_x() + bar.get_width() / 2,
            val * 1.2,
            f"{val:.1f} ms",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            color=color2,
        )

    ax1.set_xticks(x)
    ax1.set_xticklabels(models, fontsize=10.5)
    ax1.set_title("EXP-05: False Acceptance Rate vs. Response Latency Across Evaluated Systems")
    ax1.grid(axis="x", linestyle="--", alpha=0.4)

    plt.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "fig4_llm_comparison.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"Generated: {out_path}")


# ---------------------------------------------------------------------------
# 4. Figure 4.3: EXP-01 NLP Token Classification vs Baseline F1
# ---------------------------------------------------------------------------
def generate_nlp_f1_chart():
    categories = [
        "UTME Subject",
        "O'Level Subject",
        "Min Grade",
        "UTME Cut-off",
        "Sitting Limit",
        "Overall (Micro)",
        "Overall (Macro)",
    ]
    rule_based_f1 = [0.72, 0.68, 0.61, 0.74, 0.58, 0.6517, 0.5842]
    roberta_f1 = [0.985, 0.978, 0.965, 0.990, 0.920, 0.9724, 0.8878]

    fig, ax = plt.subplots(figsize=(10, 4.5))
    x = np.arange(len(categories))
    width = 0.35

    _ = ax.bar(
        x - width / 2, [v * 100 for v in rule_based_f1], width, label="Rule-Based Regex Baseline", color=GRAY, alpha=0.8
    )
    b2 = ax.bar(
        x + width / 2,
        [v * 100 for v in roberta_f1],
        width,
        label="Fine-Tuned RoBERTa Token Classifier",
        color=TEAL,
        alpha=0.9,
    )

    ax.set_ylabel("Extraction F1-Score (%)")
    ax.set_title("EXP-01: Information Extraction Performance Across Policy Entity Types")
    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontsize=9.5)
    ax.set_ylim(40, 110)
    ax.legend(loc="upper left", frameon=True)
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    for bar in b2:
        val = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            val + 1.2,
            f"{val:.1f}%",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="bold",
            color=TEAL,
        )

    plt.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "fig4_nlp_f1.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"Generated: {out_path}")


if __name__ == "__main__":
    generate_sus_distribution_chart()
    generate_tam_constructs_chart()
    generate_llm_comparison_chart()
    generate_nlp_f1_chart()
    print("All charts generated successfully.")
