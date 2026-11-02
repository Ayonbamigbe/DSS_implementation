"use client";

import React from "react";
import { EvaluationResponse } from "@/types/admission";

interface VerdictCardProps {
  evaluation: EvaluationResponse;
  onCheckAnother: () => void;
}

export const VerdictCard: React.FC<VerdictCardProps> = ({ evaluation, onCheckAnother }) => {
  const isEligible = evaluation.verdict === "ELIGIBLE";
  const isIneligible = evaluation.verdict === "INELIGIBLE";

  const getVerdictHeadline = () => {
    if (isEligible) return "Good News! You Meet the Requirements We've Checked.";
    if (isIneligible) return "You Don't Currently Meet All the Requirements.";
    return "We Need a Little More Information.";
  };

  const getBadgeText = () => {
    if (isEligible) return "Eligible for Consideration";
    if (isIneligible) return "Requirements Not Fully Met";
    return "Additional Information Required";
  };

  return (
    <div
      className={`verdict-card ${evaluation.verdict.toLowerCase()}`}
      role="region"
      aria-label="Eligibility Outcome"
    >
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
              Check Another Course or University
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

