"use client";

import React from "react";
import { Institution, Programme, AssessmentUserRole } from "@/types/admission";

interface Step1Props {
  institutions: Institution[];
  programmes: Programme[];
  selectedInstId: number | "";
  selectedProgId: number | "";
  onInstitutionChange: (id: number) => void;
  onProgrammeChange: (id: number) => void;
  onNext: () => void;
  userRole?: AssessmentUserRole;
  onUserRoleChange?: (role: AssessmentUserRole) => void;
  studentName?: string;
  onStudentNameChange?: (name: string) => void;
}

export const Step1UniversityCourse: React.FC<Step1Props> = ({
  institutions,
  programmes,
  selectedInstId,
  selectedProgId,
  onInstitutionChange,
  onProgrammeChange,
  onNext,
  userRole = "candidate",
  onUserRoleChange,
  studentName = "",
  onStudentNameChange,
}) => {
  const progsForInst = programmes.filter((p) =>
    selectedInstId ? p.institution_id === selectedInstId : true
  );

  const selectedProg = programmes.find((p) => p.id === selectedProgId);

  return (
    <div className="wizard-card">
      {/* Stakeholder Role Selector (Figure 3.3) */}
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "1.25rem", flexWrap: "wrap", gap: "0.75rem", paddingBottom: "1rem", borderBottom: "1px solid var(--edu-border)" }}>
        <div>
          <span style={{ fontSize: "0.75rem", fontWeight: 700, textTransform: "uppercase", color: "var(--edu-text-subtle)", letterSpacing: "0.5px" }}>
            Assessment Mode / User Role:
          </span>
          <div style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)" }}>
            {userRole === "counsellor"
              ? "Secondary-School Guidance Counsellor auditing a student's profile"
              : "Prospective Candidate conducting a self-assessment"}
          </div>
        </div>

        {onUserRoleChange && (
          <div style={{ display: "flex", gap: "0.4rem", backgroundColor: "var(--edu-surface-muted)", padding: "3px", borderRadius: "var(--radius-full)" }}>
            <button
              type="button"
              onClick={() => onUserRoleChange("candidate")}
              style={{
                padding: "0.35rem 0.85rem",
                fontSize: "0.8rem",
                fontWeight: userRole === "candidate" ? 600 : 400,
                borderRadius: "var(--radius-full)",
                border: "none",
                cursor: "pointer",
                backgroundColor: userRole === "candidate" ? "var(--edu-primary)" : "transparent",
                color: userRole === "candidate" ? "#ffffff" : "var(--edu-text-muted)",
                transition: "all 0.15s ease",
              }}
            >
              👤 Candidate Self-Check
            </button>
            <button
              type="button"
              onClick={() => onUserRoleChange("counsellor")}
              style={{
                padding: "0.35rem 0.85rem",
                fontSize: "0.8rem",
                fontWeight: userRole === "counsellor" ? 600 : 400,
                borderRadius: "var(--radius-full)",
                border: "none",
                cursor: "pointer",
                backgroundColor: userRole === "counsellor" ? "var(--edu-secondary)" : "transparent",
                color: userRole === "counsellor" ? "#ffffff" : "var(--edu-text-muted)",
                transition: "all 0.15s ease",
              }}
            >
              🎓 Guidance Counsellor
            </button>
          </div>
        )}
      </div>

      {/* Guidance Counsellor Student Reference Field */}
      {userRole === "counsellor" && (
        <div style={{ padding: "0.9rem", backgroundColor: "rgba(13, 148, 136, 0.08)", borderRadius: "var(--radius-md)", border: "1px solid rgba(13, 148, 136, 0.25)", marginBottom: "1.25rem" }}>
          <label className="form-label" htmlFor="student-name-input" style={{ color: "var(--edu-secondary)", fontWeight: 700 }}>
            Student / Candidate Identifier (Optional for Counsellor Records)
          </label>
          <input
            id="student-name-input"
            type="text"
            className="form-input"
            placeholder="e.g. Adebayo Blessing (JAMB Reg: 2025102934 / St. Gregory's College)"
            value={studentName}
            onChange={(e) => onStudentNameChange && onStudentNameChange(e.target.value)}
          />
          <span className="form-hint" style={{ marginTop: "4px" }}>
            Included on the official policy-grounded counsellor advisory report brief.
          </span>
        </div>
      )}

      {/* First-Time User Context Pill */}
      <div className="step-guidance-pill">
        <span>💡</span>
        <span>
          <strong>Step 1 of 4:</strong> Select the target university and degree course to evaluate. Requirements reflect official JAMB brochures and university prospectuses.
        </span>
      </div>

      <div className="wizard-card-header">
        <h2 className="wizard-step-title">Where Would You Like to Study?</h2>
        <p className="wizard-step-subtext">
          Select your target tertiary institution and preferred degree course to view official admission criteria.
        </p>
      </div>

      <div className="form-group">
        <label className="form-label" htmlFor="inst-select">
          Preferred University
        </label>
        <select
          id="inst-select"
          className="form-select"
          value={selectedInstId}
          onChange={(e) => onInstitutionChange(Number(e.target.value))}
        >
          <option value="" disabled>
            Select a tertiary institution ({institutions.length} available)
          </option>
          {institutions.map((inst) => (
            <option key={inst.id} value={inst.id}>
              {inst.name} ({inst.code}) — {inst.state} State ({inst.institution_type})
            </option>
          ))}
        </select>
        <span className="form-hint">
          Includes Federal, State, and accredited Private universities across Nigeria.
        </span>
      </div>

      <div className="form-group">
        <label className="form-label" htmlFor="prog-select">
          Degree Programme (Course of Study)
        </label>
        <select
          id="prog-select"
          className="form-select"
          value={selectedProgId}
          onChange={(e) => onProgrammeChange(Number(e.target.value))}
          disabled={!selectedInstId}
        >
          <option value="" disabled>
            {selectedInstId ? "Select a course" : "First select a university above"}
          </option>
          {progsForInst.map((prog) => (
            <option key={prog.id} value={prog.id}>
              {prog.name} ({prog.degree_awarded}) — Faculty of {prog.faculty_name} (UTME Cut-off: {prog.min_score})
            </option>
          ))}
        </select>
      </div>

      {selectedProg && (
        <div className="inst-meta-banner">
          <div>
            <strong>Selected: </strong>
            <span>
              {selectedProg.name} ({selectedProg.degree_awarded}) at {selectedProg.institution_name}
            </span>
          </div>
          <div style={{ marginTop: "4px", fontSize: "0.8rem", color: "var(--edu-text-muted)" }}>
            Faculty: {selectedProg.faculty_name} • Minimum UTME Benchmark:{" "}
            <strong>{selectedProg.min_score} / 400</strong>
          </div>
        </div>
      )}

      <div style={{ display: "flex", justifyContent: "flex-end", marginTop: "2rem" }}>
        <button
          className="btn-primary"
          onClick={onNext}
          disabled={!selectedInstId || !selectedProgId}
        >
          Continue to JAMB Details →
        </button>
      </div>
    </div>
  );
};
