"use client";

import React from "react";
import { EvaluationResponse, AssessmentUserRole } from "@/types/admission";

interface VerdictCardProps {
  evaluation: EvaluationResponse;
  onCheckAnother: () => void;
  userRole?: AssessmentUserRole;
  studentName?: string;
}

export const VerdictCard: React.FC<VerdictCardProps> = ({
  evaluation,
  onCheckAnother,
  userRole = "candidate",
  studentName = "",
}) => {
  const isEligible = evaluation.verdict === "ELIGIBLE";
  const isIneligible = evaluation.verdict === "INELIGIBLE";

  const getVerdictHeadline = () => {
    if (userRole === "counsellor") {
      const studentLabel = studentName ? `Candidate ${studentName}` : "The Candidate";
      if (isEligible) return `${studentLabel} Satisfies Statutory Entry Constraints.`;
      if (isIneligible) return `${studentLabel} Has Violated Admission Constraints.`;
      return `${studentLabel}'s Record Requires Supplementary Information.`;
    }
    if (isEligible) return "Good News! You Meet the Requirements We've Checked.";
    if (isIneligible) return "You Don't Currently Meet All the Requirements.";
    return "We Need a Little More Information.";
  };

  const getBadgeText = () => {
    if (isEligible) return "Eligible for Consideration";
    if (isIneligible) return "Requirements Not Fully Met";
    return "Additional Information Required";
  };

  const handlePrint = () => {
    if (typeof window !== "undefined") {
      window.print();
    }
  };

  return (
    <div
      className={`verdict-card ${evaluation.verdict.toLowerCase()}`}
      role="region"
      aria-label="Eligibility Outcome"
    >
      {/* Guidance Counsellor Context Header */}
      {userRole === "counsellor" && (
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            padding: "0.5rem 0.75rem",
            backgroundColor: "rgba(13, 148, 136, 0.12)",
            borderRadius: "var(--radius-sm)",
            border: "1px solid rgba(13, 148, 136, 0.25)",
            marginBottom: "1rem",
            fontSize: "0.825rem",
            color: "var(--edu-secondary)",
          }}
        >
          <div style={{ display: "flex", alignItems: "center", gap: "0.4rem" }}>
            <span>🎓</span>
            <strong>Guidance Counsellor Advisory Record:</strong>
            <span>{studentName ? `Student: ${studentName}` : "Standard Student Profile Evaluation"}</span>
          </div>
          <button
            type="button"
            onClick={handlePrint}
            style={{
              background: "none",
              border: "1px solid var(--edu-secondary)",
              color: "var(--edu-secondary)",
              padding: "2px 8px",
              borderRadius: "var(--radius-sm)",
              fontSize: "0.775rem",
              fontWeight: 600,
              cursor: "pointer",
            }}
          >
            🖨️ Print Counsellor Summary
          </button>
        </div>
      )}

      <div className="verdict-header">
        <div className="verdict-icon">
          {isEligible ? "✓" : isIneligible ? "!" : "?"}
        </div>

        <div style={{ flex: 1 }}>
          <span className="verdict-badge">
            {getBadgeText()}
          </span>

          <h2 className="verdict-title">
            {getVerdictHeadline()}
          </h2>

          <div style={{ fontSize: "1.05rem", fontWeight: 600, color: "var(--edu-text-main)", marginBottom: "0.25rem" }}>
            {evaluation.programme_name} ({evaluation.institution_code})
          </div>

          <div style={{ fontSize: "0.875rem", color: "var(--edu-text-muted)", marginBottom: "1rem" }}>
            {evaluation.institution_name} • Faculty of {evaluation.faculty_name} • Academic Cycle {evaluation.admission_cycle}
          </div>

          <p className="verdict-explanation">
            {evaluation.summary_explanation}
          </p>

          <div style={{ marginTop: "1.25rem", display: "flex", gap: "0.75rem", flexWrap: "wrap", alignItems: "center" }}>
            <button className="btn-secondary" onClick={onCheckAnother} style={{ fontSize: "0.875rem", padding: "0.5rem 1rem" }}>
              {userRole === "counsellor" ? "Assess Another Student / Course" : "Check Another Course or University"}
            </button>
            {userRole === "counsellor" && (
              <button
                type="button"
                className="btn-primary"
                onClick={handlePrint}
                style={{ fontSize: "0.875rem", padding: "0.5rem 1rem" }}
              >
                Export Counsellor Report Brief ↗
              </button>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
