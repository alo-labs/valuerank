"""Add the O218-precedent report routes for the three O71 cells the 2026-12-03 re-capture admits (O223): GPT-6.2 Sol and
GPT-6.2 Astra on ChatGPT Plus and Gemini 4 Neon on Google AI Pro, each on its weekly concordant pair.

    PYTHONPATH=. python3 research/2026-12-03-recapture/add_report_routes.py

Each report's multiple is its weekly API-priced value midpoint x 52/12 / the plan fee; the route's multiple is their
geometric mean, which is the passing cell's pooled multiple. Under O87 an allowance is effort-invariant, so a route covers
every cohort configuration of its model. Two concordant reports replace only an assumption route (the O45 shared ChatGPT
multiple) or the absence of a route (Gemini 4 Neon, not ranked on the Plan basis under O224 at v3.6.0).
"""

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CELLS = [
    ("ChatGPT Plus", "OpenAI", "GPT-6.2 Sol", ("searchinformed-plus-sol62-wk", "aicodingdaily-plus-sol62-wk"),
     "chatgpt-plus-gpt-6.2-sol-user-reports", "ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent)",
     "Codex weekly bar, end-user reported", "ChatGPT Plus weekly Codex meter", None),
    ("ChatGPT Plus", "OpenAI", "GPT-6.2 Astra", ("searchinformed-plus-astra62-wk", "aicodingdaily-plus-astra62-wk"),
     "chatgpt-plus-gpt-6.2-astra-user-reports", "ChatGPT Plus $20 · GPT-6.2 Astra · two end-user reports (O223, O218 precedent)",
     "Codex weekly bar, end-user reported", "ChatGPT Plus weekly Codex meter", None),
    ("Google AI Pro", "Google", "Gemini 4 Neon", ("aicodingdaily-aipro-neon-wk", "kevin13-aipro-neon-wk"),
     "google-ai-pro-gemini-4-neon-user-reports", "Google AI Pro $19.99 · Gemini 4 Neon · two end-user reports (O223, O218 precedent)",
     "Antigravity weekly bar after the 2026-11-23 Google AI Pro split, end-user reported", "Google AI Pro weekly Antigravity meter",
     None),
]

# O223 review M2: each report's own measurement workload, from its quoted method (research/2026-12-02-plan-allowances/reports.json).
WORKLOAD = {
    "searchinformed-plus-sol62-wk": "SearchInformed's benchmark: 2 runs of a fixed 135-task set (Codex CLI, medium), meter read per run",
    "searchinformed-plus-astra62-wk": "SearchInformed's benchmark: 3 runs of a fixed 63-task set (Codex CLI, medium), meter read per run",
    "aicodingdaily-plus-sol62-wk": "AI Coding Daily's fixed 20-prompt coding run at Low, Medium and High effort, meters read before and after (a controlled benchmark site, not an individual user's workload)",
    "aicodingdaily-plus-astra62-wk": "AI Coding Daily's fixed 20-prompt coding run at Medium and High effort, meters read before and after (a controlled benchmark site, not an individual user's workload)",
    "aicodingdaily-aipro-neon-wk": "AI Coding Daily's fixed 20-prompt coding run at Medium, High and Xhigh effort, meters read before and after (a controlled benchmark site, not an individual user's workload)",
    "kevin13-aipro-neon-wk": "the observer's own Antigravity CLI tasks with the default agent (Neon High)",
}
# E102 compares the workload class (as the O218 route's "observer's own agentic coding workload (Claude Code)" does); the
# report's own task set is kept beside it as workloadDetail, which E102 does not read.
CONTROLLED = ("controlled fixed-task coding run on the plan's own meter (a benchmark site's task set, meters read before and "
              "after; not an individual user's workload)")
WORKLOAD_CLASS = {report_id: CONTROLLED for report_id in WORKLOAD}
WORKLOAD_CLASS["kevin13-aipro-neon-wk"] = "observer's own coding workload (Antigravity CLI, default agent)"
# O223 review M1: a report on a discounted variant of the plan says so; the multiple still divides by the list fee.
FEE_NOTE = {
    "kevin13-aipro-neon-wk": ("subscription fee only, no extra cash; the observer pays a discounted student fee for paid AI Pro, and the "
                              "multiple divides by the $19.99 list fee, on the assumption that the student plan carries the standard AI "
                              "Pro allowance (Google sells it as AI Pro; not confirmed by Google)"),
}


def main() -> None:
    reports = {item["id"]: item for item in json.loads((ROOT / "data/plan_reports.json").read_text())["reports"]}
    fees = json.loads((ROOT / "data/plan_reports.json").read_text())["listedPlans"]
    families = {}
    for item in json.loads((ROOT / "data/aa_mapping.json").read_text()):
        families.setdefault(item["family"], []).append(item["id"])
    path = ROOT / "data" / "plan_cost_routes.json"
    document = json.loads(path.read_text())
    added = []
    for plan, provider, family, report_ids, route_id, label, regime, schema, workload in CELLS:
        fee = fees[plan]
        independent = []
        for report_id in report_ids:
            report = reports[report_id]
            midpoint = (report["valueLower"] + report["valueUpper"]) / 2
            independent.append({
                "id": report_id, "observer": report["observer"], "multiple": round(midpoint * 52 / 12 / fee, 3),
                "weeklyValueLowerUsd": report["valueLower"], "weeklyValueUpperUsd": report["valueUpper"], "sourceUrl": report["url"],
                "reportDate": report["reportDate"], "measurementWindow": {"start": report["windowStart"], "end": report["windowEnd"]},
                "comparability": {
                    "feePeriod": "month (subscription fee), weekly meter", "grossCashAccounting": FEE_NOTE.get(report_id, "subscription fee only, no extra cash"),
                    "limitSchema": schema, "eligibleConsumption": f"{family} usage on the plan at API list prices",
                    "valuationBasis": "API list prices of the report date", "measurementWorkload": WORKLOAD_CLASS[report_id], "workloadDetail": WORKLOAD[report_id],
                },
                **({"planVariant": report["planVariant"]} if report.get("planVariant") else {}),
            })
        pooled = math.exp(sum(math.log(item["multiple"]) for item in independent) / len(independent))
        start = min(item["measurementWindow"]["start"] for item in independent)
        end = max(item["measurementWindow"]["end"] for item in independent)
        published = max(item["reportDate"] for item in independent)
        route = {
            "id": route_id, "provider": provider, "plan": plan, "planLabel": label, "planPriceUsd": fee,
            "apiEquivalentUsd": round(pooled * fee, 2), "valueMultiple": round(pooled, 2), "valueMultipleKind": "end_user_report",
            "evidenceClass": "end_user_report", "confidence": "provisional", "provisional": True, "numeratorKind": "end_user_api_priced_usage",
            "validFrom": published, "checkedOn": "2026-12-03", "sourcePublicationDate": published,
            "measurementWindow": {"start": start, "end": end}, "sourceModel": None, "sourceEvidenceId": "reports-2026-12-03",
            "sourcePolicyException": None, "sourceUrl": independent[0]["sourceUrl"],
            "sourceUrls": sorted({item["sourceUrl"] for item in independent}), "modelIds": sorted(families[family]),
            "allocationRegime": regime, "independentReports": independent,
            "notes": (f"O223 (2026-12-03): the passing O71 cell {family} x {plan} x week ({', '.join(item['observer'] for item in independent)}; "
                      "archived with SHA-256 under research/2026-12-02-plan-allowances/) as a report route under the O218 precedent. Each "
                      f"multiple is the report's weekly API-priced value midpoint x 52/12 / ${fee}; the pooled multiple is their geometric "
                      "mean. The pair was measured after the 2026-11-26 cutoff and queued, and is admitted at the 2026-12-03 re-capture. "
                      "An allowance is effort-invariant (O87), so the route covers every cohort configuration of the model."),
        }
        if len({item["comparability"]["measurementWorkload"] for item in independent}) > 1:
            # O223 review M2: E102 pools reports only when their comparability records agree, the workload class included.
            route["notes"] += (" E102: the reports' workload classes differ (a controlled fixed-task run and the observer's own work), "
                               "so they stay separate objects and the route pools nothing; the cell's O11 pass does not make the "
                               "route eligible, and the model stays not ranked on the Plan basis (O224) until a second report of one "
                               "class exists.")
        document["routes"] = [item for item in document["routes"] if item["id"] != route_id] + [route]
        added.append({"id": route_id, "multiple": route["valueMultiple"], "models": route["modelIds"]})
    path.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(added, indent=1))


if __name__ == "__main__":
    main()
