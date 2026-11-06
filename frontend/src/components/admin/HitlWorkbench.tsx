"use client";

import React, { useState, useEffect } from "react";
import { PendingRuleItem, Programme } from "@/types/admission";

interface ApprovePayload {
  programme_id?: number;
  modified_rule_type?: string;
  modified_conditions?: Record<string, unknown>;
  notes?: string;
  is_mandatory?: boolean;
  evidence_confirmed?: boolean;
  document_id?: number;
  admission_cycle?: string;
}

interface HitlWorkbenchProps {
  pendingRules: PendingRuleItem[];
  programmes: Programme[];
  onExtractRules: (rawText: string, citation: string, page?: number, programmeId?: number) => Promise<void>;
  onApproveRule: (pendingId: number, payload?: ApprovePayload) => Promise<void>;
  onRejectRule: (pendingId: number, reason: string) => Promise<void>;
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
  const [searchQuery, setSearchQuery] = useState("");

  // Edit & Approve Modal State
  const [editingRule, setEditingRule] = useState<PendingRuleItem | null>(null);
  const [editProgId, setEditProgId] = useState<number | "">("");
  const [editRuleType, setEditRuleType] = useState<string>("UTME_SCORE");
  const [editDescription, setEditDescription] = useState<string>("");
  const [editScore, setEditScore] = useState<number | "">(200);
  const [editSittings, setEditSittings] = useState<number | "">(2);
  const [editRequiredSubjects, setEditRequiredSubjects] = useState<string>("");
  const [editCompulsorySubjects, setEditCompulsorySubjects] = useState<string>("");
  const [editMinCredits, setEditMinCredits] = useState<number>(5);
  const [editNotes, setEditNotes] = useState<string>("Audited and approved with verified condition parameters");
  const [editIsMandatory, setEditIsMandatory] = useState<boolean>(true);
  const [editEvidenceConfirmed, setEditEvidenceConfirmed] = useState<boolean>(true);

  // Reject Modal State
  const [rejectingRule, setRejectingRule] = useState<PendingRuleItem | null>(null);
  const [rejectReason, setRejectReason] = useState<string>("Does not meet current institutional criteria");
  const [customRejectReason, setCustomRejectReason] = useState<string>("");

  const filteredRules = pendingRules.filter((r) => {
    const matchesStatus = statusFilter === "ALL" ? true : r.status === statusFilter;
    const q = searchQuery.toLowerCase().trim();
    const matchesQuery =
      !q ||
      r.extracted_rule_code.toLowerCase().includes(q) ||
      r.description.toLowerCase().includes(q) ||
      (r.programme_name && r.programme_name.toLowerCase().includes(q)) ||
      (r.institution_name && r.institution_name.toLowerCase().includes(q)) ||
      r.source_citation.toLowerCase().includes(q) ||
      r.raw_text_snippet.toLowerCase().includes(q);
    return matchesStatus && matchesQuery;
  });

  const handleRunExtract = async () => {
    if (!inputText.trim()) return;
    await onExtractRules(
      inputText,
      citation,
      page ? Number(page) : undefined,
      progId ? Number(progId) : undefined
    );
  };

  const openEditModal = (rule: PendingRuleItem) => {
    setEditingRule(rule);
    setEditProgId(rule.programme_id || "");
    setEditRuleType(rule.extracted_rule_type);
    setEditDescription(rule.description);
    setEditIsMandatory(true);
    setEditNotes("Audited and confirmed by admissions policy auditor");

    const cond = rule.extracted_conditions || {};
    const target = (cond.target_value || {}) as Record<string, unknown>;

    setEditScore(target.min_score ? Number(target.min_score) : 200);
    setEditSittings(target.max_sittings ? Number(target.max_sittings) : 2);
    setEditRequiredSubjects(
      Array.isArray(target.required_subjects) ? target.required_subjects.join(", ") : "English Language, Mathematics, Physics, Chemistry"
    );
    setEditCompulsorySubjects(
      Array.isArray(target.compulsory_subjects) ? target.compulsory_subjects.join(", ") : "English Language, Mathematics, Physics, Chemistry, Biology"
    );
    setEditMinCredits(typeof target.min_credits === "number" ? target.min_credits : 5);
    const hasEvidence = Boolean(
      rule.source_citation && (rule.source_page || rule.source_citation.toLowerCase().includes("p."))
    );
    setEditEvidenceConfirmed(hasEvidence);
  };

  useEffect(() => {
    if (typeof window === "undefined") return;
    const params = new URLSearchParams(window.location.search);
    const editParam = params.get("edit");
    if (editParam && pendingRules.length > 0) {
      const targetId = parseInt(editParam, 10);
      const item = isNaN(targetId)
        ? pendingRules[0]
        : pendingRules.find((r) => r.id === targetId) || pendingRules[0];
      if (item) {
        const timer = setTimeout(() => openEditModal(item), 10);
        return () => clearTimeout(timer);
      }
    }
  }, [pendingRules]);

  const handleSaveAndApprove = async () => {
    if (!editingRule) return;

    let targetValue: Record<string, unknown> = {};
    let criterion = "MIN_SCORE";
    let operator = "GTE";

    if (editRuleType === "UTME_SCORE") {
      criterion = "MIN_SCORE";
      operator = "GTE";
      targetValue = { min_score: Number(editScore) };
    } else if (editRuleType === "OLEVEL_SITTINGS") {
      criterion = "MAX_SITTINGS";
      operator = "LTE";
      targetValue = { max_sittings: Number(editSittings) };
    } else if (editRuleType === "UTME_SUBJECTS") {
      criterion = "REQUIRED_SUBJECT_SET";
      operator = "SUBSET_OF";
      const subjects = editRequiredSubjects
        .split(",")
        .map((s) => s.trim())
        .filter(Boolean);
      targetValue = { required_subjects: subjects };
    } else if (editRuleType === "OLEVEL_COMPULSORY") {
      criterion = "MIN_GRADE";
      operator = "LTE";
      const subjects = editCompulsorySubjects
        .split(",")
        .map((s) => s.trim())
        .filter(Boolean);
      targetValue = {
        compulsory_subjects: subjects,
        min_credits: Number(editMinCredits),
        min_grade: "C6",
      };
    } else {
      criterion = "SPECIAL_OVERRIDE";
      operator = "CUSTOM";
      targetValue = { note: editDescription };
    }

    const payload: ApprovePayload = {
      programme_id: editProgId ? Number(editProgId) : undefined,
      modified_rule_type: editRuleType,
      modified_conditions: {
        criterion,
        operator,
        target_value: targetValue,
      },
      notes: editNotes,
      is_mandatory: editIsMandatory,
      evidence_confirmed: editEvidenceConfirmed,
    };

    await onApproveRule(editingRule.id, payload);
    setEditingRule(null);
  };

  const openRejectModal = (rule: PendingRuleItem) => {
    setRejectingRule(rule);
    setRejectReason("Does not meet current institutional criteria");
    setCustomRejectReason("");
  };

  const handleConfirmReject = async () => {
    if (!rejectingRule) return;
    const finalReason = customRejectReason.trim() ? customRejectReason.trim() : rejectReason;
    await onRejectRule(rejectingRule.id, finalReason);
    setRejectingRule(null);
  };

  const renderConditionSummary = (rule: PendingRuleItem) => {
    const cond = rule.extracted_conditions;
    if (!cond) return <span>No condition parameters.</span>;

    const target = (cond.target_value || {}) as Record<string, unknown>;

    return (
      <div
        style={{
          padding: "0.6rem 0.8rem",
          backgroundColor: "var(--edu-surface-muted)",
          borderRadius: "var(--radius-sm)",
          fontSize: "0.8rem",
          fontFamily: "var(--font-mono)",
          lineHeight: 1.5,
          marginTop: "0.5rem",
        }}
      >
        <div style={{ color: "var(--edu-primary)", fontWeight: 600, marginBottom: "2px" }}>
          {cond.criterion || rule.extracted_rule_type} [{cond.operator || "EVAL"}]
        </div>
        {target.min_score !== undefined && (
          <div>• Minimum Cut-off Score: <strong>{String(target.min_score)}</strong></div>
        )}
        {target.max_sittings !== undefined && (
          <div>• Sitting Limit: <strong>{String(target.max_sittings)} sitting(s)</strong></div>
        )}
        {Array.isArray(target.required_subjects) && (
          <div>• Required UTME Subjects: <strong>{(target.required_subjects as string[]).join(", ")}</strong></div>
        )}
        {Array.isArray(target.compulsory_subjects) && (
          <div>• Compulsory O-Level Credits: <strong>{(target.compulsory_subjects as string[]).join(", ")}</strong></div>
        )}
        {!target.min_score && !target.max_sittings && !target.required_subjects && !target.compulsory_subjects && (
          <div>{JSON.stringify(target)}</div>
        )}
      </div>
    );
  };

  return (
    <div className="container" style={{ padding: "2rem 0" }}>
      {/* Header */}
      <div style={{ marginBottom: "1.5rem" }}>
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
          Human-in-the-Loop Governance
        </div>
        <h2 className="section-title" style={{ fontSize: "1.6rem", margin: "0" }}>
          Admission Rule Extraction &amp; Auditor Workbench
        </h2>
        <p className="section-subtext" style={{ margin: "0.25rem 0 0 0", textAlign: "left" }}>
          Transform unstructured handbook excerpts into machine-readable First-Order Logic constraints. Authorized policy officers audit, edit, and approve rules before committing them to the active reasoning engine.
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
        {/* Toolbar */}
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            flexWrap: "wrap",
            gap: "1rem",
            marginBottom: "1rem",
          }}
        >
          <div>
            <h3 style={{ fontSize: "1.2rem", fontWeight: 700, color: "var(--edu-text-main)", margin: 0 }}>
              Rule Audit Verification Queue ({filteredRules.length})
            </h3>
            <div style={{ fontSize: "0.8rem", color: "var(--edu-text-muted)" }}>
              Requires explicit institutional programme assignment and validation before commit.
            </div>
          </div>

          <div style={{ display: "flex", gap: "0.5rem", flexWrap: "wrap", alignItems: "center" }}>
            <input
              type="text"
              className="form-input"
              placeholder="Search queue..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              style={{ width: "180px", padding: "0.25rem 0.6rem", fontSize: "0.8rem" }}
            />
            {["ALL", "PENDING_REVIEW", "APPROVED", "REJECTED", "MODIFIED"].map((st) => (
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
                  border: statusFilter === st ? "1px solid var(--edu-primary)" : "1px solid var(--edu-border)",
                  cursor: "pointer",
                }}
              >
                {st.replace(/_/g, " ")}
              </button>
            ))}
          </div>
        </div>

        {filteredRules.length === 0 ? (
          <div
            style={{
              padding: "2rem",
              textAlign: "center",
              color: "var(--edu-text-subtle)",
              backgroundColor: "var(--edu-surface)",
              borderRadius: "var(--radius-md)",
              border: "1px solid var(--edu-border)",
            }}
          >
            No rules matching the current filters.
          </div>
        ) : (
          <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
            {filteredRules.map((rule) => {
              const isLoading = actionLoading === rule.id;
              const hasProgramme = Boolean(rule.programme_id);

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
                  {/* Top Bar */}
                  <div
                    style={{
                      display: "flex",
                      justifyContent: "space-between",
                      alignItems: "flex-start",
                      gap: "1rem",
                      flexWrap: "wrap",
                      marginBottom: "0.5rem",
                    }}
                  >
                    <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", flexWrap: "wrap" }}>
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
                      <code style={{ fontFamily: "var(--font-mono)", fontSize: "0.825rem", fontWeight: 700 }}>
                        {rule.extracted_rule_code}
                      </code>
                      <span
                        style={{
                          fontSize: "0.75rem",
                          padding: "0.15rem 0.5rem",
                          borderRadius: "4px",
                          backgroundColor: "var(--edu-surface-muted)",
                          color: "var(--edu-primary)",
                        }}
                      >
                        {rule.extracted_rule_type}
                      </span>
                    </div>

                    <div style={{ fontSize: "0.8rem", color: "var(--edu-text-subtle)", fontFamily: "var(--font-mono)" }}>
                      NLP Confidence: {(rule.confidence_score * 100).toFixed(0)}%
                    </div>
                  </div>

                  {/* Institution & Programme Target */}
                  <div style={{ marginBottom: "0.5rem", fontSize: "0.85rem" }}>
                    {hasProgramme ? (
                      <span style={{ color: "var(--edu-text-main)", fontWeight: 600 }}>
                        📍 Bound to: {rule.institution_name ? `${rule.institution_name} — ` : ""}
                        {rule.programme_name || `Programme #${rule.programme_id}`}
                      </span>
                    ) : (
                      <span style={{ color: "var(--status-indeterminate)", fontWeight: 600 }}>
                        ⚠️ General / Unassigned Target — Select degree programme during audit
                      </span>
                    )}
                  </div>

                  {/* Description */}
                  <div style={{ fontSize: "0.875rem", color: "var(--edu-text-main)", marginBottom: "0.5rem" }}>
                    {rule.description}
                  </div>

                  {/* Structured Condition Parameters */}
                  {renderConditionSummary(rule)}

                  {/* Source Excerpt */}
                  <div
                    style={{
                      padding: "0.65rem 0.85rem",
                      backgroundColor: "var(--edu-surface-muted)",
                      borderRadius: "var(--radius-sm)",
                      fontSize: "0.8rem",
                      color: "var(--edu-text-muted)",
                      marginTop: "0.75rem",
                    }}
                  >
                    <strong>Original Policy Excerpt:</strong> &quot;{rule.raw_text_snippet}&quot;
                    <div style={{ marginTop: "4px", color: "var(--edu-primary)", fontWeight: 500 }}>
                      Citation: {rule.source_citation} {rule.source_page ? `(Page ${rule.source_page})` : ""}
                    </div>
                  </div>

                  {/* Review Audit History */}
                  {(rule.reviewer_notes || rule.reviewed_at) && (
                    <div
                      style={{
                        marginTop: "0.5rem",
                        fontSize: "0.775rem",
                        color: "var(--edu-text-muted)",
                        fontStyle: "italic",
                      }}
                    >
                      Audit Record: {rule.reviewer_notes}{" "}
                      {rule.reviewed_at && `• ${new Date(rule.reviewed_at).toLocaleString()}`}
                      {rule.approved_rule_id && ` • Active Rule ID: #${rule.approved_rule_id}`}
                    </div>
                  )}

                  {/* Action Buttons */}
                  {rule.status === "PENDING_REVIEW" && (
                    <div
                      style={{
                        display: "flex",
                        justifyContent: "flex-end",
                        gap: "0.5rem",
                        marginTop: "1rem",
                        flexWrap: "wrap",
                      }}
                    >
                      <button
                        type="button"
                        onClick={() => openRejectModal(rule)}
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
                        Reject ✕
                      </button>

                      <button
                        type="button"
                        onClick={() => openEditModal(rule)}
                        disabled={isLoading}
                        style={{
                          padding: "0.4rem 0.85rem",
                          backgroundColor: "var(--edu-surface-muted)",
                          color: "var(--edu-text-main)",
                          border: "1px solid var(--edu-border)",
                          borderRadius: "var(--radius-md)",
                          fontSize: "0.8rem",
                          fontWeight: 600,
                          cursor: "pointer",
                        }}
                      >
                        Edit and Approve ✎
                      </button>

                      <button
                        type="button"
                        onClick={() => onApproveRule(rule.id)}
                        disabled={isLoading || !hasProgramme}
                        title={
                          !hasProgramme
                            ? "Assign a target programme first via 'Edit and Approve'"
                            : "Commit verified rule candidate"
                        }
                        style={{
                          padding: "0.4rem 0.85rem",
                          backgroundColor: hasProgramme ? "var(--status-eligible)" : "var(--edu-border)",
                          color: "#fff",
                          border: "none",
                          borderRadius: "var(--radius-md)",
                          fontSize: "0.8rem",
                          fontWeight: 600,
                          cursor: hasProgramme ? "pointer" : "not-allowed",
                        }}
                      >
                        {isLoading ? "Committing..." : "Approve & Commit ✓"}
                      </button>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        )}
      </div>

      {/* Edit and Approve Modal */}
      {editingRule && (
        <div
          className="drawer-backdrop"
          onClick={() => setEditingRule(null)}
          role="dialog"
          aria-modal="true"
          style={{
            position: "fixed",
            top: 0,
            left: 0,
            right: 0,
            bottom: 0,
            backgroundColor: "rgba(15, 23, 42, 0.65)",
            backdropFilter: "blur(3px)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            zIndex: 1100,
            padding: "1rem",
          }}
        >
          <div
            className="wizard-card"
            onClick={(e) => e.stopPropagation()}
            style={{
              width: "100%",
              maxWidth: "600px",
              maxHeight: "90vh",
              overflowY: "auto",
              backgroundColor: "var(--edu-surface)",
              borderRadius: "var(--radius-lg)",
              padding: "1.75rem",
              boxShadow: "var(--shadow-lg)",
              border: "1px solid var(--edu-border)",
            }}
          >
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: "1rem" }}>
              <div>
                <span
                  style={{
                    fontSize: "0.75rem",
                    fontWeight: 700,
                    padding: "0.2rem 0.55rem",
                    borderRadius: "var(--radius-full)",
                    backgroundColor: "var(--edu-secondary-light)",
                    color: "var(--edu-secondary)",
                  }}
                >
                  Human Auditor Verification
                </span>
                <h3 style={{ fontSize: "1.25rem", fontWeight: 700, color: "var(--edu-text-main)", margin: "0.3rem 0 0 0" }}>
                  Edit &amp; Approve Rule #{editingRule.id}
                </h3>
              </div>
              <button
                type="button"
                className="drawer-close-btn"
                onClick={() => setEditingRule(null)}
                style={{ background: "none", border: "none", fontSize: "1.3rem", cursor: "pointer" }}
              >
                ✕
              </button>
            </div>

            <p style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", marginBottom: "1.25rem", lineHeight: 1.45 }}>
              Review and correct extracted rule criteria before activating this constraint in the production reasoning engine.
            </p>

            <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
              {/* Target Programme */}
              <div>
                <label style={{ display: "block", fontSize: "0.8rem", fontWeight: 600, marginBottom: "0.25rem" }}>
                  Target Degree Programme <span style={{ color: "var(--status-ineligible)" }}>*</span>
                </label>
                <select
                  className="form-select"
                  value={editProgId}
                  onChange={(e) => setEditProgId(e.target.value ? Number(e.target.value) : "")}
                  style={{ width: "100%" }}
                >
                  <option value="">-- Select Degree Programme --</option>
                  {programmes.map((p) => (
                    <option key={p.id} value={p.id}>
                      {p.institution_code} - {p.name} ({p.degree_awarded})
                    </option>
                  ))}
                </select>
              </div>

              {/* Rule Type */}
              <div>
                <label style={{ display: "block", fontSize: "0.8rem", fontWeight: 600, marginBottom: "0.25rem" }}>
                  Rule Type
                </label>
                <select
                  className="form-select"
                  value={editRuleType}
                  onChange={(e) => setEditRuleType(e.target.value)}
                  style={{ width: "100%" }}
                >
                  <option value="UTME_SCORE">UTME_SCORE (Aggregate Mark Threshold)</option>
                  <option value="UTME_SUBJECTS">UTME_SUBJECTS (4-Subject Combination)</option>
                  <option value="OLEVEL_COMPULSORY">OLEVEL_COMPULSORY (Compulsory Credit Subjects)</option>
                  <option value="OLEVEL_SITTINGS">OLEVEL_SITTINGS (Sitting Limitation)</option>
                  <option value="INSTITUTIONAL_EXCEPTION">INSTITUTIONAL_EXCEPTION (Special Waiver / Prerequisite)</option>
                </select>
              </div>

              {/* Dynamic Parameter Fields */}
              {editRuleType === "UTME_SCORE" && (
                <div>
                  <label style={{ display: "block", fontSize: "0.8rem", fontWeight: 600, marginBottom: "0.25rem" }}>
                    Minimum UTME Cut-Off Score (100–400)
                  </label>
                  <input
                    type="number"
                    min={100}
                    max={400}
                    className="form-input"
                    value={editScore}
                    onChange={(e) => setEditScore(e.target.value ? Number(e.target.value) : "")}
                  />
                </div>
              )}

              {editRuleType === "OLEVEL_SITTINGS" && (
                <div>
                  <label style={{ display: "block", fontSize: "0.8rem", fontWeight: 600, marginBottom: "0.25rem" }}>
                    Maximum Examination Sittings (1 or 2)
                  </label>
                  <select
                    className="form-select"
                    value={editSittings}
                    onChange={(e) => setEditSittings(Number(e.target.value))}
                    style={{ width: "100%" }}
                  >
                    <option value={1}>1 Sitting Only (Strict Clinical / Special)</option>
                    <option value={2}>Maximum of 2 Sittings</option>
                  </select>
                </div>
              )}

              {editRuleType === "UTME_SUBJECTS" && (
                <div>
                  <label style={{ display: "block", fontSize: "0.8rem", fontWeight: 600, marginBottom: "0.25rem" }}>
                    Required UTME Subjects (Comma-separated)
                  </label>
                  <input
                    type="text"
                    className="form-input"
                    value={editRequiredSubjects}
                    onChange={(e) => setEditRequiredSubjects(e.target.value)}
                    placeholder="English Language, Mathematics, Physics, Chemistry"
                  />
                </div>
              )}

              {editRuleType === "OLEVEL_COMPULSORY" && (
                <div>
                  <label style={{ display: "block", fontSize: "0.8rem", fontWeight: 600, marginBottom: "0.25rem" }}>
                    Compulsory O-Level Credit Subjects (Comma-separated)
                  </label>
                  <input
                    type="text"
                    className="form-input"
                    value={editCompulsorySubjects}
                    onChange={(e) => setEditCompulsorySubjects(e.target.value)}
                    placeholder="English Language, Mathematics, Biology, Chemistry, Physics"
                  />
                  <div style={{ marginTop: "0.5rem" }}>
                    <label style={{ display: "block", fontSize: "0.8rem", fontWeight: 600, marginBottom: "0.25rem" }}>
                      Minimum Distinct Credits Required
                    </label>
                    <input
                      type="number"
                      min={1}
                      max={9}
                      className="form-input"
                      value={editMinCredits}
                      onChange={(e) => setEditMinCredits(Number(e.target.value))}
                    />
                  </div>
                </div>
              )}

              {/* Description */}
              <div>
                <label style={{ display: "block", fontSize: "0.8rem", fontWeight: 600, marginBottom: "0.25rem" }}>
                  Rule Description (Human-Readable)
                </label>
                <input
                  type="text"
                  className="form-input"
                  value={editDescription}
                  onChange={(e) => setEditDescription(e.target.value)}
                />
              </div>

              {/* Mandatory Toggle */}
              <div style={{ display: "flex", alignItems: "center", gap: "0.5rem" }}>
                <input
                  type="checkbox"
                  id="mandatory-toggle"
                  checked={editIsMandatory}
                  onChange={(e) => setEditIsMandatory(e.target.checked)}
                />
                <label htmlFor="mandatory-toggle" style={{ fontSize: "0.85rem", cursor: "pointer" }}>
                  Mandatory Hard Statutory Constraint (Non-relaxable)
                </label>
              </div>

              {/* Primary Source Evidence Inspection Confirmation */}
              <div
                style={{
                  padding: "0.75rem 1rem",
                  backgroundColor: "var(--edu-surface-muted)",
                  borderRadius: "var(--radius-md)",
                  border: "1px solid var(--edu-border)",
                }}
              >
                <div style={{ display: "flex", alignItems: "center", gap: "0.65rem" }}>
                  <input
                    type="checkbox"
                    id="evidence-confirm-toggle"
                    checked={editEvidenceConfirmed}
                    onChange={(e) => setEditEvidenceConfirmed(e.target.checked)}
                    style={{ width: "16px", height: "16px", cursor: "pointer" }}
                  />
                  <label htmlFor="evidence-confirm-toggle" style={{ fontSize: "0.85rem", fontWeight: 600, cursor: "pointer" }}>
                    Primary Source Evidence Inspected &amp; Confirmed
                  </label>
                </div>
                <p style={{ margin: "0.35rem 0 0 1.75rem", fontSize: "0.75rem", color: "var(--edu-text-muted)", lineHeight: 1.4 }}>
                  Confirms that the citation and exact page/section reference have been verified against an official policy publication. Unchecked rules will activate with PROVISIONAL status.
                </p>
              </div>

              {/* Auditor Notes */}
              <div>
                <label style={{ display: "block", fontSize: "0.8rem", fontWeight: 600, marginBottom: "0.25rem" }}>
                  Auditor Verification Notes
                </label>
                <input
                  type="text"
                  className="form-input"
                  value={editNotes}
                  onChange={(e) => setEditNotes(e.target.value)}
                  placeholder="Record verification rationale or handbook edition..."
                />
              </div>
            </div>

            <div style={{ display: "flex", justifyContent: "flex-end", gap: "0.75rem", marginTop: "1.5rem" }}>
              <button
                type="button"
                className="btn-ghost"
                onClick={() => setEditingRule(null)}
              >
                Cancel
              </button>
              <button
                type="button"
                className="btn-primary"
                onClick={handleSaveAndApprove}
                disabled={!editProgId}
                style={{ backgroundColor: "var(--status-eligible)" }}
              >
                Confirm Verification &amp; Commit ✓
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Reject Modal */}
      {rejectingRule && (
        <div
          className="drawer-backdrop"
          onClick={() => setRejectingRule(null)}
          role="dialog"
          aria-modal="true"
          style={{
            position: "fixed",
            top: 0,
            left: 0,
            right: 0,
            bottom: 0,
            backgroundColor: "rgba(15, 23, 42, 0.65)",
            backdropFilter: "blur(3px)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            zIndex: 1100,
            padding: "1rem",
          }}
        >
          <div
            className="wizard-card"
            onClick={(e) => e.stopPropagation()}
            style={{
              width: "100%",
              maxWidth: "500px",
              backgroundColor: "var(--edu-surface)",
              borderRadius: "var(--radius-lg)",
              padding: "1.75rem",
              boxShadow: "var(--shadow-lg)",
              border: "1px solid var(--edu-border)",
            }}
          >
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: "1rem" }}>
              <div>
                <span
                  style={{
                    fontSize: "0.75rem",
                    fontWeight: 700,
                    padding: "0.2rem 0.55rem",
                    borderRadius: "var(--radius-full)",
                    backgroundColor: "var(--status-ineligible-bg)",
                    color: "var(--status-ineligible)",
                  }}
                >
                  Auditor Action
                </span>
                <h3 style={{ fontSize: "1.25rem", fontWeight: 700, color: "var(--edu-text-main)", margin: "0.3rem 0 0 0" }}>
                  Reject Rule #{rejectingRule.id}
                </h3>
              </div>
              <button
                type="button"
                className="drawer-close-btn"
                onClick={() => setRejectingRule(null)}
                style={{ background: "none", border: "none", fontSize: "1.3rem", cursor: "pointer" }}
              >
                ✕
              </button>
            </div>

            <p style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", marginBottom: "1rem", lineHeight: 1.45 }}>
              Rejected rules remain recorded in the audit database for historical analysis but will not be activated in the production reasoning engine.
            </p>

            <div style={{ marginBottom: "1rem" }}>
              <label style={{ display: "block", fontSize: "0.8rem", fontWeight: 600, marginBottom: "0.25rem" }}>
                Select Common Rejection Reason
              </label>
              <select
                className="form-select"
                value={rejectReason}
                onChange={(e) => setRejectReason(e.target.value)}
                style={{ width: "100%" }}
              >
                <option value="Does not meet current institutional criteria">Does not meet current institutional criteria</option>
                <option value="Inaccurate entity or threshold extraction">Inaccurate entity or threshold extraction</option>
                <option value="Duplicate candidate rule already exists in policy version">Duplicate candidate rule already exists in policy version</option>
                <option value="Source policy document superseded by Senate circular">Source policy document superseded by Senate circular</option>
                <option value="Other / Custom Reason">Other / Custom Reason</option>
              </select>
            </div>

            <div style={{ marginBottom: "1.25rem" }}>
              <label style={{ display: "block", fontSize: "0.8rem", fontWeight: 600, marginBottom: "0.25rem" }}>
                Specific Auditor Notes
              </label>
              <textarea
                className="form-input"
                rows={2}
                placeholder="Optional detailed rationale..."
                value={customRejectReason}
                onChange={(e) => setCustomRejectReason(e.target.value)}
              />
            </div>

            <div style={{ display: "flex", justifyContent: "flex-end", gap: "0.75rem" }}>
              <button
                type="button"
                className="btn-ghost"
                onClick={() => setRejectingRule(null)}
              >
                Cancel
              </button>
              <button
                type="button"
                className="btn-primary"
                onClick={handleConfirmReject}
                style={{ backgroundColor: "var(--status-ineligible)" }}
              >
                Confirm Rejection ✕
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
