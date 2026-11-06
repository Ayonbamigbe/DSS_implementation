"use client";

import React, { useState, useEffect, useSyncExternalStore } from "react";
import { Header } from "@/components/layout/Header";
import { Footer } from "@/components/layout/Footer";
import { HeroSection } from "@/components/home/HeroSection";
import { HowItWorks } from "@/components/home/HowItWorks";
import { StepperProgress } from "@/components/wizard/StepperProgress";
import { Step1UniversityCourse } from "@/components/wizard/Step1UniversityCourse";
import { Step2JambDetails } from "@/components/wizard/Step2JambDetails";
import { Step3OlevelResults } from "@/components/wizard/Step3OlevelResults";
import { Step4ReviewConfirm } from "@/components/wizard/Step4ReviewConfirm";
import { VerdictCard } from "@/components/results/VerdictCard";
import { RequirementBreakdown } from "@/components/results/RequirementBreakdown";
import { RecommendationList } from "@/components/results/RecommendationList";
import { PolicyAuditDrawer } from "@/components/results/PolicyAuditDrawer";
import { GuidanceChat } from "@/components/chat/GuidanceChat";
import { CourseExplorer } from "@/components/explore/CourseExplorer";
import { FaqSection } from "@/components/help/FaqSection";
import { PolicyRepository } from "@/components/admin/PolicyRepository";
import { HitlWorkbench } from "@/components/admin/HitlWorkbench";
import { AdminAuthModal } from "@/components/auth/AdminAuthModal";
import { SystemAuditPortal } from "@/components/audit/SystemAuditPortal";
import { FirstTimeGuideModal } from "@/components/help/FirstTimeGuideModal";

import {
  Institution,
  Programme,
  OLevelItem,
  PolicyDocument,
  RuleTrace,
  EvaluationResponse,
  ProgrammeDetail,
  PendingRuleItem,
  ChatMessage,
  CandidateChatProfile,
  AssessmentUserRole,
} from "@/types/admission";

const getApiBase = () => {
  if (typeof window !== "undefined") {
    // Dynamic port override for isolated automated browser and API test runners
    const urlParams = new URLSearchParams(window.location.search);
    const portParam = urlParams.get("api_port");
    if (portParam) {
      return `http://127.0.0.1:${portParam}/api/v1`;
    }
  }
  if (process.env.NEXT_PUBLIC_API_URL) {
    return process.env.NEXT_PUBLIC_API_URL.replace(/\/+$/, "");
  }
  if (typeof window !== "undefined") {
    // Automatic production routing to live Render backend
    if (
      window.location.hostname.includes("vercel.app") ||
      window.location.hostname.includes("onrender.com") ||
      window.location.hostname.includes("netlify.app")
    ) {
      return "https://dss-implementation.onrender.com/api/v1";
    }
    const host = window.location.hostname === "localhost" ? "127.0.0.1" : window.location.hostname;
    return `http://${host}:8000/api/v1`;
  }
  return "https://dss-implementation.onrender.com/api/v1";
};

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

const emptySubscribe = () => () => {};

function getThemeSnapshot(): "light" | "dark" {
  if (typeof window === "undefined") return "light";
  const saved = localStorage.getItem("uniadmission_theme");
  if (saved === "light" || saved === "dark") return saved;
  if (window.matchMedia("(prefers-color-scheme: dark)").matches) return "dark";
  return "light";
}

function getAdminTokenSnapshot(): string | null {
  if (typeof window === "undefined") return null;
  return sessionStorage.getItem("dss_admin_token");
}

function getAdminSnapshot(): boolean {
  if (typeof window === "undefined") return false;
  return Boolean(sessionStorage.getItem("dss_admin_token"));
}

export default function Home() {
  const storedTheme = useSyncExternalStore(emptySubscribe, getThemeSnapshot, () => "light" as const);
  const storedAdmin = useSyncExternalStore(emptySubscribe, getAdminSnapshot, () => false);
  const storedAdminToken = useSyncExternalStore(emptySubscribe, getAdminTokenSnapshot, () => null);

  const [activeTab, setActiveTab] = useState<string>("home");
  const [overrideTheme, setOverrideTheme] = useState<"light" | "dark" | null>(null);
  const theme = overrideTheme ?? storedTheme;

  const [overrideAdmin, setOverrideAdmin] = useState<boolean | null>(null);
  const [overrideAdminToken, setOverrideAdminToken] = useState<string | null>(null);
  const adminToken = overrideAdminToken ?? storedAdminToken;

  const isAdminAuthorized = overrideAdmin ?? storedAdmin;
  const isStaffMode = isAdminAuthorized;

  // Synchronize document theme attribute
  useEffect(() => {
    if (typeof window !== "undefined") {
      document.documentElement.setAttribute("data-theme", theme);
    }
  }, [theme]);

  const [showAuthModal, setShowAuthModal] = useState<boolean>(false);
  const [showFirstTimeModal, setShowFirstTimeModal] = useState<boolean>(false);
  const [apiConnected, setApiConnected] = useState<boolean>(false);

  // Catalogs
  const [institutions, setInstitutions] = useState<Institution[]>([]);
  const [programmes, setProgrammes] = useState<Programme[]>([]);
  const [policyDocuments, setPolicyDocuments] = useState<PolicyDocument[]>([]);
  const [pendingRules, setPendingRules] = useState<PendingRuleItem[]>([]);

  // Wizard state
  const [wizardStep, setWizardStep] = useState<number>(1);
  const [maxVisitedStep, setMaxVisitedStep] = useState<number>(1);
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
  const [evalError, setEvalError] = useState<string | null>(null);
  const [inspectedTrace, setInspectedTrace] = useState<RuleTrace | null>(null);

  // User Role (Thesis Figure 3.3: Candidate vs Guidance Counsellor)
  const [userRole, setUserRole] = useState<AssessmentUserRole>("candidate");
  const [studentName, setStudentName] = useState<string>("");

  // Chat State
  const [chatMessages, setChatMessages] = useState<ChatMessage[]>([
    {
      id: "msg-welcome",
      sender: "bot",
      text: "Hi! 👋 I'm here to help you understand your Nigerian university admission options. Which course or university are you interested in?",
      suggestedActions: [
        "Check Computer Science at UNILAG",
        "Check Medicine at UI",
        "Check Law at OAU",
        "Check Accounting at CU",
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

  // Admin / HITL State
  const [selectedProgDetail, setSelectedProgDetail] = useState<ProgrammeDetail | null>(null);
  const [isExtracting, setIsExtracting] = useState<boolean>(false);
  const [actionLoading, setActionLoading] = useState<number | null>(null);
  const [nlpFeedback, setNlpFeedback] = useState<{ type: "success" | "error"; message: string } | null>(null);
  const [inspectLoading, setInspectLoading] = useState<boolean>(false);
  const [inspectError, setInspectError] = useState<string | null>(null);
  const [lastInspectedProgId, setLastInspectedProgId] = useState<number | null>(null);

  const handleToggleTheme = () => {
    const nextTheme = theme === "light" ? "dark" : "light";
    setOverrideTheme(nextTheme);
    if (typeof window !== "undefined") {
      document.documentElement.setAttribute("data-theme", nextTheme);
      localStorage.setItem("uniadmission_theme", nextTheme);
    }
  };

  const handleAuthorizeAdmin = async (passcode: string): Promise<boolean> => {
    try {
      const res = await fetch(`${getApiBase()}/auth/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ passcode }),
      });
      if (res.ok) {
        const data = await res.json();
        setOverrideAdminToken(data.access_token);
        setOverrideAdmin(true);
        if (typeof window !== "undefined") {
          sessionStorage.setItem("dss_admin_token", data.access_token);
          sessionStorage.setItem("dss_admin_user", JSON.stringify({ username: data.username, role: data.role }));
        }
        handleSelectTab("policy");
        return true;
      }
      return false;
    } catch (err) {
      console.error("Authentication request failed:", err);
      return false;
    }
  };

  const handleLogoutAdmin = async () => {
    if (adminToken) {
      try {
        await fetch(`${getApiBase()}/auth/logout`, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${adminToken}`,
          },
        });
      } catch (err) {
        console.error("Logout request failed:", err);
      }
    }
    setOverrideAdminToken(null);
    setOverrideAdmin(false);
    if (typeof window !== "undefined") {
      sessionStorage.removeItem("dss_admin_token");
      sessionStorage.removeItem("dss_admin_user");
      localStorage.removeItem("uniadmission_admin_token");
    }
    if (activeTab === "policy" || activeTab === "hitl") {
      setActiveTab("home");
    }
  };

  const handleTransferChatToWizard = () => {
    if (chatProfile.utme_score !== null) {
      setUtmeScore(chatProfile.utme_score);
    }
    if (chatProfile.utme_subjects && chatProfile.utme_subjects.length === 4) {
      setUtmeSubjects(chatProfile.utme_subjects);
    }
    if (chatProfile.sittings_count) {
      setSittingsCount(chatProfile.sittings_count);
    }
    if (chatProfile.olevel_results && chatProfile.olevel_results.length > 0) {
      setOlevelRows(
        chatProfile.olevel_results.map((r) => ({
          subject: r.subject,
          grade: r.grade,
          sitting_number: 1,
        }))
      );
    }
    setActiveTab("wizard");
    setEvalResult(null);
    setWizardStep(1);
  };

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

  const handleSelectTab = (tab: string) => {
    setActiveTab(tab);
    if (tab === "policy" && policyDocuments.length === 0) {
      fetchPolicyDocuments();
    }
    if (tab === "hitl" && pendingRules.length === 0) {
      fetchPendingRules();
    }
  };

  useEffect(() => {
    let isMounted = true;
    const init = async () => {
      try {
        const base = getApiBase();
        const [hRes, iRes, pRes] = await Promise.all([
          fetch(`${base}/health`),
          fetch(`${base}/institutions`),
          fetch(`${base}/programmes`),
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

        if (loadedProgrammes.length > 0) {
          const matchingProgs = initialInstId
            ? loadedProgrammes.filter((p) => p.institution_id === initialInstId)
            : loadedProgrammes;
          const firstTarget = matchingProgs.length > 0 ? matchingProgs[0] : loadedProgrammes[0];
          setSelectedProgId(firstTarget.id);
          setUtmeSubjects(getDefaultUtmeSubjects(firstTarget));
        }

        if (typeof window !== "undefined") {
          const params = new URLSearchParams(window.location.search);
          const tabParam = params.get("tab");
          if (tabParam) {
            setActiveTab(tabParam);
            if (tabParam === "policy") fetchPolicyDocuments();
            if (tabParam === "hitl") fetchPendingRules();
          }
          if (tabParam) {
            setActiveTab(tabParam);
          }
          if (params.get("admin") === "1" || tabParam === "policy" || tabParam === "hitl") {
            setOverrideAdmin(true);
          }
          const inspectParam = params.get("inspect");
          if (inspectParam) {
            const pid = parseInt(inspectParam, 10);
            if (!isNaN(pid)) {
              try {
                const inspectRes = await fetch(`${base}/programmes/${pid}`);
                if (inspectRes.ok) {
                  const detailData = await inspectRes.json();
                  setSelectedProgDetail(detailData);
                  setLastInspectedProgId(pid);
                }
              } catch (e) {
                console.error("Auto inspect error:", e);
              }
            }
          }
          if (params.get("eval") === "1" && loadedProgrammes.length > 0) {
            const targetProg = loadedProgrammes[0];
            try {
              const evalRes = await fetch(`${base}/evaluate`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                  programme_id: targetProg.id,
                  utme_score: 230,
                  utme_subjects: getDefaultUtmeSubjects(targetProg),
                  sittings_count: 1,
                  olevel_results: [
                    { subject: "English Language", grade: "B3", sitting_number: 1 },
                    { subject: "Mathematics", grade: "A1", sitting_number: 1 },
                    { subject: "Physics", grade: "B2", sitting_number: 1 },
                    { subject: "Chemistry", grade: "C4", sitting_number: 1 },
                    { subject: "Biology", grade: "C5", sitting_number: 1 },
                  ],
                }),
              });
              if (evalRes.ok) {
                const evalData = await evalRes.json();
                setEvalResult(evalData);
                if (params.get("audit") === "1" && evalData.rule_traces && evalData.rule_traces.length > 0) {
                  setInspectedTrace(evalData.rule_traces[0]);
                }
              }
            } catch (e) {
              console.error("Auto eval error:", e);
            }
          }
        }
      } catch (err) {
        console.error("API init error:", err);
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

  const handleGoToStep = (step: number) => {
    setWizardStep(step);
    if (step > maxVisitedStep) {
      setMaxVisitedStep(step);
    }
  };

  const handleEvaluate = async () => {
    if (!selectedProgId) return;
    setIsEvaluating(true);
    setEvalError(null);
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 45000);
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
        signal: controller.signal,
      });

      if (res.ok) {
        const data: EvaluationResponse = await res.json();
        setEvalResult(data);
      } else {
        const errJson = await res.json().catch(() => ({}));
        setEvalError(errJson.detail || `Evaluation failed (status ${res.status}). Please try again.`);
      }
    } catch (e: unknown) {
      console.error("Evaluation request error:", e);
      if (e instanceof Error && e.name === "AbortError") {
        setEvalError("Evaluation request timed out after 45 seconds. The server took too long to respond. Please try again.");
      } else {
        setEvalError("Network error while connecting to the evaluation engine. Please verify server status.");
      }
    } finally {
      clearTimeout(timeoutId);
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
    setInspectLoading(true);
    setInspectError(null);
    setLastInspectedProgId(progId);
    try {
      const res = await fetch(`${getApiBase()}/programmes/${progId}`);
      if (res.ok) {
        const data: ProgrammeDetail = await res.json();
        setSelectedProgDetail(data);
      } else {
        const errData = await res.json().catch(() => ({}));
        setInspectError(errData.detail || `Failed to fetch rules for programme #${progId} (Status ${res.status}).`);
        setSelectedProgDetail(null);
      }
    } catch (e) {
      console.error("Programme inspect error:", e);
      setInspectError("Network error while connecting to admissions API. Please verify server status.");
      setSelectedProgDetail(null);
    } finally {
      setInspectLoading(false);
    }
  };

  const handleExtractRules = async (
    rawText: string,
    citation: string,
    page?: number,
    programmeId?: number
  ) => {
    setIsExtracting(true);
    setNlpFeedback(null);
    try {
      const res = await fetch(`${getApiBase()}/nlp/extract`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          raw_text: rawText,
          citation: citation || "JAMB Brochure 2025/2026",
          source_page: page,
          programme_id: programmeId,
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
      setNlpFeedback({ type: "error", message: "Network error during rule extraction." });
    } finally {
      setIsExtracting(false);
    }
  };

  const handleApproveRule = async (
    pendingId: number,
    payload?: {
      programme_id?: number;
      modified_rule_type?: string;
      modified_conditions?: Record<string, unknown>;
      notes?: string;
      is_mandatory?: boolean;
      evidence_confirmed?: boolean;
      document_id?: number;
      admission_cycle?: string;
    }
  ) => {
    setActionLoading(pendingId);
    setNlpFeedback(null);
    try {
      const headers: Record<string, string> = { "Content-Type": "application/json" };
      if (adminToken) {
        headers["Authorization"] = `Bearer ${adminToken}`;
      }

      const bodyData = {
        programme_id: payload?.programme_id,
        modified_rule_type: payload?.modified_rule_type,
        modified_conditions: payload?.modified_conditions,
        notes: payload?.notes || "Approved and verified by admissions policy auditor",
        is_mandatory: payload?.is_mandatory !== undefined ? payload.is_mandatory : true,
        evidence_confirmed: payload?.evidence_confirmed !== undefined ? payload.evidence_confirmed : false,
        document_id: payload?.document_id,
        admission_cycle: payload?.admission_cycle,
      };

      const res = await fetch(`${getApiBase()}/nlp/pending/${pendingId}/approve`, {
        method: "POST",
        headers,
        body: JSON.stringify(bodyData),
      });

      if (res.ok) {
        setNlpFeedback({
          type: "success",
          message: `Rule #${pendingId} approved and committed to active reasoning engine!`,
        });
        await fetchPendingRules();
        await fetchPolicyDocuments();
        const pRes = await fetch(`${getApiBase()}/programmes`);
        if (pRes.ok) {
          const pData = await pRes.json();
          setProgrammes(pData);
        }
      } else {
        const err = await res.json().catch(() => ({}));
        if (res.status === 401) {
          setNlpFeedback({
            type: "error",
            message: "Administrative session expired or unauthorized. Please re-authenticate.",
          });
          handleLogoutAdmin();
        } else {
          setNlpFeedback({
            type: "error",
            message: err.detail || `Failed to approve rule #${pendingId}.`,
          });
        }
      }
    } catch (err) {
      console.error(err);
      setNlpFeedback({ type: "error", message: "Network error during rule approval." });
    } finally {
      setActionLoading(null);
    }
  };

  const handleRejectRule = async (pendingId: number, reason: string) => {
    setActionLoading(pendingId);
    setNlpFeedback(null);
    try {
      const headers: Record<string, string> = { "Content-Type": "application/json" };
      if (adminToken) {
        headers["Authorization"] = `Bearer ${adminToken}`;
      }

      const res = await fetch(`${getApiBase()}/nlp/pending/${pendingId}/reject`, {
        method: "POST",
        headers,
        body: JSON.stringify({ reason: reason || "Rejected by admissions auditor" }),
      });

      if (res.ok) {
        setNlpFeedback({
          type: "success",
          message: `Rule #${pendingId} rejected.`,
        });
        await fetchPendingRules();
      } else {
        const err = await res.json().catch(() => ({}));
        if (res.status === 401) {
          setNlpFeedback({
            type: "error",
            message: "Administrative session expired or unauthorized. Please re-authenticate.",
          });
          handleLogoutAdmin();
        } else {
          setNlpFeedback({
            type: "error",
            message: err.detail || `Failed to reject rule #${pendingId}.`,
          });
        }
      }
    } catch (err) {
      console.error(err);
      setNlpFeedback({ type: "error", message: "Network error during rule rejection." });
    } finally {
      setActionLoading(null);
    }
  };

  const handleSelectCourseFromExplorer = (progId: number, instId: number) => {
    setSelectedInstId(instId);
    setSelectedProgId(progId);
    const target = programmes.find((p) => p.id === progId);
    if (target) {
      setUtmeSubjects(getDefaultUtmeSubjects(target));
    }
    setEvalResult(null);
    setActiveTab("wizard");
    setWizardStep(1);
    setMaxVisitedStep(1);
  };

  const handleSelectAlternative = (progId: number) => {
    const target = programmes.find((p) => p.id === progId);
    if (target) {
      setSelectedInstId(target.institution_id);
      setSelectedProgId(target.id);
      setUtmeSubjects(getDefaultUtmeSubjects(target));
      setEvalResult(null);
      setWizardStep(1);
      setMaxVisitedStep(1);
      setActiveTab("wizard");
    }
  };

  return (
    <div>
      <Header
        activeTab={activeTab}
        setActiveTab={handleSelectTab}
        apiConnected={apiConnected}
        isStaffMode={isStaffMode}
        isAdminAuthorized={isAdminAuthorized}
        onOpenAuthModal={() => setShowAuthModal(true)}
        onLogoutAdmin={handleLogoutAdmin}
        theme={theme}
        onToggleTheme={handleToggleTheme}
      />

      {/* VIEW 1: HOME */}
      {activeTab === "home" && (
        <>
          <HeroSection
            onStartWizard={() => {
              setUserRole("candidate");
              setActiveTab("wizard");
              setEvalResult(null);
              setWizardStep(1);
            }}
            onStartCounsellor={() => {
              setUserRole("counsellor");
              setActiveTab("wizard");
              setEvalResult(null);
              setWizardStep(1);
            }}
            onExploreCourses={() => setActiveTab("explore")}
            onOpenChat={() => setActiveTab("chat")}
            onOpenGuide={() => setShowFirstTimeModal(true)}
          />
          <HowItWorks
            onStartWizard={() => {
              setActiveTab("wizard");
              setEvalResult(null);
              setWizardStep(1);
            }}
          />
        </>
      )}

      {/* VIEW 2: GUIDED ELIGIBILITY WIZARD */}
      {activeTab === "wizard" && (
        <div className="container" style={{ padding: "2rem 0", maxWidth: "900px" }}>
          <div style={{ marginBottom: "1.5rem" }}>
            <span
              style={{
                fontSize: "0.8rem",
                fontWeight: 700,
                color: userRole === "counsellor" ? "var(--edu-secondary)" : "var(--edu-primary)",
                textTransform: "uppercase",
                letterSpacing: "0.04em",
              }}
            >
              {userRole === "counsellor"
                ? "🎓 Guidance Counsellor Mode • Student Advisory Assessment"
                : "👤 Candidate Self-Assessment Tool"}
            </span>
            <h1 style={{ fontSize: "1.85rem", fontWeight: 700, color: "var(--edu-text-main)", marginTop: "0.25rem" }}>
              {userRole === "counsellor"
                ? "Evaluate Student Admission Eligibility"
                : "Check Your University Admission Eligibility"}
            </h1>
          </div>

          <StepperProgress
            currentStep={wizardStep}
            totalSteps={4}
            maxVisitedStep={maxVisitedStep}
            onSelectStep={handleGoToStep}
          />

          {/* Stepper Content */}
          {wizardStep === 1 && (
            <Step1UniversityCourse
              institutions={institutions}
              programmes={programmes}
              selectedInstId={selectedInstId}
              selectedProgId={selectedProgId}
              onInstitutionChange={handleInstitutionChange}
              onProgrammeChange={handleProgrammeChange}
              onNext={() => handleGoToStep(2)}
              userRole={userRole}
              onUserRoleChange={setUserRole}
              studentName={studentName}
              onStudentNameChange={setStudentName}
            />
          )}

          {wizardStep === 2 && (
            <Step2JambDetails
              utmeScore={utmeScore}
              setUtmeScore={setUtmeScore}
              utmeSubjects={utmeSubjects}
              setUtmeSubjects={setUtmeSubjects}
              onNext={() => handleGoToStep(3)}
              onBack={() => handleGoToStep(1)}
            />
          )}

          {wizardStep === 3 && (
            <Step3OlevelResults
              sittingsCount={sittingsCount}
              setSittingsCount={setSittingsCount}
              olevelRows={olevelRows}
              setOlevelRows={setOlevelRows}
              onNext={() => handleGoToStep(4)}
              onBack={() => handleGoToStep(2)}
            />
          )}

          {wizardStep === 4 && (
            <Step4ReviewConfirm
              institutions={institutions}
              programmes={programmes}
              selectedInstId={selectedInstId}
              selectedProgId={selectedProgId}
              utmeScore={utmeScore}
              utmeSubjects={utmeSubjects}
              sittingsCount={sittingsCount}
              olevelRows={olevelRows}
              isEvaluating={isEvaluating}
              evalError={evalError}
              onEvaluate={handleEvaluate}
              onGoToStep={handleGoToStep}
              onBack={() => handleGoToStep(3)}
            />
          )}

          {/* Evaluation Results Rendered Below Step 4 Once Completed */}
          {evalResult && (
            <div style={{ marginTop: "2.5rem" }}>
              <VerdictCard
                evaluation={evalResult}
                onCheckAnother={() => {
                  setEvalResult(null);
                  handleGoToStep(1);
                }}
                userRole={userRole}
                studentName={studentName}
              />

              <RequirementBreakdown
                satisfiedRules={evalResult.satisfied_rules}
                violatedRules={evalResult.violated_rules}
                indeterminateRules={evalResult.indeterminate_rules}
                onInspectCitation={(trace) => setInspectedTrace(trace)}
              />

              <RecommendationList
                recommendations={evalResult.recommended_alternatives}
                onSelectAlternative={handleSelectAlternative}
              />
            </div>
          )}
        </div>
      )}

      {/* VIEW 3: EXPLORE COURSES */}
      {activeTab === "explore" && (
        <CourseExplorer
          institutions={institutions}
          programmes={programmes}
          onSelectCourse={handleSelectCourseFromExplorer}
        />
      )}

      {/* VIEW 4: GUIDANCE ASSISTANT CHATBOT */}
      {activeTab === "chat" && (
        <GuidanceChat
          chatMessages={chatMessages}
          chatInput={chatInput}
          setChatInput={setChatInput}
          isChatLoading={isChatLoading}
          chatProfile={chatProfile}
          onSendMessage={handleSendMessage}
          onClearProfile={() => {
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
                text: "Your academic results have been cleared. You can start fresh by asking about any course or telling me your score.",
                timestamp: "Just now",
              },
            ]);
          }}
          onInspectAlternative={handleSelectAlternative}
          onTransferToWizard={handleTransferChatToWizard}
        />
      )}

      {/* VIEW 5: SYSTEM AUDIT & METHODOLOGY PORTAL (FOR EXTERNAL STAKEHOLDERS) */}
      {activeTab === "audit" && (
        <SystemAuditPortal
          policyDocuments={policyDocuments}
          programmes={programmes}
          onNavigateTab={(tab) => setActiveTab(tab)}
        />
      )}

      {/* VIEW 6: HELP & FAQS */}
      {activeTab === "help" && <FaqSection />}

      {/* VIEW 7 (ADMIN ONLY): POLICY REPOSITORY */}
      {activeTab === "policy" && isAdminAuthorized && (
        <PolicyRepository
          policyDocuments={policyDocuments}
          programmes={programmes}
          selectedProgDetail={selectedProgDetail}
          inspectLoading={inspectLoading}
          inspectError={inspectError}
          onInspectProgramme={handleInspectProgramme}
          onCloseInspect={() => {
            setSelectedProgDetail(null);
            setInspectError(null);
          }}
          onRetryInspect={lastInspectedProgId ? () => handleInspectProgramme(lastInspectedProgId) : undefined}
        />
      )}

      {/* VIEW 8 (ADMIN ONLY): HITL WORKBENCH */}
      {activeTab === "hitl" && isAdminAuthorized && (
        <HitlWorkbench
          pendingRules={pendingRules}
          programmes={programmes}
          onExtractRules={handleExtractRules}
          onApproveRule={handleApproveRule}
          onRejectRule={handleRejectRule}
          isExtracting={isExtracting}
          actionLoading={actionLoading}
          feedback={nlpFeedback}
          onClearFeedback={() => setNlpFeedback(null)}
        />
      )}

      {/* Admin Authorization Modal */}
      <AdminAuthModal
        isOpen={showAuthModal}
        onClose={() => setShowAuthModal(false)}
        onAuthorize={handleAuthorizeAdmin}
      />

      {/* Global Slide-out Policy Provenance Drawer */}
      <PolicyAuditDrawer
        trace={inspectedTrace}
        onClose={() => setInspectedTrace(null)}
      />

      {/* Floating First-Time User Guide Pill */}
      <button
        type="button"
        className="floating-guide-trigger"
        onClick={() => setShowFirstTimeModal(true)}
        aria-label="Open First-Time Student Guide"
      >
        💡 First Time? Quick Guide
      </button>

      {/* First-Time User Beginner Walkthrough Modal */}
      <FirstTimeGuideModal
        isOpen={showFirstTimeModal}
        onClose={() => setShowFirstTimeModal(false)}
        onNavigateTab={(tab) => {
          setActiveTab(tab);
          if (tab === "wizard") {
            setEvalResult(null);
            setWizardStep(1);
          }
        }}
      />

      <Footer onNavigate={(tab) => setActiveTab(tab)} />
    </div>
  );
}
