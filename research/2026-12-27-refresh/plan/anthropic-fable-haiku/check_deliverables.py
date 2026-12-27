#!/usr/bin/env python3
"""Acceptance checks for the v3.14.0 Anthropic Fable 5.2 / Haiku 5.5 lane (owned folder only).

Adapted from the anthropic-56 lane's checker. Run from anywhere:
  python3 research/2026-12-27-refresh/plan/anthropic-fable-haiku/check_deliverables.py

Structural checks (exit 1 if any fail): deliverables exist; every manifest row has an ISO
fetch time, an existing file and a matching SHA-256; every reports.json archive (reports +
excludedCandidates) exists and hashes; 10 cells named (6 Pro/Max + Free, Team standard,
Team premium, Enterprise); four stages recorded in order with the mandated staged-entry
shape (targetedCells true, NO freshnessCheck key, providers/models/plans exact); stage-4
run-verify passed.

Substantive check (exit 2 if it fails, lane incomplete): stage 4 actually run and archived
(HyperResearch run-verify passed + MANIFEST rows). Stage 1 in this Pi session has no
WebSearch tool, so the template's WebSearch-supplement gate is replaced by an honest
disclosure check: stage1/README.md must state the substitution (it does).
"""
import datetime as dt
import hashlib
import json
import pathlib
import sys

P = pathlib.Path(__file__).resolve().parent
structural, substantive = [], []

def check(lst, name, ok, detail=""):
    lst.append((name, bool(ok), detail))

for f in ["stage1/README.md", "stage2/README.md", "stage3/README.md", "stage4/README.md",
          "reports.json", "search-log-entry.json", "README.md"]:
    check(structural, f"exists {f}", (P / f).exists())
for s in ["stage1", "stage2", "stage3", "stage4"]:
    check(structural, f"exists {s}/MANIFEST.tsv", (P / s / "MANIFEST.tsv").exists())

def manifest_rows(stage):
    mp = P / stage / "MANIFEST.tsv"
    if not mp.exists():
        return
    for line in mp.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("file\t"):
            continue
        yield line.split("\t")

bad_time, bad_file, bad_sha, n_rows = [], [], [], 0
for s in ["stage1", "stage2", "stage3", "stage4"]:
    for cols in manifest_rows(s):
        if len(cols) < 4:
            bad_time.append(f"{s}/malformed:{cols[:1]}")
            continue
        n_rows += 1
        name, fetched, sha = cols[0], cols[2], cols[3]
        try:
            dt.datetime.strptime(fetched[:19], "%Y-%m-%dT%H:%M:%S")
        except ValueError:
            bad_time.append(f"{s}/{name}={fetched}")
        cands = [P / s / name, P / s / "archive" / name, P / s / pathlib.Path(name).name]
        path = next((x for x in cands if x.exists()), None)
        if path is None:
            bad_file.append(f"{s}/{name}")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != sha:
            bad_sha.append(f"{s}/{name}")
check(structural, f"manifest fetch times are ISO timestamps ({n_rows} rows)", not bad_time, "; ".join(bad_time[:6]))
check(structural, "manifest files exist", not bad_file, "; ".join(bad_file[:6]))
check(structural, "manifest SHA-256 match", not bad_sha, "; ".join(bad_sha[:6]))

try:
    R = json.loads((P / "reports.json").read_text(encoding="utf-8"))
except (OSError, ValueError) as e:
    R = {"cells": [], "reports": []}
    check(structural, "reports.json parses", False, str(e))
else:
    check(structural, "reports.json parses", True)
check(structural, "10 cells named (6 Pro/Max + Free, Team standard, Team premium, Enterprise)",
      len(R.get("cells", [])) == 10, f"{len(R.get('cells', []))} cells")
arch_n, arch_bad = 0, []
for rep in R.get("reports", []) + R.get("excludedCandidates", []):
    for a in rep.get("archive", []):
        arch_n += 1
        path = P / a["file"]
        if not path.exists():
            arch_bad.append(f"missing {a['file']}")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != a["sha256"]:
            arch_bad.append(f"sha {a['file']}")
check(structural, f"reports.json archives exist and hash ({arch_n})", not arch_bad, "; ".join(arch_bad[:6]))

try:
    S = json.loads((P / "search-log-entry.json").read_text(encoding="utf-8"))
    stages = S.get("stages", [])
except (OSError, ValueError) as e:
    S, stages = {}, []
    check(structural, "search-log-entry.json parses", False, str(e))
order = [x.get("stage") for x in stages]
check(structural, "four stages recorded in order with outcomes",
      order == ["plain web search", "Claude's Deep Research", "Silver Bullet's Deep Research", "HyperResearch"]
      and all(x.get("outcome") for x in stages), str(order))
check(structural, "staged entry shape: targetedCells, no freshnessCheck, providers/models/plans",
      S.get("targetedCells") is True and "freshnessCheck" not in S
      and S.get("providers") == ["Anthropic"]
      and S.get("models") == ["Claude Fable 5.2", "Claude Haiku 5.5"]
      and S.get("plans") == ["Claude Pro", "Claude Max 5x", "Claude Max 20x"]
      and bool(S.get("searchedOn")), str({k: S.get(k) for k in ("targetedCells", "providers", "models", "plans", "searchedOn")}))

try:
    V = json.loads((P / "stage4" / "run-verify.json").read_text(encoding="utf-8"))
    vpass = V.get("data", {}).get("passed") is True
except (OSError, ValueError):
    vpass = False
check(structural, "stage4 run-verify passed (HyperResearch)", vpass)

# substantive: stage 4 run with archived pages; stage-1 substitution disclosed honestly
stage4_pages = list(manifest_rows("stage4"))
check(substantive, "stage 4 (HyperResearch) run, with archived pages", len(stage4_pages) > 0 and vpass,
      "stage4/MANIFEST.tsv empty or run-verify not passed (see stage4/README.md)")
try:
    s1 = (P / "stage1" / "README.md").read_text(encoding="utf-8")
    disclosed = "Plain web search tool was not available" in s1
except OSError:
    disclosed = False
check(substantive, "stage 1 substitution disclosed (no WebSearch tool in Pi session)", disclosed,
      "stage1/README.md does not state the WebSearch substitution")

def report(title, rows):
    print(title)
    for name, ok, detail in rows:
        mark = "PASS" if ok else "FAIL"
        print(f"  {mark}  {name}" + (f"  [{detail}]" if detail and not ok else ""))
    return sum(1 for _, ok, _ in rows if not ok)

f1 = report("STRUCTURAL", structural)
f2 = report("SUBSTANTIVE", substantive)
print(f"structural failures: {f1}; substantive failures: {f2}")
if f1:
    sys.exit(1)
if f2:
    sys.exit(2)
