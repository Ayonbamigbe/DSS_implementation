"use client";

import React from "react";
import { RuleTrace } from "@/types/admission";

interface RequirementBreakdownProps {
  satisfiedRules: RuleTrace[];
  violatedRules: RuleTrace[];
  indeterminateRules: RuleTrace[];
  onInspectCitation: (trace: RuleTrace) => void;
}

const formatRuleTitle = (ruleType: string) => {
  switch (ruleType) {
    case "UTME_SCORE_CUTOFF":
      return "JAMB Score Cut-Off Mark";
    case "OLEVEL_SITTINGS":
      return "Examination Sittings Limit";
    case "OLEVEL_COMPULSORY":
      return "Compulsory O'Level Credit Passes";
    case "OLEVEL_TOTAL_CREDITS":
      return "Minimum 5 O'Level Credits";
    case "UTME_SUBJECTS":
      return "Required 4 JAMB Examination Subjects";
    default:
      return ruleType.replace(/_/g, " ");
  }
};

export const RequirementBreakdown: React.FC<RequirementBreakdownProps> = ({
  satisfiedRules,
  violatedRules,
  indeterminateRules,
  onInspectCitation,
}) => {
  return (
    <div className="requirements-container">
      <h3 style={{ fontSize: "1.25rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.5rem" }}>
        Detailed Requirements Breakdown
      </h3>
      <p style={{ fontSize: "0.9rem", color: "var(--edu-text-muted)", marginBottom: "1.25rem" }}>
        Here is how your credentials compare against each official statutory requirement for this course.
      </p>

      {/* Violated Requirements first if any */}
      {violatedRules.length > 0 && (
        <div style={{ marginBottom: "1.5rem" }}>
          <div style={{ fontSize: "0.85rem", fontWeight: 700, color: "var(--status-ineligible)", textTransform: "uppercase", letterSpacing: "0.04em", marginBottom: "0.5rem" }}>
            Requirements Not Satisfied ({violatedRules.length})
          </div>
          {violatedRules.map((rule, idx) => (
            <div key={idx} className="req-item">
              <div className="req-status-icon violated">✕</div>
              <div className="req-content">
                <div className="req-title">{formatRuleTitle(rule.rule_type)}</div>
                <div className="req-desc">{rule.trace_message}</div>
                <div className="req-source">
                  <span>Source: {rule.policy_citation} {rule.source_page ? `(p. ${rule.source_page})` : ""}</span>
                  <span>•</span>
                  {rule.verification_status === "VERIFIED" ? (
                    <span style={{ color: "var(--status-eligible)", fontWeight: 700, fontSize: "0.725rem" }}>
                      ● Verified
                    </span>
                  ) : (
                    <span style={{ color: "var(--status-indeterminate)", fontWeight: 700, fontSize: "0.725rem" }}>
                      ▲ Provisional
                    </span>
                  )}
                  <span>•</span>
                  <button
                    className="btn-ghost"
                    onClick={() => onInspectCitation(rule)}
                    style={{ fontSize: "0.775rem", padding: "0" }}
                  >
                    View Official Handbook Citation →
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Indeterminate Requirements */}
      {indeterminateRules.length > 0 && (
        <div style={{ marginBottom: "1.5rem" }}>
          <div style={{ fontSize: "0.85rem", fontWeight: 700, color: "var(--status-indeterminate)", textTransform: "uppercase", letterSpacing: "0.04em", marginBottom: "0.5rem" }}>
            Requires Additional Verification ({indeterminateRules.length})
          </div>
          {indeterminateRules.map((rule, idx) => (
            <div key={idx} className="req-item">
              <div className="req-status-icon" style={{ backgroundColor: "var(--status-indeterminate-bg)", color: "var(--status-indeterminate)", border: "1px solid var(--status-indeterminate-border)" }}>?</div>
              <div className="req-content">
                <div className="req-title">{formatRuleTitle(rule.rule_type)}</div>
                <div className="req-desc">{rule.trace_message}</div>
                <div className="req-source">
                  <span>Source: {rule.policy_citation}</span>
                  <span>•</span>
                  <button
                    className="btn-ghost"
                    onClick={() => onInspectCitation(rule)}
                    style={{ fontSize: "0.775rem", padding: "0" }}
                  >
                    View Source Details →
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Satisfied Requirements */}
      {satisfiedRules.length > 0 && (
        <div>
          <div style={{ fontSize: "0.85rem", fontWeight: 700, color: "var(--status-eligible)", textTransform: "uppercase", letterSpacing: "0.04em", marginBottom: "0.5rem" }}>
            Requirements Satisfied ({satisfiedRules.length})
          </div>
          {satisfiedRules.map((rule, idx) => (
            <div key={idx} className="req-item">
              <div className="req-status-icon satisfied">✓</div>
              <div className="req-content">
                <div className="req-title">{formatRuleTitle(rule.rule_type)}</div>
                <div className="req-desc">{rule.trace_message}</div>
                <div className="req-source">
                  <span>Source: {rule.policy_citation} {rule.source_page ? `(p. ${rule.source_page})` : ""}</span>
                  <span>•</span>
                  {rule.verification_status === "VERIFIED" ? (
                    <span style={{ color: "var(--status-eligible)", fontWeight: 700, fontSize: "0.725rem" }}>
                      ● Verified
                    </span>
                  ) : (
                    <span style={{ color: "var(--status-indeterminate)", fontWeight: 700, fontSize: "0.725rem" }}>
                      ▲ Provisional
                    </span>
                  )}
                  <span>•</span>
                  <button
                    className="btn-ghost"
                    onClick={() => onInspectCitation(rule)}
                    style={{ fontSize: "0.775rem", padding: "0" }}
                  >
                    View Official Handbook Citation →
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
      {/* Policy Verification Transparency Callout */}
      <div
        style={{
          marginTop: "1.5rem",
          padding: "0.75rem 1rem",
          backgroundColor: "var(--edu-surface-muted)",
          borderRadius: "var(--radius-md)",
          border: "1px solid var(--edu-border)",
          fontSize: "0.8rem",
          color: "var(--edu-text-muted)",
          lineHeight: 1.45,
        }}
      >
        <strong style={{ color: "var(--edu-text-main)" }}>Policy Provenance Transparency:</strong> Rules labeled{" "}
        <span style={{ color: "var(--status-eligible)", fontWeight: 700 }}>● Verified</span> have been confirmed against official gazetted circulars. Rules labeled{" "}
        <span style={{ color: "var(--status-indeterminate)", fontWeight: 700 }}>▲ Provisional</span> reflect baseline institutional catalog values awaiting final statutory circular audit.
      </div>
    </div>
  );
};

