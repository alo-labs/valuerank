import json, collections
d=json.load(open("data/scores.json"))
reh=json.load(open("research/2026-12-27-refresh/release/rehearsal-7.2a/rh72d-step5-figures.json"))
tracks={"common": d["v3"], "max": d["v3Tracks"]["max"], "aicd": d["v3Tracks"]["aicd"]}
frozen_files={"max":"data/v3_frozen.json","common":"data/v3_frozen_common.json","aicd":"data/v3_frozen_aicd.json"}
out={"pin": d.get("observedAt"), "observedAt": d.get("observedAt"), "version": d.get("version"), "publishDate": d.get("publishDate"), "releaseHold": d.get("releaseHold"), "rankings":{}}
for rk,t in tracks.items():
    fr=json.load(open(frozen_files[rk])); mw=fr["mainWorkload"]; wl=fr["workloads"][mw]
    # lifecycle: planRows flags containing possibly-superseded or expired
    life=[]
    for pr in t.get("planRows",[]):
        flags=pr.get("flags") or []
        if any(f in flags for f in ("possibly-superseded","expired")):
            life.append(pr["id"])
    pac=t.get("planAllowanceCells",[])
    by=collections.Counter(); passing=0; listed=0
    if isinstance(pac,list):
        for c in pac:
            by[c.get("status")]+=1
            if c.get("listed"): listed+=1
            # passing definition in rehearsal: 0 passing; passing presumably status not starting fails ?
            if isinstance(c.get("status"),str) and not c["status"].startswith("fails"):
                passing+=1
    # clip enriched mirroring rehearsal: need anchors low/high from frozen? rehearsal had anchorsLow/High
    clip=t.get("gates",{}).get("clip",{})
    clip_enr={}
    for basis in ("api","plan"):
        arr=[]
        for e in clip.get(basis,[]):
            vog=e.get("valuationOutsideGate",[])
            beyond=[x for x in vog if x.get("side")=="above"]
            # anchors
            anc=wl.get("anchors",{}).get(basis,{})
            arr.append({
                "workload": e.get("workload"), "basis": basis, "rowsCounted": e.get("rows"),
                "rowsBeyondAnchorsInGate": len(e.get("clipped",[])), "clipped": e.get("clipped",[]),
                "maxBeyondFactorInGate": max([x.get("beyondFactor",1.0) for x in e.get("clipped",[])] or [1.0]) if e.get("clipped") else 1.0,
                "allowance": e.get("allowance"), "beyondFactorLimit": e.get("beyondFactorLimit",[]),
                "hold": e.get("hold"), "remedy": e.get("remedy"),
                "outsideGateAssumedPlan": e.get("outsideGate"),
                "valuationOutsideGate": vog,
                "valuationOutsideBeyondCount": len(beyond),
                "valuationOutsideMaxBeyondFactor": max([x["beyondFactor"] for x in beyond], default=None),
                "anchorsLow": anc.get("low"), "anchorsHigh": anc.get("high"),
            })
            # fix maxBeyond if clipped entries are strings? keep simple; rehearsal also 1.0 when none
        clip_enr[basis]=arr
    manifest=[m for m in t.get("manifest",[]) if m.get("rule") in ("clip gate (E20)","valuation outside gate (E380)","valuation-basis gate (E170)")]
    # admission from t admission?
    adm=t.get("admission",{})
    # coding confirmed
    coded=[]
    six_all=[]
    sdlc=["aa-briefcase","gdp-pdf","automationbench-aa","terminalbench-4-1","frontiercode-2-0","terminal-bench-science"]
    for r in t.get("rows",[]):
        comp=(r.get("cost") or {}).get("componentsDetail") or {}
        cinfo=comp.get("coding-agent-index") or {}
        if cinfo.get("completeness")=="confirmed-complete":
            coded.append(r["id"])
        if all((comp.get(c) or {}).get("completeness")=="confirmed-complete" for c in sdlc):
            six_all.append(r["id"])
    out["rankings"][rk]={
        "anchorVersion": t.get("anchorVersion"), "mainWorkload": t.get("mainWorkload"),
        "ranked": len(t.get("rows",[])), "rankedIds": [r["id"] for r in t.get("rows",[])],
        "listedIndicative": len(t.get("listedIndicative",[])), "incompleteEvidence": len(t.get("incompleteEvidence",[])),
        "cohort": (t.get("rankingCoverage") or {}).get("cohort"),
        "rankingCoverage": t.get("rankingCoverage"), "labelGate": t.get("labelGate"),
        "gatesHold": (t.get("gates") or {}).get("hold"),
        "clipEnriched": clip_enr, "manifestRelevant": manifest, "admission": adm,
        "codingAgentIndexConfirmedComplete": len(coded), "codingAgentIndexConfirmedCompleteIds": coded,
        "sixSdlcAllConfirmedComplete": len(six_all),
        "lifecycleFlaggedPlanRows": life,
        "planAllowanceCells": {"total": len(pac) if isinstance(pac,list) else None, "passing": passing, "byStatus": dict(by), "listed": listed},
        "planResearchCoverage": t.get("planResearchCoverage"),
        "aaStateReconciliationReconciled": (t.get("aaStateReconciliation") or {}).get("reconciled"),
        "planMeasuredAnchorRefs": wl.get("anchors",{}).get("plan",{}).get("referenceIds"),
        "apiAnchorRefs": wl.get("anchors",{}).get("api",{}).get("referenceIds"),
        "admittedMainWorkloadComponents": wl.get("components"),
        # extra exact fields for brief
        "planRowsTotal": len(t.get("planRows",[])),
        "gatesClipApiRows": [e.get("rows") for e in clip.get("api",[])],
        "gatesClipPlanRows": [e.get("rows") for e in clip.get("plan",[])],
    }
json.dump(out, open("research/2026-12-27-refresh/release/real-7.2b/step4-figures.json","w"), indent=2)
# Compare vs rehearsal
print("=== DIFF vs rehearsal (excluding pin/observedAt) ===")
diffs=[]
def cmp(path, a, b):
    if a!=b:
        diffs.append((path,a,b))
for rk in reh["rankings"]:
    r=reh["rankings"][rk]; o=out["rankings"][rk]
    for k in r.keys():
        if k not in o:
            diffs.append((f"{rk}.{k} MISSING in real", r[k], None)); continue
        if r[k]!=o[k]:
            # special: clipEnriched outsideGate key naming, admission structure may differ
            diffs.append((f"{rk}.{k}", r[k], o[k]))
for p,a,b in diffs:
    print(f"\nDIFF {p}\n rehearsal={json.dumps(a)[:2000]}\n real     ={json.dumps(b)[:2000]}")
if not diffs:
    print("NO DIFFS in rehearsal-compared fields")
print(f"\ntotal diffs: {len(diffs)}")
# summary print
for rk,o in out["rankings"].items():
    print(rk, o["anchorVersion"], "ranked",o["ranked"],"listed",o["listedIndicative"],"cohort",o["cohort"],"labelGate",o["labelGate"],"hold",o["gatesHold"],"life",len(o["lifecycleFlaggedPlanRows"]),"pacPassing",o["planAllowanceCells"]["passing"],"planRefs",len(o["planMeasuredAnchorRefs"] or []))
