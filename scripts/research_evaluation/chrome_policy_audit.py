#!/usr/bin/env python3
"""Browser evidence collector for the 50-policy-passages review sheet.
Checks URL accessibility and literal passage occurrence. DOES NOT grant human approval.
Run from the root of DSS_implementation after: pip install playwright; python -m playwright install chromium
"""
import argparse
import asyncio
import csv
import hashlib
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
from playwright.async_api import async_playwright

ROOT = Path("docs/chapter4/reviewer_access")
INPUT = ROOT / "policy_review_50.csv"
OUTPUT = ROOT / "chrome_check_results.csv"
# Browser login state and potentially restricted screenshots stay OUTSIDE Git.
PROFILE = Path.home() / ".dss_policy_audit_profile"
EVIDENCE = Path.home() / ".dss_policy_audit_evidence"

def normalize(text):
    return re.sub(r"\s+", " ", str(text or "")).strip().casefold()

def write_csv(records):
    fields = ["passage_id","source_url","http_status","browser_status","exact_text_match",
              "final_url","page_title","content_sha256","screenshot_path","snapshot_path",
              "checked_at_utc","error","next_action"]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w",newline="",encoding="utf-8-sig") as f:
        w=csv.DictWriter(f,fieldnames=fields)
        w.writeheader()
        w.writerows(records)

async def main(args):
    profile_dir = Path(args.profile_dir).expanduser().resolve()

    # Authorized manual authentication: one site at a time, reusing this session on later runs.
    if args.login_url:
        if not args.login_url.startswith(("http://", "https://")):
            raise SystemExit("--login-url must be a valid HTTP(S) URL")
        async with async_playwright() as p:
            context = await p.chromium.launch_persistent_context(
                user_data_dir=str(profile_dir),
                headless=False,
                viewport={"width": 1300, "height": 850},
            )
            try:
                page = await context.new_page()
                await page.goto(args.login_url, wait_until="domcontentloaded",
                                timeout=args.timeout_ms)
                print("\nSign in manually using YOUR OWN authorized account.")
                print("Complete any legitimate MFA or CAPTCHA yourself in the browser.")
                print("Do not share passwords, cookies or session files.")
                await asyncio.to_thread(input, "After you have reached the authorized page, press Enter here to save the browser session: ")
                print(f"Session kept locally in: {profile_dir}")
            finally:
                await context.close()
        return

    if not INPUT.exists():
        raise SystemExit("Missing review CSV: "+str(INPUT)+"; run from repository root")
    with INPUT.open(newline="",encoding="utf-8-sig") as f:
        entries=list(csv.DictReader(f))
    if args.limit: entries=entries[:args.limit]
    grouped=defaultdict(list)
    for entry in entries: grouped[(entry.get("source_url") or "").strip()].append(entry)
    EVIDENCE.mkdir(parents=True,exist_ok=True)
    records=[]
    async with async_playwright() as p:
        context=await p.chromium.launch_persistent_context(
            user_data_dir=str(profile_dir),
            headless=not args.headed,
            viewport={"width":1300,"height":850},
            accept_downloads=False,
        )
        for index,(url,group) in enumerate(grouped.items(),1):
            info={"source_url":url,"http_status":"","browser_status":"NOT_CHECKED",
                  "final_url":"","page_title":"","content_sha256":"","screenshot_path":"",
                  "snapshot_path":"","error":""}
            page=await context.new_page()
            try:
                if not url.startswith(("https://","http://")):
                    raise ValueError("No valid HTTP/HTTPS source URL")
                response=await page.goto(url,wait_until="domcontentloaded",timeout=args.timeout_ms)
                await page.wait_for_timeout(args.delay_ms)
                info["final_url"]=page.url
                info["http_status"]=str(response.status) if response else ""
                info["page_title"]=await page.title()
                ctype=(response.headers.get("content-type","").lower() if response else "")
                final_path = urlparse(page.url).path.lower()
                login_path = re.search(r"/(?:login|log-in|signin|sign-in|sso)(?:/|$)", final_path)
                password_form = await page.locator('input[type="password"]').count() > 0
                access_denied = any(
                    term in info["page_title"].casefold()
                    for term in ("access denied", "permission denied", "unauthorized")
                )
                if response and response.status in (401,403):
                    info["browser_status"]="AUTH_REQUIRED_OR_FORBIDDEN"
                elif not response or response.status>=400:
                    info["browser_status"]="HTTP_ERROR"
                elif login_path or password_form:
                    info["browser_status"]="AUTH_REQUIRED"
                elif access_denied:
                    info["browser_status"]="ACCESS_DENIED"
                elif "pdf" in ctype:
                    info["browser_status"]="PDF_REQUIRES_PAGE_REVIEW"
                else:
                    body=await page.locator("body").inner_text(timeout=6000)
                    if body.strip():
                        info["browser_status"]="HTML_TEXT_CAPTURED"
                        info["content_sha256"]=hashlib.sha256(body.encode()).hexdigest()
                        slug=re.sub(r"[^a-z0-9]+","_",urlparse(url).netloc.lower())[:35]
                        prefix=f"{index:02d}_{slug}"
                        shot=EVIDENCE/(prefix+".png")
                        snapshot=EVIDENCE/(prefix+".txt")
                        await page.screenshot(path=str(shot),full_page=False,timeout=10000)
                        snapshot.write_text(body[:150000],encoding="utf-8")
                        info["screenshot_path"]=str(shot)
                        info["snapshot_path"]=str(snapshot)
                        info["_text"]=normalize(body)
                    else:
                        info["browser_status"]="NO_READABLE_TEXT"
            except Exception as exc:
                info["browser_status"]="BROWSER_ERROR"
                info["error"]=str(exc)[:350]
            for ent in group:
                text=normalize(ent.get("draft_passage_text",""))
                match=("YES" if text and text in info.get("_text","") else "NO")
                if info["browser_status"]!="HTML_TEXT_CAPTURED": match="NOT_TESTABLE"
                if info["browser_status"] in ("AUTH_REQUIRED","AUTH_REQUIRED_OR_FORBIDDEN"):
                    action="Login with an authorized account using --login-url, then rerun; otherwise mark ACCESS_RESTRICTED"
                elif match=="YES":
                    action="Literal text located. Verify official source, year, programme and rule interpretation manually"
                elif match=="NO":
                    action="No literal match; most draft passages are paraphrases. Inspect original policy tables manually"
                else:
                    action="Locate an accessible official document or record the source as unavailable; no automatic approval"
                records.append({**{k:v for k,v in info.items() if k!="_text"},
                                "passage_id":ent["passage_id"],"exact_text_match":match,
                                "checked_at_utc":datetime.now(timezone.utc).isoformat(),
                                "next_action":action})
            print(f"[{index}/{len(grouped)}] {info['browser_status']}: {url[:100]} ({len(group)} passages)")
            write_csv(records)
            await page.close()
        await context.close()
    print(f"Finished: {len(records)} passage checks. Results: {OUTPUT}")
    print("Checks use your separate local browser profile. Login/auth redirects are NOT treated as successful verification.")
    print("Exact text absence does not disprove a PARAPHRASED policy passage.")
    print("This confirms URL reachability/literal text occurrence only, NOT policy validity or expert approval.")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--headed",action="store_true",help="Show browser")
    parser.add_argument("--login-url",default="",help="Open one URL for authorized manual login, then save session")
    parser.add_argument("--profile-dir",default=str(PROFILE),help="Persistent browser login directory (kept outside Git)")
    parser.add_argument("--limit",type=int,default=0,help="First N passages to check (0=all)")
    parser.add_argument("--delay-ms",type=int,default=900)
    parser.add_argument("--timeout-ms",type=int,default=20000)
    args=parser.parse_args()
    asyncio.run(main(args))
