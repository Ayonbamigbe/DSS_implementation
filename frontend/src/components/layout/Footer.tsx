"use client";

import React from "react";

interface FooterProps {
  onNavigate: (tab: string) => void;
}

export const Footer: React.FC<FooterProps> = ({ onNavigate }) => {
  return (
    <footer className="footer-container">
      <div className="footer-content">
        <div className="footer-disclaimer">
          <strong>Important Statutory Disclaimer:</strong> This decision support tool provides guidance
          based on available, reviewed admission requirements from JAMB brochures and university prospectuses.
          Meeting the admission requirements does not guarantee admission. Final admission decisions and quotas
          are determined solely by the respective tertiary institutions and regulatory authorities.
        </div>

        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", flexWrap: "wrap", gap: "1rem" }}>
          <div>
            <div style={{ fontWeight: 600, color: "var(--edu-text-main)", marginBottom: "0.25rem" }}>
              UniAdmission NG Decision Support System
            </div>
            <div style={{ fontSize: "0.8rem", color: "var(--edu-text-subtle)" }}>
              MSc Software Engineering Dissertation Research • Department of Software Engineering, Faculty of Computing, University of Ibadan
            </div>
          </div>

          <div style={{ display: "flex", gap: "1.25rem", fontSize: "0.85rem" }}>
            <button
              onClick={() => onNavigate("wizard")}
              style={{ background: "none", border: "none", color: "var(--edu-primary)", cursor: "pointer", fontWeight: 500 }}
            >
              Check Eligibility
            </button>
            <button
              onClick={() => onNavigate("explore")}
              style={{ background: "none", border: "none", color: "var(--edu-primary)", cursor: "pointer", fontWeight: 500 }}
            >
              Explore Courses
            </button>
            <button
              onClick={() => onNavigate("audit")}
              style={{ background: "none", border: "none", color: "var(--edu-primary)", cursor: "pointer", fontWeight: 500 }}
            >
              System Audit
            </button>
            <button
              onClick={() => onNavigate("help")}
              style={{ background: "none", border: "none", color: "var(--edu-primary)", cursor: "pointer", fontWeight: 500 }}
            >
              Help &amp; FAQs
            </button>
          </div>
        </div>
      </div>
    </footer>
  );
};

