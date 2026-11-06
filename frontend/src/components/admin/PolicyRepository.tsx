"use client";

import React, { useState } from "react";
import { PolicyDocument, Programme, ProgrammeDetail } from "@/types/admission";
import { RuleInspectionDrawer } from "./RuleInspectionDrawer";

interface PolicyRepositoryProps {
  policyDocuments: PolicyDocument[];
  programmes: Programme[];
  selectedProgDetail: ProgrammeDetail | null;
  inspectLoading?: boolean;
  inspectError?: string | null;
  onInspectProgramme: (progId: number) => void;
  onCloseInspect?: () => void;
  onRetryInspect?: () => void;
}

export const PolicyRepository: React.FC<PolicyRepositoryProps> = ({
  policyDocuments,
  programmes,
  selectedProgDetail,
  inspectLoading = false,
  inspectError = null,
  onInspectProgramme,
  onCloseInspect,
  onRetryInspect,
}) => {
  const [subTab, setSubTab] = useState<"publications" | "matrix">("publications");
  const [docCategory, setDocCategory] = useState("ALL");
  const [docSearchTerm, setDocSearchTerm] = useState("");

  // Programme matrix filtering
  const [matrixSearch, setMatrixSearch] = useState("");
  const [matrixInstFilter, setMatrixInstFilter] = useState("ALL");
  const [inspectDrawerOpen, setInspectDrawerOpen] = useState(false);
  const [activeProgId, setActiveProgId] = useState<number | null>(null);

  // Publications filtering
  const filteredDocs = policyDocuments.filter((d) => {
    const matchesCat = docCategory === "ALL" || d.document_type === docCategory;
    const matchesSearch =
      !docSearchTerm ||
      d.title.toLowerCase().includes(docSearchTerm.toLowerCase()) ||
      d.issuing_authority.toLowerCase().includes(docSearchTerm.toLowerCase());
    return matchesCat && matchesSearch;
  });

  // Unique institutions for matrix filter
  const institutionList = Array.from(
    new Map(programmes.map((p) => [p.institution_code, p.institution_name])).entries()
  ).sort((a, b) => a[0].localeCompare(b[0]));

  // Programme matrix filtering
  const filteredProgrammes = programmes.filter((p) => {
    const matchesInst = matrixInstFilter === "ALL" || p.institution_code === matrixInstFilter;
    const q = matrixSearch.toLowerCase().trim();
    const matchesSearch =
      !q ||
      p.name.toLowerCase().includes(q) ||
      p.faculty_name.toLowerCase().includes(q) ||
      p.institution_name.toLowerCase().includes(q) ||
      p.institution_code.toLowerCase().includes(q) ||
      p.degree_awarded.toLowerCase().includes(q);
    return matchesInst && matchesSearch;
  });

  const handleInspectClick = (progId: number) => {
    setActiveProgId(progId);
    setInspectDrawerOpen(true);
    onInspectProgramme(progId);
  };

  const handleCloseDrawer = () => {
    setInspectDrawerOpen(false);
    if (onCloseInspect) {
      onCloseInspect();
    }
  };

  return (
    <div className="container" style={{ padding: "2rem 0" }}>
      {/* Header */}
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "flex-start",
          flexWrap: "wrap",
          gap: "1rem",
          marginBottom: "1.5rem",
        }}
      >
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
              marginBottom: "0.35rem",
            }}
          >
            Admissions Staff &amp; Policy Portal
          </div>
          <h2 className="section-title" style={{ fontSize: "1.6rem", margin: "0" }}>
            Ground-Truth Policy Document Knowledge Base
          </h2>
          <p className="section-subtext" style={{ margin: "0.25rem 0 0 0", textAlign: "left" }}>
            Authoritative regulatory corpus spanning JAMB National Guidelines, University Prospectuses, Post-UTME Screening Notices, and WAEC/NECO Regulations.
          </p>
        </div>

        <div style={{ display: "flex", gap: "0.5rem" }}>
          <button
            type="button"
            className={`btn-tab-toggle ${subTab === "publications" ? "active" : ""}`}
            onClick={() => setSubTab("publications")}
          >
            Publications ({policyDocuments.length})
          </button>
          <button
            type="button"
            className={`btn-tab-toggle ${subTab === "matrix" ? "active" : ""}`}
            onClick={() => setSubTab("matrix")}
          >
            Programme Rule Matrix ({programmes.length})
          </button>
        </div>
      </div>

      {subTab === "publications" ? (
        <div>
          {/* Category filters */}
          <div style={{ display: "flex", gap: "0.5rem", flexWrap: "wrap", marginBottom: "1rem" }}>
            {[
              { key: "ALL", label: `All Publications (${policyDocuments.length})` },
              { key: "JAMB Brochure & Guidelines", label: "JAMB Brochure" },
              { key: "University Prospectus", label: "University Prospectuses" },
              { key: "Institutional Screening Notice", label: "Screening Notices" },
              { key: "Departmental Admission Requirements", label: "Departmental Guides" },
              { key: "Official O-Level Examination Guidance", label: "WAEC / NECO" },
            ].map((cat) => (
              <button
                key={cat.key}
                type="button"
                onClick={() => setDocCategory(cat.key)}
                style={{
                  padding: "0.35rem 0.75rem",
                  fontSize: "0.8rem",
                  fontWeight: docCategory === cat.key ? 600 : 400,
                  borderRadius: "var(--radius-full)",
                  backgroundColor: docCategory === cat.key ? "var(--edu-primary)" : "var(--edu-surface)",
                  color: docCategory === cat.key ? "#fff" : "var(--edu-text-muted)",
                  border: "1px solid var(--edu-border)",
                  cursor: "pointer",
                }}
              >
                {cat.label}
              </button>
            ))}
          </div>

          <div style={{ marginBottom: "1.25rem" }}>
            <input
              type="text"
              className="form-input"
              placeholder="Search publications by title or authority (e.g. JAMB, UI Senate, UNILAG Admissions, WAEC)..."
              value={docSearchTerm}
              onChange={(e) => setDocSearchTerm(e.target.value)}
            />
          </div>

          <div className="rec-grid">
            {filteredDocs.map((doc) => (
              <div key={doc.id} className="rec-card">
                <div>
                  <div
                    style={{
                      display: "flex",
                      justifyContent: "space-between",
                      alignItems: "flex-start",
                      gap: "0.5rem",
                      marginBottom: "0.5rem",
                    }}
                  >
                    <span
                      style={{
                        fontSize: "0.75rem",
                        padding: "0.2rem 0.6rem",
                        borderRadius: "var(--radius-full)",
                        backgroundColor: "var(--edu-surface-muted)",
                        color: "var(--edu-text-muted)",
                        fontWeight: 600,
                      }}
                    >
                      {doc.document_type}
                    </span>
                    <span
                      style={{
                        fontSize: "0.8rem",
                        color: "var(--edu-text-subtle)",
                        fontFamily: "var(--font-mono)",
                      }}
                    >
                      Year: {doc.publication_year}
                    </span>
                  </div>

                  <h3
                    style={{
                      fontSize: "1.05rem",
                      fontWeight: 700,
                      color: "var(--edu-text-main)",
                      marginBottom: "0.35rem",
                    }}
                  >
                    {doc.title}
                  </h3>

                  <div style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", marginBottom: "0.75rem" }}>
                    <strong>Issuing Body:</strong> {doc.issuing_authority}
                  </div>
                </div>

                <div
                  style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                    paddingTop: "0.75rem",
                    borderTop: "1px solid var(--edu-border)",
                  }}
                >
                  <span style={{ fontSize: "0.8rem", color: "var(--edu-primary)", fontWeight: 600 }}>
                    {doc.rule_count} verified rule{doc.rule_count === 1 ? "" : "s"} bound
                  </span>
                  {doc.source_url && (
                    <a
                      href={doc.source_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      style={{ fontSize: "0.8rem", color: "var(--edu-primary)", textDecoration: "underline" }}
                    >
                      Official Reference ↗
                    </a>
                  )}
                </div>
              </div>
            ))}
          </div>
        </div>
      ) : (
        <div>
          {/* Search & Filter Toolbar for Matrix */}
          <div
            style={{
              display: "flex",
              flexWrap: "wrap",
              gap: "0.75rem",
              alignItems: "center",
              marginBottom: "1.25rem",
            }}
          >
            <div style={{ flex: "1 1 300px" }}>
              <input
                type="text"
                className="form-input"
                placeholder="Search programmes by name, degree, faculty or university..."
                value={matrixSearch}
                onChange={(e) => setMatrixSearch(e.target.value)}
              />
            </div>
            <div style={{ minWidth: "220px" }}>
              <select
                className="form-select"
                value={matrixInstFilter}
                onChange={(e) => setMatrixInstFilter(e.target.value)}
              >
                <option value="ALL">All Institutions ({programmes.length} courses)</option>
                {institutionList.map(([code, name]) => (
                  <option key={code} value={code}>
                    {code} — {name}
                  </option>
                ))}
              </select>
            </div>
            <div style={{ fontSize: "0.825rem", color: "var(--edu-text-muted)" }}>
              Showing {filteredProgrammes.length} of {programmes.length} programmes
            </div>
          </div>

          <div style={{ overflowX: "auto" }}>
            <table className="admin-table">
              <thead>
                <tr>
                  <th>University</th>
                  <th>Degree Programme</th>
                  <th>Faculty</th>
                  <th>Cut-Off</th>
                  <th>Action</th>
                </tr>
              </thead>
              <tbody>
                {filteredProgrammes.length === 0 ? (
                  <tr>
                    <td colSpan={5} style={{ textAlign: "center", padding: "2rem", color: "var(--edu-text-muted)" }}>
                      No programmes matching the selected search/filter criteria.
                    </td>
                  </tr>
                ) : (
                  filteredProgrammes.map((p) => {
                    const isCurrentlyInspecting = inspectLoading && activeProgId === p.id;
                    return (
                      <tr key={p.id}>
                        <td>
                          <strong>{p.institution_code}</strong>
                          <div style={{ fontSize: "0.75rem", color: "var(--edu-text-muted)" }}>
                            {p.institution_name}
                          </div>
                        </td>
                        <td>
                          <strong>{p.name}</strong> ({p.degree_awarded})
                        </td>
                        <td>{p.faculty_name}</td>
                        <td>
                          <span style={{ fontWeight: 600, color: "var(--edu-primary)" }}>
                            {p.min_score}
                          </span>
                        </td>
                        <td>
                          <button
                            type="button"
                            className="btn-ghost"
                            onClick={() => handleInspectClick(p.id)}
                            disabled={inspectLoading}
                            style={{
                              display: "inline-flex",
                              alignItems: "center",
                              gap: "4px",
                              cursor: "pointer",
                              padding: "0.35rem 0.75rem",
                              borderRadius: "var(--radius-sm)",
                              border: "1px solid var(--edu-border)",
                              backgroundColor: isCurrentlyInspecting ? "var(--edu-surface-muted)" : "transparent",
                            }}
                          >
                            {isCurrentlyInspecting ? "Loading..." : "Inspect Rules →"}
                          </button>
                        </td>
                      </tr>
                    );
                  })
                )}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Accessible Programme-Rule Inspection Drawer */}
      <RuleInspectionDrawer
        isOpen={inspectDrawerOpen}
        isLoading={inspectLoading}
        programmeDetail={selectedProgDetail}
        error={inspectError}
        onClose={handleCloseDrawer}
        onRetry={activeProgId && onRetryInspect ? () => onRetryInspect() : undefined}
      />
    </div>
  );
};
