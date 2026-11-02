"use client";

import React, { useState } from "react";

interface AdminAuthModalProps {
  isOpen: boolean;
  onClose: () => void;
  onAuthorize: (passcode: string) => boolean;
}

export const AdminAuthModal: React.FC<AdminAuthModalProps> = ({
  isOpen,
  onClose,
  onAuthorize,
}) => {
  const [passcode, setPasscode] = useState("");
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  if (!isOpen) return null;

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!passcode.trim()) {
      setErrorMsg("Please enter the institutional admin security key.");
      return;
    }

    const success = onAuthorize(passcode);
    if (success) {
      setErrorMsg(null);
      setPasscode("");
      onClose();
    } else {
      setErrorMsg("Invalid authorization passcode. Please verify your credentials.");
    }
  };

  return (
    <div className="drawer-backdrop" onClick={onClose} role="dialog" aria-modal="true">
      <div
        className="wizard-card"
        onClick={(e) => e.stopPropagation()}
        style={{
          width: "100%",
          maxWidth: "460px",
          margin: "auto",
          position: "relative",
          boxShadow: "var(--shadow-lg)",
        }}
      >
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: "1rem" }}>
          <div>
            <div
              style={{
                display: "inline-block",
                padding: "0.2rem 0.6rem",
                backgroundColor: "var(--edu-secondary-light)",
                color: "var(--edu-secondary)",
                borderRadius: "var(--radius-full)",
                fontSize: "0.75rem",
                fontWeight: 700,
                marginBottom: "0.4rem",
              }}
            >
              Restricted Area
            </div>
            <h3 style={{ fontSize: "1.25rem", fontWeight: 700, color: "var(--edu-text-main)" }}>
              Staff &amp; Policy Authorization
            </h3>
          </div>
          <button
            type="button"
            className="drawer-close-btn"
            onClick={onClose}
            aria-label="Close dialog"
          >
            ✕
          </button>
        </div>

        <p style={{ fontSize: "0.875rem", color: "var(--edu-text-muted)", marginBottom: "1.25rem", lineHeight: 1.5 }}>
          Access to rule extraction, policy editing, and candidate rule approval is restricted to authorized university policy officers and admissions administrators.
        </p>

        {errorMsg && (
          <div
            style={{
              padding: "0.6rem 0.9rem",
              backgroundColor: "var(--status-ineligible-bg)",
              border: "1px solid var(--status-ineligible-border)",
              borderRadius: "var(--radius-md)",
              color: "var(--status-ineligible)",
              fontSize: "0.825rem",
              marginBottom: "1rem",
            }}
          >
            {errorMsg}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label className="form-label" htmlFor="admin-passcode">
              Admin Passcode / Security Key
            </label>
            <input
              id="admin-passcode"
              type="password"
              className="form-input"
              placeholder="Enter admin passcode..."
              value={passcode}
              onChange={(e) => {
                setPasscode(e.target.value);
                setErrorMsg(null);
              }}
              autoFocus
            />
            <div className="form-hint" style={{ marginTop: "6px" }}>
              Academic Review Demo Passcode: <code style={{ color: "var(--edu-primary)", fontWeight: 600, fontFamily: "var(--font-mono)" }}>admin2025</code>
            </div>
          </div>

          <div style={{ display: "flex", justifyContent: "flex-end", gap: "0.75rem", marginTop: "1.5rem" }}>
            <button type="button" className="btn-secondary" onClick={onClose}>
              Cancel
            </button>
            <button type="submit" className="btn-primary">
              Authorize Access →
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

