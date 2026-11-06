"use client";

import React, { useEffect } from "react";
import { ProgrammeDetail, RuleDetail } from "@/types/admission";

interface RuleInspectionDrawerProps {
  isOpen: boolean;
  isLoading: boolean;
  programmeDetail: ProgrammeDetail | null;
  error: string | null;
  onClose: () => void;
  onRetry?: () => void;
}

export const RuleInspectionDrawer: React.FC<RuleInspectionDrawerProps> = ({
  isOpen,
  isLoading,
  programmeDetail,
  error,
  onClose,
  onRetry,
}) => {
  // Keyboard dismissal on Escape key
  useEffect(() => {
    if (!isOpen) return;
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        onClose();
      }
    };
    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [isOpen, onClose]);

  if (!isOpen) return null;

  const renderConditionDetails = (rule: RuleDetail) => {
    if (!rule.conditions || rule.conditions.length === 0) {
      return <span style={{ color: "var(--edu-text-subtle)", fontSize: "0.85rem" }}>No condition parameters defined.</span>;
    }

    return (
      <div style={{ display: "flex", flexDirection: "column", gap: "0.4rem" }}>
        {rule.conditions.map((c, idx) => {
          const target = c.target_value as Record<string, unknown> | undefined;
          return (
            <div
              key={idx}
              style={{
                padding: "0.5rem 0.75rem",
                backgroundColor: "var(--edu-surface-muted)",
                borderRadius: "var(--radius-sm)",
                fontSize: "0.825rem",
                fontFamily: "var(--font-mono)",
                lineHeight: 1.5,
              }}
            >
              {c.criterion && (
                <div style={{ marginBottom: "2px", fontWeight: 600, color: "var(--edu-primary)" }}>
                  {c.criterion} {c.operator ? `[${c.operator}]` : ""}
                </div>
              )}
              {target?.min_score !== undefined && (
                <div>• Minimum Aggregate Cut-Off: <strong>{String(target.min_score)}</strong></div>
              )}
              {target?.max_sittings !== undefined && (
                <div>• Maximum Examination Sittings: <strong>{String(target.max_sittings)}</strong></div>
              )}
              {Array.isArray(target?.required_subjects) && (
                <div>
                  • Required UTME Subjects:{" "}
                  <strong>{(target.required_subjects as string[]).join(", ")}</strong>
                </div>
              )}
              {Array.isArray(target?.compulsory_subjects) && (
                <div>
                  • Compulsory O-Level Credits:{" "}
                  <strong>{(target.compulsory_subjects as string[]).join(", ")}</strong>
                  {target?.min_credits ? ` (Min ${target.min_credits} credits)` : ""}
                </div>
              )}
              {target && !target.min_score && !target.max_sittings && !target.required_subjects && !target.compulsory_subjects && (
                <div>{JSON.stringify(target)}</div>
              )}
            </div>
          );
        })}
      </div>
    );
  };

  const renderVerificationBadge = (status?: string) => {
    const s = (status || "PROVISIONAL").toUpperCase();
    if (s === "VERIFIED") {
      return (
        <span
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: "4px",
            fontSize: "0.725rem",
            fontWeight: 700,
            padding: "0.2rem 0.55rem",
            borderRadius: "var(--radius-full)",
            backgroundColor: "var(--status-eligible-bg)",
            color: "var(--status-eligible)",
            border: "1px solid var(--status-eligible-border)",
          }}
          title="Independently verified against official statutory publication"
        >
          ● VERIFIED STATUTORY RULE
        </span>
      );
    }
    if (s === "PROVISIONAL") {
      return (
        <span
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: "4px",
            fontSize: "0.725rem",
            fontWeight: 700,
            padding: "0.2rem 0.55rem",
            borderRadius: "var(--radius-full)",
            backgroundColor: "var(--status-indeterminate-bg)",
            color: "var(--status-indeterminate)",
            border: "1px solid var(--status-indeterminate-border)",
          }}
          title="Provisional institutional baseline; awaits formal statutory citation review"
        >
          ▲ PROVISIONAL BASELINE
        </span>
      );
    }
    return (
      <span
        style={{
          display: "inline-flex",
          alignItems: "center",
          gap: "4px",
          fontSize: "0.725rem",
          fontWeight: 700,
          padding: "0.2rem 0.55rem",
          borderRadius: "var(--radius-full)",
          backgroundColor: "var(--edu-surface-muted)",
          color: "var(--edu-text-muted)",
          border: "1px solid var(--edu-border)",
        }}
      >
        ○ UNVERIFIED
      </span>
    );
  };

  return (
    <div
      className="drawer-backdrop"
      onClick={onClose}
      role="dialog"
      aria-modal="true"
      aria-labelledby="inspection-drawer-title"
      style={{
        position: "fixed",
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        backgroundColor: "rgba(15, 23, 42, 0.65)",
        backdropFilter: "blur(3px)",
        display: "flex",
        justifyContent: "flex-end",
        zIndex: 1000,
      }}
    >
      <div
        className="inspection-drawer-content"
        onClick={(e) => e.stopPropagation()}
        style={{
          width: "100%",
          maxWidth: "760px",
          height: "100%",
          backgroundColor: "var(--edu-surface)",
          boxShadow: "var(--shadow-lg)",
          display: "flex",
          flexDirection: "column",
          overflowY: "auto",
          animation: "slideInRight 0.25s ease-out",
        }}
      >
        {/* Header */}
        <div
          style={{
            padding: "1.25rem 1.75rem",
            borderBottom: "1px solid var(--edu-border)",
            backgroundColor: "var(--edu-surface)",
            position: "sticky",
            top: 0,
            zIndex: 10,
            display: "flex",
            justifyContent: "space-between",
            alignItems: "flex-start",
            gap: "1rem",
          }}
        >
          <div>
            <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", marginBottom: "0.35rem" }}>
              <span
                style={{
                  fontSize: "0.75rem",
                  fontWeight: 700,
                  padding: "0.2rem 0.55rem",
                  borderRadius: "var(--radius-full)",
                  backgroundColor: "var(--edu-secondary-light)",
                  color: "var(--edu-secondary)",
                }}
              >
                Rule Inspector
              </span>
              {programmeDetail && (
                <span
                  style={{
                    fontSize: "0.75rem",
                    fontWeight: 600,
                    padding: "0.2rem 0.55rem",
                    borderRadius: "var(--radius-full)",
                    backgroundColor: "var(--edu-surface-muted)",
                    color: "var(--edu-text-muted)",
                  }}
                >
                  {programmeDetail.institution_code} • {programmeDetail.admission_cycle}
                </span>
              )}
            </div>
            <h2
              id="inspection-drawer-title"
              style={{
                fontSize: "1.35rem",
                fontWeight: 700,
                color: "var(--edu-text-main)",
                margin: 0,
                lineHeight: 1.3,
              }}
            >
              {programmeDetail ? `${programmeDetail.name} (${programmeDetail.degree_awarded})` : "Programme Rule Inspection"}
            </h2>
            {programmeDetail && (
              <div style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", marginTop: "0.2rem" }}>
                {programmeDetail.institution_name} — Faculty of {programmeDetail.faculty_name}
              </div>
            )}
          </div>

          <button
            type="button"
            className="drawer-close-btn"
            onClick={onClose}
            aria-label="Close rule inspector (Escape)"
            style={{
              background: "none",
              border: "none",
              fontSize: "1.5rem",
              color: "var(--edu-text-subtle)",
              cursor: "pointer",
              padding: "0.25rem 0.5rem",
              lineHeight: 1,
              borderRadius: "var(--radius-sm)",
            }}
          >
            ✕
          </button>
        </div>

        {/* Content Body */}
        <div style={{ padding: "1.75rem", flex: 1 }}>
          {isLoading && (
            <div
              style={{
                padding: "3rem 1.5rem",
                textAlign: "center",
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: "1rem",
              }}
            >
              <div
                style={{
                  width: "40px",
                  height: "40px",
                  border: "3px solid var(--edu-border)",
                  borderTopColor: "var(--edu-primary)",
                  borderRadius: "50%",
                  animation: "spin 0.8s linear infinite",
                }}
              />
              <div style={{ fontSize: "0.95rem", fontWeight: 600, color: "var(--edu-text-main)" }}>
                Retrieving Active Statutory Admission Constraints...
              </div>
              <div style={{ fontSize: "0.8rem", color: "var(--edu-text-muted)", maxWidth: "400px" }}>
                Connecting to reasoning repository and resolving bound policy documents.
              </div>
            </div>
          )}

          {!isLoading && error && (
            <div
              style={{
                padding: "1.5rem",
                backgroundColor: "var(--status-ineligible-bg)",
                border: "1px solid var(--status-ineligible-border)",
                borderRadius: "var(--radius-md)",
                color: "var(--status-ineligible)",
                marginBottom: "1.5rem",
              }}
            >
              <div style={{ fontWeight: 700, fontSize: "0.95rem", marginBottom: "0.35rem" }}>
                Failed to Inspect Admission Rules
              </div>
              <div style={{ fontSize: "0.875rem", marginBottom: "1rem", lineHeight: 1.5 }}>
                {error}
              </div>
              {onRetry && (
                <button
                  type="button"
                  onClick={onRetry}
                  className="btn-primary"
                  style={{
                    backgroundColor: "var(--status-ineligible)",
                    color: "#ffffff",
                    border: "none",
                    padding: "0.45rem 1rem",
                    fontSize: "0.85rem",
                    cursor: "pointer",
                    borderRadius: "var(--radius-sm)",
                  }}
                >
                  ↻ Retry Loading Rules
                </button>
              )}
            </div>
          )}

          {!isLoading && !error && programmeDetail && (
            <div>
              {/* Summary Stats */}
              <div
                style={{
                  display: "grid",
                  gridTemplateColumns: "repeat(auto-fit, minmax(160px, 1fr))",
                  gap: "0.75rem",
                  marginBottom: "1.5rem",
                }}
              >
                <div
                  style={{
                    padding: "0.85rem 1rem",
                    backgroundColor: "var(--edu-surface-muted)",
                    borderRadius: "var(--radius-md)",
                    border: "1px solid var(--edu-border)",
                  }}
                >
                  <div style={{ fontSize: "0.75rem", color: "var(--edu-text-muted)" }}>Total Active Rules</div>
                  <div style={{ fontSize: "1.4rem", fontWeight: 700, color: "var(--edu-text-main)" }}>
                    {programmeDetail.rules.length}
                  </div>
                </div>

                <div
                  style={{
                    padding: "0.85rem 1rem",
                    backgroundColor: "var(--edu-surface-muted)",
                    borderRadius: "var(--radius-md)",
                    border: "1px solid var(--edu-border)",
                  }}
                >
                  <div style={{ fontSize: "0.75rem", color: "var(--edu-text-muted)" }}>Verified Statutory</div>
                  <div style={{ fontSize: "1.4rem", fontWeight: 700, color: "var(--status-eligible)" }}>
                    {programmeDetail.rules.filter((r) => r.verification_status === "VERIFIED").length}
                  </div>
                </div>

                <div
                  style={{
                    padding: "0.85rem 1rem",
                    backgroundColor: "var(--edu-surface-muted)",
                    borderRadius: "var(--radius-md)",
                    border: "1px solid var(--edu-border)",
                  }}
                >
                  <div style={{ fontSize: "0.75rem", color: "var(--edu-text-muted)" }}>Provisional Baselines</div>
                  <div style={{ fontSize: "1.4rem", fontWeight: 700, color: "var(--status-indeterminate)" }}>
                    {programmeDetail.rules.filter((r) => r.verification_status !== "VERIFIED").length}
                  </div>
                </div>
              </div>

              {/* Rules List */}
              {programmeDetail.rules.length === 0 ? (
                <div
                  style={{
                    padding: "2.5rem 1.5rem",
                    textAlign: "center",
                    backgroundColor: "var(--edu-surface-muted)",
                    borderRadius: "var(--radius-md)",
                    border: "1px solid var(--edu-border)",
                    color: "var(--edu-text-muted)",
                  }}
                >
                  <div style={{ fontSize: "1.5rem", marginBottom: "0.5rem" }}>📋</div>
                  <div style={{ fontWeight: 600, fontSize: "0.95rem" }}>
                    No Active Rules Bound to this Programme
                  </div>
                  <div style={{ fontSize: "0.825rem", marginTop: "0.25rem" }}>
                    Admissions policy candidates can be extracted and approved via the Human-in-the-Loop Workbench.
                  </div>
                </div>
              ) : (
                <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
                  {programmeDetail.rules.map((rule) => {
                    const hasValidSource =
                      Boolean(rule.source_citation) &&
                      rule.source_citation.trim().toLowerCase() !== "none" &&
                      rule.source_citation.trim().toLowerCase() !== "unspecified";

                    return (
                      <div
                        key={rule.id}
                        style={{
                          backgroundColor: "var(--edu-surface)",
                          border: "1px solid var(--edu-border)",
                          borderRadius: "var(--radius-lg)",
                          padding: "1.25rem",
                          boxShadow: "var(--shadow-sm)",
                        }}
                      >
                        {/* Rule Top Bar */}
                        <div
                          style={{
                            display: "flex",
                            justifyContent: "space-between",
                            alignItems: "flex-start",
                            gap: "0.75rem",
                            flexWrap: "wrap",
                            marginBottom: "0.6rem",
                          }}
                        >
                          <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", flexWrap: "wrap" }}>
                            <code
                              style={{
                                fontFamily: "var(--font-mono)",
                                fontSize: "0.8rem",
                                fontWeight: 700,
                                backgroundColor: "var(--edu-surface-muted)",
                                padding: "0.2rem 0.5rem",
                                borderRadius: "4px",
                                color: "var(--edu-text-main)",
                              }}
                            >
                              {rule.rule_code}
                            </code>
                            <span
                              style={{
                                fontSize: "0.75rem",
                                fontWeight: 600,
                                padding: "0.2rem 0.5rem",
                                borderRadius: "var(--radius-sm)",
                                backgroundColor: "var(--edu-surface-muted)",
                                color: "var(--edu-primary)",
                              }}
                            >
                              {rule.rule_type}
                            </span>
                          </div>
                          <div>{renderVerificationBadge(rule.verification_status)}</div>
                        </div>

                        {/* Description */}
                        <p
                          style={{
                            fontSize: "0.9rem",
                            color: "var(--edu-text-main)",
                            fontWeight: 500,
                            lineHeight: 1.45,
                            margin: "0 0 0.75rem 0",
                          }}
                        >
                          {rule.description}
                        </p>

                        {/* Condition Parameters */}
                        <div style={{ marginBottom: "0.85rem" }}>
                          <div
                            style={{
                              fontSize: "0.75rem",
                              fontWeight: 700,
                              textTransform: "uppercase",
                              letterSpacing: "0.04em",
                              color: "var(--edu-text-subtle)",
                              marginBottom: "0.35rem",
                            }}
                          >
                            Condition Predicates
                          </div>
                          {renderConditionDetails(rule)}
                        </div>

                        {/* Provenance & Citation Block */}
                        <div
                          style={{
                            padding: "0.75rem 0.9rem",
                            backgroundColor: hasValidSource ? "var(--edu-surface-muted)" : "rgba(239, 68, 68, 0.05)",
                            borderRadius: "var(--radius-md)",
                            border: `1px solid ${hasValidSource ? "var(--edu-border)" : "var(--status-ineligible-border)"}`,
                            fontSize: "0.8rem",
                          }}
                        >
                          <div style={{ display: "flex", justifyContent: "space-between", flexWrap: "wrap", gap: "0.5rem" }}>
                            <div>
                              <strong style={{ color: "var(--edu-text-main)" }}>Policy Source:</strong>{" "}
                              {hasValidSource ? (
                                <span>
                                  {rule.source_citation}
                                  {rule.source_page ? ` (Page ${rule.source_page})` : ""}
                                </span>
                              ) : (
                                <span style={{ color: "var(--status-ineligible)", fontWeight: 600 }}>
                                  ⚠️ Source evidence unavailable / uncataloged
                                </span>
                              )}
                            </div>

                            {rule.source_url && (
                              <a
                                href={rule.source_url}
                                target="_blank"
                                rel="noopener noreferrer"
                                style={{
                                  color: "var(--edu-primary)",
                                  textDecoration: "underline",
                                  fontWeight: 600,
                                }}
                              >
                                View Official Reference ↗
                              </a>
                            )}
                          </div>

                          {(rule.document_title || rule.issuing_authority) && (
                            <div style={{ marginTop: "4px", color: "var(--edu-text-muted)", fontSize: "0.775rem" }}>
                              <strong>Issuing Body:</strong> {rule.issuing_authority || "University Senate / Admissions Board"}
                              {rule.document_title && ` • Document: ${rule.document_title}`}
                            </div>
                          )}
                        </div>
                      </div>
                    );
                  })}
                </div>
              )}
            </div>
          )}
        </div>

        {/* Footer */}
        <div
          style={{
            padding: "1rem 1.75rem",
            borderTop: "1px solid var(--edu-border)",
            backgroundColor: "var(--edu-surface-muted)",
            display: "flex",
            justifyContent: "flex-end",
            position: "sticky",
            bottom: 0,
          }}
        >
          <button
            type="button"
            className="btn-ghost"
            onClick={onClose}
            style={{
              padding: "0.5rem 1.25rem",
              borderRadius: "var(--radius-md)",
              fontSize: "0.875rem",
              cursor: "pointer",
            }}
          >
            Close Inspector
          </button>
        </div>
      </div>
    </div>
  );
};

