"""Add the O218-precedent report routes for the three O71 cells the 2026-12-03 re-capture admits (O223): GPT-6.2 Sol and
GPT-6.2 Astra on ChatGPT Plus and Gemini 4 Neon on Google AI Pro, each on its weekly concordant pair.

    PYTHONPATH=. python3 research/2026-12-03-recapture/add_report_routes.py

Each report's multiple is its weekly API-priced value midpoint x 52/12 / the plan fee; the route's multiple is the geometric
mean of the E102 comparability group with the highest concordant pooled multiple (plan_routes.pooled_reports). When the
cell's admitting reports form more than one group, that multiple differs from the cell's own pooled value, and the draft names
both (evidence.subsetPooledRoutes). Under O87 an allowance is effort-invariant, so a route covers every cohort configuration
of its model. Concordant reports replace only an assumption route (the O45 shared ChatGPT multiple) or the absence of a route
(Gemini 4 Neon had none at v3.6.0, so it was not ranked on the Plan basis under O224).
"""

import json
from valuerank.plan_routes import COMPARABILITY_FIELDS, pooled_reports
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
    ("Google AI Pro", "Google", "Gemini 4 Neon", ("aicodingdaily-aipro-neon-wk", "kevin13-aipro-neon-wk", "12hcl-aipro-neon-wk-1125"),
     "google-ai-pro-gemini-4-neon-user-reports", "Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent)",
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
    "kevin13-aipro-neon-wk": ("Kevin13's controlled A/B meter test: two fresh conversations with identical messages (read two ~120 KB files, "
                              "write a long review, one follow-up), default agent against custom agent, agy CLI 1.5.18, Neon High, "
                              "/usage read before and after each turn; repeated 2026-11-30"),
    "12hcl-aipro-neon-wk-1125": "12HCL's own day of work (Neon High, agy CLI through a custom agent before the 1.5.17 custom-agent rate)",
}
# E102 compares the workload class (as the O218 route's "observer's own agentic coding workload (Claude Code)" does); the
# report's own task set is kept beside it as workloadDetail, which E102 does not read.
CONTROLLED = ("controlled fixed-task coding run on the plan's own meter (a set task, by a benchmark site or an individual "
              "tester, with the meter read before and after; not the observer's ongoing work)")
WORKLOAD_CLASS = {report_id: CONTROLLED for report_id in WORKLOAD}
# Confirmation review N1: Kevin13's reading is a controlled identical-prompt test (forum 206231), the controlled class.
WORKLOAD_CLASS["12hcl-aipro-neon-wk-1125"] = "observer's own coding workload (Antigravity CLI)"
# A separate report posted in the thread of a pooled one is correlated with it on a strict reading.
SAME_THREAD = {"12hcl-aipro-neon-wk-1125": "12hcl-aipro-neon-wk-1125 is in the same forum thread as Kevin13's reading (correlated, "
                                           "not independent of it on a strict reading)."}
# O223 review M1: a report on a discounted variant of the plan says so; the multiple still divides by the list fee.
FEE_NOTE = {
    "student": ("subscription fee only, no extra cash; the observer pays a discounted student fee for paid AI Pro, and the "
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
                    "feePeriod": "month (subscription fee), weekly meter", "grossCashAccounting": "subscription fee only, no extra cash",
                    "limitSchema": schema, "eligibleConsumption": f"{family} usage on the plan at API list prices",
                    "valuationBasis": "API list prices of the report date", "measurementWorkload": WORKLOAD_CLASS[report_id], "workloadDetail": WORKLOAD[report_id],
                },
                # Confirmation review N3: the variant and fee note sit outside E102's compared fields.
                **({"planVariant": report["planVariant"], "feeNote": FEE_NOTE.get(report_id) or FEE_NOTE["student"]} if report.get("planVariant") else {}),
            })
        # E102/E33: the concordant comparability group with the highest pooled multiple (plan_routes.pooled_reports).
        best = pooled_reports(independent)
        if best is None:
            raise SystemExit(f"{route_id}: no comparability group of its reports pools (E102, E33); add no route")
        pooled = best["multiple"]
        # Confirmation review 2, finding 4: the route's window is its pooled group's.
        group = [item for item in independent if item["id"] in best["reportIds"]]
        start = min(item["measurementWindow"]["start"] for item in group)
        end = max(item["measurementWindow"]["end"] for item in group)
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
                      f"multiple is the report's weekly API-priced value midpoint x 52/12 / ${fee}; the route's multiple is the geometric mean "
                      f"of the comparable group {', '.join(best['reportIds'])} (E102, E33). The reports were published after the 2026-11-26 "
                      "cutoff and queued, and are admitted at the 2026-12-03 re-capture. "
                      "An allowance is effort-invariant (O87), so the route covers every cohort configuration of the model."),
        }
        if len({tuple(item["comparability"][field] for field in COMPARABILITY_FIELDS) for item in independent}) > 1:
            # O223 review M2: E102 pools reports only when their comparability records agree, the workload class included.
            separate = sorted(item["id"] for item in independent if item["id"] not in best["reportIds"])
            route["notes"] += (f" E102: {', '.join(separate)} has another comparability record (its measurement workload "
                               "differs), so it stays a separate object and does not enter the pooled multiple; the passing cell's own "
                               "multiple pools every admitting report and so differs (named in the draft, evidence.subsetPooledRoutes).")
            route["notes"] += "".join(f" {SAME_THREAD[item]}" for item in separate if item in SAME_THREAD)
        document["routes"] = [item for item in document["routes"] if item["id"] != route_id] + [route]
        added.append({"id": route_id, "multiple": route["valueMultiple"], "models": route["modelIds"]})
    path.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(added, indent=1))


if __name__ == "__main__":
    main()
