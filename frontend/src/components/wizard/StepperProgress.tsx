"use client";

import React from "react";

interface StepperProgressProps {
  currentStep: number;
  totalSteps: number;
  onSelectStep: (step: number) => void;
  maxVisitedStep: number;
}

const STEP_LABELS = [
  "Choose Course",
  "JAMB Details",
  "O'Level Grades",
  "Review & Check",
];

export const StepperProgress: React.FC<StepperProgressProps> = ({
  currentStep,
  totalSteps,
  onSelectStep,
  maxVisitedStep,
}) => {
  return (
    <div className="stepper-container">
      <div className="stepper-steps">
        {Array.from({ length: totalSteps }, (_, i) => i + 1).map((step) => {
          const isActive = step === currentStep;
          const isCompleted = step < currentStep;
          const canClick = step <= maxVisitedStep;

          return (
            <button
              key={step}
              type="button"
              className={`stepper-item ${isActive ? "active" : ""} ${isCompleted ? "completed" : ""}`}
              onClick={() => canClick && onSelectStep(step)}
              disabled={!canClick}
              aria-label={`Step ${step}: ${STEP_LABELS[step - 1]}`}
              style={{ cursor: canClick ? "pointer" : "not-allowed" }}
            >
              <div className="stepper-circle">
                {isCompleted ? "✓" : step}
              </div>
              <span className="stepper-label">
                {STEP_LABELS[step - 1]}
              </span>
            </button>
          );
        })}
      </div>
    </div>
  );
};

