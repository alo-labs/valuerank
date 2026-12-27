"""Light targeted checks for the 2026-12-27 AA research folder (no full suites).

    python3 research/2026-12-27-refresh/aa/verify_aa.py [--scratch]
Asserts: dotted-path frontier (never recomputed), O51 near gap<=3, Ember 1.1 roster
(chart vs cohort / aa_mapping / configuration-map ids), O145 retained set (read from
aa_frontier_capture.json / aa_reconciliation_inventory.json, not a literal), every circle
mapped/unmapped-reasoned (counts from chart-capture.json + unmapped-circles.md header),
page cost within 1% + Index within 0.5 of chart and captures within 7 days of chart with
carried pages exempt (E370: Dec-17 carried stubs, no metrics), every distinct note
classified vs proposed register, coding manifest closed-world diff complete (expected
counts read from manifest-proposal.json), vanished rows inspected individually, apply_aa.py
runs cleanly in a scratch copy.
"""
from __future__ import annotations
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from datetime import datetime
HERE = Path(__file__).parent; ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT))

def parse(text):
    lines=[l.strip() for l in text.split("\n") if l.strip()]
    name=lines[0].rstrip("*").strip()
    cost=float(re.search(r"\$([\d,]+(?:\.\d+)?)",text).group(1).replace(",",""))
    idx=int(lines[lines.index("Artificial Analysis Intelligence Index")+1])
    return name, idx, cost

def chart_points(chart):
    pts=[]
    for h in chart["hovers"]:
        n,i,c=parse(h["tooltip"]); pts.append((n,i,c,h["cx"],h["cy"]))
    return pts

def dt(s): return datetime.fromisoformat(s.replace("Z","+00:00"))

def carried_page_ids(pages_doc):
    return {p["id"] for p in pages_doc["pages"] if p.get("carried")}

def ember_plotted_names(pts):
    return [p[0] for p in pts if "Ember 1.1" in p[0]]

def ember_roster_mismatches(pts, cohort, mapping, config_rows):
    """Chart-plotted Ember 1.1 names vs cohort / aa_mapping / configuration-map ids.

    The roster is whatever the chart plots cross-checked against the three
    roster files; no effort (max/high/xhigh) is assumed a priori.
    """
    problems=[]
    plotted=set(ember_plotted_names(pts))
    cohort_ember=[r for r in cohort if "Ember 1.1" in r["displayName"]]
    cohort_names={r["displayName"] for r in cohort_ember}
    if plotted != cohort_names:
        problems.append(f"chart Ember 1.1 plotted {sorted(plotted)} != cohort Ember 1.1 {sorted(cohort_names)}")
    mapping_ember=[m for m in mapping if "Ember 1.1" in m.get("displayName","")]
    mapping_by_name={m["displayName"]: m["id"] for m in mapping_ember}
    if set(mapping_by_name) != plotted:
        problems.append(f"chart Ember 1.1 plotted {sorted(plotted)} != aa_mapping Ember 1.1 {sorted(mapping_by_name)}")
    for r in cohort_ember:
        mid=mapping_by_name.get(r["displayName"])
        if mid != r["id"]:
            problems.append(f"Ember 1.1 id mismatch for {r['displayName']}: cohort {r['id']} != aa_mapping {mid}")
        if r["id"] not in config_rows:
            problems.append(f"Ember 1.1 id {r['id']} ({r['displayName']}) missing from configuration-map rows")
    for name in sorted(plotted - cohort_names):
        problems.append(f"chart plots Ember 1.1 {name} but no cohort row carries it")
    return problems

def page_tolerance_problems(cohort, pages_doc, carried):
    """(bad, exempt) for cohort vs page Index/cost tolerance; carried pages exempt (E370)."""
    pages={p["id"]:p["model"] for p in pages_doc["pages"]}
    bad=[]; exempt=[]
    for r in cohort:
        cid=r["id"]
        if cid in carried:
            exempt.append(cid); continue
        m=pages.get(cid)
        if not m: bad.append(cid); continue
        if abs(m["intelligenceIndex"]-r["intelligenceIndex"])>0.5: bad.append((cid,"index"))
        if abs((m["intelligenceIndexCost"]["total"]-r["totalCostUsd"])/r["totalCostUsd"]*100)>1.0: bad.append((cid,"cost"))
    return bad, exempt

def pages_outside_7_days(pages_doc, chart_at, carried):
    """(stale_ids, exempt_ids): per-page capture dates; carried pages exempt (E370)."""
    chart_t=dt(chart_at); stale=[]; exempt=[]
    for p in pages_doc["pages"]:
        if p.get("carried") or p["id"] in carried:
            exempt.append(p["id"]); continue
        observed=(p.get("capture") or {}).get("observedAt")
        if observed and abs((dt(observed)-chart_t).days)>7:
            stale.append(p["id"])
    return stale, exempt

def vanished_inspection_lines(rows):
    lines=[]
    for r in rows:
        lines.append(f"vanished row id={r.get('id')} label={r.get('label')!r} "
                     f"classification={r.get('classification')} "
                     f"configurationId={r.get('configurationId')} reason={r.get('reason')}")
    return lines

def vanished_problems(rows, exact_registrations):
    """Fail a vanished exact registration with no recorded reason, and any malformed exact row
    carrying no configurationId anywhere (v-w22-apply L2: neither on the row nor via
    exactRegistrations) -- an unbound exact row cannot be inspected, reason or not."""
    problems=[]
    for r in rows:
        config_id=r.get("configurationId") or exact_registrations.get(r.get("label"))
        is_exact = r.get("classification")=="exact" or config_id is not None
        if is_exact and not config_id:
            problems.append(f"vanished malformed exact row id={r.get('id')} label={r.get('label')!r} "
                            f"has no configurationId (row or exactRegistrations)")
        elif is_exact and config_id and not r.get("reason"):
            problems.append(f"vanished exact registration id={r.get('id')} label={r.get('label')!r} "
                            f"configurationId={config_id} has no recorded reason")
    return problems

def manifest_count_summary(proposal, chart):
    return {"newRows": len(proposal["newRows"]),
            "relabelledRows": len(proposal["relabelledRows"]),
            "vanishedRows": len(proposal["vanishedRows"]),
            "circles": chart["circleCount"]}

def proposal_count_problems(proposal, capture_configurations):
    """Cross-check proposal counts/labels against the capture they were derived from."""
    problems=[]
    by_id={c["id"]:c for c in capture_configurations}
    for r in proposal["newRows"]:
        if r["id"] not in by_id:
            problems.append(f"newRow {r['id']} not in coding-agents capture")
        elif by_id[r["id"]]["label"] != r["label"]:
            problems.append(f"newRow {r['id']} label {r['label']!r} != capture {by_id[r['id']]['label']!r}")
    for r in proposal["relabelledRows"]:
        if r["id"] not in by_id:
            problems.append(f"relabelledRow {r['id']} not in coding-agents capture")
        elif by_id[r["id"]]["label"] != r["newLabel"]:
            problems.append(f"relabelledRow {r['id']} newLabel {r['newLabel']!r} != capture {by_id[r['id']]['label']!r}")
    for r in proposal["vanishedRows"]:
        if r["id"] in by_id:
            problems.append(f"vanishedRow {r['id']} still in coding-agents capture")
    return problems

def unmapped_header_counts(text):
    plotted=re.search(r"Plotted circles: (\d+)", text)
    mapped=re.search(r"Cohort-mapped circles: (\d+)", text)
    unmapped=re.search(r"Explicitly unmapped \(dominated, not in cohort\): (\d+)", text)
    return {"plotted": int(plotted.group(1)) if plotted else None,
            "mapped": int(mapped.group(1)) if mapped else None,
            "unmapped": int(unmapped.group(1)) if unmapped else None}

def main() -> int:
    fails=[]
    def check(cond, msg):
        print(("PASS " if cond else "FAIL ")+msg)
        if not cond: fails.append(msg)
    chart=json.loads((HERE/"chart-capture.json").read_text())
    cohort=json.loads((HERE/"cohort.json").read_text())["configurations"]
    pages_doc=json.loads((HERE/"aa-pages.json").read_text())
    carried=carried_page_ids(pages_doc)
    by={r["id"]:r for r in cohort}
    # frontier from dotted path only
    verts=[tuple(map(float,p)) for p in re.findall(r"([\d.]+)[ ,]([\d.]+)", chart["paretoPaths"][0]["d"])]
    pts=chart_points(chart)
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
    # Ember 1.1: assert what the chart actually plots vs the roster files (no effort assumed)
    mapping=json.loads((HERE/"aa_mapping.json").read_text())
    config_rows=json.loads((HERE/"configuration-map-proposal.json").read_text())["rows"]
    ember_problems=ember_roster_mismatches(pts, cohort, mapping, config_rows)
    ember_plotted=sorted(ember_plotted_names(pts))
    check(not ember_problems, f"Ember 1.1 roster: chart plots {ember_plotted} == cohort/aa_mapping/configuration-map ids (problems={ember_problems})")
    for r in cohort:
        if "Ember 1.1" in r["displayName"]:
            check(r["displayName"] in set(frontier_names), f"{r['displayName']} ({r['id']}) on dotted-path frontier")
    retained={r["id"] for r in cohort if r["chartTier"]=="retained"}
    frontier_capture_retained={r["id"] for r in json.loads((HERE/"aa_frontier_capture.json").read_text())["retained"]}
    inventory_retained={r["id"] for r in json.loads((HERE/"aa_reconciliation_inventory.json").read_text())["retainedRows"]}
    check(retained==frontier_capture_retained==inventory_retained,
          f"O145 retained == aa_frontier_capture/inventory retained ({len(retained)} rows: {sorted(retained)})")
    # circles mapped/unmapped (counts read from chart + header, never literals)
    text=(HERE/"unmapped-circles.md").read_text()
    header=unmapped_header_counts(text)
    check("Explicitly unmapped" in text and header["plotted"]==chart["circleCount"]==len(pts)
          and header["mapped"]+header["unmapped"]==header["plotted"],
          f"unmapped-circles.md covers all {chart['circleCount']} circles (header={header})")
    # pages tolerance + 7 days; carried pages exempt (E370: Dec-17 carried stubs, no metrics)
    chart_t=dt(chart["capturedAt"]); page_t=dt(pages_doc["capturedAt"])
    check(abs((page_t-chart_t).days)<=7, "pages within 7 days of chart")
    bad, exempt=page_tolerance_problems(cohort, pages_doc, carried)
    check(not bad, f"every non-carried cohort page within Index 0.5 / cost 1% of chart (bad={bad})")
    for cid in exempt:
        print(f"EXEMPT carried page {cid}: E370 Dec-17 carried stub, no metrics (exempt from chart tolerance)")
    stale_pages, exempt_pages=pages_outside_7_days(pages_doc, chart["capturedAt"], carried)
    check(not stale_pages, f"every non-carried page capture within 7 days of chart (stale={stale_pages})")
    for cid in exempt_pages:
        print(f"EXEMPT carried page {cid}: E370 Dec-17 carried stub, no metrics (exempt from 7-day check)")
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
    summary=manifest_count_summary(mp, chart)
    count_problems=proposal_count_problems(mp, cap["configurations"])
    check(not count_problems, f"manifest diff complete ({summary['newRows']} new / {summary['relabelledRows']} relabelled / {summary['vanishedRows']} vanished, read from manifest-proposal.json; problems={count_problems})")
    # vanished rows: inspect each; fail only an exact cohort registration with no recorded reason
    vanished=mp["vanishedRows"]
    print(f"vanished manifest rows: {len(vanished)} (inspected individually; not asserted zero)")
    for line in vanished_inspection_lines(vanished):
        print("  "+line)
    exact_regs=mp.get("exactRegistrations") or {}
    vproblems=vanished_problems(vanished, exact_regs)
    unreasoned=[r for r in vanished if (r.get("configurationId") or exact_regs.get(r.get("label"))) and not r.get("reason")]
    check(not vproblems, f"no vanished row was an exact cohort registration without a recorded reason (unreasoned_exact={unreasoned}; problems={vproblems})")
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
