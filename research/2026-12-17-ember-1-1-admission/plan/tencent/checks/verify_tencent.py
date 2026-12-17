#!/usr/bin/env python3
"""Light checks for the Tencent E3 lane (stdlib only; no test suites).

Usage: python3 checks/verify_tencent.py   (exit 1 if any test fails)
T1 structure; T2 archive manifests (SHA-256, bytes, canonical columns, no unlisted files);
T3 JSON shapes and the four-stage order; T4 concordance and unit rules (O86, O80/O82, x52/12);
T5 cell coverage (every named cell in README and reports.json); T6 no out-of-folder edits;
T7 redacted secret scan (counts only, no values printed).
"""
import csv, gzip, hashlib, json, os, re, subprocess
from itertools import combinations

OWN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = subprocess.run(["git", "-C", OWN, "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
REL = os.path.relpath(OWN, REPO)
STAGES = ["stage1", "stage2", "stage3", "stage4"]
ORDER = ["plain web search", "Claude's Deep Research", "Silver Bullet's Deep Research", "HyperResearch"]
CANON = ["url", "fetched_utc", "sha256", "bytes", "file", "http_status"]
CELLS = ["Intl Lite", "Intl Standard", "Intl Pro", "Intl Max",
         "China Hy Lite", "China Hy Standard", "China Hy Pro", "China Hy Max",
         "China 通用 Lite", "China 通用 Standard", "China 通用 Pro", "China 通用 Max"]
EXTRA = ["WorkBuddy/CodeBuddy credits", "Yuanbao membership", "TokenHub pay-as-you-go"]


def p(*parts):
    return os.path.join(OWN, *parts)


def load(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def load_json(name):
    try:
        return json.loads(load(p(name)))
    except Exception as e:  # missing or malformed
        return e


def record(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")
    return ok


def t1():
    need = ["README.md", "brief.md", "reports.json", "search-log-entry.json", "changes.json",
            "stage4/final_report.md", "stage4/failed-try1/hr-run.jsonl", "stage4/failed-try1/hr-run",
            "stage4/failed-try1/hr-run.err"]
    need += [f"{s}/README.md" for s in STAGES] + [f"{s}/archive/MANIFEST.tsv" for s in STAGES]
    missing = [n for n in need if not os.path.exists(p(n))]
    no_outcome = [s for s in STAGES if os.path.exists(p(s, "README.md")) and "Outcome:" not in load(p(s, "README.md"))]
    return record("T1 structure", not missing and not no_outcome,
                  f"missing={missing} stages_without_outcome_line={no_outcome}")


def t2():
    problems, counts = [], {}
    for s in STAGES:
        mpath = p(s, "archive", "MANIFEST.tsv")
        if not os.path.exists(mpath):
            problems.append(f"{s}: no manifest")
            continue
        with open(mpath, encoding="utf-8") as f:
            reader = csv.reader(f, delimiter="\t")
            header = next(reader)
            rows = [r for r in reader if r]
        if header != CANON:
            problems.append(f"{s}: header {header}")
        listed = set()
        for r in rows:
            rec = dict(zip(CANON, r))
            listed.add(rec["file"])
            fp = p(s, "archive", rec["file"])
            if not os.path.exists(fp):
                problems.append(f"{s}: missing {rec['file']}")
                continue
            b = open(fp, "rb").read()
            if hashlib.sha256(b).hexdigest() != rec["sha256"]:
                problems.append(f"{s}: sha256 {rec['file']}")
            if len(b) != int(rec["bytes"]):
                problems.append(f"{s}: bytes {rec['file']}")
        unlisted = sorted((set(os.listdir(p(s, "archive"))) - {"MANIFEST.tsv"}) - listed)
        if unlisted:
            problems.append(f"{s}: unlisted {unlisted}")
        counts[s] = len(rows)
    return record("T2 manifests", not problems, f"rows={counts} problems={problems[:6]}")


def t3():
    problems = []
    rj = load_json("reports.json")
    if isinstance(rj, Exception):
        problems.append(f"reports.json: {rj}")
    else:
        for k in ["asOf", "window", "cells", "reports", "eligibleReportCount"]:
            if k not in rj:
                problems.append(f"reports.json missing {k}")
        for r in rj.get("reports", []):
            for k in ["id", "observer", "plan", "model", "window", "meterMove", "listPriceCost", "archive",
                      "o124", "o86", "eligible", "cells", "unit", "valueLower", "valueUpper"]:
                if k not in r:
                    problems.append(f"report {r.get('id')} missing {k}")
            a = r.get("archive", {})
            fp = os.path.join(REPO, a.get("path", ""))
            if not a.get("path") or not os.path.exists(fp):
                problems.append(f"report {r.get('id')} archive missing")
            elif hashlib.sha256(open(fp, "rb").read()).hexdigest() != a.get("sha256"):
                problems.append(f"report {r.get('id')} archive sha mismatch")
    sl = load_json("search-log-entry.json")
    if isinstance(sl, Exception):
        problems.append(f"search-log: {sl}")
    else:
        names = [s.get("stage") for s in sl.get("stages", [])]
        if names != ORDER:
            problems.append(f"stage order {names}")
        for s in sl.get("stages", []):
            if not s.get("outcome"):
                problems.append(f"no outcome for {s.get('stage')}")
            if not os.path.exists(os.path.join(REPO, s.get("record", ""))):
                problems.append(f"record missing for {s.get('stage')}")
        if sl.get("providers") != ["Tencent"]:
            problems.append(f"providers {sl.get('providers')}")
        if "Tencent Hy4 Flash" not in sl.get("models", []):
            problems.append("model not named in search log")
    ch = load_json("changes.json")
    if isinstance(ch, Exception):
        problems.append(f"changes: {ch}")
    else:
        recs = ch.get("records", [])
        if not recs:
            problems.append("no change records")
        for r in recs:
            for k in ["id", "provider", "plans", "models", "date", "type", "direction", "basis"]:
                if k not in r:
                    problems.append(f"change {r.get('id')} missing {k}")
            if r.get("type") not in ("limit", "price", "metering", "availability", "bundle"):
                problems.append(f"change {r.get('id')} bad type {r.get('type')}")
    return record("T3 json shapes and stage order", not problems, "; ".join(problems[:8]) or "ok")


def t4():
    rj = load_json("reports.json")
    if isinstance(rj, Exception):
        return record("T4 concordance and unit rules", False, "reports.json missing")
    problems, pairs = [], 0
    for r in rj.get("reports", []):
        if r.get("unit") == "five-hour" and any(r.get(k) is not None for k in ("monthlyLower", "monthlyUpper")):
            problems.append(f"five-hour converted in {r.get('id')}")
        if r.get("unit") == "weekly" and r.get("monthlyLower") is not None:
            if abs(r["monthlyLower"] - r["valueLower"] * 52 / 12) > 0.01 or abs(r["monthlyUpper"] - r["valueUpper"] * 52 / 12) > 0.01:
                problems.append(f"x52/12 mismatch in {r.get('id')}")
    for cell in rj.get("cells", []):
        elig = [r for r in rj.get("reports", []) if r.get("eligible") and cell["label"] in r.get("cells", [])]
        if cell.get("eligibleReports") != len(elig):
            problems.append(f"{cell['label']}: count {cell.get('eligibleReports')} vs {len(elig)}")
        for a, b in combinations(elig, 2):
            pairs += 1
            if max(a["valueLower"], b["valueLower"]) > 1.20 * min(a["valueUpper"], b["valueUpper"]):
                problems.append(f"not concordant {cell['label']}: {a['id']} {b['id']}")
    return record("T4 concordance and unit rules", not problems,
                  f"eligible pairs checked={pairs} problems={problems[:5]} (vacuous when 0 eligible)")


def t5():
    readme = load(p("README.md")) if os.path.exists(p("README.md")) else ""
    rj = load_json("reports.json")
    labels = [c.get("label") for c in rj.get("cells", [])] if isinstance(rj, dict) else []
    miss_readme = [c for c in CELLS + EXTRA if c not in readme]
    miss_json = [c for c in CELLS + EXTRA if c not in labels]
    return record("T5 cell coverage", not miss_readme and not miss_json,
                  f"cells={len(CELLS)}+{len(EXTRA)} missing_in_README={miss_readme} missing_in_reports={miss_json}")


def t6():
    """Every changed or untracked path (working tree and index) must sit under the owned folder."""
    status = subprocess.run(["git", "-C", REPO, "status", "--porcelain", "--untracked-files=all"],
                            capture_output=True, text=True).stdout.splitlines()
    touched = [l[3:] for l in status]
    stray = [x for x in touched if not x.startswith(REL + "/")]
    staged = subprocess.run(["git", "-C", REPO, "diff", "--cached", "--name-only"],
                            capture_output=True, text=True).stdout.split()
    stray += [x for x in staged if not x.startswith(REL + "/")]
    return record("T6 no out-of-folder edits", not stray,
                  f"changed_paths={len(touched)} outside_owned={stray[:5]}")


def t7():
    pats = {"sk-key": re.compile(r"sk-[A-Za-z0-9]{20,}"),
            "apikey": re.compile(r"api[_-]?key[\"'=: ]+[A-Za-z0-9]{16,}", re.I),
            "bearer-token": re.compile(r"Bearer\s+[A-Za-z0-9._\-]{24,}"),
            "set-cookie": re.compile(r"set-cookie:", re.I)}
    counts = {k: 0 for k in pats}
    hits = []
    for s in STAGES:
        ad = p(s, "archive")
        for fn in os.listdir(ad):
            if fn == "MANIFEST.tsv":
                continue
            b = open(os.path.join(ad, fn), "rb").read()
            if b[:2] == b"\x1f\x8b":
                try:
                    b = gzip.decompress(b)
                except Exception:
                    pass
            txt = b.decode("utf-8", "replace")
            for k, rx in pats.items():
                n = len(rx.findall(txt))
                if n:
                    counts[k] += n
                    hits.append(f"{s}/{fn}:{k}")
    ok = all(v == 0 for v in counts.values())
    return record("T7 redacted secret scan", ok, f"counts={counts} files={hits[:6]}")


if __name__ == "__main__":
    results = [t1(), t2(), t3(), t4(), t5(), t6(), t7()]
    print(f"SUMMARY {sum(results)}/{len(results)} passed")
    raise SystemExit(0 if all(results) else 1)
