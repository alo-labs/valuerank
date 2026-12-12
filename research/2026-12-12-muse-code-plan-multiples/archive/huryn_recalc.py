"""Recompute the Huryn Muse Code multiples from the archived raw run files.

Run:  python3 -I archive/huryn_recalc.py      (reads readings.csv / calls.csv copies beside this file)

Method (as in the brief): weekly $ = $ per whole weekly point x 100; monthly = weekly x factor;
value multiple = monthly / plan fee. Two brackets are printed:
  * tick bracket: Huryn's method (spend between the tick that enters the first percent and the tick
    that enters the last percent), divided by the whole points between those ticks;
  * rounding range: spend over the reading span, with the meter's whole-percent rounding (delta +/- 1).
Each call is re-priced from its token split at the stated Spark rates and compared with the file's cost column.
"""
import csv, datetime, os

HERE = os.path.dirname(os.path.abspath(__file__))
MONTH_HUR = 30.4375 / 7      # Huryn's weeks-per-month factor (his README)
MONTH_BRIEF = 52 / 12        # brief's factor
FEE = 15.0                   # Muse Code High Usage

def ts(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()

def iso(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def load_readings(path):
    rows = sorted((ts(r["utc"]), int(float(r["weekly_pct"])), r["utc"]) for r in csv.DictReader(open(path, encoding="utf-8")))
    mono, mx, dropped = [], -1, 0
    for t, w, u in rows:
        if w >= mx:
            mono.append((t, w, u)); mx = w
        else:
            dropped += 1
    return rows, mono, dropped

def load_calls(path):
    out = []
    for r in csv.DictReader(open(path, encoding="utf-8")):
        out.append(dict(t=ts(r["utc"]), model=r["model"], inp=int(r["input_tokens_incl_cached"]),
                        cached=int(r["cached_tokens"]), out=int(r["output_tokens_incl_reasoning"]),
                        reas=int(r["reasoning_tokens"]), lc=float(r["list_cost_usd"]),
                        sc=float(r["standard_price_cost_usd"]) if r.get("standard_price_cost_usd") else float(r["list_cost_usd"])))
    return sorted(out, key=lambda c: c["t"])

def reprice(c, rates):
    i, ca, o = rates
    return ((c["inp"] - c["cached"]) * i + c["cached"] * ca + c["out"] * o) / 1e6

def spend(calls, key, t1, t2):
    return sum(c[key] for c in calls if t1 <= c["t"] <= t2)

def ticks(mono):
    return [(a[0], b[0], b[1]) for a, b in zip(mono, mono[1:]) if b[1] != a[1]]  # (last at old, first at new, new value)

def run(title, readings, calls_file, key, rates):
    rows, mono, dropped = load_readings(os.path.join(HERE, readings))
    calls = load_calls(os.path.join(HERE, calls_file))
    print(f"\n===== {title} =====")
    print(f"calls={len(calls)} models={sorted(set(c['model'] for c in calls))} span={iso(calls[0]['t'])}..{iso(calls[-1]['t'])}")
    print(f"tokens: input incl cached={sum(c['inp'] for c in calls):,}  cached={sum(c['cached'] for c in calls):,}  "
          f"uncached={sum(c['inp'] - c['cached'] for c in calls):,}  output incl reasoning={sum(c['out'] for c in calls):,}  reasoning={sum(c['reas'] for c in calls):,}")
    tot_re = sum(reprice(c, rates) for c in calls); tot_file = sum(c[key] for c in calls)
    worst = max(abs(reprice(c, rates) - c[key]) for c in calls)
    print(f"re-priced at {rates}: ${tot_re:.6f} vs file ${tot_file:.6f}; max per-call |diff| {worst:.1e}")
    print(f"readings={len(rows)} raw, stale dropped={dropped}, weekly {mono[0][1]}%..{mono[-1][1]}% (monotone), 5h column not used")
    tk = ticks(mono)
    A, B = tk[0], tk[-1]
    pts = B[2] - A[2]
    fl = spend(calls, key, A[1], B[0]); ce = spend(calls, key, A[0], B[1])
    lo, hi = fl / pts, ce / pts
    print(f"tick bracket: enter {A[2]}% at {iso(A[1])}, enter {B[2]}% at {iso(B[1])} -> {pts} points")
    print(f"  spend inside ${fl:.4f}, covering ${ce:.4f}; $/point {lo:.4f}-{hi:.4f}")
    for label, f in [("x30.4375/7", MONTH_HUR), ("x52/12", MONTH_BRIEF)]:
        print(f"  weekly ${lo*100:.2f}-{hi*100:.2f}; monthly ({label}) ${lo*100*f:.2f}-{hi*100*f:.2f}; VM at ${FEE:g} = {lo*100*f/FEE:.2f}-{hi*100*f/FEE:.2f} (mid {(lo+hi)/2*100*f/FEE:.2f})")
    steps = []
    for t0, t1 in zip(tk, tk[1:]):
        steps.append((t0[2], t1[2], spend(calls, key, t0[1], t1[0]), spend(calls, key, t0[0], t1[1])))
    mf = max(s[2] for s in steps); mc = min(s[3] for s in steps)
    print(f"per-step check: max floor {mf:.4f} vs min ceiling {mc:.4f} -> {'consistent' if mf <= mc else 'points differ (Huryn widens to max floor)'}")
    if mf > mc:
        print(f"  widened lower $/point {mf:.4f} -> VM at ${FEE:g} = {mf*100*MONTH_HUR/FEE:.2f} (x30.4375/7)")
    first, last = mono[0], mono[-1]
    S = spend(calls, key, first[0], last[0]); d = last[1] - first[1]
    if d > 1:
        wlo, whi = S * 100 / (d + 1), S * 100 / (d - 1)
        print(f"rounding range: readings {first[1]}%..{last[1]}% (delta {d}), spend in span ${S:.4f}; weekly ${wlo:.2f}-{whi:.2f}; "
              f"VM (x52/12, ${FEE:g}) {wlo*MONTH_BRIEF/FEE:.2f}-{whi*MONTH_BRIEF/FEE:.2f}")
    return calls, tk

# Standard run: Spark 1.3 standard rates per the Meta pricing page (input 1.25, cached 0.15, output 4.25 per 1M)
run("Huryn standard, muse-spark-1.3, Muse Code High Usage ($15)", "gh-phuryn-04-standard-readings.csv",
    "gh-phuryn-04-standard-calls.csv", "lc", (1.25, 0.15, 4.25))
# Contributor run: muse-spark-1.3-contributor rates (input 0.10, cached 0.002, output 0.20); its own API price
run("Huryn contributor, muse-spark-1.3-contributor, vs its own API price", "gh-phuryn-04-contributor-readings.csv",
    "gh-phuryn-04-contributor-calls.csv", "lc", (0.10, 0.002, 0.20))
# Same contributor run priced at standard API price (standard_price_cost_usd column)
run("Huryn contributor priced at the STANDARD API price (comparison only)", "gh-phuryn-04-contributor-readings.csv",
    "gh-phuryn-04-contributor-calls.csv", "sc", (1.25, 0.15, 4.25))
