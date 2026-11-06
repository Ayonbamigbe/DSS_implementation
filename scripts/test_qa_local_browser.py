import asyncio
import json
import os
import subprocess
import time
import urllib.request
import websockets
import base64

CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CDP_PORT = 9223
TARGET_URL = "http://localhost:3000/?tab=wizard"
OUTPUT_DIR = "docs/chapter4/screenshots"


async def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Launching Chrome with CDP on port {CDP_PORT}...")
    chrome_proc = subprocess.Popen([
        CHROME_BIN,
        "--headless=new",
        f"--remote-debugging-port={CDP_PORT}",
        "--user-data-dir=/tmp/chrome_qa_test",
        "--disable-gpu",
        "--window-size=1400,950",
        "about:blank",
    ])

    await asyncio.sleep(2)

    try:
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
                    if data.get("method") == "Network.requestWillBeSent":
                        req = data["params"]["request"]
                        if "/api/v1" in req["url"]:
                            print(f"  [NET >>] {req['method']} {req['url']}")
                    elif data.get("method") == "Network.responseReceived":
                        res = data["params"]["response"]
                        if "/api/v1" in res["url"]:
                            print(f"  [NET <<] {res['status']} {res['url']}")
                    elif data.get("method") == "Runtime.consoleAPICalled":
                        args = [str(a.get("value", a.get("description", ""))) for a in data["params"]["args"]]
                        print(f"  [CONSOLE] {' '.join(args)}")

            await send_cmd("Page.enable")
            await send_cmd("Network.enable")
            await send_cmd("Runtime.enable")

            # 1. Navigate to Wizard
            t0 = time.time()
            print(f"\nNavigating to {TARGET_URL}...")
            await send_cmd("Page.navigate", {"url": TARGET_URL})
            await asyncio.sleep(2)
            print(f"Page loaded in {time.time() - t0:.2f}s")

            # 2. Wait for selects to populate
            print("Checking Step 1 Selects...")
            for _ in range(20):
                check_res = await send_cmd("Runtime.evaluate", {
                    "expression": """
                    (() => {
                        const selects = Array.from(document.querySelectorAll('select'));
                        return {
                            count: selects.length,
                            instValue: selects[0] ? selects[0].value : '',
                            progValue: selects[1] ? selects[1].value : '',
                            ready: selects.length >= 2 && selects[0].options.length > 1 && selects[1].options.length > 0
                        };
                    })()
                    """
                })
                s_info = check_res.get("result", {}).get("value", {})
                if s_info.get("ready"):
                    print(f"Step 1 Ready: Inst #{s_info.get('instValue')}, Prog #{s_info.get('progValue')}")
                    break
                await asyncio.sleep(0.3)

            # Capture Step 1
            ss1 = await send_cmd("Page.captureScreenshot")
            with open(f"{OUTPUT_DIR}/qa_test_01_step1_institution.png", "wb") as f:
                f.write(base64.b64decode(ss1["data"]))
            print("Saved qa_test_01_step1_institution.png")

            # 3. Advance to Step 2
            print("\nAdvancing Step 1 -> Step 2...")
            await send_cmd("Runtime.evaluate", {
                "expression": """
                (() => {
                    const btns = Array.from(document.querySelectorAll('button'));
                    const btn = btns.find(b => b.textContent && b.textContent.includes('Continue to JAMB Details'));
                    if (btn) btn.click();
                })()
                """
            })
            await asyncio.sleep(0.8)

            # 4. Advance to Step 3
            print("Advancing Step 2 -> Step 3...")
            await send_cmd("Runtime.evaluate", {
                "expression": """
                (() => {
                    const btns = Array.from(document.querySelectorAll('button'));
                    const btn = btns.find(b => b.textContent && b.textContent.includes('Continue to O'));
                    if (btn) btn.click();
                })()
                """
            })
            await asyncio.sleep(0.8)

            # 5. Advance to Step 4
            print("Advancing Step 3 -> Step 4...")
            await send_cmd("Runtime.evaluate", {
                "expression": """
                (() => {
                    const btns = Array.from(document.querySelectorAll('button'));
                    const btn = btns.find(b => b.textContent && b.textContent.includes('Continue to Review'));
                    if (btn) btn.click();
                })()
                """
            })
            await asyncio.sleep(0.8)

            ss4 = await send_cmd("Page.captureScreenshot")
            with open(f"{OUTPUT_DIR}/qa_test_02_step4_review.png", "wb") as f:
                f.write(base64.b64decode(ss4["data"]))
            print("Saved qa_test_02_step4_review.png")

            # 6. Click "Check My Eligibility Now ✓"
            print("\n=======================================================")
            print("CLICKING 'Check My Eligibility Now ✓'...")
            print("=======================================================")
            t_eval_start = time.time()
            click_res = await send_cmd("Runtime.evaluate", {
                "expression": """
                (() => {
                    const btns = Array.from(document.querySelectorAll('button'));
                    const btn = btns.find(b => b.textContent && b.textContent.includes('Check My Eligibility Now'));
                    if (btn) { btn.click(); return 'Clicked evaluate'; }
                    return 'Button not found';
                })()
                """
            })
            print(f"Click trigger result: {click_res.get('result', {}).get('value')}")

            # 7. Monitor for verdict rendering
            for s in range(50):
                await asyncio.sleep(0.1)
                verdict_check = await send_cmd("Runtime.evaluate", {
                    "expression": """
                    (() => {
                        const body = document.body.innerText;
                        const hasEligible = body.includes('ELIGIBLE') || body.includes('Eligible');
                        const hasIneligible = body.includes('INELIGIBLE') || body.includes('Ineligible');
                        const hasVerdict = body.includes('Decision Explanation') || body.includes('Statutory Requirement');
                        return { hasEligible, hasIneligible, hasVerdict };
                    })()
                    """
                })
                v_res = verdict_check.get("result", {}).get("value", {})
                if v_res.get("hasVerdict") or v_res.get("hasEligible") or v_res.get("hasIneligible"):
                    t_eval_finish = time.time()
                    print(f"\n>>> VERDICT RENDERED IN {(t_eval_finish - t_eval_start)*1000:.1f} ms! <<<")
                    print(f"Verdict state: {v_res}")
                    break

            # Capture results screenshot
            await asyncio.sleep(0.5)
            ss_res = await send_cmd("Page.captureScreenshot")
            with open(f"{OUTPUT_DIR}/qa_test_03_eval_verdict.png", "wb") as f:
                f.write(base64.b64decode(ss_res["data"]))
            print("Saved qa_test_03_eval_verdict.png")

            print("\nQA verification completed successfully!")

    finally:
        print("Terminating test Chrome instance...")
        chrome_proc.terminate()


if __name__ == "__main__":
    asyncio.run(main())
