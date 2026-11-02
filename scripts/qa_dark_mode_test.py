import asyncio
import json
import urllib.request
import subprocess
import os
import time
import base64
import websockets

SCREENSHOTS_DIR = "/Users/ayonbamigbe/Documents/MSC_SW/DIssertation/my work/DSS_implementation/docs/screenshots"
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CHROME_PORT = 9222
USER_DATA_DIR = "/tmp/chrome_qa_session_2"

async def run_full_qa():
    chrome_proc = subprocess.Popen([
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--remote-debugging-port={CHROME_PORT}",
        f"--user-data-dir={USER_DATA_DIR}",
        "--window-size=1440,900",
        "about:blank"
    ])
    
    time.sleep(1.5)
    
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{CHROME_PORT}/json") as response:
            targets = json.loads(response.read().decode())
            ws_url = targets[0]["webSocketDebuggerUrl"]

        async with websockets.connect(ws_url) as ws:
            msg_id = 0

            async def send_cmd(method, params=None):
                nonlocal msg_id
                msg_id += 1
                cmd = {"id": msg_id, "method": method, "params": params or {}}
                await ws.send(json.dumps(cmd))
                while True:
                    res = json.loads(await ws.recv())
                    if res.get("id") == msg_id:
                        return res.get("result", {})

            await send_cmd("Page.enable")
            await send_cmd("Runtime.enable")
            await send_cmd("Page.navigate", {"url": "http://localhost:3000"})
            await asyncio.sleep(2.0)

            # Set dark mode
            setup_script = """
            localStorage.setItem('uniadmission_theme', 'dark');
            document.documentElement.setAttribute('data-theme', 'dark');
            window.location.reload();
            """
            await send_cmd("Runtime.evaluate", {"expression": setup_script})
            await asyncio.sleep(2.0)

            # Click Check Eligibility
            click_wiz = """
            (() => {
                const btns = Array.from(document.querySelectorAll('nav button'));
                const wizBtn = btns.find(b => b.innerText.includes('Check Eligibility'));
                if (wizBtn) { wizBtn.click(); return true; }
                return false;
            })()
            """
            await send_cmd("Runtime.evaluate", {"expression": click_wiz})
            await asyncio.sleep(1.0)

            # Screenshot Step 1
            ss1 = await send_cmd("Page.captureScreenshot")
            with open(f"{SCREENSHOTS_DIR}/qa_dark_wizard_step1.png", "wb") as f:
                f.write(base64.b64decode(ss1["data"]))
            print("Captured: qa_dark_wizard_step1.png")

            # Advance to Step 4 and run evaluation
            advance_script = """
            (() => {
                // Click next step 1 -> 2
                const n1 = Array.from(document.querySelectorAll('button')).find(b => b.innerText.includes('Continue to JAMB'));
                if (n1) n1.click();
            })()
            """
            await send_cmd("Runtime.evaluate", {"expression": advance_script})
            await asyncio.sleep(0.5)

            advance_step2 = """
            (() => {
                const n2 = Array.from(document.querySelectorAll('button')).find(b => b.innerText.includes("Continue to O'Level"));
                if (n2) n2.click();
            })()
            """
            await send_cmd("Runtime.evaluate", {"expression": advance_step2})
            await asyncio.sleep(0.5)

            advance_step3 = """
            (() => {
                const n3 = Array.from(document.querySelectorAll('button')).find(b => b.innerText.includes('Continue to Review'));
                if (n3) n3.click();
            })()
            """
            await send_cmd("Runtime.evaluate", {"expression": advance_step3})
            await asyncio.sleep(0.5)

            # Run evaluation
            run_eval = """
            (() => {
                const evalBtn = Array.from(document.querySelectorAll('button')).find(b => b.innerText.includes('Check My Eligibility Now'));
                if (evalBtn) { evalBtn.click(); return true; }
                return false;
            })()
            """
            await send_cmd("Runtime.evaluate", {"expression": run_eval})
            await asyncio.sleep(2.0)

            # Capture results in dark mode
            ss_res = await send_cmd("Page.captureScreenshot")
            with open(f"{SCREENSHOTS_DIR}/qa_dark_results.png", "wb") as f:
                f.write(base64.b64decode(ss_res["data"]))
            print("Captured: qa_dark_results.png")

            # Verify no button in the document has white background with white text
            audit_contrast = """
            (() => {
                const allElements = Array.from(document.querySelectorAll('button, a, select, input, .stat-pill, .chat-chip'));
                const offending = [];
                for (const el of allElements) {
                    const cs = window.getComputedStyle(el);
                    const bg = cs.backgroundColor.replace(/\\s+/g, '');
                    const color = cs.color.replace(/\\s+/g, '');
                    const isWhiteBg = bg === 'rgb(255,255,255)' || bg === 'rgb(249,250,251)';
                    const isWhiteColor = color === 'rgb(255,255,255)' || color === 'rgb(249,250,251)';
                    if (isWhiteBg && isWhiteColor && el.innerText.trim().length > 0) {
                        offending.push({ tag: el.tagName, text: el.innerText.trim(), bg, color });
                    }
                }
                return { totalChecked: allElements.length, offendingCount: offending.length, offending };
            })()
            """
            contrast_res = await send_cmd("Runtime.evaluate", {"expression": audit_contrast, "returnByValue": True})
            print("Global Contrast Audit Result:", contrast_res.get("result", {}).get("value", {}))

    finally:
        chrome_proc.terminate()
        chrome_proc.wait()

if __name__ == "__main__":
    asyncio.run(run_full_qa())
