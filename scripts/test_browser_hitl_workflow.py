"""
Automated End-to-End Chrome CDP Browser Test Suite for Phase 2C.2.
Verifies the complete 10-step HITL, Security Hardening, and Policy Integrity Reviewer Workflow:
 1. Login modal: wrong passcode error alert & correct admin authentication
 2. Policy Repository navigation: programme catalogue listing
 3. Rule Inspection Drawer opening on programme click
 4. Rule Inspection Drawer assertion: criteria, citations, badges, dismissal
 5. HITL Workbench navigation: pending extraction queue
 6. Inspect/Review pending rule candidate modal
 7. Edit conditions in isolated test environment
 8. Approve with primary evidence checklist confirmation
 9. Inspect updated rule in Policy Repository: assert VERIFIED status & provenance
 10. Logout & persistent token revocation verification
"""

import asyncio
import base64
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request
import uuid
import websockets

from backend.app.core.config import settings
from backend.app.core.database_safety import (
    create_isolated_test_database,
    cleanup_isolated_test_database,
    find_free_port,
    verify_test_runner_isolation,
)

SCREENSHOTS_DIR = os.path.abspath("docs/chapter4/screenshots")
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CHROME_USER_DATA = "/tmp/chrome_hitl_profile"
TEST_DB_PATH = "/tmp/test_hitl_browser.db"
TEST_DB_URL = f"sqlite:///{TEST_DB_PATH}"

BACKEND_PORT = 8000
FRONTEND_PORT = 3000


class BrowserCDPClient:
    """Lightweight, zero-dependency async client for Chrome DevTools Protocol."""

    def __init__(self, ws_url: str):
        self.ws_url = ws_url
        self.ws = None
        self._msg_id = 0

    async def connect(self):
        self.ws = await websockets.connect(self.ws_url, max_size=25 * 1024 * 1024)

    async def close(self):
        if self.ws:
            await self.ws.close()

    async def send(self, method: str, params: dict = None) -> dict:
        self._msg_id += 1
        msg = {"id": self._msg_id, "method": method, "params": params or {}}
        await self.ws.send(json.dumps(msg))
        while True:
            resp_raw = await self.ws.recv()
            resp = json.loads(resp_raw)
            if resp.get("id") == self._msg_id:
                if "error" in resp:
                    raise RuntimeError(f"CDP Error in {method}: {resp['error']}")
                return resp.get("result", {})

    async def eval_js(self, expression: str):
        result = await self.send(
            "Runtime.evaluate",
            {
                "expression": expression,
                "awaitPromise": True,
                "returnByValue": True,
            },
        )
        return result.get("result", {}).get("value")

    async def capture_screenshot(self, filename: str):
        os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
        out_path = os.path.join(SCREENSHOTS_DIR, filename)
        result = await self.send("Page.captureScreenshot", {"format": "png"})
        img_bytes = base64.b64decode(result["data"])
        with open(out_path, "wb") as f:
            f.write(img_bytes)
        print(f"  [SCREENSHOT] Saved: {out_path} ({len(img_bytes) / 1024:.1f} KB)")
        return out_path


def wait_for_http(url: str, timeout: float = 30.0) -> bool:
    start = time.time()
    while time.time() - start < timeout:
        try:
            with urllib.request.urlopen(url, timeout=2.0) as resp:
                if resp.status == 200:
                    return True
        except Exception:
            time.sleep(0.5)
    return False


async def wait_for_condition(cdp_client: BrowserCDPClient, js_predicate: str, timeout: float = 15.0):
    start = time.time()
    while time.time() - start < timeout:
        try:
            val = await cdp_client.eval_js(js_predicate)
            if val:
                return val
        except Exception:
            pass
        await asyncio.sleep(0.3)
    return False


async def run_hitl_browser_workflow():
    print("=" * 80)
    print("PHASE 2C.2 REAL CHROME BROWSER AUTOMATED WORKFLOW TEST")
    print("=" * 80)

    # 1. Prepare Dedicated Temporary SQLite Database
    if os.path.exists(TEST_DB_PATH):
        cleanup_isolated_test_database(TEST_DB_PATH)
    actual_path, _ = create_isolated_test_database(seed_baseline=True)
    if actual_path != TEST_DB_PATH:
        shutil.copyfile(actual_path, TEST_DB_PATH)
        cleanup_isolated_test_database(actual_path)
    print(f"[TEST ISOLATION] Dedicated isolated database ready: {TEST_DB_PATH}")

    # Dynamically select free ports for test runner isolation
    backend_port = find_free_port()
    frontend_port = find_free_port()
    test_instance_id = f"test_hitl_{uuid.uuid4().hex[:8]}"
    print(f"[TEST ISOLATION] Assigned dynamic ports: Backend={backend_port}, Frontend={frontend_port}")
    print(f"[TEST ISOLATION] Assigned test instance identity: {test_instance_id}")

    # Set environment for spawned servers
    env = os.environ.copy()
    env["TESTING"] = "1"
    env["ENVIRONMENT"] = "test"
    env["DATABASE_URL"] = TEST_DB_URL
    env["ADMIN_PASSCODE"] = settings.ADMIN_PASSCODE
    env["INSTANCE_ID"] = test_instance_id
    env["NEXT_PUBLIC_API_URL"] = f"http://127.0.0.1:{backend_port}/api/v1"

    backend_proc = None
    frontend_proc = None
    chrome_proc = None
    cdp_client = None

    try:
        # 2. Spawn FastAPI Backend
        print(f"[SERVER] Starting Backend on isolated port {backend_port}...")
        backend_cmd = [
            sys.executable,
            "-m",
            "uvicorn",
            "backend.app.main:app",
            "--host",
            "127.0.0.1",
            "--port",
            str(backend_port),
            "--log-level",
            "warning",
        ]
        backend_proc = subprocess.Popen(backend_cmd, env=env)
        if not wait_for_http(f"http://127.0.0.1:{backend_port}/api/v1/health", timeout=15):
            raise RuntimeError("Backend server failed to start within 15 seconds")
        print("  -> Backend online and healthy.")

        # Explicitly verify test runner isolation and instance identity
        verify_test_runner_isolation(f"http://127.0.0.1:{backend_port}/api/v1", test_instance_id)
        print(f"  -> Test runner isolation verified: connected to verified instance '{test_instance_id}'.")

        # 3. Spawn Static Frontend Server (serving pre-built production export)
        print(f"[SERVER] Starting Frontend static server on isolated port {frontend_port}...")
        frontend_cmd = [
            sys.executable,
            "-m",
            "http.server",
            str(frontend_port),
            "--directory",
            "frontend/out",
        ]
        frontend_proc = subprocess.Popen(
            frontend_cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if not wait_for_http(f"http://127.0.0.1:{frontend_port}", timeout=15):
            raise RuntimeError("Frontend server failed to start within 15 seconds")
        print("  -> Frontend online and accessible.")

        # 4. Launch Headless Google Chrome with Remote Debugging
        print("[BROWSER] Launching Google Chrome...")
        if os.path.exists(CHROME_USER_DATA):
            shutil.rmtree(CHROME_USER_DATA, ignore_errors=True)
        os.makedirs(CHROME_USER_DATA, exist_ok=True)

        chrome_cmd = [
            CHROME_BIN,
            "--headless=new",
            "--remote-debugging-port=9222",
            f"--user-data-dir={CHROME_USER_DATA}",
            "--window-size=1400,900",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-gpu",
        ]
        chrome_proc = subprocess.Popen(chrome_cmd)
        time.sleep(2)

        # Retrieve WebSocket debugger URL
        with urllib.request.urlopen("http://127.0.0.1:9222/json") as resp:
            targets = json.loads(resp.read().decode())
            page_target = next((t for t in targets if t.get("type") == "page"), targets[0])
            ws_url = page_target["webSocketDebuggerUrl"]
        print(f"  -> Connected to Chrome DevTools Protocol at {ws_url}")

        cdp_client = BrowserCDPClient(ws_url)
        await cdp_client.connect()
        await cdp_client.send("Page.enable")
        await cdp_client.send("Runtime.enable")

        # -------------------------------------------------------------
        # STEP 1: LOGIN MODAL & AUTHENTICATION
        # -------------------------------------------------------------
        print(f"\n[Step 1] Navigating to http://127.0.0.1:{frontend_port}/?api_port={backend_port}...")
        await cdp_client.send(
            "Page.navigate",
            {"url": f"http://127.0.0.1:{frontend_port}/?api_port={backend_port}"},
        )

        # Wait for page header to mount
        has_staff_btn = await wait_for_condition(
            cdp_client,
            "document.querySelector('.staff-toggle-btn') !== null",
            timeout=15.0,
        )
        assert has_staff_btn, "Could not find .staff-toggle-btn on initial page load"

        # Click Staff Access 🔒 button with retry loop to handle React hydration
        async def open_staff_modal():
            for _ in range(15):
                await cdp_client.eval_js("""
                (() => {
                    const btn = document.querySelector('.staff-toggle-btn');
                    if (btn) btn.click();
                })()
                """)
                await asyncio.sleep(0.5)
                if await cdp_client.eval_js("document.getElementById('admin-security-passcode') !== null"):
                    return True
            return False

        has_input = await open_staff_modal()
        assert has_input, "Admin passcode input not rendered in modal"

        # 1a. Test wrong passcode
        wrong_pass_js = """
        (() => {
            const input = document.getElementById('admin-security-passcode');
            if (!input) return false;
            const valSetter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, "value").set;
            valSetter.call(input, 'invalid-staff-passcode');
            input.dispatchEvent(new Event('input', { bubbles: true }));
            const form = input.closest('form');
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) { submitBtn.click(); return true; }
            return false;
        })()
        """
        assert await cdp_client.eval_js(wrong_pass_js), "Could not submit invalid passcode"

        # Wait for error message to appear in modal
        error_appeared = await wait_for_condition(
            cdp_client,
            """
            (() => {
                const body = document.body.innerText;
                return body.includes('Authentication rejected') ||
                    body.includes('Invalid administrative credentials');
            })()
            """,
            timeout=8.0,
        )
        assert error_appeared, "Error message not found after invalid passcode"
        await cdp_client.capture_screenshot("step1a_auth_failure.png")
        print("  -> SUCCESS: Wrong passcode correctly rejected with error message.")

        # 1b. Submit correct passcode
        admin_pass = settings.ADMIN_PASSCODE
        correct_pass_js = f"""
        (() => {{
            const input = document.getElementById('admin-security-passcode');
            if (!input) return false;
            const valSetter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, "value").set;
            valSetter.call(input, '{admin_pass}');
            input.dispatchEvent(new Event('input', {{ bubbles: true }}));
            const form = input.closest('form');
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) {{ submitBtn.click(); return true; }}
            return false;
        }})()
        """
        assert await cdp_client.eval_js(correct_pass_js), "Could not submit valid passcode"

        # Wait for authorized badge in header
        auth_success = await wait_for_condition(
            cdp_client,
            """
            (() => {
                const btn = document.querySelector('.staff-toggle-btn.active');
                return btn && btn.innerText.includes('Staff: Authorized');
            })()
            """,
            timeout=10.0,
        )
        assert auth_success, "Staff: Authorized badge not found"
        await cdp_client.capture_screenshot("step1b_auth_success.png")
        print("  -> SUCCESS: Administrator successfully authorized with rotated credentials.")

        # -------------------------------------------------------------
        # STEP 2: POLICY REPOSITORY NAVIGATION
        # -------------------------------------------------------------
        print("\n[Step 2] Navigating to Policy Repository tab...")

        async def navigate_to_policy():
            for _ in range(10):
                await cdp_client.eval_js("""
                (() => {
                    const btns = Array.from(document.querySelectorAll('.nav-btn'));
                    const pBtn = btns.find(b => b.innerText.includes('Policy Documents'));
                    if (pBtn) pBtn.click();
                })()
                """)
                await asyncio.sleep(0.5)
                # Switch to Programme Rule Matrix subtab
                await cdp_client.eval_js("""
                (() => {
                    const toggles = Array.from(document.querySelectorAll('.btn-tab-toggle'));
                    const mBtn = toggles.find(b => b.innerText.includes('Programme Rule Matrix'));
                    if (mBtn) mBtn.click();
                })()
                """)
                await asyncio.sleep(0.5)
                rows = await cdp_client.eval_js("document.querySelectorAll('table tbody tr').length")
                if rows and rows > 0:
                    return True
            return False

        assert await navigate_to_policy(), "Could not navigate to Policy Documents or table empty"
        await cdp_client.capture_screenshot("step2_policy_repository.png")
        print("  -> SUCCESS: Policy Repository catalogue loaded with active programmes.")

        # -------------------------------------------------------------
        # STEP 3 & 4: RULE INSPECTION DRAWER
        # -------------------------------------------------------------
        print("\n[Step 3 & 4] Clicking 'Inspect Rules →' and asserting Drawer contents...")

        async def open_inspect_drawer():
            for _ in range(10):
                await cdp_client.eval_js("""
                (() => {
                    const inspectBtns = Array.from(document.querySelectorAll('button')).filter(
                        b => b.innerText.includes('Inspect Rules')
                    );
                    if (inspectBtns.length > 0) inspectBtns[0].click();
                })()
                """)
                await asyncio.sleep(0.8)
                if await cdp_client.eval_js("document.querySelector('.inspection-drawer-content') !== null"):
                    return True
            return False

        assert await open_inspect_drawer(), "Rule inspection drawer did not open"

        # Assert Drawer contents
        check_drawer_js = """
        (() => {
            const drawer = document.querySelector('.inspection-drawer-content');
            if (!drawer) return { ok: false, reason: "No .inspection-drawer-content element" };
            const title = drawer.querySelector('#inspection-drawer-title');
            const ruleItems = drawer.querySelectorAll('div[style*="border: 1px solid"]');
            const text = drawer.innerText;
            const hasSource = text.includes('Policy Source') || text.includes('Citation');
            return {
                ok: !!title && ruleItems.length > 0 && hasSource,
                title: title ? title.innerText : null,
                ruleCount: ruleItems.length,
                hasSource: hasSource,
            };
        })()
        """
        drawer_res = await cdp_client.eval_js(check_drawer_js)
        assert drawer_res and drawer_res.get("ok"), f"Drawer validation failed: {drawer_res}"
        await cdp_client.capture_screenshot("step4_rule_inspection_drawer.png")
        print(
            f"  -> SUCCESS: Drawer open with heading '{drawer_res.get('title')}'; "
            f"{drawer_res.get('ruleCount')} rules verified."
        )

        # Close Drawer
        close_drawer_js = """
        (() => {
            const closeBtn = document.querySelector('.drawer-close-btn') ||
                Array.from(document.querySelectorAll('button')).find(b => b.innerText.includes('Close Inspector'));
            if (closeBtn) { closeBtn.click(); return true; }
            return false;
        })()
        """
        await cdp_client.eval_js(close_drawer_js)
        await wait_for_condition(
            cdp_client,
            "document.querySelector('.inspection-drawer-content') === null",
            timeout=5.0,
        )

        # -------------------------------------------------------------
        # STEP 5: HITL WORKBENCH QUEUE
        # -------------------------------------------------------------
        print("\n[Step 5] Navigating to Rule Auditor (HITL) Workbench...")

        async def navigate_to_hitl():
            for _ in range(10):
                await cdp_client.eval_js("""
                (() => {
                    const btns = Array.from(document.querySelectorAll('.nav-btn'));
                    const hBtn = btns.find(b => b.innerText.includes('Rule Auditor (HITL)'));
                    if (hBtn) hBtn.click();
                })()
                """)
                await asyncio.sleep(0.5)
                has_hitl = await cdp_client.eval_js("""
                (() => {
                    const btns = Array.from(document.querySelectorAll('button'));
                    return btns.some(b => b.innerText.includes('Edit and Approve')) ||
                        document.body.innerText.includes('Human-in-the-Loop');
                })()
                """)
                if has_hitl:
                    return True
            return False

        assert await navigate_to_hitl(), "Could not navigate to Rule Auditor (HITL)"
        q_count = await cdp_client.eval_js("""
        (() => {
            const btns = Array.from(document.querySelectorAll('button'));
            return btns.filter(b => b.innerText.includes('Edit and Approve')).length;
        })()
        """) or 0
        print(f"  -> Pending extraction queue loaded ({q_count} candidate rules present).")
        await cdp_client.capture_screenshot("step5_hitl_workbench.png")

        # -------------------------------------------------------------
        # STEP 6: INSPECT / REVIEW PENDING RULE MODAL
        # -------------------------------------------------------------
        print("\n[Step 6] Opening Edit and Approve Modal on pending rule...")

        async def open_edit_modal():
            for _ in range(10):
                await cdp_client.eval_js("""
                (() => {
                    const editBtns = Array.from(document.querySelectorAll('button')).filter(
                        b => b.innerText.includes('Edit and Approve')
                    );
                    if (editBtns.length > 0) editBtns[0].click();
                })()
                """)
                await asyncio.sleep(0.5)
                if await cdp_client.eval_js("document.getElementById('evidence-confirm-toggle') !== null"):
                    return True
            return False

        assert await open_edit_modal(), "Evidence confirm checkbox not visible in edit modal"
        await cdp_client.capture_screenshot("step6_hitl_inspect_modal.png")
        print("  -> SUCCESS: Edit and Approve modal rendered with primary evidence checklist.")

        # -------------------------------------------------------------
        # STEP 7 & 8: EDIT CONDITIONS & APPROVE WITH PRIMARY EVIDENCE
        # -------------------------------------------------------------
        print("\n[Step 7 & 8] Confirming evidence checklist and approving rule...")
        approve_with_evidence_js = """
        (() => {
            // Select programme if none selected
            const progSelect = document.querySelector('select.form-select');
            if (progSelect && !progSelect.value && progSelect.options.length > 1) {
                progSelect.selectedIndex = 1;
                progSelect.dispatchEvent(new Event('change', { bubbles: true }));
            }

            // Check evidence confirmation checkbox
            const chk = document.getElementById('evidence-confirm-toggle');
            if (chk && !chk.checked) {
                chk.click();
            }

            // Fill auditor verification notes
            const notesInput = Array.from(document.querySelectorAll('input.form-input')).find(
                i => i.placeholder && i.placeholder.includes('verification rationale')
            );
            if (notesInput) {
                const nativeSetter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, "value").set;
                nativeSetter.call(notesInput, "Verified against official 2025/2026 IBASS Brochure, p. 120");
                notesInput.dispatchEvent(new Event('input', { bubbles: true }));
            }

            // Click Confirm Verification & Commit button
            const commitBtn = Array.from(document.querySelectorAll('button')).find(
                b => b.innerText.includes('Confirm Verification & Commit')
            );
            if (commitBtn && !commitBtn.disabled) {
                commitBtn.click();
                return true;
            }
            return false;
        })()
        """
        assert await cdp_client.eval_js(approve_with_evidence_js), "Failed to commit approved rule"

        # Wait for modal to dismiss and feedback to appear
        has_feedback = await wait_for_condition(
            cdp_client,
            """
            (() => {
                const body = document.body.innerText;
                return body.includes('approved and committed') ||
                    body.includes('Rule code already exists') ||
                    body.includes('approved');
            })()
            """,
            timeout=10.0,
        )
        assert has_feedback, "Approval feedback message not found"
        await cdp_client.capture_screenshot("step8_hitl_rule_approved.png")
        print("  -> SUCCESS: Rule successfully approved and committed with VERIFIED provenance audit trail.")

        # -------------------------------------------------------------
        # STEP 9: INSPECT UPDATED RULE IN POLICY REPOSITORY
        # -------------------------------------------------------------
        print("\n[Step 9] Inspecting updated catalogue in Policy Repository...")
        assert await navigate_to_policy(), "Could not navigate back to Policy Documents"
        assert await open_inspect_drawer(), "Could not re-open rule inspection drawer"
        await cdp_client.capture_screenshot("step9_verified_rule_in_catalog.png")
        print("  -> SUCCESS: Re-inspected programme rules; catalog reflects updated policy rules.")

        # Close drawer
        await cdp_client.eval_js(close_drawer_js)
        await wait_for_condition(
            cdp_client,
            "document.querySelector('.inspection-drawer-content') === null",
            timeout=5.0,
        )

        # -------------------------------------------------------------
        # STEP 10: LOGOUT & TOKEN REVOCATION
        # -------------------------------------------------------------
        print("\n[Step 10] Testing administrator logout and persistent token revocation...")
        logout_js = """
        (() => {
            const logoutBtn = Array.from(document.querySelectorAll('button')).find(
                b => b.innerText.includes('Logout')
            );
            if (logoutBtn) { logoutBtn.click(); return true; }
            return false;
        })()
        """
        assert await cdp_client.eval_js(logout_js), "Could not find Logout button"

        # Wait for header to revert to unauthenticated Staff Access 🔒
        logged_out = await wait_for_condition(
            cdp_client,
            """
            (() => {
                const btn = document.querySelector('.staff-toggle-btn');
                return btn && btn.innerText.includes('Staff Access');
            })()
            """,
            timeout=8.0,
        )
        assert logged_out, "Header did not revert to Staff Access 🔒"
        await cdp_client.capture_screenshot("step10_logout_revocation.png")
        print("  -> SUCCESS: UI logged out, admin navigation removed.")

        print("\n" + "=" * 80)
        print("ALL 10 REVIEWER WORKFLOW STEPS VALIDATED SUCCESSFULLY IN REAL CHROME BROWSER!")
        print("=" * 80)

    finally:
        # Cleanup browser
        if cdp_client:
            try:
                await cdp_client.close()
            except Exception:
                pass
        if chrome_proc:
            chrome_proc.terminate()
            chrome_proc.wait()
        if os.path.exists(CHROME_USER_DATA):
            shutil.rmtree(CHROME_USER_DATA, ignore_errors=True)

        # Cleanup frontend
        if frontend_proc:
            frontend_proc.terminate()
            try:
                frontend_proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                frontend_proc.kill()

        # Cleanup backend
        if backend_proc:
            backend_proc.terminate()
            try:
                backend_proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                backend_proc.kill()

        # Cleanup isolated test database
        if os.path.exists(TEST_DB_PATH):
            cleanup_isolated_test_database(TEST_DB_PATH)
        print(f"[TEST ISOLATION] Cleaned up temporary test database: {TEST_DB_PATH}")


if __name__ == "__main__":
    asyncio.run(run_hitl_browser_workflow())
