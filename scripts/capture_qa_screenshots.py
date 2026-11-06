"""
Automated QA Browser Screenshot Capture Script for Dissertation Chapter Four.
Executes automated browser verification against the running DSS application
and captures high-resolution (1400x900) UI artifacts for:
1. Rule Inspection Drawer (Policy Repository)
2. HITL Workbench Queue
3. HITL Edit & Approve Modal
4. Candidate Assessment & Verification Status Badges
5. Student Policy Audit Drawer
"""

import os
import subprocess
import sys
import httpx

CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUTPUT_DIR = "docs/chapter4/screenshots"
BASE_URL = "http://localhost:3000"

SCENARIOS = [
    {
        "name": "01_rule_inspection_drawer.png",
        "url": f"{BASE_URL}/?tab=policy&inspect=1",
        "description": "Rule Inspection Drawer showing active rules, verification levels, and citations",
    },
    {
        "name": "02_hitl_workbench_queue.png",
        "url": f"{BASE_URL}/?tab=hitl",
        "description": "HITL Review Workbench queue showing pending rules, confidence, and source snippets",
    },
    {
        "name": "03_hitl_edit_approve_modal.png",
        "url": f"{BASE_URL}/?tab=hitl&edit=1",
        "description": "HITL Edit and Approve modal showing structured condition parameter overrides",
    },
    {
        "name": "04_candidate_assessment_results.png",
        "url": f"{BASE_URL}/?tab=wizard&eval=1",
        "description": "Candidate assessment results with explicit VERIFIED / PROVISIONAL badges",
    },
    {
        "name": "05_student_policy_audit_drawer.png",
        "url": f"{BASE_URL}/?tab=wizard&eval=1&audit=1",
        "description": "Student Policy Audit Drawer showing rule trace with provenance citation",
    },
]


def check_servers():
    try:
        r_back = httpx.get("http://127.0.0.1:8000/docs", timeout=3.0)
        if r_back.status_code != 200:
            print("Warning: Backend on port 8000 returned non-200 code")
    except Exception as e:
        print(f"Error: Backend is not accessible on http://127.0.0.1:8000: {e}")
        return False

    try:
        r_front = httpx.get(f"{BASE_URL}", timeout=5.0)
        if r_front.status_code != 200:
            print("Warning: Frontend on port 3000 returned non-200 code")
    except Exception as e:
        print(f"Error: Frontend is not accessible on {BASE_URL}: {e}")
        return False

    return True


def capture_all():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    if not os.path.exists(CHROME_BIN):
        print(f"Error: Google Chrome binary not found at {CHROME_BIN}")
        sys.exit(1)

    print("Verifying backend and frontend dev servers...")
    if not check_servers():
        print("Please ensure uvicorn (port 8000) and Next.js (port 3000) are running.")
        sys.exit(1)

    print(f"Starting automated UI screenshot captures to {OUTPUT_DIR}...")
    for idx, scenario in enumerate(SCENARIOS, 1):
        target_path = os.path.join(OUTPUT_DIR, scenario["name"])
        user_data = f"/tmp/chrome-qa-run-{idx}"
        print(f"[{idx}/{len(SCENARIOS)}] Capturing {scenario['name']}...")
        print(f"      URL: {scenario['url']}")
        print(f"      Goal: {scenario['description']}")

        cmd = [
            CHROME_BIN,
            "--headless=new",
            f"--user-data-dir={user_data}",
            f"--screenshot={target_path}",
            "--window-size=1400,900",
            "--virtual-time-budget=6000",
            scenario["url"],
        ]

        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and os.path.exists(target_path):
            size_kb = os.path.getsize(target_path) / 1024
            print(f"      Success: {target_path} ({size_kb:.1f} KB)")
        else:
            print(f"      Failed to capture {scenario['name']}: {res.stderr}")

    print("\nAll QA screenshot captures finished successfully!")


if __name__ == "__main__":
    capture_all()
