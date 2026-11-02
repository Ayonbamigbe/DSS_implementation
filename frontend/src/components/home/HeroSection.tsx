"use client";

import React from "react";

interface HeroSectionProps {
  onStartWizard: () => void;
  onExploreCourses: () => void;
}

export const HeroSection: React.FC<HeroSectionProps> = ({
  onStartWizard,
  onExploreCourses,
}) => {
  return (
    <section className="hero-section">
      <div className="container">
        <div className="hero-pill">
          <span className="hero-pill-dot"></span>
          <span>Official Nigerian Admission Guidelines</span>
        </div>

        <h1 className="hero-title">
          Not Sure If You Qualify for Your Dream Course?
        </h1>

        <p className="hero-description">
          Check whether your JAMB score, subject combination, and O&apos;Level results meet the
          actual requirements for your preferred university and course — with clear explanations and alternative options.
        </p>

        <div className="hero-cta-group">
          <button className="btn-primary" onClick={onStartWizard}>
            <span>Check My Eligibility</span>
            <span>→</span>
          </button>
          <button className="btn-secondary" onClick={onExploreCourses}>
            <span>Explore Courses</span>
          </button>
        </div>

        <div className="trust-banner">
          <div className="trust-item">
            <span>✓</span>
            <span>Verified JAMB &amp; University Prospectuses</span>
          </div>
          <div className="trust-item">
            <span>✓</span>
            <span>Accurate WAEC &amp; NECO Sitting Rules</span>
          </div>
          <div className="trust-item">
            <span>✓</span>
            <span>Zero Hallucination — Clear Explanations</span>
          </div>
        </div>
      </div>
    </section>
  );
};

