export type AssessmentUserRole = "candidate" | "counsellor";

export interface Institution {
  id: number;
  name: string;
  code: string;
  institution_type: string;
  state: string;
  geopolitical_zone: string;
}

export interface Programme {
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

export interface OLevelItem {
  subject: string;
  grade: string;
  sitting_number: number;
}

export interface PolicyDocument {
  id: number;
  title: string;
  issuing_authority: string;
  document_type: string;
  publication_year: number;
  source_url?: string;
  created_at: string;
  rule_count: number;
}

export interface RuleTrace {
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
  source_url?: string;
  verification_status?: "VERIFIED" | "PROVISIONAL" | "UNVERIFIED" | "UNSUPPORTED";
}

export interface RecommendedProgramme {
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

export interface EvaluationResponse {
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

export interface RuleConditionData {
  criterion?: string;
  operator?: string;
  target_value: Record<string, unknown> | unknown;
}

export interface RuleDetail {
  id: number;
  rule_code: string;
  rule_type: string;
  description: string;
  is_mandatory?: boolean;
  source_citation: string;
  source_page?: number;
  document_title?: string;
  document_type?: string;
  issuing_authority?: string;
  source_url?: string;
  verification_status?: "VERIFIED" | "PROVISIONAL" | "UNVERIFIED" | "UNSUPPORTED";
  conditions: RuleConditionData[];
}

export interface ProgrammeDetail {
  id: number;
  name: string;
  degree_awarded: string;
  faculty_name: string;
  institution_name: string;
  institution_code: string;
  admission_cycle: string;
  min_score?: number;
  rules: RuleDetail[];
}

export interface PendingRuleItem {
  id: number;
  programme_id?: number;
  programme_name?: string;
  institution_name?: string;
  policy_version_id?: number;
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

export interface ChatMessage {
  id: string;
  sender: "user" | "bot";
  text: string;
  evaluation?: EvaluationResponse;
  suggestedActions?: string[];
  timestamp: string;
}

export interface CandidateChatProfile {
  utme_score: number | null;
  utme_subjects: string[] | null;
  olevel_results: OLevelItem[];
  sittings_count: number;
}

export const COMMON_OLEVEL_SUBJECTS = [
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
  "Civic Education",
  "Financial Accounting",
];

export const GRADES = ["A1", "B2", "B3", "C4", "C5", "C6", "D7", "E8", "F9"];

export const CREDIT_GRADES = ["A1", "B2", "B3", "C4", "C5", "C6"];

