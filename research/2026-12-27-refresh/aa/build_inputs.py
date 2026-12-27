"""Build AA proposal inputs for the 2026-12-27 release from chart-capture.json + cohort.json + aa-pages.json.

Writes (research folder only; apply_aa.py writes data/):
  aa_frontier_capture.json (proposal; same shape as data/aa_frontier_capture.json),
  aa_reconciliation_inventory.json (proposal; same shape as data/aa_reconciliation_inventory.json),
  aa_mapping.json (proposal; full 38-row roster), aa_extract.json (proposal),
  coding_agents_manifest.json (proposal, O64) from coding_agents_capture.json,
  footnote-proposal.json + footnote_register.json (proposed register = current + new notes classified),
  manifest-proposal.json (O64 diff vs the pinned 303f73b8 manifest copy below),
  aa-leaves.json + missing-aa-leaves.md (step 6), configuration-map-proposal.json.
Pattern: research/2026-12-17-ember-1-1-admission/aa/build_inputs.py (adapted: HERE-local outputs, no data/ writes).
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path
HERE = Path(__file__).parent
ROOT = HERE.parent.parent.parent
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT))
GAP = 3
INDEX_VERSION = "5.1.1"
BENCHMARK = "Artificial Analysis Intelligence Index v5.1.1"
CLEAN_DATE = "2026-12-27"

# WBS 2.3 M1 (post-apply, f-w22-post; pinning completed by the M1-rung2 lane, v-f-w22-post M1; moved from the
# closed 2026-12-17 release folder to aa/pins/ by the Verifier-H fix): the previous-release inputs are pinned to
# the exact bytes of `git show 303f73b8:<path>` (the committed v3.13.0 data/ blobs and the 2026-12-17 cohort),
# extracted into aa/pins/ and sha256-asserted before any write. The closed release folder is never read or
# edited. apply_aa.py has overwritten the data/ copies with the new release, so reading data/ as "previous" would
# silently zero the O64 diff; pinning makes a rerun idempotent. Provenance note: the 2026-12-17 inventory at HEAD
# is the pre-fixup proposal (sha256 aefa7170a57f82d7dbc994882007cae8ad12dc4d18c4bbab2f06990d676f7896; its 3
# Gemini-4-Neon near rows named requiredFamilyModelId gemini-4-neon); the 303f73b8 data/ blob is the post-apply
# post-fixup file (e64b8750...bf6; gemini-4-neon-medium) and is what is pinned now. Only the 5 inventory header
# fields are read from the pin, and they are identical in both copies and in the current output, so the swap
# changes no output byte (asserted in tests).
PINS = HERE / "pins"
PREV_MANIFEST_PATH = PINS / "coding_agents_manifest.json"
PREV_MANIFEST_SHA256 = "b459d0d781fa4c22cc29b5e03c9b0f8e9cb17e1d163562a2018abd811cab5a36"
PREV_INVENTORY_PATH = PINS / "aa_reconciliation_inventory.json"
PREV_INVENTORY_SHA256 = "e64b87506cd39a1b9ea5cadfc55d0e71baec32bfa9d0b86f1d680cec88e95bf6"
PREV_REGISTER_PATH = PINS / "footnote_register.json"
PREV_REGISTER_SHA256 = "9d4f3f2f92ea8c86d2c7f68310d6f20e0bc29b2e9979d07950a98efc7c121eda"
PREV_COHORT_PATH = PINS / "previous_cohort.json"
PREV_COHORT_SHA256 = "5b52f23259ae9785394b9ccb0a61dd79df486410d499d966e7581f62b7446287"
PINNED_PREVIOUS_INPUTS = ((PREV_MANIFEST_PATH, PREV_MANIFEST_SHA256),
                          (PREV_INVENTORY_PATH, PREV_INVENTORY_SHA256),
                          (PREV_REGISTER_PATH, PREV_REGISTER_SHA256),
                          (PREV_COHORT_PATH, PREV_COHORT_SHA256))
GENERATED_MANIFEST_REASONS = {
    "several models in one row (E267)",
    "another effort or variant of a cohort model, not a cohort configuration",
    "model outside the cohort (O51)",
}

def manifest_other_reason(label: str, model: str, multi_model: bool, cohort_models, previous_reason=None) -> str:
    """WBS 2.3 M1: an `other` row's reason recomputed from the *current* cohort (multi-model row, or a
    cohort family's other effort/variant, or a model outside the cohort). A previous reason is kept only
    when it is not one of the generated reasons (a hand-written reason); generated reasons are stale-prone
    cohort facts and must never be reused across a cohort change."""
    if previous_reason and previous_reason not in GENERATED_MANIFEST_REASONS:
        return previous_reason
    if multi_model:
        return "several models in one row (E267)"
    if any(model in (f, f.removeprefix("Claude ")) or model.startswith(f) for f in cohort_models):
        return "another effort or variant of a cohort model, not a cohort configuration"
    return "model outside the cohort (O51)"

# WBS 1.2b (E368/E369/E367): the v5.1.1 leaf readers. FrontierCode 2.0 reads the new field
# `frontiercode20` first, then the old `frontierCode20` (values identical); the bare `frontiercode`
# field (FrontierCode 1.x) is never read. AutomationBench-AA v1.5 reads `automationbenchPartialScore`
# only; the old spelling never fills the leaf.
LEAF_FIELD_FALLBACKS = {"FrontierCode 2.0": ["frontiercode20", "frontierCode20"],
                      "AutomationBench-AA": ["automationbenchPartialScore"],
                      "Terminal-Bench 4.x (AA run, 4.1)": ["terminalBench41"],
                      "GDP.pdf": ["gdpPdfAllPass"],
                      "AA-Omniscience (accuracy)": ["omniscienceAccuracy"],
                      "AA-Omniscience (hallucination rate)": ["omniscienceHallucinationRate"],
                      "HLE-Diamond": ["hleDiamond"],
                      "Terminal-Bench-Science": ["terminalBenchScience"],
                      "FrontierPhysics": ["frontierphysics"]}


def leaf_field_value(model: dict, label: str):
    """One leaf's value on a page payload under the 1.2b rule for that label (new field, then the
    FrontierCode-only old-spelling fallback; never the bare `frontiercode`)."""
    for field in LEAF_FIELD_FALLBACKS.get(label, []):
        if model.get(field) is not None:
            return model[field]
    return None


def parse_tooltip(text: str) -> dict:
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    head = lines[0]; starred = head.endswith("*"); name = head.rstrip("*").strip()
    cost = float(re.search(r"\$([\d,]+(?:\.\d+)?)", text).group(1).replace(",", ""))
    index = int(lines[lines.index("Artificial Analysis Intelligence Index") + 1])
    footnote = next((l[2:].strip() for l in lines if l.startswith("* ")), None) if starred else None
    m = re.fullmatch(r"(.+?) \((.+)\)", name)
    family, variant = (m.group(1), m.group(2)) if m else (name, None)
    fallback = "with fallback" if variant and variant.endswith("with fallback") else None
    effort = variant.replace("with fallback", "").strip() if variant else None
    return {"model_name": name, "family": family, "effort": effort or None, "fallback": fallback,
            "intelligence_index_display": index, "total_cost_usd": cost, "footnote": footnote}


def main() -> None:
    # WBS 1.2b pre-flight guard, superseded by the WBS 2.3 M1 pin above: the previous manifest is now the
    # pinned 2026-12-17 copy, so a post-apply rerun is idempotent and the old guard (refuse when data/
    # already holds every capture id) no longer applies. Before any write, assert the pin intact instead.
    import hashlib as _hashlib
    for _pin_path, _pin_sha in PINNED_PREVIOUS_INPUTS:
        if _hashlib.sha256(_pin_path.read_bytes()).hexdigest() != _pin_sha:
            raise SystemExit(f"build_inputs.py: pinned previous input {_pin_path.name} ({_pin_path}) "
                             f"no longer has sha256 {_pin_sha}; refusing to rerun")
    capture = json.loads((HERE / "chart-capture.json").read_text())
    everyone = json.loads((HERE / "cohort.json").read_text())["configurations"]
    cohort = [i for i in everyone if i["chartTier"] != "retained"]
    retained = [i for i in everyone if i["chartTier"] == "retained"]
    by_url = {i["url"]: i for i in everyone}
    URLS = json.loads((HERE / "urls.json").read_text())
    pages_doc = json.loads((HERE / "aa-pages.json").read_text())
    pages = {p["id"]: p["model"] for p in pages_doc["pages"] if "model" in p}
    # WBS 2.1 (E370): no Dec-17 `model` payload enters `pages`. The five carried ids are exact stubs
    # written into aa-pages.json by write_carried_stubs.py before apply_aa.py runs; assert that here.
    CARRIED_IDS = ["gpt-6.2-astra-xhigh", "gpt-6.2-astra", "gpt-6.1-sol", "gpt-6.2-astra-medium", "gpt-6.2-astra-high"]
    assert all(item["id"] in pages for item in everyone), "every aa/cohort.json id (cohort and retained) must be in pages"
    raw_by_id = {p["id"]: p for p in pages_doc["pages"]}
    for cid in CARRIED_IDS:
        stub = raw_by_id.get(cid) or {}
        assert stub.get("carried") is True, f"{cid}: aa-pages.json entry is not a carried stub (run write_carried_stubs.py)"
        assert set(stub.get("model") or {}) == {"slug", "effort", "notes"} and set((stub.get("model") or {}).get("effort") or {}) == {"slug"}, f"{cid}: stub model shape"
        assert set(stub) == {"id", "url", "requestedName", "carried", "capture", "model"}, f"{cid}: stub page shape"
    path = capture["paretoPaths"][0]["d"]
    vertices = [tuple(map(float, p)) for p in re.findall(r"([\d.]+)[ ,]([\d.]+)", path)]
    points = []
    for h in capture["hovers"]:
        pt = {**parse_tooltip(h["tooltip"]), "circle_id": h["id"], "svg_x": h["cx"], "svg_y": h["cy"]}
        pt["url"] = URLS.get(pt["model_name"]); points.append(pt)
    frontier = []
    for x, y in vertices:
        m = [p for p in points if abs(p["svg_x"] - x) < 1e-6 and abs(p["svg_y"] - y) < 1e-6]
        if len(m) != 1: raise ValueError(f"Pareto vertex ({x},{y}) matches {len(m)} circles")
        frontier.append(m[0])
    fids = {id(p) for p in frontier}
    for point in points:
        reach = [i for i in frontier if i["total_cost_usd"] <= point["total_cost_usd"]]
        best = max(reach, key=lambda i: i["intelligence_index_display"]) if reach else None
        point["intelligence_gap"] = best["intelligence_index_display"] - point["intelligence_index_display"] if best else None
        point["nearest_frontier"] = best
        point["cost_ratio"] = round(point["total_cost_usd"] / min(i["total_cost_usd"] for i in frontier if i["intelligence_index_display"] >= point["intelligence_index_display"]), 4) if any(i["intelligence_index_display"] >= point["intelligence_index_display"] for i in frontier) else None
        point["tier"] = "frontier" if id(point) in fids else ("near" if point["intelligence_gap"] is not None and point["intelligence_gap"] <= GAP else "dominated")
    near = sorted((p for p in points if p["tier"] == "near"), key=lambda p: p["total_cost_usd"])
    cohort_points = frontier + near
    missing = [p["model_name"] for p in cohort_points if p["url"] not in by_url]
    if missing or len(cohort_points) != len(cohort):
        raise ValueError(f"cohort.json does not match frontier+near: {missing} ({len(cohort_points)} vs {len(cohort)})")

    def required(point):
        fam = [i for i in frontier if i["family"] == point["family"]] or [i for i in near if i["family"] == point["family"]]
        top = max(fam, key=lambda i: (i["intelligence_index_display"], i["total_cost_usd"]))
        return by_url[top["url"]]["id"]

    def strip(p): return {k: v for k, v in p.items() if k != "nearest_frontier"}
    ordered = [{"order": i, **strip(p)} for i, p in enumerate(sorted(points, key=lambda p: -p["intelligence_index_display"]))]
    previous = json.loads((HERE / "previous-frontier-capture.json").read_text())
    before = [i["model_name"] for i in previous["frontier"]]; now = [i["model_name"] for i in frontier]
    comparison = {"previous_inventory": f"data/aa_frontier_capture.json captured {previous['captured_at']} (Intelligence Index v{previous['index_version']})",
                  "previous_capture_date": previous["captured_at"][:10], "previous_vertex_count": len(before), "current_vertex_count": len(now),
                  "frontier_membership_changed": before != now, "added": [n for n in now if n not in before], "removed": [n for n in before if n not in now],
                  "basis": "The previous capture is Intelligence Index v5.0.2 and this one v5.1.1 (FrontierPhysics replaced CritPt v2 in the Index); vertices are compared by name (previous release's capture is previous-frontier-capture.json = data/aa_frontier_capture.json at 2026-12-17)."}
    capture_doc = {
        "captured_at": capture["capturedAt"], "local_capture_date": capture["capturedAt"][:10], "local_timezone": "UTC",
        "source_url": capture["sourceUrl"], "source_owner": "Artificial Analysis", "index_version": INDEX_VERSION, "chart_title": capture["chartTitle"],
        "x_axis": "Cost to Run Intelligence Index (USD, Log Scale)", "y_axis": "Artificial Analysis Intelligence Index",
        "cost_unit": "USD to run all Intelligence Index evaluations",
        "universe": {"catalog_models": int(capture["selectorAfter"].split(" of ")[1].split()[0]), "selected_models": int(capture["selectorAfter"].split(" of ")[0]),
                     "plotted_models_with_both_coordinates": len(points), "rendered_pareto_vertices": len(frontier), "near_frontier_points": len(near),
                     "model_families": len({p["family"] for p in cohort_points}),
                     "selection_evidence": f"The chart's model selector displayed '{capture['selectorAfter']}' after Select all (it showed '{capture['selectorBefore']}' before). The chart SVG held {len(points)} circles and one dotted Pareto path (stroke-dasharray '{capture['paretoPaths'][0]['dash']}') with {len(frontier)} M/L coordinate pairs, each matching a circle centre exactly."},
        "method": "research/2026-12-27-refresh/aa/chart-capture.json: built-in browser (Claude app), page JavaScript replicating research/2026-12-03-recapture/capture_chart.mjs. Select all; every circle centre and the dotted Pareto path read from the chart SVG; each circle hovered at its centre and its public tooltip recorded verbatim. No embedded payload, API, export or paid data used for chart values; owner URLs from AA model pages (family pages' embedded variant lists) plus verified overrides in build_cohort.py.",
        "precision": {"intelligence_index": "Rounded integer displayed by public tooltip; raw precision is not recovered from SVG coordinates.", "total_cost_usd": "Two decimal places displayed by public tooltip."},
        "duplicate_resolution": f"None needed: every circle-centre hover returned a distinct tooltip ({len(points)} distinct for {len(points)} circles).",
        "comparison_to_previous_capture": comparison,
        "family_groups": [{"family": fam, "efforts": [p["effort"] or "none" for p in frontier if p["family"] == fam],
                           "frontier_configurations": sum(1 for p in frontier if p["family"] == fam),
                           **({"fallback": "with fallback"} if any(p["fallback"] for p in frontier if p["family"] == fam) else {})}
                          for fam in dict.fromkeys(p["family"] for p in frontier)],
        "near_frontier_policy": {"rule": "intelligence_gap_at_cost", "max_intelligence_gap": GAP,
                                 "basis": "Public rounded integer Intelligence Index and two-decimal USD total cost from the chart tooltips. The frontier's intelligence at a point's cost is the highest intelligence among rendered-frontier points whose cost is at or below that cost; a point cheaper than every frontier point has no gap.", "cost_ratio": "reported only"},
        "frontier": [{"order": i + 1, **strip(p)} for i, p in enumerate(frontier)],
        "near_frontier": [{"order": i + 1, **strip(p), "nearest_frontier_model_name": p["nearest_frontier"]["model_name"], "nearest_frontier_url": p["nearest_frontier"]["url"]} for i, p in enumerate(near)],
        "points": ordered, "rendered_pareto_svg_path": path}
    prev_inv = json.loads(PREV_INVENTORY_PATH.read_text())  # pinned header fields (see PINS above)

    def variant(point):
        # Page effort (capture_aa model.effort.slug) where the chart name is bare but the page names an effort
        # (Tencent Hy4 Flash: chart bare, page effort 'high'). Inventory uses the chart effort otherwise.
        # E4 BLOCKERS (see README): (1) persistent - aa_reconciliation.combined_variant rejects 'persistent';
        # (2) Tencent - 'reasoning' below matches the capture but build_scores frontier check then requires
        # aaVariant None while the page effort (hence aaVariant) is 'high'. Both need valuerank/ fixes by E4.
        if point["effort"]: return point["effort"] + (" with fallback" if point["fallback"] else "")
        return "reasoning" if not point["fallback"] else "with fallback"

    def inv_row(point, near_row):
        row = {"aaId": point["url"].rsplit("/", 1)[1], "name": point["model_name"], "evaluatedVariant": variant(point),
               "intelligenceIndex": point["intelligence_index_display"], "totalCostUsd": point["total_cost_usd"]}
        if near_row:
            row.update({"intelligenceGap": point["intelligence_gap"], "costRatio": point["cost_ratio"], "nearestFrontierAaId": point["nearest_frontier"]["url"].rsplit("/", 1)[1]})
        return {**row, "directlyObservedFrontier": not near_row, "sourceUrl": point["url"], "family": point["family"],
                "requiredFamilyModelId": required(point), "sourceFootnote": point["footnote"]}

    inventory = {**{k: prev_inv[k] for k in ("mode", "intelligenceIndexPrecision", "nearFrontierPolicy", "requiredFamilyPolicy", "nearFrontierFamilyPolicy")},
                 "observedAt": capture["capturedAt"], "benchmarkVersion": BENCHMARK, "sourceUrl": capture["sourceUrl"],
                 "scope": f"Complete displayed intelligence versus total evaluation cost Pareto line with all {capture_doc['universe']['catalog_models']} catalog models selected; {len(points)} eligible plotted points, every one read from its public tooltip. This is not ValueRank's composite-quality frontier.",
                 "sourceUniverse": {"selectedModelN": capture_doc["universe"]["selected_models"], "plottedPointN": len(points), "observedFrontierPointN": len(frontier), "nearFrontierPointN": len(near)},
                 "completeness": {"status": "complete", "note": f"All {capture_doc['universe']['catalog_models']} catalog models selected; all {len(points)} plotted points and all {len(frontier)} Pareto path vertices captured from public tooltips (rounded integer Intelligence Index, two-decimal USD total cost) in the built-in browser on {capture['capturedAt'][:10]}. Every hover returned a distinct tooltip, so no overlapped-circle resolution was needed. No hidden state or paid export used."},
                 "rosterDecisions": [], "rows": [inv_row(p, False) for p in frontier], "nearFrontierRows": [inv_row(p, True) for p in near],
                 "captureArtifact": "data/aa_frontier_capture.json"}
    plotted_by_url = {p["url"]: p for p in points}
    for item in retained:
        pt = plotted_by_url.get(item["url"])
        if pt is not None and pt["tier"] in ("frontier", "near"):
            raise ValueError(f"{item['id']} retained under O145 but is {pt['tier']} on chart")
    retained_rows = [{"id": item["id"], "sourceUrl": item["url"], "displayName": item["displayName"], "rule": "O145",
                      "reason": "in the 2026-12-17 release's cohort; left AA's rendered frontier and near gap at the 2026-12-27 re-capture; kept one more release, flagged 'left cohort'",
                      "chartPoint": strip(plotted_by_url[item["url"]]) if item["url"] in plotted_by_url else None} for item in retained]
    capture_doc["retained"] = retained_rows
    inventory["retainedRows"] = [{**{k: r[k] for k in ("id", "sourceUrl", "displayName", "rule", "reason")}, "sourceFootnote": (r["chartPoint"] or {}).get("footnote")} for r in retained_rows]
    (HERE / "aa_frontier_capture.json").write_text(json.dumps(capture_doc, indent=2, ensure_ascii=False) + "\n")
    (HERE / "aa_reconciliation_inventory.json").write_text(json.dumps(inventory, indent=2, ensure_ascii=False) + "\n")

    extract = [{"id": i["id"], "displayName": i["displayName"], "url": i["url"], "variant": i["url"].rsplit("/", 1)[1],
                "note": (f"AA Intelligence Index v5 cohort (O51, O132): {i['chartTier']} point on the 2026-12-27 chart." if i["chartTier"] != "retained" else
                         "Retained one release under owner decision O145: in the 2026-12-17 cohort, left the frontier and near gap at the 2026-12-27 re-capture.")} for i in everyone]
    (HERE / "aa_extract.json").write_text(json.dumps(extract, indent=2, ensure_ascii=False) + "\n")

    def family_effort(item):
        pt = plotted_by_url.get(item["url"])
        if pt is not None: return pt["family"], pt["effort"]
        m = re.fullmatch(r"(.+?) \((.+)\)", item["displayName"])
        return (m.group(1), m.group(2)) if m else (item["displayName"], None)

    point_by_url = {p["url"]: p for p in cohort_points}
    mapping, retained_families = [], [family_effort(i)[0] for i in retained]
    for item in cohort:
        point = point_by_url[item["url"]]
        siblings = sum(1 for o in cohort_points if o["family"] == point["family"]) + retained_families.count(point["family"])
        name = point["family"] if siblings == 1 or not point["effort"] else f"{point['family']} ({point['effort']})"
        # aaVariant = page effort slug (build_aa_metrics checks it): Tencent chart-bare -> page 'high'; persistent -> 'persistent'.
        page_effort = (pages[item["id"]].get("effort") or {}).get("slug") if item["id"] in pages else point["effort"]
        mapping.append({"id": item["id"], "displayName": name, "urls": [item["url"]], "aaSlug": item["url"].rsplit("/", 1)[1],
                        "aaVariant": page_effort, "family": point["family"]})
    for item in retained:
        fam, eff = family_effort(item)
        siblings = sum(1 for o in cohort_points if o["family"] == fam) + sum(1 for o in retained if o is not item and family_effort(o)[0] == fam)
        name = f"{fam} ({eff})" if eff and siblings else fam
        page_effort = (pages[item["id"]].get("effort") or {}).get("slug") if item["id"] in pages else eff
        mapping.append({"id": item["id"], "displayName": name, "urls": [item["url"]], "aaSlug": item["url"].rsplit("/", 1)[1],
                        "aaVariant": page_effort, "family": fam, "retained": "O145"})
    (HERE / "aa_mapping.json").write_text(json.dumps(mapping, indent=2, ensure_ascii=False) + "\n")

    # ---- Coding Agent Index manifest proposal (O64) ----
    from valuerank import value_v3 as v
    cap = json.loads((HERE / "coding_agents_capture.json").read_text())
    prev_mani = json.loads(PREV_MANIFEST_PATH.read_text())  # pinned manifest (sha256 asserted above)
    labels = [r["label"] for r in cap["configurations"]]
    exact = {}
    for item in mapping:
        cfg = {"id": item["id"], "name": item["displayName"], "family": item["family"], "effort": item["aaVariant"]}
        for lab in v.exact_agent_records(cfg, labels):
            if lab in exact: raise ValueError(f"{lab} reads as two configurations")
            exact[lab] = item["id"]
    cohort_models = {i["family"] for i in mapping}
    rows = {}
    for row in cap["configurations"]:
        if row["label"] in exact:
            rows[row["id"]] = {"label": row["label"], "classification": "exact", "configurationId": exact[row["label"]]}; continue
        parsed = v.parse_agent_label(row["label"]); model = (parsed or {}).get("model") or ""
        prev = prev_mani["rows"].get(row["id"]) or {}
        # WBS 2.3 M1: recompute from the current cohort for every non-exact row; a previous reason is kept
        # only when hand-written (not one of the generated reasons). A previous *exact* registration that is
        # now `other` carries no reason, so it recomputes too (previous_reason=None when prev was exact).
        reason = manifest_other_reason(row["label"], model, parsed is None, cohort_models,
                                       None if prev.get("classification") == "exact" else prev.get("reason"))
        rows[row["id"]] = {"label": row["label"], "classification": "other", "reason": reason}
    manifest_doc = {**prev_mani, "reviewedOn": cap["capturedAt"][:10], "rows": dict(sorted(rows.items(), key=lambda kv: kv[1]["label"]))}
    (HERE / "coding_agents_manifest.json").write_text(json.dumps(manifest_doc, indent=2, ensure_ascii=False) + "\n")
    new_ids = [r for r in cap["configurations"] if r["id"] not in prev_mani["rows"]]
    vanished = [i for i in prev_mani["rows"] if i not in {r["id"] for r in cap["configurations"]}]
    relabelled = [{"id": r["id"], "oldLabel": prev_mani["rows"][r["id"]]["label"], "newLabel": r["label"]} for r in cap["configurations"] if r["id"] in prev_mani["rows"] and prev_mani["rows"][r["id"]]["label"] != r["label"]]
    (HERE / "manifest-proposal.json").write_text(json.dumps({
        "basis": "pinned previous manifest research/2026-12-17-ember-1-1-admission/aa/coding_agents_manifest.json (sha256 b459d0d781fa4c22cc29b5e03c9b0f8e9cb17e1d163562a2018abd811cab5a36 = 303f73b8:data/aa/coding_agents_manifest.json) compared with coding_agents_capture.json (2026-12-27)",
        "newRows": [{"id": r["id"], "label": r["label"], "proposedClassification": manifest_doc["rows"][r["id"]]["classification"],
                     **({"configurationId": manifest_doc["rows"][r["id"]].get("configurationId")} if manifest_doc["rows"][r["id"]]["classification"] == "exact" else {"reason": manifest_doc["rows"][r["id"]].get("reason")})} for r in new_ids],
        "relabelledRows": relabelled, "vanishedRows": [{"id": i, **prev_mani["rows"][i]} for i in vanished],
        "exactRegistrations": {lab: cid for lab, cid in sorted(exact.items())}}, indent=2, ensure_ascii=False) + "\n")

    # ---- Footnotes / notes classification (O100, O103, O106, O108, O109) ----
    register = json.loads(PREV_REGISTER_PATH.read_text())  # pinned register (see PINS above)
    surface_notes = {}  # text -> list of surfaces
    def add(text, surface):
        if text: surface_notes.setdefault(text, []).append(surface)
    for p in points: add(p["footnote"], f"chart:{p['model_name']}")
    for n in capture.get("footnotes", []): add(n, "chart-footnote")
    # chart payload printed note recorded in footnotesNote: "* The model or provider declined..."
    mnote = re.search(r'"\* ([^"]+)"', capture.get("footnotesNote", ""))
    if "declined some tasks" in capture.get("footnotesNote", ""):
        add("The model or provider declined some tasks on safety grounds", "chart-payload-note")
    for tf in capture.get("tooltipFootnotes", []): add(tf["text"].removeprefix("* ").strip(), f"tooltip:{tf['model']}")
    cost = json.loads((HERE / "cost_charts_capture.json").read_text())
    add((cost.get("declinedTasksMarker") or {}).get("meaning"), "cost-chart-legend")
    for ev in cost.get("evaluations", []):
        for n in ev.get("notes", []): add(n, f"cost-chart:{ev['slug']}")
        for r in ev.get("rows", []):
            for n in r.get("notes", []): add(n, f"cost-chart-row:{ev['slug']}:{r['model']}")
    for pid, model in pages.items():
        for n in model.get("notes") or []: add(n, f"page:{pid}")
    for n in cap.get("notes", []): add(n, "coding-agents-page")
    for r in cap["configurations"]:
        for n in r.get("notes", []): add(n, f"coding-agents-row:{r['label']}")
    known = {e["text"]: e for e in register["notes"]}
    new_notes = []
    for text, surfaces in sorted(surface_notes.items()):
        if text in known: continue
        if text.startswith("Persistent reasoning gives the model a deadline"):
            new_notes.append({"text": text, "kind": "not a pricing omission", "factor": None,
                              "reason": "AA explains GPT-6.3 Astra's persistent-reasoning deadline (set to each evaluation's time limit, far below the 24-hour maximum); it names no pricing term omitted from any cost figure.",
                              "surfaces": sorted(set(surfaces))})
        else:
            new_notes.append({"text": text, "kind": "not a pricing omission", "factor": None,
                              "reason": "PROPOSED (unreviewed): names no pricing term; E4/editor must confirm classification before applying the register.",
                              "surfaces": sorted(set(surfaces))})
    (HERE / "footnote-proposal.json").write_text(json.dumps({
        "basis": "Every distinct note text across chart footnotes/tooltips, cost-chart legend+rows, model pages (aa-pages.json) and Coding Agent Index (coding_agents_capture.json), classified by exact text against the pinned 303f73b8 footnote register research/2026-12-17-ember-1-1-admission/aa/footnote_register.json (sha256 9d4f3f2f92ea8c86d2c7f68310d6f20e0bc29b2e9979d07950a98efc7c121eda = 303f73b8:data/aa/aa_footnote_register.json).",
        "alreadyRegistered": sorted(surface_notes.keys() & known.keys()),
        "newNotes": new_notes,
        "allSurfaces": {t: sorted(set(s)) for t, s in sorted(surface_notes.items())}}, indent=2, ensure_ascii=False) + "\n")
    # WBS 1.2b: the register header date is the aa-pages.json capture date, not the CLEAN_DATE literal
    # (CLEAN_DATE changes only if the footnote register is reviewed again).
    new_register = {**register, "reviewedOn": pages_doc["capturedAt"][:10], "notes": [*register["notes"], *[{k: e[k] for k in ("text", "kind", "factor", "reason")} for e in new_notes]]}
    (HERE / "footnote_register.json").write_text(json.dumps(new_register, indent=2, ensure_ascii=False) + "\n")

    # ---- AA leaves + basket components (step 6) ----
    from valuerank import basket
    # WBS 1.2b: v5.1.1 field names (E368/E369); the dead CritPt v2 entry is dropped (E367 keeps
    # `critptAgenticHard` raw and unscored, FrontierPhysics is already listed). FrontierCode 2.0's
    # old-spelling fallback is read through leaf_field_value, never the bare `frontiercode`.
    leaves_cfg = [("FrontierCode 2.0", "frontiercode20"), ("Terminal-Bench 4.x (AA run, 4.1)", "terminalBench41"),
                  ("GDP.pdf", "gdpPdfAllPass"), ("AutomationBench-AA", "automationbenchPartialScore"),
                  ("AA-Omniscience (accuracy)", "omniscienceAccuracy"), ("AA-Omniscience (hallucination rate)", "omniscienceHallucinationRate"),
                  ("HLE-Diamond", "hleDiamond"), ("Terminal-Bench-Science", "terminalBenchScience"), ("FrontierPhysics", "frontierphysics")]
    leaves_cfg = [(label, LEAF_FIELD_FALLBACKS.get(label, [field])) for label, field in leaves_cfg]
    # every v5.1.1 leaf label reads through leaf_field_value (single-field labels included)
    agent_by_label = {r["label"]: r for r in cap["configurations"]}
    chart_rows = {}
    for ev in cost.get("evaluations", []):
        chart_rows[ev["slug"]] = {r["model"]: r for r in ev.get("rows", [])}
    # configuration-map labels: use mapping displayName; check chart presence (Dec03 pattern)
    leaves_doc, missing_lines = {}, ["# Missing AA leaves and basket components per new configuration (2026-12-27)", "",
                                     f"New configurations = entered the cohort at this capture (not in the 2026-12-17 cohort). Page values are AA's published fractions/scores on aa-pages.json (captured {pages_doc['capturedAt'][:10]}).", ""]
    new_ids = [r["id"] for r in everyone if r["id"] not in {c["id"] for c in json.loads(PREV_COHORT_PATH.read_text())["configurations"]}]
    for cid in new_ids:
        model = pages[cid]; item = next(r for r in everyone if r["id"] == cid)
        leaf_vals = {label: leaf_field_value(model, label) for label, _fields in leaves_cfg}
        omni = None
        if model.get("omniscienceAccuracy") is not None and model.get("omniscienceHallucinationRate") is not None:
            omni = model["omniscienceAccuracy"] - model["omniscienceHallucinationRate"]
        leaf_vals["AA-Omniscience (index = accuracy - hallucination rate)"] = omni
        comps, recon = basket.index_components(model.get("intelligenceIndexEvaluations") or [], (model.get("intelligenceIndexCost") or {}).get("total"))
        cfg = {"id": cid, "name": next(m["displayName"] for m in mapping if m["id"] == cid),
               "family": next(m["family"] for m in mapping if m["id"] == cid), "effort": next(m["aaVariant"] for m in mapping if m["id"] == cid)}
        exact_labels = v.exact_agent_records(cfg, labels)
        agent_rec = agent_by_label.get(exact_labels[0]) if exact_labels else None
        ca_comp = basket.coding_agent_component(agent_rec) if agent_rec else None
        itb_label = cfg["name"] if cfg["name"] in chart_rows.get("itbench-aa", {}) else None
        itb = basket.chart_component(chart_rows.get("itbench-aa", {}).get(itb_label), source="AA ITBench-AA total cost chart (labels rounded to USD 1)") if itb_label else None
        leaves_doc[cid] = {"displayName": item["displayName"], "chartTier": item["chartTier"],
                           "aaSlug": model.get("slug"), "pageEffort": (model.get("effort") or {}).get("slug"),
                           "intelligenceIndex": model.get("intelligenceIndex"), "intelligenceIndexCostTotal": (model.get("intelligenceIndexCost") or {}).get("total"),
                           "leaves": leaf_vals, "basketIndexComponentsUsd": {k: c["costUsd"] for k, c in comps.items()},
                           "basketReconciliation": recon, "codingAgentExactLabels": exact_labels,
                           "codingAgentComponentUsd": ca_comp["costUsd"] if ca_comp else None, "itbenchAaChartLabel": itb_label,
                           "itbenchAaComponentUsd": itb["costUsd"] if itb else None, "pageNotes": model.get("notes") or []}
        miss = [lab for lab, val in leaf_vals.items() if val is None]
        bmiss = [s for s in basket.INDEX_SDLC_TASKS if s not in comps]
        if ca_comp is None: bmiss.append("coding-agent-index")
        if itb is None: bmiss.append("itbench-aa")
        leaves_doc[cid]["missingLeaves"] = miss; leaves_doc[cid]["missingBasketComponents"] = bmiss
        leaves_doc[cid]["indexReconciled"] = recon["reconciled"]
        lines = [f"## {cid} — {item['displayName']} ({item['chartTier']})", ""]
        lines.append("Leaves: " + ("none missing" if not miss else "MISSING " + ", ".join(miss)) + ".")
        lines.append(f"Basket (Index SDLC): {'none missing' if not [s for s in basket.INDEX_SDLC_TASKS if s not in comps] else 'MISSING ' + ', '.join(s for s in basket.INDEX_SDLC_TASKS if s not in comps)}; "
                     f"Coding Agent Index: {'present (' + str(exact_labels) + ')' if ca_comp else 'MISSING'}; ITBench-AA chart: {'present (' + str(itb_label) + ')' if itb else 'MISSING (no chart row under display name)'}; "
                     f"Index reconciliation reconciled={recon['reconciled']} relativeError={recon['relativeError']}.")
        if not miss and not bmiss: lines.append("No missing AA leaf or basket component.")
        missing_lines += lines + [""]
    (HERE / "aa-leaves.json").write_text(json.dumps(leaves_doc, indent=2, ensure_ascii=False) + "\n")
    (HERE / "missing-aa-leaves.md").write_text("\n".join(missing_lines) + "\n")
    print(json.dumps({"frontier": len(frontier), "near": len(near), "retained": len(retained), "mapping": len(mapping),
                      "newNotes": len(new_notes), "manifestNew": len(new_ids), "manifestRelabelled": len(relabelled),
                      "manifestVanished": len(vanished), "exactAgents": len(exact)}, indent=1))


if __name__ == "__main__":
    main()
