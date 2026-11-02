"use client";

import React from "react";

interface FirstTimeGuideModalProps {
  isOpen: boolean;
  onClose: () => void;
  onNavigateTab: (tab: string) => void;
}

export const FirstTimeGuideModal: React.FC<FirstTimeGuideModalProps> = ({
  isOpen,
  onClose,
  onNavigateTab,
}) => {
  if (!isOpen) return null;

  const handleAction = (tab: string) => {
    onNavigateTab(tab);
    onClose();
  };

  return (
    <div className="drawer-backdrop" onClick={onClose} role="dialog" aria-modal="true">
      <div
        className="wizard-card"
        onClick={(e) => e.stopPropagation()}
        style={{
          width: "100%",
          maxWidth: "560px",
          margin: "auto",
          position: "relative",
          boxShadow: "var(--shadow-lg)",
          maxHeight: "90vh",
          overflowY: "auto",
        }}
      >
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: "1rem" }}>
          <div>
            <div
              style={{
                display: "inline-block",
                padding: "0.2rem 0.65rem",
                backgroundColor: "var(--edu-primary-light)",
                color: "var(--edu-primary)",
                borderRadius: "var(--radius-full)",
                fontSize: "0.75rem",
                fontWeight: 700,
                marginBottom: "0.35rem",
              }}
            >
              First-Time Student Guide
            </div>
            <h3 style={{ fontSize: "1.35rem", fontWeight: 700, color: "var(--edu-text-main)", margin: 0 }}>
              Welcome to UniAdmission NG 👋
            </h3>
          </div>
          <button
            type="button"
            className="drawer-close-btn"
            onClick={onClose}
            aria-label="Close guide"
          >
            ✕
          </button>
        </div>

        <p style={{ fontSize: "0.9rem", color: "var(--edu-text-muted)", lineHeight: 1.5, marginBottom: "1.25rem" }}>
          This platform helps Nigerian secondary school leavers and UTME candidates check whether they qualify
          for their dream courses before applying, with <strong>100% verified official requirements</strong> and zero guesswork.
        </p>

        {/* 3 Main Paths */}
        <div style={{ display: "flex", flexDirection: "column", gap: "0.85rem", marginBottom: "1.5rem" }}>
          <div
            style={{
              padding: "1rem",
              backgroundColor: "var(--edu-surface-muted)",
              border: "1px solid var(--edu-border)",
              borderRadius: "var(--radius-md)",
              display: "flex",
              alignItems: "flex-start",
              gap: "0.85rem",
            }}
          >
            <div style={{ fontSize: "1.5rem", lineHeight: 1 }}>🎯</div>
            <div style={{ flex: 1 }}>
              <div style={{ fontWeight: 700, color: "var(--edu-text-main)", fontSize: "0.95rem" }}>
                1. Check Eligibility (Recommended)
              </div>
              <div style={{ fontSize: "0.825rem", color: "var(--edu-text-muted)", marginTop: "2px" }}>
                Choose your university, enter your JAMB score and O&apos;Level grades to get an instant, verified eligibility verdict.
              </div>
              <button
                type="button"
                className="btn-primary"
                onClick={() => handleAction("wizard")}
                style={{ fontSize: "0.8rem", padding: "0.4rem 0.85rem", marginTop: "0.5rem" }}
              >
                Start 2-Minute Check →
              </button>
            </div>
          </div>

          <div
            style={{
              padding: "1rem",
              backgroundColor: "var(--edu-surface-muted)",
              border: "1px solid var(--edu-border)",
              borderRadius: "var(--radius-md)",
              display: "flex",
              alignItems: "flex-start",
              gap: "0.85rem",
            }}
          >
            <div style={{ fontSize: "1.5rem", lineHeight: 1 }}>💬</div>
            <div style={{ flex: 1 }}>
              <div style={{ fontWeight: 700, color: "var(--edu-text-main)", fontSize: "0.95rem" }}>
                2. Chat with Guidance Assistant
              </div>
              <div style={{ fontSize: "0.825rem", color: "var(--edu-text-muted)", marginTop: "2px" }}>
                Talk in plain English. Ask questions about cut-off marks, two-sitting rules, or ask what courses suit your score.
              </div>
              <button
                type="button"
                className="btn-secondary"
                onClick={() => handleAction("chat")}
                style={{ fontSize: "0.8rem", padding: "0.4rem 0.85rem", marginTop: "0.5rem" }}
              >
                Open Guidance Chat →
              </button>
            </div>
          </div>

          <div
            style={{
              padding: "1rem",
              backgroundColor: "var(--edu-surface-muted)",
              border: "1px solid var(--edu-border)",
              borderRadius: "var(--radius-md)",
              display: "flex",
              alignItems: "flex-start",
              gap: "0.85rem",
            }}
          >
            <div style={{ fontSize: "1.5rem", lineHeight: 1 }}>📚</div>
            <div style={{ flex: 1 }}>
              <div style={{ fontWeight: 700, color: "var(--edu-text-main)", fontSize: "0.95rem" }}>
                3. Explore 2,123 Approved Programmes
              </div>
              <div style={{ fontSize: "0.825rem", color: "var(--edu-text-muted)", marginTop: "2px" }}>
                Search degrees across 233 Federal, State, and Private universities with official UTME cut-offs and degrees awarded.
              </div>
              <button
                type="button"
                className="btn-secondary"
                onClick={() => handleAction("explore")}
                style={{ fontSize: "0.8rem", padding: "0.4rem 0.85rem", marginTop: "0.5rem" }}
              >
                Browse Course Catalog →
              </button>
            </div>
          </div>
        </div>

        {/* Why Trust Us */}
        <div
          style={{
            padding: "0.75rem 1rem",
            backgroundColor: "var(--edu-primary-light)",
            borderRadius: "var(--radius-md)",
            fontSize: "0.8rem",
            color: "var(--edu-text-main)",
            display: "flex",
            alignItems: "center",
            gap: "0.5rem",
          }}
        >
          <span>🔒</span>
          <span>
            <strong>Zero AI Hallucinations:</strong> All rules are derived strictly from official JAMB e-Brochures and Senate prospectuses.
          </span>
        </div>
      </div>
    </div>
  );
};

