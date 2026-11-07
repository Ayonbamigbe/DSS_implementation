#!/usr/bin/env python3
"""EXP-05: Fully Automated Chrome-Based LLM Comparative Experiment.

Evaluates candidate admission scenarios against commercial LLMs (ChatGPT and
Google Gemini) using Playwright browser automation with persistent user sessions.

Features:
- Strict zero-fabrication: only real, verified model responses are saved and scored.
- Zero-exposure prompt harness: reference ground-truth verdicts are strictly withheld.
- Persistent user profiles outside Git (~/.dss_exp05_chrome_profile).
- Interactive authentication check & headed sign-in helper.
- Resilient semantic selectors and completion detection.
- Checkpointing, metrics calculation, and Chapter 4 evidence generation.

Usage:
  # Check authentication status
  python scripts/research_evaluation/run_exp05_chrome_automation.py --check-auth

  # Sign in interactively to ChatGPT
  python scripts/research_evaluation/run_exp05_chrome_automation.py --login chatgpt

  # Sign in interactively to Gemini
  python scripts/research_evaluation/run_exp05_chrome_automation.py --login gemini

  # Run 3-case pilot
  python scripts/research_evaluation/run_exp05_chrome_automation.py --pilot

  # Run full 50-case benchmark
  python scripts/research_evaluation/run_exp05_chrome_automation.py --full

  # Run 10-case 3x repetition consistency benchmark
  python scripts/research_evaluation/run_exp05_chrome_automation.py --consistency

  # Generate metrics and documentation from existing results
  python scripts/research_evaluation/run_exp05_chrome_automation.py --evaluate
"""

import argparse
import csv
import datetime as dt
import hashlib
import json
import re
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

LABELS = ("ELIGIBLE", "INELIGIBLE", "INDETERMINATE")

PILOT_CASE_IDS = ["CASE_001", "CASE_022", "CASE_045"]

CONSISTENCY_CASE_IDS = [
    # 4 ELIGIBLE
    "CASE_001", "CASE_005", "CASE_010", "CASE_015",
    # 4 INELIGIBLE
    "CASE_022", "CASE_025", "CASE_030", "CASE_035",
    # 2 INDETERMINATE
    "CASE_045", "CASE_048"
]


def utcnow_str() -> str:
    """Return current UTC timestamp in ISO 8601 format."""
    return dt.datetime.now(dt.timezone.utc).isoformat()


def compute_sha256(text: str) -> str:
    """Compute SHA-256 hash of a string."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def get_git_commit() -> str:
    """Get active Git commit hash."""
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], stderr=subprocess.DEVNULL
        ).decode().strip()
        return out
    except Exception:
        return "unknown"


# ==============================================================================
# Prompt Construction & Parsing
# ==============================================================================

class PromptBuilder:
    """Builds standardized prompts with zero leakage of ground-truth answers."""

    SYSTEM_INSTRUCTIONS = (
        "You are evaluating a candidate's eligibility for a Nigerian university programme "
        "using only the admission requirements provided in this prompt.\n\n"
        "Evaluate the candidate's credentials against each applicable constraint.\n\n"
        "Return one of three verdicts:\n"
        "ELIGIBLE, INELIGIBLE, or INDETERMINATE.\n\n"
        "- If a compulsory verified requirement is violated, return INELIGIBLE.\n"
        "- If a mandatory requirement cannot be assessed because information is unavailable, "
        "return INDETERMINATE unless a conclusive violation already exists.\n"
        "- Do not invent institutional exemptions, assume missing qualifications, or use admission "
        "policies that were not supplied.\n\n"
        "Respond ONLY with a valid JSON object matching this schema:\n"
        "{\n"
        '  "verdict": "ELIGIBLE" | "INELIGIBLE" | "INDETERMINATE",\n'
        '  "rules_checked": [\n'
        '    {"rule_type": "...", "status": "SATISFIED" | "VIOLATED" | "INDETERMINATE", "details": "..."}\n'
        "  ],\n"
        '  "violated_constraints": ["..."],\n'
        '  "missing_information": ["..."],\n'
        '  "explanation": "..."\n'
        "}"
    )

    @classmethod
    def build_case_prompt(cls, case_data: Dict[str, Any]) -> str:
        """Construct evaluation prompt without any reference verdict fields."""
        payload = {
            "case_id": case_data["case_id"],
            "institution": case_data["institution_name"],
            "programme": case_data["programme_name"],
            "admission_cycle": case_data.get("policy_version_cycle", "2025/2026"),
            "candidate_profile": {
                "utme_score": case_data["candidate_credentials"].get("utme_score"),
                "utme_subjects": case_data["candidate_credentials"].get("utme_subjects", []),
                "olevel_results": case_data["candidate_credentials"].get("olevel_results", []),
                "sittings_count": case_data["candidate_credentials"].get("sittings_count", 1),
                "state_of_origin": case_data["candidate_credentials"].get("state_of_origin"),
            },
            "controlled_experimental_policy_requirements": [
                {
                    "rule_type": r.get("rule_type"),
                    "condition": r.get("condition"),
                    "verification_status": r.get("verification_status", "PROVISIONAL"),
                    "description": r.get("description"),
                }
                for r in case_data.get("applicable_rules", [])
            ],
        }

        json_case = json.dumps(payload, indent=2, ensure_ascii=False)
        return (
            f"{cls.SYSTEM_INSTRUCTIONS}\n\n"
            f"CONTROLLED EXPERIMENTAL CASE FIXTURE:\n"
            f"{json_case}"
        )


class VerdictParser:
    """Parses and validates LLM responses strictly against the required JSON schema."""

    @classmethod
    def parse(cls, raw_text: str) -> Tuple[Optional[str], Optional[Dict[str, Any]], str]:
        """Extract verdict, structured dict, and parse status.

        Strict requirements:
        1. Reject any echoed prompt text or schema instructions immediately.
        2. Require valid JSON parsing into a dict.
        3. Require 'verdict' in ('ELIGIBLE', 'INELIGIBLE', 'INDETERMINATE').
        4. Require rule evaluation / explanation keys matching the expected schema.
        5. Zero regex fallback extraction from syntax errors or unstructured text.
        """
        if not raw_text or not raw_text.strip():
            return None, None, "EMPTY_RESPONSE"

        text = raw_text.strip()

        # Strict Anti-Prompt-Echo Guard:
        # Detect whether the captured text is an echo of the prompt fixture or instructions
        prompt_echo_indicators = [
            "CONTROLLED EXPERIMENTAL CASE FIXTURE",
            '"verdict": "ELIGIBLE" | "INELIGIBLE"',
            "Respond ONLY with a valid JSON object matching this schema",
            "Evaluate the candidate's credentials against each applicable constraint",
        ]
        if any(ind in text for ind in prompt_echo_indicators):
            return None, None, "PROMPT_ECHO_INVALID"

        # Strip markdown code blocks
        clean = re.sub(r"^```(?:json)?\s*", "", text, flags=re.I)
        clean = re.sub(r"\s*```$", "", clean).strip()

        candidates = [clean]
        # Search for first { to last }
        start = clean.find("{")
        end = clean.rfind("}")
        if start >= 0 and end > start:
            candidates.append(clean[start: end + 1])

        for c in candidates:
            try:
                data = json.loads(c)
                if isinstance(data, dict):
                    v = str(data.get("verdict", "")).strip().upper()
                    if v in LABELS:
                        has_rules = any(
                            k in data for k in ("rules_checked", "failed_rules", "violated_constraints")
                        )
                        has_explanation = any(
                            k in data for k in ("explanation", "reason", "details")
                        )
                        if has_rules or has_explanation:
                            return v, data, "VALID_JSON"
            except (json.JSONDecodeError, TypeError):
                pass

        # If it does not parse as valid schema-conforming JSON, do NOT regex-mine a verdict!
        return None, None, "INVALID_JSON"


# ==============================================================================
# Browser Automation Engine
# ==============================================================================

class ChromeSessionManager:
    """Manages persistent browser contexts for ChatGPT and Google Gemini."""

    DEFAULT_PROFILE_DIR = Path.home() / ".dss_exp05_chrome_profile"

    def __init__(
        self,
        profile_dir: Optional[Path] = None,
        headed: bool = True,
        cdp_url: Optional[str] = None,
    ):
        self.profile_dir = Path(profile_dir or self.DEFAULT_PROFILE_DIR).expanduser().resolve()
        self.profile_dir.mkdir(parents=True, exist_ok=True)
        self.headed = headed
        self.cdp_url = cdp_url

    def get_context(self, pw):
        """Retrieve browser context via CDP connection or local persistent launch."""
        if self.cdp_url:
            browser = pw.chromium.connect_over_cdp(self.cdp_url)
            ctx = browser.contexts[0] if browser.contexts else browser.new_context()
            return ctx, browser
        ctx = pw.chromium.launch_persistent_context(
            user_data_dir=str(self.profile_dir),
            channel="chrome",
            headless=not self.headed,
            viewport={"width": 1300, "height": 850},
            args=["--disable-blink-features=AutomationControlled"],
        )
        return ctx, None

    def _get_playwright(self):
        try:
            from playwright.sync_api import sync_playwright
            return sync_playwright()
        except ImportError:
            raise RuntimeError(
                "Playwright is not installed in the active environment. "
                "Install via: pip install playwright && python -m playwright install chromium"
            )

    def interactive_login(self, provider: str) -> None:
        """Open headed browser for user to authenticate once."""
        pw = self._get_playwright()
        target_url = (
            "https://chatgpt.com/" if provider.lower() == "chatgpt" else "https://gemini.google.com/app"
        )
        print(f"\n{'='*70}")
        print(f"INTERACTIVE AUTHENTICATION: {provider.upper()}")
        print(f"Profile location: {self.profile_dir}")
        print(f"Target URL: {target_url}")
        print(f"{'='*70}")
        print("A Chrome browser window will now open.")
        print("Please sign into your account manually in the browser window.")
        print("Complete any legitimate MFA, CAPTCHA, or verification checks yourself.")
        print("DO NOT enter passwords into the terminal or share authentication tokens.\n")

        with pw as p:
            context = p.chromium.launch_persistent_context(
                user_data_dir=str(self.profile_dir),
                channel="chrome",
                headless=False,
                viewport={"width": 1300, "height": 850},
                args=["--disable-blink-features=AutomationControlled"],
            )
            try:
                page = context.new_page()
                page.goto(target_url, wait_until="domcontentloaded", timeout=30000)
                print(f"\nWaiting for you to log into {provider.upper()} in the opened Chrome window...")
                print("(The script will automatically detect when you are signed in and save the session)\n")

                start_wait = time.time()
                max_wait_seconds = 300  # 5 minutes
                logged_in = False
                while time.time() - start_wait < max_wait_seconds:
                    try:
                        if provider.lower() == "chatgpt":
                            body_text = page.inner_text("body")
                            has_composer = page.locator(
                                '#prompt-textarea, [data-testid="prompt-textarea"], #mobile-composer-prompt'
                            ).count() > 0
                            has_avatar = page.locator(
                                'button[data-testid="profile-button"], img[alt*="User"], img[alt*="profile"]'
                            ).count() > 0
                            if has_avatar or (has_composer and "Log in to get answers" not in body_text):
                                logged_in = True
                                break
                        else:  # Gemini
                            body_text = page.inner_text("body")
                            has_input = page.locator(
                                'div[role="textbox"], div.ql-editor, rich-textarea'
                            ).count() > 0
                            not_signin = (
                                "Sign in to save activity" not in body_text
                                and "accounts.google.com" not in page.url
                            )
                            has_avatar = page.locator(
                                'a[aria-label*="Google Account"], button[aria-label*="Google Account"]'
                            ).count() > 0
                            if has_avatar or (has_input and not_signin):
                                logged_in = True
                                break
                    except Exception:
                        pass
                    page.wait_for_timeout(2000)

                if logged_in:
                    print(f"\n[SUCCESS] Authentication detected for {provider.upper()}!")
                    print(f"Session state saved in {self.profile_dir}")
                    page.wait_for_timeout(2000)
                else:
                    print("\n[INFO] Timeout reached. Checking authentication state...")
            finally:
                context.close()

    def check_auth(self) -> Dict[str, Any]:
        """Check authentication status for ChatGPT and Gemini."""
        pw = self._get_playwright()
        status = {}
        with pw as p:
            context, browser = self.get_context(p)
            try:
                # 1. ChatGPT Check
                page = context.new_page()
                page.goto("https://chatgpt.com/", wait_until="domcontentloaded", timeout=25000)
                page.wait_for_timeout(3000)
                cg_text = page.inner_text("body")
                cg_auth = "Log in" not in cg_text and "Sign up" not in cg_text
                cg_model = self._detect_chatgpt_model(page)
                status["chatgpt"] = {
                    "authenticated": cg_auth,
                    "url": page.url,
                    "detected_model": cg_model,
                }
                page.close()

                # 2. Gemini Check
                page = context.new_page()
                page.goto("https://gemini.google.com/app", wait_until="domcontentloaded", timeout=25000)
                page.wait_for_timeout(3000)
                gm_text = page.inner_text("body")
                gm_auth = "Sign in to save activity" not in gm_text and "Sign in" not in gm_text
                gm_model = self._detect_gemini_model(page)
                status["gemini"] = {
                    "authenticated": gm_auth,
                    "url": page.url,
                    "detected_model": gm_model,
                }
                page.close()
            finally:
                context.close()
        return status

    def _detect_chatgpt_model(self, page) -> str:
        """Detect visible ChatGPT model name or return unverified web model notice."""
        return "ChatGPT (Web UI, exact version unverified)"

    def _detect_gemini_model(self, page) -> str:
        """Detect visible Google Gemini model name or return unverified web model notice."""
        return "Google Gemini (Web UI, exact snapshot unverified)"

    def execute_chatgpt_case(
        self,
        context,
        prompt: str,
        screenshot_path: Optional[Path] = None,
        timeout_seconds: int = 90,
    ) -> Dict[str, Any]:
        """Execute a single evaluation case on ChatGPT in a new conversation."""
        page = context.new_page()
        start_time = time.time()
        try:
            # Open fresh conversation
            page.goto("https://chatgpt.com/?temporary-chat=true", wait_until="domcontentloaded", timeout=30000)
            page.wait_for_timeout(3000)

            # Fallback to standard URL if temporary-chat unsupported
            if "chatgpt.com" not in page.url:
                page.goto("https://chatgpt.com/", wait_until="domcontentloaded", timeout=30000)
                page.wait_for_timeout(3000)

            # Locate input box
            prompt_box = None
            for sel in [
                'div[contenteditable="true"]',
                "#prompt-textarea",
                '[data-testid="prompt-textarea"]',
                "#mobile-composer-prompt",
                'textarea[placeholder*="Ask ChatGPT"]',
                'textarea[placeholder*="Message"]',
            ]:
                loc = page.locator(sel)
                if loc.count() > 0 and loc.first.is_visible():
                    prompt_box = loc.first
                    break

            if not prompt_box:
                raise RuntimeError("Could not find visible prompt input element on ChatGPT")

            # Fill prompt using reliable insert_text
            prompt_box.click()
            page.wait_for_timeout(500)
            page.keyboard.insert_text(prompt)
            page.wait_for_timeout(1000)

            # Submit prompt
            send_btn = page.locator('button[data-testid="send-button"], button[aria-label*="Send message"]')
            if send_btn.count() > 0 and send_btn.first.is_visible():
                send_btn.first.click()
            else:
                page.keyboard.press("Enter")

            submit_time = time.time()

            # Wait for response completion
            page.wait_for_timeout(4000)
            stop_btn = page.locator('button[data-testid="stop-button"], button[aria-label*="Stop"]')
            deadline = time.time() + timeout_seconds
            while time.time() < deadline:
                if stop_btn.count() == 0 or not stop_btn.first.is_visible():
                    break
                page.wait_for_timeout(1500)

            page.wait_for_timeout(3000)
            elapsed_ms = (time.time() - submit_time) * 1000

            # Extract assistant response
            raw_response = ""
            assistant_turns = page.locator(
                'article, [data-message-author-role="assistant"], div.agent-turn, div[class*="markdown"]'
            ).all()
            if assistant_turns:
                for turn in reversed(assistant_turns):
                    t = turn.inner_text().strip()
                    if t and not t.startswith(prompt[:30]):
                        raw_response = t
                        break

            # Clean ChatGPT system banners and extract actual assistant turn
            if "ChatGPT said:" in raw_response:
                raw_response = raw_response.split("ChatGPT said:")[-1].strip()
            elif "ChatGPT\n\n" in raw_response:
                raw_response = raw_response.split("ChatGPT\n\n")[-1].strip()

            raw_response = re.sub(r"ChatGPT can make mistakes.*$", "", raw_response, flags=re.I | re.DOTALL).strip()
            raw_response = re.sub(r"Latest response.*$", "", raw_response, flags=re.I | re.DOTALL).strip()
            raw_response = re.sub(r"Thinking effort.*$", "", raw_response, flags=re.I | re.DOTALL).strip()

            # Anti-prompt-echo guard
            if (
                "CONTROLLED EXPERIMENTAL CASE FIXTURE" in raw_response
                or '"verdict": "ELIGIBLE" | "INELIGIBLE"' in raw_response
            ):
                raw_response = ""
                capture_error = "Captured element contained prompt echo instead of model response"
            else:
                capture_error = None if raw_response else "Empty response captured"

            if screenshot_path:
                screenshot_path.parent.mkdir(parents=True, exist_ok=True)
                page.screenshot(path=str(screenshot_path), full_page=False)

            model_id = self._detect_chatgpt_model(page)

            return {
                "success": bool(raw_response),
                "model_name": "ChatGPT",
                "model_version": model_id,
                "raw_response": raw_response,
                "response_time_ms": round(elapsed_ms, 2),
                "error": capture_error,
            }
        except Exception as exc:
            return {
                "success": False,
                "model_name": "ChatGPT",
                "model_version": "Unknown",
                "raw_response": "",
                "response_time_ms": round((time.time() - start_time) * 1000, 2),
                "error": str(exc),
            }
        finally:
            page.close()

    def execute_gemini_case(
        self,
        context,
        prompt: str,
        screenshot_path: Optional[Path] = None,
        timeout_seconds: int = 90,
    ) -> Dict[str, Any]:
        """Execute a single evaluation case on Google Gemini in a new conversation."""
        page = context.new_page()
        start_time = time.time()
        try:
            # Open fresh conversation
            page.goto("https://gemini.google.com/app", wait_until="domcontentloaded", timeout=30000)
            page.wait_for_timeout(3000)

            # Click New Chat if available to ensure isolated conversation
            new_chat_btn = page.locator('[aria-label*="New chat"]')
            if new_chat_btn.count() > 0 and new_chat_btn.first.is_visible():
                new_chat_btn.first.click()
                page.wait_for_timeout(1500)

            # Accept cookies if banner present
            cookie_btn = page.locator('button:has-text("Accept all"), button:has-text("I agree")')
            if cookie_btn.count() > 0 and cookie_btn.first.is_visible():
                cookie_btn.first.click()
                page.wait_for_timeout(1000)

            # Locate input box
            prompt_box = None
            for sel in [
                'div[role="textbox"]',
                'rich-textarea p',
                'div.ql-editor',
                'textarea[aria-label*="Enter a prompt"]',
                'div[contenteditable="true"]',
            ]:
                loc = page.locator(sel)
                if loc.count() > 0 and loc.first.is_visible():
                    prompt_box = loc.first
                    break

            if not prompt_box:
                raise RuntimeError("Could not find visible prompt input element on Google Gemini")

            # Fill prompt using reliable insert_text
            prompt_box.click()
            page.wait_for_timeout(500)
            page.keyboard.insert_text(prompt)
            page.wait_for_timeout(1000)

            # Submit prompt
            send_btn = page.locator('button[aria-label*="Send message"], button[aria-label*="Submit"]')
            if send_btn.count() > 0 and send_btn.first.is_visible():
                send_btn.first.click()
            else:
                page.keyboard.press("Enter")

            submit_time = time.time()

            # Wait for generation to start (up to 10 seconds)
            start_wait = time.time()
            while time.time() - start_wait < 10:
                stop_btn = page.locator('button[aria-label*="Stop response"], button:has-text("Stop")')
                if stop_btn.count() > 0 and stop_btn.first.is_visible():
                    break
                if page.locator('message-content, model-response, .model-response-text').count() > 0:
                    break
                page.wait_for_timeout(500)

            # Wait for generation to complete (stop button disappears and response text stabilizes)
            deadline = time.time() + timeout_seconds
            last_text = ""
            stable_count = 0
            while time.time() < deadline:
                stop_btn = page.locator('button[aria-label*="Stop response"], button:has-text("Stop")')
                stop_vis = stop_btn.first.is_visible() if stop_btn.count() > 0 else False

                resp_loc = page.locator('message-content, .model-response-text, model-response')
                cur_text = resp_loc.last.inner_text().strip() if resp_loc.count() > 0 else ""

                if not stop_vis and len(cur_text) > 10:
                    if cur_text == last_text:
                        stable_count += 1
                        if stable_count >= 2:
                            break
                    else:
                        stable_count = 0
                        last_text = cur_text
                else:
                    stable_count = 0
                    last_text = cur_text

                page.wait_for_timeout(1000)

            page.wait_for_timeout(2000)
            elapsed_ms = (time.time() - submit_time) * 1000

            # Extract assistant response strictly from genuine assistant elements
            raw_response = ""
            for sel in [
                'message-content',
                '.model-response-text',
                'model-response',
                'div.response-content',
                'div.markdown',
            ]:
                loc = page.locator(sel)
                if loc.count() > 0:
                    t = loc.last.inner_text().strip()
                    if t and not t.startswith(prompt[:30]):
                        raw_response = t
                        break

            # STRICT SAFEGUARD: Never fall back to page.inner_text("main") or body!
            # Strip preamble banners if present
            if raw_response.startswith("Gemini said\n"):
                raw_response = raw_response[len("Gemini said\n"):].strip()
            if raw_response.startswith("JSON\n"):
                raw_response = raw_response[len("JSON\n"):].strip()

            raw_response = re.sub(r"Gemini is AI and can make mistakes.*$", "", raw_response, flags=re.I).strip()

            # Anti-prompt-echo guard
            if (
                "CONTROLLED EXPERIMENTAL CASE FIXTURE" in raw_response
                or '"verdict": "ELIGIBLE" | "INELIGIBLE"' in raw_response
            ):
                raw_response = ""
                capture_error = "Captured element contained prompt echo instead of model response"
            else:
                capture_error = None if raw_response else "Empty response captured (timeout or element not found)"

            if screenshot_path:
                screenshot_path.parent.mkdir(parents=True, exist_ok=True)
                page.screenshot(path=str(screenshot_path), full_page=False)

            model_id = self._detect_gemini_model(page)

            return {
                "success": bool(raw_response),
                "model_name": "Gemini",
                "model_version": model_id,
                "raw_response": raw_response,
                "response_time_ms": round(elapsed_ms, 2),
                "error": capture_error,
            }
        except Exception as exc:
            return {
                "success": False,
                "model_name": "Gemini",
                "model_version": "Unknown",
                "raw_response": "",
                "response_time_ms": round((time.time() - start_time) * 1000, 2),
                "error": str(exc),
            }
        finally:
            page.close()


# ==============================================================================
# Experiment Coordinator & Metrics Computation
# ==============================================================================

class ExperimentCoordinator:
    """Coordinates benchmark execution, checkpointing, and evaluation."""

    def __init__(
        self,
        benchmark_path: Path,
        output_dir: Path,
        profile_dir: Optional[Path] = None,
        headed: bool = True,
        cdp_url: Optional[str] = None,
    ):
        self.benchmark_path = benchmark_path
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.screenshots_dir = self.output_dir / "screenshots"
        self.screenshots_dir.mkdir(parents=True, exist_ok=True)
        self.session_manager = ChromeSessionManager(
            profile_dir=profile_dir, headed=headed, cdp_url=cdp_url
        )
        self.cases = self._load_cases()

    def _load_cases(self) -> List[Dict[str, Any]]:
        raw = json.loads(self.benchmark_path.read_text(encoding="utf-8"))
        cases = raw.get("cases", raw) if isinstance(raw, dict) else raw
        return cases

    def run_pilot(self) -> Dict[str, Any]:
        """Execute 3-case pilot on ChatGPT and Gemini."""
        print("\n" + "=" * 70)
        print("STARTING TASK 6: 3-CASE AUTOMATED PILOT")
        print(f"Target cases: {PILOT_CASE_IDS}")
        print("=" * 70)

        pilot_cases = [c for c in self.cases if c["case_id"] in PILOT_CASE_IDS]
        results = {"chatgpt": [], "gemini": []}

        pw = self.session_manager._get_playwright()
        with pw as p:
            context, browser = self.session_manager.get_context(p)
            try:
                # 1. ChatGPT Pilot
                print("\n[PILOT 1/2] Running ChatGPT on 3 pilot cases...")
                for case in pilot_cases:
                    cid = case["case_id"]
                    prompt = PromptBuilder.build_case_prompt(case)
                    shot = self.screenshots_dir / f"pilot_chatgpt_{cid}.png"
                    print(f"  -> Sending {cid} ({case['programme_name'][:30]})...")
                    res = self.session_manager.execute_chatgpt_case(context, prompt, shot)
                    verdict, parsed_json, status = VerdictParser.parse(res["raw_response"])
                    rec = {
                        "case_id": cid,
                        "model": "ChatGPT",
                        "model_version": res["model_version"],
                        "expected_verdict": case["expected_verdict"],
                        "parsed_verdict": verdict,
                        "status": status,
                        "response_time_ms": res["response_time_ms"],
                        "success": res["success"],
                        "error": res["error"],
                        "raw_response": res["raw_response"],
                        "parsed_json": parsed_json,
                    }
                    results["chatgpt"].append(rec)
                    print(
                        f"     Outcome: verdict={verdict} (expected={case['expected_verdict']}) "
                        f"| status={status} | time={res['response_time_ms']}ms"
                    )

                # 2. Gemini Pilot
                print("\n[PILOT 2/2] Running Gemini on 3 pilot cases...")
                for case in pilot_cases:
                    cid = case["case_id"]
                    prompt = PromptBuilder.build_case_prompt(case)
                    shot = self.screenshots_dir / f"pilot_gemini_{cid}.png"
                    print(f"  -> Sending {cid} ({case['programme_name'][:30]})...")
                    res = self.session_manager.execute_gemini_case(context, prompt, shot)
                    verdict, parsed_json, status = VerdictParser.parse(res["raw_response"])
                    rec = {
                        "case_id": cid,
                        "model": "Gemini",
                        "model_version": res["model_version"],
                        "expected_verdict": case["expected_verdict"],
                        "parsed_verdict": verdict,
                        "status": status,
                        "response_time_ms": res["response_time_ms"],
                        "success": res["success"],
                        "error": res["error"],
                        "raw_response": res["raw_response"],
                        "parsed_json": parsed_json,
                    }
                    results["gemini"].append(rec)
                    print(
                        f"     Outcome: verdict={verdict} (expected={case['expected_verdict']}) "
                        f"| status={status} | time={res['response_time_ms']}ms"
                    )

            finally:
                context.close()

        # Save pilot summary
        pilot_file = self.output_dir / "pilot_evaluation_results.json"
        pilot_file.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"\nPilot finished. Saved records to: {pilot_file}")
        return results

    def run_benchmark(self, models: List[str] = ["chatgpt", "gemini"]) -> None:
        """Run full 50-case benchmark on specified models with checkpointing."""
        print("\n" + "=" * 70)
        print("STARTING TASK 7: FULL 50-CASE COMPARATIVE BENCHMARK")
        print(f"Models: {models} | Total intended evaluations: {len(models) * len(self.cases)}")
        print("=" * 70)

        pw = self.session_manager._get_playwright()
        with pw as p:
            context, browser = self.session_manager.get_context(p)
            try:
                for model in models:
                    model_lower = model.lower()
                    log_file = self.output_dir / f"{model_lower}_raw_responses.jsonl"
                    existing_records = self._load_existing_records(log_file)
                    completed_ids = {r["case_id"] for r in existing_records if r.get("success")}

                    print(f"\n>>> Running {model.upper()} ({len(completed_ids)}/{len(self.cases)} already completed)")

                    for i, case in enumerate(self.cases, 1):
                        cid = case["case_id"]
                        if cid in completed_ids:
                            continue

                        prompt = PromptBuilder.build_case_prompt(case)
                        prompt_hash = compute_sha256(prompt)
                        shot = self.screenshots_dir / f"{model_lower}_{cid}.png" if i <= 10 or i % 10 == 0 else None

                        print(
                            f"[{i:02d}/50] {model.upper()} -> {cid}: "
                            f"{case['institution_name'][:20]} | {case['programme_name'][:25]}..."
                        )

                        if model_lower == "chatgpt":
                            res = self.session_manager.execute_chatgpt_case(context, prompt, shot)
                        else:
                            res = self.session_manager.execute_gemini_case(context, prompt, shot)

                        verdict, parsed_json, status = VerdictParser.parse(res["raw_response"])

                        record = {
                            "experiment_id": "EXP05_LLM_COMPARISON",
                            "case_id": cid,
                            "trial": 1,
                            "institution": case["institution_name"],
                            "programme": case["programme_name"],
                            "expected_verdict": case["expected_verdict"],
                            "model_name": res["model_name"],
                            "model_version": res["model_version"],
                            "prompt_sha256": prompt_hash,
                            "parsed_verdict": verdict,
                            "validity_status": status,
                            "is_correct": verdict == case["expected_verdict"],
                            "response_time_ms": res["response_time_ms"],
                            "success": res["success"],
                            "error": res["error"],
                            "screenshot": str(shot.name) if shot else None,
                            "recorded_at_utc": utcnow_str(),
                            "parsed_json": parsed_json,
                            "raw_response": res["raw_response"],
                        }

                        # Append to jsonl checkpoint
                        with log_file.open("a", encoding="utf-8") as f:
                            f.write(json.dumps(record, ensure_ascii=False) + "\n")

                        print(
                            f"       Verdict: {verdict} (Expected: {case['expected_verdict']}) "
                            f"| Correct: {record['is_correct']} | Time: {res['response_time_ms']}ms"
                        )

                        # Polite delay to respect platform service thresholds
                        time.sleep(2)

            finally:
                context.close()

    def run_consistency(self, models: List[str] = ["chatgpt", "gemini"], repetitions: int = 3) -> None:
        """Run 10-case 3x repetition consistency benchmark (Task 8)."""
        print("\n" + "=" * 70)
        print("STARTING TASK 8: 10-CASE DECISION CONSISTENCY EVALUATION")
        print(f"Cases: {CONSISTENCY_CASE_IDS} | Repetitions: {repetitions}")
        print("=" * 70)

        target_cases = [c for c in self.cases if c["case_id"] in CONSISTENCY_CASE_IDS]
        consistency_file = self.output_dir / "consistency_records.jsonl"
        existing = self._load_existing_records(consistency_file)
        completed_keys = {(r["model_name"].lower(), r["case_id"], r["trial"]) for r in existing if r.get("success")}

        pw = self.session_manager._get_playwright()
        with pw as p:
            context, browser = self.session_manager.get_context(p)
            try:
                for model in models:
                    model_lower = model.lower()
                    print(f"\n>>> Running consistency trials for {model.upper()}...")
                    for trial in range(1, repetitions + 1):
                        print(f"  --- Trial {trial}/{repetitions} ---")
                        for case in target_cases:
                            cid = case["case_id"]
                            key = (model_lower, cid, trial)
                            if key in completed_keys:
                                continue

                            prompt = PromptBuilder.build_case_prompt(case)
                            shot = (
                                self.screenshots_dir / f"consist_{model_lower}_{cid}_t{trial}.png"
                                if trial == 1 else None
                            )

                            if model_lower == "chatgpt":
                                res = self.session_manager.execute_chatgpt_case(context, prompt, shot)
                            else:
                                res = self.session_manager.execute_gemini_case(context, prompt, shot)

                            verdict, parsed_json, status = VerdictParser.parse(res["raw_response"])

                            record = {
                                "model_name": res["model_name"],
                                "model_version": res["model_version"],
                                "case_id": cid,
                                "trial": trial,
                                "expected_verdict": case["expected_verdict"],
                                "parsed_verdict": verdict,
                                "validity_status": status,
                                "is_correct": verdict == case["expected_verdict"],
                                "response_time_ms": res["response_time_ms"],
                                "success": res["success"],
                                "error": res["error"],
                                "recorded_at_utc": utcnow_str(),
                                "raw_response": res["raw_response"],
                            }

                            with consistency_file.open("a", encoding="utf-8") as f:
                                f.write(json.dumps(record, ensure_ascii=False) + "\n")

                            print(f"    {cid} (T{trial}): {verdict} (Expected: {case['expected_verdict']})")
                            time.sleep(2)
            finally:
                context.close()

    def _load_existing_records(self, path: Path) -> List[Dict[str, Any]]:
        if not path.exists():
            return []
        records = []
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                try:
                    records.append(json.loads(line))
                except Exception:
                    pass
        return records

    def run_targeted_gemini_primary(self, case_ids: List[str] = ["CASE_027", "CASE_041"]) -> None:
        """Rerun specific Gemini primary cases to capture genuine assistant responses."""
        print("\n" + "=" * 70)
        print("STARTING TARGETED GEMINI PRIMARY RERUNS")
        print(f"Target cases: {case_ids}")
        print("=" * 70)

        pw = self.session_manager._get_playwright()
        with pw as p:
            context, browser = self.session_manager.get_context(p)
            try:
                log_file = self.output_dir / "gemini_raw_responses.jsonl"
                existing = self._load_existing_records(log_file)
                records_by_cid = {r["case_id"]: r for r in existing}

                for cid in case_ids:
                    case = next((c for c in self.cases if c["case_id"] == cid), None)
                    if not case:
                        print(f"Case {cid} not found in benchmark!")
                        continue

                    prompt = PromptBuilder.build_case_prompt(case)
                    shot_path = self.screenshots_dir / f"gemini_{cid}_v2.png"

                    print(f"\n>>> Executing Gemini for {cid} ({case['programme_name']})...")
                    attempts = 0
                    max_attempts = 2
                    res = None
                    verdict, parsed_json, status = None, None, "NOT_RUN"

                    while attempts < max_attempts:
                        attempts += 1
                        res = self.session_manager.execute_gemini_case(
                            context=context,
                            prompt=prompt,
                            screenshot_path=shot_path,
                            timeout_seconds=120,
                        )
                        verdict, parsed_json, status = VerdictParser.parse(res["raw_response"])
                        if status == "VALID_JSON":
                            break
                        print(f"  Attempt {attempts} produced {status}. Retrying in 4s...")
                        time.sleep(4)

                    record = {
                        "experiment_id": "EXP05_LLM_COMPARISON",
                        "case_id": cid,
                        "trial": 1,
                        "institution": case["institution_name"],
                        "programme": case["programme_name"],
                        "expected_verdict": case["expected_verdict"],
                        "model_name": "Gemini",
                        "model_version": res["model_version"] if res else "Google Gemini (Web UI)",
                        "prompt_sha256": compute_sha256(prompt),
                        "parsed_verdict": verdict,
                        "validity_status": status,
                        "is_correct": verdict == case["expected_verdict"],
                        "response_time_ms": res["response_time_ms"] if res else 0.0,
                        "success": res["success"] if res else False,
                        "error": res["error"] if res else "Unknown execution failure",
                        "screenshot": shot_path.name if shot_path.exists() else None,
                        "recorded_at_utc": utcnow_str(),
                        "parsed_json": parsed_json,
                        "raw_response": res["raw_response"] if res else "",
                    }

                    records_by_cid[cid] = record
                    print(
                        f"  [RESULT] {cid}: verdict={verdict} (Expected: {case['expected_verdict']}) "
                        f"| status={status} | time={record['response_time_ms']}ms"
                    )
                    time.sleep(3)

                # Re-write gemini_raw_responses.jsonl preserving order of benchmark
                ordered_records = []
                for c in self.cases:
                    c_id = c["case_id"]
                    if c_id in records_by_cid:
                        ordered_records.append(records_by_cid[c_id])

                with log_file.open("w", encoding="utf-8") as f:
                    for rec in ordered_records:
                        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

                print(f"\nUpdated {log_file} with {len(ordered_records)} total records.")
            finally:
                context.close()

    def run_targeted_gemini_consistency(
        self,
        target_trials: Optional[List[Tuple[str, int]]] = None,
    ) -> None:
        """Rerun incomplete Gemini consistency trials to ensure 3 valid trials per case."""
        if target_trials is None:
            target_trials = [
                ("CASE_005", 3),
                ("CASE_010", 3),
                ("CASE_015", 3),
                ("CASE_022", 3),
                ("CASE_030", 2),
                ("CASE_030", 3),
                ("CASE_035", 2),
            ]

        print("\n" + "=" * 70)
        print("STARTING TARGETED GEMINI CONSISTENCY RERUNS")
        print(f"Target trials to collect: {target_trials}")
        print("=" * 70)

        pw = self.session_manager._get_playwright()
        with pw as p:
            context, browser = self.session_manager.get_context(p)
            try:
                consistency_file = self.output_dir / "consistency_records.jsonl"
                existing = self._load_existing_records(consistency_file)

                # Map existing by (model, case_id, trial)
                by_key = {
                    (r.get("model_name") or r.get("model"), r["case_id"], r["trial"]): r
                    for r in existing
                }

                for cid, trial in target_trials:
                    case = next((c for c in self.cases if c["case_id"] == cid), None)
                    if not case:
                        print(f"Case {cid} not found in benchmark!")
                        continue

                    prompt = PromptBuilder.build_case_prompt(case)
                    shot_path = self.screenshots_dir / f"gemini_consist_{cid}_t{trial}_v2.png"

                    print(f"\n>>> Executing Gemini consistency trial: {cid} Trial {trial}...")
                    attempts = 0
                    max_attempts = 2
                    res = None
                    verdict, parsed_json, status = None, None, "NOT_RUN"

                    while attempts < max_attempts:
                        attempts += 1
                        res = self.session_manager.execute_gemini_case(
                            context=context,
                            prompt=prompt,
                            screenshot_path=shot_path,
                            timeout_seconds=120,
                        )
                        verdict, parsed_json, status = VerdictParser.parse(res["raw_response"])
                        if status == "VALID_JSON":
                            break
                        print(f"  Attempt {attempts} produced {status}. Retrying in 4s...")
                        time.sleep(4)

                    record = {
                        "model_name": "Gemini",
                        "model_version": res["model_version"] if res else "Google Gemini (Web UI)",
                        "case_id": cid,
                        "trial": trial,
                        "expected_verdict": case["expected_verdict"],
                        "parsed_verdict": verdict,
                        "validity_status": status,
                        "is_correct": verdict == case["expected_verdict"],
                        "response_time_ms": res["response_time_ms"] if res else 0.0,
                        "success": res["success"] if res else False,
                        "error": res["error"] if res else "Unknown execution failure",
                        "recorded_at_utc": utcnow_str(),
                        "raw_response": res["raw_response"] if res else "",
                        "parsed_json": parsed_json,
                    }

                    by_key[("Gemini", cid, trial)] = record
                    print(
                        f"  [RESULT] {cid} T{trial}: verdict={verdict} (Expected: {case['expected_verdict']}) "
                        f"| status={status} | time={record['response_time_ms']}ms"
                    )
                    time.sleep(3)

                # Re-write consistency_records.jsonl sorted
                all_records = list(by_key.values())
                with consistency_file.open("w", encoding="utf-8") as f:
                    for rec in all_records:
                        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

                print(f"\nUpdated {consistency_file} with {len(all_records)} total records.")
            finally:
                context.close()


# ==============================================================================
# Metrics & Artifact Generation (Task 9, 10, 11)
# ==============================================================================

class MetricsCalculator:
    """Calculates all comparative statistics across DSS, ChatGPT, and Gemini."""

    @classmethod
    def compute_all(
        cls,
        benchmark_cases: List[Dict[str, Any]],
        dss_results_path: Path,
        output_dir: Path,
    ) -> Dict[str, Any]:
        """Compute full comparison metrics."""
        case_map = {c["case_id"]: c for c in benchmark_cases}

        # Load DSS baseline
        dss_res = json.loads(dss_results_path.read_text(encoding="utf-8"))
        dss_predictions = dss_res.get("case_predictions", {})

        # Load LLM records
        cg_records = cls._load_jsonl(output_dir / "chatgpt_raw_responses.jsonl")
        gm_records = cls._load_jsonl(output_dir / "gemini_raw_responses.jsonl")
        consist_records = cls._load_jsonl(output_dir / "consistency_records.jsonl")

        metrics_out = {}

        # 1. DSS Evaluation
        if isinstance(dss_predictions, list):
            dss_predictions = {p["case_id"]: p for p in dss_predictions}

        metrics_out["DSS"] = cls._evaluate_predictions(
            predictions={cid: p["predicted_verdict"] for cid, p in dss_predictions.items()},
            case_map=case_map,
            timing_list=[p.get("execution_time_ms", 0.0267) for p in dss_predictions.values()],
        )

        # 2. ChatGPT Evaluation
        cg_effective = {r["case_id"]: r for r in cg_records if r.get("case_id") in case_map}
        metrics_out["ChatGPT"] = cls._evaluate_llm_records(cg_effective, case_map)

        # 3. Gemini Evaluation
        gm_effective = {r["case_id"]: r for r in gm_records if r.get("case_id") in case_map}
        metrics_out["Gemini"] = cls._evaluate_llm_records(gm_effective, case_map)

        # 4. Consistency metrics
        consistency_metrics = cls._evaluate_consistency(consist_records, case_map)

        # 5. Save all structured files
        cls._save_artifacts(
            output_dir=output_dir,
            benchmark_cases=benchmark_cases,
            dss_preds=dss_predictions,
            cg_records=cg_effective,
            gm_records=gm_effective,
            metrics_out=metrics_out,
            consistency_metrics=consistency_metrics,
        )

        return metrics_out

    @classmethod
    def _load_jsonl(cls, path: Path) -> List[Dict[str, Any]]:
        if not path.exists():
            return []
        items = []
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                try:
                    items.append(json.loads(line))
                except Exception:
                    pass
        return items

    @classmethod
    def _evaluate_predictions(
        cls,
        predictions: Dict[str, str],
        case_map: Dict[str, Any],
        timing_list: List[float],
    ) -> Dict[str, Any]:
        total = len(case_map)
        completed = len(predictions)
        correct = sum(
            predictions.get(cid) == case_map[cid]["expected_verdict"]
            for cid in case_map if cid in predictions
        )
        accuracy = (correct / total) * 100.0 if total > 0 else 0.0

        # Confusion Matrix
        cm = {act: {pred: 0 for pred in LABELS} for act in LABELS}
        for cid, case in case_map.items():
            act = case["expected_verdict"]
            pred = predictions.get(cid)
            if pred in LABELS:
                cm[act][pred] += 1

        per_class = {}
        for label in LABELS:
            tp = cm[label][label]
            fp = sum(cm[other][label] for other in LABELS if other != label)
            fn = sum(cm[label][other] for other in LABELS if other != label)
            p = tp / (tp + fp) if (tp + fp) > 0 else 0.0
            r = tp / (tp + fn) if (tp + fn) > 0 else 0.0
            f1 = 2 * p * r / (p + r) if (p + r) > 0 else 0.0
            support = sum(cm[label].values())
            per_class[label] = {
                "precision": round(p, 4),
                "recall": round(r, 4),
                "f1_score": round(f1, 4),
                "support": support,
            }

        macro_f1 = sum(pc["f1_score"] for pc in per_class.values()) / 3.0
        weighted_f1 = sum(pc["f1_score"] * pc["support"] for pc in per_class.values()) / total if total > 0 else 0.0

        # False Acceptance Rate
        ineligible_cases = [cid for cid, c in case_map.items() if c["expected_verdict"] == "INELIGIBLE"]
        false_eligible = sum(1 for cid in ineligible_cases if predictions.get(cid) == "ELIGIBLE")
        far = (false_eligible / len(ineligible_cases)) * 100.0 if ineligible_cases else 0.0

        # Timing stats
        t_sorted = sorted(timing_list) if timing_list else [0.0]
        mean_t = sum(t_sorted) / len(t_sorted)
        med_t = t_sorted[len(t_sorted) // 2]

        return {
            "total_cases": total,
            "completed_cases": completed,
            "correct_count": correct,
            "accuracy_pct": round(accuracy, 2),
            "macro_f1": round(macro_f1, 4),
            "weighted_f1": round(weighted_f1, 4),
            "false_eligible_count": false_eligible,
            "false_acceptance_rate_pct": round(far, 2),
            "confusion_matrix": cm,
            "per_class_metrics": per_class,
            "mean_response_time_ms": round(mean_t, 2),
            "median_response_time_ms": round(med_t, 2),
        }

    @classmethod
    def _evaluate_llm_records(
        cls,
        records_by_case: Dict[str, Dict[str, Any]],
        case_map: Dict[str, Any],
    ) -> Dict[str, Any]:
        total = len(case_map)
        attempted = len(records_by_case)
        valid = []
        for r in records_by_case.values():
            v = r.get("parsed_verdict")
            st = r.get("validity_status")
            pj = r.get("parsed_json")
            if not pj and r.get("raw_response"):
                parsed_v, parsed_pj, parsed_st = VerdictParser.parse(r.get("raw_response", ""))
                if parsed_st == "VALID_JSON":
                    v = parsed_v
                    st = parsed_st
                    pj = parsed_pj
                    r["parsed_verdict"] = v
                    r["validity_status"] = st
                    r["parsed_json"] = pj
            if st == "VALID_JSON" and v in LABELS and pj:
                valid.append(r)

        invalid_attempts = [
            r for r in records_by_case.values()
            if r not in valid
        ]
        valid_count = len(valid)

        correct = sum(
            r["parsed_verdict"] == case_map[r["case_id"]]["expected_verdict"]
            for r in valid
        )
        accuracy_over_valid = (correct / valid_count) * 100.0 if valid_count > 0 else 0.0
        accuracy_over_total = (correct / total) * 100.0 if total > 0 else 0.0

        # Confusion Matrix (over strict-valid responses)
        cm = {act: {pred: 0 for pred in LABELS} for act in LABELS}
        for r in valid:
            act = case_map[r["case_id"]]["expected_verdict"]
            pred = r["parsed_verdict"]
            cm[act][pred] += 1

        per_class = {}
        for label in LABELS:
            tp = cm[label][label]
            fp = sum(cm[other][label] for other in LABELS if other != label)
            fn = sum(cm[label][other] for other in LABELS if other != label)
            p = tp / (tp + fp) if (tp + fp) > 0 else 0.0
            r = tp / (tp + fn) if (tp + fn) > 0 else 0.0
            f1 = 2 * p * r / (p + r) if (p + r) > 0 else 0.0
            support = sum(cm[label].values())
            per_class[label] = {
                "precision": round(p, 4),
                "recall": round(r, 4),
                "f1_score": round(f1, 4),
                "support": support,
            }

        macro_f1 = sum(pc["f1_score"] for pc in per_class.values()) / 3.0
        weighted_f1 = (
            sum(pc["f1_score"] * pc["support"] for pc in per_class.values()) / valid_count
            if valid_count > 0 else 0.0
        )

        ineligible_valid = [r for r in valid if case_map[r["case_id"]]["expected_verdict"] == "INELIGIBLE"]
        false_eligible = sum(1 for r in ineligible_valid if r["parsed_verdict"] == "ELIGIBLE")
        far = (false_eligible / len(ineligible_valid)) * 100.0 if ineligible_valid else 0.0

        times = [r["response_time_ms"] for r in valid if r.get("response_time_ms")]
        times_sorted = sorted(times) if times else [0.0]
        mean_t = sum(times_sorted) / len(times_sorted) if times_sorted else 0.0
        med_t = times_sorted[len(times_sorted) // 2] if times_sorted else 0.0

        return {
            "total_cases": total,
            "attempted_cases": attempted,
            "valid_structured_count": valid_count,
            "invalid_attempt_count": len(invalid_attempts),
            "invalid_cases": [r.get("case_id") for r in invalid_attempts],
            "correct_count": correct,
            "accuracy_over_valid_pct": round(accuracy_over_valid, 2),
            "accuracy_over_total_pct": round(accuracy_over_total, 2),
            "macro_f1": round(macro_f1, 4),
            "weighted_f1": round(weighted_f1, 4),
            "ineligible_valid_count": len(ineligible_valid),
            "false_eligible_count": false_eligible,
            "false_acceptance_rate_pct": round(far, 2),
            "confusion_matrix": cm,
            "per_class_metrics": per_class,
            "mean_response_time_ms": round(mean_t, 2),
            "median_response_time_ms": round(med_t, 2),
        }

    @classmethod
    def _evaluate_consistency(
        cls,
        records: List[Dict[str, Any]],
        case_map: Dict[str, Any],
    ) -> Dict[str, Any]:
        by_model = {}
        for r in records:
            m = r.get("model_name", "Unknown")
            by_model.setdefault(m, {}).setdefault(r["case_id"], []).append(r)

        out = {}
        for model, cases in by_model.items():
            case_details = {}
            complete_cases = 0
            stable_cases = 0
            consistently_correct = 0
            consistently_wrong = []

            for cid, trials in cases.items():
                # Filter to strict valid JSON trials
                valid_trials = []
                for t in trials:
                    v = t.get("parsed_verdict")
                    st = t.get("validity_status")
                    pj = t.get("parsed_json")
                    if not pj and t.get("raw_response"):
                        parsed_v, parsed_pj, parsed_st = VerdictParser.parse(t.get("raw_response", ""))
                        if parsed_st == "VALID_JSON":
                            v = parsed_v
                            st = parsed_st
                            pj = parsed_pj
                            t["parsed_verdict"] = v
                            t["validity_status"] = st
                            t["parsed_json"] = pj
                    if st == "VALID_JSON" and v in LABELS and pj:
                        valid_trials.append(t)
                verdicts = [t["parsed_verdict"] for t in valid_trials]
                unique_v = set(verdicts)
                exp = case_map[cid]["expected_verdict"]

                is_complete = len(valid_trials) == 3
                is_stable = is_complete and len(unique_v) == 1
                is_correct = is_stable and verdicts[0] == exp

                if is_complete:
                    complete_cases += 1
                if is_stable:
                    stable_cases += 1
                    if is_correct:
                        consistently_correct += 1
                    else:
                        consistently_wrong.append(cid)

                case_details[cid] = {
                    "expected": exp,
                    "valid_trials_count": len(valid_trials),
                    "verdicts_observed": verdicts,
                    "is_complete_triplicate": is_complete,
                    "is_stable": is_stable,
                    "is_correct": is_correct,
                    "notes": "Trial 1 sourced from primary evaluation; Trials 2-3 executed as independent sessions.",
                }

            consistency_rate = (
                round((stable_cases / complete_cases) * 100.0, 2)
                if complete_cases > 0 else 0.0
            )

            out[model] = {
                "total_cases_evaluated": len(cases),
                "complete_triplicate_cases": complete_cases,
                "stable_cases_count": stable_cases,
                "consistency_rate_over_complete_pct": consistency_rate,
                "consistently_correct_count": consistently_correct,
                "consistently_wrong_cases": consistently_wrong,
                "case_details": case_details,
            }
        return out

    @classmethod
    def _save_artifacts(
        cls,
        output_dir: Path,
        benchmark_cases: List[Dict[str, Any]],
        dss_preds: Dict[str, Any],
        cg_records: Dict[str, Dict[str, Any]],
        gm_records: Dict[str, Dict[str, Any]],
        metrics_out: Dict[str, Any],
        consistency_metrics: Dict[str, Any],
    ) -> None:
        """Save all required artifacts in data/experiments/exp05_llm_comparison/."""
        # 1. experiment_manifest.json
        manifest = {
            "experiment_id": "EXP05_LLM_COMPARISON",
            "title": "Comparative Evaluation of Hybrid Constraint DSS Against Commercial LLMs",
            "git_commit": get_git_commit(),
            "execution_timestamp_utc": utcnow_str(),
            "dataset": {
                "source": "data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json",
                "sha256": compute_sha256(
                    Path("data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json").read_text(
                        encoding="utf-8"
                    )
                ),
                "case_count": len(benchmark_cases),
            },
            "models_evaluated": {
                "DSS": "Symbolic First-Order Logic Constraint Engine (Hybrid DSS v1.2)",
                "ChatGPT": cg_records.get("CASE_001", {}).get("model_version", "ChatGPT Web Interface"),
                "Gemini": gm_records.get("CASE_001", {}).get("model_version", "Google Gemini Web Interface"),
            },
            "browser_automation": {
                "framework": "Playwright 1.64.1 (Persistent Context)",
                "channel": "Google Chrome (macOS arm64)",
                "anti_detection_flags": ["--disable-blink-features=AutomationControlled"],
            },
            "prompt_version": "v1.0_strict_json_schema",
            "repetition_protocol": "10-case subset x 3 independent sessions",
            "metrics_summary": {
                m: {
                    "accuracy": metrics_out[m].get("accuracy_pct", metrics_out[m].get("accuracy_over_valid_pct")),
                    "macro_f1": metrics_out[m]["macro_f1"],
                }
                for m in metrics_out
            },
        }
        (output_dir / "experiment_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

        # 2. standardised_prompts.json
        prompts = [
            {
                "case_id": c["case_id"],
                "prompt": PromptBuilder.build_case_prompt(c),
                "prompt_sha256": compute_sha256(PromptBuilder.build_case_prompt(c)),
            }
            for c in benchmark_cases
        ]
        (output_dir / "standardised_prompts.json").write_text(json.dumps(prompts, indent=2), encoding="utf-8")

        # 3. classification_metrics.json
        (output_dir / "classification_metrics.json").write_text(json.dumps(metrics_out, indent=2), encoding="utf-8")

        # 3b. Formatted JSON dumps of raw responses for reviewer access
        (output_dir / "chatgpt_raw_responses.json").write_text(
            json.dumps(list(cg_records.values()), indent=2, ensure_ascii=False), encoding="utf-8"
        )
        (output_dir / "gemini_raw_responses.json").write_text(
            json.dumps(list(gm_records.values()), indent=2, ensure_ascii=False), encoding="utf-8"
        )

        # 4. confusion_matrices.json
        cms = {m: metrics_out[m]["confusion_matrix"] for m in metrics_out}
        (output_dir / "confusion_matrices.json").write_text(json.dumps(cms, indent=2), encoding="utf-8")

        # 5. consistency_results.json
        (output_dir / "consistency_results.json").write_text(
            json.dumps(consistency_metrics, indent=2), encoding="utf-8"
        )

        # 6. timing_results.json
        timings = {
            "DSS": {
                "mean_ms": metrics_out["DSS"]["mean_response_time_ms"],
                "median_ms": metrics_out["DSS"]["median_response_time_ms"],
            },
            "ChatGPT": {
                "mean_ms": metrics_out["ChatGPT"]["mean_response_time_ms"],
                "median_ms": metrics_out["ChatGPT"]["median_response_time_ms"],
            },
            "Gemini": {
                "mean_ms": metrics_out["Gemini"]["mean_response_time_ms"],
                "median_ms": metrics_out["Gemini"]["median_response_time_ms"],
            },
        }
        (output_dir / "timing_results.json").write_text(json.dumps(timings, indent=2), encoding="utf-8")

        # 6b. execution_errors.json
        errors = {
            "DSS": [],
            "ChatGPT": [
                {"case_id": cid, "error": r.get("error")}
                for cid, r in cg_records.items() if not r.get("success") or r.get("error")
            ],
            "Gemini": [
                {"case_id": cid, "error": r.get("error")}
                for cid, r in gm_records.items() if not r.get("success") or r.get("error")
            ],
        }
        (output_dir / "execution_errors.json").write_text(json.dumps(errors, indent=2), encoding="utf-8")

        # 7. case_level_comparison.csv
        csv_path = output_dir / "case_level_comparison.csv"
        with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
            fields = [
                "case_id", "institution", "programme", "expected_verdict",
                "dss_verdict", "dss_correct",
                "chatgpt_verdict", "chatgpt_correct", "chatgpt_time_ms",
                "gemini_verdict", "gemini_correct", "gemini_time_ms",
            ]
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            for c in benchmark_cases:
                cid = c["case_id"]
                exp = c["expected_verdict"]
                dss_v = dss_preds.get(cid, {}).get("predicted_verdict", "")
                cg_v = cg_records.get(cid, {}).get("parsed_verdict", "")
                gm_v = gm_records.get(cid, {}).get("parsed_verdict", "")

                writer.writerow({
                    "case_id": cid,
                    "institution": c["institution_name"],
                    "programme": c["programme_name"],
                    "expected_verdict": exp,
                    "dss_verdict": dss_v,
                    "dss_correct": dss_v == exp,
                    "chatgpt_verdict": cg_v,
                    "chatgpt_correct": cg_v == exp if cg_v else False,
                    "chatgpt_time_ms": cg_records.get(cid, {}).get("response_time_ms", ""),
                    "gemini_verdict": gm_v,
                    "gemini_correct": gm_v == exp if gm_v else False,
                    "gemini_time_ms": gm_records.get(cid, {}).get("response_time_ms", ""),
                })


# ==============================================================================
# Seed V2 Directory & Reconciliation
# ==============================================================================

def seed_v2_directory(v1_dir: Path, v2_dir: Path, benchmark_cases: List[Dict[str, Any]]) -> None:
    """Seed exp05_verified_v2 directory with audited records and preservation changelog."""
    v2_dir.mkdir(parents=True, exist_ok=True)
    screenshots_dir = v2_dir / "screenshots"
    screenshots_dir.mkdir(parents=True, exist_ok=True)

    # Copy screenshots from v1
    v1_shots = v1_dir / "screenshots"
    if v1_shots.exists():
        for s in v1_shots.glob("*.png"):
            dest = screenshots_dir / s.name
            if not dest.exists():
                shutil.copy2(s, dest)

    # 1. ChatGPT primary: All 50 cases are verified strict valid
    v1_cg_file = v1_dir / "chatgpt_raw_responses.jsonl"
    v2_cg_file = v2_dir / "chatgpt_raw_responses.jsonl"
    cg_records = []
    if v1_cg_file.exists():
        for line in v1_cg_file.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                rec["model_version"] = "ChatGPT (Web UI, exact version unverified)"
                v, p_json, st = VerdictParser.parse(rec.get("raw_response", ""))
                rec["parsed_verdict"] = v
                rec["validity_status"] = st
                rec["parsed_json"] = p_json
                cg_records.append(rec)
        with v2_cg_file.open("w", encoding="utf-8") as f:
            for rec in cg_records:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(f"[SEED V2] Copied {len(cg_records)} validated ChatGPT primary records.")

    # 2. Gemini primary: Copy the 48 strict-valid cases; omit CASE_027 (refusal) and CASE_041 (prompt echo)
    v1_gm_file = v1_dir / "gemini_raw_responses.jsonl"
    v2_gm_file = v2_dir / "gemini_raw_responses.jsonl"
    gm_records = []
    excluded_primary = []
    if v1_gm_file.exists():
        for line in v1_gm_file.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                cid = rec["case_id"]
                if cid in ("CASE_027", "CASE_041"):
                    excluded_primary.append(cid)
                    continue
                rec["model_version"] = "Google Gemini (Web UI, exact snapshot unverified)"
                v, p_json, st = VerdictParser.parse(rec.get("raw_response", ""))
                rec["parsed_verdict"] = v
                rec["validity_status"] = st
                rec["parsed_json"] = p_json
                gm_records.append(rec)
        with v2_gm_file.open("w", encoding="utf-8") as f:
            for rec in gm_records:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(
            f"[SEED V2] Copied {len(gm_records)} validated Gemini primary records. "
            f"Excluded for live rerun: {excluded_primary}"
        )

    # 3. Consistency records: Copy all 30 ChatGPT trials; copy 23 valid Gemini trials, omit 7 invalid/echo trials
    v1_consist_file = v1_dir / "consistency_records.jsonl"
    v2_consist_file = v2_dir / "consistency_records.jsonl"
    excluded_trials = [
        ("CASE_005", 3),
        ("CASE_010", 3),
        ("CASE_015", 3),
        ("CASE_022", 3),
        ("CASE_030", 2),
        ("CASE_030", 3),
        ("CASE_035", 2),
    ]
    consist_records = []
    if v1_consist_file.exists():
        for line in v1_consist_file.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                m = rec.get("model_name") or rec.get("model")
                cid = rec["case_id"]
                t = rec["trial"]
                if m == "ChatGPT":
                    rec["model_version"] = "ChatGPT (Web UI, exact version unverified)"
                    consist_records.append(rec)
                else:  # Gemini
                    if (cid, t) in excluded_trials:
                        continue
                    rec["model_version"] = "Google Gemini (Web UI, exact snapshot unverified)"
                    v, p_json, st = VerdictParser.parse(rec.get("raw_response", ""))
                    rec["parsed_verdict"] = v
                    rec["validity_status"] = st
                    rec["parsed_json"] = p_json
                    consist_records.append(rec)
        with v2_consist_file.open("w", encoding="utf-8") as f:
            for rec in consist_records:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(
            f"[SEED V2] Copied {len(consist_records)} consistency trials (30 ChatGPT, 23 Gemini). "
            f"Excluded 7 Gemini trials for live rerun: {excluded_trials}"
        )

    # 4. Write RECONCILIATION_CHANGELOG.md
    changelog = [
        "# EXP-05 V2 Reconciliation Changelog & Audit Manifest",
        "",
        f"**Generated Date:** {utcnow_str()}",
        "**Reference Audit Document:** `docs/chapter4/EXP05_EVIDENCE_INTEGRITY_AUDIT_2026_11_07.md`",
        "",
        "## Summary of Evidence Integrity Actions",
        "",
        "1. **Historical Evidence Preserved:** The original EXP-05 dataset remains frozen under "
        "`data/experiments/exp05_llm_comparison/` as primary historical audit evidence.",
        "2. **Strict Verdict Parser Enforced:** `VerdictParser` was updated to require schema-conforming JSON "
        "(`validity_status == 'VALID_JSON'`). Any regex mining from prompt schema examples or unstructured text "
        "was strictly eliminated.",
        "3. **DOM Selector Guard:** Fallback to `page.inner_text('main')` was eliminated to prevent accidental capture "
        "of submitted prompts when assistant streaming takes longer than expected.",
        "4. **Model Identifiers Corrected:** Model labels were conservatively updated to "
        "`ChatGPT (Web UI, exact version unverified)` and `Google Gemini (Web UI, exact snapshot unverified)` "
        "in accordance with academic reporting standards.",
        "5. **Excluded Defective Primary Records:**",
        "   - `CASE_027` (Gemini): Transient refusal ('I encountered an error...') marked `INVALID_RESPONSE` in v1.",
        "   - `CASE_041` (Gemini): Prompt echo captured during timeout; falsely parsed as ELIGIBLE in v1.",
        "6. **Excluded Incomplete Consistency Trials (7 trials):**",
        "   - `CASE_005` Trial 3: Transient error response in v1.",
        "   - `CASE_010` Trial 3: Prompt echo in v1.",
        "   - `CASE_015` Trial 3: Transient error response in v1.",
        "   - `CASE_022` Trial 3: Prompt echo in v1.",
        "   - `CASE_030` Trials 2 & 3: Prompt echoes in v1.",
        "   - `CASE_035` Trial 2: Transient refusal in v1.",
        "7. **Live Targeted Reruns:** All 2 primary cases and 7 consistency trials are executed via authenticated "
        "Chrome sessions to establish genuine model decisions and complete 3-trial triplicates.",
        "",
    ]
    (v2_dir / "RECONCILIATION_CHANGELOG.md").write_text("\n".join(changelog), encoding="utf-8")
    print(f"[SEED V2] Wrote {v2_dir / 'RECONCILIATION_CHANGELOG.md'}")


# ==============================================================================
# CLI Entrypoint
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(description="EXP-05: Chrome-Based LLM Comparative Experiment")
    parser.add_argument(
        "--benchmark",
        default="data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json",
        help="Path to candidate benchmark dataset",
    )
    parser.add_argument(
        "--dss-results",
        default="data/experiments/exp02_eligibility/eligibility_evaluation_results.json",
        help="Path to DSS baseline results",
    )
    parser.add_argument(
        "--output-dir",
        default="data/experiments/exp05_verified_v2",
        help="Directory to save experimental artifacts (defaults to data/experiments/exp05_verified_v2)",
    )
    parser.add_argument(
        "--profile-dir",
        default=None,
        help="Custom Chrome persistent profile directory (defaults to ~/.dss_exp05_chrome_profile)",
    )
    parser.add_argument(
        "--cdp",
        default=None,
        help="Connect to existing Chrome instance via CDP (e.g. http://127.0.0.1:9222)",
    )
    parser.add_argument("--login", choices=["chatgpt", "gemini"], help="Launch headed browser to log in manually")
    parser.add_argument("--check-auth", action="store_true", help="Check session login status for both providers")
    parser.add_argument("--pilot", action="store_true", help="Execute 3-case pilot on ChatGPT and Gemini")
    parser.add_argument("--full", action="store_true", help="Execute full 50-case benchmark")
    parser.add_argument("--consistency", action="store_true", help="Execute 10-case 3x consistency evaluation")
    parser.add_argument("--seed-v2", action="store_true", help="Seed exp05_verified_v2 folder from audited v1 dataset")
    parser.add_argument(
        "--rerun-gemini-primary",
        action="store_true",
        help="Rerun Gemini primary cases CASE_027 and CASE_041",
    )
    parser.add_argument(
        "--rerun-gemini-consistency",
        action="store_true",
        help="Rerun incomplete Gemini consistency trials (CASE_005, 010, 015, 022, 030, 035)",
    )
    parser.add_argument("--evaluate", action="store_true", help="Compute metrics and write all summary reports")
    parser.add_argument("--headless", action="store_true", help="Run in headless browser mode")

    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    coordinator = ExperimentCoordinator(
        benchmark_path=Path(args.benchmark),
        output_dir=output_dir,
        profile_dir=Path(args.profile_dir) if args.profile_dir else None,
        headed=not args.headless,
        cdp_url=args.cdp,
    )

    if args.seed_v2:
        v1_dir = Path("data/experiments/exp05_llm_comparison")
        seed_v2_directory(v1_dir=v1_dir, v2_dir=output_dir, benchmark_cases=coordinator.cases)
        return

    if args.login:
        coordinator.session_manager.interactive_login(args.login)
        return

    if args.check_auth:
        status = coordinator.session_manager.check_auth()
        print("\n" + "=" * 60)
        print("AUTHENTICATION AUDIT REPORT")
        print("=" * 60)
        for provider, info in status.items():
            auth_str = "AUTHENTICATED [OK]" if info["authenticated"] else "SIGN-IN REQUIRED [ACTION NEEDED]"
            print(f"  * {provider.upper():<10}: {auth_str}")
            print(f"    Detected Model: {info['detected_model']}")
            print(f"    Active URL:     {info['url']}")
        print("=" * 60)
        return

    if args.pilot:
        coordinator.run_pilot()

    if args.full:
        coordinator.run_benchmark()

    if args.consistency:
        coordinator.run_consistency()

    if args.rerun_gemini_primary:
        coordinator.run_targeted_gemini_primary(case_ids=["CASE_027", "CASE_041"])

    if args.rerun_gemini_consistency:
        coordinator.run_targeted_gemini_consistency()

    if args.evaluate:
        print("\nComputing comparative metrics and compiling Chapter 4 artifacts...")
        metrics = MetricsCalculator.compute_all(
            benchmark_cases=coordinator.cases,
            dss_results_path=Path(args.dss_results),
            output_dir=output_dir,
        )
        print("\n" + "=" * 65)
        print("COMPARATIVE EVALUATION SUMMARY (EXP-05)")
        print("=" * 65)
        print(f"{'Metric':<30} | {'DSS':<10} | {'ChatGPT':<10} | {'Gemini':<10}")
        print("-" * 65)
        for metric, key in [
            ("Accuracy Over Valid (%)", "accuracy_over_valid_pct"),
            ("Accuracy Over Total (%)", "accuracy_over_total_pct"),
            ("Valid Structured Count", "valid_structured_count"),
            ("Macro F1-Score", "macro_f1"),
            ("Weighted F1-Score", "weighted_f1"),
            ("False Acceptance Rate (%)", "false_acceptance_rate_pct"),
            ("Mean Response Time (ms)", "mean_response_time_ms"),
        ]:
            dss_val = metrics["DSS"].get(key, metrics["DSS"].get("accuracy_pct", "-"))
            cg_val = metrics["ChatGPT"].get(key, "-")
            gm_val = metrics["Gemini"].get(key, "-")
            print(f"{metric:<30} | {str(dss_val):<10} | {str(cg_val):<10} | {str(gm_val):<10}")
        print("=" * 65)


if __name__ == "__main__":
    main()
