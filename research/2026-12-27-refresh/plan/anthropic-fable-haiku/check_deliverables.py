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

Verifier-fix additions (v-x4-claude-incr.report.md H1/M1/M2/L1-L4): carriedOutsideWindow archives
exist and hash; searchedOn is exactly 2026-12-27; no duplicate MANIFEST rows; stage-4 verdict table has the 10-row
standard; change records carry proposeToRegistry false + plansScope and load through valuerank.plan_admission
profile_records()/applies(); the O86 sensitivity sentence is present; Stage-1-only candidates are in
excludedCandidates; search-log `unreachable` carries attempt instants and says X was not attempted.

Substantive check (exit 2 if it fails, lane incomplete): stage 4 actually run and archived
(HyperResearch run-verify passed + MANIFEST rows). Stage 1 in this Pi session has no
WebSearch tool, so the template's WebSearch-supplement gate is replaced by an honest
disclosure check: stage1/README.md must state the substitution (it does).
"""
import datetime as dt
import hashlib
import json
import pathlib
import re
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

# L1: no duplicate MANIFEST rows (a file listed twice inflates the distinct-archive count)
dup_rows = []
for s_ in ["stage1", "stage2", "stage3", "stage4"]:
    seen = {}
    for cols in manifest_rows(s_):
        seen[cols[0]] = seen.get(cols[0], 0) + 1
    dup_rows += [f"{s_}/{k}x{v}" for k, v in seen.items() if v > 1]
check(structural, "no duplicate MANIFEST rows (L1)", not dup_rows, "; ".join(dup_rows[:6]))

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

# H1: carriedOutsideWindow archives (e.g. Huryn) must exist in the lane and hash too
carry_n, carry_bad = 0, []
for rep in R.get("carriedOutsideWindow", []):
    for a in rep.get("archive", []):
        carry_n += 1
        path = P / a["file"]
        if not path.exists():
            carry_bad.append(f"missing {a['file']}")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != a["sha256"]:
            carry_bad.append(f"sha {a['file']}")
check(structural, f"reports.json carriedOutsideWindow archives exist and hash ({carry_n})", carry_n > 0 and not carry_bad, "; ".join(carry_bad[:6]) or "none listed")

# L3: Stage-1-only candidates are carried into excludedCandidates
ex_ids = " ".join(str(r.get("id", "")) for r in R.get("excludedCandidates", []))
missing_ex = [k for k in ("113534", "116642", "digitalmatters") if k not in ex_ids]
check(structural, "excludedCandidates cover stage-1-only candidates #113534, #116642, digitalmatters (L3)", not missing_ex, ", ".join(missing_ex))

# M2: sensitivity sentence on the Apprehensive basis
cells = R.get("cells", [])
ult = cells[2] if len(cells) > 2 else {}
sens = " ".join(str(ult.get(k, "")) for k in ("verdict", "o86"))
check(structural, "Ultra cell states the Apprehensive-basis sensitivity (M2)",
      "Sensitivity" in sens and "356" in sens and "0 admitting pairs" in sens, "no sensitivity sentence in cells[2]")

# verdict invariants (no cell admitted; O86 arithmetic)
rep_by_id = {r.get("id"): r for r in R.get("reports", [])}
try:
    ap = rep_by_id["apprehensive-ultra-fable52-wk"]["value"]["upper"]
    orw = rep_by_id["orwamahmoud-ultra-fable52-wk"]["value"]["fullWeekEquivalentLower"]
    o86_ok = orw > 1.20 * ap and f"{1.20 * ap:.2f}" == "854.40"
except (KeyError, TypeError):
    o86_ok = False
check(structural, "O86 discordance recomputes (1,049.09 > 1.20 x 712 = 854.40) and admittedCells empty",
      o86_ok and R.get("admittedCells") == [])

# M1: change records are confirmation-only and must load through the registry code
cr = R.get("changeRecords", [])
m1_bad = [r.get("id") for r in cr if r.get("proposeToRegistry") is not False or not r.get("plansScope")]
check(structural, "changeRecords carry proposeToRegistry: false and a plansScope statement (M1)", cr and not m1_bad, ", ".join(map(str, m1_bad)))
repo = P.parents[3]
sys.dont_write_bytecode = True
sys.path.insert(0, str(repo))
try:
    from valuerank import plan_admission as pa
    probe = {"meterFamilies": {}, "partitionSplits": cr}
    loaded = pa.profile_records(probe)
    pa.splitting(loaded)
    pa.check_directions(loaded)
    pro_fable = {"provider": "Anthropic", "plan": "Claude Pro", "modelId": "claude-fable-5-2"}
    max_fable = {"provider": "Anthropic", "plan": "Claude Max 5x", "modelId": "claude-fable-5-2"}
    pro_haiku = {"provider": "Anthropic", "plan": "Claude Pro", "modelId": "claude-haiku-5-5"}
    team_fable = {"provider": "Anthropic", "plan": "Claude Team (standard seats)", "modelId": "claude-fable-5-2"}
    ent_fable = {"provider": "Anthropic", "plan": "Claude Enterprise (standard legacy seats)", "modelId": "claude-fable-5-2"}
    team_haiku = {"provider": "Anthropic", "plan": "Claude Team (standard seats)", "modelId": "claude-haiku-5-5"}
    ent_haiku = {"provider": "Anthropic", "plan": "Claude Enterprise (standard legacy seats)", "modelId": "claude-haiku-5-5"}
    reg_ok = (bool(loaded) and all(pa.applies(r, pro_fable) and pa.applies(r, team_fable) and pa.applies(r, ent_fable) for r in loaded)
              and not any(pa.applies(r, max_fable) or pa.applies(r, pro_haiku) or pa.applies(r, team_haiku) or pa.applies(r, ent_haiku) for r in loaded))
    reg_detail = "records load but scope is wrong (must apply to Pro, Team standard and Enterprise standard-legacy x Fable 5.2 only)"
except Exception as e:  # noqa: BLE001 - any failure is a failed check
    reg_ok, reg_detail = False, f"{type(e).__name__}: {e}"
check(structural, "changeRecords load via plan_admission.profile_records/splitting/check_directions and applies() scopes Pro, Team standard and Enterprise standard-legacy x Fable 5.2 only (M1)", reg_ok, reg_detail)
_shorthand = "Pro x Fable 5.2 only"
check(structural, "README.md and reports.json no longer contain 'Pro x Fable 5.2 only' shorthand",
      _shorthand not in (P / "README.md").read_text(encoding="utf-8") and _shorthand not in (P / "reports.json").read_text(encoding="utf-8"))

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
      and S.get("searchedOn") == "2026-12-27", str({k: S.get(k) for k in ("targetedCells", "providers", "models", "plans", "searchedOn")}))

# L4: unreachable venues carry attempt instants; X is stated as not attempted
unr = str(S.get("unreachable", ""))
n_inst = len(re.findall(r"2026-12-27T\d\d:\d\d:\d\dZ", unr))
check(structural, "search-log unreachable carries attempt instants and says X was not attempted (L4)",
      n_inst >= 6 and re.search(r"X[^.]*not attempted", unr) is not None, f"{n_inst} instants")
check(structural, "reports.json asOf is 2026-12-27", R.get("asOf") == "2026-12-27")

# L2: stage-4 per-cell verdict table keeps the 10-row standard (Team standard and premium separate)
s4 = (P / "stage4" / "README.md").read_text(encoding="utf-8") if (P / "stage4" / "README.md").exists() else ""
tbl = s4.split("## Per-cell verdicts", 1)[-1]
rows10 = re.findall(r"^\| (\d+) \|", tbl, flags=re.M)
check(structural, "stage4/README per-cell verdict table has 10 rows (L2)", len(rows10) == 10, f"{len(rows10)} rows")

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
