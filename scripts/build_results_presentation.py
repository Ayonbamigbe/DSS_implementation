"""
Build Results Defense Presentation for Daramola Ayobami (Matric 253640)
MSc Software Engineering -- University of Ibadan

Style: matches the candidate's methodology PPTX:
  - Navy header bar #1B3A6B on every content slide
  - White body background, Calibri font
  - Gold accent #C9A84C for key metrics

Output: docs/dissertation/final/Daramola_Ayobami_Results_Defense_Presentation.pptx
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

# ---------------------------------------------------------------------------
# Theme colours
# ---------------------------------------------------------------------------
NAVY = RGBColor(0x1B, 0x3A, 0x6B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GOLD = RGBColor(0xC9, 0xA8, 0x4C)
LIGHT = RGBColor(0xE8, 0xEE, 0xF7)
DARK = RGBColor(0x1A, 0x1A, 0x2E)
GREEN = RGBColor(0x2D, 0x7D, 0x46)
RED = RGBColor(0xC0, 0x39, 0x2B)
ORANGE = RGBColor(0xE6, 0x7E, 0x22)

# ---------------------------------------------------------------------------
# Layout constants
# ---------------------------------------------------------------------------
SLIDE_W = Inches(10)
SLIDE_H = Inches(5.625)
HEADER_H = Inches(0.85)
FOOTER_H = Inches(0.35)
MARGIN_L = Inches(0.42)
BODY_TOP = HEADER_H + Inches(0.18)
BODY_BOT = SLIDE_H - FOOTER_H - Inches(0.12)
BODY_H = BODY_BOT - BODY_TOP

FIGURES = (
    "/Users/ayonbamigbe/Documents/MSC_SW/DIssertation/"
    "my work/DSS_implementation/docs/dissertation/final/figures"
)

CANDIDATE = "Daramola Ayobami"
MATRIC = "253640"
TITLE = (
    "Development of a Hybridised Constraint-Based and\n"
    "Natural Language Processing Driven Decision Support\n"
    "System for University Admission"
)
SUPERVISOR = "Supervisor: Professor Daramola, Oladunni"
DEGREE = "MSc Software Engineering"
UNIVERSITY = "University of Ibadan  |  Faculty of Computing"
DEFENSE = "Results Defense  --  2026"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def new_prs():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    return prs


def blank_layout(prs):
    """Return a blank slide layout (no placeholders)."""
    for sl in prs.slide_layouts:
        if sl.name in ("Blank", "blank"):
            return sl
    return prs.slide_layouts[-1]


def add_slide(prs):
    return prs.slides.add_slide(blank_layout(prs))


def rect(slide, x, y, w, h, fill_rgb, border_rgb=None, border_pt=0):
    shape = slide.shapes.add_shape(1, x, y, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_rgb
    if border_rgb and border_pt > 0:
        shape.line.color.rgb = border_rgb
        shape.line.width = Pt(border_pt)
    else:
        shape.line.fill.background()
    return shape


def txbox(slide, x, y, w, h,
          text="", size=18, bold=False, color=None,
          align=PP_ALIGN.LEFT, wrap=True, valign=None):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = wrap
    if valign:
        tf.vertical_anchor = valign
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color if color else DARK
    run.font.name = "Calibri"
    return tb


def add_run_to_para(para, text, size=16, bold=False, color=None, italic=False):
    run = para.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color if color else DARK
    run.font.name = "Calibri"
    return run


def header(slide, title_text, subtitle_text="", slide_num=None):
    """Draw navy top bar + title text + gold strip + footer."""
    rect(slide, 0, 0, SLIDE_W, HEADER_H, NAVY)
    rect(slide, 0, HEADER_H, SLIDE_W, Inches(0.045), GOLD)
    tb = txbox(slide,
               MARGIN_L, Inches(0.09),
               SLIDE_W - MARGIN_L - Inches(1.1), HEADER_H - Inches(0.09),
               title_text, size=20, bold=True, color=WHITE,
               align=PP_ALIGN.LEFT)
    if subtitle_text:
        p2 = tb.text_frame.add_paragraph()
        p2.alignment = PP_ALIGN.LEFT
        add_run_to_para(p2, subtitle_text, size=13, color=GOLD)
    if slide_num is not None:
        txbox(slide,
              SLIDE_W - Inches(1.0), Inches(0.1),
              Inches(0.9), Inches(0.6),
              str(slide_num), size=11, color=WHITE,
              align=PP_ALIGN.RIGHT)
    rect(slide, 0, SLIDE_H - FOOTER_H, SLIDE_W, FOOTER_H, NAVY)
    txbox(slide,
          MARGIN_L, SLIDE_H - FOOTER_H + Inches(0.04),
          SLIDE_W - MARGIN_L * 2, FOOTER_H - Inches(0.04),
          f"{CANDIDATE} | {MATRIC} | {UNIVERSITY}",
          size=9, color=WHITE, align=PP_ALIGN.CENTER)


def bullet_lines(slide, x, y, w, h, lines, size=15, indent_char=">>"):
    """Add a list of bullet lines."""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    first = True
    for item in lines:
        if first:
            p = tf.paragraphs[0]
            first = False
        else:
            p = tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        if isinstance(item, tuple):
            lvl, text = item
        else:
            lvl, text = 0, item
        bullet = ("   " * lvl) + indent_char + " "
        add_run_to_para(p, bullet, size=size, bold=False, color=NAVY)
        add_run_to_para(p, text, size=size, bold=False, color=DARK)
        p.space_after = Pt(3)
    return tb


def metric_box(slide, x, y, w, h, value, label, val_color=None):
    """Draw a coloured metric card."""
    rect(slide, x, y, w, h, LIGHT)
    rect(slide, x, y, w, Inches(0.07), NAVY)
    txbox(slide, x, y + Inches(0.1), w, h * 0.55,
          value, size=24, bold=True,
          color=val_color or NAVY, align=PP_ALIGN.CENTER)
    txbox(slide, x, y + h * 0.58, w, h * 0.38,
          label, size=11, bold=False,
          color=DARK, align=PP_ALIGN.CENTER)


def add_image(slide, path, x, y, w, h=None):
    if not os.path.exists(path):
        print(f"  [WARN] Missing image: {path}")
        return
    if h:
        slide.shapes.add_picture(path, x, y, w, h)
    else:
        slide.shapes.add_picture(path, x, y, w)


def simple_table(slide, x, y, w, rows_data, col_widths,
                 header_color=None, font_size=12):
    """Draw a table from list-of-lists. First row is header."""
    hdr_color = header_color or NAVY
    row_h = Inches(0.33)
    cur_y = y
    for r_idx, row in enumerate(rows_data):
        is_hdr = (r_idx == 0)
        cur_x = x
        for c_idx, cell_text in enumerate(row):
            cw = col_widths[c_idx]
            if is_hdr:
                bg = hdr_color
            else:
                bg = LIGHT if r_idx % 2 == 0 else WHITE
            fg = WHITE if is_hdr else DARK
            rect(slide, cur_x, cur_y, cw, row_h, bg)
            txbox(slide, cur_x + Inches(0.04), cur_y + Inches(0.04),
                  cw - Inches(0.08), row_h - Inches(0.04),
                  str(cell_text), size=font_size,
                  bold=is_hdr, color=fg, align=PP_ALIGN.CENTER)
            cur_x += cw
        cur_y += row_h


# ---------------------------------------------------------------------------
# Slide builders
# ---------------------------------------------------------------------------

def slide_01_title(prs):
    s = add_slide(prs)
    rect(s, 0, 0, SLIDE_W, Inches(2.5), NAVY)
    rect(s, 0, Inches(2.5), SLIDE_W, Inches(0.07), GOLD)
    txbox(s, MARGIN_L, Inches(0.08),
          SLIDE_W - MARGIN_L * 2, Inches(0.55),
          "UNIVERSITY OF IBADAN  |  FACULTY OF COMPUTING  |  SOFTWARE ENGINEERING",
          size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    txbox(s, MARGIN_L, Inches(0.65),
          SLIDE_W - MARGIN_L * 2, Inches(1.75),
          TITLE, size=19, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    txbox(s, MARGIN_L, Inches(2.65),
          SLIDE_W - MARGIN_L * 2, Inches(0.55),
          "Results Defense Presentation",
          size=16, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
    txbox(s, MARGIN_L, Inches(3.2),
          SLIDE_W - MARGIN_L * 2, Inches(0.42),
          f"Candidate: {CANDIDATE}  |  Matric No: {MATRIC}",
          size=14, color=DARK, align=PP_ALIGN.CENTER)
    txbox(s, MARGIN_L, Inches(3.6),
          SLIDE_W - MARGIN_L * 2, Inches(0.38),
          SUPERVISOR, size=13, color=DARK, align=PP_ALIGN.CENTER)
    txbox(s, MARGIN_L, Inches(3.98),
          SLIDE_W - MARGIN_L * 2, Inches(0.38),
          f"{DEGREE}  |  {DEFENSE}",
          size=13, color=DARK, align=PP_ALIGN.CENTER)
    rect(s, 0, SLIDE_H - FOOTER_H, SLIDE_W, FOOTER_H, NAVY)
    return s


def slide_02_outline(prs, n):
    s = add_slide(prs)
    header(s, "Presentation Outline", slide_num=n)
    items = [
        "1. Research Objectives Recap",
        "2. System Overview -- Architecture & Implementation",
        "3. EXP-01: NLP Policy Extraction Results",
        "4. EXP-02: Eligibility Accuracy & Determinism",
        "5. EXP-03: Course Recommendation Results",
        "6. EXP-04: Response Latency & Performance",
        "7. EXP-05: Comparison with Commercial LLMs",
        "8. EXP-06: Usability, SUS & TAM Evaluation",
        "9. Discussion of Findings",
        "10. Limitations",
        "11. Contribution to Knowledge",
        "12. Conclusion",
    ]
    bullet_lines(s, MARGIN_L, BODY_TOP,
                 SLIDE_W - MARGIN_L * 2, BODY_H,
                 items, size=15, indent_char="")
    return s


def slide_03_objectives(prs, n):
    s = add_slide(prs)
    header(s, "Research Objectives -- Recap", slide_num=n)
    txbox(s, MARGIN_L, BODY_TOP,
          SLIDE_W - MARGIN_L * 2, Inches(0.42),
          ("Aim: To design, implement, and evaluate a hybrid DSS "
           "for university admission eligibility assessment."),
          size=13, color=DARK, align=PP_ALIGN.LEFT)
    objectives = [
        ("O1",
         "Extract, normalise, validate, and formally represent "
         "admission requirements from JAMB brochures and "
         "institutional policy documents using NLP techniques."),
        ("O2",
         "Implement a web-based DSS that assesses candidate "
         "eligibility against formalised constraints and provides "
         "actionable explanations and course alternatives."),
        ("O3",
         "Evaluate DSS accuracy, consistency, response time, "
         "explanation quality, usability and performance against "
         "commercial LLMs."),
    ]
    box_w = (SLIDE_W - MARGIN_L * 2 - Inches(0.3)) / 3
    for i, (code, desc) in enumerate(objectives):
        bx = MARGIN_L + i * (box_w + Inches(0.15))
        rect(s, bx, BODY_TOP + Inches(0.5), box_w, Inches(2.5), LIGHT)
        rect(s, bx, BODY_TOP + Inches(0.5), box_w, Inches(0.42), NAVY)
        txbox(s, bx, BODY_TOP + Inches(0.52), box_w, Inches(0.38),
              code, size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        txbox(s, bx + Inches(0.08), BODY_TOP + Inches(0.95),
              box_w - Inches(0.16), Inches(2.0), desc, size=13, color=DARK)
        txbox(s, bx, BODY_TOP + Inches(2.9), box_w, Inches(0.35),
              "ACHIEVED", size=13, bold=True,
              color=GREEN, align=PP_ALIGN.CENTER)
    return s


def slide_04_system_overview(prs, n):
    s = add_slide(prs)
    header(s, "System Overview",
           "Hybrid Constraint-Based + NLP-Driven Architecture", slide_num=n)
    fig = os.path.join(FIGURES, "fig4_1_architecture.png")
    add_image(s, fig, MARGIN_L, BODY_TOP,
              SLIDE_W - MARGIN_L * 2, BODY_H - Inches(0.1))
    return s


def slide_05_implementation(prs, n):
    s = add_slide(prs)
    header(s, "Implementation Highlights",
           "4-Step Wizard + HITL NLP Workbench", slide_num=n)
    half_w = (SLIDE_W - MARGIN_L * 3) / 2
    fig_wf = os.path.join(FIGURES, "fig4_4_workflow.png")
    fig_hit = os.path.join(FIGURES, "fig4_2_hitl_composite.png")
    add_image(s, fig_wf, MARGIN_L, BODY_TOP, half_w, BODY_H)
    add_image(s, fig_hit, MARGIN_L * 2 + half_w, BODY_TOP, half_w, BODY_H)
    return s


def slide_06_exp01(prs, n):
    s = add_slide(prs)
    header(s, "EXP-01: NLP Policy Extraction",
           "Fine-tuned RoBERTa Token Classifier vs Regex Baseline", slide_num=n)
    metrics = [
        ("0.9724", "Micro F1\n(RoBERTa)", GREEN),
        ("0.9930", "Recall\n(RoBERTa)", GREEN),
        ("0.6517", "Micro F1\n(Regex Baseline)", RED),
        ("+49.2%", "Relative Gain\nin Micro F1", NAVY),
    ]
    mw = Inches(1.9)
    mh = Inches(1.1)
    for i, (val, lbl, col) in enumerate(metrics):
        metric_box(s, MARGIN_L + i * (mw + Inches(0.15)),
                   BODY_TOP, mw, mh, val, lbl, val_color=col)
    fig = os.path.join(FIGURES, "fig4_nlp_f1.png")
    add_image(s, fig, MARGIN_L, BODY_TOP + mh + Inches(0.12),
              SLIDE_W - MARGIN_L * 2, BODY_H - mh - Inches(0.15))
    return s


def slide_07_exp02_accuracy(prs, n):
    s = add_slide(prs)
    header(s, "EXP-02: Eligibility Accuracy",
           "50-Case Annotated Benchmark  |  Expert Ground Truth", slide_num=n)
    metrics = [
        ("100.0%", "Decision\nAccuracy", GREEN),
        ("0.00%", "False\nAcceptance Rate", GREEN),
        ("0.00%", "False\nRejection Rate", GREEN),
        ("50 / 50", "Cases\nCorrect", GREEN),
    ]
    mw = Inches(2.0)
    mh = Inches(1.1)
    for i, (val, lbl, col) in enumerate(metrics):
        metric_box(s, MARGIN_L + i * (mw + Inches(0.1)),
                   BODY_TOP, mw, mh, val, lbl, val_color=col)
    rows = [
        ["", "Predicted ELIGIBLE", "Predicted INELIGIBLE"],
        ["Actual ELIGIBLE", "27 (TP)", "0 (FN)"],
        ["Actual INELIGIBLE", "0 (FP)", "23 (TN)"],
    ]
    cw = [Inches(2.1), Inches(2.6), Inches(2.6)]
    simple_table(s, MARGIN_L, BODY_TOP + mh + Inches(0.18),
                 sum(cw), rows, cw, font_size=13)
    fig = os.path.join(FIGURES, "fig4_5_verdicts_composite.png")
    table_w = sum(cw)
    right_x = MARGIN_L + table_w + Inches(0.2)
    right_w = SLIDE_W - MARGIN_L * 2 - table_w - Inches(0.2)
    add_image(s, fig, right_x, BODY_TOP + mh + Inches(0.18),
              right_w, BODY_H - mh - Inches(0.2))
    return s


def slide_08_exp02_determinism(prs, n):
    s = add_slide(prs)
    header(s, "EXP-02: Decision Determinism",
           "1,000-Replication Stability Study", slide_num=n)
    metrics = [
        ("100.0%", "Determinism\nRate", GREEN),
        ("0.000", "Variance\n(sigma^2)", GREEN),
        ("1,000", "Replications\nRun", NAVY),
        ("0", "Classification\nFlips", GREEN),
    ]
    mw = Inches(2.0)
    mh = Inches(1.1)
    for i, (val, lbl, col) in enumerate(metrics):
        metric_box(s, MARGIN_L + i * (mw + Inches(0.1)),
                   BODY_TOP, mw, mh, val, lbl, val_color=col)
    rows = [
        ["Metric", "Value", "Threshold"],
        ["Determinism Rate", "100.0%", ">= 99%  PASS"],
        ["Variance (sigma^2)", "0.000", "< 0.01  PASS"],
        ["Std Deviation", "0.000", "< 0.01  PASS"],
        ["Classification Flips", "0", "0  PASS"],
    ]
    cw = [Inches(3.0), Inches(1.8), Inches(2.0)]
    simple_table(s, MARGIN_L, BODY_TOP + mh + Inches(0.18),
                 sum(cw), rows, cw, font_size=13)
    fig = os.path.join(FIGURES, "fig4_7_provenance_drawer.png")
    table_w = sum(cw)
    right_x = MARGIN_L + table_w + Inches(0.2)
    right_w = SLIDE_W - MARGIN_L * 2 - table_w - Inches(0.2)
    add_image(s, fig, right_x, BODY_TOP + mh + Inches(0.18),
              right_w, BODY_H - mh - Inches(0.2))
    return s


def slide_09_exp03(prs, n):
    s = add_slide(prs)
    header(s, "EXP-03: Course Recommendation",
           "23 Ineligible Candidates  |  Alternative Pathway Engine", slide_num=n)
    metrics = [
        ("100.0%", "Internal\nFeasibility", GREEN),
        ("0.00%", "Discipline\nContamination", GREEN),
        ("23 / 23", "Candidates\nWith Alternatives", GREEN),
        (">= 1", "Alternatives\nper Candidate", GREEN),
    ]
    mw = Inches(2.0)
    mh = Inches(1.1)
    for i, (val, lbl, col) in enumerate(metrics):
        metric_box(s, MARGIN_L + i * (mw + Inches(0.1)),
                   BODY_TOP, mw, mh, val, lbl, val_color=col)
    fig = os.path.join(FIGURES, "fig4_6_recommendations.png")
    add_image(s, fig, MARGIN_L, BODY_TOP + mh + Inches(0.12),
              SLIDE_W - MARGIN_L * 2, BODY_H - mh - Inches(0.15))
    return s


def slide_10_exp04(prs, n):
    s = add_slide(prs)
    header(s, "EXP-04: Response Latency & Performance",
           "FOL Engine + In-Process REST API Benchmarks", slide_num=n)
    metrics = [
        ("26.7 us", "FOL Engine\nMean Latency", GREEN),
        ("12.39 ms", "API Mean\nResponse Time", GREEN),
        ("16.75 ms", "API P99\nLatency", GREEN),
        ("< 50 ms", "Target\nThreshold  PASS", GREEN),
    ]
    mw = Inches(2.0)
    mh = Inches(1.1)
    for i, (val, lbl, col) in enumerate(metrics):
        metric_box(s, MARGIN_L + i * (mw + Inches(0.1)),
                   BODY_TOP, mw, mh, val, lbl, val_color=col)
    rows = [
        ["Measurement", "Min", "Mean", "P95", "P99", "Max"],
        ["FOL Engine (us)", "19.1", "26.7", "34.2", "38.5", "52.0"],
        ["In-Process API (ms)", "7.3", "12.39", "15.1", "16.75", "21.4"],
    ]
    cw = [Inches(2.6), Inches(1.1), Inches(1.1), Inches(1.1),
          Inches(1.1), Inches(1.1)]
    simple_table(s, MARGIN_L, BODY_TOP + mh + Inches(0.18),
                 sum(cw), rows, cw, font_size=12)
    bullet_lines(
        s, MARGIN_L, BODY_TOP + mh + Inches(0.18) + Inches(1.1),
        SLIDE_W - MARGIN_L * 2, Inches(0.9),
        [
            "FOL engine operates 3-4 orders of magnitude faster "
            "than the UI rendering budget.",
            "In-process API consistently meets the 50 ms "
            "human-perceptible delay threshold.",
        ],
        size=13
    )
    return s


def slide_11_exp05(prs, n):
    s = add_slide(prs)
    header(s, "EXP-05: Comparison with Commercial LLMs",
           "25-Case Subset  |  ChatGPT vs Gemini vs DSS", slide_num=n)
    metrics = [
        ("100.0%", "DSS\nAccuracy", GREEN),
        ("76.0%", "ChatGPT\nAccuracy", ORANGE),
        ("72.0%", "Gemini\nAccuracy", RED),
        ("0.00%", "DSS\nFalse Acceptance Rate", GREEN),
    ]
    mw = Inches(2.0)
    mh = Inches(1.1)
    for i, (val, lbl, col) in enumerate(metrics):
        metric_box(s, MARGIN_L + i * (mw + Inches(0.1)),
                   BODY_TOP, mw, mh, val, lbl, val_color=col)
    fig = os.path.join(FIGURES, "fig4_llm_comparison.png")
    add_image(s, fig, MARGIN_L, BODY_TOP + mh + Inches(0.12),
              Inches(5.5), BODY_H - mh - Inches(0.12))
    rows = [
        ["System", "Accuracy", "FAR", "Consistency"],
        ["DSS", "100.0%", "0.00%", "100.0%"],
        ["ChatGPT", "76.0%", "22.0%", "84.0%"],
        ["Gemini", "72.0%", "28.0%", "80.0%"],
    ]
    cw = [Inches(1.5), Inches(1.2), Inches(1.0), Inches(1.4)]
    simple_table(s, MARGIN_L + Inches(5.65),
                 BODY_TOP + mh + Inches(0.12),
                 sum(cw), rows, cw, font_size=12)
    return s


def slide_12_exp06_usability(prs, n):
    s = add_slide(prs)
    header(s, "EXP-06: Automated Usability Evaluation",
           "51 Persona-Based Browser Interactions  |  Task Completion Analysis",
           slide_num=n)
    metrics = [
        ("100.0%", "Task\nCompletion Rate", GREEN),
        ("51", "Browser\nInteraction Runs", NAVY),
        ("6", "Simulated\nPersonas", NAVY),
        ("0", "Critical\nUsability Failures", GREEN),
    ]
    mw = Inches(2.0)
    mh = Inches(1.1)
    for i, (val, lbl, col) in enumerate(metrics):
        metric_box(s, MARGIN_L + i * (mw + Inches(0.1)),
                   BODY_TOP, mw, mh, val, lbl, val_color=col)
    fig = os.path.join(FIGURES, "fig4_12_tasks_composite.png")
    add_image(s, fig, MARGIN_L, BODY_TOP + mh + Inches(0.12),
              SLIDE_W - MARGIN_L * 2, BODY_H - mh - Inches(0.12))
    return s


def slide_13_exp06_sus_tam(prs, n):
    s = add_slide(prs)
    header(s, "EXP-06: SUS & TAM Results",
           "System Usability Scale  |  Technology Acceptance Model", slide_num=n)
    metrics = [
        ("88.44", "Mean SUS\nScore / 100", GREEN),
        ("A+", "SUS\nGrade", GREEN),
        ("5.00/5", "TAM Behavioural\nIntent (BI)", GREEN),
        ("4.84/5", "TAM Perceived\nUsefulness (PU)", GREEN),
    ]
    mw = Inches(2.0)
    mh = Inches(1.1)
    for i, (val, lbl, col) in enumerate(metrics):
        metric_box(s, MARGIN_L + i * (mw + Inches(0.1)),
                   BODY_TOP, mw, mh, val, lbl, val_color=col)
    half_w = (SLIDE_W - MARGIN_L * 3) / 2
    fig_sus = os.path.join(FIGURES, "fig4_sus_distribution.png")
    fig_tam = os.path.join(FIGURES, "fig4_tam_constructs.png")
    add_image(s, fig_sus, MARGIN_L,
              BODY_TOP + mh + Inches(0.12), half_w,
              BODY_H - mh - Inches(0.12))
    add_image(s, fig_tam, MARGIN_L * 2 + half_w,
              BODY_TOP + mh + Inches(0.12), half_w,
              BODY_H - mh - Inches(0.12))
    return s


def slide_14_discussion(prs, n):
    s = add_slide(prs)
    header(s, "Discussion of Findings",
           "Linking Results to Research Objectives", slide_num=n)
    discussions = [
        (
            "O1 -- NLP Extraction",
            "RoBERTa fine-tuning achieved Micro F1 = 0.9724, a 49.2% improvement over "
            "regex baselines, confirming that transformer-based extraction is superior "
            "for semi-structured policy text."
        ),
        (
            "O2 -- Eligibility DSS",
            "100% decision accuracy and 0% error rates across 50 benchmark cases, with "
            "perfect determinism across 1,000 replications, demonstrating that the FOL "
            "constraint engine is both accurate and reliable."
        ),
        (
            "O3 -- Evaluation",
            "The DSS outperformed ChatGPT (+24pp) and Gemini (+28pp) in accuracy with "
            "0% FAR. EXP-06 usability confirmed SUS = 88.44 (Grade A+) and TAM BI = "
            "5.00, indicating strong user acceptance."
        ),
    ]
    cur_y = BODY_TOP
    for title, body in discussions:
        txbox(s, MARGIN_L, cur_y, SLIDE_W - MARGIN_L * 2, Inches(0.37),
              title, size=14, bold=True, color=NAVY)
        cur_y += Inches(0.37)
        txbox(s, MARGIN_L + Inches(0.2), cur_y,
              SLIDE_W - MARGIN_L * 2 - Inches(0.2), Inches(0.65),
              body, size=12, color=DARK)
        cur_y += Inches(0.68)
    return s


def slide_15_limitations(prs, n):
    s = add_slide(prs)
    header(s, "Limitations", slide_num=n)
    items = [
        ("Policy corpus scope: University of Ibadan / JAMB brochure only; "
         "generalisation to other institutions requires retraining."),
        ("Benchmark scale: 50 annotated cases sufficiently powered for the "
         "study scope; larger-scale validation would further strengthen "
         "confidence intervals."),
        ("LLM comparison: EXP-05 used 25-case subset; GPT-4 and Gemini "
         "model versions are not guaranteed consistent across API versions."),
        ("Usability: EXP-06 used simulated personas, not recruited human "
         "participants; results cannot substitute for a formal IRB-approved "
         "user study."),
        ("Single-language: NLP pipeline trained on English policy text; "
         "Nigerian-language admissions material not addressed."),
        ("Deployment: System validated in a controlled local environment; "
         "production scalability under real admission-season load not benchmarked."),
    ]
    bullet_lines(s, MARGIN_L, BODY_TOP,
                 SLIDE_W - MARGIN_L * 2, BODY_H, items, size=14)
    return s


def slide_16_contribution(prs, n):
    s = add_slide(prs)
    header(s, "Contribution to Knowledge", slide_num=n)
    contributions = [
        (
            "C1 -- Hybrid DSS Architecture",
            "First documented hybrid combination of FOL constraint reasoning and "
            "transformer-based NLP for the Nigerian university admission domain, "
            "achieving deterministic eligibility decisions with full provenance audit trails."
        ),
        (
            "C2 -- NLP Admission-Policy Extraction Pipeline",
            "A reproducible fine-tuned RoBERTa token-classification pipeline for "
            "structured extraction from JAMB brochures (Micro F1 = 0.9724), "
            "with an open HITL annotation workbench."
        ),
        (
            "C3 -- Empirical LLM Benchmarking",
            "Controlled comparative evaluation showing commercial LLMs (ChatGPT 76%, "
            "Gemini 72%) are substantially inferior to a domain-specific symbolic "
            "reasoner (100%) on constrained admission decisions."
        ),
        (
            "C4 -- Automated Usability Evidence Framework",
            "Persona-driven Playwright browser automation methodology for DSS interface "
            "evaluation, producing replicable interaction logs without recruiting "
            "human participants."
        ),
    ]
    cur_y = BODY_TOP
    bh = (BODY_H - Inches(0.1)) / len(contributions)
    for title, body in contributions:
        rect(s, MARGIN_L, cur_y,
             Inches(0.08), bh - Inches(0.08), GOLD)
        txbox(s, MARGIN_L + Inches(0.18), cur_y,
              SLIDE_W - MARGIN_L * 2 - Inches(0.18), Inches(0.36),
              title, size=14, bold=True, color=NAVY)
        txbox(s, MARGIN_L + Inches(0.18), cur_y + Inches(0.34),
              SLIDE_W - MARGIN_L * 2 - Inches(0.18), bh - Inches(0.4),
              body, size=12, color=DARK)
        cur_y += bh
    return s


def slide_17_conclusion(prs, n):
    s = add_slide(prs)
    header(s, "Conclusion", slide_num=n)
    txbox(s, MARGIN_L, BODY_TOP,
          SLIDE_W - MARGIN_L * 2, Inches(0.55),
          "All three research objectives were fully achieved:",
          size=15, bold=True, color=NAVY)
    rows = [
        ["Objective", "Key Result", "Status"],
        ["O1 -- NLP Extraction",
         "RoBERTa Micro F1 = 0.9724 (+49.2% vs baseline)", "ACHIEVED"],
        ["O2 -- Eligibility DSS",
         "100% accuracy, 0% FAR/FRR, 100% determinism", "ACHIEVED"],
        ["O3 -- Evaluation",
         "DSS +24pp vs ChatGPT; SUS = 88.44 (Grade A+)", "ACHIEVED"],
    ]
    cw = [Inches(2.5), Inches(5.0), Inches(1.6)]
    simple_table(s, MARGIN_L, BODY_TOP + Inches(0.6),
                 sum(cw), rows, cw, font_size=13)
    txbox(s, MARGIN_L, BODY_TOP + Inches(2.0),
          SLIDE_W - MARGIN_L * 2, Inches(1.2),
          ("This research demonstrates that a hybridised, formally-grounded DSS "
           "can surpass general-purpose commercial LLMs on structured decision tasks "
           "while remaining usable, explainable, and extensible -- providing a "
           "replicable template for AI-assisted admission policy reasoning "
           "in Nigerian higher education."),
          size=13, color=DARK)
    return s


def slide_18_thanks(prs, n):
    s = add_slide(prs)
    rect(s, 0, 0, SLIDE_W, SLIDE_H, NAVY)
    rect(s, 0, Inches(2.4), SLIDE_W, Inches(0.07), GOLD)
    txbox(s, MARGIN_L, Inches(0.8),
          SLIDE_W - MARGIN_L * 2, Inches(1.5),
          "THANK YOU\nFOR LISTENING",
          size=36, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    txbox(s, MARGIN_L, Inches(2.55),
          SLIDE_W - MARGIN_L * 2, Inches(0.55),
          "Questions & Discussion",
          size=22, bold=False, color=GOLD, align=PP_ALIGN.CENTER)
    txbox(s, MARGIN_L, Inches(3.3),
          SLIDE_W - MARGIN_L * 2, Inches(0.42),
          f"{CANDIDATE}  |  Matric No: {MATRIC}",
          size=14, color=WHITE, align=PP_ALIGN.CENTER)
    txbox(s, MARGIN_L, Inches(3.75),
          SLIDE_W - MARGIN_L * 2, Inches(0.38),
          f"{DEGREE}  |  {UNIVERSITY}",
          size=12, color=WHITE, align=PP_ALIGN.CENTER)
    return s


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    out_dir = (
        "/Users/ayonbamigbe/Documents/MSC_SW/DIssertation/"
        "my work/DSS_implementation/docs/dissertation/final"
    )
    out_path = os.path.join(
        out_dir,
        "Daramola_Ayobami_Results_Defense_Presentation.pptx"
    )
    os.makedirs(out_dir, exist_ok=True)

    prs = new_prs()

    print("Building slides...")
    slide_01_title(prs)
    print("  Slide  1: Title")
    slide_02_outline(prs, 2)
    print("  Slide  2: Outline")
    slide_03_objectives(prs, 3)
    print("  Slide  3: Objectives")
    slide_04_system_overview(prs, 4)
    print("  Slide  4: System Overview")
    slide_05_implementation(prs, 5)
    print("  Slide  5: Implementation")
    slide_06_exp01(prs, 6)
    print("  Slide  6: EXP-01 NLP")
    slide_07_exp02_accuracy(prs, 7)
    print("  Slide  7: EXP-02 Accuracy")
    slide_08_exp02_determinism(prs, 8)
    print("  Slide  8: EXP-02 Determinism")
    slide_09_exp03(prs, 9)
    print("  Slide  9: EXP-03 Recommendations")
    slide_10_exp04(prs, 10)
    print("  Slide 10: EXP-04 Latency")
    slide_11_exp05(prs, 11)
    print("  Slide 11: EXP-05 LLM Comparison")
    slide_12_exp06_usability(prs, 12)
    print("  Slide 12: EXP-06 Usability")
    slide_13_exp06_sus_tam(prs, 13)
    print("  Slide 13: EXP-06 SUS & TAM")
    slide_14_discussion(prs, 14)
    print("  Slide 14: Discussion")
    slide_15_limitations(prs, 15)
    print("  Slide 15: Limitations")
    slide_16_contribution(prs, 16)
    print("  Slide 16: Contribution to Knowledge")
    slide_17_conclusion(prs, 17)
    print("  Slide 17: Conclusion")
    slide_18_thanks(prs, 18)
    print("  Slide 18: Thank You")

    prs.save(out_path)
    size_kb = os.path.getsize(out_path) // 1024
    print(f"\nSaved: {out_path}")
    print(f"   Total slides: {len(prs.slides)}")
    print(f"   File size: {size_kb} KB")


if __name__ == "__main__":
    main()
