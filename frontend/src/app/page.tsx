"use client";

import React, { useState, useEffect, useRef } from "react";

const getApiBase = () => {
  if (typeof window !== "undefined") {
    return `http://${window.location.hostname}:8000/api/v1`;
  }
  return "http://127.0.0.1:8000/api/v1";
};

interface Institution {
  id: number;
  name: string;
  code: string;
  institution_type: string;
  state: string;
  geopolitical_zone: string;
}

interface Programme {
  id: number;
  name: string;
  degree_awarded: string;
  faculty_id: number;
  faculty_name: string;
  institution_id: number;
  institution_name: string;
  institution_code: string;
  institution_type: string;
  min_score: number;
}

interface OLevelItem {
  subject: string;
  grade: string;
  sitting_number: number;
}

interface PolicyDocument {
  id: number;
  title: string;
  issuing_authority: string;
  document_type: string;
  publication_year: number;
  source_url?: string;
  created_at: string;
  rule_count: number;
}

interface RuleTrace {
  rule_code: string;
  rule_type: string;
  description: string;
  status: string;
  candidate_value: unknown;
  required_value: unknown;
  trace_message: string;
  policy_citation: string;
  source_page?: number;
  document_title?: string;
  document_type?: string;
  issuing_authority?: string;
}

interface RecommendedProgramme {
  programme_id: number;
  programme_name: string;
  faculty_name: string;
  institution_id: number;
  institution_name: string;
  institution_code: string;
  institution_type: string;
  min_score: number;
  match_score: number;
  rationale: string;
  satisfied_conditions_summary: string[];
}

interface EvaluationResponse {
  assessment_id: number;
  verdict: "ELIGIBLE" | "INELIGIBLE" | "INDETERMINATE";
  programme_id: number;
  programme_name: string;
  faculty_name: string;
  institution_name: string;
  institution_code: string;
  admission_cycle: string;
  summary_explanation: string;
  traces: RuleTrace[];
  satisfied_rules: RuleTrace[];
  violated_rules: RuleTrace[];
  indeterminate_rules: RuleTrace[];
  recommended_alternatives: RecommendedProgramme[];
  execution_time_ms: number;
}

interface RuleConditionData {
  target_value: unknown;
}

interface RuleDetail {
  id: number;
  rule_code: string;
  rule_type: string;
  description: string;
  source_citation: string;
  source_page?: number;
  document_title?: string;
  document_type?: string;
  issuing_authority?: string;
  conditions: RuleConditionData[];
}

interface ProgrammeDetail {
  id: number;
  name: string;
  degree_awarded: string;
  faculty_name: string;
  institution_name: string;
  institution_code: string;
  admission_cycle: string;
  rules: RuleDetail[];
}

interface PendingRuleItem {
  id: number;
  programme_id?: number;
  programme_name?: string;
  institution_name?: string;
  raw_text_snippet: string;
  source_citation: string;
  source_page?: number;
  extracted_rule_type: string;
  extracted_rule_code: string;
  description: string;
  extracted_conditions: {
    criterion?: string;
    operator?: string;
    target_value?: Record<string, unknown>;
  };
  confidence_score: number;
  status: "PENDING_REVIEW" | "APPROVED" | "REJECTED" | "MODIFIED";
  reviewer_notes?: string;
  approved_rule_id?: number;
  created_at: string;
  reviewed_at?: string;
}

interface ChatMessage {
  id: string;
  sender: "user" | "bot";
  text: string;
  evaluation?: EvaluationResponse;
  suggestedActions?: string[];
  timestamp: string;
}

interface CandidateChatProfile {
  utme_score: number | null;
  utme_subjects: string[] | null;
  olevel_results: OLevelItem[];
  sittings_count: number;
}

const COMMON_OLEVEL_SUBJECTS = [
  "English Language",
  "Mathematics",
  "Physics",
  "Chemistry",
  "Biology",
  "Economics",
  "Literature in English",
  "Government",
  "Christian Religious Studies",
  "Islamic Religious Studies",
  "Agricultural Science",
  "Geography",
  "Further Mathematics",
  "Commerce",
];

const GRADES = ["A1", "B2", "B3", "C4", "C5", "C6", "D7", "E8", "F9"];

let messageCounter = 1;
function getNextId(prefix: string): string {
  messageCounter += 1;
  return `${prefix}-${messageCounter}`;
}

function getDefaultUtmeSubjects(prog: Programme | undefined): string[] {
  if (!prog) return ["English Language", "Mathematics", "Physics", "Chemistry"];
  const fn = (prog.faculty_name || "").toLowerCase();
  const pn = (prog.name || "").toLowerCase();

  if (fn.includes("law") || pn.includes("law")) {
    return ["English Language", "Literature in English", "Government", "Christian Religious Studies"];
  }
  if (
    fn.includes("management") ||
    fn.includes("social") ||
    pn.includes("accounting") ||
    pn.includes("economics") ||
    pn.includes("political")
  ) {
    return ["English Language", "Mathematics", "Economics", "Commerce"];
  }
  if (
    fn.includes("medicine") ||
    fn.includes("health") ||
    fn.includes("pharmacy") ||
    pn.includes("medicine") ||
    pn.includes("biochemistry")
  ) {
    return ["English Language", "Biology", "Physics", "Chemistry"];
  }
  return ["English Language", "Mathematics", "Physics", "Chemistry"];
}

export default function Home() {
  const [activeTab, setActiveTab] = useState<"chat" | "evaluator" | "knowledge" | "nlp">("chat");
  const [institutions, setInstitutions] = useState<Institution[]>([]);
  const [programmes, setProgrammes] = useState<Programme[]>([]);
  const [apiConnected, setApiConnected] = useState<boolean>(false);

  // Evaluator State
  const [selectedInstId, setSelectedInstId] = useState<number | "">("");
  const [selectedProgId, setSelectedProgId] = useState<number | "">("");
  const [utmeScore, setUtmeScore] = useState<number>(230);
  const [utmeSubjects, setUtmeSubjects] = useState<string[]>([
    "English Language",
    "Mathematics",
    "Physics",
    "Chemistry",
  ]);
  const [sittingsCount, setSittingsCount] = useState<number>(1);
  const [olevelRows, setOlevelRows] = useState<OLevelItem[]>([
    { subject: "English Language", grade: "B3", sitting_number: 1 },
    { subject: "Mathematics", grade: "A1", sitting_number: 1 },
    { subject: "Physics", grade: "B2", sitting_number: 1 },
    { subject: "Chemistry", grade: "C4", sitting_number: 1 },
    { subject: "Biology", grade: "C5", sitting_number: 1 },
  ]);
  const [isEvaluating, setIsEvaluating] = useState<boolean>(false);
  const [evalResult, setEvalResult] = useState<EvaluationResponse | null>(null);

  // Chat State
  const [chatMessages, setChatMessages] = useState<ChatMessage[]>([
    {
      id: "msg-welcome",
      sender: "bot",
      text: "Hello! I am your University Admission Decision Support Assistant. You can describe your credentials in plain English (e.g., 'I scored 230 in JAMB and had B3 in Maths, C4 in English, B2 in Physics. Can I study Computer Science at UNILAG?').",
      suggestedActions: [
        "Check Computer Science at UNILAG",
        "Check Medicine at UI",
        "Check Law at OAU",
      ],
      timestamp: "Just now",
    },
  ]);
  const [chatInput, setChatInput] = useState<string>("");
  const [isChatLoading, setIsChatLoading] = useState<boolean>(false);
  const [chatProfile, setChatProfile] = useState<CandidateChatProfile>({
    utme_score: null,
    utme_subjects: null,
    olevel_results: [],
    sittings_count: 1,
  });
  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Knowledge Base State
  const [selectedProgDetail, setSelectedProgDetail] = useState<ProgrammeDetail | null>(null);
  const [searchTerm, setSearchTerm] = useState<string>("");
  const [policyDocuments, setPolicyDocuments] = useState<PolicyDocument[]>([]);
  const [docCategoryFilter, setDocCategoryFilter] = useState<string>("ALL");
  const [docSearchTerm, setDocSearchTerm] = useState<string>("");
  const [policyRepoSubTab, setPolicyRepoSubTab] = useState<"publications" | "programmes">("publications");

  // NLP HITL Workbench State
  const [pendingRules, setPendingRules] = useState<PendingRuleItem[]>([]);
  const [nlpInputText, setNlpInputText] = useState<string>("");
  const [nlpCitation, setNlpCitation] = useState<string>("JAMB Brochure 2025/2026, Section Faculty of Science");
  const [nlpPage, setNlpPage] = useState<number | "">(112);
  const [nlpProgrammeId, setNlpProgrammeId] = useState<number | "">("");
  const [isExtracting, setIsExtracting] = useState<boolean>(false);
  const [nlpFilterStatus, setNlpFilterStatus] = useState<"ALL" | "PENDING_REVIEW" | "APPROVED" | "REJECTED">("ALL");
  const [nlpActionLoading, setNlpActionLoading] = useState<number | null>(null);
  const [nlpFeedback, setNlpFeedback] = useState<{ type: "success" | "error"; message: string } | null>(null);

  const fetchPendingRules = async () => {
    try {
      const res = await fetch(`${getApiBase()}/nlp/pending`);
      if (res.ok) {
        const data: PendingRuleItem[] = await res.json();
        setPendingRules(data);
      }
    } catch (err) {
      console.error(err);
    }
  };

  const fetchPolicyDocuments = async () => {
    try {
      const res = await fetch(`${getApiBase()}/policy-documents`);
      if (res.ok) {
        const data: PolicyDocument[] = await res.json();
        setPolicyDocuments(data);
      }
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {
    let isMounted = true;
    const init = async () => {
      try {
        const base = getApiBase();
        const [hRes, iRes, pRes, docRes] = await Promise.all([
          fetch(`${base}/health`),
          fetch(`${base}/institutions`),
          fetch(`${base}/programmes`),
          fetch(`${base}/policy-documents`),
        ]);
        if (!isMounted) return;
        if (hRes.ok) setApiConnected(true);

        let initialInstId: number | "" = "";
        let loadedProgrammes: Programme[] = [];

        if (iRes.ok) {
          const iData: Institution[] = await iRes.json();
          setInstitutions(iData);
          if (iData.length > 0) {
            initialInstId = iData[0].id;
            setSelectedInstId(initialInstId);
          }
        }
        if (pRes.ok) {
          const pData: Programme[] = await pRes.json();
          loadedProgrammes = pData;
          setProgrammes(pData);
        }

        // CRITICAL FIX: Ensure initial selectedProgId belongs to initialInstId
        if (loadedProgrammes.length > 0) {
          const matchingProgs = initialInstId
            ? loadedProgrammes.filter((p) => p.institution_id === initialInstId)
            : loadedProgrammes;
          const firstTarget = matchingProgs.length > 0 ? matchingProgs[0] : loadedProgrammes[0];
          setSelectedProgId(firstTarget.id);
          setNlpProgrammeId(firstTarget.id);
          setUtmeSubjects(getDefaultUtmeSubjects(firstTarget));
        }

        if (docRes.ok) {
          const dData: PolicyDocument[] = await docRes.json();
          setPolicyDocuments(dData);
        }
        await fetchPendingRules();
      } catch (err) {
        console.error(err);
      }
    };
    init();
    return () => {
      isMounted = false;
    };
  }, []);

  const handleInstitutionChange = (instId: number) => {
    setSelectedInstId(instId);
    const progsForInst = programmes.filter((p) => p.institution_id === instId);
    if (progsForInst.length > 0) {
      const firstProg = progsForInst[0];
      setSelectedProgId(firstProg.id);
      setUtmeSubjects(getDefaultUtmeSubjects(firstProg));
    }
  };

  const handleProgrammeChange = (progId: number) => {
    setSelectedProgId(progId);
    const target = programmes.find((p) => p.id === progId);
    if (target) {
      setUtmeSubjects(getDefaultUtmeSubjects(target));
    }
  };

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [chatMessages]);

  const handleEvaluate = async () => {
    if (!selectedProgId) return;
    setIsEvaluating(true);
    try {
      const payload = {
        programme_id: Number(selectedProgId),
        utme_score: utmeScore,
        utme_subjects: utmeSubjects,
        sittings_count: sittingsCount,
        olevel_results: olevelRows,
      };

      const res = await fetch(`${getApiBase()}/evaluate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (res.ok) {
        const data: EvaluationResponse = await res.json();
        setEvalResult(data);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setIsEvaluating(false);
    }
  };

  const handleSendMessage = async (msgText?: string) => {
    const textToSend = msgText || chatInput;
    if (!textToSend.trim()) return;

    const userMsgId = getNextId("user");
    const userMsg: ChatMessage = {
      id: userMsgId,
      sender: "user",
      text: textToSend,
      timestamp: "Just now",
    };

    setChatMessages((prev) => [...prev, userMsg]);
    if (!msgText) setChatInput("");
    setIsChatLoading(true);

    try {
      const res = await fetch(`${getApiBase()}/chat/message`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message: textToSend,
          current_profile: chatProfile,
        }),
      });

      if (res.ok) {
        const data = await res.json();
        setChatProfile(data.updated_profile);

        const botMsgId = getNextId("bot");
        const botMsg: ChatMessage = {
          id: botMsgId,
          sender: "bot",
          text: data.reply,
          evaluation: data.evaluation,
          suggestedActions: data.suggested_actions,
          timestamp: "Just now",
        };

        setChatMessages((prev) => [...prev, botMsg]);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setIsChatLoading(false);
    }
  };

  const handleInspectProgramme = async (progId: number) => {
    try {
      const res = await fetch(`${getApiBase()}/programmes/${progId}`);
      if (res.ok) {
        const data: ProgrammeDetail = await res.json();
        setSelectedProgDetail(data);
        setActiveTab("knowledge");
      }
    } catch (e) {
      console.error(e);
    }
  };

  const handleExtractRules = async () => {
    if (!nlpInputText.trim()) {
      setNlpFeedback({ type: "error", message: "Please enter or select brochure text to extract rules." });
      return;
    }
    setIsExtracting(true);
    setNlpFeedback(null);
    try {
      const res = await fetch(`${getApiBase()}/nlp/extract`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          raw_text: nlpInputText,
          citation: nlpCitation || "JAMB Brochure 2025/2026",
          source_page: nlpPage ? Number(nlpPage) : undefined,
          programme_id: nlpProgrammeId ? Number(nlpProgrammeId) : undefined,
          auto_queue: true,
        }),
      });
      if (res.ok) {
        const data = await res.json();
        setNlpFeedback({
          type: "success",
          message: `Successfully extracted ${data.count} constraint rule candidate(s) and queued for verification.`,
        });
        await fetchPendingRules();
      } else {
        setNlpFeedback({ type: "error", message: "Failed to extract policy rules from text." });
      }
    } catch (err) {
      console.error(err);
      setNlpFeedback({ type: "error", message: "Network error during extraction." });
    } finally {
      setIsExtracting(false);
    }
  };

  const handleApproveRule = async (pendingId: number) => {
    setNlpActionLoading(pendingId);
    try {
      const res = await fetch(`${getApiBase()}/nlp/pending/${pendingId}/approve`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          notes: "Approved and verified by admissions auditor",
          is_mandatory: true,
        }),
      });
      if (res.ok) {
        setNlpFeedback({
          type: "success",
          message: `Rule #${pendingId} approved and committed to active constraint reasoning engine!`,
        });
        await fetchPendingRules();
        await fetchPolicyDocuments();
        const pRes = await fetch(`${getApiBase()}/programmes`);
        if (pRes.ok) {
          const pData = await pRes.json();
          setProgrammes(pData);
        }
      }
    } catch (err) {
      console.error(err);
    } finally {
      setNlpActionLoading(null);
    }
  };

  const handleRejectRule = async (pendingId: number) => {
    const reason = window.prompt("Reason for rejection:", "Does not meet current institutional criteria");
    if (reason === null) return;
    setNlpActionLoading(pendingId);
    try {
      const res = await fetch(`${getApiBase()}/nlp/pending/${pendingId}/reject`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ reason: reason || "Rejected by admissions auditor" }),
      });
      if (res.ok) {
        setNlpFeedback({
          type: "success",
          message: `Rule #${pendingId} rejected.`,
        });
        await fetchPendingRules();
      }
    } catch (err) {
      console.error(err);
    } finally {
      setNlpActionLoading(null);
    }
  };

  const filteredProgrammes = programmes.filter((p) => {
    const matchesSearch =
      p.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      p.institution_name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      p.faculty_name.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesInst = selectedInstId ? p.institution_id === selectedInstId : true;
    return matchesSearch && matchesInst;
  });

  return (
    <div>
      {/* Header */}
      <header className="header-container">
        <a href="#" className="brand-title">
          <span>HYBRID ADMISSION DSS</span>
          <span className="brand-dot"></span>
        </a>

        {/* Floating Nav Pill (Ventriloc 200px container) */}
        <nav className="nav-pill-container" aria-label="Main Navigation">
          <button
            className={`nav-pill-item ${activeTab === "chat" ? "active" : ""}`}
            onClick={() => setActiveTab("chat")}
          >
            Guidance Chat
          </button>
          <button
            className={`nav-pill-item ${activeTab === "evaluator" ? "active" : ""}`}
            onClick={() => setActiveTab("evaluator")}
          >
            Eligibility Checker
          </button>
          <button
            className={`nav-pill-item ${activeTab === "knowledge" ? "active" : ""}`}
            onClick={() => setActiveTab("knowledge")}
          >
            Policy Repository
          </button>
          <button
            className={`nav-pill-item ${activeTab === "nlp" ? "active" : ""}`}
            onClick={() => {
              setActiveTab("nlp");
              fetchPendingRules();
            }}
          >
            Policy Extractor & HITL
          </button>
        </nav>

        <div className="status-indicator">
          <span
            className="status-dot"
            style={{ backgroundColor: apiConnected ? "var(--status-eligible)" : "var(--status-ineligible)" }}
          ></span>
          <span>{apiConnected ? "FASTAPI CONNECTED" : "OFFLINE"}</span>
        </div>
      </header>

      {/* Hero Section */}
      <section className="hero-section">
        <div className="hero-tag">
          <span>●</span>
          <span>NEURO-SYMBOLIC ADMISSION INTELLIGENCE</span>
        </div>
        <h1 className="hero-headline">
          Deterministic admission guidance for Nigerian universities.
        </h1>
        <p className="hero-subtext">
          Combines natural language profile slot-filling with auditable constraint reasoning.
          Evaluates UTME scores, O-Level credits, and sitting restrictions against human-validated
          JAMB brochures and university regulations with zero hallucination.
        </p>

        {/* Data Strip */}
        <div className="stat-pills-row">
          <span className="stat-pill">
            <strong>5</strong> Accredited Universities
          </span>
          <span className="stat-pill">
            <strong>20</strong> Benchmark Programmes
          </span>
          <span className="stat-pill">
            <strong>Tri-State</strong> CSP Engine (Eligible / Ineligible / Indeterminate)
          </span>
          <span className="stat-pill">
            <strong>17 Authoritative Publications</strong> (JAMB, Senate, WAEC/NECO, Handbooks)
          </span>
        </div>
      </section>

      {/* Main Workspace */}
      <main className="workspace-container">
        {/* TAB 1: CONVERSATIONAL GUIDANCE ASSISTANT */}
        {activeTab === "chat" && (
          <div className="chat-layout">
            <div className="chat-thread-container">
              <div className="chat-messages-area">
                {chatMessages.map((msg) => (
                  <div key={msg.id} className={`chat-bubble ${msg.sender}`}>
                    <div style={{ whiteSpace: "pre-wrap" }}>{msg.text}</div>

                    {/* Rich Evaluation Card */}
                    {msg.evaluation && (
                      <div
                        className={`chat-card-verdict ${msg.evaluation.verdict.toLowerCase()}`}
                      >
                        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                          <strong>
                            VERDICT: {msg.evaluation.verdict}
                          </strong>
                          <span className="font-mono" style={{ fontSize: "11px" }}>
                            {msg.evaluation.execution_time_ms}ms
                          </span>
                        </div>

                        {msg.evaluation.violated_rules && msg.evaluation.violated_rules.length > 0 && (
                          <div style={{ marginTop: "8px", fontSize: "12px" }}>
                            <div style={{ fontWeight: 600 }}>Constraint Failures:</div>
                            {msg.evaluation.violated_rules.map((vr: RuleTrace, i: number) => (
                              <div key={i} style={{ marginTop: "4px" }}>
                                • {vr.rule_type}: {vr.trace_message}
                                <div style={{ color: "var(--slate)", fontSize: "11px", marginTop: "2px", display: "flex", flexWrap: "wrap", alignItems: "center", gap: "6px" }}>
                                  {vr.issuing_authority && (
                                    <span className="stat-pill" style={{ padding: "1px 6px", fontSize: "10px", textTransform: "none", backgroundColor: "rgba(0,0,0,0.06)" }}>
                                      {vr.issuing_authority}
                                    </span>
                                  )}
                                  <span>{vr.policy_citation}</span>
                                </div>
                              </div>
                            ))}
                          </div>
                        )}

                        {msg.evaluation.recommended_alternatives && msg.evaluation.recommended_alternatives.length > 0 && (
                          <div style={{ marginTop: "10px", borderTop: "1px solid rgba(0,0,0,0.08)", paddingTop: "8px" }}>
                            <div style={{ fontWeight: 600 }}>Top Alternative Course:</div>
                            <div style={{ display: "flex", justifyContent: "space-between", marginTop: "4px" }}>
                              <span>{msg.evaluation.recommended_alternatives[0].programme_name} ({msg.evaluation.recommended_alternatives[0].institution_code})</span>
                              <span className="alt-score-badge">
                                {msg.evaluation.recommended_alternatives[0].match_score}% MATCH
                              </span>
                            </div>
                          </div>
                        )}
                      </div>
                    )}

                    {/* Suggested Action Chips */}
                    {msg.suggestedActions && msg.suggestedActions.length > 0 && (
                      <div className="chips-container">
                        {msg.suggestedActions.map((act, i) => (
                          <button
                            key={i}
                            className="prompt-chip"
                            onClick={() => handleSendMessage(act)}
                          >
                            {act}
                          </button>
                        ))}
                      </div>
                    )}

                    <div
                      style={{
                        fontSize: "10px",
                        color: msg.sender === "user" ? "rgba(255,255,255,0.6)" : "var(--slate)",
                        marginTop: "6px",
                        textAlign: "right",
                        fontFamily: "var(--font-mono)",
                      }}
                    >
                      {msg.timestamp}
                    </div>
                  </div>
                ))}
                {isChatLoading && (
                  <div className="chat-bubble bot font-mono" style={{ fontSize: "12px" }}>
                    Evaluating verified policy rules...
                  </div>
                )}
                <div ref={messagesEndRef} />
              </div>

              {/* Chat Input Bar */}
              <div className="chat-input-row">
                <input
                  type="text"
                  className="chat-input-field"
                  placeholder="Tell me your UTME score, O-Level grades, or ask about a course..."
                  value={chatInput}
                  onChange={(e) => setChatInput(e.target.value)}
                  onKeyDown={(e) => e.key === "Enter" && handleSendMessage()}
                  disabled={isChatLoading}
                />
                <button
                  className="btn-primary"
                  onClick={() => handleSendMessage()}
                  disabled={isChatLoading || !chatInput.trim()}
                >
                  Send
                </button>
              </div>
            </div>

            {/* Extracted Profile Sidebar */}
            <div className="card-ash" style={{ height: "fit-content" }}>
              <h3 style={{ fontSize: "1rem", marginBottom: "1rem", borderBottom: "1px solid var(--mist)", paddingBottom: "8px" }}>
                Active Profile Slots
              </h3>
              <p style={{ fontSize: "12px", color: "var(--steel)", marginBottom: "1rem" }}>
                Slot-filling extracts your academic credentials from dialogue turns.
              </p>

              <div style={{ display: "flex", flexDirection: "column", gap: "12px", fontSize: "13px" }}>
                <div>
                  <span className="form-label">UTME Score:</span>
                  <div className="font-mono" style={{ fontSize: "15px", fontWeight: 500 }}>
                    {chatProfile.utme_score !== null ? chatProfile.utme_score : "Not provided"}
                  </div>
                </div>

                <div>
                  <span className="form-label">Sittings Limit:</span>
                  <div className="font-mono">
                    {chatProfile.sittings_count} sitting(s)
                  </div>
                </div>

                <div>
                  <span className="form-label">Parsed O-Level Grades:</span>
                  {chatProfile.olevel_results.length === 0 ? (
                    <div style={{ color: "var(--slate)", fontSize: "12px" }}>No grades captured yet</div>
                  ) : (
                    <ul style={{ listStyle: "none", marginTop: "4px" }}>
                      {chatProfile.olevel_results.map((r: OLevelItem, i: number) => (
                        <li key={i} className="font-mono" style={{ fontSize: "12px", display: "flex", justifyContent: "space-between" }}>
                          <span>{r.subject}</span>
                          <strong>{r.grade}</strong>
                        </li>
                      ))}
                    </ul>
                  )}
                </div>
              </div>

              <div style={{ marginTop: "1.5rem", borderTop: "1px solid var(--mist)", paddingTop: "1rem" }}>
                <button
                  className="btn-ghost"
                  style={{ width: "100%", fontSize: "12px" }}
                  onClick={() => {
                    setChatProfile({
                      utme_score: null,
                      utme_subjects: null,
                      olevel_results: [],
                      sittings_count: 1,
                    });
                    setChatMessages((prev) => [
                      ...prev,
                      {
                        id: getNextId("reset"),
                        sender: "bot",
                        text: "Profile slots cleared. You can start fresh by stating your academic credentials.",
                        timestamp: "Now",
                      },
                    ]);

                  }}
                >
                  Clear Active Profile
                </button>
              </div>
            </div>
          </div>
        )}

        {/* TAB 2: STRUCTURED PROFILE EVALUATOR */}
        {activeTab === "evaluator" && (
          <div>
            <div className="card-ash" style={{ marginBottom: "2rem" }}>
              <h2 style={{ fontSize: "1.5rem", marginBottom: "0.5rem" }}>
                Structured Candidate Eligibility Wizard
              </h2>
              <p style={{ color: "var(--steel)", fontSize: "14px", marginBottom: "1.5rem" }}>
                Select an institution and programme, specify your examination scores and sittings,
                and run deterministic constraint checking.
              </p>

              <div className="form-grid">
                <div className="form-group">
                  <label className="form-label">Institution</label>
                  <select
                    className="form-select"
                    value={selectedInstId}
                    onChange={(e) => handleInstitutionChange(Number(e.target.value))}
                  >
                    {institutions.map((inst) => (
                      <option key={inst.id} value={inst.id}>
                        {inst.name} ({inst.code}) — {inst.institution_type}
                      </option>
                    ))}
                  </select>
                </div>

                <div className="form-group">
                  <label className="form-label">Target Degree Programme</label>
                  <select
                    className="form-select"
                    value={selectedProgId}
                    onChange={(e) => handleProgrammeChange(Number(e.target.value))}
                  >
                    {programmes
                      .filter((p) => (selectedInstId ? p.institution_id === selectedInstId : true))
                      .map((p) => (
                        <option key={p.id} value={p.id}>
                          {p.name} ({p.degree_awarded}) — Cut-off: {p.min_score}
                        </option>
                      ))}
                  </select>
                </div>

                <div className="form-group">
                  <label className="form-label">UTME Score (0 - 400)</label>
                  <input
                    type="number"
                    className="form-input font-mono"
                    value={utmeScore}
                    onChange={(e) => setUtmeScore(Number(e.target.value))}
                    min={0}
                    max={400}
                  />
                </div>

                <div className="form-group">
                  <label className="form-label">Examination Sittings</label>
                  <select
                    className="form-select"
                    value={sittingsCount}
                    onChange={(e) => setSittingsCount(Number(e.target.value))}
                  >
                    <option value={1}>1 Sitting (Single WAEC/NECO)</option>
                    <option value={2}>2 Sittings (Combined Certificates)</option>
                  </select>
                </div>
              </div>

              {/* UTME 4-Subject Combination Selection */}
              <div style={{ marginTop: "1.25rem", padding: "12px 16px", backgroundColor: "#fff", border: "1px solid var(--mist)" }}>
                <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "8px" }}>
                  <label className="form-label" style={{ marginBottom: 0 }}>
                    UTME 4-Subject Combination (JAMB Examination)
                  </label>
                  <span className="font-mono" style={{ fontSize: "11px", color: "var(--slate)" }}>
                    English Language is compulsory
                  </span>
                </div>
                <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: "10px" }}>
                  <div>
                    <span style={{ fontSize: "11px", color: "var(--steel)", display: "block", marginBottom: "4px" }}>
                      Subject 1 (Compulsory)
                    </span>
                    <input
                      type="text"
                      className="form-input"
                      value={utmeSubjects[0] || "English Language"}
                      disabled
                      style={{ backgroundColor: "var(--canvas)", cursor: "not-allowed" }}
                    />
                  </div>
                  {[1, 2, 3].map((subIdx) => (
                    <div key={subIdx}>
                      <span style={{ fontSize: "11px", color: "var(--steel)", display: "block", marginBottom: "4px" }}>
                        Subject {subIdx + 1}
                      </span>
                      <select
                        className="form-select"
                        value={utmeSubjects[subIdx] || COMMON_OLEVEL_SUBJECTS[subIdx]}
                        onChange={(e) => {
                          const updated = [...utmeSubjects];
                          updated[subIdx] = e.target.value;
                          setUtmeSubjects(updated);
                        }}
                      >
                        {COMMON_OLEVEL_SUBJECTS.filter((s) => s !== "English Language").map((s) => (
                          <option key={s} value={s}>
                            {s}
                          </option>
                        ))}
                      </select>
                    </div>
                  ))}
                </div>
              </div>

              {/* O-Level Grade Matrix */}
              <div style={{ marginTop: "1.5rem" }}>
                <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "8px" }}>
                  <label className="form-label">O-Level Subject & Grade Record (WAEC / NECO / NABTEB)</label>
                  <button
                    className="btn-ember-text"
                    onClick={() =>
                      setOlevelRows((prev) => [
                        ...prev,
                        { subject: "Economics", grade: "C4", sitting_number: 1 },
                      ])
                    }
                  >
                    + Add Subject
                  </button>
                </div>

                <table className="olevel-table">
                  <thead>
                    <tr>
                      <th>Subject</th>
                      <th>Grade Achieved</th>
                      <th>Sitting</th>
                      <th>Action</th>
                    </tr>
                  </thead>
                  <tbody>
                    {olevelRows.map((row, idx) => (
                      <tr key={idx}>
                        <td>
                          <select
                            className="form-select"
                            value={row.subject}
                            onChange={(e) => {
                              const updated = [...olevelRows];
                              updated[idx].subject = e.target.value;
                              setOlevelRows(updated);
                            }}
                          >
                            {COMMON_OLEVEL_SUBJECTS.map((s) => (
                              <option key={s} value={s}>
                                {s}
                              </option>
                            ))}
                          </select>
                        </td>
                        <td>
                          <select
                            className="form-select font-mono"
                            value={row.grade}
                            onChange={(e) => {
                              const updated = [...olevelRows];
                              updated[idx].grade = e.target.value;
                              setOlevelRows(updated);
                            }}
                          >
                            {GRADES.map((g) => (
                              <option key={g} value={g}>
                                {g} {["A1", "B2", "B3", "C4", "C5", "C6"].includes(g) ? "(Credit)" : "(Pass/Fail)"}
                              </option>
                            ))}
                          </select>
                        </td>
                        <td>
                          <select
                            className="form-select"
                            value={row.sitting_number}
                            onChange={(e) => {
                              const updated = [...olevelRows];
                              updated[idx].sitting_number = Number(e.target.value);
                              setOlevelRows(updated);
                            }}
                          >
                            <option value={1}>Sitting 1</option>
                            <option value={2}>Sitting 2</option>
                          </select>
                        </td>
                        <td>
                          <button
                            className="btn-ember-text"
                            onClick={() => {
                              if (olevelRows.length > 1) {
                                setOlevelRows(olevelRows.filter((_, i) => i !== idx));
                              }
                            }}
                          >
                            Remove
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              <div style={{ marginTop: "2rem" }}>
                <button
                  className="btn-primary"
                  onClick={handleEvaluate}
                  disabled={isEvaluating}
                  style={{ minWidth: "200px", justifyContent: "center" }}
                >
                  {isEvaluating ? "Evaluating Constraints..." : "Run Constraint Engine"}
                </button>
              </div>
            </div>

            {/* Evaluation Results Presentation */}
            {evalResult && (
              <div className="card-white" style={{ marginTop: "2rem" }}>
                <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", borderBottom: "1px solid var(--mist)", paddingBottom: "1.25rem" }}>
                  <div>
                    <span
                      className={`badge-status ${evalResult.verdict.toLowerCase()}`}
                      style={{ fontSize: "14px", padding: "4px 14px", marginBottom: "8px" }}
                    >
                      {evalResult.verdict}
                    </span>
                    <h3 style={{ fontSize: "1.75rem", marginTop: "6px" }}>
                      {evalResult.programme_name} ({evalResult.institution_code})
                    </h3>
                    <p style={{ color: "var(--steel)", fontSize: "14px" }}>
                      {evalResult.institution_name} — Admission Cycle: {evalResult.admission_cycle}
                    </p>
                  </div>
                  <div className="font-mono" style={{ textAlign: "right", fontSize: "12px", color: "var(--slate)" }}>
                    <div>Execution Latency</div>
                    <strong style={{ fontSize: "16px", color: "var(--graphite)" }}>
                      {evalResult.execution_time_ms} ms
                    </strong>
                  </div>
                </div>

                {/* Explanation Block */}
                <div className="card-ivory" style={{ marginTop: "1.5rem" }}>
                  <h4 style={{ fontSize: "1rem", marginBottom: "0.5rem" }}>Policy-Grounded Explanation</h4>
                  <div style={{ whiteSpace: "pre-wrap", fontSize: "14px", color: "var(--steel)", lineHeight: "1.6" }}>
                    {evalResult.summary_explanation}
                  </div>
                </div>

                {/* Evaluation Audit Trace */}
                <h4 style={{ fontSize: "1.1rem", marginTop: "2rem", marginBottom: "0.5rem" }}>
                  Deterministic Rule-Evaluation Trace
                </h4>
                <p style={{ fontSize: "13px", color: "var(--slate)", marginBottom: "1rem" }}>
                  Every mandatory constraint is linked to authoritative documents for auditable review.
                </p>

                <div style={{ overflowX: "auto" }}>
                  <table className="trace-table">
                    <thead>
                      <tr>
                        <th>Constraint</th>
                        <th>Required Threshold</th>
                        <th>Candidate Value</th>
                        <th>Result</th>
                        <th>Policy Citation</th>
                      </tr>
                    </thead>
                    <tbody>
                      {evalResult.traces.map((trace, i) => (
                        <tr key={i}>
                          <td>
                            <strong>{trace.rule_type}</strong>
                            <div style={{ fontSize: "12px", color: "var(--slate)" }}>{trace.description}</div>
                          </td>
                          <td className="font-mono">{typeof trace.required_value === "object" ? JSON.stringify(trace.required_value) : String(trace.required_value)}</td>
                          <td className="font-mono">{typeof trace.candidate_value === "object" ? JSON.stringify(trace.candidate_value) : String(trace.candidate_value ?? "Missing")}</td>
                          <td>
                            <span className={`badge-status ${trace.status.toLowerCase()}`}>
                              {trace.status}
                            </span>
                          </td>
                          <td style={{ fontSize: "12px" }}>
                            {trace.issuing_authority && (
                              <div style={{ marginBottom: "3px" }}>
                                <span className="stat-pill" style={{ padding: "1px 6px", fontSize: "10px", textTransform: "none", backgroundColor: "rgba(0,0,0,0.06)" }}>
                                  {trace.issuing_authority}
                                </span>
                              </div>
                            )}
                            <span style={{ color: "var(--brass)", fontWeight: 500 }}>
                              {trace.policy_citation} {trace.source_page ? `(p. ${trace.source_page})` : ""}
                            </span>
                            {trace.document_type && (
                              <div style={{ fontSize: "11px", color: "var(--slate)", marginTop: "2px" }}>
                                {trace.document_type}
                              </div>
                            )}
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>

                {/* Alternative Recommendations */}
                {evalResult.recommended_alternatives.length > 0 && (
                  <div style={{ marginTop: "2.5rem" }}>
                    <div className="hero-tag" style={{ marginBottom: "0.5rem" }}>
                      <span>★</span>
                      <span>FEASIBLE ALTERNATIVES</span>
                    </div>
                    <h3 style={{ fontSize: "1.35rem" }}>Eligible Course Recommendations</h3>
                    <p style={{ fontSize: "13px", color: "var(--steel)" }}>
                      Found programmes where candidate meets 100% of hard constraints, ranked by multi-criteria Soft Valued Constraints.
                    </p>

                    <div className="alts-grid">
                      {evalResult.recommended_alternatives.map((alt) => (
                        <div key={alt.programme_id} className="alt-card">
                          <div>
                            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                              <span className="alt-score-badge">
                                {alt.match_score}% MATCH
                              </span>
                              <span className="font-mono" style={{ fontSize: "11px", color: "var(--slate)" }}>
                                Cut-off: {alt.min_score}
                              </span>
                            </div>
                            <h4 style={{ fontSize: "1.1rem", marginTop: "10px" }}>
                              {alt.programme_name}
                            </h4>
                            <p style={{ fontSize: "13px", color: "var(--steel)" }}>
                              {alt.institution_name} ({alt.institution_type})
                            </p>
                            <p style={{ fontSize: "12px", color: "var(--slate)", marginTop: "8px", lineHeight: "1.4" }}>
                              {alt.rationale}
                            </p>
                          </div>
                          <div style={{ marginTop: "1rem", borderTop: "1px solid var(--mist)", paddingTop: "8px" }}>
                            <button
                              className="btn-ember-text"
                              onClick={() => handleInspectProgramme(alt.programme_id)}
                            >
                              View Policy Requirements →
                            </button>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
        )}

        {/* TAB 3: POLICY KNOWLEDGE BASE REPOSITORY */}
        {activeTab === "knowledge" && (
          <div>
            <div className="card-ash" style={{ marginBottom: "2rem" }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", flexWrap: "wrap", gap: "12px", marginBottom: "0.5rem" }}>
                <div>
                  <h2 style={{ fontSize: "1.5rem", marginBottom: "0.25rem" }}>
                    Ground-Truth Admission Policy Knowledge Base
                  </h2>
                  <p style={{ color: "var(--steel)", fontSize: "14px" }}>
                    Multi-source regulatory corpus spanning National Frameworks (JAMB), Senate Prospectuses, Screening Bulletins, Departmental Handbooks, and Examination Bodies (WAEC/NECO).
                  </p>
                </div>
                <div style={{ display: "flex", gap: "8px" }}>
                  <button
                    type="button"
                    onClick={() => setPolicyRepoSubTab("publications")}
                    style={{
                      padding: "8px 16px",
                      fontSize: "12px",
                      fontWeight: 600,
                      backgroundColor: policyRepoSubTab === "publications" ? "var(--charcoal)" : "var(--mist)",
                      color: policyRepoSubTab === "publications" ? "#fff" : "var(--charcoal)",
                      border: "none",
                      cursor: "pointer",
                    }}
                  >
                    Authoritative Publications ({policyDocuments.length})
                  </button>
                  <button
                    type="button"
                    onClick={() => setPolicyRepoSubTab("programmes")}
                    style={{
                      padding: "8px 16px",
                      fontSize: "12px",
                      fontWeight: 600,
                      backgroundColor: policyRepoSubTab === "programmes" ? "var(--charcoal)" : "var(--mist)",
                      color: policyRepoSubTab === "programmes" ? "#fff" : "var(--charcoal)",
                      border: "none",
                      cursor: "pointer",
                    }}
                  >
                    Programme Policy Matrix ({filteredProgrammes.length})
                  </button>
                </div>
              </div>

              {/* SUB-VIEW 1: AUTHORITATIVE POLICY PUBLICATIONS */}
              {policyRepoSubTab === "publications" && (
                <div style={{ marginTop: "1.5rem" }}>
                  <div style={{ display: "flex", gap: "8px", flexWrap: "wrap", marginBottom: "1rem" }}>
                    {[
                      { key: "ALL", label: `All Publications (${policyDocuments.length})` },
                      { key: "JAMB Brochure & Guidelines", label: "JAMB National Brochure" },
                      { key: "University Prospectus", label: "University Prospectuses" },
                      { key: "Institutional Screening Notice", label: "Post-UTME Screening Notices" },
                      { key: "Departmental Admission Requirements", label: "Departmental Handbooks" },
                      { key: "Official O-Level Examination Guidance", label: "WAEC / NECO Guidance" },
                    ].map((cat) => (
                      <button
                        key={cat.key}
                        type="button"
                        onClick={() => setDocCategoryFilter(cat.key)}
                        style={{
                          padding: "6px 12px",
                          fontSize: "12px",
                          fontWeight: docCategoryFilter === cat.key ? 600 : 400,
                          backgroundColor: docCategoryFilter === cat.key ? "var(--charcoal)" : "#fff",
                          color: docCategoryFilter === cat.key ? "#fff" : "var(--charcoal)",
                          border: "1px solid var(--mist)",
                          cursor: "pointer",
                        }}
                      >
                        {cat.label}
                      </button>
                    ))}
                  </div>

                  <div style={{ marginBottom: "1.5rem" }}>
                    <input
                      type="text"
                      className="form-input"
                      placeholder="Search publications by title or issuing authority (e.g. JAMB, UI Senate, UNILAG Admissions, WAEC)..."
                      value={docSearchTerm}
                      onChange={(e) => setDocSearchTerm(e.target.value)}
                    />
                  </div>

                  <div className="alts-grid">
                    {policyDocuments
                      .filter((d) => (docCategoryFilter === "ALL" || d.document_type === docCategoryFilter) && (!docSearchTerm || d.title.toLowerCase().includes(docSearchTerm.toLowerCase()) || d.issuing_authority.toLowerCase().includes(docSearchTerm.toLowerCase())))
                      .map((doc) => (
                        <div key={doc.id} className="alt-card" style={{ display: "flex", flexDirection: "column", justifyContent: "space-between" }}>
                          <div>
                            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", gap: "8px", marginBottom: "8px" }}>
                              <span
                                className="stat-pill"
                                style={{
                                  fontSize: "10px",
                                  padding: "2px 8px",
                                  textTransform: "none",
                                  backgroundColor:
                                    doc.document_type === "JAMB Brochure & Guidelines"
                                      ? "rgba(30, 64, 175, 0.08)"
                                      : doc.document_type === "University Prospectus"
                                      ? "rgba(109, 40, 217, 0.08)"
                                      : doc.document_type === "Institutional Screening Notice"
                                      ? "rgba(180, 83, 9, 0.08)"
                                      : doc.document_type === "Departmental Admission Requirements"
                                      ? "rgba(4, 120, 87, 0.08)"
                                      : "rgba(55, 65, 81, 0.08)",
                                }}
                              >
                                {doc.document_type}
                              </span>
                              <span className="font-mono" style={{ fontSize: "11px", color: "var(--slate)" }}>
                                Year: {doc.publication_year}
                              </span>
                            </div>

                            <h4 style={{ fontSize: "1.05rem", lineHeight: 1.4, marginTop: "4px", marginBottom: "6px" }}>
                              {doc.title}
                            </h4>

                            <div style={{ fontSize: "12px", color: "var(--steel)", marginBottom: "8px" }}>
                              <strong>Issuing Authority:</strong> {doc.issuing_authority}
                            </div>
                          </div>

                          <div style={{ marginTop: "12px", paddingTop: "8px", borderTop: "1px solid var(--mist)", display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                            <span className="stat-pill" style={{ padding: "1px 8px", fontSize: "11px" }}>
                              {doc.rule_count} {doc.rule_count === 1 ? "rule" : "rules"} bound
                            </span>
                            {doc.source_url && (
                              <a
                                href={doc.source_url}
                                target="_blank"
                                rel="noopener noreferrer"
                                style={{ fontSize: "11px", color: "var(--charcoal)", textDecoration: "underline" }}
                              >
                                Official Reference ↗
                              </a>
                            )}
                          </div>
                        </div>
                      ))}
                  </div>
                </div>
              )}

              {/* SUB-VIEW 2: PROGRAMME POLICY RULES MATRIX */}
              {policyRepoSubTab === "programmes" && (
                <div style={{ marginTop: "1.5rem" }}>
                  <div style={{ display: "flex", gap: "12px", flexWrap: "wrap", marginBottom: "1.5rem" }}>
                    <input
                      type="text"
                      className="form-input"
                      style={{ flex: 1, minWidth: "260px" }}
                      placeholder="Filter by programme, university, or faculty..."
                      value={searchTerm}
                      onChange={(e) => setSearchTerm(e.target.value)}
                    />
                  </div>

                  <div className="alts-grid">
                    {filteredProgrammes.map((p) => (
                      <div key={p.id} className="alt-card">
                        <div>
                          <div style={{ display: "flex", justifyContent: "space-between" }}>
                            <span className="font-mono" style={{ fontSize: "11px", color: "var(--slate)" }}>
                              {p.institution_code} • {p.degree_awarded}
                            </span>
                            <span className="stat-pill" style={{ padding: "1px 8px", fontSize: "11px" }}>
                              Cut-off: {p.min_score}
                            </span>
                          </div>
                          <h4 style={{ fontSize: "1.15rem", marginTop: "8px" }}>{p.name}</h4>
                          <p style={{ fontSize: "13px", color: "var(--steel)" }}>
                            {p.institution_name} ({p.faculty_name})
                          </p>
                        </div>

                        <div style={{ marginTop: "1rem", paddingTop: "8px", borderTop: "1px solid var(--mist)" }}>
                          <button
                            className="btn-primary"
                            style={{ width: "100%", justifyContent: "center", fontSize: "12px", padding: "8px" }}
                            onClick={() => handleInspectProgramme(p.id)}
                          >
                            Inspect Policy Rules
                          </button>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>

            {/* Selected Programme Rule Detail Drawer */}
            {selectedProgDetail && policyRepoSubTab === "programmes" && (
              <div className="card-white" style={{ marginTop: "2rem" }}>
                <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", borderBottom: "1px solid var(--mist)", paddingBottom: "1rem" }}>
                  <div>
                    <h3 style={{ fontSize: "1.6rem" }}>
                      {selectedProgDetail.name} ({selectedProgDetail.institution_code})
                    </h3>
                    <p style={{ color: "var(--steel)", fontSize: "14px" }}>
                      {selectedProgDetail.institution_name} • Faculty of {selectedProgDetail.faculty_name}
                    </p>
                  </div>
                  <span className="stat-pill">
                    Cycle: {selectedProgDetail.admission_cycle}
                  </span>
                </div>

                <div style={{ marginTop: "1.5rem" }}>
                  <h4 style={{ fontSize: "1.1rem", marginBottom: "0.75rem" }}>Active Admission Rules</h4>
                  <div style={{ overflowX: "auto" }}>
                    <table className="trace-table">
                      <thead>
                        <tr>
                          <th>Rule Code</th>
                          <th>Type</th>
                          <th>Specification</th>
                          <th>Condition Parameters</th>
                          <th>Authoritative Citation & Issuing Body</th>
                        </tr>
                      </thead>
                      <tbody>
                        {selectedProgDetail.rules.map((rule) => (
                          <tr key={rule.id}>
                            <td className="font-mono">{rule.rule_code}</td>
                            <td>
                              <span className="stat-pill" style={{ fontSize: "11px" }}>
                                {rule.rule_type}
                              </span>
                            </td>
                            <td style={{ fontSize: "13px" }}>{rule.description}</td>
                            <td className="font-mono" style={{ fontSize: "12px" }}>
                              {rule.conditions.map((c, ci) => (
                                <div key={ci}>{JSON.stringify(c.target_value)}</div>
                              ))}
                            </td>
                            <td style={{ fontSize: "12px" }}>
                              {rule.issuing_authority && (
                                <div style={{ marginBottom: "3px" }}>
                                  <span className="stat-pill" style={{ padding: "1px 6px", fontSize: "10px", textTransform: "none", backgroundColor: "rgba(0,0,0,0.06)" }}>
                                    {rule.issuing_authority}
                                  </span>
                                </div>
                              )}
                              <span style={{ color: "var(--brass)", fontWeight: 500 }}>
                                {rule.source_citation} {rule.source_page ? `(p. ${rule.source_page})` : ""}
                              </span>
                              {rule.document_type && (
                                <div style={{ fontSize: "11px", color: "var(--slate)", marginTop: "2px" }}>
                                  {rule.document_type}
                                </div>
                              )}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>
              </div>
            )}
          </div>
        )}

        {/* TAB 4: NLP POLICY EXTRACTOR & HUMAN-IN-THE-LOOP WORKBENCH */}
        {activeTab === "nlp" && (
          <div className="hitl-workbench">
            {/* Feedback Alert */}
            {nlpFeedback && (
              <div
                style={{
                  padding: "12px 16px",
                  borderRadius: "0px",
                  fontSize: "13px",
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "center",
                  backgroundColor:
                    nlpFeedback.type === "success" ? "var(--status-eligible-bg)" : "var(--status-ineligible-bg)",
                  color:
                    nlpFeedback.type === "success" ? "var(--status-eligible)" : "var(--status-ineligible)",
                  border:
                    nlpFeedback.type === "success"
                      ? "1px solid rgba(15, 138, 95, 0.2)"
                      : "1px solid rgba(217, 56, 41, 0.2)",
                }}
              >
                <span>{nlpFeedback.message}</span>
                <button
                  onClick={() => setNlpFeedback(null)}
                  style={{ background: "none", border: "none", cursor: "pointer", fontWeight: "bold" }}
                >
                  ✕
                </button>
              </div>
            )}

            {/* Ingestion & Extraction Console */}
            <div className="hitl-console">
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "8px" }}>
                <h3 style={{ fontSize: "1.3rem" }}>Multi-Source Policy Ingestion & Extraction</h3>
                <span className="stat-pill">Zero-Hallucination Pipeline</span>
              </div>
              <p style={{ color: "var(--steel)", fontSize: "14px", marginBottom: "12px" }}>
                Select an authoritative publication excerpt below (JAMB brochure, University Prospectus, Post-UTME screening notices, Departmental Handbooks, or WAEC guidance) to run the neuro-symbolic extraction pipeline.
              </p>

              {/* Sample Preset Chips Covering All 5 Document Categories */}
              <div className="hitl-sample-chips" style={{ display: "flex", flexWrap: "wrap", gap: "8px" }}>
                <span style={{ fontSize: "12px", color: "var(--slate)", alignSelf: "center", width: "100%", marginBottom: "4px" }}>
                  Authoritative Publication Presets (5 Categories):
                </span>
                <button
                  type="button"
                  className="hitl-sample-chip"
                  onClick={() => {
                    setNlpInputText(
                      "UTME Subjects: English Language, Mathematics, Physics and Chemistry. Minimum national benchmark score of 200 required for Computer Science."
                    );
                    setNlpCitation("JAMB Unified Tertiary Matriculation Examination Brochure 2025/2026, Section Science, p. 312");
                    setNlpPage(312);
                  }}
                >
                  [JAMB Brochure] UNILAG CS UTME Subjects
                </button>
                <button
                  type="button"
                  className="hitl-sample-chip"
                  onClick={() => {
                    setNlpInputText(
                      "Candidates must obtain at least five O-Level credit passes in English Language, Mathematics, Physics, Chemistry and Biology at not more than two sittings."
                    );
                    setNlpCitation("Obafemi Awolowo University Undergraduate Academic Calendar & Faculty Prospectus 2025, p. 88");
                    setNlpPage(88);
                  }}
                >
                  [University Prospectus] OAU Faculty Regulations
                </button>
                <button
                  type="button"
                  className="hitl-sample-chip"
                  onClick={() => {
                    setNlpInputText(
                      "Candidates seeking admission into MBBS Medicine & Surgery must possess five O-Level credit passes at ONE SITTING ONLY in English Language, Mathematics, Physics, Chemistry and Biology. Minimum UTME aggregate score of 250."
                    );
                    setNlpCitation("University of Ibadan Post-UTME Screening Regulations & College of Medicine Criteria 2025/2026, Section 2.1");
                    setNlpPage(24);
                  }}
                >
                  [Screening Notice] UI Medicine (1-Sitting Strict)
                </button>
                <button
                  type="button"
                  className="hitl-sample-chip"
                  onClick={() => {
                    setNlpInputText(
                      "Departmental Entry Requirement: Five credit passes in O-Level including English Language, Mathematics, Further Mathematics, Physics and Chemistry."
                    );
                    setNlpCitation("UNILAG Department of Computer Science Undergraduate Admission Guide 2025/2026, Entry Prerequisite Schedule");
                    setNlpPage(12);
                  }}
                >
                  [Departmental Handbook] UNILAG CS Prerequisite
                </button>
                <button
                  type="button"
                  className="hitl-sample-chip"
                  onClick={() => {
                    setNlpInputText(
                      "Combined results from WAEC and NECO may be presented subject to a maximum of two examination sittings, with mandatory verification of English Language and Mathematics credits."
                    );
                    setNlpCitation("West African Examinations Council (WAEC) Regulations and Syllabi for WASSCE 2025, Section 4");
                    setNlpPage(15);
                  }}
                >
                  [O-Level Exam Guidance] WAEC/NECO Joint Sitting Policy
                </button>
              </div>

              {/* Textarea */}
              <textarea
                className="hitl-input-textarea"
                placeholder="Enter or paste brochure text here (e.g. 'UTME Subjects: English, Maths, Physics, Chem. 5 credits at one sitting...')..."
                value={nlpInputText}
                onChange={(e) => setNlpInputText(e.target.value)}
              />

              {/* Parameter Row */}
              <div style={{ display: "grid", gridTemplateColumns: "1.5fr 1.5fr 1fr", gap: "12px", marginTop: "12px" }}>
                <div>
                  <label style={{ fontSize: "12px", color: "var(--steel)", display: "block", marginBottom: "4px" }}>
                    Target Programme
                  </label>
                  <select
                    className="select-field"
                    value={nlpProgrammeId}
                    onChange={(e) => setNlpProgrammeId(e.target.value ? Number(e.target.value) : "")}
                  >
                    <option value="">-- General / Optional Programme --</option>
                    {programmes.map((p) => (
                      <option key={p.id} value={p.id}>
                        {p.institution_code} - {p.name}
                      </option>
                    ))}
                  </select>
                </div>
                <div>
                  <label style={{ fontSize: "12px", color: "var(--steel)", display: "block", marginBottom: "4px" }}>
                    Authoritative Citation
                  </label>
                  <input
                    type="text"
                    className="chat-input-field"
                    value={nlpCitation}
                    onChange={(e) => setNlpCitation(e.target.value)}
                  />
                </div>
                <div>
                  <label style={{ fontSize: "12px", color: "var(--steel)", display: "block", marginBottom: "4px" }}>
                    Source Page
                  </label>
                  <input
                    type="number"
                    className="chat-input-field"
                    value={nlpPage}
                    onChange={(e) => setNlpPage(e.target.value ? Number(e.target.value) : "")}
                  />
                </div>
              </div>

              {/* Submit Extraction Button */}
              <div style={{ marginTop: "16px", display: "flex", justifyContent: "flex-end" }}>
                <button
                  type="button"
                  className="btn-primary"
                  onClick={handleExtractRules}
                  disabled={isExtracting}
                >
                  {isExtracting ? "Running NLP Extraction Pipeline..." : "Extract Formal Constraint Rules"}
                </button>
              </div>
            </div>

            {/* Human-in-the-Loop Review Workbench */}
            <div>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "1rem" }}>
                <div>
                  <h3 style={{ fontSize: "1.4rem" }}>Human-in-the-Loop Verification Queue</h3>
                  <p style={{ color: "var(--steel)", fontSize: "13px" }}>
                    Admissions Officers verify and approve extracted constraint candidates before they become active.
                  </p>
                </div>

                {/* Filter Tabs */}
                <div className="nav-pill-container">
                  {(["ALL", "PENDING_REVIEW", "APPROVED", "REJECTED"] as const).map((st) => (
                    <button
                      key={st}
                      className={`nav-pill-item ${nlpFilterStatus === st ? "active" : ""}`}
                      onClick={() => setNlpFilterStatus(st)}
                    >
                      {st.replace("_", " ")}
                    </button>
                  ))}
                </div>
              </div>

              {/* Queue Items */}
              <div className="hitl-queue-grid">
                {pendingRules
                  .filter((r) => (nlpFilterStatus === "ALL" ? true : r.status === nlpFilterStatus))
                  .map((rule) => (
                    <div key={rule.id} className={`hitl-rule-card status-${rule.status}`}>
                      <div className="hitl-card-header">
                        <div>
                          <div style={{ display: "flex", alignItems: "center", gap: "8px", marginBottom: "4px" }}>
                            <span className="stat-pill font-mono" style={{ fontSize: "11px" }}>
                              {rule.extracted_rule_type}
                            </span>
                            <span
                              className="alt-score-badge"
                              style={{
                                backgroundColor:
                                  rule.confidence_score >= 0.9 ? "var(--status-eligible-bg)" : "var(--status-indeterminate-bg)",
                                color:
                                  rule.confidence_score >= 0.9 ? "var(--status-eligible)" : "var(--status-indeterminate)",
                              }}
                            >
                              {(rule.confidence_score * 100).toFixed(0)}% Confidence
                            </span>
                            <span className="font-mono" style={{ fontSize: "12px", color: "var(--slate)" }}>
                              #{rule.extracted_rule_code}
                            </span>
                          </div>
                          <div style={{ fontWeight: 600, fontSize: "15px" }}>{rule.description}</div>
                          <div style={{ fontSize: "12px", color: "var(--steel)", marginTop: "2px" }}>
                            {rule.programme_name ? `${rule.institution_name} • ${rule.programme_name}` : "General University Rule"}
                          </div>
                        </div>

                        {/* Status Badge */}
                        <span
                          className={`badge-status ${
                            rule.status === "APPROVED"
                              ? "satisfied"
                              : rule.status === "REJECTED"
                              ? "violated"
                              : "indeterminate"
                          }`}
                        >
                          {rule.status}
                        </span>
                      </div>

                      {/* Side-by-Side Content */}
                      <div className="hitl-card-body">
                        <div>
                          <div style={{ fontSize: "12px", fontWeight: 600, color: "var(--slate)", marginBottom: "6px" }}>
                            ORIGINAL REGULATORY EXCERPT:
                          </div>
                          <div className="hitl-source-box">
                            &ldquo;{rule.raw_text_snippet}&rdquo;
                            <div style={{ marginTop: "8px", fontSize: "11px", color: "var(--brass)" }}>
                              Citation: {rule.source_citation} {rule.source_page ? `(p. ${rule.source_page})` : ""}
                            </div>
                          </div>
                        </div>

                        <div>
                          <div style={{ fontSize: "12px", fontWeight: 600, color: "var(--slate)", marginBottom: "6px" }}>
                            SYNTHESIZED CONSTRAINT SCHEMA:
                          </div>
                          <pre className="hitl-logic-box">
                            {JSON.stringify(rule.extracted_conditions, null, 2)}
                          </pre>
                        </div>
                      </div>

                      {/* Reviewer Actions / Notes */}
                      <div className="hitl-actions-bar">
                        {rule.status === "PENDING_REVIEW" && (
                          <>
                            <button
                              type="button"
                              className="btn-reject"
                              onClick={() => handleRejectRule(rule.id)}
                              disabled={nlpActionLoading === rule.id}
                            >
                              Reject Rule
                            </button>
                            <button
                              type="button"
                              className="btn-approve"
                              onClick={() => handleApproveRule(rule.id)}
                              disabled={nlpActionLoading === rule.id}
                            >
                              {nlpActionLoading === rule.id ? "Committing..." : "Approve & Commit to Engine"}
                            </button>
                          </>
                        )}

                        {rule.status === "APPROVED" && (
                          <div style={{ fontSize: "12px", color: "var(--status-eligible)" }}>
                            ✓ Active in Symbolic Engine (Rule ID #{rule.approved_rule_id})
                            {rule.reviewer_notes && ` — Note: ${rule.reviewer_notes}`}
                          </div>
                        )}

                        {rule.status === "REJECTED" && (
                          <div style={{ fontSize: "12px", color: "var(--status-ineligible)" }}>
                            ✗ Rejected by Auditor: {rule.reviewer_notes || "Unspecified"}
                          </div>
                        )}
                      </div>
                    </div>
                  ))}

                {pendingRules.length === 0 && (
                  <div style={{ padding: "2rem", textAlign: "center", color: "var(--slate)" }}>
                    No pending rules in queue. Paste a brochure excerpt above to extract constraint candidates.
                  </div>
                )}
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}
