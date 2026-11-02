"use client";

import React from "react";
import { RecommendedProgramme } from "@/types/admission";

interface RecommendationListProps {
  recommendations: RecommendedProgramme[];
  onSelectAlternative: (programmeId: number) => void;
}

export const RecommendationList: React.FC<RecommendationListProps> = ({
  recommendations,
  onSelectAlternative,
}) => {
  if (!recommendations || recommendations.length === 0) return null;

  return (
    <div className="recommendations-section">
      <div style={{ marginBottom: "1rem" }}>
        <h3 style={{ fontSize: "1.35rem", fontWeight: 700, color: "var(--edu-text-main)", marginBottom: "0.25rem" }}>
          Other Courses You May Qualify For
        </h3>
        <p style={{ fontSize: "0.925rem", color: "var(--edu-text-muted)" }}>
          Based on your actual examination results, you meet 100% of the verified statutory requirements for these courses:
        </p>
      </div>

      <div className="rec-grid">
        {recommendations.map((rec) => (
          <div key={rec.programme_id} className="rec-card">
            <div>
              <div className="rec-card-header">
                <span className="rec-badge-match">
                  {rec.match_score}% Match
                </span>
                <span style={{ fontSize: "0.8rem", color: "var(--edu-text-subtle)", fontWeight: 500 }}>
                  Min. Score: {rec.min_score}
                </span>
              </div>

              <h4 className="rec-course-title">
                {rec.programme_name}
              </h4>

              <div className="rec-inst-title">
                {rec.institution_name} ({rec.institution_code}) • {rec.institution_type}
              </div>

              <p className="rec-rationale">
                {rec.rationale}
              </p>
            </div>

            <div style={{ paddingTop: "0.75rem", borderTop: "1px solid var(--edu-border)" }}>
              <button
                className="btn-ghost"
                onClick={() => onSelectAlternative(rec.programme_id)}
                style={{ padding: "0.2rem 0", fontSize: "0.85rem" }}
              >
                View Requirements for This Course →
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

