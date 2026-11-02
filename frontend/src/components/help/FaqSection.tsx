"use client";

import React, { useState } from "react";

interface FaqItem {
  question: string;
  answer: string;
}

const FAQS: FaqItem[] = [
  {
    question: "What is a JAMB Cut-Off Mark?",
    answer:
      "A cut-off mark is the minimum score required in the Unified Tertiary Matriculation Examination (UTME) to be considered for admission into a specific university or degree programme. While JAMB sets a general national minimum baseline, universities and specific competitive faculties (such as Medicine and Engineering) establish higher merit benchmarks.",
  },
  {
    question: "What is the difference between One Sitting and Two Sittings in O'Level?",
    answer:
      "One sitting means all your required O'Level subjects were written and passed in a single exam examination cycle (e.g. May/June WAEC 2024). Two sittings means you combine results from two separate exams (e.g. WAEC 2023 + NECO 2024). While many faculties allow two sittings, several competitive courses (especially Medicine and Surgery at premier institutions like UI and UNILAG) strictly accept only ONE sitting.",
  },
  {
    question: "What counts as a Credit Pass in WAEC or NECO?",
    answer:
      "In the Nigerian grading system, grades A1 (Distinction), B2, B3, C4, C5, and C6 (Credit) are considered Credit passes. Grades D7 and E8 are Passes, and F9 is a Fail. Almost all Nigerian universities mandate at least 5 credit passes (A1 to C6), including English Language and Mathematics.",
  },
  {
    question: "Why does my 4-subject combination in JAMB matter?",
    answer:
      "JAMB mandates English Language plus three subjects relevant to your chosen course. If you write an incorrect combination (for example, taking Economics instead of Physics for Electrical Engineering), you will be disqualified for that course, even if you score 300+ in the examination.",
  },
  {
    question: "Does meeting the admission requirements guarantee admission?",
    answer:
      "No. Meeting statutory requirements makes you eligible to be considered for admission, but it does not guarantee admission. Final admission decisions depend on available quotas, catchment area policies, post-UTME screening performance, and institutional capacity.",
  },
  {
    question: "Where do you get the admission requirements?",
    answer:
      "All requirements in this system are extracted directly from official, verified publications including the JAMB e-Brochure (IBASS), university undergraduate prospectuses, post-UTME screening notices, and WAEC/NECO syllabus regulations.",
  },
];

export const FaqSection: React.FC = () => {
  const [openIdx, setOpenIdx] = useState<number | null>(0);

  return (
    <div className="container" style={{ padding: "2.5rem 0", maxWidth: "800px" }}>
      <div className="section-header" style={{ marginBottom: "2rem" }}>
        <h2 className="section-title">Frequently Asked Questions</h2>
        <p className="section-subtext">
          Everything you need to know about Nigerian university admissions, cut-off marks, and O&apos;Level requirements.
        </p>
      </div>

      <div style={{ display: "flex", flexDirection: "column", gap: "0.85rem" }}>
        {FAQS.map((faq, idx) => {
          const isOpen = openIdx === idx;
          return (
            <div
              key={idx}
              style={{
                backgroundColor: "var(--edu-surface)",
                border: "1px solid var(--edu-border)",
                borderRadius: "var(--radius-md)",
                overflow: "hidden",
                boxShadow: "var(--shadow-sm)",
              }}
            >
              <button
                type="button"
                onClick={() => setOpenIdx(isOpen ? null : idx)}
                style={{
                  width: "100%",
                  padding: "1.2rem 1.5rem",
                  background: "none",
                  border: "none",
                  textAlign: "left",
                  fontSize: "1rem",
                  fontWeight: 600,
                  color: "var(--edu-text-main)",
                  cursor: "pointer",
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "center",
                }}
              >
                <span>{faq.question}</span>
                <span style={{ fontSize: "1.2rem", color: "var(--edu-text-subtle)", transform: isOpen ? "rotate(180deg)" : "none", transition: "transform 0.15s ease" }}>
                  ▼
                </span>
              </button>

              {isOpen && (
                <div
                  style={{
                    padding: "0 1.5rem 1.25rem 1.5rem",
                    fontSize: "0.925rem",
                    color: "var(--edu-text-muted)",
                    lineHeight: 1.6,
                    borderTop: "1px solid var(--edu-surface-muted)",
                  }}
                >
                  {faq.answer}
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
};

