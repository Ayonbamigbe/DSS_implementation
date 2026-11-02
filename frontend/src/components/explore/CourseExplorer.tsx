"use client";

import React, { useState } from "react";
import { Institution, Programme } from "@/types/admission";

interface CourseExplorerProps {
  institutions: Institution[];
  programmes: Programme[];
  onSelectCourse: (programmeId: number, institutionId: number) => void;
}

export const CourseExplorer: React.FC<CourseExplorerProps> = ({
  institutions,
  programmes,
  onSelectCourse,
}) => {
  const [searchTerm, setSearchTerm] = useState("");
  const [selectedInstFilter, setSelectedInstFilter] = useState<number | "">("");
  const [visibleCount, setVisibleCount] = useState(36);

  const filtered = programmes.filter((p) => {
    const matchesSearch =
      p.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      p.institution_name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      p.faculty_name.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesInst = selectedInstFilter ? p.institution_id === selectedInstFilter : true;
    return matchesSearch && matchesInst;
  });

  const displayedProgrammes = filtered.slice(0, visibleCount);

  return (
    <div className="container" style={{ padding: "2rem 0" }}>
      <div className="section-header" style={{ textAlign: "left", marginBottom: "1.75rem" }}>
        <h2 className="section-title">Explore University Courses</h2>
        <p className="section-subtext" style={{ margin: "0" }}>
          Browse verified degree programmes across accredited Nigerian universities and check their minimum UTME requirements.
        </p>
      </div>

      {/* Search and Filters */}
      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(260px, 1fr))",
          gap: "1rem",
          marginBottom: "1.5rem",
        }}
      >
        <div>
          <label className="form-label" htmlFor="course-search">
            Search Course or Faculty
          </label>
          <input
            id="course-search"
            type="text"
            className="form-input"
            placeholder="e.g. Computer Science, Medicine, Law, Engineering..."
            value={searchTerm}
            onChange={(e) => {
              setSearchTerm(e.target.value);
              setVisibleCount(36);
            }}
          />
        </div>

        <div>
          <label className="form-label" htmlFor="filter-inst">
            Filter by University
          </label>
          <select
            id="filter-inst"
            className="form-select"
            value={selectedInstFilter}
            onChange={(e) => {
              setSelectedInstFilter(e.target.value ? Number(e.target.value) : "");
              setVisibleCount(36);
            }}
          >
            <option value="">All Universities ({institutions.length})</option>
            {institutions.map((inst) => (
              <option key={inst.id} value={inst.id}>
                {inst.name} ({inst.code})
              </option>
            ))}
          </select>
        </div>
      </div>

      <div style={{ fontSize: "0.875rem", color: "var(--edu-text-subtle)", marginBottom: "1rem" }}>
        Showing {Math.min(visibleCount, filtered.length)} of {filtered.length} approved degree programmes
      </div>

      {/* Courses Grid */}
      <div className="rec-grid">
        {displayedProgrammes.map((prog) => (
          <div key={prog.id} className="rec-card">
            <div>
              <div className="rec-card-header">
                <span
                  style={{
                    backgroundColor: "var(--edu-primary-light)",
                    color: "var(--edu-primary)",
                    fontSize: "0.75rem",
                    fontWeight: 700,
                    padding: "0.2rem 0.6rem",
                    borderRadius: "var(--radius-full)",
                  }}
                >
                  {prog.institution_code} • {prog.degree_awarded}
                </span>
                <span style={{ fontSize: "0.8rem", fontWeight: 600, color: "var(--edu-text-muted)" }}>
                  Cut-off: {prog.min_score}
                </span>
              </div>

              <h3 style={{ fontSize: "1.15rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.25rem" }}>
                {prog.name}
              </h3>

              <div style={{ fontSize: "0.875rem", color: "var(--edu-text-muted)", marginBottom: "0.5rem" }}>
                {prog.institution_name} ({prog.institution_type})
              </div>

              <div style={{ fontSize: "0.8rem", color: "var(--edu-text-subtle)" }}>
                Faculty: <strong>{prog.faculty_name}</strong>
              </div>
            </div>

            <div style={{ marginTop: "1rem", paddingTop: "0.75rem", borderTop: "1px solid var(--edu-border)" }}>
              <button
                className="btn-primary"
                onClick={() => onSelectCourse(prog.id, prog.institution_id)}
                style={{ width: "100%", fontSize: "0.85rem", padding: "0.5rem" }}
              >
                Check My Eligibility for This Course →
              </button>
            </div>
          </div>
        ))}
      </div>

      {/* Load More Button */}
      {visibleCount < filtered.length && (
        <div style={{ textAlign: "center", marginTop: "2rem" }}>
          <button
            type="button"
            className="btn-secondary"
            onClick={() => setVisibleCount((prev) => prev + 36)}
            style={{ minWidth: "220px", cursor: "pointer" }}
          >
            Show More Courses ({filtered.length - visibleCount} more)
          </button>
        </div>
      )}
    </div>
  );
};

