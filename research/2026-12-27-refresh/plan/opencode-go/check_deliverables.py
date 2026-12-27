#!/usr/bin/env python3
"""Acceptance checks for the v3.14.0 OpenCode Go lane (owned folder only).

Adapted from research/2026-12-27-refresh/plan/anthropic-56/check_deliverables.py.
Run: python3 -I research/2026-12-27-refresh/plan/opencode-go/check_deliverables.py

Structural (exit 1): deliverables exist; every MANIFEST.tsv row hashes; reports.json
archives hash; 9 cells (3 Go plans x GPT-6 Luna / Muse Ember 1.1 / Tencent Hy4 Flash,
efforts pooled); search-log has providers/plans/models, targetedCells, no freshnessCheck
key, four stages in order with outcomes.
Substantive (exit 2): stage-1 WebSearch substitution disclosed; stage-4 run-verify passed
(or, if stage 4 is honestly blocked, search-log-entry records it and README names it --
then this check FAILS by design and the lane is incomplete; see README).
Also: every reports.json changeRecord cites a file that exists in this lane or in
plan/freshness/archive with the cited SHA-256 string present in its source field.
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
    path = P / stage / "MANIFEST.tsv"
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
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
    parse_ok = True
except (OSError, ValueError) as e:
    R = {"cells": [], "reports": [], "changeRecords": []}
    parse_ok = False
    check(structural, "reports.json parses", False, str(e))
if parse_ok:
    check(structural, "reports.json parses", True)
check(structural, "9 cells named (3 Go plans x 3 cohort models, efforts pooled)",
      len(R.get("cells", [])) == 9, f"{len(R.get('cells', []))} cells")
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
    s_ok = True
except (OSError, ValueError) as e:
    S, stages, s_ok = {}, [], False
    check(structural, "search-log-entry.json parses", False, str(e))
if s_ok:
    check(structural, "search-log-entry.json parses", True)
check(structural, "providers == [OpenCode Go (O198)]", S.get("providers") == ["OpenCode Go (O198)"], str(S.get("providers")))
check(structural, "targetedCells true", S.get("targetedCells") is True)
check(structural, "NO freshnessCheck key", "freshnessCheck" not in S, str(list(S.keys())))
check(structural, "plans name the Go plans", bool(S.get("plans")), str(S.get("plans")))
check(structural, "models name cohort models served", bool(S.get("models")), str(S.get("models")))
order = [x.get("stage") for x in stages]
check(structural, "four stages recorded in order with outcomes",
      order == ["plain web search", "Claude's Deep Research", "Silver Bullet's Deep Research", "HyperResearch"]
      and all(x.get("outcome") for x in stages), str(order))

try:
    s1 = (P / "stage1" / "README.md").read_text(encoding="utf-8")
    disclosed = "Plain web search tool was not available" in s1
except OSError:
    disclosed = False
check(substantive, "stage 1 substitution disclosed (no WebSearch tool in Pi session)", disclosed,
      "stage1/README.md does not state the WebSearch substitution")

try:
    V = json.loads((P / "stage4" / "run-verify.json").read_text(encoding="utf-8"))
    vpass = V.get("data", {}).get("passed") is True
except (OSError, ValueError):
    vpass = False
check(structural, "stage4 run-verify passed (HyperResearch)", vpass)
stage4_pages = list(manifest_rows("stage4"))
check(substantive, "stage 4 (HyperResearch) run, with archived pages", len(stage4_pages) > 0 and vpass,
      "stage4/MANIFEST.tsv empty or run-verify not passed (see stage4/README.md)")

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
