"use client";

import React, { useState } from "react";
import { COMMON_OLEVEL_SUBJECTS } from "@/types/admission";

interface Step2Props {
  utmeScore: number;
  setUtmeScore: (score: number) => void;
  utmeSubjects: string[];
  setUtmeSubjects: (subs: string[]) => void;
  onNext: () => void;
  onBack: () => void;
}

export const Step2JambDetails: React.FC<Step2Props> = ({
  utmeScore,
  setUtmeScore,
  utmeSubjects,
  setUtmeSubjects,
  onNext,
  onBack,
}) => {
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const handleScoreChange = (val: number) => {
    setUtmeScore(val);
    if (val < 0 || val > 400) {
      setErrorMsg("Your JAMB score should be between 0 and 400.");
    } else {
      setErrorMsg(null);
    }
  };

  const handleSubjectChange = (idx: number, newSubject: string) => {
    // Check if duplicate
    const current = [...utmeSubjects];
    const isDuplicate = current.some((s, i) => i !== idx && s.toLowerCase() === newSubject.toLowerCase());
    if (isDuplicate) {
      setErrorMsg(`You have already chosen ${newSubject}. Please select 4 distinct JAMB subjects.`);
      return;
    }
    setErrorMsg(null);
    current[idx] = newSubject;
    setUtmeSubjects(current);
  };

  const handleContinue = () => {
    if (utmeScore < 0 || utmeScore > 400) {
      setErrorMsg("Please enter a valid JAMB score between 0 and 400.");
      return;
    }
    // Check distinct 4 subjects
    const distinct = new Set(utmeSubjects.map((s) => s.toLowerCase()));
    if (distinct.size < 4) {
      setErrorMsg("Your 4 JAMB subjects must all be unique.");
      return;
    }
    setErrorMsg(null);
    onNext();
  };

  const availableSubjects = COMMON_OLEVEL_SUBJECTS.filter((s) => s !== "English Language");

  return (
    <div className="wizard-card">
      {/* First-Time User Context Pill */}
      <div className="step-guidance-pill">
        <span>💡</span>
        <span>
          <strong>Step 2 of 4:</strong> Enter your total UTME score (out of 400). English Language is compulsory and pre-selected. Pick your other 3 exact JAMB subjects.
        </span>
      </div>

      <div className="wizard-card-header">
        <h2 className="wizard-step-title">Tell Us About Your JAMB Results</h2>
        <p className="wizard-step-subtext">
          Enter your aggregate UTME score and the 4 subjects you sat for in your examination.
        </p>
      </div>

      {errorMsg && (
        <div
          style={{
            padding: "0.75rem 1rem",
            backgroundColor: "var(--status-ineligible-bg)",
            border: "1px solid var(--status-ineligible-border)",
            borderRadius: "var(--radius-md)",
            color: "var(--status-ineligible)",
            fontSize: "0.875rem",
            marginBottom: "1.25rem",
          }}
        >
          {errorMsg}
        </div>
      )}

      <div className="form-group">
        <label className="form-label" htmlFor="jamb-score">
          JAMB UTME Aggregate Score (0 – 400)
        </label>
        <input
          id="jamb-score"
          type="number"
          className="form-input"
          value={utmeScore || ""}
          onChange={(e) => handleScoreChange(Number(e.target.value))}
          placeholder="e.g. 245"
          min={0}
          max={400}
          style={{ maxWidth: "240px", fontSize: "1.1rem", fontWeight: 600 }}
        />
        <div className="form-hint">
          National JAMB scores range from 0 to 400 points.
        </div>
      </div>

      <div style={{ marginTop: "1.75rem" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", marginBottom: "0.5rem" }}>
          <label className="form-label" style={{ marginBottom: 0 }}>
            Your 4 JAMB Examination Subjects
          </label>
          <span style={{ fontSize: "0.8rem", color: "var(--edu-primary)", fontWeight: 500 }}>
            English Language is compulsory for all candidates
          </span>
        </div>

        <div className="sub-grid" style={{ marginTop: "0.75rem" }}>
          {/* Subject 1: English */}
          <div>
            <span style={{ fontSize: "0.8rem", color: "var(--edu-text-subtle)", display: "block", marginBottom: "4px" }}>
              Subject 1 (Compulsory)
            </span>
            <input
              type="text"
              className="form-input"
              value="English Language"
              disabled
              style={{ backgroundColor: "var(--edu-surface-muted)", cursor: "not-allowed", fontWeight: 500 }}
            />
          </div>

          {/* Subjects 2, 3, 4 */}
          {[1, 2, 3].map((idx) => (
            <div key={idx}>
              <span style={{ fontSize: "0.8rem", color: "var(--edu-text-subtle)", display: "block", marginBottom: "4px" }}>
                Subject {idx + 1}
              </span>
              <select
                className="form-select"
                value={utmeSubjects[idx] || availableSubjects[idx]}
                onChange={(e) => handleSubjectChange(idx, e.target.value)}
              >
                {availableSubjects.map((s) => (
                  <option key={s} value={s}>
                    {s}
                  </option>
                ))}
              </select>
            </div>
          ))}
        </div>
      </div>

      <div style={{ display: "flex", justifyContent: "space-between", marginTop: "2.5rem" }}>
        <button className="btn-secondary" onClick={onBack}>
          ← Back
        </button>
        <button className="btn-primary" onClick={handleContinue}>
          Continue to O&apos;Level Results →
        </button>
      </div>
    </div>
  );
};

