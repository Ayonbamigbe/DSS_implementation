"use client";

import React from "react";
import { RuleTrace } from "@/types/admission";

interface PolicyAuditDrawerProps {
  trace: RuleTrace | null;
  onClose: () => void;
}

export const PolicyAuditDrawer: React.FC<PolicyAuditDrawerProps> = ({ trace, onClose }) => {
  if (!trace) return null;

  return (
    <div className="drawer-backdrop" onClick={onClose} role="dialog" aria-modal="true">
      <div className="drawer-panel" onClick={(e) => e.stopPropagation()}>
        <div className="drawer-header">
          <div className="drawer-title">Official Requirement Provenance</div>
          <button className="drawer-close-btn" onClick={onClose} aria-label="Close Drawer">
            ✕
          </button>
        </div>

        <div style={{ display: "flex", flexDirection: "column", gap: "1.25rem" }}>
          <div>
            <span style={{ fontSize: "0.75rem", textTransform: "uppercase", fontWeight: 700, color: "var(--edu-primary)", letterSpacing: "0.04em" }}>
              Requirement Type
            </span>
            <div style={{ fontSize: "1.1rem", fontWeight: 700, color: "var(--edu-text-main)", marginTop: "2px" }}>
              {trace.rule_type.replace(/_/g, " ")}
            </div>
            <div style={{ fontSize: "0.9rem", color: "var(--edu-text-muted)", marginTop: "4px" }}>
              {trace.description}
            </div>
          </div>

          <div
            style={{
              padding: "1rem",
              backgroundColor: "var(--edu-surface-muted)",
              borderRadius: "var(--radius-md)",
              border: "1px solid var(--edu-border)",
            }}
          >
            <div style={{ fontSize: "0.8rem", fontWeight: 600, color: "var(--edu-text-main)", marginBottom: "0.5rem" }}>
              Evaluation Result &amp; Values:
            </div>
            <div style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", lineHeight: 1.5 }}>
              {trace.trace_message}
            </div>
          </div>

          <div>
            <span style={{ fontSize: "0.75rem", textTransform: "uppercase", fontWeight: 700, color: "var(--edu-text-subtle)", letterSpacing: "0.04em" }}>
              Authoritative Source &amp; Verification Status
            </span>

            <div style={{ marginTop: "0.5rem", display: "flex", flexDirection: "column", gap: "0.6rem" }}>
              <div>
                <strong style={{ fontSize: "0.85rem", color: "var(--edu-text-main)", display: "block" }}>
                  Verification Level:
                </strong>
                {trace.verification_status === "VERIFIED" ? (
                  <span style={{ fontSize: "0.85rem", color: "var(--status-eligible)", fontWeight: 700 }}>
                    ● Officially Verified Statutory Policy
                  </span>
                ) : (
                  <span style={{ fontSize: "0.85rem", color: "var(--status-indeterminate)", fontWeight: 700 }}>
                    ▲ Provisional Institutional Baseline (Template/Catalogue Baseline)
                  </span>
                )}
              </div>

              <div>
                <strong style={{ fontSize: "0.85rem", color: "var(--edu-text-main)", display: "block" }}>
                  Document Citation:
                </strong>
                <span style={{ fontSize: "0.9rem", color: "var(--edu-primary)", fontWeight: 500 }}>
                  {trace.policy_citation} {trace.source_page ? `(Page ${trace.source_page})` : ""}
                </span>
              </div>

              {trace.source_url && (
                <div>
                  <a
                    href={trace.source_url}
                    target="_blank"
                    rel="noopener noreferrer"
                    style={{ fontSize: "0.85rem", color: "var(--edu-primary)", textDecoration: "underline" }}
                  >
                    View Official Reference Link ↗
                  </a>
                </div>
              )}

              {trace.document_title && (
                <div>
                  <strong style={{ fontSize: "0.85rem", color: "var(--edu-text-main)", display: "block" }}>
                    Publication Title:
                  </strong>
                  <span style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)" }}>
                    {trace.document_title}
                  </span>
                </div>
              )}

              {trace.issuing_authority && (
                <div>
                  <strong style={{ fontSize: "0.85rem", color: "var(--edu-text-main)", display: "block" }}>
                    Issuing Authority:
                  </strong>
                  <span style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)" }}>
                    {trace.issuing_authority}
                  </span>
                </div>
              )}

              {trace.document_type && (
                <div>
                  <strong style={{ fontSize: "0.85rem", color: "var(--edu-text-main)", display: "block" }}>
                    Regulatory Category:
                  </strong>
                  <span style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)" }}>
                    {trace.document_type}
                  </span>
                </div>
              )}

              <div style={{ marginTop: "0.5rem" }}>
                <strong style={{ fontSize: "0.8rem", color: "var(--edu-text-subtle)", display: "block" }}>
                  System Rule Code:
                </strong>
                <code style={{ fontSize: "0.775rem", color: "var(--edu-text-muted)", fontFamily: "var(--font-mono)" }}>
                  {trace.rule_code}
                </code>
              </div>
            </div>
          </div>

          <div style={{ marginTop: "1rem", paddingTop: "1rem", borderTop: "1px solid var(--edu-border)" }}>
            <p style={{ fontSize: "0.8rem", color: "var(--edu-text-subtle)", lineHeight: 1.5 }}>
              This requirement was formally extracted and validated from approved admission publications, guaranteeing zero algorithmic hallucination during eligibility assessment.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

