"""Add the O45 common-GPT assumption routes for GPT-6.2 Sol and GPT-6.2 Astra.

O45 (2026-10-23): every GPT model without its own SemiAnalysis figure takes, per ChatGPT plan,
the lower of the two SemiAnalysis figures as a labelled user assumption naming its donor route.
GPT-6.2 joined the cohort on 2026-11-26 but its routes were never written (an omission found on
2026-12-02). This script clones the GPT-6.1 Terra routes, which apply the same rule, per plan and
configuration. Idempotent.
"""
import copy, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
PATH = ROOT / "data" / "plan_cost_routes.json"
CONFIGS = {
    "GPT-6.2 Sol": ["gpt-6.2-sol-low", "gpt-6.2-sol-medium", "gpt-6.2-sol-high", "gpt-6.2-sol-xhigh", "gpt-6.2-sol"],
    "GPT-6.2 Astra": ["gpt-6.2-astra-medium", "gpt-6.2-astra-high", "gpt-6.2-astra-xhigh", "gpt-6.2-astra"],
}
PLANS = {"ChatGPT Plus": "plus", "ChatGPT Pro 100": "pro100", "ChatGPT Pro 200": "pro200", "ChatGPT Pro 500": "pro500"}

data = json.loads(PATH.read_text())
routes = data["routes"]
template = {x["plan"]: x for x in routes if x["id"].startswith("chatgpt-") and x["modelIds"] == ["gpt-6.1-terra"]}
assert set(template) == set(PLANS), template.keys()
have = {x["id"] for x in routes}
added = 0
for model, ids in CONFIGS.items():
    for cid in ids:
        for plan, slug in PLANS.items():
            rid = f"chatgpt-{slug}-{cid}-common-gpt-assumption"
            if rid in have:
                continue
            t = template[plan]
            r = copy.deepcopy(t)
            r["id"] = rid
            r["modelIds"] = [cid]
            r["checkedOn"] = "2026-12-02"
            r["notes"] = (
                f"Common GPT assumption for {cid}: the lower of the two SemiAnalysis model-conditional figures on {plan} "
                f"({t['sourceModel']}'s {t['valueMultiple']}x). The owner authorises the shared ChatGPT multiples for every GPT model; "
                "the lower-of selection applies only to GPT rows without their own figure (owner decision O45, 2026-10-23). "
                f"It does not measure {cid}. {model} joined the cohort with the 2026-11-26 re-capture and is offered on {plan} in Codex "
                "and ChatGPT Work since 2026-11-17; its routes were added on 2026-12-02, when the omission was found. "
                "Original figures and workload are retained in sourceEvidence.semianalysis."
            )
            routes.append(r)
            added += 1
PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
print("added", added)
