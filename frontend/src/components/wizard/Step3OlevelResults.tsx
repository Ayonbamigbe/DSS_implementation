"use client";

import React from "react";
import { OLevelItem, COMMON_OLEVEL_SUBJECTS, GRADES, CREDIT_GRADES } from "@/types/admission";

interface Step3Props {
  sittingsCount: number;
  setSittingsCount: (count: number) => void;
  olevelRows: OLevelItem[];
  setOlevelRows: React.Dispatch<React.SetStateAction<OLevelItem[]>>;
  onNext: () => void;
  onBack: () => void;
}

export const Step3OlevelResults: React.FC<Step3Props> = ({
  sittingsCount,
  setSittingsCount,
  olevelRows,
  setOlevelRows,
  onNext,
  onBack,
}) => {
  const creditCount = olevelRows.filter((r) => CREDIT_GRADES.includes(r.grade)).length;

  const handleAddSubject = () => {
    // Pick first subject not already added
    const existing = new Set(olevelRows.map((r) => r.subject));
    const nextSubject = COMMON_OLEVEL_SUBJECTS.find((s) => !existing.has(s)) || "Economics";
    setOlevelRows((prev) => [
      ...prev,
      { subject: nextSubject, grade: "C5", sitting_number: 1 },
    ]);
  };

  const handleRemoveSubject = (idx: number) => {
    if (olevelRows.length <= 1) return;
    setOlevelRows(olevelRows.filter((_, i) => i !== idx));
  };

  const handleSubjectChange = (idx: number, subject: string) => {
    const updated = [...olevelRows];
    updated[idx].subject = subject;
    setOlevelRows(updated);
  };

  const handleGradeChange = (idx: number, grade: string) => {
    const updated = [...olevelRows];
    updated[idx].grade = grade;
    setOlevelRows(updated);
  };

  const handleSittingChange = (idx: number, sitting: number) => {
    const updated = [...olevelRows];
    updated[idx].sitting_number = sitting;
    setOlevelRows(updated);
  };

  return (
    <div className="wizard-card">
      {/* First-Time User Context Pill */}
      <div className="step-guidance-pill">
        <span>💡</span>
        <span>
          <strong>Step 3 of 4:</strong> Enter your WAEC, NECO, or NABTEB results. Credit passes are <strong>A1 to C6</strong>. Pass (D7, E8) and Fail (F9) do not count towards statutory admission.
        </span>
      </div>

      <div className="wizard-card-header">
        <h2 className="wizard-step-title">Add Your WAEC or NECO Results</h2>
        <p className="wizard-step-subtext">
          Enter your O&apos;Level grades. In Nigeria, grades A1 through C6 are considered Credit passes.
        </p>
      </div>

      {/* Sittings selector */}
      <div className="form-group" style={{ maxWidth: "340px" }}>
        <label className="form-label" htmlFor="sittings-count">
          Number of Examination Sittings
        </label>
        <select
          id="sittings-count"
          className="form-select"
          value={sittingsCount}
          onChange={(e) => setSittingsCount(Number(e.target.value))}
        >
          <option value={1}>1 Sitting (Single WAEC or NECO Certificate)</option>
          <option value={2}>2 Sittings (Combined WAEC + NECO Certificates)</option>
        </select>
        <div className="form-hint">
          {sittingsCount === 1 ? (
            <span>Single sitting is accepted by 100% of Nigerian faculties.</span>
          ) : (
            <span style={{ color: "var(--status-indeterminate)" }}>
              Note: Certain faculties (such as Medicine at UNILAG and UI) strictly reject two sittings.
            </span>
          )}
        </div>
      </div>

      {/* Credit Summary Banner */}
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          padding: "0.85rem 1.25rem",
          backgroundColor: creditCount >= 5 ? "var(--status-eligible-bg)" : "var(--status-indeterminate-bg)",
          border: `1px solid ${creditCount >= 5 ? "var(--status-eligible-border)" : "var(--status-indeterminate-border)"}`,
          borderRadius: "var(--radius-md)",
          margin: "1.5rem 0",
        }}
      >
        <div>
          <strong style={{ color: creditCount >= 5 ? "var(--status-eligible)" : "var(--status-indeterminate)" }}>
            Credit Passes Recorded: {creditCount} of {olevelRows.length} subjects
          </strong>
          <div style={{ fontSize: "0.8rem", color: "var(--edu-text-muted)" }}>
            Most Nigerian degree programmes require a minimum of 5 credit passes (A1 - C6) in relevant subjects.
          </div>
        </div>

        <button
          type="button"
          className="btn-secondary"
          onClick={handleAddSubject}
          style={{ fontSize: "0.85rem", padding: "0.45rem 0.9rem" }}
        >
          + Add Another Subject
        </button>
      </div>

      {/* Subject rows */}
      <div style={{ display: "flex", flexDirection: "column", gap: "0.85rem" }}>
        {olevelRows.map((row, idx) => {
          const isCredit = CREDIT_GRADES.includes(row.grade);
          return (
            <div key={idx} className="olevel-row-card">
              <div className="olevel-row-header">
                <span style={{ fontSize: "0.85rem", fontWeight: 600, color: "var(--edu-text-main)" }}>
                  Subject #{idx + 1}
                </span>
                {olevelRows.length > 1 && (
                  <button
                    type="button"
                    className="btn-remove-subject"
                    onClick={() => handleRemoveSubject(idx)}
                    aria-label={`Remove subject ${row.subject}`}
                  >
                    Remove
                  </button>
                )}
              </div>

              <div
                style={{
                  display: "grid",
                  gridTemplateColumns: sittingsCount > 1 ? "2fr 1.2fr 1fr" : "2fr 1.2fr",
                  gap: "0.75rem",
                  alignItems: "center",
                }}
              >
                <div>
                  <label className="form-hint" style={{ marginBottom: "2px", display: "block" }}>
                    Subject
                  </label>
                  <select
                    className="form-select"
                    value={row.subject}
                    onChange={(e) => handleSubjectChange(idx, e.target.value)}
                  >
                    {COMMON_OLEVEL_SUBJECTS.map((s) => (
                      <option key={s} value={s}>
                        {s}
                      </option>
                    ))}
                  </select>
                </div>

                <div>
                  <label className="form-hint" style={{ marginBottom: "2px", display: "block" }}>
                    Grade Achieved
                  </label>
                  <select
                    className="form-select"
                    value={row.grade}
                    onChange={(e) => handleGradeChange(idx, e.target.value)}
                    style={{
                      fontWeight: 600,
                      color: isCredit ? "var(--status-eligible)" : "var(--status-ineligible)",
                    }}
                  >
                    {GRADES.map((g) => (
                      <option key={g} value={g}>
                        {g} {CREDIT_GRADES.includes(g) ? "(Credit Pass)" : "(Below Credit)"}
                      </option>
                    ))}
                  </select>
                </div>

                {sittingsCount > 1 && (
                  <div>
                    <label className="form-hint" style={{ marginBottom: "2px", display: "block" }}>
                      Sitting
                    </label>
                    <select
                      className="form-select"
                      value={row.sitting_number}
                      onChange={(e) => handleSittingChange(idx, Number(e.target.value))}
                    >
                      <option value={1}>1st Sitting</option>
                      <option value={2}>2nd Sitting</option>
                    </select>
                  </div>
                )}
              </div>
            </div>
          );
        })}
      </div>

      <div style={{ display: "flex", justifyContent: "space-between", marginTop: "2.5rem" }}>
        <button className="btn-secondary" onClick={onBack}>
          ← Back
        </button>
        <button className="btn-primary" onClick={onNext}>
          Continue to Review &amp; Check →
        </button>
      </div>
    </div>
  );
};

