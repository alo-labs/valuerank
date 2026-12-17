#!/usr/bin/env python3
"""Acceptance checks for the E3 Anthropic lane (owned folder only).

Run from anywhere:  python3 research/2026-12-17-ember-1-1-admission/plan/anthropic/check_deliverables.py

Structural checks (exit 1 if any fail): deliverables exist; every manifest row has an ISO fetch time, an existing
file and a matching SHA-256; every reports.json archive exists and hashes; 13 cells named (nine Pro/Max cells and four
plan-scope rows); the four stages are recorded in order.

Substantive checks (exit 2 if any fail, lane incomplete): stage 4 actually run and archived; stage 1 done with WebSearch
(the brief asks for standard mode; the Mac supplement in standard or extended mode, mode recorded, clears it).
"""
import datetime as dt
import hashlib
import json
import pathlib
import sys

P = pathlib.Path(__file__).resolve().parent
structural = []
substantive = []


def check(lst, name, ok, detail=""):
    lst.append((name, bool(ok), detail))


# 1. deliverables exist
for f in ["stage1/README.md", "stage2/README.md", "stage3/README.md", "stage4/README.md",
          "reports.json", "search-log-entry.json", "README.md"]:
    check(structural, f"exists {f}", (P / f).exists())
for s in ["stage1", "stage2", "stage3", "stage4"]:
    check(structural, f"exists {s}/MANIFEST.tsv", (P / s / "MANIFEST.tsv").exists())


# 2. manifest rows: ISO fetch time (column 3), file exists (stage/ or stage/archive/), SHA-256 matches
def manifest_rows(stage):
    for line in (P / stage / "MANIFEST.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("URL\t"):
            continue
        yield line.split("\t")


bad_time, bad_file, bad_sha, n_rows = [], [], [], 0
for s in ["stage1", "stage2", "stage3"]:
    for cols in manifest_rows(s):
        n_rows += 1
        name, fetched, sha = cols[0], cols[2], cols[3]
        try:
            dt.datetime.strptime(fetched, "%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            bad_time.append(f"{s}/{name}={fetched}")
        path = next((x for x in (P / s / name, P / s / "archive" / name) if x.exists()), None)
        if path is None:
            bad_file.append(f"{s}/{name}")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != sha:
            bad_sha.append(f"{s}/{name}")
check(structural, f"manifest fetch times are ISO timestamps ({n_rows} rows)", not bad_time, "; ".join(bad_time[:6]))
check(structural, "manifest files exist", not bad_file, "; ".join(bad_file[:6]))
check(structural, "manifest SHA-256 match", not bad_sha, "; ".join(bad_sha[:6]))

# 3. reports.json: cells, archives
try:
    R = json.loads((P / "reports.json").read_text(encoding="utf-8"))
except (OSError, ValueError) as e:
    R = {"cells": [], "reports": []}
    check(structural, "reports.json parses", False, str(e))
else:
    check(structural, "reports.json parses", True)
check(structural, "13 cells named (9 Pro/Max + Free, Team standard, Team premium, Enterprise)", len(R.get("cells", [])) == 13, f"{len(R.get('cells', []))} cells")
arch_n, arch_bad = 0, []
for rep in R.get("reports", []):
    for a in rep.get("archive", []):
        arch_n += 1
        path = P / a["file"]
        if not path.exists():
            arch_bad.append(f"missing {a['file']}")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != a["sha256"]:
            arch_bad.append(f"sha {a['file']}")
check(structural, f"reports.json archives exist and hash ({arch_n})", not arch_bad, "; ".join(arch_bad[:6]))

# 4. search-log: four stages in order, each with an outcome
try:
    S = json.loads((P / "search-log-entry.json").read_text(encoding="utf-8"))
    stages = S.get("stages", [])
except (OSError, ValueError) as e:
    stages = []
    check(structural, "search-log-entry.json parses", False, str(e))
order = [x.get("stage") for x in stages]
check(structural, "four stages recorded in order with outcomes",
      order == ["plain web search", "Claude's Deep Research", "Silver Bullet's Deep Research", "HyperResearch"]
      and all(x.get("outcome") for x in stages), str(order))

# 5. substantive: the research itself
stage4_pages = list(manifest_rows("stage4"))
check(substantive, "stage 4 (HyperResearch) run, with archived pages", len(stage4_pages) > 0,
      "stage4/MANIFEST.tsv has no pages; run blocked on the Claude Code sign-in (stage4/README.md)")


def websearch_supplement():
    """Return (mode, verified page count, problems) for the Mac WebSearch supplement, or (None, 0, [reason])."""
    import re
    md = P / "stage1" / "supplement-websearch.md"
    man = P / "stage1" / "archive-websearch" / "MANIFEST.tsv"
    if not md.exists():
        return None, 0, ["stage1/supplement-websearch.md missing; Mac WebSearch supplement pending (PLAN.md)"]
    m = re.search(r"^## Queries \(WebSearch, (standard|extended) mode\)", md.read_text(encoding="utf-8"), re.M)
    if not m:
        return None, 0, ["supplement records no WebSearch query mode (standard or extended)"]
    pages, problems = 0, []
    if not man.exists():
        problems.append("stage1/archive-websearch/MANIFEST.tsv missing")
    else:
        for line in man.read_text(encoding="utf-8").splitlines()[1:]:
            cols = line.split("\t")
            if len(cols) < 5:
                continue
            f = man.parent / cols[4]
            if f.exists() and hashlib.sha256(f.read_bytes()).hexdigest() == cols[2]:
                pages += 1
            else:
                problems.append(f"archive-websearch/{cols[4]} missing or hash mismatch")
    if pages == 0:
        problems.append("no verified WebSearch supplement pages")
    return m.group(1), pages, problems


# The brief asks for WebSearch standard mode; extended mode is the stronger form of the same plain web search
# (coordinator, 2026-12-17 08:20Z). The mode actually used is recorded in the check name.
ws_mode, ws_pages, ws_problems = websearch_supplement()
check(substantive, f"stage 1 used WebSearch (standard or extended mode; used: {ws_mode or 'none'}, "
      f"{ws_pages} verified pages)", ws_mode and not ws_problems,
      "Pi session had no WebSearch tool; " + "; ".join(ws_problems))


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
