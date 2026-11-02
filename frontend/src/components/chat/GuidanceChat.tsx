"use client";

import React, { useRef, useEffect } from "react";
import { ChatMessage, CandidateChatProfile, RuleTrace } from "@/types/admission";

interface GuidanceChatProps {
  chatMessages: ChatMessage[];
  chatInput: string;
  setChatInput: (input: string) => void;
  isChatLoading: boolean;
  chatProfile: CandidateChatProfile;
  onSendMessage: (msgText?: string) => void;
  onClearProfile: () => void;
  onInspectAlternative?: (programmeId: number) => void;
}

export const GuidanceChat: React.FC<GuidanceChatProps> = ({
  chatMessages,
  chatInput,
  setChatInput,
  isChatLoading,
  chatProfile,
  onSendMessage,
  onClearProfile,
  onInspectAlternative,
}) => {
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [chatMessages, isChatLoading]);

  return (
    <div className="container" style={{ padding: "1.5rem 0" }}>
      <div className="chat-container">
        {/* Main Thread */}
        <div className="chat-thread-card">
          <div className="chat-messages">
            {chatMessages.map((msg) => (
              <div key={msg.id} className={`chat-bubble ${msg.sender}`}>
                <div style={{ whiteSpace: "pre-wrap" }}>{msg.text}</div>

                {/* Grounded Rich Evaluation Card if returned */}
                {msg.evaluation && (
                  <div
                    style={{
                      marginTop: "10px",
                      padding: "12px",
                      backgroundColor: "var(--edu-surface)",
                      borderRadius: "var(--radius-md)",
                      border: "1px solid var(--edu-border)",
                      color: "var(--edu-text-main)",
                    }}
                  >
                    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                      <span
                        style={{
                          fontWeight: 700,
                          fontSize: "0.85rem",
                          color:
                            msg.evaluation.verdict === "ELIGIBLE"
                              ? "var(--status-eligible)"
                              : msg.evaluation.verdict === "INELIGIBLE"
                              ? "var(--status-ineligible)"
                              : "var(--status-indeterminate)",
                        }}
                      >
                        {msg.evaluation.verdict === "ELIGIBLE"
                          ? "✓ Meets Checked Requirements"
                          : msg.evaluation.verdict === "INELIGIBLE"
                          ? "✕ Requirements Not Met"
                          : "? More Information Needed"}
                      </span>
                    </div>

                    <div style={{ fontSize: "0.95rem", fontWeight: 600, marginTop: "4px" }}>
                      {msg.evaluation.programme_name} ({msg.evaluation.institution_code})
                    </div>

                    {msg.evaluation.violated_rules && msg.evaluation.violated_rules.length > 0 && (
                      <div style={{ marginTop: "6px", fontSize: "0.825rem", color: "var(--status-ineligible)" }}>
                        <strong>Requirements not met:</strong>
                        <ul style={{ paddingLeft: "1.2rem", marginTop: "3px" }}>
                          {msg.evaluation.violated_rules.map((vr: RuleTrace, i: number) => (
                            <li key={i}>{vr.trace_message}</li>
                          ))}
                        </ul>
                      </div>
                    )}

                    {msg.evaluation.recommended_alternatives && msg.evaluation.recommended_alternatives.length > 0 && (
                      <div style={{ marginTop: "8px", borderTop: "1px solid var(--edu-border)", paddingTop: "6px", fontSize: "0.825rem" }}>
                        <span style={{ fontWeight: 600, color: "var(--edu-primary)" }}>
                          Allied course you may qualify for:
                        </span>
                        <div style={{ display: "flex", justifyContent: "space-between", marginTop: "2px" }}>
                          <span>
                            {msg.evaluation.recommended_alternatives[0].programme_name} (
                            {msg.evaluation.recommended_alternatives[0].institution_code})
                          </span>
                          <span style={{ fontWeight: 700, color: "var(--status-eligible)" }}>
                            {msg.evaluation.recommended_alternatives[0].match_score}% Match
                          </span>
                        </div>
                        {onInspectAlternative && (
                          <button
                            type="button"
                            className="btn-ghost"
                            onClick={() => onInspectAlternative(msg.evaluation!.recommended_alternatives[0].programme_id)}
                            style={{ fontSize: "0.775rem", padding: "2px 0", marginTop: "4px" }}
                          >
                            View Requirements for This Alternative →
                          </button>
                        )}
                      </div>
                    )}
                  </div>
                )}

                {/* Suggested Action Chips */}
                {msg.suggestedActions && msg.suggestedActions.length > 0 && (
                  <div className="chat-chips">
                    {msg.suggestedActions.map((act, i) => (
                      <button
                        key={i}
                        type="button"
                        className="chat-chip"
                        onClick={() => onSendMessage(act)}
                      >
                        {act}
                      </button>
                    ))}
                  </div>
                )}

                <div
                  style={{
                    fontSize: "0.7rem",
                    color: msg.sender === "user" ? "rgba(255,255,255,0.7)" : "var(--edu-text-subtle)",
                    marginTop: "6px",
                    textAlign: "right",
                  }}
                >
                  {msg.timestamp}
                </div>
              </div>
            ))}

            {isChatLoading && (
              <div className="chat-bubble bot" style={{ fontSize: "0.875rem", color: "var(--edu-text-muted)" }}>
                Checking verified admission requirements...
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>

          {/* Input Bar */}
          <div className="chat-input-bar">
            <input
              type="text"
              className="form-input"
              placeholder="Ask a question (e.g. 'I scored 240 in JAMB with B3 in Maths. Can I study Computer Science at UNILAG?')..."
              value={chatInput}
              onChange={(e) => setChatInput(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && !isChatLoading && onSendMessage()}
              disabled={isChatLoading}
            />
            <button
              className="btn-primary"
              onClick={() => onSendMessage()}
              disabled={isChatLoading || !chatInput.trim()}
            >
              Send
            </button>
          </div>
        </div>

        {/* Profile Slots Sidebar */}
        <div className="chat-profile-card">
          <div className="chat-profile-title">
            Your Captured Results
          </div>
          <p style={{ fontSize: "0.825rem", color: "var(--edu-text-muted)" }}>
            As you chat, our assistant automatically identifies your score and grades.
          </p>

          <div style={{ display: "flex", flexDirection: "column", gap: "10px", fontSize: "0.875rem" }}>
            <div>
              <span className="form-hint">JAMB UTME Score</span>
              <div style={{ fontWeight: 600, color: "var(--edu-text-main)" }}>
                {chatProfile.utme_score !== null ? `${chatProfile.utme_score} / 400` : "Not provided yet"}
              </div>
            </div>

            <div>
              <span className="form-hint">Examination Sittings</span>
              <div style={{ fontWeight: 600, color: "var(--edu-text-main)" }}>
                {chatProfile.sittings_count} sitting(s)
              </div>
            </div>

            <div>
              <span className="form-hint">O&apos;Level Grades Detected</span>
              {chatProfile.olevel_results.length === 0 ? (
                <div style={{ color: "var(--edu-text-subtle)", fontSize: "0.8rem", marginTop: "2px" }}>
                  None stated yet
                </div>
              ) : (
                <div style={{ display: "flex", flexDirection: "column", gap: "4px", marginTop: "4px" }}>
                  {chatProfile.olevel_results.map((r, i) => (
                    <div
                      key={i}
                      style={{
                        display: "flex",
                        justifyContent: "space-between",
                        padding: "3px 8px",
                        backgroundColor: "var(--edu-surface-muted)",
                        borderRadius: "var(--radius-sm)",
                        fontSize: "0.8rem",
                      }}
                    >
                      <span>{r.subject}</span>
                      <strong>{r.grade}</strong>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>

          <div style={{ marginTop: "auto", paddingTop: "1rem", borderTop: "1px solid var(--edu-border)" }}>
            <button
              type="button"
              className="btn-secondary"
              style={{ width: "100%", fontSize: "0.825rem" }}
              onClick={onClearProfile}
            >
              Reset Chat Profile
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
