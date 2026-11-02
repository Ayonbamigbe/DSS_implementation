"use client";

import React, { useRef, useEffect, useState } from "react";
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
  onTransferToWizard?: () => void;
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
  onTransferToWizard,
}) => {
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const [showGuideBanner, setShowGuideBanner] = useState<boolean>(true);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [chatMessages, isChatLoading]);

  const quickStartPrompts = [
    { label: "UNILAG Comp Sci (245)", query: "Can I study Computer Science at UNILAG with a JAMB score of 245?" },
    { label: "UI Nursing Cut-off", query: "What is the official cut-off mark for Nursing Science at University of Ibadan?" },
    { label: "Law JAMB Subjects", query: "What 4 JAMB subjects do I need to study Law at UNILAG?" },
    { label: "ABU Medicine Sittings", query: "Does Ahmadu Bello University accept two O'Level sittings for Medicine and Surgery?" },
    { label: "Engineering with 190", query: "I scored 190 in JAMB with credit passes in science subjects. What engineering course can I study?" },
  ];

  return (
    <div className="container" style={{ padding: "1.5rem 0" }}>
      {/* Onboarding Hints & Capability Cards */}
      {showGuideBanner && (
        <div className="onboarding-guide-banner" style={{ marginBottom: "1.25rem" }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", gap: "1rem" }}>
            <div>
              <div style={{ display: "inline-block", fontSize: "0.75rem", fontWeight: 700, textTransform: "uppercase", color: "var(--edu-primary)", marginBottom: "0.25rem" }}>
                💡 Interactive Conversational Query Subsystem
              </div>
              <h3 style={{ fontSize: "1.1rem", fontWeight: 700, color: "var(--edu-text-main)", margin: "0 0 0.35rem 0" }}>
                Query Admission Policies in Plain English — Evaluated Deterministically
              </h3>
              <p style={{ fontSize: "0.85rem", color: "var(--edu-text-muted)", margin: 0, lineHeight: 1.5 }}>
                Used by candidates and guidance counsellors to query requirements via natural language. Our NLP slot-filler parses scores, subjects, and sittings from your text and checks them against validated constraints:
              </p>
            </div>
            <button
              type="button"
              onClick={() => setShowGuideBanner(false)}
              aria-label="Dismiss guide"
              style={{
                background: "none",
                border: "none",
                fontSize: "1.2rem",
                cursor: "pointer",
                color: "var(--edu-text-subtle)",
                padding: "2px 6px",
              }}
            >
              ✕
            </button>
          </div>

          <div className="onboarding-capabilities-grid">
            <div
              className="onboarding-capability-card"
              onClick={() => onSendMessage("What is the official cut-off mark for Nursing Science at University of Ibadan?")}
            >
              <div style={{ fontSize: "1.2rem", marginBottom: "4px" }}>🎯</div>
              <div style={{ fontWeight: 600, fontSize: "0.875rem", color: "var(--edu-text-main)" }}>Check Cut-Off Marks</div>
              <div style={{ fontSize: "0.775rem", color: "var(--edu-text-muted)", marginTop: "2px" }}>
                Find verified minimum JAMB UTME scores across 233 Nigerian universities.
              </div>
            </div>

            <div
              className="onboarding-capability-card"
              onClick={() => onSendMessage("What 4 JAMB subjects do I need to study Law at UNILAG?")}
            >
              <div style={{ fontSize: "1.2rem", marginBottom: "4px" }}>📚</div>
              <div style={{ fontWeight: 600, fontSize: "0.875rem", color: "var(--edu-text-main)" }}>Subject Combinations</div>
              <div style={{ fontSize: "0.775rem", color: "var(--edu-text-muted)", marginTop: "2px" }}>
                Verify compulsory O&apos;Level and JAMB combinations before registration.
              </div>
            </div>

            <div
              className="onboarding-capability-card"
              onClick={() => onSendMessage("Does Ahmadu Bello University accept two O'Level sittings for Medicine and Surgery?")}
            >
              <div style={{ fontSize: "1.2rem", marginBottom: "4px" }}>📝</div>
              <div style={{ fontWeight: 600, fontSize: "0.875rem", color: "var(--edu-text-main)" }}>O&apos;Level Sitting Rules</div>
              <div style={{ fontSize: "0.775rem", color: "var(--edu-text-muted)", marginTop: "2px" }}>
                Check if your faculty permits combining WAEC, NECO, or NABTEB results.
              </div>
            </div>

            <div
              className="onboarding-capability-card"
              onClick={() => onSendMessage("I scored 190 in JAMB with science subjects. What allied courses can I qualify for?")}
            >
              <div style={{ fontSize: "1.2rem", marginBottom: "4px" }}>🔄</div>
              <div style={{ fontWeight: 600, fontSize: "0.875rem", color: "var(--edu-text-main)" }}>Allied Alternatives</div>
              <div style={{ fontSize: "0.775rem", color: "var(--edu-text-muted)", marginTop: "2px" }}>
                If ineligible, discover accredited alternatives sharing your core subjects.
              </div>
            </div>
          </div>
        </div>
      )}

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

          {/* Quick-Start Prompt Chips Carousel */}
          <div style={{ padding: "0.5rem 1rem", borderTop: "1px solid var(--edu-border)", backgroundColor: "var(--edu-surface-muted)" }}>
            <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginBottom: "0.35rem" }}>
              <span style={{ fontSize: "0.75rem", color: "var(--edu-text-subtle)", fontWeight: 600 }}>
                👇 Click a sample question or type in your own words:
              </span>
            </div>
            <div style={{ display: "flex", gap: "0.4rem", overflowX: "auto", paddingBottom: "2px" }}>
              {quickStartPrompts.map((p, idx) => (
                <button
                  key={idx}
                  type="button"
                  onClick={() => onSendMessage(p.query)}
                  style={{
                    whiteSpace: "nowrap",
                    padding: "0.3rem 0.65rem",
                    fontSize: "0.775rem",
                    fontWeight: 500,
                    borderRadius: "var(--radius-full)",
                    backgroundColor: "var(--edu-surface)",
                    color: "var(--edu-primary)",
                    border: "1px solid var(--edu-border)",
                    cursor: "pointer",
                    transition: "all 0.15s ease",
                  }}
                  title={p.query}
                >
                  {p.label}
                </button>
              ))}
            </div>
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
          <p style={{ fontSize: "0.825rem", color: "var(--edu-text-muted)", marginBottom: "0.75rem" }}>
            As you chat, our assistant automatically identifies your score and grades.
          </p>

          <div
            style={{
              padding: "0.65rem",
              backgroundColor: "var(--edu-primary-light)",
              borderRadius: "var(--radius-sm)",
              fontSize: "0.775rem",
              color: "var(--edu-primary)",
              lineHeight: 1.4,
              marginBottom: "1rem",
              border: "1px solid rgba(37, 99, 235, 0.2)",
            }}
          >
            <strong>💡 How this works:</strong> You never have to fill manual forms in chat. Mention your grades (e.g. <em>&quot;A1 in Maths, C4 in Physics&quot;</em>) and the system populates this card automatically.
          </div>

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

          <div style={{ marginTop: "auto", paddingTop: "1rem", borderTop: "1px solid var(--edu-border)", display: "flex", flexDirection: "column", gap: "0.5rem" }}>
            {onTransferToWizard && (
              <button
                type="button"
                className="btn-primary"
                style={{ width: "100%", fontSize: "0.825rem", padding: "0.5rem" }}
                onClick={onTransferToWizard}
              >
                Transfer to 4-Step Wizard →
              </button>
            )}
            <button
              type="button"
              className="btn-secondary"
              style={{ width: "100%", fontSize: "0.825rem", padding: "0.5rem" }}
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
