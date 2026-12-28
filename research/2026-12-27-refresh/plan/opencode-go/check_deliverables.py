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
Also: every reports.json changeRecord cites, in its source field, "<path> (SHA-256 <hex>)"
pairs whose file exists in this lane or in plan/freshness/archive and hashes to the cited
value (checked below, "changeRecords source SHA-256"); records are E375-scoped (modelIds) or
labelled notes/disposition-only, with canonical directions; models/plans values are exact and
cross-checked against aa/cohort.json; MANIFEST bytes columns match; every zero verdict is
venue-bounded; every not-reached.tsv has a header and ISO instants.
"""
import re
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

bad_time, bad_file, bad_sha, bad_bytes, n_rows = [], [], [], [], 0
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
        cands = [P / s / name, P / s / "archive" / name]
        path = next((x for x in cands if x.exists()), None)
        if path is None:
            bad_file.append(f"{s}/{name}")
        else:
            data = path.read_bytes()
            if hashlib.sha256(data).hexdigest() != sha:
                bad_sha.append(f"{s}/{name}")
            if len(cols) < 5 or not cols[4].isdigit() or int(cols[4]) != len(data):
                bad_bytes.append(f"{s}/{name}:{cols[4] if len(cols) > 4 else 'missing'}!={len(data)}")
check(structural, f"manifest fetch times are ISO timestamps ({n_rows} rows)", not bad_time, "; ".join(bad_time[:6]))
check(structural, "manifest files exist", not bad_file, "; ".join(bad_file[:6]))
check(structural, "manifest SHA-256 match", not bad_sha, "; ".join(bad_sha[:6]))
check(structural, "manifest bytes column equals file size", not bad_bytes, "; ".join(bad_bytes[:6]))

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
COHORT = json.loads((P.parents[1] / "aa" / "cohort.json").read_text(encoding="utf-8"))["configurations"]
COHORT = [c["id"] for c in COHORT]
EFFORT_ORDER = ["low", "medium", "max", "high", "xhigh"]  # display order: Luna low/medium/high; Ember max/high/xhigh
def efforts(base):
    found = set()
    for cid in COHORT:
        if cid == base:
            found.add("max")
        elif cid.startswith(base + "-") and cid[len(base) + 1:] in EFFORT_ORDER:
            found.add(cid[len(base) + 1:])
    return ", ".join(e for e in EFFORT_ORDER if e in found)
EXPECT_MODELS = [f"GPT-6 Luna ({efforts('gpt-6-luna')} efforts pooled)",
                 f"Muse Ember 1.1 ({efforts('muse-ember-1-1')} efforts pooled)",
                 "Tencent Hy4 Flash (disputed: API row hy4-flash Hy4.1 flash, O8 no route)"]
check(structural, "plans == the three Go plans exactly",
      S.get("plans") == ["OpenCode Go", "OpenCode Go Plus", "OpenCode Go Teams"], str(S.get("plans")))
check(structural, "models == cohort-derived efforts exactly (Luna low/medium/high; Ember max/high/xhigh)",
      S.get("models") == EXPECT_MODELS, f"got {S.get('models')} expected {EXPECT_MODELS}")
n_luna, n_ember, n_hy4 = (len([c for c in COHORT if c == b or c.startswith(b + "-")]) for b in ("gpt-6-luna", "muse-ember-1-1", "tencent-hy4-flash"))
readme = (P / "README.md").read_text(encoding="utf-8")
arith = f"{len(COHORT)}-{n_luna}-{n_ember}-{n_hy4} = {len(COHORT) - n_luna - n_ember - n_hy4}"
check(structural, "README cohort arithmetic matches aa/cohort.json", arith in readme, f"expected '{arith}' in README.md")
order = [x.get("stage") for x in stages]
check(structural, "four stages recorded in order with outcomes",
      order == ["plain web search", "Claude's Deep Research", "Silver Bullet's Deep Research", "HyperResearch"]
      and all(x.get("outcome") for x in stages), str(order))


# ---- change records: E375 scoping, canonical directions, notes-only labels, source SHA-256 ----
DIRECTIONS = ("benign", "adverse", "unclear")
SCOPE = {  # id -> (plans or None for 'not asserted', modelIds or None for notes/disposition-only)
    "opencode-go-gemini-4-argon-limit-15": (["OpenCode Go"], ["gemini-4-argon"]),
    "opencode-go-kimi-k3-1-pro-limit-60": (None, ["kimi-k3-1-pro"]),
    "opencode-go-muse-ember-1-1-availability-2026-12-16": (None, ["muse-ember-1-1"]),
    "opencode-go-deepseek-flash-1214-relabel": (None, None),
    "opencode-go-hy41-flash-o8-disposition": (None, None),
}
recs = {r.get("id"): r for r in R.get("changeRecords", [])}
check(structural, "changeRecords ids are exactly the five expected", set(recs) == set(SCOPE), str(sorted(recs)))
bad_scope, bad_dir, bad_label = [], [], []
for rid, (plans, mids) in SCOPE.items():
    r = recs.get(rid, {})
    if r.get("provider") != "OpenCode":
        bad_scope.append(f"{rid}: provider {r.get('provider')!r}")
    if r.get("direction") not in DIRECTIONS:
        bad_dir.append(f"{rid}: {r.get('direction')!r}")
    if mids is not None:
        if r.get("modelIds") != mids:
            bad_scope.append(f"{rid}: modelIds {r.get('modelIds')!r} != {mids}")
        if plans is not None and r.get("plans") != plans:
            bad_scope.append(f"{rid}: plans {r.get('plans')!r} != {plans}")
    else:
        if not str(r.get("adoption", "")).startswith(("notes-only", "disposition-only")) or "not a partitionSplit" not in str(r.get("adoption", "")):
            bad_label.append(f"{rid}: adoption {r.get('adoption')!r}")
check(structural, "scoped records carry E375 provider/plans/modelIds", not bad_scope, "; ".join(bad_scope))
check(structural, "directions are canonical (benign/adverse/unclear)", not bad_dir, "; ".join(bad_dir))
check(structural, "DeepSeek + Hy4.1 records labelled notes/disposition-only, not a partitionSplit", not bad_label, "; ".join(bad_label))

SRC_RE = re.compile(r"(\S+) \(SHA-256 ([0-9a-f]{64})\)")
bad_src = []
for rid, r in recs.items():
    src = r.get("source", "")
    pairs = SRC_RE.findall(src)
    if not pairs:
        bad_src.append(f"{rid}: no '<path> (SHA-256 <hex>)' pair")
    if len(re.findall(r"[0-9a-f]{64}", src)) != len(pairs):
        bad_src.append(f"{rid}: a SHA-256 string without its path")
    for path, sha in pairs:
        f = (P.parent / path[len("plan/"):]) if path.startswith("plan/") else (P / path)
        if not f.exists():
            bad_src.append(f"{rid}: missing {path}")
        elif hashlib.sha256(f.read_bytes()).hexdigest() != sha:
            bad_src.append(f"{rid}: sha mismatch {path}")
check(structural, "changeRecords source SHA-256 pairs resolve and hash", not bad_src, "; ".join(bad_src[:6]))

# ---- tracker-readers record lists all four archived bodies ----
trk = next((e for e in R.get("excludedCandidates", []) if e.get("id", "").startswith("tracker-readers")), {})
trk_files = sorted(a["file"] for a in trk.get("archive", []))
check(structural, "tracker-readers record lists all four archived issue/PR bodies",
      trk_files == sorted(f"stage2/archive/{n}.json" for n in ("gh-openusage-5", "gh-agent-orchestrator-11076", "gh-cliproxyapi-plugin-6", "gh-smooth-114")),
      str(trk_files))

# ---- every zero verdict is venue-bounded ----
BOUND = "among reached venues"
unb = [c.get("cell") for c in R.get("cells", []) if BOUND not in c.get("verdict", "")]
check(structural, "every reports.json cell verdict says 'among reached venues'", not unb, "; ".join(map(str, unb[:4])))
check(structural, "search-log qualifyingNewReportsNote venue-bounded and names Reddit",
      BOUND in S.get("qualifyingNewReportsNote", "") and "Reddit" in S.get("qualifyingNewReportsNote", ""))
check(structural, "README headline and Part B table venue-bounded",
      BOUND in readme.split("## Cohort mapping")[0] and BOUND in readme.split("## Part B")[1].split("Screened-out")[0])
check(structural, "README: Ember availability does not split (O105), partition restricted to Argon/Kimi",
      "Ember availability does not split (O105" in readme and "Ember/Argon/Kimi changes would partition" not in readme)

# ---- L1/L2 residuals: Luna cohort efforts match cohort.json; zero summaries venue-bounded ----
luna_bad, zero_bad = [], []
_stage_texts = {f"stage{i}/README.md": (P / f"stage{i}" / "README.md").read_text(encoding="utf-8") for i in (1, 2, 3, 4)}
for _name, _text in {**_stage_texts, "README.md": readme, "search-log-entry.json": (P / "search-log-entry.json").read_text(encoding="utf-8")}.items():
    _clean = re.sub(r"opencode-go-gpt-6-luna[^\s`]*", "", _text)
    _clean = re.sub(r"\{[^}]*\}-dollar-limit", "existing-routes", _clean)
    for _ln, _line in enumerate(_clean.splitlines(), 1):
        for _seg in re.split(r"[;|]", _line):
            if "luna" in _seg.lower() and "route" not in _seg.lower() and ("xhigh" in _seg.lower() or re.search(r"\bmax\b", _seg.lower())):
                luna_bad.append(f"{_name}:{_ln}: {_seg.strip()[:80]}")
# O4: cover stage3 artifacts too; check EVERY occurrence (no first-occurrence masking);
# also every bare "Eligible reports = 0" unbounded form (decision-record).
_stage3_texts = {}
for _f in ["research_report.md", "handoff.md", "critique.md", "vloop-rollup.json", "decision-record.md", "research-plan.md", "README.md", "scope.md", "outline.md", "triangulation.md", "queries.md"]:
    _fp = P / "stage3" / _f
    if _fp.exists():
        _stage3_texts[f"stage3/{_f}"] = _fp.read_text(encoding="utf-8")
for _name, _text in {**_stage_texts, **_stage3_texts, "search-log-entry.json": (P / "search-log-entry.json").read_text(encoding="utf-8")}.items():
    for _ln, _line in enumerate(_text.splitlines(), 1):
        _low = _line.lower()
        # every "0 eligible" occurrence must be followed within its segment by the bound
        for _m in re.finditer(r"0 eligible", _line):
            _win_end = len(_line)
            _nxt = _line.find("0 eligible", _m.end())
            if _nxt != -1:
                _win_end = min(_win_end, _nxt)
            for _sep in (";", "|"):
                _si = _line.find(_sep, _m.end())
                if _si != -1:
                    _win_end = min(_win_end, _si)
            _after = _line[_m.end():min(_win_end, _m.end()+120)].lower()
            if not _after.startswith((" among reached venues", " reports among reached venues", " end-user reports among reached venues", " among reached venues", " reports among reached venues")) and "among reached venues" not in _after[:80]:
                zero_bad.append(f"{_name}:{_ln}")
        # unbounded "Eligible reports = 0" form
        if re.search(r"eligible reports\s*=\s*0", _low) and "among reached venues" not in _low:
            zero_bad.append(f"{_name}:{_ln} (bare 'Eligible reports = 0')")
check(structural, "no xhigh/max in any Luna cohort-effort phrase (cohort.json: low/medium/high)", not luna_bad, "; ".join(luna_bad[:6]))
check(structural, "no '11/11' in search-log-entry.json", "11/11" not in (P / "search-log-entry.json").read_text(encoding="utf-8"))
check(structural, "every '0 eligible' in stage READMEs + stage3 artifacts + search-log-entry.json carries 'reached venues' at EVERY occurrence", not zero_bad, "; ".join(zero_bad[:6]))
# O4/O2: stale literal substring-verified 11/11 claim banned in stage3 artifacts (claims-support "11 supported" is legitimate and not banned)
_sv_bad = []
for _name, _text in _stage3_texts.items():
    if "substring-verified" in _text:
        _sv_bad.append(_name)
check(structural, "no literal 'substring-verified' claim in stage3 artifacts", not _sv_bad, ", ".join(_sv_bad))
# minor README.md:58: stage-1 line bound must name the unreachable venues there
check(structural, "README.md:58 stage-1 bound names Reddit/X/LINUX DO",
      "Reddit" in readme.splitlines()[57] and "X" in readme.splitlines()[57] and "LINUX DO" in readme.splitlines()[57],
      readme.splitlines()[57][:120] if len(readme.splitlines())>57 else "missing")

# ---- not-reached.tsv: header and ISO instants in every stage ----
nr_bad = []
for s in ["stage1", "stage2", "stage3", "stage4"]:
    lines = [l for l in (P / s / "not-reached.tsv").read_text(encoding="utf-8").splitlines() if l.strip()]
    if not lines or not lines[0].startswith("fetchUtc\t"):
        nr_bad.append(f"{s}: no header")
    for l in lines[1:]:
        if not re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(Z|\+00:00)\t", l):
            nr_bad.append(f"{s}: row without instant: {l[:40]!r}")
check(structural, "every not-reached.tsv has a header and ISO instants", not nr_bad, "; ".join(nr_bad[:6]))

# ---- stage-3 quote verification honesty: raw-exact count stated ----
raw_exact, total_q = 0, 0
for l in (P / "stage3" / "evidence.jsonl").read_text(encoding="utf-8").splitlines():
    e = json.loads(l)
    total_q += 1
    raw = (P / e["locator"].replace("archived copy ", "")).read_bytes().decode("utf-8", "replace")
    raw_exact += e["quote"] in raw
s3 = (P / "stage3" / "README.md").read_text(encoding="utf-8")
check(structural, f"stage3 README states {raw_exact}/{total_q} raw-exact (+ normalization note)",
      f"{raw_exact}/{total_q} raw-exact" in s3 and "JSON-escaped" in s3, "stage3/README.md still claims 11/11 without normalization note")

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
