"use client";

import React from "react";

interface HeroSectionProps {
  onStartWizard: () => void;
  onStartCounsellor: () => void;
  onExploreCourses: () => void;
  onOpenChat?: () => void;
  onOpenGuide?: () => void;
}

export const HeroSection: React.FC<HeroSectionProps> = ({
  onStartWizard,
  onStartCounsellor,
  onExploreCourses,
  onOpenChat,
  onOpenGuide,
}) => {
  return (
    <section className="hero-section">
      <div className="container">
        <div className="hero-pill">
          <span className="hero-pill-dot"></span>
          <span>Official Nigerian Admission Guidelines • 233 Universities</span>
        </div>

        <h1 className="hero-title">
          Not Sure If You Qualify for Your Dream Course?
        </h1>

        <p className="hero-description">
          Check whether candidate UTME scores, subject combinations, and O&apos;Level results meet the
          actual statutory requirements for any Nigerian university — with mathematical certainty and zero hallucination.
        </p>

        <div className="hero-cta-group">
          <button className="btn-primary" onClick={onStartWizard}>
            <span>Candidate Self-Assessment</span>
            <span>→</span>
          </button>
          <button
            type="button"
            className="btn-secondary"
            onClick={onStartCounsellor}
            style={{ borderColor: "var(--edu-secondary)", color: "var(--edu-secondary)" }}
          >
            <span>🎓 Guidance Counsellor Mode</span>
          </button>
          <button className="btn-secondary" onClick={onExploreCourses}>
            <span>Explore Courses</span>
          </button>
          {onOpenChat && (
            <button
              type="button"
              className="btn-secondary"
              onClick={onOpenChat}
              style={{ display: "inline-flex", alignItems: "center", gap: "0.4rem" }}
            >
              <span>💬 Conversational Query</span>
            </button>
          )}
        </div>

        {/* Stakeholder Pathway Navigator based on Thesis Figure 3.3 */}
        <div style={{ marginTop: "2rem", maxWidth: "960px", margin: "2rem auto 0", textAlign: "left" }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "0.75rem", flexWrap: "wrap", gap: "0.5rem" }}>
            <span style={{ fontSize: "0.85rem", fontWeight: 700, color: "var(--edu-text-main)", textTransform: "uppercase", letterSpacing: "0.5px" }}>
              📍 Select Your Intended Action:
            </span>
            {onOpenGuide && (
              <button
                type="button"
                onClick={onOpenGuide}
                style={{
                  background: "none",
                  border: "none",
                  color: "var(--edu-primary)",
                  fontSize: "0.8rem",
                  fontWeight: 600,
                  cursor: "pointer",
                  textDecoration: "underline",
                  padding: 0,
                }}
              >
                View 4-Step User Guide ↗
              </button>
            )}
          </div>

          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))", gap: "1rem" }}>
            {/* Pathway 1: Candidate Self-Assessment */}
            <div
              onClick={onStartWizard}
              style={{
                padding: "1.1rem",
                backgroundColor: "var(--edu-surface)",
                border: "1px solid var(--edu-border)",
                borderRadius: "var(--radius-md)",
                cursor: "pointer",
                transition: "all 0.15s ease",
                boxShadow: "var(--shadow-sm)",
              }}
            >
              <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", marginBottom: "0.35rem" }}>
                <span style={{ fontSize: "1.25rem" }}>👤</span>
                <strong style={{ fontSize: "0.95rem", color: "var(--edu-text-main)" }}>Candidate Self-Check</strong>
              </div>
              <p style={{ fontSize: "0.825rem", color: "var(--edu-text-muted)", margin: "0 0 0.5rem 0", lineHeight: 1.45 }}>
                For secondary school leavers: enter your JAMB score and WAEC/NECO grades to test statutory eligibility.
              </p>
              <span style={{ fontSize: "0.8rem", fontWeight: 600, color: "var(--edu-primary)" }}>
                Start Assessment →
              </span>
            </div>

            {/* Pathway 2: Guidance Counsellor Student Evaluation */}
            <div
              onClick={onStartCounsellor}
              style={{
                padding: "1.1rem",
                backgroundColor: "var(--edu-surface)",
                border: "1px solid var(--edu-secondary)",
                borderRadius: "var(--radius-md)",
                cursor: "pointer",
                transition: "all 0.15s ease",
                boxShadow: "var(--shadow-sm)",
              }}
            >
              <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", marginBottom: "0.35rem" }}>
                <span style={{ fontSize: "1.25rem" }}>🎓</span>
                <strong style={{ fontSize: "0.95rem", color: "var(--edu-text-main)" }}>Guidance Counsellor Mode</strong>
              </div>
              <p style={{ fontSize: "0.825rem", color: "var(--edu-text-muted)", margin: "0 0 0.5rem 0", lineHeight: 1.45 }}>
                For school counsellors: evaluate student qualifications, inspect policy citations, and print advisory briefs for parents.
              </p>
              <span style={{ fontSize: "0.8rem", fontWeight: 600, color: "var(--edu-secondary)" }}>
                Assess Student Profile →
              </span>
            </div>

            {/* Pathway 3: Conversational NLU Query */}
            <div
              onClick={onOpenChat}
              style={{
                padding: "1.1rem",
                backgroundColor: "var(--edu-surface)",
                border: "1px solid var(--edu-border)",
                borderRadius: "var(--radius-md)",
                cursor: "pointer",
                transition: "all 0.15s ease",
                boxShadow: "var(--shadow-sm)",
              }}
            >
              <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", marginBottom: "0.35rem" }}>
                <span style={{ fontSize: "1.25rem" }}>💬</span>
                <strong style={{ fontSize: "0.95rem", color: "var(--edu-text-main)" }}>Conversational Query</strong>
              </div>
              <p style={{ fontSize: "0.825rem", color: "var(--edu-text-muted)", margin: "0 0 0.5rem 0", lineHeight: 1.45 }}>
                Ask admission questions in plain English with automated NLU entity recognition and slot-filling.
              </p>
              <span style={{ fontSize: "0.8rem", fontWeight: 600, color: "var(--edu-primary)" }}>
                Open Query Chat →
              </span>
            </div>

            {/* Pathway 4: Explore Courses */}
            <div
              onClick={onExploreCourses}
              style={{
                padding: "1.1rem",
                backgroundColor: "var(--edu-surface)",
                border: "1px solid var(--edu-border)",
                borderRadius: "var(--radius-md)",
                cursor: "pointer",
                transition: "all 0.15s ease",
                boxShadow: "var(--shadow-sm)",
              }}
            >
              <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", marginBottom: "0.35rem" }}>
                <span style={{ fontSize: "1.25rem" }}>🔎</span>
                <strong style={{ fontSize: "0.95rem", color: "var(--edu-text-main)" }}>Explore 2,123 Courses</strong>
              </div>
              <p style={{ fontSize: "0.825rem", color: "var(--edu-text-muted)", margin: "0 0 0.5rem 0", lineHeight: 1.45 }}>
                Browse degree programmes across 233 Federal, State, and Private universities with official cut-off benchmarks.
              </p>
              <span style={{ fontSize: "0.8rem", fontWeight: 600, color: "var(--edu-primary)" }}>
                Browse Catalog →
              </span>
            </div>
          </div>
        </div>

        <div className="trust-banner">
          <div className="trust-item">
            <span>✓</span>
            <span>233 Verified Universities • Official Prospectuses</span>
          </div>
          <div className="trust-item">
            <span>✓</span>
            <span>Strict WAEC &amp; NECO Sitting Rules</span>
          </div>
          <div className="trust-item">
            <span>✓</span>
            <span>Zero Hallucination • First-Order Logic</span>
          </div>
        </div>
      </div>
    </section>
  );
};
