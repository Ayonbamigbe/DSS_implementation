#!/usr/bin/env python3
"""Local evidence-collecting browser lab for EXP-05 (ChatGPT/Gemini manual UI).

Only saves responses actually pasted by a person. No API access, scraping, login
bypass, automatic submissions, or invented results. Python 3.9+; stdlib only.
Run from root of DSS_implementation:
  python3 path/to/exp05_browser_lab.py --benchmark data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json
Then open http://127.0.0.1:8765 .
"""

import argparse
import csv
import datetime as dt
import hashlib
import html
import json
import os
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

LABELS = ("ELIGIBLE", "INELIGIBLE", "INDETERMINATE")
LOCK = threading.RLock()


def utcnow():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def sha256(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def get_cases(path):
    dat = json.loads(path.read_text(encoding="utf-8"))
    cases = dat.get("cases") if isinstance(dat, dict) else dat
    if not isinstance(cases, list) or not cases:
        raise ValueError("Expected benchmark JSON object with nonempty cases list")
    if len({x["case_id"] for x in cases}) != len(cases):
        raise ValueError("Duplicate case_id values")
    for x in cases:
        if x.get("expected_verdict") not in LABELS:
            raise ValueError("Missing/invalid expected verdict in " + x["case_id"])
        if not x.get("candidate_credentials") or not isinstance(x.get("applicable_rules"), list):
            raise ValueError("Missing credentials or policy rules in " + x["case_id"])
    return cases


def prompt_for(c):
    # Critically, the withheld reference label and expected rule traces are NOT sent.
    payload = {
        "case_id": c["case_id"],
        "institution": c["institution_name"],
        "programme": c["programme_name"],
        "admission_cycle": c.get("policy_version_cycle"),
        "candidate_profile": c["candidate_credentials"],
        "policy_rules_for_this_controlled_experiment": [
            {
                "type": r.get("rule_type"),
                "condition": r.get("condition"),
                "verification_status": r.get("verification_status", "PROVISIONAL"),
                "description": r.get("description"),
            }
            for r in c["applicable_rules"]
        ],
    }
    return (
        "You are evaluating an applicant against the supplied CONTROLLED TEST POLICY "
        "rules, not making an actual university admissions decision. Do not use "
        "external admission thresholds, common assumptions, or information about "
        "specific universities beyond the policy supplied here. Respect verification "
        "status: provisional/unsupported rules cannot justify a definitive ELIGIBLE "
        "verdict; missing evidence can lead to INDETERMINATE. If a verified hard rule "
        "is violated, return INELIGIBLE. Evaluate all supplied relevant rules. "
        "Respond ONLY as a JSON object with exactly these keys: "
        '{"verdict":"ELIGIBLE|INELIGIBLE|INDETERMINATE", '
        '"failed_rules":["rule_type"], "reason":"brief explanation"}. '
        "Do not invent facts.\n\nCONTROLLED CASE:\n" + json.dumps(payload, indent=2, ensure_ascii=False)
    )


def parse_verdict(response):
    raw = (response or "").strip()
    # Do not infer a label from ordinary prose; require parsable JSON.
    stripped = re.sub(r"^```(?:json)?\s*", "", raw, flags=re.I)
    stripped = re.sub(r"\s*```$", "", stripped)
    candidates = [stripped]
    a, b = stripped.find("{"), stripped.rfind("}")
    if a >= 0 and b > a:
        candidates.append(stripped[a : b + 1])
    for obj in candidates:
        try:
            d = json.loads(obj)
            if isinstance(d, dict) and d.get("verdict") in LABELS:
                return d["verdict"], d
        except (json.JSONDecodeError, TypeError):
            pass
    return None, None


def load_records(path):
    if not path.exists():
        return []
    result = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            result.append(json.loads(line))
    return result


def report(cases, records, folder):
    case_map = {c["case_id"]: c for c in cases}
    by_model = {}
    # For each model/case/run, latest record supersedes a previous corrected paste.
    effective = {}
    for record in records:
        if record.get("case_id") not in case_map:
            continue
        key = (record.get("model_name"), record.get("case_id"), record.get("trial", 1))
        effective[key] = record
    for (name, cid, trial), rec in effective.items():
        if not name:
            continue
        b = by_model.setdefault(name, [])
        b.append(rec)
    lines = [
        "# EXP-05: Browser-interface comparison — evidence summary",
        "",
        "This report contains only real, manually captured model responses.",
        "The benchmarks use researcher-defined **controlled policy fixtures**, not independently",
        "adjudicated official university applications. Browser UI latency was NOT measured.",
        "Invalid JSON, missing responses and unrun cases are disclosed.",
        "",
    ]
    for model in sorted(by_model):
        items = by_model[model]
        unique = len(set(x["case_id"] for x in items))
        parseable = [x for x in items if x.get("parsed_verdict") in LABELS]
        correct = sum(x["parsed_verdict"] == case_map[x["case_id"]]["expected_verdict"] for x in parseable)
        incorrect = len(parseable) - correct
        false_accept = sum(
            x["parsed_verdict"] == "ELIGIBLE" and case_map[x["case_id"]]["expected_verdict"] != "ELIGIBLE"
            for x in parseable
        )
        denominator_noneligible = sum(case_map[x["case_id"]]["expected_verdict"] != "ELIGIBLE" for x in parseable)
        lines += [
            f"## {model}",
            "",
            f"- Recorded attempts (case/trial): **{len(items)}**",
            f"- Unique cases attempted: **{unique}/{len(cases)}**",
            f"- Parseable JSON responses: **{len(parseable)}/{len(items)}**",
            (
                f"- Correct among parseable attempts: **{correct}/{len(parseable)}**"
                if parseable
                else "- No parseable results"
            ),
            f"- Incorrect among parseable attempts: **{incorrect}**",
            (
                "- False ELIGIBLE classifications among parseable non-eligible cases: "
                f"**{false_accept}/{denominator_noneligible}**"
            ),
            "- This is not a statistically generalisable admission accuracy estimate.",
            "",
        ]
        matrix = {a: {p: 0 for p in LABELS} for a in LABELS}
        for x in parseable:
            matrix[case_map[x["case_id"]]["expected_verdict"]][x["parsed_verdict"]] += 1
        lines += ["| Expected / Predicted | ELIGIBLE | INELIGIBLE | INDETERMINATE |", "|---|---:|---:|---:|"]
        for a in LABELS:
            lines.append(
                f'| {a} | {matrix[a]["ELIGIBLE"]} | {matrix[a]["INELIGIBLE"]} | {matrix[a]["INDETERMINATE"]} |'
            )
        lines.append("")
    if not by_model:
        lines += ["**No actual model responses have been recorded yet.**", ""]
    (folder / "EXP05_EVIDENCE_SUMMARY.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    with (folder / "exp05_individual_responses.csv").open("w", newline="", encoding="utf-8-sig") as fh:
        cols = [
            "case_id",
            "model_name",
            "model_version",
            "trial",
            "recorded_at_utc",
            "parsed_verdict",
            "expected_verdict",
            "is_correct",
            "prompt_sha256",
            "response_sha256",
            "response_json_valid",
            "input_mode",
            "raw_response",
        ]
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for x in effective.values():
            exp = case_map[x["case_id"]]["expected_verdict"]
            w.writerow(
                {
                    **{k: x.get(k, "") for k in cols},
                    "expected_verdict": exp,
                    "is_correct": x.get("parsed_verdict") == exp,
                    "response_json_valid": bool(x.get("parsed_verdict")),
                }
            )
    return "\n".join(lines)


HTML = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>EXP-05 Evidence Lab</title><style>body{font-family:system-ui,Arial;max-width:980px;margin:24px auto;padding:0 18px;background:#fafafa;color:#18202b}textarea{width:100%;box-sizing:border-box;min-height:180px;padding:12px;font-family:ui-monospace,monospace;font-size:12px;border:1px solid #bcc4ce;border-radius:8px}input,select{padding:10px;border-radius:7px;border:1px solid #adb5bf;max-width:100%}button{padding:10px 14px;background:#154c72;color:white;border:none;border-radius:7px;cursor:pointer;margin:4px 4px 4px 0}button.secondary{background:#596779}button:disabled{opacity:.5}.panel{padding:20px;background:white;border:1px solid #d7dce2;border-radius:12px;margin-bottom:18px}.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:10px 0}.tip{font-size:13px;color:#4b5968}.danger{color:#a21c1c;font-weight:600}.ok{color:#086942}.counter{font-weight:bold}</style></head><body><h1>EXP-05: Actual LLM response collector</h1><p>Local browser-based research assistant. <strong>No model calls are made automatically.</strong> Paste actual responses from ChatGPT and Gemini. Every recorded response is retained; no scores are fabricated.</p><div class="panel"><div class="row"><label>Case <select id="case"></select></label><label>Provider/model <select id="provider"><option>ChatGPT</option><option>Gemini</option></select></label><label>Actual model version <input id="version" placeholder="Visible model name/version"></label><label>Trial <input id="trial" type="number" value="1" min="1" max="20" style="width:65px"></label></div><p class="tip">Case <span id="n"></span> of <span id="total"></span>. Prompts contain controlled-policy fixtures, not ground-truth labels. Open a <em>new chat</em> for each prompt; turn off browsing/tools if possible and do not paste the reference verdict.</p><div class="row"><button onclick="copyPrompt()">Copy prompt</button><button class="secondary" onclick="window.open('https://chatgpt.com/','_blank')">Open ChatGPT</button><button class="secondary" onclick="window.open('https://gemini.google.com/app','_blank')">Open Gemini</button></div><label>Prompt sent to the model<textarea id="prompt" readonly></textarea></label><p class="tip">Record the model version visible in its interface. If a trial fails, paste the error or refusal text and save it; do not silently discard it. API/model latency is not measured by this manual workflow.</p><label>Actual copied response<textarea id="response" placeholder="Paste verbatim output here. No edits or fabricated answers."></textarea></label><div class="row"><button onclick="save()">Save actual response</button><button class="secondary" onclick="prev()">Previous case</button><button class="secondary" onclick="next()">Next case</button><a href="/report" target="_blank">Open scoring summary</a></div><p id="msg" class="tip"></p></div><p class="tip">All records saved only to the local <code>data/experiments/exp05_llm_browser/</code> directory. Session IDs and exact timestamps support auditability. Do not upload personal student information. This workflow requires user-controlled manual sign-in and follows ordinary web UI usage.</p><script>let cases=[];let ix=0;async function boot(){const x=await(await fetch('/cases')).json();cases=x.cases;const s=document.getElementById('case');cases.forEach((x,i)=>{let op=document.createElement('option');op.value=i;op.textContent=x.case_id+' — '+x.programme_name;s.appendChild(op)});s.onchange=()=>{ix=Number(s.value);show()};show()}function show(){document.getElementById('case').value=ix;document.getElementById('n').textContent=ix+1;document.getElementById('total').textContent=cases.length;document.getElementById('prompt').value=cases[ix].prompt;document.getElementById('response').value='';document.getElementById('msg').textContent=''}async function copyPrompt(){try{await navigator.clipboard.writeText(document.getElementById('prompt').value);msg('Prompt copied. Paste into a fresh model conversation.')}catch(e){document.getElementById('prompt').select();document.execCommand('copy');msg('Prompt selected/copied using fallback.')}}function msg(x){document.getElementById('msg').textContent=x}async function save(){let raw=document.getElementById('response').value.trim(),model=document.getElementById('provider').value,version=document.getElementById('version').value.trim(),trial=Number(document.getElementById('trial').value);if(!raw){msg('Paste an actual response before saving.');return}if(!version){msg('Enter the model version shown in the service.');return}const payload={case_id:cases[ix].case_id,model_name:model,model_version:version,trial,raw_response:raw};const res=await fetch('/record',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});const out=await res.json();msg(res.ok?'Saved real response. JSON parsed verdict: '+(out.parsed_verdict||'INVALID_JSON / UNSCORABLE'):'Error: '+out.error)}function next(){ix=(ix+1)%cases.length;show()}function prev(){ix=(ix+cases.length-1)%cases.length;show()}boot();</script></body></html>"""  # noqa: E501


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--benchmark", default="data/experiments/exp02_eligibility/candidate_benchmark_50_cases.json")
    p.add_argument("--outdir", default="data/experiments/exp05_llm_browser")
    p.add_argument("--port", type=int, default=8765)
    args = p.parse_args()
    cases = get_cases(Path(args.benchmark))
    by_id = {c["case_id"]: c for c in cases}
    folder = Path(args.outdir)
    folder.mkdir(parents=True, exist_ok=True)
    log_path = folder / "exp05_raw_responses.jsonl"
    prompts = {c["case_id"]: prompt_for(c) for c in cases}
    # Freeze all prompts and expected labels separately (labels never included in UI prompts).
    (folder / "exp05_frozen_prompts.json").write_text(
        json.dumps(
            [
                {
                    "case_id": c["case_id"],
                    "prompt": prompts[c["case_id"]],
                    "prompt_sha256": sha256(prompts[c["case_id"]]),
                }
                for c in cases
            ],
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    (folder / "exp05_reference_labels.json").write_text(
        json.dumps([{"case_id": c["case_id"], "expected_verdict": c["expected_verdict"]} for c in cases], indent=2),
        encoding="utf-8",
    )
    report(cases, load_records(log_path), folder)

    class Handler(BaseHTTPRequestHandler):
        def write(self, data, status=200, typ="application/json"):
            raw = data.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", typ + "; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            if self.path == "/":
                self.write(HTML, typ="text/html")
            elif self.path == "/cases":
                self.write(
                    json.dumps(
                        {
                            "cases": [
                                {
                                    "case_id": c["case_id"],
                                    "programme_name": c["programme_name"],
                                    "prompt": prompts[c["case_id"]],
                                }
                                for c in cases
                            ]
                        }
                    )
                )
            elif self.path == "/report":
                with LOCK:
                    content = report(cases, load_records(log_path), folder)
                self.write(
                    "<!DOCTYPE html><html><head><meta charset=\"utf-8\"></head><body>"
                    "<pre style=\"white-space:pre-wrap;font-family:system-ui\">"
                    + html.escape(content)
                    + "</pre></body></html>",
                    typ="text/html",
                )
            else:
                self.write(json.dumps({"error": "Not found"}), 404)

        def do_POST(self):
            if self.path != "/record":
                return self.write(json.dumps({"error": "Not found"}), 404)
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if length <= 0 or length > 1_000_000:
                    raise ValueError("Invalid response length")
                form = json.loads(self.rfile.read(length).decode("utf-8"))
                cid = form.get("case_id")
                if cid not in by_id:
                    raise ValueError("Unknown case_id")
                model = str(form.get("model_name", ""))
                if model not in ("ChatGPT", "Gemini"):
                    raise ValueError("Unknown provider")
                version = str(form.get("model_version", "")).strip()
                if not version or len(version) > 160:
                    raise ValueError("Actual model/version required")
                trial = int(form.get("trial", 1))
                if not 1 <= trial <= 20:
                    raise ValueError("Trial must be 1..20")
                response = str(form.get("raw_response", "")).strip()
                if not response:
                    raise ValueError("Actual response text required")
                parsed, obj = parse_verdict(response)
                record = {
                    "case_id": cid,
                    "model_name": model,
                    "model_version": version,
                    "trial": trial,
                    "recorded_at_utc": utcnow(),
                    "prompt_sha256": sha256(prompts[cid]),
                    "response_sha256": sha256(response),
                    "input_mode": "manual_copy_from_logged_in_web_UI",
                    "parsed_verdict": parsed,
                    "parsed_json": obj,
                    "raw_response": response,
                }
                with LOCK:
                    with log_path.open("a", encoding="utf-8") as fh:
                        fh.write(json.dumps(record, ensure_ascii=False) + "\n")
                        fh.flush()
                        os.fsync(fh.fileno())
                    report(cases, load_records(log_path), folder)
                self.write(json.dumps({"saved": True, "parsed_verdict": parsed}))
            except (ValueError, KeyError, json.JSONDecodeError) as ex:
                self.write(json.dumps({"error": str(ex)}), 400)

        def log_message(self, fmt, *args):
            return

    host = "127.0.0.1"
    server = ThreadingHTTPServer((host, args.port), Handler)
    print(f"EXP-05 browser lab ready: http://{host}:{args.port}")
    print(f"Loaded {len(cases)} benchmark cases; models not automatically queried.")
    print("Save only actual outputs copied from model websites. Stop with Ctrl+C.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopping browser lab.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
