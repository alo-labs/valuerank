"""Build rows.json per board in the template's shapes (v3.14.0 refresh, 2026-12-27).
Adapted from research/2026-12-17-ember-1-1-admission/third-party/tools/build_rows.py (same method):
HEAD commits, board dates, bundle name and LiveBench release list are read from this capture's
capture-manifest.json/files rather than hard-coded; tbench.ai is not parsed (needs a rendered browser).
Run: python3 -I research/2026-12-27-refresh/third-party/tools/build_rows.py
"""
import csv, hashlib, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
NEW=ROOT/"research/2026-12-27-refresh/third-party"
OLD03=ROOT/"research/2026-12-03-recapture/third-party"
OLD08=ROOT/"research/2026-12-08-adopt-vulcan-argo"
OLD17=ROOT/"research/2026-12-17-ember-1-1-admission/third-party"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def readat(p):
    try: return Path(p).read_text().strip()
    except: return None

# ---------- LiveBench ----------
lbdir=NEW/"livebench"
_cap=json.loads((NEW/"capture-manifest.json").read_text())["livebench"]
releases=_cap["releases"]
COLS=[("Long Agentic","long_agentic"),("Reasoning","reasoning"),("Coding","coding"),("Browser","browser"),("Data Analysis","data_analysis"),("Research","research"),("Design","design")]
site=(lbdir/"site-main.js").read_text(errors="replace")
def lb_meta(model):
    m=re.search(r'"'+re.escape(model)+r'":\{([^}]*)\}', site)
    if not m: return {}
    s=m.group(1)
    dn=re.search(r'displayName:"([^"]+)"',s); eff=re.search(r'effort:"([^"]+)"',s); ver=re.search(r'version:"([^"]+)"',s)
    return {"displayName": dn.group(1) if dn else None, "effort": eff.group(1) if eff else None, "version": ver.group(1) if ver else None}
lb_out={"source":"https://livebench.ai/data/<release>/table.csv (per-release files saved alongside; Overall = weighted mean per categories.json _overall_weights: Long Agentic 2, Coding 1.5, Design 1.5, others 1; verified vs 2026-12-03 capture values)",
        "capturedAt": readat(lbdir/"readAt.txt"), "bundle":_cap.get("bundle"), "releases":releases,
        "boardUpdated":{r: f"{r[:4]}-{r[4:6]}-{r[6:8]}" for r in releases}, "rowsByRelease":{}}
for rel in releases:
    cats=json.loads((lbdir/f"categories-{rel}.json").read_text())
    w={name: float(cats.get("_overall_weights",{}).get(name,1.0)) for name,_ in COLS}
    rows=[]
    for r in csv.DictReader(open(lbdir/f"table-{rel}.csv")):
        catscores={name: float(r[col]) for name,col in COLS}
        overall=round(sum(w[n]*catscores[n] for n,_ in COLS)/sum(w.values()),2)
        meta=lb_meta(r["model"])
        rows.append({"model": r["model"], **meta, "categories": catscores, "overall": overall})
    rows.sort(key=lambda x:-x["overall"])
    lb_out["rowsByRelease"][rel]={"release":rel,"rows":rows,"count":len(rows)}
(lbdir/"rows.json").write_text(json.dumps(lb_out,indent=1)+"\n")
print("livebench", {rel: len(v["rows"]) for rel,v in lb_out["rowsByRelease"].items()})

# ---------- Bug Hunt ----------
bhdir=NEW/"bughunt"
b=json.loads((bhdir/"benchmark.json").read_text())
old=json.loads((OLD03/"bughunt/benchmark.json").read_text())
def runkey(r): return (r["model"],r.get("harness"),r.get("effort"),str(r.get("n_runs")),str(r.get("fixed")))
oldkeys={r["id"] for r in old["runs"]}
bh_out={"source":"https://bughunt.productcompass.pm/data/benchmark.json (byte-identical to data/benchmark.json at the ls-remote HEAD this capture records in capture.json, verified by clone cmp/sha256)",
        "capturedAt": readat(bhdir/"readAt.txt"), "headCommit":json.loads((NEW/"capture-manifest.json").read_text())["bughunt"]["lsRemote"]["head"],
        "boardUpdated": b["meta"]["updated"], "meta": b["meta"], "rows": b["runs"], "harnessComparisonRuns": b["harness_comparison_runs"],
        "rowCount": len(b["runs"])}
(bhdir/"rows.json").write_text(json.dumps(bh_out,indent=1)+"\n")
print("bughunt rows",len(b["runs"]),"new ids vs Dec03:",len([r for r in b["runs"] if r["id"] not in oldkeys]))
old17=json.loads((OLD17/"bughunt/rows.json").read_text())
old17ids={r["id"] for r in old17["rows"]}
print("bughunt new ids vs 2026-12-17 capture:",len([r for r in b["runs"] if r["id"] not in old17ids]))

# ---------- Vulcan ----------
vdir=NEW/"vulcan"
vrows=list(csv.DictReader(open(vdir/"swe-v4-board.csv")))
oldv=list(csv.DictReader(open(OLD08/"vulcan/swe-v4-board.csv")))
_vcap=json.loads((NEW/"capture-manifest.json").read_text())["vulcan"]
_vhead=_vcap.get("headCommit")
_vpage=(vdir/"leaderboard.html").read_text(errors="replace")
_m=re.search(r"Updated (20\d\d-\d\d-\d\d)", _vpage)
_vupd=_m.group(1) if _m else _vcap.get("boardUpdated")
v_out={"source":f"https://vulcanbench.com/leaderboard.html board CSV (assets/data/swe-v4-board.csv at HEAD {_vhead}) + leaderboard.html (Updated {_vupd})",
       "capturedAt": readat(vdir/"readAt.txt"), "headCommit":_vhead,
       "boardUpdated":_vupd, "rowCount":len(vrows), "rows":vrows}
(vdir/"rows.json").write_text(json.dumps(v_out,indent=1)+"\n")
print("vulcan rows",len(vrows),"old",len(oldv))

# ---------- tbench: not parsed (needs a rendered browser; Orchestrator does it) ----------
print("tbench: BLOCKED rendered capture (needs browser, Orchestrator does it); no rows parsed")
print("done")
