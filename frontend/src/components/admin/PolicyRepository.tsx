"use client";

import React, { useState } from "react";
import { PolicyDocument, Programme, ProgrammeDetail } from "@/types/admission";

interface PolicyRepositoryProps {
  policyDocuments: PolicyDocument[];
  programmes: Programme[];
  selectedProgDetail: ProgrammeDetail | null;
  onInspectProgramme: (progId: number) => void;
}

export const PolicyRepository: React.FC<PolicyRepositoryProps> = ({
  policyDocuments,
  programmes,
  selectedProgDetail,
  onInspectProgramme,
}) => {
  const [subTab, setSubTab] = useState<"publications" | "matrix">("publications");
  const [docCategory, setDocCategory] = useState("ALL");
  const [searchTerm, setSearchTerm] = useState("");

  const filteredDocs = policyDocuments.filter((d) => {
    const matchesCat = docCategory === "ALL" || d.document_type === docCategory;
    const matchesSearch =
      !searchTerm ||
      d.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
      d.issuing_authority.toLowerCase().includes(searchTerm.toLowerCase());
    return matchesCat && matchesSearch;
  });

  return (
    <div className="container" style={{ padding: "2rem 0" }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", flexWrap: "wrap", gap: "1rem", marginBottom: "1.5rem" }}>
        <div>
          <div style={{ display: "inline-block", padding: "0.2rem 0.6rem", backgroundColor: "var(--edu-secondary-light)", color: "var(--edu-secondary)", borderRadius: "var(--radius-full)", fontSize: "0.75rem", fontWeight: 700, marginBottom: "0.35rem" }}>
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
            className={`btn-secondary ${subTab === "publications" ? "active" : ""}`}
            onClick={() => setSubTab("publications")}
            style={{
              backgroundColor: subTab === "publications" ? "var(--edu-primary)" : "var(--edu-surface)",
              color: subTab === "publications" ? "#ffffff" : "var(--edu-text-main)",
              borderColor: subTab === "publications" ? "var(--edu-primary)" : "var(--edu-border)",
            }}
          >
            Publications ({policyDocuments.length})
          </button>
          <button
            type="button"
            className={`btn-secondary ${subTab === "matrix" ? "active" : ""}`}
            onClick={() => setSubTab("matrix")}
            style={{
              backgroundColor: subTab === "matrix" ? "var(--edu-primary)" : "var(--edu-surface)",
              color: subTab === "matrix" ? "#ffffff" : "var(--edu-text-main)",
              borderColor: subTab === "matrix" ? "var(--edu-primary)" : "var(--edu-border)",
            }}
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
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
            />
          </div>

          <div className="rec-grid">
            {filteredDocs.map((doc) => (
              <div key={doc.id} className="rec-card">
                <div>
                  <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", gap: "0.5rem", marginBottom: "0.5rem" }}>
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
                    <span style={{ fontSize: "0.8rem", color: "var(--edu-text-subtle)", fontFamily: "var(--font-mono)" }}>
                      Year: {doc.publication_year}
                    </span>
                  </div>

                  <h3 style={{ fontSize: "1.05rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.35rem" }}>
                    {doc.title}
                  </h3>

                  <div style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", marginBottom: "0.75rem" }}>
                    <strong>Issuing Body:</strong> {doc.issuing_authority}
                  </div>
                </div>

                <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", paddingTop: "0.75rem", borderTop: "1px solid var(--edu-border)" }}>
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
                {programmes.map((p) => (
                  <tr key={p.id}>
                    <td>
                      <strong>{p.institution_code}</strong>
                      <div style={{ fontSize: "0.75rem" }}>{p.institution_name}</div>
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
                        onClick={() => onInspectProgramme(p.id)}
                      >
                        Inspect Rules →
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {selectedProgDetail && (
            <div
              style={{
                marginTop: "2rem",
                padding: "1.5rem",
                backgroundColor: "var(--edu-surface)",
                border: "1px solid var(--edu-border)",
                borderRadius: "var(--radius-lg)",
              }}
            >
              <h3 style={{ fontSize: "1.25rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.25rem" }}>
                Active Rules: {selectedProgDetail.name} ({selectedProgDetail.institution_code})
              </h3>
              <p style={{ fontSize: "0.875rem", color: "var(--edu-text-muted)", marginBottom: "1rem" }}>
                Cycle: {selectedProgDetail.admission_cycle} • Faculty of {selectedProgDetail.faculty_name}
              </p>

              <div style={{ overflowX: "auto" }}>
                <table className="admin-table">
                  <thead>
                    <tr>
                      <th>Rule Code</th>
                      <th>Type</th>
                      <th>Description</th>
                      <th>Condition Parameters</th>
                      <th>Source Citation</th>
                    </tr>
                  </thead>
                  <tbody>
                    {selectedProgDetail.rules.map((rule) => (
                      <tr key={rule.id}>
                        <td>
                          <code style={{ fontFamily: "var(--font-mono)", fontSize: "0.75rem" }}>
                            {rule.rule_code}
                          </code>
                        </td>
                        <td>
                          <span style={{ fontSize: "0.75rem", padding: "2px 6px", backgroundColor: "var(--edu-surface-muted)", borderRadius: "4px" }}>
                            {rule.rule_type}
                          </span>
                        </td>
                        <td style={{ fontSize: "0.85rem" }}>{rule.description}</td>
                        <td>
                          <code style={{ fontFamily: "var(--font-mono)", fontSize: "0.75rem" }}>
                            {rule.conditions.map((c, i) => (
                              <div key={i}>{JSON.stringify(c.target_value)}</div>
                            ))}
                          </code>
                        </td>
                        <td style={{ fontSize: "0.8rem", color: "var(--edu-primary)" }}>
                          {rule.source_citation} {rule.source_page ? `(p. ${rule.source_page})` : ""}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

