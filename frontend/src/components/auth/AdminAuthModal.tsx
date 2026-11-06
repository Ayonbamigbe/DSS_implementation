"use client";

import React, { useState } from "react";

interface AdminAuthModalProps {
  isOpen: boolean;
  onClose: () => void;
  onAuthorize: (passcode: string) => Promise<boolean> | boolean;
}

export const AdminAuthModal: React.FC<AdminAuthModalProps> = ({
  isOpen,
  onClose,
  onAuthorize,
}) => {
  const [passcode, setPasscode] = useState("");
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  if (!isOpen) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!passcode.trim()) {
      setErrorMsg("Please enter your institutional admin credentials or security key.");
      return;
    }

    setIsSubmitting(true);
    setErrorMsg(null);
    try {
      const success = await onAuthorize(passcode);
      if (success) {
        setErrorMsg(null);
        setPasscode("");
        onClose();
      } else {
        setErrorMsg("Invalid administrative credentials or security passcode. Authentication rejected by server.");
      }
    } catch {
      setErrorMsg("Unable to communicate with the authentication server. Please check connection.");
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div
      className="drawer-backdrop"
      onClick={onClose}
      role="dialog"
      aria-modal="true"
      style={{
        position: "fixed",
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        backgroundColor: "rgba(15, 23, 42, 0.65)",
        backdropFilter: "blur(4px)",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        zIndex: 1100,
        padding: "1rem",
      }}
    >
      <div
        className="wizard-card"
        onClick={(e) => e.stopPropagation()}
        style={{
          width: "100%",
          maxWidth: "460px",
          margin: "auto",
          position: "relative",
          boxShadow: "var(--shadow-lg)",
          backgroundColor: "var(--edu-surface)",
          borderRadius: "var(--radius-lg)",
          border: "1px solid var(--edu-border)",
          padding: "1.75rem",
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
            <h3 style={{ fontSize: "1.25rem", fontWeight: 700, color: "var(--edu-text-main)", margin: 0 }}>
              Staff &amp; Policy Authorization
            </h3>
          </div>
          <button
            type="button"
            className="drawer-close-btn"
            onClick={onClose}
            aria-label="Close dialog"
            style={{
              background: "none",
              border: "none",
              fontSize: "1.35rem",
              color: "var(--edu-text-subtle)",
              cursor: "pointer",
            }}
          >
            ✕
          </button>
        </div>

        <p style={{ fontSize: "0.875rem", color: "var(--edu-text-muted)", marginBottom: "1.25rem", lineHeight: 1.5 }}>
          Access to rule extraction, policy editing, and candidate rule approval is restricted to authorized university policy officers and admissions administrators. Authentication is verified server-side.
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
              lineHeight: 1.45,
            }}
          >
            {errorMsg}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div style={{ marginBottom: "1.25rem" }}>
            <label
              htmlFor="admin-security-passcode"
              style={{
                display: "block",
                fontSize: "0.8rem",
                fontWeight: 600,
                color: "var(--edu-text-main)",
                marginBottom: "0.35rem",
              }}
            >
              Administrative Key / Passcode
            </label>
            <input
              id="admin-security-passcode"
              type="password"
              className="form-input"
              placeholder="Enter institutional admin security key..."
              value={passcode}
              onChange={(e) => setPasscode(e.target.value)}
              disabled={isSubmitting}
              autoFocus
              style={{ width: "100%" }}
            />
          </div>

          <div style={{ display: "flex", justifyContent: "flex-end", gap: "0.75rem" }}>
            <button
              type="button"
              className="btn-ghost"
              onClick={onClose}
              disabled={isSubmitting}
            >
              Cancel
            </button>
            <button
              type="submit"
              className="btn-primary"
              disabled={isSubmitting || !passcode.trim()}
              style={{ minWidth: "140px" }}
            >
              {isSubmitting ? "Authenticating..." : "Authorize Access →"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};
