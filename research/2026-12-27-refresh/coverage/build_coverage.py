"""WBS 3a coverage for the 41-configuration cohort of 2026-12-27 (PLAN.md revision 50).

    python3 -I research/2026-12-27-refresh/coverage/build_coverage.py

Writes coverage-2026-12-27.json (the 2026-12-03 shape kept, extended: boards bug-hunt, vulcan-bench,
livebench2-overall, aicd, argo-bench, tbench-4) and leaf-searches.json (data/leaf_evidence.json
supplements shape: {"searches": [...]} for every incomplete (configuration, leaf) of this cohort,
searchedOn 2026-12-27). Matching is exact model + exact effort only (O8/O36); nothing is transferred
across efforts or versions. Harness rules as before (Bug Hunt largest-sample E206; AICD E268).

Boards read are the 2026-12-26 captures in ../third-party/ plus the rebuilt rendered tbench.ai scrape
(tbench/tbench-scrape-2026-12-26.json, WBS 3-0; the 4.0 URL serves the 4.1 board, see versionsOffered).
AA leaves come from ../aa/aa-pages.json (WBS 2 capture, Index v5.1.1). The cohort is the existing
../aa/cohort.json, never regenerated (its sha256 is checked against the WBS 1.2b literal below).
Copied from the previous release's coverage builder (the December Ember 1.1 admission folder) and adapted per WBS 3 item 3a
(v5.1.1 field tables, frontierPhysics under the new key per E367, the AA-leaf search path for the five
E370 carried stubs, and the blank-sixth-column AICD rule per E376).
"""
from __future__ import annotations

import csv
import hashlib
import html
import json
import re
import urllib.parse
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TP = HERE.parent / "third-party"
AA = HERE.parent / "aa"
COHORT_PATH = AA / "cohort.json"
SEARCHED_ON = "2026-12-27"
LIVEBENCH_RELEASE = "20261106"  # O211 pin kept (E373); re-read in full 2026-12-26 (see livebench_board)
EARLIER_LIVEBENCH_RELEASE = "20261025"
COHORT_SHA256_EXPECTED = "ce013b3cdbefe2ca8d6703948bb371e30fcb28f4f7160e240fe592c430e47002"  # WBS 1.2b literal; never regenerate aa/cohort.json

cohort_doc = json.loads(COHORT_PATH.read_text())
CONFIGS = cohort_doc["configurations"]
COHORT_SHA256 = hashlib.sha256(COHORT_PATH.read_bytes()).hexdigest()
TIERS = Counter(c["chartTier"] for c in CONFIGS)
assert COHORT_SHA256 == COHORT_SHA256_EXPECTED, COHORT_SHA256
assert TIERS == {"frontier": 17, "near": 11, "retained": 13}, TIERS
assert len(CONFIGS) == 41

mapping_list = json.loads((AA / "aa_mapping.json").read_text())
MAPPING = {e["id"]: e for e in mapping_list}
pages_doc = json.loads((AA / "aa-pages.json").read_text())
PAGES = {p["id"]: p["model"] for p in pages_doc["pages"]}
assert set(PAGES) == {c["id"] for c in CONFIGS}

# id -> (family label used on boards, AA effort token)
# Family labels verified against board row names below; effort is aaVariant (Tencent Hy4 Flash: AA page effort is high).
# (board family, LiveBench key). LiveBench keys: the release-20261106 model strings. 2026-12-27 cohort (41).
FAMILY = {
    "gpt-6-luna-low": ("GPT-6 Luna", "gpt-6-luna"), "gpt-6-luna-medium": ("GPT-6 Luna", "gpt-6-luna"),
    "gpt-6-luna-high": ("GPT-6 Luna", "gpt-6-luna"),
    "gpt-6.1-terra-medium": ("GPT-6.1 Terra", "gpt-6.1-terra"), "gpt-6.1-terra-high": ("GPT-6.1 Terra", "gpt-6.1-terra"),
    "gpt-6.1-terra-xhigh": ("GPT-6.1 Terra", "gpt-6.1-terra"),
    "gpt-6.3-astra-low": ("GPT-6.3 Astra", "gpt-6.3-astra"), "gpt-6.3-astra-medium": ("GPT-6.3 Astra", "gpt-6.3-astra"),
    "gpt-6.3-astra-high": ("GPT-6.3 Astra", "gpt-6.3-astra"), "gpt-6.3-astra-xhigh": ("GPT-6.3 Astra", "gpt-6.3-astra"),
    "gpt-6.3-astra": ("GPT-6.3 Astra", "gpt-6.3-astra"), "gpt-6.3-astra-persistent": ("GPT-6.3 Astra", "gpt-6.3-astra"),
    "gpt-6.2-sol-low": ("GPT-6.2 Sol", "gpt-6.2-sol"), "gpt-6.2-sol-medium": ("GPT-6.2 Sol", "gpt-6.2-sol"),
    "gpt-6.2-sol-high": ("GPT-6.2 Sol", "gpt-6.2-sol"), "gpt-6.2-sol-xhigh": ("GPT-6.2 Sol", "gpt-6.2-sol"),
    "gpt-6.2-sol": ("GPT-6.2 Sol", "gpt-6.2-sol"),
    "gpt-6.2-astra-medium": ("GPT-6.2 Astra", "gpt-6.2-astra"), "gpt-6.2-astra-high": ("GPT-6.2 Astra", "gpt-6.2-astra"),
    "gpt-6.2-astra-xhigh": ("GPT-6.2 Astra", "gpt-6.2-astra"), "gpt-6.2-astra": ("GPT-6.2 Astra", "gpt-6.2-astra"),
    "gpt-6.1-sol": ("GPT-6.1 Sol", "gpt-6.1-sol"),
    "claude-fable-5-2-high": ("Fable 5.2", "claude-fable-5.2"), "claude-fable-5-2-xhigh": ("Fable 5.2", "claude-fable-5.2"),
    "claude-fable-5-2": ("Fable 5.2", "claude-fable-5.2"),
    "gemini-4-neon-medium": ("Gemini 4 Neon", "gemini-4-neon"), "gemini-4-neon-high": ("Gemini 4 Neon", "gemini-4-neon"),
    "gemini-4-neon": ("Gemini 4 Neon", "gemini-4-neon"),
    "claude-opus-5-6-low": ("Opus 5.6", "claude-opus-5.6"), "claude-opus-5-6-medium": ("Opus 5.6", "claude-opus-5.6"),
    "claude-opus-5-6-high": ("Opus 5.6", "claude-opus-5.6"), "claude-opus-5-6-xhigh": ("Opus 5.6", "claude-opus-5.6"),
    "claude-opus-5-6": ("Opus 5.6", "claude-opus-5.6"),
    "claude-sonnet-5-6-low": ("Sonnet 5.6", "claude-sonnet-5.6"), "claude-sonnet-5-6-medium": ("Sonnet 5.6", "claude-sonnet-5.6"),
    "claude-sonnet-5-6-high": ("Sonnet 5.6", "claude-sonnet-5.6"), "claude-sonnet-5-6": ("Sonnet 5.6", "claude-sonnet-5.6"),
    "muse-ember-1-1-high": ("Muse Ember 1.1", "muse-ember-1.1"), "muse-ember-1-1-xhigh": ("Muse Ember 1.1", "muse-ember-1.1"),
    "muse-ember-1-1": ("Muse Ember 1.1", "muse-ember-1.1"),
    "tencent-hy4-flash": ("Tencent Hy4 Flash", "tencent-hy4-flash"),
}
assert set(FAMILY) == {c["id"] for c in CONFIGS}
EFFORT = {c["id"]: MAPPING[c["id"]]["aaVariant"] for c in CONFIGS}
for c in CONFIGS:
    pe = (PAGES[c["id"]].get("effort") or {}).get("slug")
    assert pe == EFFORT[c["id"]], (c["id"], pe, EFFORT[c["id"]])

FALLBACK = {"claude-fable-5-2-high", "claude-fable-5-2-xhigh", "claude-fable-5-2",
            "claude-opus-5-6-low", "claude-opus-5-6-medium", "claude-opus-5-6-high", "claude-opus-5-6-xhigh", "claude-opus-5-6",
            "claude-sonnet-5-6-low", "claude-sonnet-5-6-medium", "claude-sonnet-5-6-high", "claude-sonnet-5-6"}
FALLBACK_NOTE = ("AA's pages name this configuration '(<Effort>, Default Fallback)' (its chart label shows only the effort); the "
                 "source has no fallback qualifier (E214: the qualifier names AA's serving setting, not a second configuration).")


def cell(status, value=None, label=None, effort=None, note=None, **extra):
    return {"status": status, "value": value, "sourceLabel": label, "effort": effort, "note": note, **extra}


def join_notes(*notes):
    text = " ".join(n for n in notes if n)
    return text or None


def base_note(mid):
    return FALLBACK_NOTE if mid in FALLBACK else None


def near_note(rows, what):
    return (f"Non-matching rows at other efforts: " + "; ".join(f"{l} = {v}" for l, v in rows) + "." if rows
            else f"No {what} row for this model at any effort.")


def counts(board):
    return {s: sum(1 for c in board["coverage"].values() if c["status"] == s) for s in ("exact", "plausible", "absent")}


def read_at(path):
    return Path(path).read_text().strip()


# ---------------------------------------------------------------- Bug Hunt
def bughunt_board():
    rows_doc = json.loads((TP / "bughunt" / "rows.json").read_text())
    all_runs = rows_doc["rows"]
    runs = [r for r in all_runs if not r.get("superseded")]
    max_planted = max(r["fixed"] for r in all_runs)
    max_unplanted = max((r.get("extras") or 0.0) for r in all_runs)
    scale = max_planted + max_unplanted
    setters_p = sorted(f"{r['id']}" for r in all_runs if r["fixed"] == max_planted)
    setters_u = sorted(f"{r['id']}" for r in all_runs if (r.get("extras") or 0.0) == max_unplanted)
    board = {
        "key": "bug-hunt", "name": "Bug Hunt Bench",
        "updated": rows_doc["boardUpdated"], "readAt": rows_doc["capturedAt"],
        "sourceUrl": "https://bughunt.productcompass.pm/data/benchmark.json; https://github.com/phuryn/bug-hunt-bench/tree/f74fd0b/results",
        "sourceCommit": rows_doc["headCommit"],
        "metric": "planted bugs fixed of 105 (the board's published mean), with the genuine unplanted bugs fixed (extras); "
                  "the O163/O170 leaf is planted + extras as a percentage of the board's largest planted count plus its "
                  "largest unplanted count over every run on the whole board (recomputed at every release). `value` here "
                  "is the planted mean (2026-12-03 shape); `leafFound` and `leafPctAtThisScale` carry the O170 leaf computation.",
        "matching": "the board's current row (not superseded) for the same model and effort; the owner's largest-sample mean "
                    "when repeated runs exist (E206), a tie broken only by a recorded selection reason (no cohort tie arises)",
        "harness": "each model's native agentic CLI (named per row)",
        "o69Check": f"newest board row dated {max(r['date'] for r in all_runs)}; meta.updated is {rows_doc['meta'].get('updated')}; HEAD f74fd0b (read 2026-12-26). No cohort row is dated on/after the capture day (O69 clear on this capture; the build re-checks at the cutoff)",
        "scale": {"maxPlanted": max_planted, "maxUnplanted": max_unplanted, "scale": scale,
                    "maxPlantedRuns": setters_p, "maxUnplantedRuns": setters_u,
                    "note": f"O170 denominator over every run in the {len(all_runs)}-run board at f74fd0b. The build sets the same scale from data/bug_hunt.json (value_v3.set_bug_hunt_scale)."},
        "coverage": {},
    }
    for cfg in CONFIGS:
        mid = cfg["id"]; family = FAMILY[mid][0]; effort = EFFORT[mid]
        rows = [r for r in runs if r["model"] == family]
        hit = [r for r in rows if r["effort"] == effort]
        if not hit:
            if family == "Tencent Hy4 Flash":
                note = (f"No Tencent Hy4 Flash row at any effort. The board's Tencent row is Hy4 Preview (default effort), a different model "
                        f"and effort; nothing is transferred (O36). No Hy4 Flash row in the {len(all_runs)}-run board at f74fd0b.")
            elif family == "GPT-6.3 Astra" and effort == "persistent":
                note = near_note([(f"{r['id']} ({r['effort']})", r["fixed"]) for r in rows], "Bug Hunt")
                note += " The board runs GPT-6.3 Astra at low/medium/high/xhigh/max only; its 'persistent' AA effort has no Bug Hunt row and max is not transferred."
            else:
                note = near_note([(f"{r['id']} ({r['effort']})", r["fixed"]) for r in rows], "Bug Hunt")
            board["coverage"][mid] = cell("absent", note=join_notes(base_note(mid), note))
            continue
        largest = max(r["n_runs"] for r in hit)
        top = [r for r in hit if r["n_runs"] == largest]
        assert len(top) == 1, (mid, [r["id"] for r in top])
        run = top[0]
        assert run["date"] < "2026-12-26", (mid, run["date"])  # O69 on this capture: no cohort row dated on/after the capture day
        found = run["fixed"] + (run.get("extras") or 0.0)
        extra = {"harness": run["harness"], "harnessVersion": run.get("harness_version"), "date": run["date"],
                 "nRuns": run["n_runs"], "featured": run.get("featured"), "extras": run.get("extras"),
                 "leafFound": round(found, 4) if isinstance(found, float) else found,
                 "leafPctAtThisScale": round(100.0 * found / scale, 4)}
        superseded = [{"id": o["id"], "fixed": o["fixed"], "extras": o.get("extras"), "nRuns": o["n_runs"], "date": o["date"]}
                      for o in all_runs if o["model"] == family and o["effort"] == effort and o.get("superseded")]
        if superseded:
            extra["supersededRowsOnBoard"] = superseded
        alternates = [{"id": o["id"], "fixed": o["fixed"], "extras": o.get("extras"), "nRuns": o["n_runs"], "harness": o["harness"]}
                      for o in hit if o is not run]
        if alternates:
            extra["alternates"] = alternates
        note = base_note(mid)
        board["coverage"][mid] = cell("exact", run["fixed"], run["id"], effort, note, **extra)
    board["coverageCounts"] = counts(board)
    return board


# ---------------------------------------------------------------- VulcanBench (E364)
def vulcan_board():
    rows = json.loads((TP / "vulcan" / "rows.json").read_text())["rows"]
    csv_path = TP / "vulcan" / "swe-v4-board.csv"
    # cross-check rows.json against the CSV (same board, line numbers for locators)
    csv_rows = list(csv.DictReader(open(csv_path, newline="")))
    assert len(csv_rows) == len(rows) == 106
    V_EFFORT = {"max": "max", "extra-high": "xhigh", "high": "high", "medium": "medium", "low": "low"}
    vulcan_rows = json.loads((TP / "vulcan" / "rows.json").read_text())
    board = {
        "key": "vulcan-bench", "name": "VulcanBench Frontier v4 (archived)",
        "version": "Frontier v4 (the suite was archived on 2026-12-05; the captured 2026-12-26 page shows no archive notice; v4 stays the leaf, O230)",
        "updated": "2026-12-15 (page 'Updated 2026-12-15'; the suite was archived on 2026-12-05, a dated past event)",
        "readAt": vulcan_rows["capturedAt"],
        "sourceUrl": "https://vulcanbench.com/leaderboard.html; https://vulcanbench.com/assets/data/swe-v4-board.csv (repo copy at HEAD 9dcdd8e6)",
        "sourceCommit": vulcan_rows.get("headCommit", "9dcdd8e6df93831b3763e5f7616e752671322d34"),
        "metric": "the board's headline combined score (combined_33, 0-100) over the row's judged tasks (E364: the headline "
                  "over judged tasks is the leaf value; where the board publishes combined_timeouts_zero -- each timed-out "
                  "run counted as 0 over all 23 -- it is recorded beside the value as combinedTimeoutsZero). Rows judged on "
                  "fewer than the suite's 23 tasks are flagged (nJudged < 23).",
        "harness": "each model's vendor agent CLI (Claude Code, Codex, Antigravity, Muse Code), named per row",
        "coverage": {},
    }
    by_name = defaultdict(list)
    for line, r in enumerate(csv_rows, start=2):
        by_name[r["model"]].append((line, r))
    for cfg in CONFIGS:
        mid = cfg["id"]; family = FAMILY[mid][0]; effort = EFFORT[mid]
        cands = by_name.get(family, [])
        hit = [(ln, r) for ln, r in cands if V_EFFORT.get(r["effort"]) == effort]
        if not hit:
            if not cands:
                if family in ("GPT-6.3 Astra", "Opus 5.6", "Sonnet 5.6"):
                    note = (f"No {family} row at any effort on the v4 board (nothing is transferred, O36; the v4 board has no such model version).")
                elif family == "Tencent Hy4 Flash":
                    note = "No Tencent Hy4 Flash row at any effort on the v4 board."
                else:
                    note = near_note([], "VulcanBench Frontier v4")
            else:
                note = near_note([(f"{r['model']} ({r['effort']})", r["combined_33"]) for _, r in cands], "VulcanBench Frontier v4")
            board["coverage"][mid] = cell("absent", note=join_notes(base_note(mid), note))
            continue
        ln, r = hit[0]
        n = int(r["n"])
        extra = {"stderr": float(r["combined_33_se"]), "harness": r["harness"], "nJudged": n, "passedOf23": int(r["passed_of"]),
                 "flagNlt23": n < 23, "report": r["report"], "protocol": r["protocol"],
                 "csvLine": ln, "locator": f"third-party/vulcan/swe-v4-board.csv line {ln}"}
        if r.get("combined_timeouts_zero"):
            extra["combinedTimeoutsZero"] = float(r["combined_timeouts_zero"])
        note = base_note(mid)
        if n < 23:
            note = join_notes(note, f"E364: judged on {n} of the suite's 23 tasks; the headline combined score over judged tasks is the leaf "
                                    f"value" + (f", and the board's timeouts-as-0 figure is {extra.get('combinedTimeoutsZero')}." if "combinedTimeoutsZero" in extra else ", with no timeouts-as-0 figure published."))
        board["coverage"][mid] = cell("exact", float(r["combined_33"]), f"{r['model']} ({r['effort']})", effort, note, **extra)
    board["coverageCounts"] = counts(board)
    board["flaggedNlt23"] = sorted(m for m, c in board["coverage"].items() if c["status"] == "exact" and c.get("flagNlt23"))
    return board


# ---------------------------------------------------------------- LiveBench (O211 pin 20261106)
def livebench_board():
    lb = json.loads((TP / "livebench" / "rows.json").read_text())
    rel_rows = lb["rowsByRelease"][LIVEBENCH_RELEASE]["rows"]
    table = {r["model"]: r for r in rel_rows}
    weights = {"Long Agentic": 2.0, "Reasoning": 1.0, "Coding": 1.5, "Browser": 1.0, "Data Analysis": 1.0, "Research": 1.0, "Design": 1.5}
    fable_note_txt = "84.2 at max against 84.9"
    headers_txt = (TP / "livebench" / "table-20261106.headers.txt").read_text()
    last_modified = next((ln.split(": ", 1)[1].strip() for ln in headers_txt.splitlines() if ln.lower().startswith("last-modified:")), None)
    board = {
        "key": "livebench2-overall", "name": "LiveBench 2.0 Overall",
        "version": f"LiveBench 2.0 release {LIVEBENCH_RELEASE}",
        "updated": "2026-11-06 (release date, O211 pin kept, E373). Re-read in full 2026-12-26T23:21:45Z; the "
                   "release-20261106 table.csv is byte-identical to the previous capture (sha256 "
                   "fac59a6e40afb43e0b3d42ece648547bdb7ff4e64b415399dba). No in-place edit is claimed on this "
                   "capture: its HTTP Last-Modified is 2026-12-22T20:53:18Z (" + str(last_modified) + " in the captured headers file). "
                   "The newer 20261216 release is not taken (E373).",
        "readAt": lb["capturedAt"],
        "sourceUrl": f"https://livebench.ai/data/{LIVEBENCH_RELEASE}/table.csv",
        "pinnedReleaseStatus": "Release 20261106 stays pinned (owner decision O211; E373: staying is the recommendation while the owner is away). "
                               "The 20261216 release is not taken here.",
        "weights": {k.lower().replace(" ", "_"): v for k, v in weights.items()},
        "harness": "LiveBench's own; one run per model at its highest supported effort (effort from the site bundle's model metadata)",
        "metric": "weighted mean of the seven category scores with the release's _overall_weights (as O67), 0-100; reproduced in rows.json and "
                  "cross-checked against the table CSV categories",
        "inPlaceEdit": {"lastModified": "2026-12-22T20:53:18Z (HTTP Last-Modified on table-20261106.headers.txt of this capture)",
                        "note": "No in-place edit is claimed for this capture: the 20261106 table is byte-identical to the previous capture; "
                                "only the Last-Modified header (site redeploy) is recorded."},
        "coverage": {},
    }
    # verify weighted overall reproduces rows.json overall (rounding to 2dp as board)
    for cfg in CONFIGS:
        mid = cfg["id"]; key = FAMILY[mid][1]; effort = EFFORT[mid]
        # Tencent Hy4 Flash has no LiveBench key; Muse Ember (1.0) has none either (no muse-ember row at all in 20261106)
        row = table.get(key)
        if row is None:
            if FAMILY[mid][0] == "Tencent Hy4 Flash":
                note = "No Tencent Hy4 Flash row in release 20261106 (the 20261106 table holds no Tencent row). Nothing is transferred (O36)."
                assert not [k for k in table if "hy4" in k or "tencent" in k], [k for k in table if "hy4" in k]
            else:
                note = f"No {key} row in release {LIVEBENCH_RELEASE}."
            board["coverage"][mid] = cell("absent", note=join_notes(base_note(mid), note))
            continue
        cats = row["categories"]
        wsum = sum(weights[k] for k in cats)
        recomputed = round(sum(weights[k] * float(cats[k]) for k in cats) / wsum, 2)
        assert abs(recomputed - row["overall"]) <= 0.011, (mid, recomputed, row["overall"])
        roweff = row.get("effort")
        if roweff == effort:
            extra = {"categories": {k: cats[k] for k in weights}}
            note = base_note(mid)
            if mid == "claude-fable-5-2-xhigh":
                note = join_notes(note, "LiveBench shows Claude Fable 5.2 at xhigh: its notes.json states the max-effort run scored 84.2 overall "
                                        "against 84.9 at xhigh; the weighted Overall rebuilt here rounds to the site's published value.")
            board["coverage"][mid] = cell("exact", row["overall"], row["model"], effort, note, **extra)
        elif mid == "claude-fable-5-2":
            board["coverage"][mid] = cell(
                "absent", None, None, None,
                "LiveBench has Claude Fable 5.2 at xhigh only (Overall 84.88). Its notes.json states that the max-effort run scored 84.2 overall "
                "(against 84.9 at xhigh) but publishes no row or category scores for that run, so the weighted Overall cannot be rebuilt from "
                "categories. The stated 84.2 is carried as siteNoteOverallAtMax (the owner-admitted O227 site note, SITE_NOTES_ADMITTED in "
                "valuerank/value_v3.py); E4 records it as the site-note leaf with no category scores, exactly as at v3.11.0. This coverage "
                "build marks the table-row cell absent and the site-note value separately so the decision stays visible.",
                siteNoteOverallAtMax=84.2, categories=None)
        elif roweff is None:
            # rows without effort metadata (e.g. inkling class) -- no cohort model falls here; assert
            raise AssertionError(f"{mid}: LiveBench row without effort metadata")
        else:
            board["coverage"][mid] = cell("absent", note=f"LiveBench 2.0 has {row['model']} at {roweff} only (Overall {row['overall']}); not transferred.")
    board["coverageCounts"] = counts(board)
    # site-note completeness: the only cohort max config served by the note
    board["siteNoteOverallAtMax"] = {"claude-fable-5-2": 84.2}
    return board


# ---------------------------------------------------------------- AI Coding Daily (both ways)
def aicd_values(row):
    # O236: the leaf needs all five O236 components; a blank in any of them drops the leaf (O228/O236).
    # E376/3a: the excluded sixth project column may be blank (4 of the 87 rows at this capture, two of them
    # cohort rows) -- that keeps the 80-point value with bug: None in the diagnostics.
    for col in ("laravel", "react", "python", "speed", "edge"):
        if row.get(col) in (None, ""):
            raise ValueError(f"blank {col}: the O236 leaf is dropped (O228/O236)")
    lar = float(row["laravel"]); rea = float(row["react"]); pyt = float(row["python"]); spd = float(row["speed"]); edg = float(row["edge"])
    bug = None if row.get("bug") in (None, "") else float(row["bug"])
    pen = float(str(row["penalty"]).replace("−", "-").replace(",", ""))
    # Board weights at this capture: Laravel 10, React-TS 10, Python 20, Improve-Speed 20, Edge 20 (sixth column excluded, O236).
    new80 = round(lar + rea + pyt + spd + edg, 2)
    assert new80 <= 80.0 + 1e-9
    # O228 90-point mix reconstructed at its own weights: Laravel x2 (/10 -> /20), React-TS x2, Python, Edge, Speed/2 (/20 -> /10); max 90.
    o228_90 = round(2 * lar + 2 * rea + pyt + edg + spd / 2.0, 2)
    assert o228_90 <= 90.0 + 1e-9
    return {"laravel": lar, "react": rea, "python": pyt, "speed": spd, "edge": edg, "bug": bug, "penalty": pen,
            "new80Points": new80, "new80Scaled100": round(100.0 * new80 / 80.0, 2),
            "o228Points90": o228_90, "o228Scaled100": round(100.0 * o228_90 / 90.0, 2)}


def aicd_board(bughunt_cov):
    rows = json.loads((TP / "aicd" / "leaderboard-allrows-parsed.json").read_text())
    # total identity on every row
    for r in rows:
        parts = sum(float(r[c]) for c in ("laravel", "react", "bug", "python", "speed", "edge") if r.get(c) not in (None, ""))
        pen = float(str(r["penalty"]).replace("−", "-").replace(",", ""))
        assert abs(parts + pen - float(r["total"])) <= 0.02, r["model"]
    AICD_NAME = {"GPT-6 Luna": "GPT-6-Luna", "GPT-6.1 Terra": "GPT-6.1-Terra", "GPT-6.1 Sol": "GPT-6.1-Sol",
                 "GPT-6.2 Sol": "GPT-6.2-Sol", "GPT-6.2 Astra": "GPT-6.2-Astra", "GPT-6.3 Astra": "GPT-6.3-Astra",
                 "Fable 5.2": "Fable 5.2", "Gemini 4 Neon": "Gemini 4 Neon",
                 "Opus 5.6": "Opus 5.6", "Sonnet 5.6": "Sonnet 5.6",
                 "Muse Ember 1.1": "Muse Ember 1.1", "Tencent Hy4 Flash": "Tencent Hy4 Flash"}
    AE = {"low": "Low", "medium": "Medium", "high": "High", "xhigh": "Xhigh", "max": "Max", "persistent": "Persistent"}
    aicd_cap = json.loads((TP / "aicd" / "capture.json").read_text())
    livewire_read = (TP / "aicd" / "livewire.readAt.txt").read_text().strip()
    board = {
        "key": "aicd", "name": "AI Coding Daily LLM Coding Leaderboard",
        "version": "Board as captured 2026-12-26: Total (max 100) = Laravel (10) + React-TS (10) + Python (20) + Improve-Speed (20) + "
                   "the sixth project column (20, excluded, E376) + Edge-case (4 projects, max 20), plus a consistency penalty (<= 0). "
                   "The five O236 columns bind by <thead> header text (WBS 1.5).",
        "readAt": f"{livewire_read} (Livewire all-rows); page {(TP / 'aicd' / 'leaderboard.readAt.txt').read_text().strip()}",
        "pageReadAt": (TP / "aicd" / "leaderboard.readAt.txt").read_text().strip(),
        "sourceUrl": f"https://aicodingdaily.com/leaderboard (every row: Livewire POST with hiddenOlderModelIds=[]; {len(rows)} rows)",
        "rows": len(rows),
        "boardHeader": {"maxima": {"total": 100, "laravel": 10, "react": 10, "bug": 20, "python": 20, "speed": 20, "edge": 20},
                        "edgeProjects": 4, "lastUpdate": aicd_cap["boardUpdated"],
                        "note": "Project columns at this capture, in header order: Laravel, React-TS, Python, Improve-Speed, Bug Fixing Test, "
                                "Edge-case Testing, Penalty (the board reordered its columns since the previous capture; the five O236 columns "
                                "are identical in all 73 shared rows, the sixth differs in all 73 -- E376)."},
        "leaf": {
            "computationNewBoardWeights": "Laravel + React-TS + Python + Improve-Speed + Edge-case = 80 points at the board maxima, scaled to 0-100 "
                                          "(x100/80). The board's sixth project column ('Bug Fixing Test' at this capture, 'Bug Finding Test' on 2026-12-17) "
                                          "and the consistency penalty are excluded (O236). A blank sixth column keeps the "
                                          "80-point value with a null bug diagnostic (3a/E376); a blank in any of the five O236 columns drops the leaf.",
            "computationO228": "The O228 90-point mix (Laravel 20 + React-TS 20 + Python 20 + Edge 20 + Improve-Speed 10, sixth column and penalty "
                               "excluded) reconstructed at its own weights from the new rows: 2*Laravel + 2*React-TS + Python + Edge + Speed/2, max 90, "
                               "scaled x100/90 for comparison. A row keeps the leaf only with all five O236 components (O228).",
            "decision": "Both computations are reported per cell (valueNew80Scaled100 is the cell `value`; valueO228Points90/valueO228Scaled100 beside "
                        "it), as at the previous release. The leaf in data/swe_tracks.json is the O236 80-point sum (E4 pattern).",
            "previousLeaf20261203": "Laravel + React-TS + Python + Edge-case (max 80, Improve-Speed excluded; O228 then added Improve-Speed at its "
                                    "10-point maximum for a 90-point leaf, stored in data/swe_tracks.json as 'points of 90' with the five components).",
        },
        "values": "value = the 80-point sum scaled to 0-100; components, the O228 90-point reconstruction, and diagnostics (board "
                  "total max 100, sixth project column, penalty) are stored per cell",
        "totalIdentityCheck": f"{len(rows)} of {len(rows)} rows satisfy total = six project scores + penalty within 0.02 (a blank sixth column counts as 0 in the identity)",
        "coverage": {},
    }
    for cfg in CONFIGS:
        mid = cfg["id"]; family = FAMILY[mid][0]; effort = EFFORT[mid]
        board_name = AICD_NAME[family]
        prefix = board_name + " ("
        fam_rows = [r for r in rows if r["model"].startswith(prefix)]
        hit = [r for r in fam_rows if r["model"][len(prefix):-1] == AE[effort]]
        if not hit:
            board["coverage"][mid] = cell("absent", note=join_notes(base_note(mid), near_note(
                [(f"{r['model']} [{r['harness']}, {r['tested']}]", r["total"]) for r in fam_rows], "AI Coding Daily")))
            continue
        entries = []
        for r in hit:
            assert r["tested"] <= "2026-12-26", (mid, r["tested"])  # O69 on this capture: no cohort row tested after the board date
            vals = aicd_values(r)
            vals.update({"total": float(r["total"]), "harness": r["harness"], "tested": r["tested"], "cost": r["cost"], "time": r["time"], "rank": r["rank"]})
            entries.append(vals)
        selection = None
        if len(entries) > 1:
            bug_harness = (bughunt_cov[mid].get("harness") or "")
            same = [e for e in entries if bug_harness.startswith(e["harness"])]
            if len(same) == 1:
                chosen, selection = same[0], f"E268: the row on the Bug Hunt record's harness ({bug_harness})."
            else:
                latest = max(e["tested"] for e in entries)
                dated = [e for e in entries if e["tested"] == latest]
                assert len(dated) == 1, (mid, "AICD tie-break")
                chosen, selection = dated[0], "E268: the latest test date."
            entries = [chosen] + [e for e in entries if e is not chosen]
        chosen = entries[0]
        extra = {"valueNew80Scaled100": chosen["new80Scaled100"], "valueO228Points90": chosen["o228Points90"],
                 "valueO228Scaled100": chosen["o228Scaled100"], "rows": entries}
        if selection:
            extra["selection"] = selection
        extra["components"] = {"laravel": chosen["laravel"], "react": chosen["react"], "python": chosen["python"],
                               "speed": chosen["speed"], "edge": chosen["edge"], "leafMaxNew": 80, "leafMaxO228": 90}
        extra["diagnostics"] = {"total": chosen["total"], "totalMax": 100, "bug": chosen["bug"], "penalty": chosen["penalty"],
                                "note": "The sixth project column and the consistency penalty are not in either leaf computation (O236); a blank sixth column is null here."}
        note = base_note(mid)
        board["coverage"][mid] = cell("exact", chosen["new80Scaled100"], hit[0]["model"], effort, note, **extra)
    board["coverageCounts"] = counts(board)
    return board


# ---------------------------------------------------------------- Argo-Bench
def argo_board():
    doc = json.loads((TP / "argo" / "rows.json").read_text())
    rows = doc["rows"]
    by_name = defaultdict(list)
    for r in rows:
        by_name[r["model"]].append(r)
    board = {
        "key": "argo-bench", "name": "Argo-Bench v1.4.3 (TextQL)",
        "version": "v1.4.3 (All settings view; data chunk B622PqOf.js)",
        "updated": f"{doc['boardUpdated']} ({doc.get('updatedBasis', 'board data update instant')})",
        "readAt": (TP / "argo" / "readAt.txt").read_text().strip(),
        "sourceUrl": f"https://argo-bench.com/#leaderboard (data chunk parsed as text in the capture; {doc.get('models')} models, {len(rows)} rows)",
        "metric": "mean task score out of 100 over 210 enterprise data-science tasks (O231)",
        "harness": "the benchmark's published reference agent (warehouse, sandbox and tools); the board names no other agent",
        "boardNote": "Argo-Bench runs every model at low/medium/high/extra-high only -- there is no max (or persistent) rung on this board, so a "
                     "max-effort configuration cannot have an exact Argo-Bench row (AGENTS.md, O231).",
        "coverage": {},
    }
    ARGO_NAME = {"Fable 5.2": "Claude Fable 5.2", "Opus 5.6": "Claude Opus 5.6", "Sonnet 5.6": "Claude Sonnet 5.6"}
    for cfg in CONFIGS:
        mid = cfg["id"]; family = FAMILY[mid][0]; effort = EFFORT[mid]
        name = ARGO_NAME.get(family, family)
        cands = by_name.get(name, [])
        hit = [r for r in cands if r["effort"] == effort]
        if not hit:
            if not cands:
                note = ("No Tencent Hy4 Flash row at any setting on Argo-Bench (no Tencent row on the board)." if family == "Tencent Hy4 Flash"
                        else f"No {name} row at any setting on Argo-Bench.")
            else:
                note = near_note([(f"{r['model']} {r['setting']}", r["score"]) for r in cands], "Argo-Bench")
                if effort in ("max", "persistent"):
                    note += (" Argo-Bench has no max/persistent rung (low to extra-high only); the exact configuration cannot be ranked in the "
                             "AI Coding Daily ranking on this leaf (O231).")
            board["coverage"][mid] = cell("absent", note=join_notes(base_note(mid), note))
            continue
        r = hit[0]
        extra = {"solvedShare": r.get("solved"), "costPerTaskUsd": r.get("cost"), "nTasks": r.get("n")}
        board["coverage"][mid] = cell("exact", r["score"], f"{r['model']} {r['setting']}", effort, base_note(mid), **extra)
    board["coverageCounts"] = counts(board)
    return board


# ---------------------------------------------------------------- tbench.ai (rendered reads)
def parse_rendered(path):
    doc = json.loads(Path(path).read_text())
    out = []
    for row in doc["rows"][1:]:
        if len(row) != 7:
            continue
        m = re.match(r"^(.*) \((.*)\)$", row[1])
        if not m:
            continue
        base, eff = m.group(1).strip(), m.group(2).strip().casefold()
        rate = re.match(r"([\d.]+)%\s*±\s*([\d.]+)%", row[3])
        out.append({"rank": row[0], "model": row[1], "base": base, "effort": eff,
                    "agent": row[2], "accuracy": float(rate.group(1)) if rate else None,
                    "ci95": float(rate.group(2)) if rate else None, "releaseDate": row[4],
                    "tokens": row[5], "cost": row[6]})
    return doc["scrapedAt"], out


def tbench_board():
    scraped41, rows41 = parse_rendered(TP / "tbench" / "tbench-scrape-2026-12-26.json")
    assert scraped41.startswith("2026-12-26"), scraped41
    payload = json.loads((TP / "tbench" / "rows-v41.json").read_text())
    board = {
        "key": "tbench-4", "name": "Terminal-Bench 4.1 (tbench.ai, rendered read)",
        "version": "4.1",
        "updated": "leaderboard as rendered 2026-12-26 (rebuilt from the saved rendered rows, WBS 3-0); board updated 2026-12-22T16:34:04Z",
        "readAt": scraped41,
        "sourceUrl": f"https://www.tbench.ai/?version=4.1 (rendered read rebuilt in WBS 3-0, tbench-scrape-2026-12-26.json; {len(rows41)} rendered rows)",
        "basis": "RENDERED read rebuilt from the saved rendered rows (WBS 3-0): tbench-scrape-2026-12-26.json (63 rendered rows) "
                 "supersedes the flight payload rows-v41.json (76 dict rows, evidence only). The rendered table lists one row per "
                 "model (its best effort in the default view); payload-only lower-effort rows are NOT in this read; matching below "
                 "is against the rendered rows only. This capture has no 4.0 file because the 4.0 URL serves the 4.1 board (see "
                 "versionsOffered). Version 4.0 values are never matched (AA's Index runs 4.1; terminalBench leaf).",
        "versionsOffered": {"4.1": f"rendered ({len(rows41)} rows; scrapedAt {scraped41})",
                           "4.0": "not captured: the 4.0 URL serves the 4.1 board at this capture (index-v40.html finalUrl is ?version=4.1), so no distinct 4.0 board exists to read"},
        "note": "Reference/gap-fill only: ValueRank's Terminal-Bench leaf is AA's own 4.1 run (O37); tbench.ai fills a gap only where "
                "AA lacks the value. AA's pages carry terminalBench41 for every non-stub cohort configuration, so no gap fill is "
                "needed at this cutoff except through the carried stubs' searches (see ranking-membership.md). The rendered read is "
                "reported in full so the build can audit it.",
        "rowChangesVsPayload": f"Rendered 4.1 shows {len(rows41)} rows against {len(payload.get('rows', []))} in the flight payload (rows-v41.json, evidence only). "
                               "Accuracy values agree where both exist within the WBS 3-0 tolerance (0.05 points).",
        "coverage": {},
    }
    TB_NAME = {"GPT-6 Luna": "GPT-6 Luna", "GPT-6.1 Terra": "GPT-6.1 Terra", "GPT-6.1 Sol": "GPT-6.1 Sol",
               "GPT-6.2 Sol": "GPT-6.2 Sol", "GPT-6.2 Astra": "GPT-6.2 Astra", "GPT-6.3 Astra": "GPT-6.3 Astra",
               "Fable 5.2": "Fable 5.2", "Gemini 4 Neon": "Gemini 4 Neon",
               "Opus 5.6": "Opus 5.6", "Sonnet 5.6": "Sonnet 5.6",
               "Muse Ember 1.1": "Muse Ember 1.1", "Tencent Hy4 Flash": "Hy4 Flash"}
    for cfg in CONFIGS:
        mid = cfg["id"]; family = FAMILY[mid][0]; effort = EFFORT[mid]
        base_name = TB_NAME[family]
        cands = [r for r in rows41 if r["base"] == base_name]
        hit = [r for r in cands if r["effort"] == effort]
        if hit:
            r = hit[0]
            note = base_note(mid)
            board["coverage"][mid] = cell("exact", r["accuracy"], r["model"], effort, note,
                                          agent=r["agent"], ci95=r["ci95"], date=r["releaseDate"], version="4.1", rank=r["rank"])
        else:
            if mid == "tencent-hy4-flash":
                note = ("The rendered board lists 'Hy4 Flash (none)' (11.8% \u00b1 2.8%, mini-swe-agent). Tencent Hy4 Flash is AA's high-effort "
                        "configuration (aaVariant high; AA page effort high), so the '(none)' row is not an exact match and is not transferred "
                        "(O36; a row without an effort would be at most plausible, and the base name also lacks the sponsor qualifier).")
            else:
                note = near_note([(f"{r['model']}", r["accuracy"]) for r in cands], "Terminal-Bench 4.1 (rendered)")
            board["coverage"][mid] = cell("absent", note=join_notes(base_note(mid), note))
    board["coverageCounts"] = counts(board)
    return board


# ---------------------------------------------------------------- AA leaves (for membership)
# Index v5.1.1 field tables (E367/E368/E369): frontiercode20 first (the v5.1.1 spelling; the old spelling is
# absent from the 2026-12-26 pages), automationbenchPartialScore only, and frontierPhysics (AA field
# frontierphysics) under its new key -- CritPt stays raw and unscored, never read here.
FRACTION_FIELDS = {"frontierCode": "frontiercode20", "gdpPdf": "gdpPdfAllPass", "automationBench": "automationbenchPartialScore",
                   "hle": "hleDiamond", "tbScience": "terminalBenchScience", "frontierPhysics": "frontierphysics"}
AA_LEAF_KEYS = ["frontierCode", "terminalBench", "gdpPdf", "automationBench", "omniscience", "hle", "tbScience", "frontierPhysics"]


def aa_coverage():
    cov = {}
    for cfg in CONFIGS:
        mid = cfg["id"]; page = PAGES[mid]
        vals = {}
        for leaf, field in FRACTION_FIELDS.items():
            if page.get(field) is not None:
                vals[leaf] = page[field]
        if page.get("terminalBench41") is not None:
            vals["terminalBench"] = page["terminalBench41"]
        if page.get("omniscience") is not None:
            vals["omniscience"] = page["omniscience"]
        cov[mid] = {"aaSlug": page.get("slug"), "values": vals,
                    "missing": [k for k in AA_LEAF_KEYS if k not in vals],
                    "source": f"https://artificialanalysis.ai/models/{page.get('slug')} (AA page captured {pages_doc.get('capturedAt', '2026-12-26')}, aa-pages.json, Index v5.1.1)"}
    return cov


TRACKS = {
    "common": ("ValueRank ranking", ["frontierCode", "terminalBench", "bugHunt", "vulcanBench", "gdpPdf", "automationBench", "omniscience", "hle", "tbScience", "frontierPhysics"]),
    "max": ("Frontier Leaders ranking", ["frontierCode", "terminalBench", "bugHunt", "livebench2Overall", "vulcanBench", "gdpPdf", "automationBench", "omniscience", "hle", "tbScience", "frontierPhysics"]),
    "aicd": ("AI Coding Daily ranking", ["frontierCode", "terminalBench", "bugHunt", "aiCodingDaily", "vulcanBench", "gdpPdf", "automationBench", "argoBench", "omniscience", "hle", "tbScience", "frontierPhysics"]),
}
LEAF_BOARD = {"bugHunt": "bug-hunt", "vulcanBench": "vulcan-bench", "livebench2Overall": "livebench2-overall",
              "aiCodingDaily": "aicd", "argoBench": "argo-bench"}


def main():
    bug = bughunt_board()
    vul = vulcan_board()
    live = livebench_board()
    aicd = aicd_board(bug["coverage"])
    argo = argo_board()
    tb = tbench_board()
    aa_cov = aa_coverage()
    boards = [bug, vul, live, aicd, argo, tb]
    by_key = {b["key"]: b for b in boards}

    def leaf_present(mid, leaf):
        if leaf in AA_LEAF_KEYS:
            return leaf not in aa_cov[mid]["missing"]
        if leaf == "livebench2Overall" and mid == "claude-fable-5-2":
            # O227 site note counts as the leaf (E4 records it as a site-note record); counted present with the note disclosed.
            return True
        b = by_key[LEAF_BOARD[leaf]]
        return b["coverage"][mid]["status"] == "exact"

    def missing_for(mid, track):
        return [lf for lf in TRACKS[track][1] if not leaf_present(mid, lf)]

    bughunt_rows_all = json.loads((TP / "bughunt" / "rows.json").read_text())["rows"]
    aicd_rows_all = json.loads((TP / "aicd" / "leaderboard-allrows-parsed.json").read_text())

    # leaf-search requirement: union of missing leaves across the three rankings at this cutoff
    required = []
    for cfg in CONFIGS:
        mid = cfg["id"]
        miss_union = sorted({lf for t in TRACKS for lf in missing_for(mid, t)})
        # claude-fable-5-2 livebench is present via the O227 site note: exclude it from required searches
        if mid == "claude-fable-5-2" and "livebench2Overall" in miss_union:
            miss_union.remove("livebench2Overall")
        required.append({"modelId": mid, "displayName": cfg["displayName"], "chartTier": cfg["chartTier"],
                         "effort": EFFORT[mid], "missingByRanking": {t: missing_for(mid, t) for t in TRACKS},
                         "missingUnion": miss_union})
    incomplete = [r for r in required if r["missingUnion"]]

    aa_captured = pages_doc.get("capturedAt", "2026-12-26")
    doc = {
        "schema": "valuerank-coverage/2026-12-27 (WBS 3a build_coverage.py; 2026-12-03 shape kept, extended with vulcan-bench and argo-bench boards)",
        "capturedAt": f"{aa_captured} (AA pages, Index v5.1.1); third-party boards read 2026-12-26T23:21:45Z..23:22:18Z plus rendered tbench.ai scrapedAt {tb['readAt']}",
        "readAt": {b["key"]: b.get("readAt") for b in boards},
        "cutoff": "release cutoff is fixed by the scores build (O65); this coverage is built for the planned cutoff 2026-12-31 UTC, so the 2026-12-27 leaf searches sit within 7 days (O36; check_leaf_searches at 2026-12-31 is the acceptance check)",
        "previousCutoff": "the previous release's coverage file (38 configurations), in the December Ember 1.1 admission folder",
        "cohort": f"research/2026-12-27-refresh/aa/cohort.json (41 configurations: 17 frontier, 11 near, 13 retained; sha256 {COHORT_SHA256})",
        "retained": [c["id"] for c in CONFIGS if c["chartTier"] == "retained"],
        "statusRule": "exact = source row names the same model version and the same reasoning effort as the AA configuration; plausible = "
                      "same model, effort not confirmable (no cohort cell is plausible at this cutoff: every non-exact cell is absent with the "
                      "reason in its note); absent = no exact row (schema word kept from 2026-12-03). No value is transferred across efforts or "
                      "versions (O8/O36). Harness rules as before (E206 Bug Hunt largest-sample; E268 AICD single-row selection). "
                      "Terminal-Bench coverage is the rendered tbench.ai 4.1 read (gap-fill reference; the leaf itself is AA's run, O37, and "
                      "AA carries it for every non-stub configuration). The five E370 carried stubs publish no AA-sourced leaf: every AA leaf "
                      "is missing for them and each missing pair carries its own AA-leaf search (3a).",
        "laterRowCheck": f"Newest Bug Hunt row dated {max(r['date'] for r in bughunt_rows_all)}; AI Coding Daily newest tested "
                         f"{max(r['tested'] for r in aicd_rows_all if r.get('tested'))}; tbench.ai board updated 2026-12-22; LiveBench 20261106 "
                         "re-read 2026-12-26 with an identical table (Last-Modified 2026-12-22T20:53:18Z). The build re-checks O60/O69 against the release cutoff instant.",
        "aaLeaves": aa_cov,
        "benchmarks": boards,
        "membership": {"tracks": {t_: {"label": TRACKS[t_][0], "leaves": TRACKS[t_][1]} for t_ in TRACKS},
                       "perConfiguration": required,
                       "completeByRanking": {t_: [r["modelId"] for r in required if not r["missingByRanking"][t_]] for t_ in TRACKS},
                       "incomplete": incomplete},
        "counts": {b["key"]: b["coverageCounts"] for b in boards},
        "aaMissingCounts": {k: sum(1 for c in aa_cov.values() if k in c["missing"]) for k in AA_LEAF_KEYS},
    }
    aicd_board_doc = next(b for b in boards if b["key"] == "aicd")
    aicd_board_doc["totalIdentityCheck"] = (f"{aicd_board_doc['rows']} of {aicd_board_doc['rows']} rows satisfy total = "
                                            "six project scores + penalty within 0.02 (a blank sixth column counts as 0 in the identity)")
    (HERE / "coverage-2026-12-27.json").write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")

    # ---- leaf-searches.json (supplements shape: {"searches": [...]}) ----
    searches = build_leaf_searches(by_key, aa_cov, required)
    (HERE / "leaf-searches.json").write_text(json.dumps({"searches": searches}, indent=2, ensure_ascii=False) + "\n")

    print(f"cohort 41 (17 frontier / 11 near / 13 retained); AA missing per leaf: {doc['aaMissingCounts']}")
    for b in boards:
        print(f"{b['key']:22} exact={b['coverageCounts']['exact']:2} plausible={b['coverageCounts']['plausible']} absent={b['coverageCounts']['absent']:2}")
    print(f"complete: ValueRank={len(doc['membership']['completeByRanking']['common'])} FrontierLeaders={len(doc['membership']['completeByRanking']['max'])} AICD={len(doc['membership']['completeByRanking']['aicd'])}")
    print(f"incomplete configurations (union): {len(incomplete)}; leaf-search entries: {len(searches)}")
    for r in incomplete:
        print(f"  {r['modelId']}: union={r['missingUnion']} VR={r['missingByRanking']['common']} FL={r['missingByRanking']['max']} AICD={r['missingByRanking']['aicd']}")


# ---------------------------------------------------------------- leaf searches (O36/O38 + I28)
BOARD_SOURCE = {
    "bugHunt": ("https://bughunt.productcompass.pm/data/benchmark.json and the owner's results at commit f74fd0b (updated 2026-12-25, read 2026-12-26)",
                "research/2026-12-27-refresh/third-party/bughunt/rows.json (278 runs)"),
    "vulcanBench": ("https://vulcanbench.com/leaderboard.html (Frontier v4; the suite was archived on 2026-12-05, page Updated 2026-12-15): every row of "
                    "assets/data/swe-v4-board.csv (106 rows), read 2026-12-26",
                    "research/2026-12-27-refresh/third-party/vulcan/rows.json and swe-v4-board.csv"),
    "livebench2Overall": ("https://livebench.ai/data/20261106/table.csv (release 20261106, O211 pin kept; re-read 2026-12-26, table byte-identical), read 2026-12-26",
                          "research/2026-12-27-refresh/third-party/livebench/rows.json (rowsByRelease[20261106])"),
    "aiCodingDaily": ("https://aicodingdaily.com/leaderboard (every row: Livewire update with hiddenOlderModelIds=[], 87 rows; Last update December 26th, 2026), read 2026-12-26",
                      "research/2026-12-27-refresh/third-party/aicd/leaderboard-allrows-parsed.json"),
    "argoBench": ("https://argo-bench.com/#leaderboard, All settings view (v1.4.3, board data update instant 2026-12-22T12:02:23+00:00): every row of the data chunk B622PqOf.js (29 models, 98 rows), read 2026-12-26",
                  "research/2026-12-27-refresh/third-party/argo/rows.json"),
    "terminalBench": ("https://www.tbench.ai/?version=4.1 rendered 2026-12-26 (63 rendered rows, rebuilt in WBS 3-0)",
                      "research/2026-12-27-refresh/third-party/tbench/tbench-scrape-2026-12-26.json"),
}
AA_LEAF_SOURCE = {
    "frontierCode": ("AA's FrontierCode 2.0 field (frontiercode20) is absent: the stub page publishes no FrontierCode 2.0 value (E370)",
                     "https://artificialanalysis.ai/models/{slug} (stub page: no metrics; carried under O145; re-read 2026-12-26)"),
    "terminalBench": ("AA's Terminal-Bench 4.1 field (terminalBench41) is absent: the stub page publishes no Terminal-Bench value (E370)",
                      "https://artificialanalysis.ai/models/{slug} (stub page: no metrics; carried under O145; re-read 2026-12-26)"),
    "gdpPdf": ("AA's GDP.pdf field (gdpPdfAllPass) is absent: the stub page publishes no GDP.pdf value (E370)",
               "https://artificialanalysis.ai/models/{slug} (stub page: no metrics; carried under O145; re-read 2026-12-26)"),
    "automationBench": ("AA's AutomationBench-AA v1.5 field (automationbenchPartialScore) is absent: the stub page publishes no AutomationBench value (E370)",
                       "https://artificialanalysis.ai/models/{slug} (stub page: no metrics; carried under O145; re-read 2026-12-26)"),
    "omniscience": ("AA's Omniscience field is absent: the stub page publishes no Omniscience value (E370)",
                    "https://artificialanalysis.ai/models/{slug} (stub page: no metrics; carried under O145; re-read 2026-12-26)"),
    "hle": ("AA's HLE-Diamond field (hleDiamond) is absent: the stub page publishes no HLE-Diamond value (E370)",
            "https://artificialanalysis.ai/models/{slug} (stub page: no metrics; carried under O145; re-read 2026-12-26)"),
    "tbScience": ("AA's Terminal-Bench-Science field (terminalBenchScience) is absent: the stub page publishes no Terminal-Bench-Science value (E370)",
                  "https://artificialanalysis.ai/models/{slug} (stub page: no metrics; carried under O145; re-read 2026-12-26)"),
    "frontierPhysics": ("AA's FrontierPhysics field (frontierphysics) is absent: the stub page publishes no FrontierPhysics value (E370)",
                        "https://artificialanalysis.ai/models/{slug} (stub page: no metrics; carried under O145; re-read 2026-12-26)"),
}
AA_BOARD_URL = {
    "frontierCode": "https://artificialanalysis.ai/models/{slug}",
    "terminalBench": "https://www.tbench.ai/?version=4.1",
    "gdpPdf": "https://artificialanalysis.ai/models/{slug}",
    "automationBench": "https://artificialanalysis.ai/models/{slug}",
    "omniscience": "https://artificialanalysis.ai/models/{slug}",
    "hle": "https://artificialanalysis.ai/models/{slug}",
    "tbScience": "https://artificialanalysis.ai/models/{slug}",
    "frontierPhysics": "https://artificialanalysis.ai/models/{slug}",
}
LEAF_LABEL = {"bugHunt": "Bug Hunt Bench", "vulcanBench": "VulcanBench Frontier v4 (archived)", "livebench2Overall": "LiveBench 2.0 Overall (release 20261106)",
              "aiCodingDaily": "AI Coding Daily", "argoBench": "Argo-Bench v1.4.3 (TextQL)", "terminalBench": "Terminal-Bench 4.1",
              "frontierCode": "FrontierCode 2.0 (AA run)", "gdpPdf": "GDP.pdf (AA)", "automationBench": "AutomationBench-AA v1.5 (AA run)",
              "omniscience": "AA-Omniscience (AA run)", "hle": "HLE-Diamond (AA run)", "tbScience": "Terminal-Bench-Science (AA run)",
              "frontierPhysics": "FrontierPhysics (AA run)"}
FAMILY_DISPLAY = {"GPT-6 Luna": "GPT-6 Luna", "GPT-6.1 Terra": "GPT-6.1 Terra", "GPT-6.1 Sol": "GPT-6.1 Sol",
                  "GPT-6.2 Sol": "GPT-6.2 Sol", "GPT-6.2 Astra": "GPT-6.2 Astra", "GPT-6.3 Astra": "GPT-6.3 Astra",
                  "Fable 5.2": "Claude Fable 5.2", "Gemini 4 Neon": "Gemini 4 Neon",
                  "Opus 5.6": "Claude Opus 5.6", "Sonnet 5.6": "Claude Sonnet 5.6",
                  "Muse Ember 1.1": "Muse Ember 1.1", "Tencent Hy4 Flash": "Tencent Hy4 Flash"}
OW_RECORD = "research/2026-12-27-refresh/coverage/open-web-search.md"


def open_web_queries(fam_display, leaf_label):
    board_short = {"Bug Hunt Bench": "Bug Hunt Bench", "VulcanBench Frontier v4 (archived)": "VulcanBench",
                   "LiveBench 2.0 Overall (release 20261106)": "LiveBench",
                   "AI Coding Daily": "AI Coding Daily leaderboard", "Argo-Bench v1.4.3 (TextQL)": "Argo-Bench",
                   "Terminal-Bench 4.1": "Terminal-Bench tbench.ai",
                   "FrontierCode 2.0 (AA run)": "Artificial Analysis FrontierCode",
                   "GDP.pdf (AA)": "Artificial Analysis GDP.pdf",
                   "AutomationBench-AA v1.5 (AA run)": "Artificial Analysis AutomationBench",
                   "AA-Omniscience (AA run)": "Artificial Analysis Omniscience",
                   "HLE-Diamond (AA run)": "Artificial Analysis HLE",
                   "Terminal-Bench-Science (AA run)": "Artificial Analysis Terminal-Bench-Science",
                   "FrontierPhysics (AA run)": "Artificial Analysis FrontierPhysics"}[leaf_label]
    return [
        f'"{fam_display}" {board_short} benchmark',
        f'"{fam_display}" {board_short} score results',
        f'"{fam_display}" site:vulcanbench.com OR site:bughunt.productcompass.pm OR site:livebench.ai OR site:aicodingdaily.com OR site:argo-bench.com OR site:tbench.ai',
    ]


def build_leaf_searches(by_key, aa_cov, required):
    out = []
    for req in required:
        mid = req["modelId"]
        for leaf in req["missingUnion"]:
            fam = FAMILY_DISPLAY[FAMILY[mid][0]]
            if leaf in AA_LEAF_KEYS:
                # AA-leaf search path (3a, E282 precedent): E370 carried stubs publish no AA-sourced leaf.
                # Board-leaf shape (sources, notes, openWeb with resolved candidates), bypassing both the
                # LEAF_BOARD lookup and the board-cell lookup; terminalBench excepted from the dict claim
                # (it has tbench entries and AA reuses them).
                slug = aa_cov[mid]["aaSlug"]
                src1, src2_tmpl = AA_LEAF_SOURCE[leaf]
                src2 = src2_tmpl.format(slug=slug)
                sources = [src1, src2,
                           "Open-web discovery step (I28): see open-web-search.md (recorded queries and resolved candidates)"]
                notes = (f"The AA page for {fam} ({EFFORT[mid]}) is a carried stub (E370): it publishes no {LEAF_LABEL[leaf]} value, "
                         f"re-read 2026-12-26 with no metrics. Nothing is transferred across efforts or versions (O36); the Dec-17 "
                         "values on the earlier page are not carried forward (beyond the 7-day one-state rule, E370). "
                         "The open-web step (I28) found no other publisher of this benchmark for the exact configuration "
                         "(every candidate resolved in open-web-search.md).")
                board_url = AA_BOARD_URL[leaf].format(slug=slug)
                if leaf == "terminalBench":
                    board_url = "https://www.tbench.ai/?version=4.1"
                candidates = [{"url": board_url, "publisher": board_url.split("/")[2], "published": "2026-12-26",
                               "reports": f"the source itself, read 2026-12-26: the stub page publishes no {LEAF_LABEL[leaf]} value for {fam} ({EFFORT[mid]})",
                               "resolution": "reject",
                               "reason": f"not the exact configuration: no {LEAF_LABEL[leaf]} value on the stub page as read 2026-12-26; values at other efforts or from the earlier capture are not transferred (O36, E370)"}]
                if leaf == "terminalBench":
                    candidates.append({"url": "https://www.tbench.ai/?version=4.1", "publisher": "tbench.ai", "published": "2026-12-22",
                                       "reports": "tbench.ai rendered board (63 rows)",
                                       "resolution": "reject",
                                       "reason": "the rendered board lists one best-effort row per model and carries no exact-configuration row for this stub; AA's own run is the leaf (O37) and the stub publishes none"})
                if leaf == "frontierCode":
                    candidates.append({"url": "https://cognition.com/data/frontier-code-2.0/data.json", "publisher": "Cognition (FrontierCode's author)", "published": "2026-12-25",
                                       "reports": "Cognition FrontierCode 2.0 board (exact model and effort)",
                                       "resolution": "reject",
                                       "reason": "Cognition publishes this exact configuration's FrontierCode 2.0 score, recorded as the O153 supplement in data/leaf_evidence.json (3d), not as an open-web candidate here; the AA-run leaf remains absent (E370)"})
                out.append({
                    "modelId": mid, "leaf": leaf, "searchedOn": SEARCHED_ON, "result": "not found",
                    "searchKind": "O36/O38 leaf search (WBS 3a, 2026-12-26 capture; AA-leaf path for the E370 carried stubs)",
                    "sources": sources, "notes": notes,
                    "openWeb": {"searchedOn": SEARCHED_ON, "record": OW_RECORD,
                                "queries": open_web_queries(fam, LEAF_LABEL[leaf]), "candidates": candidates},
                })
                continue
            board_key = LEAF_BOARD[leaf]
            cellv = by_key[board_key]["coverage"][mid]
            src1, src2 = BOARD_SOURCE[leaf]
            # model-own-pages step: the AA page (every model) is its own page; plus the provider/board pages already read.
            sources = [src1, src2,
                       f"https://artificialanalysis.ai/models/{aa_cov[mid]['aaSlug']} (model page captured 2026-12-26; the AA pages carry no {LEAF_LABEL[leaf]} value; carried stubs publish none)",
                       "Open-web discovery step (I28): see open-web-search.md (recorded queries and resolved candidates)"]
            note = cellv.get("note") or ""
            notes = (f"The {LEAF_LABEL[leaf]} board was re-read in full on 2026-12-26 (capture) and searched for the exact "
                     f"configuration ({fam}, effort {EFFORT[mid]}): no exact row. " + note.strip()
                     + " Nothing is transferred across efforts or versions (O36). The model's own AA page carries no such value; "
                       "the open-web step (I28) found no other publisher of this benchmark for the exact configuration (every candidate resolved in open-web-search.md).")
            candidates = []
            # Deterministic resolved candidates (checked against the boards read 2026-12-26).
            board_url = {"bugHunt": "https://bughunt.productcompass.pm/data/benchmark.json",
                         "vulcanBench": "https://vulcanbench.com/leaderboard.html",
                         "livebench2Overall": "https://livebench.ai/data/20261106/table.csv",
                         "aiCodingDaily": "https://aicodingdaily.com/leaderboard",
                         "argoBench": "https://argo-bench.com/#leaderboard",
                         "terminalBench": "https://www.tbench.ai/?version=4.1"}[leaf]
            candidates.append({"url": board_url, "publisher": board_url.split("/")[2], "published": "2026-12-26",
                               "reports": f"the board itself, read in full 2026-12-26: no exact-configuration row for {fam} ({EFFORT[mid]})",
                               "resolution": "reject",
                               "reason": f"not the exact configuration: no row at effort {EFFORT[mid]} for {fam} on the board as read 2026-12-26; rows at other efforts are not transferred (O36)"})
            if leaf == "vulcanBench":
                candidates.append({"url": "https://vulcanbench.com/leaderboard.html", "publisher": "vulcanbench.com", "published": "2026-12-15",
                                   "reports": "Frontier v5 board (draft, top-effort only)",
                                   "resolution": "reject",
                                   "reason": "the v5 board is draft data at top effort only and is not the v4 leaf (O230); no v4 row exists for this configuration"})
            if leaf == "livebench2Overall" and EFFORT[mid] != "max" and FAMILY[mid][1] in ("gpt-6.3-astra", "muse-ember-1.1", "gpt-6.2-astra", "gpt-6.1-sol", "gpt-6.2-sol", "claude-opus-5.5"):
                candidates.append({"url": "https://livebench.ai/data/20261106/table.csv", "publisher": "livebench.ai", "published": "2026-11-06",
                                   "reports": f"{FAMILY[mid][1]} (max) row of release 20261106",
                                   "resolution": "reject",
                                   "reason": "the row is at max effort only; this configuration is at another effort and nothing is transferred (O36)"})
            if leaf == "bugHunt" and FAMILY[mid][0] == "Tencent Hy4 Flash":
                candidates.append({"url": "https://bughunt.productcompass.pm/data/benchmark.json", "publisher": "bughunt.productcompass.pm", "published": "2026-12-25",
                                   "reports": "Hy4 Preview (default effort) row",
                                   "resolution": "reject",
                                   "reason": "a different model (Hy4 Preview, default effort) from Tencent Hy4 Flash at high; no value moves across models or efforts (O36)"})
            if leaf == "argoBench" and EFFORT[mid] == "max":
                candidates.append({"url": "https://argo-bench.com/#leaderboard", "publisher": "argo-bench.com", "published": "2026-12-22",
                                   "reports": f"{fam} rungs at low/medium/high/extra-high",
                                   "resolution": "reject",
                                   "reason": "the board has no max rung; this configuration is at max and the extra-high rung is not transferred (O36, O231)"})
            out.append({
                "modelId": mid, "leaf": leaf, "searchedOn": SEARCHED_ON, "result": "not found",
                "searchKind": "O36/O38 leaf search (WBS 3a, 2026-12-26 capture)",
                "sources": sources, "notes": notes,
                "openWeb": {"searchedOn": SEARCHED_ON, "record": OW_RECORD,
                            "queries": open_web_queries(fam, LEAF_LABEL[leaf]), "candidates": candidates},
            })
    return out


if __name__ == "__main__":
    main()
