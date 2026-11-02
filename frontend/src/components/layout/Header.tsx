"use client";

import React from "react";

interface HeaderProps {
  activeTab: string;
  setActiveTab: (tab: string) => void;
  apiConnected: boolean;
  isStaffMode: boolean;
  isAdminAuthorized: boolean;
  onOpenAuthModal: () => void;
  onLogoutAdmin: () => void;
  theme: "light" | "dark";
  onToggleTheme: () => void;
}

export const Header: React.FC<HeaderProps> = ({
  activeTab,
  setActiveTab,
  apiConnected,
  isStaffMode,
  isAdminAuthorized,
  onOpenAuthModal,
  onLogoutAdmin,
  theme,
  onToggleTheme,
}) => {
  return (
    <header className="header-container">
      <div className="header-content">
        <a
          href="#"
          className="brand-wrapper"
          onClick={(e) => {
            e.preventDefault();
            setActiveTab("home");
          }}
          aria-label="UniAdmission Nigeria Home"
        >
          <div className="brand-logo-icon">UA</div>
          <div className="brand-title">
            <span>UniAdmission NG</span>
            <span className="brand-sub">Admission Guidance &amp; Eligibility</span>
          </div>
        </a>

        {/* Navigation */}
        <nav className="nav-links" aria-label="Main Navigation">
          <button
            className={`nav-btn ${activeTab === "home" ? "active" : ""}`}
            onClick={() => setActiveTab("home")}
          >
            Home
          </button>
          <button
            className={`nav-btn ${activeTab === "wizard" ? "active" : ""}`}
            onClick={() => setActiveTab("wizard")}
          >
            Check Eligibility
          </button>
          <button
            className={`nav-btn ${activeTab === "explore" ? "active" : ""}`}
            onClick={() => setActiveTab("explore")}
          >
            Explore Courses
          </button>
          <button
            className={`nav-btn ${activeTab === "chat" ? "active" : ""}`}
            onClick={() => setActiveTab("chat")}
          >
            Guidance Assistant
          </button>
          <button
            className={`nav-btn ${activeTab === "audit" ? "active" : ""}`}
            onClick={() => setActiveTab("audit")}
          >
            System Audit
          </button>
          <button
            className={`nav-btn ${activeTab === "help" ? "active" : ""}`}
            onClick={() => setActiveTab("help")}
          >
            Help &amp; FAQs
          </button>

          {/* If Authorized Staff Mode is on, show staff tabs */}
          {isStaffMode && isAdminAuthorized && (
            <>
              <button
                className={`nav-btn ${activeTab === "policy" ? "active" : ""}`}
                onClick={() => setActiveTab("policy")}
                style={{ color: "var(--edu-secondary)", fontWeight: 600 }}
              >
                Policy Documents
              </button>
              <button
                className={`nav-btn ${activeTab === "hitl" ? "active" : ""}`}
                onClick={() => setActiveTab("hitl")}
                style={{ color: "var(--edu-secondary)", fontWeight: 600 }}
              >
                Rule Auditor (HITL)
              </button>
            </>
          )}
        </nav>

        {/* Right Action Bar: Theme Toggle + Admin Auth + Status */}
        <div style={{ display: "flex", alignItems: "center", gap: "0.6rem" }}>
          {/* Dark / Light Mode Toggle */}
          <button
            type="button"
            onClick={onToggleTheme}
            aria-label={`Switch to ${theme === "dark" ? "light" : "dark"} mode`}
            title={`Switch to ${theme === "dark" ? "light" : "dark"} mode`}
            style={{
              background: "none",
              border: "1px solid var(--edu-border)",
              borderRadius: "var(--radius-full)",
              width: "34px",
              height: "34px",
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              cursor: "pointer",
              fontSize: "1rem",
              color: "var(--edu-text-main)",
              backgroundColor: "var(--edu-surface)",
              transition: "all 0.15s ease",
            }}
          >
            {theme === "dark" ? "☀️" : "🌙"}
          </button>

          {/* Staff Mode Access with Authorization Boundary */}
          {isAdminAuthorized ? (
            <div style={{ display: "flex", alignItems: "center", gap: "0.35rem" }}>
              <button
                type="button"
                className="staff-toggle-btn active"
                onClick={() => {
                  if (activeTab !== "policy" && activeTab !== "hitl") {
                    setActiveTab("policy");
                  }
                }}
                title="Admin Policy Mode active"
                style={{
                  backgroundColor: "var(--edu-primary)",
                  color: "#ffffff",
                  border: "1px solid var(--edu-primary)",
                }}
              >
                <span>Staff: Authorized</span>
              </button>
              <button
                type="button"
                onClick={onLogoutAdmin}
                title="Log out of Staff Mode"
                style={{
                  padding: "0.35rem 0.65rem",
                  fontSize: "0.75rem",
                  color: "var(--status-ineligible)",
                  backgroundColor: "var(--edu-surface)",
                  border: "1px solid var(--edu-border)",
                  borderRadius: "var(--radius-full)",
                  cursor: "pointer",
                  fontWeight: 500,
                }}
              >
                Logout
              </button>
            </div>
          ) : (
            <button
              type="button"
              className="staff-toggle-btn"
              onClick={onOpenAuthModal}
              title="Restricted Staff & Policy Mode (Requires Passcode)"
            >
              <span>Staff Access 🔒</span>
            </button>
          )}

          {/* Status Indicator Dot */}
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: "4px",
              fontSize: "0.75rem",
              fontWeight: 500,
              color: apiConnected ? "var(--status-eligible)" : "var(--status-ineligible)",
            }}
            title={apiConnected ? "Admission logic server is online" : "System is connecting"}
          >
            <span
              style={{
                width: "8px",
                height: "8px",
                borderRadius: "50%",
                backgroundColor: apiConnected ? "var(--status-eligible)" : "var(--status-ineligible)",
              }}
            ></span>
          </div>
        </div>
      </div>
    </header>
  );
};
