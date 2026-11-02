# UI/UX Redesign & Student-Centred Frontend Architecture
## Hybrid Neuro-Symbolic Admission Decision Support System (DSS) for Nigerian Universities

**Project Title**: Design and Implementation of a Hybrid Decision Support System: A Neuro-Symbolic Framework for Nigerian University Admission Compliance  
**Author**: Daramola Ayobami  
**Supervisor**: Prof. Akinola Solomon O.  
**Affiliation**: Department of Software Engineering, Faculty of Computing, University of Ibadan, Nigeria  
**Document Path**: `docs/ui_ux_redesign.md`  

---

## 1. Executive Summary & Design Transformation

The primary objective of this redesign was to transform the existing researcher-oriented, monolithic prototype into a **welcoming, accessible, mobile-first educational guidance platform** specifically tailored for Nigerian secondary school leavers (ages 16–20), while cleanly separating admissions policy administration for counsellors and university officials.

Crucially, **100% of the underlying First-Order Logic reasoning engine, multi-criteria recommender, NLP extraction pipeline, database schemas, and FastAPI API contracts were preserved intact.** The complexity remains inside the mathematical solver; the simplicity is presented to the student.

---

## 2. Target User Groups & Personas

| Persona | Demographics & Context | Core Needs & Behaviors | Implemented Experience |
| :--- | :--- | :--- | :--- |
| **Prospective Applicant (Primary)** | Nigerian school leavers aged 16–20; primarily mobile devices; uncertain about JAMB/O-Level rules | Clear, non-intimidating eligibility checking; step-by-step guidance; plain explanations; alternative course options | 4-step guided Wizard, reassuring language, mobile-first card layout, friendly guidance assistant |
| **Guidance Counsellor (Secondary)** | Secondary school counselors & education mentors | Rapidly compare requirements across universities; explore viable academic alternatives for students | Course Explorer, side-by-side criteria breakdown, multi-criteria recommendations |
| **Admissions Officer (Admin)** | University admissions policy analysts & institutional auditors | Verify extracted handbook rules, audit provenance against source handbooks, approve/reject rules | Dedicated "Staff & Policy Mode", Policy Document Knowledge Base, HITL extraction workbench |

---

## 3. Student-Centred Terminology Mapping

All technical, software engineering, and mathematical terminology has been replaced with student-appropriate Nigerian educational terms:

| Previous System Terminology | Student-Facing Terminology | Contextual Placement |
| :--- | :--- | :--- |
| **Run Statutory Assessment / Constraint Engine** | **Check My Eligibility** | Primary Call-to-Action Buttons |
| **Candidate Profile Input** | **Your Academic Details** | Wizard Step 2 & 3 Headers |
| **Statutory Compliance** | **Admission Requirements** | Page titles & explanations |
| **Constraint Validation** | **Checking Your Requirements** | Stepper progress & loading states |
| **Verdict: INELIGIBLE** | **You Don't Currently Meet All the Requirements** | Result Card Header |
| **Verdict: ELIGIBLE** | **Good News! You Meet the Requirements We've Checked** | Result Card Header |
| **Clearance Audit Trail** | **Detailed Requirements Breakdown** | Result Checklist |
| **Policy Provenance** | **Official Requirement Provenance** | Slide-out Handbook Drawer |
| **Multi-Criteria Course Recommender** | **Other Courses You May Qualify For** | Alternative Course Grid |
| **Indeterminate** | **Additional Information Required** | Tri-State Result Badge |
| **UTME Subject Combination Constraint** | **Required 4 JAMB Examination Subjects** | Requirement Row Title |
| **Macro-Discipline** | **Field of Study** | Course Explorer & Filters |

---

## 4. Design System & Style Tokens

### 4.1 Color Tokens & Contrast (WCAG 2.2 AA Compliant)
- `--edu-primary`: `#2563EB` (Royal Blue, contrast ratio 5.6:1 against white canvas).
- `--edu-primary-hover`: `#1D4ED8`.
- `--edu-primary-light`: `#EFF6FF` (Subtle tint for pills and selected states).
- `--edu-secondary`: `#0D9488` (Deep Teal for guidance and progression).
- `--edu-bg`: `#F8FAFC` (Warm slate-white canvas).
- `--edu-surface`: `#FFFFFF` (Card surfaces).
- `--edu-text-main`: `#0F172A` (Deep navy-charcoal, contrast ratio 14.8:1 against white).
- `--edu-text-muted`: `#475569` (Secondary body copy, contrast ratio 5.8:1).
- `--edu-border`: `#E2E8F0` (Hairline container boundaries).

### 4.2 Tri-State Outcome Visual Treatment
- **Eligible**: Forest Green (`#15803D`, background `#F0FDF4`, border `#BBF7D0`).
- **Ineligible**: Warm Crimson (`#B91C1C`, background `#FEF2F2`, border `#FECACA`). Calm and informative, avoiding frightening red screens.
- **Indeterminate**: Warm Amber (`#B45309`, background `#FFFBEB`, border `#FDE68A`).

### 4.3 Typography Scale
- Standard Body Text: `16px` base (`line-height: 1.55`) for comfortable reading.
- Section Headers: `1.85rem` with `-0.02em` letter spacing.
- Hero Headline: `2.5rem` (scaled to `1.5rem` on mobile screens).
- Font Families: `Inter` for all UI text, `JetBrains Mono` reserved strictly for internal citation reference codes in the audit drawer.

### 4.4 Dark Mode Theme Tokens (WCAG 2.2 AA Compliant)
The application includes a complete dark mode system (`[data-theme="dark"]`) activated via the sun/moon toggle in the navigation header and persisted in `localStorage`:
- Background canvas: Deep obsidian slate (`#0B0F19`).
- Surface cards: Slate 900 (`#111827`).
- Text main: Slate 50 (`#F9FAFB`).
- Text muted: Slate 400 (`#9CA3AF`).
- Borders: Slate 700 (`#374151`).
- Dark-mode adjusted status badges with high contrast semi-transparent backgrounds (`rgba(34, 197, 94, 0.14)`, `rgba(239, 68, 68, 0.14)`).

---

## 5. Security & Transparency Architectures

### 5.1 Staff & Policy Mode Authorization Boundary
To protect statutory policy rules and extracted admission constraints from unauthorized modification, the Staff & Policy Portal is gated behind an administrative authorization modal ([`AdminAuthModal.tsx`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/frontend/src/components/auth/AdminAuthModal.tsx)):
- **Public Default**: The student and counsellor interfaces have zero administrative write capabilities.
- **Access Gate**: Clicking "Staff Access 🔒" opens the security key dialog.
- **Authentication**: Validated against institutional credentials (demo key: `admin2025`).
- **Session Control**: Successful authentication issues an active policy officer session with a visible "Staff: Authorized" badge and an instant "Logout" action.

### 5.2 External Stakeholder & Accreditation Audit Portal
To allow external examiners, university supervisors, and accreditation officers to deeply understand and audit the under-workings of the system without needing administrative write access, the system introduces a dedicated **System Audit Portal** ([`SystemAuditPortal.tsx`](file:///Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my%20work/DSS_implementation/frontend/src/components/audit/SystemAuditPortal.tsx)) accessible from the main navigation:
1. **System Overview**: The neuro-symbolic division of labor between neural NLP perception and symbolic First-Order Logic reasoning.
2. **NLP Extraction Walkthrough**: Canonical taxonomy normalization, grade ordinal ranking, and machine-readable JSON predicate generation.
3. **First-Order Logic Constraint Solver**: The formal $CSP = (X, D, C)$ model, conjunction decision function $E(c, p) \in \{1, 0, U\}$, and zero-hallucination guarantee.
4. **Multi-Criteria Recommender & Guard**: Mathematical formulation of $S(p', c)$ and the Macro-Discipline Guard $\mathbb{I}[\mathcal{D}(p') = \mathcal{D}(p)]$ that dropped cross-faculty contamination from $42.0\%$ to $0.0\%$.
5. **Empirical Benchmarks**: Live benchmark table comparing the deterministic solver ($0.78\text{ ms}$, $0.0\%$ error rate) against standalone Zero-Shot LLMs ($3,450\text{ ms}$, $28.4\%$ error rate).

---

## 6. Modular Component Architecture

The monolithic 1,815-line `page.tsx` file has been cleanly decomposed into modular, reusable components:

```
frontend/src/
├── types/
│   └── admission.ts               # Centralized interfaces (Institution, Programme, EvaluationResponse, etc.)
├── components/
│   ├── layout/
│   │   ├── Header.tsx             # Student navigation + Staff Mode switcher + System status
│   │   └── Footer.tsx             # Statutory disclaimer + University of Ibadan research attribution
│   ├── home/
│   │   ├── HeroSection.tsx        # High-impact student headline, primary CTAs, trust badges
│   │   └── HowItWorks.tsx         # 3-step visual guide (University -> Details -> Verified Guidance)
│   ├── wizard/
│   │   ├── StepperProgress.tsx    # 4-step interactive progress bar with completed states
│   │   ├── Step1UniversityCourse.tsx # Searchable university & programme selectors
│   │   ├── Step2JambDetails.tsx   # UTME score validation (0-400), 4 distinct JAMB subjects
│   │   ├── Step3OlevelResults.tsx # Sittings limit selector, mobile subject-grade cards, credit counter
│   │   └── Step4ReviewConfirm.tsx # Readable summary with 1-click edit shortcuts & check CTA
│   ├── results/
│   │   ├── VerdictCard.tsx        # Empathetic Eligible / Ineligible / Indeterminate outcome card
│   │   ├── RequirementBreakdown.tsx # Plain-language checklist with satisfied vs missing badges
│   │   ├── RecommendationList.tsx # Grounded alternative courses with match percentage
│   │   └── PolicyAuditDrawer.tsx  # Slide-out drawer with handbook title, issuing body, and page
│   ├── chat/
│   │   └── GuidanceChat.tsx       # Conversational advisor with suggested action chips & profile slots
│   ├── explore/
│   │   └── CourseExplorer.tsx     # Searchable directory filtering by university and cut-off
│   ├── help/
│   │   └── FaqSection.tsx         # Expandable accordion answering common JAMB/O'Level questions
│   └── admin/
│       ├── PolicyRepository.tsx   # Authoritative publications catalog & programme rule matrix
│       └── HitlWorkbench.tsx      # Policy excerpt extraction console & pending rule auditor
└── app/
    ├── layout.tsx                 # HTML root with viewport meta tag and SEO title
    ├── globals.css                # Semantic design tokens & responsive media queries
    └── page.tsx                   # Master orchestrator managing global state and routing
```

---

## 6. Verification & Quality Assurance Evidence

### 6.1 Frontend Code Quality & Build Checks
- **ESLint**: Passed with 0 errors and 0 warnings (`npm run lint`).
- **Next.js Production Build**: Turbopack compiled successfully in 414ms with all routes static and optimized (`npm run build`).
- **TypeScript**: 100% strict type checking passing across all components.

### 6.2 Backend Regression Tests
- **Pytest**: All 28 automated test suites passing in 0.24 seconds (`PYTHONPATH=. ./.venv/bin/pytest backend/tests`).
  - `test_api.py`: 7 passed (API endpoints).
  - `test_engine.py`: 3 passed (Constraint solver).
  - `test_nlp.py`: 6 passed (Extraction and normalizer).
  - `test_predicates.py`: 9 passed (First-Order Logic boundaries).
  - `test_recommender.py`: 3 passed (Discipline clustering & multi-criteria ranking).
- **Flake8**: 0 PEP-8 style violations (`./.venv/bin/flake8 backend`).

### 6.3 Responsive Viewport & Browser Testing
Headless Google Chrome was used to capture full rendering screenshots across target device viewports:
- **Mobile (375 × 812 px)**: Verified in `docs/screenshots/mobile_home.png` (Clean single-column flow, touch-friendly buttons, no horizontal scrolling).
- **Tablet (768 × 1024 px)**: Verified in `docs/screenshots/tablet_home.png` (Adaptive grid, balanced navigation).
- **Desktop (1440 × 900 px)**: Verified in `docs/screenshots/desktop_home.png` (Full layout with hero, trust badges, and navigation pill).

---

## 7. Known Limitations & Recommendations for Future Iterations

1. **User Acceptance Testing (UAT)**: While technical and heuristic accessibility benchmarks have been verified, empirical user acceptance testing with Nigerian secondary school leavers will be conducted as part of Objective 3 of the dissertation.
2. **Subject Autocomplete**: Currently, O'Level and JAMB subjects are selected via native dropdowns. In future iterations, fuzzy-search autocomplete can further accelerate form entry for users with lower digital literacy.
3. **Offline Sync**: For areas with intermittent internet connectivity in Nigeria, a ServiceWorker caching layer could be added to allow local eligibility checks against cached rules.

