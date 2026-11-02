"use client";

import React, { useState } from "react";
import { PendingRuleItem, Programme } from "@/types/admission";

interface HitlWorkbenchProps {
  pendingRules: PendingRuleItem[];
  programmes: Programme[];
  onExtractRules: (rawText: string, citation: string, page?: number, programmeId?: number) => Promise<void>;
  onApproveRule: (pendingId: number) => Promise<void>;
  onRejectRule: (pendingId: number) => Promise<void>;
  isExtracting: boolean;
  actionLoading: number | null;
  feedback: { type: "success" | "error"; message: string } | null;
  onClearFeedback: () => void;
}

export const HitlWorkbench: React.FC<HitlWorkbenchProps> = ({
  pendingRules,
  programmes,
  onExtractRules,
  onApproveRule,
  onRejectRule,
  isExtracting,
  actionLoading,
  feedback,
  onClearFeedback,
}) => {
  const [inputText, setInputText] = useState("");
  const [citation, setCitation] = useState("JAMB Brochure 2025/2026, Section Faculty of Science");
  const [page, setPage] = useState<number | "">(112);
  const [progId, setProgId] = useState<number | "">("");
  const [statusFilter, setStatusFilter] = useState<string>("ALL");

  const filteredRules = pendingRules.filter((r) =>
    statusFilter === "ALL" ? true : r.status === statusFilter
  );

  const handleRunExtract = async () => {
    if (!inputText.trim()) return;
    await onExtractRules(
      inputText,
      citation,
      page ? Number(page) : undefined,
      progId ? Number(progId) : undefined
    );
  };

  return (
    <div className="container" style={{ padding: "2rem 0" }}>
      <div style={{ marginBottom: "1.5rem" }}>
        <div style={{ display: "inline-block", padding: "0.2rem 0.6rem", backgroundColor: "var(--edu-secondary-light)", color: "var(--edu-secondary)", borderRadius: "var(--radius-full)", fontSize: "0.75rem", fontWeight: 700, marginBottom: "0.35rem" }}>
          Human-in-the-Loop Governance
        </div>
        <h2 className="section-title" style={{ fontSize: "1.6rem", margin: "0" }}>
          Admission Rule Extraction &amp; Auditor Workbench
        </h2>
        <p className="section-subtext" style={{ margin: "0.25rem 0 0 0", textAlign: "left" }}>
          Transform unstructured handbook excerpts into machine-readable First-Order Logic constraints. Authorised policy officers audit and approve rules before committing them to the active reasoning engine.
        </p>
      </div>

      {feedback && (
        <div
          style={{
            padding: "0.85rem 1.25rem",
            backgroundColor: feedback.type === "success" ? "var(--status-eligible-bg)" : "var(--status-ineligible-bg)",
            border: `1px solid ${feedback.type === "success" ? "var(--status-eligible-border)" : "var(--status-ineligible-border)"}`,
            borderRadius: "var(--radius-md)",
            color: feedback.type === "success" ? "var(--status-eligible)" : "var(--status-ineligible)",
            fontSize: "0.875rem",
            marginBottom: "1.5rem",
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
          }}
        >
          <span>{feedback.message}</span>
          <button
            onClick={onClearFeedback}
            style={{ background: "none", border: "none", cursor: "pointer", fontWeight: "bold" }}
          >
            ✕
          </button>
        </div>
      )}

      {/* Ingestion Box */}
      <div
        style={{
          backgroundColor: "var(--edu-surface)",
          border: "1px solid var(--edu-border)",
          borderRadius: "var(--radius-lg)",
          padding: "1.5rem",
          boxShadow: "var(--shadow-sm)",
          marginBottom: "2rem",
        }}
      >
        <h3 style={{ fontSize: "1.15rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.5rem" }}>
          Extract Constraints from Policy Excerpt
        </h3>
        <p style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", marginBottom: "1rem" }}>
          Choose a preset handbook excerpt below or paste new statutory text:
        </p>

        {/* Preset Chips */}
        <div style={{ display: "flex", flexWrap: "wrap", gap: "0.5rem", marginBottom: "1rem" }}>
          <button
            type="button"
            className="chat-chip"
            onClick={() => {
              setInputText("UTME Subjects: English Language, Mathematics, Physics and Chemistry. Minimum national benchmark score of 200 required for Computer Science.");
              setCitation("JAMB Unified Tertiary Matriculation Examination Brochure 2025/2026, Section Science, p. 312");
              setPage(312);
            }}
          >
            [JAMB Brochure] UNILAG CS UTME Subjects
          </button>
          <button
            type="button"
            className="chat-chip"
            onClick={() => {
              setInputText("Candidates must obtain at least five O-Level credit passes in English Language, Mathematics, Physics, Chemistry and Biology at not more than two sittings.");
              setCitation("Obafemi Awolowo University Undergraduate Academic Calendar 2025, p. 88");
              setPage(88);
            }}
          >
            [Prospectus] OAU Faculty Regulations
          </button>
          <button
            type="button"
            className="chat-chip"
            onClick={() => {
              setInputText("Candidates seeking admission into MBBS Medicine & Surgery must possess five O-Level credit passes at ONE SITTING ONLY in English Language, Mathematics, Physics, Chemistry and Biology. Minimum UTME aggregate score of 250.");
              setCitation("University of Ibadan Post-UTME Screening Regulations 2025/2026, Section 2.1");
              setPage(24);
            }}
          >
            [Screening Notice] UI Medicine (1-Sitting Strict)
          </button>
        </div>

        <textarea
          className="form-input"
          rows={3}
          placeholder="Paste brochure excerpt here..."
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          style={{ resize: "vertical", marginBottom: "1rem" }}
        />

        <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: "1rem" }}>
          <div>
            <label className="form-hint" style={{ marginBottom: "2px", display: "block" }}>
              Target Programme (Optional)
            </label>
            <select
              className="form-select"
              value={progId}
              onChange={(e) => setProgId(e.target.value ? Number(e.target.value) : "")}
            >
              <option value="">-- General / Unassigned --</option>
              {programmes.map((p) => (
                <option key={p.id} value={p.id}>
                  {p.institution_code} - {p.name}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="form-hint" style={{ marginBottom: "2px", display: "block" }}>
              Official Citation
            </label>
            <input
              type="text"
              className="form-input"
              value={citation}
              onChange={(e) => setCitation(e.target.value)}
            />
          </div>

          <div>
            <label className="form-hint" style={{ marginBottom: "2px", display: "block" }}>
              Page Number
            </label>
            <input
              type="number"
              className="form-input"
              value={page}
              onChange={(e) => setPage(e.target.value ? Number(e.target.value) : "")}
            />
          </div>
        </div>

        <div style={{ marginTop: "1rem", display: "flex", justifyContent: "flex-end" }}>
          <button
            className="btn-primary"
            onClick={handleRunExtract}
            disabled={isExtracting || !inputText.trim()}
          >
            {isExtracting ? "Extracting Constraints..." : "Extract Candidate Rules →"}
          </button>
        </div>
      </div>

      {/* Pending Rules Queue */}
      <div>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "1rem" }}>
          <h3 style={{ fontSize: "1.2rem", fontWeight: 700, color: "var(--edu-text-main)" }}>
            Rule Audit Verification Queue ({filteredRules.length})
          </h3>

          <div style={{ display: "flex", gap: "0.5rem" }}>
            {["ALL", "PENDING_REVIEW", "APPROVED", "REJECTED"].map((st) => (
              <button
                key={st}
                type="button"
                onClick={() => setStatusFilter(st)}
                style={{
                  padding: "0.25rem 0.65rem",
                  fontSize: "0.75rem",
                  fontWeight: statusFilter === st ? 600 : 400,
                  borderRadius: "var(--radius-full)",
                  backgroundColor: statusFilter === st ? "var(--edu-primary)" : "var(--edu-surface)",
                  color: statusFilter === st ? "#ffffff" : "var(--edu-text-muted)",
                  borderColor: statusFilter === st ? "var(--edu-primary)" : "var(--edu-border)",
                  border: "1px solid var(--edu-border)",
                  cursor: "pointer",
                }}
              >
                {st.replace(/_/g, " ")}
              </button>
            ))}
          </div>
        </div>

        {filteredRules.length === 0 ? (
          <div style={{ padding: "2rem", textAlign: "center", color: "var(--edu-text-subtle)", backgroundColor: "var(--edu-surface)", borderRadius: "var(--radius-md)", border: "1px solid var(--edu-border)" }}>
            No rules matching filter &quot;{statusFilter}&quot;.
          </div>
        ) : (
          <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
            {filteredRules.map((rule) => {
              const isLoading = actionLoading === rule.id;
              return (
                <div
                  key={rule.id}
                  style={{
                    backgroundColor: "var(--edu-surface)",
                    border: "1px solid var(--edu-border)",
                    borderRadius: "var(--radius-lg)",
                    padding: "1.25rem",
                    boxShadow: "var(--shadow-sm)",
                  }}
                >
                  <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", gap: "1rem", marginBottom: "0.5rem" }}>
                    <div>
                      <span
                        style={{
                          fontSize: "0.75rem",
                          fontWeight: 700,
                          padding: "0.2rem 0.6rem",
                          borderRadius: "var(--radius-full)",
                          backgroundColor:
                            rule.status === "APPROVED"
                              ? "var(--status-eligible-bg)"
                              : rule.status === "REJECTED"
                              ? "var(--status-ineligible-bg)"
                              : "var(--status-indeterminate-bg)",
                          color:
                            rule.status === "APPROVED"
                              ? "var(--status-eligible)"
                              : rule.status === "REJECTED"
                              ? "var(--status-ineligible)"
                              : "var(--status-indeterminate)",
                        }}
                      >
                        {rule.status.replace(/_/g, " ")}
                      </span>
                      <strong style={{ fontSize: "1rem", marginLeft: "0.5rem", color: "var(--edu-text-main)" }}>
                        {rule.extracted_rule_type}
                      </strong>
                    </div>

                    <div style={{ fontSize: "0.8rem", color: "var(--edu-text-subtle)", fontFamily: "var(--font-mono)" }}>
                      Confidence: {(rule.confidence_score * 100).toFixed(0)}%
                    </div>
                  </div>

                  <div style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", marginBottom: "0.75rem" }}>
                    {rule.description}
                  </div>

                  <div
                    style={{
                      padding: "0.75rem",
                      backgroundColor: "var(--edu-surface-muted)",
                      borderRadius: "var(--radius-sm)",
                      fontSize: "0.8rem",
                      color: "var(--edu-text-muted)",
                      marginBottom: "0.75rem",
                    }}
                  >
                    <strong>Raw Source Excerpt:</strong> &quot;{rule.raw_text_snippet}&quot;
                    <div style={{ marginTop: "4px", color: "var(--edu-primary)", fontWeight: 500 }}>
                      Citation: {rule.source_citation} {rule.source_page ? `(Page ${rule.source_page})` : ""}
                    </div>
                  </div>

                  {rule.status === "PENDING_REVIEW" && (
                    <div style={{ display: "flex", justifyContent: "flex-end", gap: "0.75rem" }}>
                      <button
                        type="button"
                        onClick={() => onRejectRule(rule.id)}
                        disabled={isLoading}
                        style={{
                          padding: "0.4rem 0.85rem",
                          backgroundColor: "transparent",
                          color: "var(--status-ineligible)",
                          border: "1px solid var(--status-ineligible)",
                          borderRadius: "var(--radius-md)",
                          fontSize: "0.8rem",
                          fontWeight: 600,
                          cursor: "pointer",
                        }}
                      >
                        Reject
                      </button>
                      <button
                        type="button"
                        onClick={() => onApproveRule(rule.id)}
                        disabled={isLoading}
                        style={{
                          padding: "0.4rem 0.85rem",
                          backgroundColor: "var(--status-eligible)",
                          color: "#fff",
                          border: "none",
                          borderRadius: "var(--radius-md)",
                          fontSize: "0.8rem",
                          fontWeight: 600,
                          cursor: "pointer",
                        }}
                      >
                        {isLoading ? "Committing..." : "Approve & Commit to Engine ✓"}
                      </button>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
};

