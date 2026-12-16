"""Illustrative impact of a time cost on ValueRank's cost (plan evidence only; not the build).

Inputs: data/scores.json (published rows), data/aa/aa_v432_snapshot.json (AA model pages, 2026-12-03) and
research/2026-12-08-adopt-vulcan-argo/vulcan/swe-v4-board.csv (VulcanBench v4 mean_minutes).

Time sources per configuration (seconds per task):
- aa:     AA `intelligenceIndexTimePerTask`. It equals Index-weighted output tokens per task / headline output speed
          (checked to machine precision), i.e. derived generation time, not a timed run.
- vulcan: VulcanBench `mean_minutes` x 60, measured wall clock in the vendor harness (23 tasks), rescaled to the AA scale
          by the cohort median ratio (a constant that the build would freeze with the anchors).
- blend:  geometric mean of the two.
Basket hours = seconds per task x effective task count / 3600, where effective task count = basket API cost / AA Index
cost per task (time and cost share AA's Index weighting).

Approaches:
- additive R: total cost = money + R x basket hours (API money = basket API cost; Plan money = that / Value Multiple).
- split:      cost score = (15 x money score + 10 x time score) / 25, each log-scaled on its own padded range.
Simplifications: anchors re-padded over each ranking's rows (min/2, max x 2) instead of frozen anchors; quality is the
published displayed value. Run from the repository root.
"""
import csv, json, math, statistics

scores = json.load(open("data/scores.json"))
pages = json.load(open("data/aa/aa_v432_snapshot.json"))["pages"]
M = {p["id"].replace(".", "-"): p["model"] for p in pages}
M["claude-haiku-5-5-xhigh"] = M["claude-haiku-5-5"]  # AA's unsuffixed page is the xhigh row

vb = {}
for r in csv.DictReader(open("research/2026-12-08-adopt-vulcan-argo/vulcan/swe-v4-board.csv")):
    vb[(r["model"], {"extra-high": "xhigh"}.get(r["effort"], r["effort"]))] = float(r["mean_minutes"]) * 60


def vulcan_raw(slug):
    name = M[slug]["shortName"]
    base, eff = name.split(" (")[0], name.split("(")[1].rstrip(")")
    return next((s for (m, e), s in vb.items() if base.endswith(m) and e == eff), None)


slugs = sorted({r["aaSlug"] for t in [scores["v3"], *scores["v3Tracks"].values()] for r in t["rows"]})
aa = {s: M[s]["intelligenceIndexTimePerTask"] for s in slugs}
ratio = statistics.median(vulcan_raw(s) / aa[s] for s in slugs)
TIME = {"aa": aa, "vulcan": {s: vulcan_raw(s) / ratio for s in slugs}}
TIME["blend"] = {s: math.sqrt(aa[s] * TIME["vulcan"][s]) for s in slugs}


def eff_tasks(r):
    return r["api"]["costUsd"] / M[r["aaSlug"]]["intelligenceIndexCostPerTask"]["cost"]["total"]


def logscore(values):
    lo, hi = min(values) / 2, max(values) * 2
    return [100 * (math.log(hi) - math.log(v)) / (math.log(hi) - math.log(lo)) for v in values]


def ranks(values):
    order = sorted(range(len(values)), key=lambda i: -values[i])
    out = [0] * len(values)
    for k, i in enumerate(order):
        out[i] = k + 1
    return out


def money(r, basis):
    return r["api"]["costUsd"] if basis == "api" else r["planScore"]["costUsd"]


def run(rows, basis, approach, src="aa", rate=0.0):
    hours = [TIME[src][r["aaSlug"]] * eff_tasks(r) / 3600 for r in rows]
    if approach == "additive":
        s = logscore([money(r, basis) + rate * h for r, h in zip(rows, hours)])
    else:
        sm, st = logscore([money(r, basis) for r in rows]), logscore(hours)
        s = [(15 * a + 10 * b) / 25 for a, b in zip(sm, st)]
    return ranks([0.25 * a + 0.75 * r["quality"]["displayed"] for a, r in zip(s, rows)])


def spearman(a, b):
    n = len(a)
    return 1 - 6 * sum((x - y) ** 2 for x, y in zip(a, b)) / (n * (n * n - 1))


print(f"VulcanBench/AA median time ratio {ratio:.2f}; effective basket tasks per row "
      f"{min(map(eff_tasks, scores['v3']['rows'])):.0f}-{max(map(eff_tasks, scores['v3']['rows'])):.0f}")
tracks = {"ValueRank": scores["v3"], "Frontier Leaders": scores["v3Tracks"]["max"], "AI Coding Daily": scores["v3Tracks"]["aicd"]}
for label, t in tracks.items():
    for basis in ("api", "plan"):
        key = "api" if basis == "api" else "planScore"
        rows = [r for r in t["rows"] if (r.get(key) or {}).get("costUsd")]
        cols = [("now", run(rows, basis, "additive"))]
        for src in ("aa", "blend"):
            for rate in (2, 5, 25):
                cols.append((f"{src} +${rate}/h", run(rows, basis, "additive", src, rate)))
            cols.append((f"{src} split 15/10", run(rows, basis, "split", src)))
        print(f"\n### {label}, {basis.upper()} basis ({len(rows)} rows)\n")
        print("| Configuration | Money $ | AA s/task | VulcanBench s/task (AA scale) | " + " | ".join(c for c, _ in cols) + " |")
        print("|---|---|---|---|" + "---|" * len(cols))
        for i, r in enumerate(rows):
            print(f"| {r['name']} | {money(r, basis):,.0f} | {aa[r['aaSlug']]:.0f} | {TIME['vulcan'][r['aaSlug']]:.0f} | "
                  + " | ".join(str(c[1][i]) for c in cols) + " |")
        if basis == "plan":
            # how much the Value Multiple still matters: the same scoring with the plan money left out entirely
            for src, approach, rate in (("aa", "additive", 5), ("aa", "additive", 25), ("aa", "split", 0)):
                with_vm = run(rows, basis, approach, src, rate)
                hours = [TIME[src][r["aaSlug"]] * eff_tasks(r) / 3600 for r in rows]
                st = logscore(hours) if approach == "split" else logscore([rate * h for h in hours])
                if approach == "split":
                    sm = logscore([money(r, basis) for r in rows]); st = [(15 * a + 10 * b) / 25 for a, b in zip([50] * len(rows), st)]
                no_vm = ranks([0.25 * a + 0.75 * r["quality"]["displayed"] for a, r in zip(st, rows)])
                print(f"\nValue Multiple's reach ({src} {approach} {rate or ''}): largest rank move if plan money is dropped "
                      f"{max(abs(a - b) for a, b in zip(with_vm, no_vm))}")
        print("\nLargest rank move against now: " + ", ".join(f"{c} {max(abs(a - b) for a, b in zip(v, cols[0][1]))}" for c, v in cols[1:]))


# Exchange rates: value points lost per doubling of each cost part, on each part's padded range (anchors.exchange_rate),
# and the Value Multiple's reach (largest Plan rank move when plan money is dropped from the cost score).
print("\n### Value points per doubling (blended time) and the Value Multiple's reach\n")
print("| Ranking | Basis | Today: money (25) | Split 15/10: money | 15/10: time | Split 20/5: money | 20/5: time | VM reach today | VM reach 15/10 | VM reach 20/5 |")
print("|---|---|---|---|---|---|---|---|---|---|")


def per_doubling(values, weight):
    return 100 * weight * math.log(2) / math.log(max(values) * 2 / (min(values) / 2))


def split_ranks(rows, basis, wm, wt, drop_money=False):
    sm = logscore([money(r, basis) for r in rows])
    st = logscore([TIME["blend"][r["aaSlug"]] * eff_tasks(r) / 3600 for r in rows])
    if drop_money:
        sm = [50.0] * len(rows)
    s = [(wm * a + wt * b) / (wm + wt) if wt else a for a, b in zip(sm, st)]
    return ranks([0.25 * a + 0.75 * r["quality"]["displayed"] for a, r in zip(s, rows)])


for label, t in tracks.items():
    for basis in ("api", "plan"):
        key = "api" if basis == "api" else "planScore"
        rows = [r for r in t["rows"] if (r.get(key) or {}).get("costUsd")]
        mv = [money(r, basis) for r in rows]
        hv = [TIME["blend"][r["aaSlug"]] * eff_tasks(r) / 3600 for r in rows]
        reach = lambda wm, wt: max(abs(a - b) for a, b in zip(split_ranks(rows, basis, wm, wt), split_ranks(rows, basis, wm, wt, True)))
        vm = [reach(25, 0), reach(15, 10), reach(20, 5)] if basis == "plan" else ["-"] * 3
        print(f"| {label} | {basis.upper()} | {per_doubling(mv, .25):.2f} | {per_doubling(mv, .15):.2f} | {per_doubling(hv, .10):.2f} | "
              f"{per_doubling(mv, .20):.2f} | {per_doubling(hv, .05):.2f} | {vm[0]} | {vm[1]} | {vm[2]} |")
        if basis == "api":
            m20 = max(abs(a - b) for a, b in zip(split_ranks(rows, basis, 20, 5), split_ranks(rows, basis, 25, 0)))
            m15 = max(abs(a - b) for a, b in zip(split_ranks(rows, basis, 15, 10), split_ranks(rows, basis, 25, 0)))
            print(f"|  | largest API rank move vs today: 15/10 {m15}, 20/5 {m20} | | | | | | | | |")
