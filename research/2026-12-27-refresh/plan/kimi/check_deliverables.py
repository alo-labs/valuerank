#!/usr/bin/env python3
"""Acceptance checks for the v3.14.0 Kimi lane (owned folder only).

Adapted from the anthropic-56 checker. Run from anywhere:
  python3 -I research/2026-12-27-refresh/plan/kimi/check_deliverables.py

Structural (exit 1): deliverables exist; manifests hash; reports archives hash;
every Kimi plan cell named; four stages in order; search-log shape (providers
["Kimi"], models ["Kimi K3.1 Pro"], targetedCells true, NO freshnessCheck key);
stage4 run-verify passed.
Verifier v-x4-kimi additions (H1/M1/M2/L1/L5): searchedOn, exact 10-plan set, exactly 10 cells (kimi-k3-1-pro),
change record is provider-only (no plans/meterFamily) with type/direction/date, its registry projection loads through
valuerank.plan_admission.profile_records/applies/splitting/check_directions, source+bracket SHAs recomputed against
stage1/archive, true O86 concordance (1.20x) with a self-test, GH #6597 in excludedCandidates, stage3/not-reached has instants,
README carries the venue-bounded sentence, TDD-LOG.md archived.
Substantive (exit 2): stage 4 run archived; stage-1 WebSearch substitution disclosed.
"""
import datetime as dt, hashlib, json, pathlib, re, sys
P = pathlib.Path(__file__).resolve().parent
import os
REPO = pathlib.Path(os.environ.get('VALUERANK_REPO') or P.parents[3])  # research/2026-12-27-refresh/plan/kimi -> repo root
sys.dont_write_bytecode = True  # never leave __pycache__ in valuerank/ (not an owned folder)
PLANS = ["Kimi legacy Andante","Kimi legacy Moderato","Kimi legacy Allegretto","Kimi legacy Allegro","Kimi legacy Vivace",
         "Kimi new Go","Kimi new Plus","Kimi new Pro","Kimi new Max","Kimi new Ultra"]
structural, substantive = [], []
def check(lst, name, ok, detail=""): lst.append((name, bool(ok), detail))
for f in ["stage1/README.md","stage2/README.md","stage3/README.md","stage4/README.md","reports.json","search-log-entry.json","README.md"]:
    check(structural, f"exists {f}", (P/f).exists())
for s in ["stage1","stage2","stage3","stage4"]:
    check(structural, f"exists {s}/MANIFEST.tsv", (P/s/"MANIFEST.tsv").exists())
def manifest_rows(stage):
    for line in (P/stage/"MANIFEST.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("file\t"): continue
        yield line.split("\t")
bad_time,bad_file,bad_sha,n_rows=[],[],[],0
for s in ["stage1","stage2","stage3","stage4"]:
    try: rows=list(manifest_rows(s))
    except OSError: rows=[]
    for cols in rows:
        if len(cols)<4: bad_time.append(f"{s}/malformed:{cols[:1]}"); continue
        n_rows+=1; name,fetched,sha=cols[0],cols[2],cols[3]
        try: dt.datetime.strptime(fetched[:19],"%Y-%m-%dT%H:%M:%S")
        except ValueError: bad_time.append(f"{s}/{name}={fetched}")
        cands=[P/s/name,P/s/"archive"/name,P/s/"hr-vault"/"research"/name,P/s/pathlib.Path(name).name]
        path=next((x for x in cands if x.exists()),None)
        if path is None: bad_file.append(f"{s}/{name}")
        elif hashlib.sha256(path.read_bytes()).hexdigest()!=sha: bad_sha.append(f"{s}/{name}")
check(structural,f"manifest fetch times ISO ({n_rows} rows)",not bad_time,"; ".join(bad_time[:6]))
check(structural,"manifest files exist",not bad_file,"; ".join(bad_file[:6]))
check(structural,"manifest SHA-256 match",not bad_sha,"; ".join(bad_sha[:6]))
try: R=json.loads((P/"reports.json").read_text(encoding="utf-8"))
except (OSError,ValueError) as e: R={"cells":[],"reports":[]}; check(structural,"reports.json parses",False,str(e))
else: check(structural,"reports.json parses",True)
check(structural,"every Kimi plan cell named (>=10 cells)",len(R.get("cells",[]))>=10,f"{len(R.get('cells',[]))} cells")
arch_n,arch_bad=0,[]
for rep in R.get("reports",[])+R.get("excludedCandidates",[]):
    for a in rep.get("archive",[]):
        arch_n+=1; path=P/a["file"]
        if not path.exists(): arch_bad.append(f"missing {a['file']}")
        elif hashlib.sha256(path.read_bytes()).hexdigest()!=a["sha256"]: arch_bad.append(f"sha {a['file']}")
check(structural,f"reports archives exist/hash ({arch_n})",not arch_bad,"; ".join(arch_bad[:6]))
def o86_ok(rep):
    v=rep.get("value",{})
    lo=v.get("lower"); hi=v.get("upper")
    return lo is not None and hi is not None and lo<=hi
check(structural,"eligible reports carry lower<=upper values",all(o86_ok(r) for r in R.get("reports",[]) if r.get("eligibleInWindow") is True))
CONCORDANCE=1.20  # O11/O86, as valuerank.plan_admission.CONCORDANCE
def o86_concordant(reps):
    """O86: largest lower <= 1.20 x smallest upper over every eligible report of one cell (needs >=2 reports)."""
    if len(reps)<2 or not all(o86_ok(r) for r in reps): return False
    return max(r["value"]["lower"] for r in reps) <= CONCORDANCE*min(r["value"]["upper"] for r in reps)
_a={"value":{"lower":1.0,"upper":2.0}}; _b={"value":{"lower":2.3,"upper":3.0}}; _c={"value":{"lower":2.5,"upper":3.0}}
check(structural,"O86 concordance helper self-test (1.20x boundary)",o86_concordant([_a,_b]) and not o86_concordant([_a,_c]) and not o86_concordant([_a]))
_elig={}
for r in R.get("reports",[]):
    if r.get("eligibleInWindow") is True: _elig.setdefault((r.get("plan"),r.get("model")),[]).append(r)
check(structural,"O86: every admitted cell has >=2 eligible reports that are concordant (1.20x)",all(o86_concordant(v) for k,v in _elig.items() if k in {(c.get("plan"),c.get("model")) for c in R.get("admittedCells",[]) if isinstance(c,dict)}) and (not R.get("admittedCells") or bool(_elig)))
check(structural,"zero admission is consistent: no eligible report, no admittedCells",R.get("admittedCells")==[] and R.get("reports")==[])
# cells: exactly ten, each K3.1 Pro
cells=R.get("cells",[])
check(structural,"exactly 10 cells, all kimi-k3-1-pro, each with a verdict",len(cells)==10 and all(c.get("model")=="kimi-k3-1-pro" and c.get("verdict") for c in cells),f"{len(cells)} cells")
# M1: GH #6597 structured exclusion
excl={e.get("id"):e for e in R.get("excludedCandidates",[])}
g=excl.get("gh-kimi-code-6597-third-party-429",{})
a6597=(g.get("archive") or [{}])[0]
check(structural,"M1: GH #6597 in excludedCandidates (archive stage2/archive/gh-6597-cn-429.json, 2026-12-18, ineligible, reason)",
      g.get("reportDate")=="2026-12-18" and g.get("eligibleInWindow") is False and bool(g.get("reason")) and a6597.get("file")=="stage2/archive/gh-6597-cn-429.json"
      and a6597.get("sha256")=="33e0912577a6a0fcc649d847197fa57cc79e8d871171864f641d5f01f3cf9392",str(g)[:80])
check(structural,"excludedCandidates archives total 3 (HN 50840650, GH 6318, GH 6597)",arch_n==3,f"{arch_n}")
# H1: change record provider-only, registry-valid
recs=R.get("changeRecords",[])
check(structural,"exactly one change record, provider Kimi, type limit, direction benign, date 2026-12-26",
      len(recs)==1 and recs[0].get("provider")=="Kimi" and recs[0].get("type")=="limit" and recs[0].get("direction")=="benign" and recs[0].get("date")=="2026-12-26",str(recs)[:100])
check(structural,"change record is provider-only: no plans, no meterFamily, no dateBasis; basis text carries bracket + both SHA prefixes",
      len(recs)==1 and not ({"plans","meterFamily","dateBasis"} & set(recs[0])) and all(x in recs[0].get("basis","") for x in ["2026-12-13","2026-12-26","05cfc37e","46d26c03","O84"]),str(sorted(recs[0])) if recs else "none")
def sha_of(rel):
    q=P/rel.split(" ")[0]
    return hashlib.sha256(q.read_bytes()).hexdigest() if q.exists() else None
check(structural,"change record sourceSha256/bracketSourceSha256 recomputed against stage1/archive files",
      len(recs)==1 and sha_of(recs[0].get("sourceFile","x"))==recs[0].get("sourceSha256") and sha_of(recs[0].get("bracketSourceFile","x"))==recs[0].get("bracketSourceSha256")
      and recs[0].get("sourceFile","").startswith("stage1/archive/") and recs[0].get("bracketSourceFile","").startswith("stage1/archive/"))
def admission_probe():
    sys.path.insert(0,str(REPO))
    from valuerank import plan_admission as pa
    rec={k:recs[0][k] for k in ("provider","type","direction","date","basis") if k in recs[0]}
    # the profile as the registry holds it (E375/O113): Claude meter family only; a record with an unknown family raises
    profile={"meterFamilies":{"Claude":["Claude Pro"]},"partitionSplits":[{k:v for k,v in recs[0].items() if k in ("provider","type","direction","date","basis","plans","meterFamily","modelIds")}]}
    loaded=pa.profile_records(profile)  # raises on an unknown meterFamily
    assert [r["date"] for r in pa.splitting(loaded)]==["2026-12-26"], "record must split the partition (type limit)"
    pa.check_directions(loaded)
    for plan in PLANS:
        rep={"provider":"Kimi","plan":plan,"modelId":"kimi-k3-1-pro"}
        assert pa.applies(loaded[0],rep), f"record does not apply to {plan}"
        assert pa.partition({**rep,"windowStart":"2026-12-01","windowEnd":"2026-12-10"},loaded)==0
        assert pa.partition({**rep,"windowStart":"2026-12-27","windowEnd":"2026-12-27"},loaded)==1
    assert not pa.applies(loaded[0],{"provider":"Anthropic","plan":"Claude Pro","modelId":"x"})
    return "applies to all 10 Kimi plan labels, not to Anthropic"
try: detail=admission_probe(); ok=True
except Exception as e: detail=f"{type(e).__name__}: {e}"; ok=False
check(structural,"H1: change record loads through valuerank.plan_admission (profile_records, splitting, check_directions, applies x10 plans, partition)",ok,detail)
try:
    S=json.loads((P/"search-log-entry.json").read_text(encoding="utf-8")); stages=S.get("stages",[])
except (OSError,ValueError) as e: S={}; stages=[]; check(structural,"search-log-entry.json parses",False,str(e))
order=[x.get("stage") for x in stages]
check(structural,"four stages in order with outcomes",order==["plain web search","Claude's Deep Research","Silver Bullet's Deep Research","HyperResearch"] and all(x.get("outcome") for x in stages),str(order))
check(structural,"search-log providers/models/targetedCells, NO freshnessCheck",S.get("providers")==["Kimi"] and S.get("models")==["Kimi K3.1 Pro"] and S.get("targetedCells") is True and "freshnessCheck" not in S,f"{S.get('providers')} {S.get('models')} targeted={S.get('targetedCells')} fresh={'freshnessCheck' in S}")
check(structural,"search-log searchedOn == 2026-12-27",S.get("searchedOn")=="2026-12-27",str(S.get("searchedOn")))
check(structural,"search-log plans are exactly the 10 Kimi plans",sorted(S.get("plans",[]))==sorted(PLANS) and len(S.get("plans",[]))==10,str(S.get("plans")))
_cl=S.get("changesFound","")
check(structural,"search-log changesFound states the provider-only record (no meterFamily wording)","provider-only" in _cl and "meterFamily" not in _cl,_cl[:90])
# L1: stage3 not-reached carries attempt instants
_rows=[l for l in (P/"stage3"/"not-reached.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
check(structural,"L1: every stage3/not-reached.tsv row cites an ISO attempt instant",bool(_rows) and all(re.search(r"20\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ",l) for l in _rows),f"{len(_rows)} rows")
_rd=(P/"README.md").read_text(encoding="utf-8")
check(structural,"L5: README Part B carries the venue-bounded qualifier","0 eligible in reached venues; Reddit/X/LINUX DO/Zhihu unreached (see Stages)." in _rd)
check(structural,"README change-record text is provider-only (no meterFamily/plans-grouping claim)","Kimi membership credit pool" not in _rd)
check(structural,"L4: TDD-LOG.md and stage3 validation logs archived",(P/"TDD-LOG.md").exists() and (P/"stage3"/"validation"/"validate_report.log").exists() and (P/"stage3"/"validation"/"verify_claim_support.json").exists())
try:
    V=json.loads((P/"stage4"/"run-verify.json").read_text(encoding="utf-8")); vpass=V.get("data",{}).get("passed") is True
except (OSError,ValueError): vpass=False
check(structural,"stage4 run-verify passed",vpass)
stage4_pages=list(manifest_rows("stage4")) if (P/"stage4"/"MANIFEST.tsv").exists() else []
check(substantive,"stage 4 run, with archived pages",len(stage4_pages)>0 and vpass,"stage4/MANIFEST empty or verify not passed (see stage4/README.md)")
try: disclosed="Plain web search tool was not available" in (P/"stage1"/"README.md").read_text(encoding="utf-8")
except OSError: disclosed=False
check(substantive,"stage 1 substitution disclosed",disclosed,"stage1/README.md lacks disclosure")
def report(title,rows):
    print(title)
    for name,ok,detail in rows: print(f"  {'PASS' if ok else 'FAIL'}  {name}"+(f"  [{detail}]" if detail and not ok else ""))
    return sum(1 for _,ok,_ in rows if not ok)
f1=report("STRUCTURAL",structural); f2=report("SUBSTANTIVE",substantive)
print(f"structural failures: {f1}; substantive failures: {f2}")
if f1: sys.exit(1)
if f2: sys.exit(2)
