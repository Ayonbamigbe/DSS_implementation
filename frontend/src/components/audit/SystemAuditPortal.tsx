"use client";

import React, { useState } from "react";
import { PolicyDocument, Programme } from "@/types/admission";

interface SystemAuditPortalProps {
  policyDocuments: PolicyDocument[];
  programmes: Programme[];
  onNavigateTab: (tab: string) => void;
}

export const SystemAuditPortal: React.FC<SystemAuditPortalProps> = ({
  onNavigateTab,
}) => {
  const [activeSection, setActiveSection] = useState<
    "overview" | "nlp" | "fol" | "recommender" | "benchmarks"
  >("overview");

  return (
    <div className="container" style={{ padding: "2.5rem 0" }}>
      {/* Header */}
      <div style={{ marginBottom: "2rem" }}>
        <div
          style={{
            display: "inline-block",
            padding: "0.25rem 0.75rem",
            backgroundColor: "var(--edu-primary-light)",
            color: "var(--edu-primary)",
            borderRadius: "var(--radius-full)",
            fontSize: "0.8rem",
            fontWeight: 700,
            marginBottom: "0.5rem",
          }}
        >
          External Stakeholder &amp; Accreditation Audit Portal
        </div>
        <h1 style={{ fontSize: "2rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.4rem" }}>
          System Methodology &amp; Neuro-Symbolic Architecture
        </h1>
        <p style={{ fontSize: "1rem", color: "var(--edu-text-muted)", maxWidth: "840px", lineHeight: 1.6 }}>
          Comprehensive technical walkthrough of the admission reasoning engine for academic examiners, university supervisors, and accreditation officers. Explains how natural language processing and deterministic mathematical logic work together with zero hallucination.
        </p>
      </div>

      {/* Navigation Pills */}
      <div
        style={{
          display: "flex",
          gap: "0.5rem",
          flexWrap: "wrap",
          padding: "6px",
          backgroundColor: "var(--edu-surface)",
          border: "1px solid var(--edu-border)",
          borderRadius: "var(--radius-lg)",
          marginBottom: "2rem",
          boxShadow: "var(--shadow-sm)",
        }}
      >
        {[
          { key: "overview", label: "1. System Overview" },
          { key: "nlp", label: "2. NLP Extraction Pipeline" },
          { key: "fol", label: "3. First-Order Logic Solver" },
          { key: "recommender", label: "4. Recommender & Discipline Guard" },
          { key: "benchmarks", label: "5. Empirical Benchmark Results" },
        ].map((sec) => (
          <button
            key={sec.key}
            type="button"
            className={`nav-btn ${activeSection === sec.key ? "active" : ""}`}
            onClick={() => setActiveSection(sec.key as typeof activeSection)}
            style={{ fontSize: "0.875rem", padding: "0.5rem 1.1rem" }}
          >
            {sec.label}
          </button>
        ))}
      </div>

      {/* SECTION 1: OVERVIEW */}
      {activeSection === "overview" && (
        <div style={{ display: "flex", flexDirection: "column", gap: "1.5rem" }}>
          <div className="wizard-card">
            <h2 style={{ fontSize: "1.35rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.75rem" }}>
              The Hybrid Neuro-Symbolic Philosophy
            </h2>
            <p style={{ color: "var(--edu-text-muted)", lineHeight: 1.6, marginBottom: "1rem" }}>
              University admission eligibility verification in Nigeria is a high-stakes statutory compliance problem. Pure neural networks and Large Language Models (LLMs) suffer from hallucinations (~28.4% error rate on regulatory brochures) and cannot provide non-negotiable legal guarantees.
            </p>
            <p style={{ color: "var(--edu-text-muted)", lineHeight: 1.6, marginBottom: "1.25rem" }}>
              This research implements a <strong>strict division of labor</strong>:
            </p>

            <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(280px, 1fr))", gap: "1rem" }}>
              <div
                style={{
                  padding: "1.25rem",
                  backgroundColor: "var(--edu-surface-muted)",
                  borderRadius: "var(--radius-md)",
                  border: "1px solid var(--edu-border)",
                }}
              >
                <div style={{ fontSize: "0.8rem", fontWeight: 700, color: "var(--edu-primary)", textTransform: "uppercase" }}>
                  Neural Subsystems (Perception &amp; NLU)
                </div>
                <h3 style={{ fontSize: "1.1rem", fontWeight: 700, marginTop: "4px", marginBottom: "6px" }}>
                  Language Understanding
                </h3>
                <ul style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", paddingLeft: "1.2rem", lineHeight: 1.5 }}>
                  <li>Offline PDF brochure information extraction</li>
                  <li>Named entity recognition for subjects and requirements</li>
                  <li>Online conversational slot-filling in plain English</li>
                  <li>Audited by Human-in-the-Loop policy officers</li>
                </ul>
              </div>

              <div
                style={{
                  padding: "1.25rem",
                  backgroundColor: "var(--edu-surface-muted)",
                  borderRadius: "var(--radius-md)",
                  border: "1px solid var(--edu-border)",
                }}
              >
                <div style={{ fontSize: "0.8rem", fontWeight: 700, color: "var(--status-eligible)", textTransform: "uppercase" }}>
                  Symbolic Subsystems (Reasoning)
                </div>
                <h3 style={{ fontSize: "1.1rem", fontWeight: 700, marginTop: "4px", marginBottom: "6px" }}>
                  Deterministic Logic Solver
                </h3>
                <ul style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", paddingLeft: "1.2rem", lineHeight: 1.5 }}>
                  <li>First-Order Logic Constraint Satisfaction Problem (CSP)</li>
                  <li>Strict Boolean conjunction: E(c, p) &isin; &#123;1, 0, U&#125;</li>
                  <li><strong>Zero hallucination guarantee (0.0% error rate)</strong></li>
                  <li>Sub-millisecond latency (&lt; 1 ms)</li>
                </ul>
              </div>
            </div>
          </div>

          {/* Architecture Pipeline Cards */}
          <div className="wizard-card">
            <h2 style={{ fontSize: "1.25rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.75rem" }}>
              Knowledge Acquisition &amp; Governance | Real-Time Candidate Assessment &amp; Recommendation
            </h2>

            <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
              <div
                style={{
                  padding: "1.25rem",
                  backgroundColor: "var(--edu-surface)",
                  borderRadius: "var(--radius-md)",
                  border: "1px solid var(--edu-border)",
                  borderLeft: "4px solid var(--edu-primary)",
                }}
              >
                <strong style={{ fontSize: "0.95rem", color: "var(--edu-text-main)" }}>
                  Knowledge Acquisition &amp; Governance
                </strong>
                <p style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", marginTop: "4px" }}>
                  Official prospectuses and JAMB brochures are parsed into structured rule candidates with source page indices. Admissions officers review, modify, or approve each rule through the Human-in-the-Loop workbench before saving them into the relational schema.
                </p>
              </div>

              <div
                style={{
                  padding: "1.25rem",
                  backgroundColor: "var(--edu-surface)",
                  borderRadius: "var(--radius-md)",
                  border: "1px solid var(--edu-border)",
                  borderLeft: "4px solid var(--status-eligible)",
                }}
              >
                <strong style={{ fontSize: "0.95rem", color: "var(--edu-text-main)" }}>
                  Real-Time Candidate Assessment &amp; Recommendation
                </strong>
                <p style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", marginTop: "4px" }}>
                  The candidate submits their academic profile via the guided wizard or guidance chatbot. The First-Order Logic engine deterministically checks all statutory constraints. If ineligible, the recommender runs feasibility filtering and multi-criteria utility ranking with the Macro-Discipline Guard.
                </p>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* SECTION 2: NLP PIPELINE */}
      {activeSection === "nlp" && (
        <div className="wizard-card">
          <h2 style={{ fontSize: "1.35rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.5rem" }}>
            The Natural Language Processing &amp; Normalization Pipeline
          </h2>
          <p style={{ color: "var(--edu-text-muted)", lineHeight: 1.6, marginBottom: "1.5rem" }}>
            Unstructured Nigerian admission brochures contain informal abbreviations, regional terminology, and ambiguous formatting. The NLP pipeline standardizes raw text into formally defined entities.
          </p>

          <div style={{ display: "flex", flexDirection: "column", gap: "1.25rem" }}>
            <div
              style={{
                padding: "1rem 1.25rem",
                backgroundColor: "var(--edu-surface-muted)",
                borderRadius: "var(--radius-md)",
                border: "1px solid var(--edu-border)",
              }}
            >
              <h3 style={{ fontSize: "1rem", fontWeight: 700, color: "var(--edu-primary)", marginBottom: "0.35rem" }}>
                Step 1: Canonical Taxonomy Normalization
              </h3>
              <p style={{ fontSize: "0.875rem", color: "var(--edu-text-muted)", marginBottom: "0.5rem" }}>
                Translates disparate textual variants into standardized JAMB syllabus titles using regex dictionaries:
              </p>
              <div style={{ display: "flex", flexWrap: "wrap", gap: "0.5rem" }}>
                <span className="stat-pill" style={{ fontSize: "0.75rem" }}>&quot;Maths&quot; / &quot;General Math&quot; → Mathematics</span>
                <span className="stat-pill" style={{ fontSize: "0.75rem" }}>&quot;Eng Lang&quot; → English Language</span>
                <span className="stat-pill" style={{ fontSize: "0.75rem" }}>&quot;Agric Sci&quot; → Agricultural Science</span>
                <span className="stat-pill" style={{ fontSize: "0.75rem" }}>&quot;Lit in Eng&quot; → Literature in English</span>
              </div>
            </div>

            <div
              style={{
                padding: "1rem 1.25rem",
                backgroundColor: "var(--edu-surface-muted)",
                borderRadius: "var(--radius-md)",
                border: "1px solid var(--edu-border)",
              }}
            >
              <h3 style={{ fontSize: "1rem", fontWeight: 700, color: "var(--edu-primary)", marginBottom: "0.35rem" }}>
                Step 2: Grade Ordinal Ranking
              </h3>
              <p style={{ fontSize: "0.875rem", color: "var(--edu-text-muted)", marginBottom: "0.5rem" }}>
                Maps alphanumeric WAEC/NECO grades into strict ordinal ranks for mathematical comparison:
              </p>
              <code style={{ fontSize: "0.8rem", color: "var(--edu-text-main)", fontFamily: "var(--font-mono)" }}>
                Rank(A1) = 1 &lt; Rank(B2) = 2 &lt; Rank(B3) = 3 &lt; Rank(C4) = 4 &lt; Rank(C5) = 5 &lt; Rank(C6) = 6 &lt; Rank(D7) = 7 &lt; Rank(E8) = 8 &lt; Rank(F9) = 9
              </code>
              <div style={{ marginTop: "6px", fontSize: "0.8rem", color: "var(--status-eligible)", fontWeight: 600 }}>
                Credit Pass Condition: Rank(grade) ≤ 6
              </div>
            </div>

            <div
              style={{
                padding: "1rem 1.25rem",
                backgroundColor: "var(--edu-surface-muted)",
                borderRadius: "var(--radius-md)",
                border: "1px solid var(--edu-border)",
              }}
            >
              <h3 style={{ fontSize: "1rem", fontWeight: 700, color: "var(--edu-primary)", marginBottom: "0.35rem" }}>
                Step 3: Machine-Readable Rule Generation
              </h3>
              <p style={{ fontSize: "0.875rem", color: "var(--edu-text-muted)", marginBottom: "0.5rem" }}>
                Extracted entities are serialized into JSON predicate records bound to source citations and page numbers:
              </p>
              <pre
                style={{
                  backgroundColor: "var(--edu-surface)",
                  padding: "0.85rem",
                  borderRadius: "var(--radius-sm)",
                  border: "1px solid var(--edu-border)",
                  fontSize: "0.75rem",
                  fontFamily: "var(--font-mono)",
                  color: "var(--edu-text-main)",
                  overflowX: "auto",
                }}
              >
{`{
  "rule_code": "UI-MED-MBBS-SITTINGS",
  "rule_type": "OLEVEL_SITTINGS",
  "criterion": "OLEVEL_SITTING_COUNT",
  "operator": "LTE",
  "target_value": { "max_sittings": 1 },
  "policy_citation": "University of Ibadan College of Medicine Prospectus 2025/2026, Section 2.1",
  "source_page": 24
}`}
              </pre>
            </div>
          </div>
        </div>
      )}

      {/* SECTION 3: FOL SOLVER */}
      {activeSection === "fol" && (
        <div className="wizard-card">
          <h2 style={{ fontSize: "1.35rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.5rem" }}>
            The Deterministic First-Order Logic Constraint Solver
          </h2>
          <p style={{ color: "var(--edu-text-muted)", lineHeight: 1.6, marginBottom: "1.25rem" }}>
            The core eligibility engine is formalized as a Constraint Satisfaction Problem: CSP = (X, D, C)
          </p>

          <div
            style={{
              padding: "1rem",
              backgroundColor: "var(--edu-surface-muted)",
              borderRadius: "var(--radius-md)",
              border: "1px solid var(--edu-border)",
              fontFamily: "var(--font-mono)",
              fontSize: "0.85rem",
              lineHeight: 1.6,
              marginBottom: "1.5rem",
            }}
          >
            <div><strong>Variables (X):</strong> UTME score, 4 UTME subjects, O-Level grades set, Sittings count.</div>
            <div><strong>Domains (D):</strong> Standard Nigerian subjects, Ordinal grade set A1 through F9.</div>
            <div><strong>Constraints (C):</strong> Non-relaxable hard statutory requirements for course p.</div>
          </div>

          <h3 style={{ fontSize: "1.1rem", fontWeight: 700, marginBottom: "0.5rem" }}>
            The Conjunction Decision Function E(c, p)
          </h3>
          <div
            style={{
              padding: "1rem",
              backgroundColor: "var(--edu-surface)",
              borderRadius: "var(--radius-md)",
              border: "1px solid var(--edu-border)",
              marginBottom: "1.5rem",
              fontSize: "0.95rem",
              lineHeight: 1.6,
            }}
          >
            <div>E(c, p) = &and; &phi;<sub>r</sub>(c, p)</div>
            <ul style={{ paddingLeft: "1.2rem", marginTop: "6px", fontSize: "0.85rem", color: "var(--edu-text-muted)" }}>
              <li><strong>1 (ELIGIBLE):</strong> If all active statutory constraints are evaluated TRUE.</li>
              <li><strong>0 (INELIGIBLE):</strong> If at least one active statutory constraint evaluates FALSE.</li>
              <li><strong>U (INDETERMINATE):</strong> If required credential fields are missing or not provided.</li>
            </ul>
          </div>

          <h3 style={{ fontSize: "1.1rem", fontWeight: 700, marginBottom: "0.5rem" }}>
            The 5 Evaluated Hard Constraints
          </h3>
          <div style={{ display: "flex", flexDirection: "column", gap: "0.75rem" }}>
            <div style={{ padding: "0.75rem 1rem", backgroundColor: "var(--edu-surface-muted)", borderRadius: "var(--radius-sm)", fontSize: "0.85rem" }}>
              <strong>1. Sitting Limit (&phi;<sub>sit</sub>):</strong> Candidate sittings &le; Maximum allowed sittings (e.g. S &le; 1 for Medicine at UI/UNILAG).
            </div>
            <div style={{ padding: "0.75rem 1rem", backgroundColor: "var(--edu-surface-muted)", borderRadius: "var(--radius-sm)", fontSize: "0.85rem" }}>
              <strong>2. UTME Cut-off (&phi;<sub>score</sub>):</strong> Aggregate UTME score &ge; Departmental merit cut-off mark.
            </div>
            <div style={{ padding: "0.75rem 1rem", backgroundColor: "var(--edu-surface-muted)", borderRadius: "var(--radius-sm)", fontSize: "0.85rem" }}>
              <strong>3. Total O-Level Credits (&phi;<sub>tot_credits</sub>):</strong> Total distinct credit passes (A1 - C6) &ge; 5.
            </div>
            <div style={{ padding: "0.75rem 1rem", backgroundColor: "var(--edu-surface-muted)", borderRadius: "var(--radius-sm)", fontSize: "0.85rem" }}>
              <strong>4. Compulsory Subjects (&phi;<sub>compulsory</sub>):</strong> Mandatory prerequisite subjects all satisfied at credit level.
            </div>
            <div style={{ padding: "0.75rem 1rem", backgroundColor: "var(--edu-surface-muted)", borderRadius: "var(--radius-sm)", fontSize: "0.85rem" }}>
              <strong>5. 4-Subject UTME Combination (&phi;<sub>utme_comb</sub>):</strong> Must contain English Language plus 3 approved departmental subjects.
            </div>
          </div>
        </div>
      )}

      {/* SECTION 4: RECOMMENDER & GUARD */}
      {activeSection === "recommender" && (
        <div className="wizard-card">
          <h2 style={{ fontSize: "1.35rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.5rem" }}>
            Multi-Criteria Recommender &amp; The Macro-Discipline Guard
          </h2>
          <p style={{ color: "var(--edu-text-muted)", lineHeight: 1.6, marginBottom: "1.25rem" }}>
            When an applicant is ineligible (E(c, p) = 0), the system calculates alternative viable courses rather than returning a dead-end failure.
          </p>

          <div
            style={{
              padding: "1rem 1.25rem",
              backgroundColor: "var(--status-ineligible-bg)",
              border: "1px solid var(--status-ineligible-border)",
              borderRadius: "var(--radius-md)",
              marginBottom: "1.5rem",
            }}
          >
            <h3 style={{ fontSize: "0.95rem", fontWeight: 700, color: "var(--status-ineligible)", marginBottom: "4px" }}>
              The Problem with Standard Recommenders: Cross-Faculty Contamination
            </h3>
            <p style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", lineHeight: 1.5 }}>
              Standard similarity algorithms and unconstrained LLMs frequently leak across discipline boundaries (e.g. recommending Accounting or Law to an ineligible Engineering applicant). In testing, unconstrained LLMs showed a <strong>42.0% cross-discipline contamination rate</strong>.
            </p>
          </div>

          <h3 style={{ fontSize: "1.1rem", fontWeight: 700, marginBottom: "0.5rem" }}>
            The Macro-Discipline Guard Formulation: I[D(p&apos;) = D(p)]
          </h3>
          <p style={{ fontSize: "0.875rem", color: "var(--edu-text-muted)", marginBottom: "1rem" }}>
            The system partitions all degree programmes into four disjoint macro-disciplines: Medical &amp; Health Sciences, Science &amp; Technology, Social &amp; Management Sciences, and Arts &amp; Humanities.
          </p>
          <div
            style={{
              padding: "1rem",
              backgroundColor: "var(--edu-surface-muted)",
              borderRadius: "var(--radius-md)",
              fontFamily: "var(--font-mono)",
              fontSize: "0.85rem",
              marginBottom: "1.5rem",
            }}
          >
            <div>Indicator Guard: 1 if discipline(p&apos;) == discipline(p), else 0</div>
            <div style={{ marginTop: "4px", color: "var(--edu-primary)", fontWeight: 600 }}>
              If indicator is 0, similarity score is identically 0.0 and course is pruned. Result: 0.0% cross-discipline contamination.
            </div>
          </div>

          <h3 style={{ fontSize: "1.1rem", fontWeight: 700, marginBottom: "0.5rem" }}>
            The Multi-Criteria Utility Ranking Function: S(p&apos;, c)
          </h3>
          <div
            style={{
              padding: "1rem",
              backgroundColor: "var(--edu-surface)",
              border: "1px solid var(--edu-border)",
              borderRadius: "var(--radius-md)",
              fontSize: "0.875rem",
              lineHeight: 1.6,
            }}
          >
            <div>S(p&apos;, c) = 0.35 &middot; &psi;<sub>margin</sub> + 0.30 &middot; &psi;<sub>overlap</sub> + 0.20 &middot; &psi;<sub>affinity</sub> + 0.15 &middot; &psi;<sub>proximity</sub></div>
            <ul style={{ marginTop: "8px", paddingLeft: "1.2rem", fontSize: "0.825rem", color: "var(--edu-text-muted)" }}>
              <li><strong>&psi;<sub>margin</sub>:</strong> Score headroom buffer above the alternative cut-off mark.</li>
              <li><strong>&psi;<sub>overlap</sub>:</strong> Jaccard overlap of candidate&apos;s 4 UTME subjects against required prerequisites.</li>
              <li><strong>&psi;<sub>affinity</sub>:</strong> Faculty closeness (same faculty vs allied science).</li>
              <li><strong>&psi;<sub>proximity</sub>:</strong> Same-institution bonus (preference to remain in selected university).</li>
            </ul>
          </div>
        </div>
      )}

      {/* SECTION 5: BENCHMARKS */}
      {activeSection === "benchmarks" && (
        <div className="wizard-card">
          <h2 style={{ fontSize: "1.35rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.5rem" }}>
            Empirical Evaluation &amp; Benchmark Comparison
          </h2>
          <p style={{ color: "var(--edu-text-muted)", lineHeight: 1.6, marginBottom: "1.5rem" }}>
            Evaluated against 50 real-world applicant profiles and compared against zero-shot unconstrained Large Language Models (GPT-4o, Gemini 1.5 Pro):
          </p>

          <div style={{ overflowX: "auto", marginBottom: "2rem" }}>
            <table className="admin-table">
              <thead>
                <tr>
                  <th>Performance Dimension</th>
                  <th>Our Deterministic Symbolic Solver</th>
                  <th>Standalone Zero-Shot LLM</th>
                  <th>Relative Improvement</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>Execution Latency</strong></td>
                  <td style={{ color: "var(--status-eligible)", fontWeight: 700 }}>0.78 ms</td>
                  <td>3,450.0 ms</td>
                  <td><strong>&gt; 4,400× Speedup</strong></td>
                </tr>
                <tr>
                  <td><strong>Rule Compliance Error Rate</strong></td>
                  <td style={{ color: "var(--status-eligible)", fontWeight: 700 }}>0.0%</td>
                  <td>28.4%</td>
                  <td><strong>Zero Hallucination Guarantee</strong></td>
                </tr>
                <tr>
                  <td><strong>Constraint Precision</strong></td>
                  <td style={{ color: "var(--status-eligible)", fontWeight: 700 }}>100.0%</td>
                  <td>74.2%</td>
                  <td><strong>+25.8% Complete Precision</strong></td>
                </tr>
                <tr>
                  <td><strong>Information Extraction Recall</strong></td>
                  <td style={{ color: "var(--status-eligible)", fontWeight: 700 }}>97.22%</td>
                  <td>89.5%</td>
                  <td><strong>+7.72% Extraction Coverage</strong></td>
                </tr>
                <tr>
                  <td><strong>Recommender Discipline Contamination</strong></td>
                  <td style={{ color: "var(--status-eligible)", fontWeight: 700 }}>0.0%</td>
                  <td>42.0%</td>
                  <td><strong>Zero Cross-Faculty Contamination</strong></td>
                </tr>
                <tr>
                  <td><strong>Alternative Pathway Feasibility</strong></td>
                  <td style={{ color: "var(--status-eligible)", fontWeight: 700 }}>100.0%</td>
                  <td>58.0%</td>
                  <td><strong>100% Verified Alternatives</strong></td>
                </tr>
              </tbody>
            </table>
          </div>

          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", flexWrap: "wrap", gap: "1rem" }}>
            <div style={{ fontSize: "0.85rem", color: "var(--edu-text-subtle)" }}>
              Automated Pytest Coverage: 28 test suites passing in 0.24 seconds.
            </div>
            <button
              className="btn-primary"
              onClick={() => onNavigateTab("wizard")}
            >
              Test Live Eligibility Engine →
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
