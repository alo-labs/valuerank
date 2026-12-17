"""Build rows.json per board in earlier captures' shapes + diff vs last capture.
Boards: livebench (all releases, weighted Overall), bughunt (runs), vulcan (CSV rows),
argo handled by extract_argo_rows.py, aicd parsed by parse_aicd.py, tbench HTTPS-payload parse (flagged).
Run: python3 research/2026-12-17-ember-1-1-admission/third-party/tools/build_rows.py
"""
import csv, hashlib, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
NEW=ROOT/"research/2026-12-17-ember-1-1-admission/third-party"
OLD03=ROOT/"research/2026-12-03-recapture/third-party"
OLD08=ROOT/"research/2026-12-08-adopt-vulcan-argo"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def readat(p):
    try: return Path(p).read_text().strip()
    except: return None

# ---------- LiveBench ----------
lbdir=NEW/"livebench"
releases=["20261014","20261025","20261106","20261216"]
COLS=[("Long Agentic","long_agentic"),("Reasoning","reasoning"),("Coding","coding"),("Browser","browser"),("Data Analysis","data_analysis"),("Research","research"),("Design","design")]
site=(lbdir/"site-main.js").read_text(errors="replace")
def lb_meta(model):
    m=re.search(r'"'+re.escape(model)+r'":\{([^}]*)\}', site)
    if not m: return {}
    s=m.group(1)
    dn=re.search(r'displayName:"([^"]+)"',s); eff=re.search(r'effort:"([^"]+)"',s); ver=re.search(r'version:"([^"]+)"',s)
    return {"displayName": dn.group(1) if dn else None, "effort": eff.group(1) if eff else None, "version": ver.group(1) if ver else None}
lb_out={"source":"https://livebench.ai/data/<release>/table.csv (per-release files saved alongside; Overall = weighted mean per categories.json _overall_weights: Long Agentic 2, Coding 1.5, Design 1.5, others 1; verified vs 2026-12-03 capture values)",
        "capturedAt": readat(lbdir/"readAt.txt"), "bundle":"main.66801f8e.js", "releases":releases,
        "boardUpdated":{"20261216":"2026-12-16","20261106":"2026-11-06 (prior pin O211)"}, "rowsByRelease":{}}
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
bh_out={"source":"https://bughunt.productcompass.pm/data/benchmark.json (byte-identical to data/benchmark.json at HEAD 436b2f3ffeae4fbb6c38ceb06af9435549b703aa, verified by clone cmp/sha256)",
        "capturedAt": readat(bhdir/"readAt.txt"), "headCommit":"436b2f3ffeae4fbb6c38ceb06af9435549b703aa",
        "boardUpdated": b["meta"]["updated"], "meta": b["meta"], "rows": b["runs"], "harnessComparisonRuns": b["harness_comparison_runs"],
        "rowCount": len(b["runs"])}
(bhdir/"rows.json").write_text(json.dumps(bh_out,indent=1)+"\n")
print("bughunt rows",len(b["runs"]),"new ids vs Dec03:",len([r for r in b["runs"] if r["id"] not in oldkeys]))

# ---------- Vulcan ----------
vdir=NEW/"vulcan"
vrows=list(csv.DictReader(open(vdir/"swe-v4-board.csv")))
oldv=list(csv.DictReader(open(OLD08/"vulcan/swe-v4-board.csv")))
v_out={"source":"https://vulcanbench.com/leaderboard.html board CSV (assets/data/swe-v4-board.csv at HEAD 0227db0af5a7e0703b45327cd3ffa4290d424ad9) + leaderboard.html (Updated 2026-12-15, archived 2026-12-05)",
       "capturedAt": readat(vdir/"readAt.txt"), "headCommit":"0227db0af5a7e0703b45327cd3ffa4290d424ad9",
       "boardUpdated":"2026-12-15", "rowCount":len(vrows), "rows":vrows}
(vdir/"rows.json").write_text(json.dumps(v_out,indent=1)+"\n")
print("vulcan rows",len(vrows),"old",len(oldv))

# ---------- tbench HTTPS payload parse (flagged NOT a rendered capture) ----------
tdir=NEW/"tbench"
def flight_text_from_html(path):
    html=Path(path).read_text(errors="replace")
    parts=[]
    for m in re.finditer(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)', html, re.S):
        parts.append(json.loads(m.group(1)))
    return "".join(parts)
for ver,label in [("41","4.1"),("40","4.0")]:
    text=flight_text_from_html(tdir/f"index-v{ver}.html")
    dec=json.JSONDecoder(); found=None
    for m in re.finditer(r'"rows":\[\{"id":"[0-9a-f-]+","leaderboard_id"', text):
        rows,_=dec.raw_decode(text, m.start()+len('"rows":'))
        head=text[max(0,m.start()-600):m.start()]
        upd=re.findall(r'"updated_at":"([^"]+)"',head)
        cand=(rows, upd[-1] if upd else None)
        if found is None or len(rows)>len(found[0]): found=cand
    rows,upd=found
    out=[{"rank":r.get("rank"),"model":r["metadata"]["model_display"]["label"],"effort":r["metadata"].get("reasoning_effort"),"agent":r["metadata"]["agent_display"]["label"],"accuracy":r["metrics"].get("accuracy"),"ci95":r["metrics"].get("accuracy_ci95_half_width"),"date":r["metadata"].get("date"),"status":r.get("status"),"rowUpdatedAt":r.get("updated_at")} for r in rows]
    doc={"source":f"https://www.tbench.ai/?version={label}","scrapedAt":readat(tdir/"readAt.txt"),"leaderboardUpdatedAt":upd,"rowCount":len(out),"rows":out,
         "captureMethod":"plain-HTTPS HTML flight payload ONLY (see README: rendered capture BLOCKED, needs built-in browser)"}
    (tdir/f"rows-v{ver}.json").write_text(json.dumps(doc,indent=1)+"\n")
    print(f"tbench v{label} rows",len(out),"updated",upd)
print("done")
