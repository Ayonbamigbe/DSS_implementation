#!/usr/bin/env python3
"""
Generate publication-quality composite figure panels for Chapter Four.
Uses intelligent viewport cropping to display actual device viewports.
"""

import os
from PIL import Image, ImageDraw, ImageFont

FIG_DIR = os.path.abspath("docs/dissertation/final/figures")
os.makedirs(FIG_DIR, exist_ok=True)


def get_font(size=20):
    try:
        return ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", size)
    except Exception:
        try:
            return ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", size)
        except Exception:
            return ImageFont.load_default()


def crop_viewport(im, target_aspect=16 / 10, max_h_ratio=1.0):
    """Crops full-page scroll captures down to the visible viewport."""
    w, h = im.size
    target_h = int(w / target_aspect)
    crop_h = min(h, target_h, int(h * max_h_ratio))
    return im.crop((0, 0, w, crop_h))


def create_side_by_side(img1_path, label1, img2_path, label2, out_path, crop_h1=1000, crop_h2=1000, max_w=1800):
    im1 = Image.open(img1_path)
    im2 = Image.open(img2_path)

    # Crop to top visible region if tall
    if im1.height > crop_h1:
        im1 = im1.crop((0, 0, im1.width, crop_h1))
    if im2.height > crop_h2:
        im2 = im2.crop((0, 0, im2.width, crop_h2))

    target_h = min(im1.height, im2.height, 700)
    w1 = int(im1.width * (target_h / im1.height))
    w2 = int(im2.width * (target_h / im2.height))
    im1_r = im1.resize((w1, target_h), Image.Resampling.LANCZOS)
    im2_r = im2.resize((w2, target_h), Image.Resampling.LANCZOS)

    header_h = 42
    gap = 14
    total_w = w1 + w2 + gap * 3
    total_h = target_h + header_h + gap * 2

    comp = Image.new("RGB", (total_w, total_h), (255, 255, 255))
    draw = ImageDraw.Draw(comp)
    font = get_font(18)

    comp.paste(im1_r, (gap, header_h + gap))
    draw.text((gap + 8, gap + 8), label1, fill=(20, 40, 80), font=font)
    draw.rectangle([gap, header_h + gap, gap + w1, header_h + gap + target_h], outline=(200, 200, 200), width=1)

    comp.paste(im2_r, (gap * 2 + w1, header_h + gap))
    draw.text((gap * 2 + w1 + 8, gap + 8), label2, fill=(20, 40, 80), font=font)
    draw.rectangle(
        [gap * 2 + w1, header_h + gap, gap * 2 + w1 + w2, header_h + gap + target_h], outline=(200, 200, 200), width=1
    )

    if total_w > max_w:
        ratio = max_w / total_w
        comp = comp.resize((max_w, int(total_h * ratio)), Image.Resampling.LANCZOS)

    comp.save(out_path, quality=95)
    print(f"Created: {out_path} ({comp.size})")


def create_3_row_composite(p1, l1, p2, l2, p3, l3, out_path, crop_heights=(1000, 1000, 1000), target_h=550):
    im1 = Image.open(p1)
    im2 = Image.open(p2)
    im3 = Image.open(p3)

    if im1.height > crop_heights[0]:
        im1 = im1.crop((0, 0, im1.width, crop_heights[0]))
    if im2.height > crop_heights[1]:
        im2 = im2.crop((0, 0, im2.width, crop_heights[1]))
    if im3.height > crop_heights[2]:
        im3 = im3.crop((0, 0, im3.width, crop_heights[2]))

    w1 = int(im1.width * (target_h / im1.height))
    w2 = int(im2.width * (target_h / im2.height))
    w3 = int(im3.width * (target_h / im3.height))

    im1_r = im1.resize((w1, target_h), Image.Resampling.LANCZOS)
    im2_r = im2.resize((w2, target_h), Image.Resampling.LANCZOS)
    im3_r = im3.resize((w3, target_h), Image.Resampling.LANCZOS)

    header_h = 38
    gap = 12
    total_w = w1 + w2 + w3 + gap * 4
    total_h = target_h + header_h + gap * 2

    comp = Image.new("RGB", (total_w, total_h), (255, 255, 255))
    draw = ImageDraw.Draw(comp)
    font = get_font(16)

    comp.paste(im1_r, (gap, header_h + gap))
    draw.text((gap + 6, gap + 6), l1, fill=(20, 40, 80), font=font)
    draw.rectangle([gap, header_h + gap, gap + w1, header_h + gap + target_h], outline=(200, 200, 200), width=1)

    comp.paste(im2_r, (gap * 2 + w1, header_h + gap))
    draw.text((gap * 2 + w1 + 6, gap + 6), l2, fill=(20, 40, 80), font=font)
    draw.rectangle(
        [gap * 2 + w1, header_h + gap, gap * 2 + w1 + w2, header_h + gap + target_h], outline=(200, 200, 200), width=1
    )

    comp.paste(im3_r, (gap * 3 + w1 + w2, header_h + gap))
    draw.text((gap * 3 + w1 + w2 + 6, gap + 6), l3, fill=(20, 40, 80), font=font)
    draw.rectangle(
        [gap * 3 + w1 + w2, header_h + gap, gap * 3 + w1 + w2 + w3, header_h + gap + target_h],
        outline=(200, 200, 200),
        width=1,
    )

    comp.save(out_path, quality=95)
    print(f"Created: {out_path} ({comp.size})")


def create_grid_2x2(p1, l1, p2, l2, p3, l3, p4, l4, out_path, cell_w=850, cell_h=520, crop_h=1000):
    header_h = 35
    gap = 14
    total_w = cell_w * 2 + gap * 3
    total_h = (cell_h + header_h) * 2 + gap * 3

    comp = Image.new("RGB", (total_w, total_h), (255, 255, 255))
    draw = ImageDraw.Draw(comp)
    font = get_font(16)

    items = [
        (p1, l1, gap, gap),
        (p2, l2, gap * 2 + cell_w, gap),
        (p3, l3, gap, gap * 2 + cell_h + header_h),
        (p4, l4, gap * 2 + cell_w, gap * 2 + cell_h + header_h),
    ]

    for path, label, x, y in items:
        im = Image.open(path)
        if im.height > crop_h:
            im = im.crop((0, 0, im.width, crop_h))
        im_res = im.resize((cell_w, cell_h), Image.Resampling.LANCZOS)
        comp.paste(im_res, (x, y + header_h))
        draw.text((x + 8, y + 6), label, fill=(20, 40, 80), font=font)
        draw.rectangle([x, y + header_h, x + cell_w, y + header_h + cell_h], outline=(200, 200, 200), width=1)

    comp.save(out_path, quality=95)
    print(f"Created: {out_path} ({comp.size})")


if __name__ == "__main__":
    # Figure 4.2: HITL Review Queue & Modal
    create_side_by_side(
        "docs/chapter4/screenshots/02_hitl_workbench_queue.png",
        "(a) Policy Review Queue (Pending Verification)",
        "docs/chapter4/screenshots/03_hitl_edit_approve_modal.png",
        "(b) Rule Verification & Source Attestation Modal",
        os.path.join(FIG_DIR, "fig4_2_hitl_composite.png"),
        crop_h1=950,
        crop_h2=950,
    )

    # Figure 4.5: Tri-State Verdict Cards (Eligible, Ineligible, Indeterminate)
    create_3_row_composite(
        "data/experiments/exp06_usability/screenshots/RUN_002_P01_T02_des_R1.png",
        "(a) Eligible Verdict (Green)",
        "data/experiments/exp06_usability/screenshots/RUN_010_P03_T04_des_R1.png",
        "(b) Requirements Not Met (Red)",
        "data/experiments/exp06_usability/screenshots/reconciled_T05_indeterminate_verdict.png",
        "(c) Additional Info Required (Amber)",
        os.path.join(FIG_DIR, "fig4_5_verdicts_composite.png"),
        crop_heights=(900, 900, 900),
        target_h=550,
    )

    # Figure 4.9: Commercial LLM Comparative Browser Sessions
    create_side_by_side(
        "data/experiments/exp05_verified_v2/screenshots/chatgpt_CASE_010.png",
        "(a) ChatGPT Web Session (Case 010: False Acceptance)",
        "data/experiments/exp05_verified_v2/screenshots/gemini_CASE_020.png",
        "(b) Google Gemini Web Session (Case 020: Fabricated Waiver)",
        os.path.join(FIG_DIR, "fig4_9_llm_composite.png"),
        crop_h1=850,
        crop_h2=850,
    )

    # Figure 4.12: EXP-06 Targeted Task Reconciliations
    create_grid_2x2(
        "data/experiments/exp06_usability/screenshots/reconciled_T05_indeterminate_verdict.png",
        "(a) Reconciled T05: Epistemic Uncertainty & Policy Notice",
        "data/experiments/exp06_usability/screenshots/reconciled_T10_keyboard_navigation.png",
        "(b) Reconciled T10: Pointer-Free Keyboard Navigation",
        "data/experiments/exp06_usability/screenshots/reconciled_T12_network_failure.png",
        "(c) Reconciled T12: Intercepted Network Failure Alert",
        "data/experiments/exp06_usability/screenshots/reconciled_T12_recovery_success.png",
        "(d) Reconciled T12: Successful Retry & Verdict Recovery",
        os.path.join(FIG_DIR, "fig4_12_tasks_composite.png"),
        cell_w=750,
        cell_h=450,
        crop_h=900,
    )

    # Figure 4.13: Cross-Device Responsive Layouts
    create_3_row_composite(
        "data/experiments/exp06_usability/screenshots/RUN_023_P05_T02_tab_R1.png",
        "(a) Tablet Portrait (768x1024)",
        "data/experiments/exp06_usability/screenshots/RUN_025_P05_T04_mob_R1.png",
        "(b) Modern Mobile (390x844)",
        "data/experiments/exp06_usability/screenshots/RUN_033_P06_T02_sma_R1.png",
        "(c) Small Mobile (320x568)",
        os.path.join(FIG_DIR, "fig4_13_responsive_composite.png"),
        crop_heights=(1024, 844, 568),
        target_h=650,
    )

    print("All composite panels regenerated successfully.")
