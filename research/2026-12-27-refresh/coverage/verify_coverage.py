"""Light targeted checks for the 2026-12-27 coverage + leaf searches (WBS 3a).

    python3 -I research/2026-12-27-refresh/coverage/verify_coverage.py

Asserts: every cohort x leaf cell resolved (41 x 6 boards + 8 AA leaves); counts; AICD both-ways
arithmetic and components (including the blank-sixth-column rule); Vulcan n<23 flags and headline
values; Bug Hunt scale setters; LiveBench 20261106 weighted-Overall reproduction and the Fable site
note; rendered-tbench basis (63 rows); the five E370 stubs missing every AA leaf with an AA-leaf
search each; and replays valuerank.value_v3.check_leaf_searches at the planned cutoff 2026-12-31
with the frontier set = every incomplete configuration id (the strictest I28 reading).
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

fails = []

def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)

doc = json.loads((HERE / "coverage-2026-12-27.json").read_text())
cohort = json.loads((HERE.parent / "aa" / "cohort.json").read_text())["configurations"]
ids = [c["id"] for c in cohort]
check(len(ids) == 41, f"cohort has 41 configurations (got {len(ids)})")
boards = {b["key"]: b for b in doc["benchmarks"]}
check(sorted(boards) == ["aicd", "argo-bench", "bug-hunt", "livebench2-overall", "tbench-4", "vulcan-bench"],
      f"six boards present: {sorted(boards)}")
for key, b in boards.items():
    cov = b["coverage"]
    check(list(cov) == ids, f"{key}: coverage keys are exactly the cohort, in cohort order")
    check(all(c["status"] in ("exact", "plausible", "absent") for c in cov.values()), f"{key}: every cell has a status")
    check(sum(1 for c in cov.values() if c["status"] == "exact") == b["coverageCounts"]["exact"], f"{key}: exact count matches")

STUBS = ["gpt-6.2-astra-xhigh", "gpt-6.2-astra", "gpt-6.1-sol", "gpt-6.2-astra-medium", "gpt-6.2-astra-high"]
AA_KEYS = ["frontierCode", "terminalBench", "gdpPdf", "automationBench", "omniscience", "hle", "tbScience", "frontierPhysics"]
check(all(sorted(doc["aaLeaves"][s]["missing"]) == sorted(AA_KEYS) for s in STUBS),
      "AA leaves: the five E370 carried stubs miss every AA leaf")
check(all(not doc["aaLeaves"][i]["missing"] for i in ids if i not in STUBS),
      "AA leaves: every non-stub configuration carries all 8 AA leaves")

doc_text = (HERE / "build_coverage.py").read_text()
check("frontierPhysics" in doc_text and "critpt" not in [l for l in doc_text.splitlines() if "TRACKS" in l or "AA_LEAF_KEYS" in l or "FRACTION_FIELDS" in l][0],
      "field tables: frontierPhysics present (critpt gone from the tables)")

# Vulcan E364
vul = boards["vulcan-bench"]["coverage"]
flagged = sorted(m for m, c in vul.items() if c["status"] == "exact" and c.get("flagNlt23"))
check(flagged == boards["vulcan-bench"]["flaggedNlt23"], f"Vulcan n<23 flags: {flagged}")
check(vul["muse-ember-1-1"]["value"] == 84.5848 and vul["muse-ember-1-1"]["nJudged"] == 22
      and vul["muse-ember-1-1"]["combinedTimeoutsZero"] == 84.5848, "Vulcan Ember 1.1 max: headline 84.5848 over 22 judged tasks (E364)")

# Bug Hunt scale
bh = boards["bug-hunt"]
check(bh["scale"]["scale"] == 213.7 and bh["scale"]["maxPlanted"] == 64.7 and bh["scale"]["maxUnplanted"] == 149,
      f"Bug Hunt O170 scale: {bh['scale']['scale']} (planted {bh['scale']['maxPlanted']} + unplanted {bh['scale']['maxUnplanted']})")
check(bh["coverage"]["muse-ember-1-1"]["leafFound"] == 106.0, "Bug Hunt Ember 1.1 max: found = 34.8 + 71.2 = 106.0")

# LiveBench
live = boards["livebench2-overall"]["coverage"]
check(live["muse-ember-1-1"]["status"] == "exact" and live["muse-ember-1-1"]["value"] == 69.88,
      "LiveBench 20261106 Ember 1.1 max exact 69.88")
check(live["gpt-6.3-astra"]["value"] == 85.03 and live["gpt-6.3-astra"]["status"] == "exact", "LiveBench GPT-6.3 Astra max exact 85.03")
check(boards["livebench2-overall"]["coverage"]["claude-fable-5-2"].get("siteNoteOverallAtMax") == 84.2,
      "LiveBench Fable 5.2 max: O227 site note 84.2 carried (table cell absent)")
check(all(abs(round(sum(boards["livebench2-overall"]["weights"][k] * c["categories"][lbl] for k, lbl in
                        [("long_agentic", "Long Agentic"), ("reasoning", "Reasoning"), ("coding", "Coding"), ("browser", "Browser"),
                         ("data_analysis", "Data Analysis"), ("research", "Research"), ("design", "Design")]) / 9.0, 2) - c["value"]) < 0.02
          for c in live.values() if c["status"] == "exact"), "LiveBench weighted Overall reproduced from categories (weights sum 9.0)")

# AICD both ways
aicd = boards["aicd"]["coverage"]
ok = True
for mid, c in aicd.items():
    if c["status"] != "exact":
        continue
    comp = c["components"]
    new80 = round(comp["laravel"] + comp["react"] + comp["python"] + comp["speed"] + comp["edge"], 2)
    o228 = round(2 * comp["laravel"] + 2 * comp["react"] + comp["python"] + comp["edge"] + comp["speed"] / 2.0, 2)
    if not (abs(new80 - round(c["value"] * 80 / 100, 2)) < 0.02 and abs(o228 - c["valueO228Points90"]) < 0.02
            and abs(round(100 * o228 / 90, 2) - c["valueO228Scaled100"]) < 0.02):
        ok = False; print("  mismatch", mid, new80, o228, c["value"], c["valueO228Points90"])
check(ok, "AICD both computations recompute from components (new 80 scaled; O228 90 reconstructed)")
c = aicd["muse-ember-1-1"]
check(c["status"] == "exact" and c["value"] == 79.75 and c["valueO228Points90"] == 74.35,
      f"AICD Ember 1.1 (Max): new80 scaled {c['value']}, O228 points {c['valueO228Points90']} (both reported)")
c = aicd["gpt-6.2-astra-high"]
check(c["status"] == "exact" and c["diagnostics"]["bug"] is None and abs(c["value"] - 89.475) < 0.02,
      "AICD GPT-6.2 Astra (high): blank sixth column keeps the 80-point value (89.475 scaled) with a null bug diagnostic")

# tbench rendered basis
tb = boards["tbench-4"]
check(len(tb["coverage"]) == 41 and tb["coverage"]["muse-ember-1-1"]["status"] == "absent",
      "tbench rendered: Ember 1.1 (max config) absent (rendered row is xhigh only, 47.3)")
exact_tb = sorted(m for m, c in tb["coverage"].items() if c["status"] == "exact")
check(len(exact_tb) == 9, f"tbench rendered exact set ({len(exact_tb)}): {exact_tb}")

# membership + Ember 1.1 statement
mem = doc["membership"]
check("muse-ember-1-1" in mem["completeByRanking"]["common"], "Ember 1.1 complete in ValueRank ranking")
check("muse-ember-1-1" in mem["completeByRanking"]["max"], "Ember 1.1 complete in Frontier Leaders ranking")
e11 = next(r for r in mem["perConfiguration"] if r["modelId"] == "muse-ember-1-1")
check(e11["missingByRanking"]["aicd"] == ["argoBench"] and e11["missingByRanking"]["common"] == [] and e11["missingByRanking"]["max"] == [],
      f"Ember 1.1 missing: VR={e11['missingByRanking']['common']} FL={e11['missingByRanking']['max']} AICD={e11['missingByRanking']['aicd']}")
check(len(mem["completeByRanking"]["common"]) == 20 and len(mem["completeByRanking"]["max"]) == 5
      and len(mem["completeByRanking"]["aicd"]) == 10,
      f"complete counts VR={len(mem['completeByRanking']['common'])} FL={len(mem['completeByRanking']['max'])} AICD={len(mem['completeByRanking']['aicd'])}")

# leaf searches replay through the real build gate
from valuerank import value_v3 as v3  # noqa: E402
searches_doc = json.loads((HERE / "leaf-searches.json").read_text())
searches = searches_doc["searches"]
check(len(searches) == 119, f"119 leaf-search entries (got {len(searches)})")
check(len({(s['modelId'], s['leaf']) for s in searches}) == 119, "leaf-search (modelId, leaf) pairs unique")
check(all(s["searchedOn"] >= "2026-12-27" for s in searches), "every search dated 2026-12-27 or later")
# required pairs = union missing (from coverage membership), Fable LiveBench excluded via O227 site note
required = {(r["modelId"], lf) for r in mem["perConfiguration"] for lf in r["missingUnion"]}
have = {(s["modelId"], s["leaf"]) for s in searches}
check(required == have, f"search coverage complete (missing pairs without search: {sorted(required - have)[:5]}; extra: {sorted(have - required)[:5]})")
documents = {"leafEvidence": {"searches": searches, "sourceRegistry": json.loads((ROOT / "data/leaf_evidence.json").read_text())["sourceRegistry"]}}
incomplete = [{"id": r["modelId"], "name": r["displayName"], "effort": r["effort"], "missing": r["missingUnion"]}
              for r in mem["perConfiguration"] if r["missingUnion"]]
frontier_all = frozenset(ids)  # strictest: I28 for every incomplete configuration
for day in (date(2026, 12, 27), date(2026, 12, 31)):
    try:
        v3.check_leaf_searches(incomplete, documents, day, frontier_all)
        check(True, f"check_leaf_searches passes at cutoff {day} (frontier = all 41)")
    except Exception as e:  # noqa: BLE001
        check(False, f"check_leaf_searches at {day}: {e}")
# and with an empty frontier set (retained-only reading still passes the age rule)
try:
    v3.check_leaf_searches(incomplete, documents, date(2026, 12, 31), frozenset())
    check(True, "check_leaf_searches passes at 2026-12-31 with empty frontier set too")
except Exception as e:  # noqa: BLE001
    check(False, f"check_leaf_searches empty-frontier: {e}")

print(f"\n{'ALL PASS' if not fails else str(len(fails)) + ' FAILURES'}")
sys.exit(1 if fails else 0)
