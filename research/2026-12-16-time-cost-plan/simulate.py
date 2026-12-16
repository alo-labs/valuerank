"""Illustrative impact of adding a time cost to ValueRank's cost (plan only; not the build).

Reads the published scores (data/scores.json), AA's Intelligence Index time per task from the
2026-12-03 AA model-page capture (data/aa/aa_v432_snapshot.json) and VulcanBench v4's mean
minutes per task (research/2026-12-08-adopt-vulcan-argo/vulcan/swe-v4-board.csv).

Simplifications (the build would differ): anchors are re-padded over each ranking's rows
(min/2, max*2) at every rate instead of the frozen, versioned anchors, and the quality score
is the published displayed value. Ranks at rate 0 therefore differ slightly from the live ones.
Run from the repository root: python3 research/2026-12-16-time-cost-plan/simulate.py
"""
import csv, json, math, statistics

BASKET_TASKS = 1116  # the six AA Index SDLC evaluations now in every workload (valuerank/basket.py)
RATES = [0, 10, 25, 50, 100]

scores = json.load(open("data/scores.json"))
pages = json.load(open("data/aa/aa_v432_snapshot.json"))["pages"]
aa = {p["id"].replace(".", "-"): p["model"].get("intelligenceIndexTimePerTask") for p in pages}
aa["claude-haiku-5-5-xhigh"] = aa["claude-haiku-5-5"]  # AA's unsuffixed page is the xhigh row
names = {p["id"].replace(".", "-"): p["model"]["shortName"] for p in pages}
names["claude-haiku-5-5-xhigh"] = names["claude-haiku-5-5"]

vb = {}
for r in csv.DictReader(open("research/2026-12-08-adopt-vulcan-argo/vulcan/swe-v4-board.csv")):
    eff = {"extra-high": "xhigh"}.get(r["effort"], r["effort"])
    vb[(r["model"], eff)] = float(r["mean_minutes"]) * 60


def vulcan_seconds(slug):
    name = names[slug]
    base, eff = name.split(" (")[0], name.split("(")[1].rstrip(")")
    for (m, e), s in vb.items():
        if base.endswith(m) and e == eff:
            return s
    return None


slugs = sorted({r["aaSlug"] for r in scores["v3"]["rows"]})
pairs = [(aa[s], vulcan_seconds(s)) for s in slugs if vulcan_seconds(s)]
ratio = statistics.median(v / a for a, v in pairs)  # VulcanBench seconds per AA-equivalent second
blend = {s: math.sqrt(aa[s] * (vulcan_seconds(s) / ratio)) if vulcan_seconds(s) else aa[s] for s in slugs}


def ranks(values):
    order = sorted(range(len(values)), key=lambda i: -values[i])
    out = [0] * len(values)
    for k, i in enumerate(order):
        out[i] = k + 1
    return out


def run(rows, basis, times, rate):
    costs = []
    for r in rows:
        money = (r["api"] if basis == "api" else r["planScore"])["costUsd"]
        costs.append(money + rate * times[r["aaSlug"]] * BASKET_TASKS / 3600)
    lo, hi = min(costs) / 2, max(costs) * 2
    s = [100 * (math.log(hi) - math.log(c)) / (math.log(hi) - math.log(lo)) for c in costs]
    v = [0.25 * a + 0.75 * r["quality"]["displayed"] for a, r in zip(s, rows)]
    return ranks(v), costs


print(f"VulcanBench-to-AA median time ratio: {ratio:.2f} (n={len(pairs)})")
tracks = {"ValueRank": scores["v3"], "Frontier Leaders": scores["v3Tracks"]["max"], "AI Coding Daily": scores["v3Tracks"]["aicd"]}
for label, t in tracks.items():
    for basis in ("api", "plan"):
        key = "api" if basis == "api" else "planScore"
        rows = [r for r in t["rows"] if (r.get(key) or {}).get("costUsd")]
        base, _ = run(rows, basis, aa, 0)
        print(f"\n### {label}, {basis.upper()} basis ({len(rows)} rows)\n")
        print("| Configuration | AA s/task | Blend s/task | Money $ | Time $ at $25/h | Rank $0 | AA $10 | AA $25 | AA $50 | AA $100 | Blend $25 |")
        print("|---|---|---|---|---|---|---|---|---|---|---|")
        res = {rate: run(rows, basis, aa, rate)[0] for rate in RATES}
        bl = run(rows, basis, blend, 25)[0]
        for i, r in enumerate(rows):
            money = r[key]["costUsd"]
            tc = 25 * aa[r["aaSlug"]] * BASKET_TASKS / 3600
            print(f"| {r['name']} | {aa[r['aaSlug']]:.0f} | {blend[r['aaSlug']]:.0f} | {money:,.0f} | {tc:,.0f} | {base[i]} | {res[10][i]} | {res[25][i]} | {res[50][i]} | {res[100][i]} | {bl[i]} |")
