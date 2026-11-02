"use client";

import React from "react";

interface HowItWorksProps {
  onStartWizard: () => void;
}

export const HowItWorks: React.FC<HowItWorksProps> = ({ onStartWizard }) => {
  return (
    <section className="how-it-works-section">
      <div className="container">
        <div className="section-header">
          <h2 className="section-title">How UniAdmission Works</h2>
          <p className="section-subtext">
            Three simple steps to understand your admission eligibility before submitting your application.
          </p>
        </div>

        <div className="steps-grid">
          <div className="step-card">
            <div className="step-badge">1</div>
            <h3 className="step-title">Choose Your University &amp; Course</h3>
            <p className="step-desc">
              Select your target Nigerian university and preferred degree programme. We fetch the official admission criteria directly from verified publications.
            </p>
          </div>

          <div className="step-card">
            <div className="step-badge">2</div>
            <h3 className="step-title">Enter Your Academic Details</h3>
            <p className="step-desc">
              Provide your JAMB UTME aggregate score, 4-subject combination, and your WAEC or NECO O&apos;Level grades across one or two sittings.
            </p>
          </div>

          <div className="step-card">
            <div className="step-badge">3</div>
            <h3 className="step-title">Get Your Eligibility Result</h3>
            <p className="step-desc">
              Receive a clear, plain-language result explaining satisfied and missing requirements, backed by official citations and recommendations for allied courses.
            </p>
          </div>
        </div>

        <div style={{ textAlign: "center", marginTop: "2.5rem" }}>
          <button className="btn-primary" onClick={onStartWizard}>
            Start Your Free Assessment Now →
          </button>
        </div>
      </div>
    </section>
  );
};

