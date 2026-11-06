import asyncio
import json
import os
import subprocess
import time
import urllib.request
import websockets

CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CDP_PORT = 9222
TARGET_URL = "https://dss-implementation.vercel.app/?tab=wizard"
OUTPUT_DIR = "docs/chapter4/screenshots"


async def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Launching Chrome with CDP on port {CDP_PORT}...")
    chrome_proc = subprocess.Popen([
        CHROME_BIN,
        "--headless=new",
        f"--remote-debugging-port={CDP_PORT}",
        "--disable-gpu",
        "--window-size=1400,900",
        "about:blank",
    ])

    await asyncio.sleep(2)

    try:
        # Get target tab websocket URL
        with urllib.request.urlopen(f"http://127.0.0.1:{CDP_PORT}/json/list") as resp:
            tabs = json.loads(resp.read().decode())
            target_tab = next((t for t in tabs if t.get("type") == "page"), tabs[0])
            ws_url = target_tab["webSocketDebuggerUrl"]

        print(f"Connecting to Chrome tab: {ws_url}")
        async with websockets.connect(ws_url, max_size=20 * 1024 * 1024) as ws:
            msg_id = 0

            async def send_cmd(method, params=None):
                nonlocal msg_id
                msg_id += 1
                curr_id = msg_id
                payload = {"id": curr_id, "method": method, "params": params or {}}
                await ws.send(json.dumps(payload))
                while True:
                    resp_raw = await ws.recv()
                    data = json.loads(resp_raw)
                    if data.get("id") == curr_id:
                        return data.get("result", {})
                    # Print interesting events
                    if data.get("method") == "Network.requestWillBeSent":
                        req = data["params"]["request"]
                        if "/api/v1" in req["url"]:
                            print(f"  [NET >>] {req['method']} {req['url']}")
                    elif data.get("method") == "Network.responseReceived":
                        res = data["params"]["response"]
                        if "/api/v1" in res["url"]:
                            print(f"  [NET <<] {res['status']} {res['url']} (took {res.get('responseTime', 0)})")
                    elif data.get("method") == "Network.loadingFailed":
                        params = data["params"]
                        print(f"  [NET FAIL] Request {params['requestId']} failed: {params.get('errorText')}")
                    elif data.get("method") == "Runtime.consoleAPICalled":
                        args = [str(a.get("value", a.get("description", ""))) for a in data["params"]["args"]]
                        print(f"  [CONSOLE] {' '.join(args)}")

            # Enable CDP domains
            await send_cmd("Page.enable")
            await send_cmd("Network.enable")
            await send_cmd("Runtime.enable")

            print(f"\nNavigating to {TARGET_URL}...")
            t_nav_start = time.time()
            await send_cmd("Page.navigate", {"url": TARGET_URL})

            # Wait for load event
            await asyncio.sleep(6)
            t_nav_end = time.time()
            print(f"Initial page loaded in {t_nav_end - t_nav_start:.2f}s")

            # Evaluate page state
            title_res = await send_cmd("Runtime.evaluate", {"expression": "document.title"})
            print(f"Page Title: {title_res.get('result', {}).get('value')}")

            # Take initial screenshot
            ss_data = await send_cmd("Page.captureScreenshot")
            with open(f"{OUTPUT_DIR}/live_vercel_01_loaded.png", "wb") as f:
                import base64
                f.write(base64.b64decode(ss_data["data"]))
            print("Captured live_vercel_01_loaded.png")

            # Wait for institutions and programmes to load into selects
            print("\nWaiting for institutional catalog to populate Step 1 selects...")
            for w in range(20):
                step1_check = await send_cmd("Runtime.evaluate", {
                    "expression": """
                    (() => {
                        const selects = Array.from(document.querySelectorAll('select'));
                        const ready = selects.length >= 2 && selects[0].options.length > 1 && selects[1].options.length > 0;
                        return { ready, count: selects.length };
                    })()
                    """
                })
                res_val = step1_check.get("result", {}).get("value", {})
                if res_val.get("ready"):
                    print(f"Step 1 selects ready after {w * 0.5:.1f}s.")
                    break
                await asyncio.sleep(0.5)

            # Check Step 1 state
            step1_status = await send_cmd("Runtime.evaluate", {
                "expression": """
                (() => {
                    const selects = Array.from(document.querySelectorAll('select'));
                    return {
                        selectCount: selects.length,
                        instValue: selects[0] ? selects[0].value : null,
                        progValue: selects[1] ? selects[1].value : null
                    };
                })()
                """
            })
            print(f"Step 1 Selects: {step1_status.get('result', {}).get('value')}")

            # Click "Continue to JAMB Details →" (Step 1 -> Step 2)
            print("\nProgressing Step 1 -> Step 2...")
            res_step1 = await send_cmd("Runtime.evaluate", {
                "expression": """
                (() => {
                    const btns = Array.from(document.querySelectorAll('button'));
                    const nextBtn = btns.find(b => b.textContent && b.textContent.includes('Continue to JAMB Details'));
                    if (nextBtn) { nextBtn.click(); return 'Clicked Continue to JAMB Details'; }
                    return 'Step 1 Next button not found';
                })()
                """
            })
            print(f"Step 1 Action: {res_step1.get('result', {}).get('value')}")
            await asyncio.sleep(1.5)

            # Click "Continue to O'Level Results →" (Step 2 -> Step 3)
            print("\nProgressing Step 2 -> Step 3...")
            res_step2 = await send_cmd("Runtime.evaluate", {
                "expression": """
                (() => {
                    const btns = Array.from(document.querySelectorAll('button'));
                    const nextBtn = btns.find(b => b.textContent && (
                        b.textContent.includes('Continue to O') ||
                        b.textContent.includes('O\'Level') ||
                        b.textContent.includes('O’Level')
                    ));
                    if (nextBtn) { nextBtn.click(); return 'Clicked Continue to O-Level'; }
                    return 'Step 2 Next button not found';
                })()
                """
            })
            print(f"Step 2 Action: {res_step2.get('result', {}).get('value')}")
            await asyncio.sleep(1.5)

            # Click "Continue to Review & Check →" (Step 3 -> Step 4)
            print("\nProgressing Step 3 -> Step 4...")
            res_step3 = await send_cmd("Runtime.evaluate", {
                "expression": """
                (() => {
                    const btns = Array.from(document.querySelectorAll('button'));
                    const nextBtn = btns.find(b => b.textContent && (
                        b.textContent.includes('Continue to Review') ||
                        b.textContent.includes('Review & Check')
                    ));
                    if (nextBtn) { nextBtn.click(); return 'Clicked Continue to Review'; }
                    return 'Step 3 Next button not found';
                })()
                """
            })
            print(f"Step 3 Action: {res_step3.get('result', {}).get('value')}")
            await asyncio.sleep(1.5)

            # Capture Review Screen
            ss_data4 = await send_cmd("Page.captureScreenshot")
            with open(f"{OUTPUT_DIR}/live_vercel_02_step4_review.png", "wb") as f:
                import base64
                f.write(base64.b64decode(ss_data4["data"]))
            print("Captured live_vercel_02_step4_review.png")

            # Now: Click "Verify Statutory Eligibility Now"
            print("\n=======================================================")
            print("CLICKING 'Check My Eligibility' ON VERCEL...")
            print("=======================================================")
            t_eval_click = time.time()
            click_eval = await send_cmd("Runtime.evaluate", {
                "expression": """
                (() => {
                    const btns = Array.from(document.querySelectorAll('button'));
                    const evalBtn = btns.find(b => b.textContent && (
                        b.textContent.includes('Check My Eligibility') ||
                        b.textContent.includes('Checking Your Requirements') ||
                        b.textContent.includes('Verify Statutory') ||
                        b.textContent.includes('Evaluating')
                    ));
                    if (evalBtn) {
                        evalBtn.click();
                        return 'Triggered evaluation click: ' + evalBtn.textContent.trim();
                    }
                    return 'Evaluate button not found on page';
                })()
                """
            })
            print(f"Click result: {click_eval.get('result', {}).get('value')}")

            # Monitor evaluation response time up to 130 seconds
            for sec in range(1, 131):
                await asyncio.sleep(1)
                # Check page state
                eval_state = await send_cmd("Runtime.evaluate", {
                    "expression": """
                    (() => {
                        const bodyText = document.body.innerText;
                        const hasEligible = bodyText.includes('ELIGIBLE') || bodyText.includes('Eligible');
                        const hasIneligible = bodyText.includes('INELIGIBLE') || bodyText.includes('Ineligible');
                        const hasIndeterminate = bodyText.includes('INDETERMINATE') ||
                                                 bodyText.includes('Indeterminate');
                        const hasError = bodyText.includes('Error') ||
                                         bodyText.includes('Failed to load') ||
                                         bodyText.includes('Failed to fetch');
                        const isSpinning = bodyText.includes('Checking Your Requirements') ||
                                           bodyText.includes('Verifying Credentials') ||
                                           bodyText.includes('Evaluating');
                        return {
                            hasEligible,
                            hasIneligible,
                            hasIndeterminate,
                            hasError,
                            isSpinning,
                            elapsed: (Date.now())
                        };
                    })()
                    """
                })
                res_dict = eval_state.get("result", {}).get("value", {})
                if sec % 5 == 0 or not res_dict.get("isSpinning"):
                    print(f"  [T+{sec}s] State: {res_dict}")

                finished = (
                    res_dict.get("hasEligible")
                    or res_dict.get("hasIneligible")
                    or res_dict.get("hasIndeterminate")
                    or res_dict.get("hasError")
                )
                if finished and not res_dict.get("isSpinning"):
                    t_eval_done = time.time()
                    print(f"\n>>> Evaluation completed in {t_eval_done - t_eval_click:.2f}s! <<<")
                    break

            # Capture final results screenshot
            ss_data_fin = await send_cmd("Page.captureScreenshot")
            with open(f"{OUTPUT_DIR}/live_vercel_03_eval_result.png", "wb") as f:
                f.write(base64.b64decode(ss_data_fin["data"]))
            print("Captured live_vercel_03_eval_result.png")

    finally:
        print("\nTerminating Chrome...")
        chrome_proc.terminate()


if __name__ == "__main__":
    asyncio.run(main())
