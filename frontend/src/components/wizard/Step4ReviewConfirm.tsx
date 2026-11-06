"use client";

import React from "react";
import { Institution, Programme, OLevelItem, CREDIT_GRADES } from "@/types/admission";

interface Step4Props {
  institutions: Institution[];
  programmes: Programme[];
  selectedInstId: number | "";
  selectedProgId: number | "";
  utmeScore: number;
  utmeSubjects: string[];
  sittingsCount: number;
  olevelRows: OLevelItem[];
  isEvaluating: boolean;
  evalError?: string | null;
  onEvaluate: () => void;
  onGoToStep: (step: number) => void;
  onBack: () => void;
}

export const Step4ReviewConfirm: React.FC<Step4Props> = ({
  institutions,
  programmes,
  selectedInstId,
  selectedProgId,
  utmeScore,
  utmeSubjects,
  sittingsCount,
  olevelRows,
  isEvaluating,
  evalError,
  onEvaluate,
  onGoToStep,
  onBack,
}) => {
  const selectedInst = institutions.find((i) => i.id === selectedInstId);
  const selectedProg = programmes.find((p) => p.id === selectedProgId);

  const creditCount = olevelRows.filter((r) => CREDIT_GRADES.includes(r.grade)).length;

  return (
    <div className="wizard-card">
      {/* First-Time User Context Pill */}
      <div className="step-guidance-pill">
        <span>💡</span>
        <span>
          <strong>Step 4 of 4:</strong> Check that your university, course, and results are accurate. Clicking &quot;Check My Eligibility&quot; evaluates all statutory rules in &lt;1ms with zero hallucination.
        </span>
      </div>

      <div className="wizard-card-header">
        <h2 className="wizard-step-title">Ready to Check Your Eligibility?</h2>
        <p className="wizard-step-subtext">
          Review your academic summary below before checking your requirements against official university guidelines.
        </p>
      </div>

      <div style={{ display: "flex", flexDirection: "column", gap: "1.25rem" }}>
        {/* Course Summary */}
        <div
          style={{
            padding: "1.25rem",
            backgroundColor: "var(--edu-surface-muted)",
            borderRadius: "var(--radius-md)",
            border: "1px solid var(--edu-border)",
          }}
        >
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "0.5rem" }}>
            <span style={{ fontSize: "0.8rem", textTransform: "uppercase", fontWeight: 700, color: "var(--edu-primary)", letterSpacing: "0.04em" }}>
              Target University &amp; Course
            </span>
            <button className="btn-ghost" onClick={() => onGoToStep(1)}>
              Edit
            </button>
          </div>

          <h3 style={{ fontSize: "1.15rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.25rem" }}>
            {selectedProg?.name} ({selectedProg?.degree_awarded})
          </h3>
          <div style={{ fontSize: "0.9rem", color: "var(--edu-text-muted)" }}>
            {selectedInst?.name} ({selectedInst?.code}) • Faculty of {selectedProg?.faculty_name}
          </div>
          <div style={{ fontSize: "0.85rem", color: "var(--edu-text-subtle)", marginTop: "0.25rem" }}>
            Departmental Minimum Benchmark: <strong>{selectedProg?.min_score} points</strong>
          </div>
        </div>

        {/* JAMB Summary */}
        <div
          style={{
            padding: "1.25rem",
            backgroundColor: "var(--edu-surface-muted)",
            borderRadius: "var(--radius-md)",
            border: "1px solid var(--edu-border)",
          }}
        >
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "0.5rem" }}>
            <span style={{ fontSize: "0.8rem", textTransform: "uppercase", fontWeight: 700, color: "var(--edu-primary)", letterSpacing: "0.04em" }}>
              JAMB UTME Details
            </span>
            <button className="btn-ghost" onClick={() => onGoToStep(2)}>
              Edit
            </button>
          </div>

          <div style={{ display: "flex", alignItems: "baseline", gap: "0.5rem", marginBottom: "0.5rem" }}>
            <span style={{ fontSize: "1.35rem", fontWeight: 700, color: "var(--edu-text-main)" }}>
              {utmeScore}
            </span>
            <span style={{ fontSize: "0.85rem", color: "var(--edu-text-subtle)" }}>
              points out of 400
            </span>
          </div>

          <div>
            <div style={{ fontSize: "0.85rem", fontWeight: 600, color: "var(--edu-text-main)", marginBottom: "0.35rem" }}>
              4 Subjects Sat For:
            </div>
            <div style={{ display: "flex", flexWrap: "wrap", gap: "0.4rem" }}>
              {utmeSubjects.map((sub, i) => (
                <span
                  key={i}
                  style={{
                    backgroundColor: "var(--edu-surface)",
                    border: "1px solid var(--edu-border)",
                    borderRadius: "var(--radius-full)",
                    padding: "0.2rem 0.65rem",
                    fontSize: "0.8rem",
                    fontWeight: 500,
                    color: "var(--edu-text-main)",
                  }}
                >
                  {sub}
                </span>
              ))}
            </div>
          </div>
        </div>

        {/* O-Level Summary */}
        <div
          style={{
            padding: "1.25rem",
            backgroundColor: "var(--edu-surface-muted)",
            borderRadius: "var(--radius-md)",
            border: "1px solid var(--edu-border)",
          }}
        >
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "0.5rem" }}>
            <span style={{ fontSize: "0.8rem", textTransform: "uppercase", fontWeight: 700, color: "var(--edu-primary)", letterSpacing: "0.04em" }}>
              O&apos;Level Qualifications (WAEC / NECO)
            </span>
            <button className="btn-ghost" onClick={() => onGoToStep(3)}>
              Edit
            </button>
          </div>

          <div style={{ fontSize: "0.875rem", color: "var(--edu-text-muted)", marginBottom: "0.5rem" }}>
            Sitting Record: <strong>{sittingsCount} examination sitting{sittingsCount > 1 ? "s" : ""}</strong> • Credit Passes (A1-C6): <strong>{creditCount}</strong>
          </div>

          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: "0.4rem" }}>
            {olevelRows.map((row, i) => {
              const isCredit = CREDIT_GRADES.includes(row.grade);
              return (
                <div
                  key={i}
                  style={{
                    display: "flex",
                    justifyContent: "space-between",
                    backgroundColor: "var(--edu-surface)",
                    padding: "0.35rem 0.75rem",
                    borderRadius: "var(--radius-sm)",
                    border: "1px solid var(--edu-border)",
                    fontSize: "0.825rem",
                  }}
                >
                  <span style={{ color: "var(--edu-text-main)" }}>{row.subject}</span>
                  <strong style={{ color: isCredit ? "var(--status-eligible)" : "var(--status-ineligible)" }}>
                    {row.grade}
                  </strong>
                </div>
              );
            })}
          </div>
        </div>
      </div>

      {evalError && (
        <div
          style={{
            marginTop: "1.5rem",
            padding: "1rem",
            backgroundColor: "rgba(239, 68, 68, 0.1)",
            border: "1px solid #ef4444",
            borderRadius: "var(--radius-md)",
            color: "#ef4444",
            fontSize: "0.875rem",
            display: "flex",
            alignItems: "center",
            gap: "0.5rem",
          }}
        >
          <span>⚠️</span>
          <span>{evalError}</span>
        </div>
      )}

      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: "2.5rem" }}>
        <button className="btn-secondary" onClick={onBack} disabled={isEvaluating}>
          ← Back
        </button>

        <button
          className="btn-primary"
          onClick={onEvaluate}
          disabled={isEvaluating}
          style={{ minWidth: "220px" }}
        >
          {isEvaluating ? (
            <span>Checking Your Requirements...</span>
          ) : (
            <span>Check My Eligibility Now ✓</span>
          )}
        </button>
      </div>
    </div>
  );
};

