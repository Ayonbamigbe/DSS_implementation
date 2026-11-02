"use client";

import React from "react";
import { Institution, Programme } from "@/types/admission";

interface Step1Props {
  institutions: Institution[];
  programmes: Programme[];
  selectedInstId: number | "";
  selectedProgId: number | "";
  onInstitutionChange: (id: number) => void;
  onProgrammeChange: (id: number) => void;
  onNext: () => void;
}

export const Step1UniversityCourse: React.FC<Step1Props> = ({
  institutions,
  programmes,
  selectedInstId,
  selectedProgId,
  onInstitutionChange,
  onProgrammeChange,
  onNext,
}) => {
  const progsForInst = programmes.filter((p) =>
    selectedInstId ? p.institution_id === selectedInstId : true
  );

  const selectedProg = programmes.find((p) => p.id === selectedProgId);

  return (
    <div className="wizard-card">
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
          <option value="" disabled>-- Select a University --</option>
          {institutions.map((inst) => (
            <option key={inst.id} value={inst.id}>
              {inst.name} ({inst.code}) — {inst.institution_type} University ({inst.state} State)
            </option>
          ))}
        </select>
        <div className="form-hint">
          Currently seeded with accredited federal, state, and private universities.
        </div>
      </div>

      <div className="form-group">
        <label className="form-label" htmlFor="prog-select">
          Preferred Course of Study
        </label>
        <select
          id="prog-select"
          className="form-select"
          value={selectedProgId}
          onChange={(e) => onProgrammeChange(Number(e.target.value))}
          disabled={!selectedInstId || progsForInst.length === 0}
        >
          {progsForInst.length === 0 ? (
            <option value="">No courses available for this university</option>
          ) : (
            progsForInst.map((p) => (
              <option key={p.id} value={p.id}>
                {p.name} ({p.degree_awarded}) — Faculty of {p.faculty_name} (Cut-off: {p.min_score})
              </option>
            ))
          )}
        </select>
        {selectedProg && (
          <div className="form-hint" style={{ color: "var(--edu-primary)", fontWeight: 500 }}>
            Minimum UTME Benchmark for this course: <strong>{selectedProg.min_score} points</strong>
          </div>
        )}
      </div>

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

