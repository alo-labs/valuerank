"""Propose data/v3_configuration_map.json rows for the 2026-12-17 cohort (Dec03 update_configuration_map pattern).

Writes configuration-map-proposal.json in this folder (E4/apply_aa.py merges it into data/).
Chart labels checked against cost_charts_capture.json; Coding Agent Index pin only where several exact records exist (vendor agent, O123).
    python3 research/2026-12-17-ember-1-1-admission/aa/build_configuration_map.py
"""
import copy, json, re, sys
from pathlib import Path
HERE = Path(__file__).parent; ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT))
from valuerank import value_v3 as v
VENDOR_AGENT = {"OpenAI": "Codex", "Anthropic": "Claude Code", "Google": "Antigravity CLI", "Meta": "Muse Code"}

def main() -> None:
    document = json.loads((ROOT / "data" / "v3_configuration_map.json").read_text())
    charts = {item["slug"]: {row["model"] for row in item["rows"]} for item in json.loads((HERE / "cost_charts_capture.json").read_text())["evaluations"]}
    agent_labels = [r["label"] for r in json.loads((HERE / "coding_agents_capture.json").read_text())["configurations"]]
    mapping = json.loads((HERE / "aa_mapping.json").read_text())
    rows = copy.deepcopy(document["rows"]); cleared = list(document["unheldLabels"]["cleared"])
    for item in mapping:
        row = rows.setdefault(item["id"], {"coding-agent-index": None, "frontiercode": None, "itbench-aa": None})
        for chart in ("frontiercode", "itbench-aa"):
            label = row.get(chart)
            candidates = ([label] if label else []) + ([re.sub(r" with fallback\)$", ")", label)] if label else []) + [item["displayName"]]
            # chart display names carry efforts even where mapping displayName is bare (single-config families)
            chart_name = item["displayName"]
            found = next((c for c in candidates if c in charts.get(chart, set())), None)
            if label and found != label:
                cleared.append({"id": item["id"], "chart": chart, "label": label, "reason": "2026-12-17: AA's chart no longer holds this label" + (f" (now {found!r})" if found else "")})
            row[chart] = found
        cfg = {"id": item["id"], "name": item["displayName"], "family": item["family"], "effort": item["aaVariant"]}
        exact = v.exact_agent_records(cfg, agent_labels)
        if len(exact) > 1:
            vendor = VENDOR_AGENT[next(d for pfx, d in (("GPT", "OpenAI"), ("Claude", "Anthropic"), ("Gemini", "Google"), ("Muse", "Meta"), ("Tencent", "OpenAI")) if item["displayName"].startswith(pfx))]
            pin = [l for l in exact if l.startswith(vendor + " - ")]
            if len(pin) != 1: raise ValueError(f"{item['id']}: no unique vendor-agent record among {exact}")
            row["coding-agent-index"] = pin[0]
        else:
            row["coding-agent-index"] = None
    out = {**document, "rows": rows, "unheldLabels": {**document["unheldLabels"], "cleared": cleared}, "observedAt": "2026-12-17"}
    (HERE / "configuration-map-proposal.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    # also record chart-name variants for bare-display families (mapping name vs chart tooltip name) for E4
    print(json.dumps({"rows": len(rows), "pins": {k: r["coding-agent-index"] for k, r in rows.items() if r["coding-agent-index"] and k in {m["id"] for m in mapping}},
                      "frontiercode_labels": {k: r["frontiercode"] for k, r in rows.items() if r["frontiercode"] and k in {m["id"] for m in mapping}},
                      "itbench_labels": {k: r["itbench-aa"] for k, r in rows.items() if r["itbench-aa"] and k in {m["id"] for m in mapping}},
                      "cleared_added": len(cleared) - len(document["unheldLabels"]["cleared"])}, indent=1))

if __name__ == "__main__":
    main()
