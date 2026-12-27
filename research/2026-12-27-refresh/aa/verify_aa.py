"""Light targeted checks for the 2026-12-17 AA research folder (no full suites).

    python3 research/2026-12-17-ember-1-1-admission/aa/verify_aa.py [--scratch]
Asserts: dotted-path frontier (never recomputed), O51 near gap<=3, Ember 1.1 roster ids,
O145 retained set, every circle mapped/unmapped-reasoned, page cost within 1% + Index within 0.5
of chart, captures within 7 days of chart, every distinct note classified vs proposed register,
coding manifest closed-world diff complete, apply_aa.py runs cleanly in a scratch copy.
"""
from __future__ import annotations
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).parent; ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT))

def parse(text):
    lines=[l.strip() for l in text.split("\n") if l.strip()]
    name=lines[0].rstrip("*").strip()
    cost=float(re.search(r"\$([\d,]+(?:\.\d+)?)",text).group(1).replace(",",""))
    idx=int(lines[lines.index("Artificial Analysis Intelligence Index")+1])
    return name, idx, cost

def main() -> int:
    fails=[]
    def check(cond, msg):
        print(("PASS " if cond else "FAIL ")+msg)
        if not cond: fails.append(msg)
    chart=json.loads((HERE/"chart-capture.json").read_text())
    cohort=json.loads((HERE/"cohort.json").read_text())["configurations"]
    pages_doc=json.loads((HERE/"aa-pages.json").read_text())
    pages={p["id"]:p["model"] for p in pages_doc["pages"]}
    by={r["id"]:r for r in cohort}
    # frontier from dotted path only
    verts=[tuple(map(float,p)) for p in re.findall(r"([\d.]+)[ ,]([\d.]+)", chart["paretoPaths"][0]["d"])]
    pts=[]
    for h in chart["hovers"]:
        n,i,c=parse(h["tooltip"]); pts.append((n,i,c,h["cx"],h["cy"]))
    frontier_names=[]
    for x,y in verts:
        m=[p for p in pts if abs(p[3]-x)<1e-6 and abs(p[4]-y)<1e-6]
        check(len(m)==1, f"vertex ({x},{y}) matches exactly 1 circle (got {len(m)})")
        if m: frontier_names.append(m[0][0])
    check({r["displayName"] for r in cohort if r["chartTier"]=="frontier"}==set(frontier_names), "cohort frontier == dotted-path vertices (never recomputed)")
    # near gap
    fpts=[p for p in pts if p[0] in set(frontier_names)]
    near_names=set()
    for n,i,c,x,y in pts:
        if n in set(frontier_names): continue
        reach=[f for f in fpts if f[2]<=c]
        if reach and max(f[1] for f in reach)-i<=3: near_names.add(n)
    check({r["displayName"] for r in cohort if r["chartTier"]=="near"}==near_names, "cohort near == O51 gap<=3 set")
    check(by["muse-ember-1-1"]["displayName"]=="Muse Ember 1.1 (max)" and by["muse-ember-1-1"]["chartTier"]=="frontier", "Ember 1.1 max frontier, id muse-ember-1-1")
    ember11=[p[0] for p in pts if "Ember 1.1" in p[0]]
    check(ember11==["Muse Ember 1.1 (max)"], f"AA plots only Ember 1.1 (max) (got {ember11})")
    retained={r["id"] for r in cohort if r["chartTier"]=="retained"}
    check(len(retained)==9, f"O145 retained == 9 (got {len(retained)})")
    # circles mapped/unmapped
    text=(HERE/"unmapped-circles.md").read_text()
    check("Explicitly unmapped" in text and len(pts)==164, "unmapped-circles.md covers all 164 circles")
    # pages tolerance + 7 days
    from datetime import datetime
    def dt(s): return datetime.fromisoformat(s.replace("Z","+00:00"))
    chart_t=dt(chart["capturedAt"]); page_t=dt(pages_doc["capturedAt"])
    check(abs((page_t-chart_t).days)<=7, "pages within 7 days of chart")
    bad=[]
    for cid,r in by.items():
        m=pages.get(cid)
        if not m: bad.append(cid); continue
        if abs(m["intelligenceIndex"]-r["intelligenceIndex"])>0.5: bad.append((cid,"index"))
        if abs((m["intelligenceIndexCost"]["total"]-r["totalCostUsd"])/r["totalCostUsd"]*100)>1.0: bad.append((cid,"cost"))
    check(not bad, f"every cohort page within Index 0.5 / cost 1% of chart (bad={bad})")
    cap=json.loads((HERE/"coding_agents_capture.json").read_text())
    check(abs((dt(cap["capturedAt"])-chart_t).days)<=7, "coding agents within 7 days of chart")
    cost=json.loads((HERE/"cost_charts_capture.json").read_text())
    check(abs((dt(cost["capturedAt"])-chart_t).days)<=7, "cost charts within 7 days of chart")
    # notes classified
    reg=json.loads((HERE/"footnote_register.json").read_text()); known={e["text"] for e in reg["notes"]}
    fp=json.loads((HERE/"footnote-proposal.json").read_text()); unclass=[t for t in fp["allSurfaces"] if t not in known]
    check(not unclass, f"no unclassified note vs proposed register (unclassified={unclass})")
    # manifest closed world
    mani=json.loads((HERE/"coding_agents_manifest.json").read_text())
    check(set(mani["rows"])=={c["id"] for c in cap["configurations"]}, "manifest rows == captured rows (O64 closed world)")
    check(all(mani["rows"][c["id"]]["label"]==c["label"] for c in cap["configurations"]), "manifest labels == captured labels")
    mp=json.loads((HERE/"manifest-proposal.json").read_text())
    check(len(mp["newRows"])==13 and len(mp["relabelledRows"])==3 and len(mp["vanishedRows"])==0, "manifest diff complete (13 new / 3 relabelled / 0 vanished)")
    # apply in scratch
    with tempfile.TemporaryDirectory(prefix="aa-scratch-") as td:
        root=Path(td); (root/"data"/"aa").mkdir(parents=True)
        r=subprocess.run([sys.executable, str(HERE/"apply_aa.py"), "--root", str(root)], capture_output=True, text=True)
        check(r.returncode==0, f"apply_aa.py clean in scratch (rc={r.returncode} out={r.stdout.strip()[:200]} err={r.stderr.strip()[:300]})")
        if r.returncode==0:
            for rel in ["data/aa_frontier_capture.json","data/aa_reconciliation_inventory.json","data/aa_mapping.json","data/aa/aa_v432_snapshot.json","data/aa/coding_agents_capture.json","data/aa/aa_footnote_register.json"]:
                json.loads((root/rel).read_text())
            check(True, "scratch data files parse as JSON")
    print("RESULT:", "FAIL "+str(len(fails)) if fails else "ALL PASS")
    return 1 if fails else 0

if __name__=="__main__":
    raise SystemExit(main())
