"""Third-party board coverage for the 31-configuration cohort of the 2026-12-03 re-capture (owner decision O223).

Adapted from research/2026-11-26-recapture/third-party/build_coverage.py (the 45-configuration read of 2026-11-26), which
followed the 2026-11-01, 2026-10-30 and 2026-10-25 reads. It re-reads every board a ranking uses (O68: the cutoff moved, so
every board is re-read, a changed board in full): Bug Hunt Bench, Vals Vibe Code Bench v1.1.1 (the leaf; v1.1 is archived and
kept as predecessorReference) and Code Migration v1.1 (reference: O221 dropped it from the max-effort ranking), LiveBench 2.0
(release 20261106 stays pinned, O211), AI Coding Daily (every row, hidden older rows included), the tbench.ai Terminal-Bench
4.1 leaderboard and, as a cross-check source (E234), Cognition's FrontierCode 2.0 leaderboard. The cohort is ../cohort.json
(31 configurations: 20 frontier, 11 near, 0 retained; the 2026-11-26 cohort less its 14 retained configurations, O145).

Leaves as decided on 2026-11-26: the AI Coding Daily value is Laravel + React-TS + Python + Edge-case (max 80; Bug Finding, the
consistency penalty and, since the board added it, Improve-Speed are not in it; a row without Python is absent), and the Vals
Vibe Code Bench leaf is v1.1.1 (v1.1 values are only in predecessorReference).

Matching is exact configuration only (O36): the source row must name the same model version and the same reasoning effort
as the AA configuration; no value moves across efforts or versions; a row without an effort is plausible, not exact.

    python3 -I research/2026-12-03-recapture/third-party/build_coverage.py

Writes next to this file: coverage-2026-12-03.json (Bug Hunt, LiveBench 2.0 Overall, AI Coding Daily, tbench.ai),
vals-catalogue-2026-12-03.json (Vals) and cognition/frontiercode-2.0-2026-12-03.json (Cognition cross-check board).
Prints exact / plausible / absent counts per board ("absent" is the schema's word for "no exact match, reason recorded").
Each board carries valueChangesSince20261126: the cohort ids whose cell status or value differs from the 2026-11-26 file.
"""

from __future__ import annotations

import csv
import hashlib
import html
import json
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parents[1] / "2026-11-26-recapture" / "third-party"
TB40_2026_11_01 = HERE.parents[1] / "2026-11-01-recapture" / "third-party" / "tbench" / "tb4-rows-parsed-2026-11-01.json"
CHART_CAPTURE = HERE.parent / "chart-capture.json"
CUTOFF = json.loads(CHART_CAPTURE.read_text())["capturedAt"]  # the new chart capture instant (../chart-capture.json capturedAt)
if CUTOFF != "2026-12-03T02:59:02Z":
    raise ValueError(f"../chart-capture.json capturedAt is {CUTOFF}, not the 2026-12-03T02:59:02Z this read was checked against; review")
PREVIOUS_CUTOFF = "2026-11-26T02:18:20Z"  # the 2026-11-26 chart capture
PREVIOUS_TAG, TAG = "20261126", "20261203"
LIVEBENCH_RELEASE = "20261106"  # owner decision O211 (unchanged; earlier pin 20261025, O139)
EARLIER_LIVEBENCH_RELEASE = "20261025"  # the O139 pin, kept for previousPinOverall as on 2026-11-26

FALLBACK_NOTE = ("AA's pages name this configuration '(<Effort>, Default Fallback)' (its chart label shows only the effort); the "
                 "source has no fallback qualifier (as on 2026-10-25, 2026-11-01 and 2026-11-26).")

# id: (family, effort). The ids are those of ../cohort.json (dotted GPT-6.1/6.2 versions, as in the 2026-11-26 coverage file).
COHORT = {
    "gpt-6-luna-low": ("luna", "low"), "gpt-6-luna-medium": ("luna", "medium"), "gpt-6-luna-high": ("luna", "high"),
    "gpt-6-luna-xhigh": ("luna", "xhigh"),
    "claude-haiku-5-5-low": ("haiku", "low"), "claude-haiku-5-5-medium": ("haiku", "medium"), "claude-haiku-5-5": ("haiku", "xhigh"),
    "muse-ember-xhigh": ("ember", "xhigh"), "muse-ember": ("ember", "max"),
    "gpt-6.1-terra-medium": ("terra", "medium"), "gpt-6.1-terra-high": ("terra", "high"), "gpt-6.1-terra-xhigh": ("terra", "xhigh"),
    "gpt-6.1-sol-medium": ("sol61", "medium"), "gpt-6.1-sol": ("sol61", "max"),
    "gpt-6.2-sol-low": ("sol62", "low"), "gpt-6.2-sol-medium": ("sol62", "medium"), "gpt-6.2-sol-high": ("sol62", "high"),
    "gpt-6.2-sol-xhigh": ("sol62", "xhigh"), "gpt-6.2-sol": ("sol62", "max"),
    "gpt-6.2-astra-medium": ("astra62", "medium"), "gpt-6.2-astra-high": ("astra62", "high"),
    "gpt-6.2-astra-xhigh": ("astra62", "xhigh"), "gpt-6.2-astra": ("astra62", "max"),
    "claude-fable-5-2-high": ("fable", "high"), "claude-fable-5-2-xhigh": ("fable", "xhigh"), "claude-fable-5-2": ("fable", "max"),
    "gemini-4-neon-medium": ("neon", "medium"), "gemini-4-neon-high": ("neon", "high"), "gemini-4-neon": ("neon", "xhigh"),
    "gemini-4-carbon": ("carbon", "high"),
    "claude-opus-5-5": ("opus", "max"),
}
FALLBACK = {"claude-opus-5-5", "claude-fable-5-2-high", "claude-fable-5-2-xhigh", "claude-fable-5-2"}


def load_cohort() -> list[dict]:
    """../cohort.json; stops if its ids, order source or effort labels disagree with COHORT."""
    path = HERE.parent / "cohort.json"
    configurations = json.loads(path.read_text())["configurations"]
    if {c["id"] for c in configurations} != set(COHORT) or len(configurations) != len(COHORT):
        raise ValueError(f"{path} does not match this script's COHORT: {sorted(set(c['id'] for c in configurations) ^ set(COHORT))}")
    tiers = {tier: sum(1 for c in configurations if c["chartTier"] == tier) for tier in ("frontier", "near", "retained")}
    if tiers != {"frontier": 20, "near": 11, "retained": 0}:
        raise ValueError(f"cohort tiers {tiers}, expected 20 frontier, 11 near, 0 retained")
    ordered = {c["id"]: COHORT[c["id"]] for c in configurations}  # coverage follows the cohort file's order
    COHORT.clear()
    COHORT.update(ordered)
    for c in configurations:
        match = re.search(r"\((\w+)\)$", c["displayName"])
        effort = COHORT[c["id"]][1]
        if (match.group(1) if match else None) != effort:
            raise ValueError(f"{c['id']}: display name '{c['displayName']}' disagrees with effort {effort}")
    return configurations


CONFIGURATIONS = load_cohort()
COHORT_SHA256 = hashlib.sha256((HERE.parent / "cohort.json").read_bytes()).hexdigest()


BUGHUNT = {"luna": "GPT-6 Luna", "haiku": "Haiku 5.5", "ember": "Muse Ember", "terra": "GPT-6.1 Terra", "sol61": "GPT-6.1 Sol",
           "sol62": "GPT-6.2 Sol", "astra62": "GPT-6.2 Astra", "fable": "Fable 5.2", "neon": "Gemini 4 Neon",
           "carbon": "Gemini 4 Carbon", "opus": "Opus 5.5"}
# E206: the owner's largest-sample current mean at the exact effort over every harness; a tie at the largest sample is
# broken only by a recorded selection reason (else the build stops).
BUGHUNT_SELECTION: dict[str, tuple[str, str]] = {}
VALS_NEON_KEY = "google/cobalt-c-high-1p00"  # Vals' JSON key for the row its pages label "Gemini 4 Neon" (checked in vals())
VALS = {"luna": "openai/gpt-6-luna", "haiku": "anthropic/claude-haiku-5-5", "ember": "meta/muse-ember",
        "terra": "openai/gpt-6.1-terra", "sol61": "openai/gpt-6.1-sol", "sol62": "openai/gpt-6.2-sol",
        "astra62": "openai/gpt-6.2-astra", "fable": "anthropic/claude-fable-5-2",
        "neon": VALS_NEON_KEY, "carbon": "google/gemini-4-carbon", "opus": "anthropic/claude-opus-5-5"}
LIVEBENCH = {"luna": "gpt-6-luna", "haiku": "claude-haiku-5.5", "ember": "muse-ember", "terra": "gpt-6.1-terra", "sol61": "gpt-6.1-sol",
             "sol62": "gpt-6.2-sol", "astra62": "gpt-6.2-astra", "fable": "claude-fable-5.2",
             "neon": "gemini-4-neon", "carbon": "gemini-4-carbon", "opus": "claude-opus-5.5"}
AICD = {"luna": "GPT-6-Luna", "haiku": "Haiku 5.5", "ember": "Muse Ember 1.0", "terra": "GPT-6.1-Terra", "sol61": "GPT-6.1-Sol",
        "sol62": "GPT-6.2-Sol", "astra62": "GPT-6.2-Astra", "fable": "Fable 5.2",
        "neon": "Gemini 4 Neon", "carbon": "Gemini 4 Carbon", "opus": "Opus 5.5"}
TBENCH = {"luna": "GPT-6 Luna", "haiku": "Haiku 5.5", "ember": "Muse Ember", "terra": "GPT-6.1 Terra", "sol61": "GPT-6.1 Sol",
          "sol62": "GPT-6.2 Sol", "astra62": "GPT-6.2 Astra", "fable": "Fable 5.2",
          "neon": "Gemini 4 Neon", "carbon": "Gemini 4 Carbon", "opus": "Opus 5.5"}
COGNITION = {"luna": "GPT-6 Luna", "haiku": "Claude Haiku 5.5", "ember": None, "terra": None, "sol61": "GPT-6.1 Sol",
             "sol62": "GPT-6.2 Sol", "astra62": "GPT-6.2 Astra", "fable": "Claude Fable 5.2",
             "neon": "Gemini 4 Neon", "carbon": "Gemini 4 Carbon", "opus": "Claude Opus 5.5"}
AICD_EFFORT = {"Low": "low", "Medium": "medium", "High": "high", "Xhigh": "xhigh", "Max": "max"}

READ = {name: (HERE / path).read_text().strip() for name, path in {
    "bughunt": "bughunt/readAt.txt", "bughuntClone": "bughunt/clone.readAt.txt",
    "vibe-code": "vals/vibe-code.readAt.txt", "code-migration-v1-1": "vals/code-migration-v1-1.readAt.txt",
    "vibe-code-v1-1-1": "vals/vibe-code-v1-1-1.readAt.txt", "livebench": "livebench/readAt.txt", "aicd": "aicd/livewire.readAt.txt",
    "aicdPage": "aicd/leaderboard.readAt.txt", "cognition": "cognition/data.readAt.txt", "cognitionPage": "cognition/readAt.txt"}.items()}
TBENCH_SCRAPE = json.loads((HERE / "tbench" / "tbench-scrape-2026-12-03.json").read_text())
READ["tbench"] = TBENCH_SCRAPE["scrapedAt"]
BUGHUNT_COMMIT = next((HERE / "bughunt").glob("combined-*.csv")).stem.split("-", 1)[1]


def fixed1(x: float) -> float:
    """The page's JS (100*x).toFixed(1): the double's exact value rounded half up (ties go to the larger n)."""
    return float(Decimal(100 * x).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def cell(status, value=None, label=None, effort=None, note=None, **extra):
    return {"status": status, "value": value, "sourceLabel": label, "effort": effort, "note": note, **extra}


def join_notes(*notes) -> str | None:
    text = " ".join(note for note in notes if note)
    return text or None


def base_note(model_id: str) -> str | None:
    return FALLBACK_NOTE if model_id in FALLBACK else None


def near_note(rows: list[tuple[str, object]], what: str) -> str:
    return (f"Non-matching rows at other efforts: " + "; ".join(f"{label} = {value}" for label, value in rows) + "." if rows
            else f"No {what} row for this model at any effort.")


def previous_values(path: Path, key_field: str) -> dict:
    document = json.loads(path.read_text())
    return {board[key_field]: {model_id: (c.get("status"), c.get("value")) for model_id, c in board["coverage"].items()}
            for board in document["benchmarks"]}


PREVIOUS_OTHER = previous_values(PREVIOUS / "coverage-2026-11-26.json", "key")
PREVIOUS_VALS = previous_values(PREVIOUS / "vals-catalogue-2026-11-26.json", "slug")


def annotate(board: dict, key: str, previous: dict) -> dict:
    """Per-board change record against the 2026-11-26 read (same cohort ids; every 2026-12-03 id was in that cohort)."""
    old = previous.get(key, {})
    changed, new_configurations = {}, []
    for model_id, c in board["coverage"].items():
        before = old.get(model_id)
        if before is None:
            new_configurations.append(model_id)
        elif before != (c["status"], c["value"]):
            changed[model_id] = {PREVIOUS_TAG: {"status": before[0], "value": before[1]}, TAG: {"status": c["status"], "value": c["value"]}}
    board[f"valueChangesSince{PREVIOUS_TAG}"] = changed
    board[f"configurationsNotInThe{PREVIOUS_TAG}Cohort"] = new_configurations
    if new_configurations:
        raise ValueError(f"{key}: {new_configurations} are not in the 2026-11-26 coverage; this cohort should be a subset of it")
    return board


def counts(board: dict) -> dict:
    return {status: sum(1 for c in board["coverage"].values() if c["status"] == status) for status in ("exact", "plausible", "absent")}


def check_no_text(pattern: str, paths: list[Path]) -> None:
    """Stops if a model name that this build records as having no row actually appears in the saved board files."""
    for path in paths:
        if re.search(pattern, path.read_text(errors="replace"), re.I):
            raise ValueError(f"'{pattern}' appears in {path.name}: recorded as no row, review")


def bughunt() -> dict:
    meta = json.loads((HERE / "bughunt" / "benchmark.json").read_text())
    all_runs = meta["runs"]
    runs = [run for run in all_runs if not run.get("superseded")]
    scoreboard = {row["model"]: float(row["fixed_of_105"]) for row in
                  csv.DictReader((HERE / "bughunt" / f"combined-{BUGHUNT_COMMIT}.csv").read_text().splitlines())}
    board = {"key": "bug-hunt", "name": "Bug Hunt Bench", "updated": meta["meta"]["updated"], "readAt": READ["bughunt"],
             "sourceUrl": "https://bughunt.productcompass.pm/data/benchmark.json; https://github.com/phuryn/bug-hunt-bench/tree/"
                          f"{BUGHUNT_COMMIT}/results (combined-scoreboard.csv, run-notes.md)",
             "sourceCommit": BUGHUNT_COMMIT, "metric": "planted bugs fixed of 105 (owner-published mean where repeated runs exist)",
             "matching": "the board's current row (not superseded) for the same model and effort; the owner's largest-sample mean when "
                         "repeated runs exist (E206), a tie broken only by a recorded selection reason",
             "harness": "each model's native agentic CLI (named per row)",
             "boardSchemaNote": "benchmark.json keeps the top-level 'harness_comparison_runs' list of 2026-11-26 ("
                                f"{len(meta.get('harness_comparison_runs', []))} rows, none in this cohort); run rows are unchanged in shape.",
             "commitsSince20261126": [line.split(" ", 2)[0] for line in (HERE / "bughunt" / "git-log-since-2026-11-26.txt").read_text().splitlines() if line],
             "coverage": {}}
    board["crossCheck"] = {"cellsMatchedToCombinedScoreboardCsv": 0}
    for model_id, (family, effort) in COHORT.items():
        rows = [run for run in runs if run["model"] == BUGHUNT[family]]
        hit = [run for run in rows if run["effort"] == effort]
        if not hit:
            note = near_note([(run["id"], run["fixed"]) for run in rows], "Bug Hunt")
            if family == "ember":
                check_no_text(r"\bmuse ember\b", [HERE / "bughunt" / "benchmark.json", *sorted((HERE / "bughunt").glob("*.csv")),
                                                    *sorted((HERE / "bughunt").glob("run-notes-*.md"))])
                note = ("No Muse Ember row, and no mention of the name, in benchmark.json, the combined scoreboard, runs, coverage or "
                        f"run notes at {BUGHUNT_COMMIT[:7]}. The board's Meta rows are Muse Spark 1.2/1.3 and Muse Wonder (Full) 1.0, other "
                        "models; none is transferred (O36).")
            board["coverage"][model_id] = cell("absent", note=note)
            continue
        largest = max(run["n_runs"] for run in hit)
        top = [run for run in hit if run["n_runs"] == largest]
        selection_reason = None
        if len(top) > 1:
            if model_id not in BUGHUNT_SELECTION:
                raise ValueError(f"{model_id}: {len(top)} current Bug Hunt rows tie at n={largest}; no recorded selection")
            chosen_id, selection_reason = BUGHUNT_SELECTION[model_id]
            run = next(run for run in top if run["id"] == chosen_id)
        else:
            run = top[0]
        if run["date"] >= CUTOFF[:10]:
            raise ValueError(f"{model_id}: Bug Hunt row dated on or after the cutoff's day (O60/O69): review")
        if scoreboard.get(run["id"]) != float(run["fixed"]):
            raise ValueError(f"{model_id}: benchmark.json row '{run['id']}' ({run['fixed']}) is not in combined-scoreboard.csv "
                             f"({scoreboard.get(run['id'])})")
        board["crossCheck"]["cellsMatchedToCombinedScoreboardCsv"] += 1
        note = base_note(model_id)
        old_rows = [r for r in all_runs if r["model"] == BUGHUNT[family] and r["effort"] == effort and r.get("superseded")]
        if old_rows:
            note = join_notes(note, "The board marks these earlier rows of this configuration superseded: " + "; ".join(
                f"{r['id']} ({r['fixed']} of 105, mean of {r['n_runs']}, {r['date']})" for r in old_rows) + f". The current row "
                f"({run.get('harness_version') or run['harness']}, {run['date']}) is the leaf.")
        alternates = [{"id": other["id"], "fixed": other["fixed"], "nRuns": other["n_runs"], "harness": other["harness"],
                       "featured": other.get("featured")} for other in hit if other is not run]
        extra = {"harness": run["harness"], "harnessVersion": run.get("harness_version"), "date": run["date"], "nRuns": run["n_runs"],
                 "featured": run.get("featured")}
        if alternates:
            extra["alternates"] = alternates
        superseded = [{"id": other["id"], "fixed": other["fixed"], "nRuns": other["n_runs"], "date": other["date"]}
                      for other in all_runs if other["model"] == BUGHUNT[family] and other["effort"] == effort and other.get("superseded")]
        if superseded:
            extra["supersededRowsOnBoard"] = superseded
        if selection_reason:
            extra["selectionReason"] = selection_reason
        board["coverage"][model_id] = cell("exact", run["fixed"], run["id"], effort, note, **extra)
    return annotate(board, "bug-hunt", PREVIOUS_OTHER)


def rendered_vals_row(page: str, link: str, label: str) -> tuple[float, float] | None:
    """(score %, cost per test) of the table row on a saved Vals benchmark page whose model link is /models/<link>."""
    match = re.search(r'/models/' + re.escape(link) + r'">' + re.escape(label) + r'</a>\s*</th>\s*<td>[^<]*</td>\s*<td>([\d.]+)%</td>\s*'
                      r'<td>\$([\d.]+)</td>', page)
    return (float(match.group(1)), float(match.group(2))) if match else None


def vals_page_text(path: Path) -> str:
    text = re.sub(r"<script.*?</script>|<style.*?</style>", "", path.read_text(), flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text)))


def vals_cell(model_id: str, family: str, effort, rows: dict, page: str, stem: str, version: str | None) -> dict:
    """One Vals cell for a cohort configuration: exact only at the same model key and the same effort (O36)."""
    key = VALS[family]
    row = rows.get(key)
    row_effort = (row.get("reasoning_effort") or row.get("compute_effort")) if row else None
    if row is None:
        result = {"status": "absent", "value": None, "stderr": None, "valsKey": None, "effort": None,
                  "note": f"No {key} row on this board." + (" The board lists no Gemini 4 Neon row." if family == "neon" else "")}
    elif row_effort == effort:
        note = base_note(model_id)
        extra = {}
        if family == "neon":
            # Vals' JSON keeps the pre-release codename; its page labels the row "Gemini 4 Neon". The saved page's rendered
            # row must carry the same score and cost as the JSON key, or the alias is not established.
            rendered = rendered_vals_row(page, "google_gemini-4-neon", "Gemini 4 Neon")
            if rendered is None or abs(rendered[0] - round(row["accuracy"], 2)) > 0.011 or abs(rendered[1] - round(row["cost_per_test"], 2)) > 0.011:
                raise ValueError(f"{stem}: rendered 'Gemini 4 Neon' row {rendered} does not match JSON key {key}")
            extra = {"match": "page label (rendered row)", "renderedRow": {"model": "Gemini 4 Neon", "scorePct": rendered[0], "costPerTest": rendered[1]}}
            note = join_notes(note, f"Vals' JSON names this row '{key}' (a pre-release codename); the benchmark page labels the same "
                                    f"row 'Gemini 4 Neon' (link /models/google_gemini-4-neon) with identical score ({rendered[0]}%) and "
                                    f"cost (${rendered[1]}), and the Gemini 4 Neon model page (vals/_models/google_gemini-4-neon.html) "
                                    "records Reasoning Effort: xhigh, equal to the key's reasoning_effort.")
        if family == "fable":
            if "Compute Effort: high" not in vals_page_text(HERE / "vals" / "_models" / "anthropic_claude-fable-5-2.html"):
                raise ValueError("Vals' Claude Fable 5.2 page no longer records 'Compute Effort: high'")
            note = join_notes(note, "Vals' Claude Fable 5.2 page (vals/_models/anthropic_claude-fable-5-2.html) records 'Compute "
                                    "Effort: high'; Vals evaluated this model at high only.")
        if family == "ember":
            note = join_notes(note, "Vals' Muse Ember page (vals/_models/meta_muse-ember.html) records 'Reasoning Effort: max'.")
        result = {"status": "exact", "value": row["accuracy"], "stderr": row["stderr"], "valsKey": key,
                  "effort": effort, "harness": row.get("harness"), "note": note, **extra}
    else:
        result = {"status": "absent", "value": None, "stderr": None, "valsKey": None, "effort": None,
                  "note": f"Vals ran this model only at {row_effort} ({row['accuracy']}), not {effort}; not transferred."}
    return {**result, "version": version} if version else result


def vals_version_status(stem: str) -> dict:
    text = vals_page_text(HERE / "vals" / f"{stem}.html")
    superseded = re.search(r"Archived Benchmark (.{0,260}?Previous results are preserved here\.)", text)
    if superseded:
        return {"archived": True, "bannerText": superseded.group(1).strip(), "supersededBy": "Vibe Code Bench v1.1.1",
                "successorSlug": "vibe-code-v1-1-1"}
    return {"archived": False, "bannerText": None, "supersededBy": None,
            "note": "No 'superseded' or 'Archived Benchmark' banner on the page on 2026-12-03."}


def vals_board(slug: str, name: str, version: str, harness: str, stem: str, page_slug: str, cell_version: str | None) -> dict:
    source = json.loads((HERE / "vals" / f"{stem}.json").read_text())
    rows = source["tasks"]["overall"]
    page = (HERE / "vals" / f"{stem}.html").read_text()
    board = {"slug": slug, "name": name, "version": version, "updated": source["metadata"]["updated"], "models": len(rows),
             "harness": harness + ", the same for every model row", "sourceUrl": f"https://www.vals.ai/benchmarks/{page_slug}",
             "jsonUrl": (HERE / "vals" / f"{stem}.jsonUrl.txt").read_text().strip(),
             "captureFile": f"research/2026-12-03-recapture/third-party/vals/{stem}.json", "readAt": READ[stem],
             "pageReadAt": (HERE / "vals" / f"{stem}.pageReadAt.txt").read_text().strip(),
             "jsonLastModified": re.search(r"last-modified: (.+)", (HERE / "vals" / f"{stem}.json.headers").read_text(), re.I).group(1).strip(),
             f"changesSince{PREVIOUS_TAG}": None, "coverage": {}}
    for model_id, (family, effort) in COHORT.items():
        board["coverage"][model_id] = vals_cell(model_id, family, effort, rows, page, stem, cell_version)
    return board


def file_changes(stem: str, rows: dict) -> dict:
    old = json.loads((PREVIOUS / "vals" / f"{stem}.json").read_text())["tasks"]["overall"]
    return {"jsonUrlThen": (PREVIOUS / "vals" / f"{stem}.jsonUrl.txt").read_text().strip(),
            "jsonUrlNow": (HERE / "vals" / f"{stem}.jsonUrl.txt").read_text().strip(),
            "updatedThen": json.loads((PREVIOUS / "vals" / f"{stem}.json").read_text())["metadata"]["updated"],
            "added": sorted(set(rows) - set(old)), "removed": sorted(set(old) - set(rows)),
            "valueChanged": sorted(key for key in old if key in rows and
                                   (old[key]["accuracy"], old[key]["stderr"]) != (rows[key]["accuracy"], rows[key]["stderr"])),
            "fileIdentical": (HERE / "vals" / f"{stem}.json").read_bytes() == (PREVIOUS / "vals" / f"{stem}.json").read_bytes()}


def vals() -> dict:
    document = {"capturedAt": max(READ["vibe-code-v1-1-1"], READ["code-migration-v1-1"]),
                "method": "As on 2026-10-25, 2026-10-30, 2026-11-01 and 2026-11-26: each board page read, its benchmarkViewUrl prop's hashed "
                          "/_astro/benchmark_view_*.json downloaded (vals/<stem>.json, URL in vals/<stem>.jsonUrl.txt); values from "
                          "tasks.overall.<model key>. Exact = same Vals model key (model version) and reasoning_effort/compute_effort "
                          "equal to AA's effort; absent otherwise. The Vibe Code Bench leaf is v1.1.1 (owner decision 2026-11-26; Vals "
                          "archived v1.1): the 'vibe-code' board's coverage holds v1.1.1 values, each cell stating version v1.1.1, and the v1.1 "
                          "values are in that board's predecessorReference, never in coverage. Code Migration stays v1.1 and is recorded for reference (owner decision O221, 2026-12-02, "
                          "dropped it from the max-effort ranking). Vals model pages (Fable 5.2, Gemini 4 Neon, Muse Ember) read "
                          + (HERE / "vals" / "_models" / "readAt.txt").read_text().strip() + " in vals/_models/.",
                "cohortSource": f"research/2026-12-03-recapture/cohort.json (31 configurations: 20 frontier, 11 near, 0 retained; sha256 {COHORT_SHA256})",
                "benchmarks": []}

    # Vibe Code Bench: the leaf is v1.1.1 (owner decision 2026-11-26). The slug stays 'vibe-code' (the board key the build reads).
    vibe = vals_board("vibe-code", "Vibe Code Bench v1.1.1", "1.1.1", "OpenHands", "vibe-code-v1-1-1", "vibe-code-v1-1-1", "v1.1.1")
    vibe["pageSlug"] = "vibe-code-v1-1-1"
    rows111 = json.loads((HERE / "vals" / "vibe-code-v1-1-1.json").read_text())["tasks"]["overall"]
    vibe["readAt"] = READ["vibe-code-v1-1-1"]
    vibe["changesSince" + PREVIOUS_TAG] = file_changes("vibe-code-v1-1-1", rows111)
    vibe["versionStatus"] = vals_version_status("vibe-code-v1-1-1")
    vibe["versionStatus"]["leafDecision"] = ("Owner decision 2026-11-26: v1.1.1 is the leaf; Vals marks v1.1 archived and superseded by it.")
    if vibe["versionStatus"]["archived"]:
        raise ValueError("Vals now marks Vibe Code Bench v1.1.1 itself archived or superseded; review")
    vibe["coverageCounts"] = counts(vibe)
    annotate(vibe, "vibe-code", PREVIOUS_VALS)
    vibe["valueChangesBasis"] = "Both reads are Vibe Code Bench v1.1.1 (the leaf since 2026-11-26), so the comparison is like for like."

    v11 = vals_board("vibe-code", "Vibe Code Bench v1.1", "1.1", "OpenHands", "vibe-code", "vibe-code", "v1.1")
    rows11 = json.loads((HERE / "vals" / "vibe-code.json").read_text())["tasks"]["overall"]
    shared = sorted(set(rows111) & set(rows11))
    same_cost = sum(1 for k in shared if rows111[k]["cost_per_test"] == rows11[k]["cost_per_test"])
    drops = [rows11[k]["accuracy"] - rows111[k]["accuracy"] for k in shared]
    vibe["predecessorReference"] = {
        "neverInCoverage": True, "slug": "vibe-code", "version": "1.1", "updated": v11["updated"], "models": v11["models"],
        "sourceUrl": v11["sourceUrl"], "jsonUrl": v11["jsonUrl"], "captureFile": v11["captureFile"], "readAt": READ["vibe-code"],
        "versionStatus": vals_version_status("vibe-code"), f"changesSince{PREVIOUS_TAG}": file_changes("vibe-code", rows11),
        "whatChanged": "Vals' banner on v1.1: 'superseded by v1.1.1, which upgrades the grader, requires every substep to pass, and fixes "
                       "ambiguous tests'. Of the {n} model keys on both versions, {c} have identical cost per test (the runs look reused and "
                       "re-graded) and the accuracy falls by {lo:.1f} to {hi:.1f} points (mean {mean:.1f}).".format(
                           n=len(shared), c=same_cost, lo=min(drops), hi=max(drops), mean=sum(drops) / len(drops)),
        "valuesNote": "The v1.1 value and stderr of every cohort configuration that matched exactly on v1.1 (the same exact-effort rule as v1.1.1). "
                      "Reference only.",
        "values": {model_id: {k: c[k] for k in ("value", "stderr", "valsKey", "effort", "version")}
                   for model_id, c in v11["coverage"].items() if c["status"] == "exact"},
        "v1_1OnlyConfigurations": sorted(model_id for model_id, c in v11["coverage"].items()
                                          if c["status"] == "exact" and vibe["coverage"][model_id]["status"] != "exact")}
    document["benchmarks"].append(vibe)

    cm = vals_board("code-migration-v1-1", "Code Migration v1.1 (reference; O221 dropped it from the max-effort ranking)", "1.1", "Pi agent harness", "code-migration-v1-1", "code-migration-v1-1", None)
    cm_rows = json.loads((HERE / "vals" / "code-migration-v1-1.json").read_text())["tasks"]["overall"]
    cm[f"changesSince{PREVIOUS_TAG}"] = file_changes("code-migration-v1-1", cm_rows)
    cm["versionStatus"] = vals_version_status("code-migration-v1-1")
    cm["coverageCounts"] = counts(cm)
    annotate(cm, "code-migration-v1-1", PREVIOUS_VALS)
    document["benchmarks"].append(cm)
    return document


def livebench_effort(site: str, label: str) -> str | None:
    match = re.search(r'"' + re.escape(label) + r'":\{[^}]*?effort:"(\w+)"', site)
    return match.group(1) if match else None


def livebench() -> dict:
    release, previous_release = LIVEBENCH_RELEASE, EARLIER_LIVEBENCH_RELEASE
    table = {row["model"]: row for row in csv.DictReader((HERE / "livebench" / f"table-{release}.csv").open())}
    old_table = {row["model"]: row for row in csv.DictReader((HERE / "livebench" / f"table-{previous_release}.csv").open())}
    categories = json.loads((HERE / "livebench" / f"categories-{release}.json").read_text())
    names = {"Long Agentic": "long_agentic", "Reasoning": "reasoning", "Coding": "coding", "Browser": "browser",
             "Data Analysis": "data_analysis", "Research": "research", "Design": "design"}
    weights = {column: float(categories["_overall_weights"].get(name, 1.0)) for name, column in names.items()}
    site = (HERE / "livebench" / "site-main.js").read_text()
    releases = re.search(r'=\["(20\d{6})"(?:,"(20\d{6})")*\]', site)
    release_list = re.findall(r'"(20\d{6})"', releases.group(0)) if releases else []
    if max(release_list) != release:
        raise ValueError(f"LiveBench lists a newer release than the pinned {release}: {release_list} (record it; do not switch)")
    last_modified = re.search(r"last-modified: (.+)", (HERE / "livebench" / f"table-{release}.headers.txt").read_text(), re.I).group(1).strip()

    def overall(row: dict) -> float:
        return round(sum(weights[c] * float(row[c]) for c in weights) / sum(weights.values()), 2)

    # Every saved file of each release versus the 2026-11-26 copy (in-place edits).
    in_place = {}
    for stem, ext in (("table", "csv"), ("categories", "json"), ("cost", "csv"), ("notes", "json"), ("breakdown", "json"), ("llm_time", "csv")):
        for rel in (release, previous_release, "20261014"):
            path = HERE / "livebench" / f"{stem}-{rel}.{ext}"
            if not path.exists():
                continue
            now = path.read_bytes()
            before = (PREVIOUS / "livebench" / f"{stem}-{rel}.{ext}").read_bytes()
            in_place[f"{stem}-{rel}.{ext}"] = "identical" if now == before else "changed since the 2026-11-26 copy"
    edits, added_models = [], {}
    for rel in (release, previous_release, "20261014"):
        old_breakdown = json.loads((PREVIOUS / "livebench" / f"breakdown-{rel}.json").read_text())
        new_breakdown = json.loads((HERE / "livebench" / f"breakdown-{rel}.json").read_text())
        for category, body in new_breakdown.items():
            for model, entry in body.get("models", {}).items():
                before = old_breakdown.get(category, {}).get("models", {}).get(model)
                if before is not None and before != entry:
                    old_scores, new_scores = before.get("scores", {}), entry.get("scores", {})
                    edits.append({"release": rel, "category": category, "model": model, **{part: [old_scores.get(part), new_scores.get(part)]
                                  for part in set(old_scores) | set(new_scores) if old_scores.get(part) != new_scores.get(part)}})
        old_rows = {row["model"]: row for row in csv.DictReader((PREVIOUS / "livebench" / f"table-{rel}.csv").open())}
        new_rows = {row["model"]: row for row in csv.DictReader((HERE / "livebench" / f"table-{rel}.csv").open())}
        added_models[rel] = sorted(set(new_rows) - set(old_rows))
        if set(old_rows) - set(new_rows) or any(old_rows[m] != new_rows[m] for m in old_rows if m in new_rows):
            raise ValueError(f"LiveBench release {rel}: a 2026-11-26 table row was removed or edited; review")
    bundle = re.search(r"static/js/(main\.[0-9a-f]+\.js)", (HERE / "livebench" / "index.html").read_text()).group(1)
    notes = " ".join(json.loads((HERE / "livebench" / f"notes-{release}.json").read_text()))
    fable_note = re.search(r"max-effort run scored lower overall \((\d+\.\d) at max against (\d+\.\d)\)", notes)
    board = {"key": "livebench2-overall", "name": "LiveBench 2.0 Overall", "version": f"LiveBench 2.0 release {release}",
             "updated": f"2026-11-06 (release 20261106); its files were redeployed with rows added in place, HTTP Last-Modified {last_modified}",
             "readAt": READ["livebench"], "sourceUrl": f"https://livebench.ai/data/{release}/table.csv",
             "pinnedReleaseStatus": f"Release {release} stays pinned under owner decision O211. On 2026-12-03 the site bundle ({bundle}) lists "
                                    f"releases {release_list}; no newer release exists (data/20261107 to data/20261203 return 404, "
                                    "livebench/newer-release-probe.txt). Releases 20261025 and 20261014 are still served and saved.",
             "inPlaceChangesSince20261126": {"files": in_place, "tableRowsAdded": added_models, "breakdownScoreEdits": edits,
                                             "lastModifiedHeader": last_modified,
                                             "o60Note": "Every 20261106 file (changed or not) carries this Last-Modified: a redeploy on the cutoff's "
                                                        "day, before the cutoff instant. The rows added are not cohort rows; no cohort row changed."},
             "previousPin": {"release": previous_release, "note": "The O139 pin; previousPinOverall on each cell is its value, as on 2026-11-26."},
             "weights": weights, "harness": "LiveBench's own; one run per model at its highest supported effort (effort from the site bundle's model metadata)",
             "metric": "weighted mean of the seven category scores with the release's _overall_weights (as O67), 0-100",
             "weightsNote": "notes.json still says 'Every suite counts equally' while categories.json carries _overall_weights (Long Agentic 2.0, "
                            "Coding 1.5, Design 1.5). The site's own Overall for Claude Fable 5.2 (xhigh), 84.9 (notes.json), equals the weighted mean "
                            f"{overall(table['claude-fable-5.2'])} and not the unweighted mean "
                            f"{round(sum(float(table['claude-fable-5.2'][c]) for c in weights) / 7, 2)}, so the weighted method (O67) is the board's own.",
             "coverage": {}}
    for model_id, (family, effort) in COHORT.items():
        label = LIVEBENCH[family]
        row = table.get(label)
        if row is None:
            board["coverage"][model_id] = cell("absent", note=f"No {label} row in release {release} (nor in the site's model metadata)."
                                               if livebench_effort(site, label) is None else
                                               f"No {label} row in release {release} (the site's model metadata lists it at "
                                               f"{livebench_effort(site, label)}).")
            continue
        row_effort = livebench_effort(site, label)
        value = overall(row)
        if row_effort == effort:
            note = base_note(model_id)
            if family == "fable":
                note = join_notes(note, f"LiveBench shows Claude Fable 5.2 at xhigh: its notes.json says 'Claude Fable 5.2 is shown at xhigh because "
                                        f"its max-effort run scored lower overall ({fable_note.group(1)} at max against {fable_note.group(2)})'. "
                                        f"The weighted Overall rebuilt here, {value}, rounds to the site's {fable_note.group(2)}.")
            extra = {"categories": {column: float(row[column]) for column in weights}}
            if label in old_table:
                extra["previousPinOverall"] = overall(old_table[label])
            board["coverage"][model_id] = cell("exact", value, label, effort, note, **extra)
        elif family == "fable" and effort == "max":
            board["coverage"][model_id] = cell(
                "absent", None, None, None,
                f"LiveBench has Claude Fable 5.2 at xhigh only (Overall {value}). Its notes.json states that the max-effort run scored "
                f"{fable_note.group(1)} overall (against {fable_note.group(2)} at xhigh) but publishes no row or category scores for that run, so "
                "the weighted Overall cannot be rebuilt and no value is entered; the stated figure is carried as siteNoteOverallAtMax for the "
                "owner's decision (it is the same Overall metric at the same effort, but it is a note, not a table row).",
                siteNoteOverallAtMax=float(fable_note.group(1)))
        else:
            board["coverage"][model_id] = cell("absent", note=f"LiveBench 2.0 has {label} at {row_effort} only (Overall {value}); not transferred.")
    return annotate(board, "livebench2-overall", PREVIOUS_OTHER)


def aicd_header() -> dict:
    text = vals_page_text(HERE / "aicd" / "leaderboard.html")
    maxima = {"total": re.search(r"Total points \(max (\d+)\)", text), "laravel": re.search(r"Laravel Code Quality \(max (\d+)\)", text),
              "react": re.search(r"React-TS Code Quality \(max (\d+)\)", text), "bug": re.search(r"Bug Finding Test \(max (\d+)\)", text),
              "python": re.search(r"Python Code Quality \(max (\d+)\)", text), "speed": re.search(r"Improve-Speed \(max (\d+)\)", text),
              "edge": re.search(r"Edge-case Testing \((\d+) projects, max (\d+)\)", text)}
    parsed = {key: int(match.group(match.lastindex)) for key, match in maxima.items() if match}
    if (parsed.get("laravel"), parsed.get("react"), parsed.get("python"), parsed.get("edge")) != (20, 20, 20, 20):
        raise ValueError(f"AI Coding Daily leaf columns no longer max 20 each (leaf max 80): {parsed}")
    if (parsed.get("total"), parsed.get("speed"), parsed.get("bug")) != (100, 10, 10):
        raise ValueError(f"AI Coding Daily board maxima changed again: {parsed}")
    update = re.search(r"Last update: ([^()]*\([^)]*\))", text)
    changelog = [m.group(0).strip() for m in re.finditer(r"(?:December|November) \d+\w*: .*?(?= (?:December|November|October) \d+\w*:)", text)]
    return {"maxima": parsed, "edgeProjects": int(maxima["edge"].group(1)), "lastUpdate": update.group(1).strip() if update else None,
            "changelogNovemberDecember": changelog,
            "penaltyColumn": "Penalty = points deducted for inconsistent results across attempts (negative or 0); total = Laravel + React-TS + "
                             "Bug Finding + Python + Improve-Speed + Edge-case + Penalty"}


def aicd(bughunt_board: dict) -> dict:
    rows = json.loads((HERE / "aicd" / "leaderboard-allrows-parsed.json").read_text())
    old_rows = {(r["model"], r["harness"]): r for r in json.loads((PREVIOUS / "aicd" / "leaderboard-allrows-parsed.json").read_text())}
    new_keys = {(r["model"], r["harness"]) for r in rows}
    columns = ("laravel", "react", "bug", "python", "edge", "penalty")
    header = aicd_header()
    identity_ok = 0
    for r in rows:
        parts = [float(r[c]) for c in ("laravel", "react", "bug", "python", "speed", "edge") if r.get(c)]
        if abs(sum(parts) + float(r["penalty"].replace("−", "-")) - float(r["total"])) <= 0.02:
            identity_ok += 1
    board = {"key": "aicd", "name": "AI Coding Daily LLM Coding Leaderboard",
             "version": "v4 scoring: Laravel + React-TS + Bug Finding + Python + Improve-Speed + Edge-case (max 100) less a consistency penalty",
             "readAt": READ["aicd"], "pageReadAt": READ["aicdPage"],
             "sourceUrl": "https://aicodingdaily.com/leaderboard (every row: Livewire POST to /livewire-71a08158/update with "
                          "hiddenOlderModelIds=[]; bestHarnessOnly false)",
             "rows": len(rows), "boardHeader": header,
             "leaf": {"definition": "Laravel Code Quality + React-TS Code Quality + Python Code Quality + Edge-case Testing, each max 20, so max 80",
                      "decision": "Owner decision 2026-11-26. Bug Finding is excluded; the per-project Consistency Penalty is NOT in the leaf "
                                  "(it is a diagnostic: the four leaf columns are the displayed, pre-penalty values). A row without a Python Code "
                                  "Quality score is absent from this leaf, with the reason in the cell's note. The Improve-Speed column the board "
                                  "added after 2026-11-26 (max 10) is not in the leaf either: the owner's definition names four columns and is kept "
                                  "as decided (stored per cell as diagnostics.speed; an owner question in README.md).",
                      "previousLeaf": "Laravel + React-TS + Edge-case (max 60, 2026-11-01); still stored per cell as diagnostics.nonBug60"},
             "values": "value = Laravel + React-TS + Python + Edge-case (max 80, the ValueRank leaf); each cell stores the four components, and the "
                       "diagnostics (total of max 100, bug finding, Improve-Speed, penalty, the old 60-point sum); each row also carries every board column",
             "methodologyChange": "Since the 2026-11-26 read the board added a ninth scored column, Improve-Speed (max 10), between Python Code Quality "
                                  "and Edge-case Testing; the total moved from max 90 to max 100. The board's changelog and its methodology article "
                                  "(aicd/articles/methodology.html, re-read 2026-12-03, still describing 8 projects) do not mention it; the site's "
                                  "video list has 'I Tested 16 LLMs on a LARGE Code Optimization Task' (Nov 28, 2026), and the related "
                                  "'Slow App, 19 LLMs' article is premium (its public teaser only is saved). 32 of the 67 rows present in "
                                  "both reads were re-dated, to 2026-11-29 .. 2026-12-01 (testedDateMoved below; the dates fit the Improve-Speed "
                                  "runs, the board gives no reason); the 7 rows without an Improve-Speed score keep their 2026-11-13/14 date. 20 older "
                                  "non-cohort rows (GPT-5.6, GPT-6 Sol, Opus 5, Sonnet 5, Kimi K3, DeepSeek V4 Flash and others) are gone from the "
                                  "all-rows render, without a changelog entry. No "
                                  "Laravel, React-TS, Bug Finding, Python, Edge-case or penalty value changed on any row present in both reads.",
             "totalIdentityCheck": f"{identity_ok} of {len(rows)} rows satisfy total = columns + penalty within 0.02",
             "rowsWithoutImproveSpeed": sorted(f"{r['model']} [{r['harness']}, {r['tested']}]" for r in rows if not r.get("speed")),
             f"rowChangesSince{PREVIOUS_TAG}": {
                 "added": sorted(f"{m} [{h}]" for (m, h) in new_keys - set(old_rows)),
                 "removed": sorted(f"{m} [{h}]" for (m, h) in set(old_rows) - new_keys),
                 "scoredColumnChanged": [{"row": f"{r['model']} [{r['harness']}]",
                                             "changes": {c: [old_rows[k][c], r[c]] for c in columns if old_rows[k][c] != r[c]}}
                                            for r in rows for k in [(r["model"], r["harness"])]
                                            if k in old_rows and any(old_rows[k][c] != r[c] for c in columns)],
                 "totalChanged": sum(1 for r in rows for k in [(r["model"], r["harness"])] if k in old_rows and old_rows[k]["total"] != r["total"]),
                 "testedDateMoved": sum(1 for r in rows for k in [(r["model"], r["harness"])] if k in old_rows and old_rows[k]["tested"] != r["tested"]),
                 "rowsCompared": sum(1 for r in rows if (r["model"], r["harness"]) in old_rows)},
             "coverage": {}}
    for model_id, (family, effort) in COHORT.items():
        prefix = AICD[family] + " ("
        family_rows = [row for row in rows if row["model"].startswith(prefix)]
        wanted = effort
        hit = [row for row in family_rows if AICD_EFFORT.get(row["model"][len(prefix):-1]) == wanted]
        if not hit:
            board["coverage"][model_id] = cell("absent", note=near_note([(f"{row['model']} [{row['harness']}, {row['tested']}]", row["total"])
                                                                         for row in family_rows], "AI Coding Daily"))
            continue
        entries = []
        for row in hit:
            if row["tested"] >= CUTOFF[:10]:
                raise ValueError(f"{row['model']} dated on or after the cutoff's day (O60/O69): review")
            bug = float(row["bug"]) if row["bug"] else None
            python = float(row["python"]) if row.get("python") else None
            non_bug = round(float(row["laravel"]) + float(row["react"]) + float(row["edge"]), 2)
            entries.append({"total": float(row["total"]), "nonBug": non_bug, "speed": float(row["speed"]) if row.get("speed") else None,
                            "leaf80": (round(float(row["laravel"]) + float(row["react"]) + python + float(row["edge"]), 2)
                                       if python is not None else None),
                            "laravel": float(row["laravel"]), "react": float(row["react"]), "bug": bug, "python": python,
                            "edge": float(row["edge"]), "penalty": float(row["penalty"].replace("−", "-")),
                            "harness": row["harness"], "tested": row["tested"], "ageText": row["age"], "cost": row["cost"],
                            "time": row["time"], "rank": row["rank"]})
        selection = None
        if len(entries) > 1:
            # E268 (I50 M2): the row on the harness of the configuration's Bug Hunt record, else the latest test date, else stop.
            bug_harness = (bughunt_board["coverage"][model_id].get("harness") or "")
            same = [e for e in entries if bug_harness.startswith(e["harness"])]
            if len(same) == 1:
                chosen, selection = same[0], f"E268: the row on the Bug Hunt record's harness ({bug_harness})."
            else:
                latest = max(e["tested"] for e in entries)
                dated = [e for e in entries if e["tested"] == latest]
                if len(dated) != 1:
                    raise ValueError(f"{model_id}: {len(entries)} AI Coding Daily rows and no E268 tie-break")
                chosen, selection = dated[0], "E268: the latest test date."
            entries = [chosen] + [e for e in entries if e is not chosen]
        note = base_note(model_id)
        if family == "ember":
            note = ("The board names the model 'Muse Ember 1.0'; AA, Vals and tbench.ai name it 'Muse Ember' (no version), and the board's own "
                    "video title is 'I Tested NEW Muse Ember on Coding' (aicd/model-pages/muse-ember-1-0.html). No other Muse Ember version "
                    "appears on any board, so '1.0' is read as the model's release name, not a second version. Flag for the owner (O36 asks for the "
                    "same model version).")
        chosen_row = entries[0]
        extra = {"rows": entries}
        if selection:
            extra["selection"] = selection
        if chosen_row["leaf80"] is None:
            # Owner decision 2026-11-26: a row without the Python project is not on the 80-point leaf.
            note = join_notes(note, f"The row ({hit[0]['model']} [{chosen_row['harness']}], tested {chosen_row['tested']}) has no Python "
                                    f"Code Quality score (tested before the Python project), so it drops out of the 80-point leaf (owner decision "
                                    f"2026-11-26); its Laravel + React-TS + Edge-case sum is {chosen_row['nonBug']} of 60 and is not substituted.")
            board["coverage"][model_id] = cell("absent", None, hit[0]["model"], wanted, note, **extra)
            continue
        extra["components"] = {"laravel": chosen_row["laravel"], "react": chosen_row["react"], "python": chosen_row["python"],
                               "edge": chosen_row["edge"], "leafMax": 80}
        extra["diagnostics"] = {"total": chosen_row["total"], "totalMax": 100, "bug": chosen_row["bug"], "speed": chosen_row["speed"],
                                "penalty": chosen_row["penalty"], "nonBug60": chosen_row["nonBug"],
                                "note": "Bug Finding, Improve-Speed and the penalty are not in the leaf."
                                        + ("" if chosen_row["speed"] is not None else " This row has no Improve-Speed score.")}
        board["coverage"][model_id] = cell("exact", chosen_row["leaf80"], hit[0]["model"], wanted, note, **extra)
    annotate(board, "aicd", PREVIOUS_OTHER)
    board["valueChangesBasis"] = "Both reads use the 80-point leaf (Laravel + React-TS + Python + Edge-case), so the comparison is like for like."
    return board


def tbench() -> dict:
    parsed = json.loads((HERE / "tbench" / "tbench-rows-parsed-2026-12-03.json").read_text())
    old_parsed = json.loads(TB40_2026_11_01.read_text())  # the 2026-11-01 Terminal-Bench 4.0 rows, quoted in notes, never used
    previous_41 = json.loads((PREVIOUS / "tbench" / "tbench-rows-parsed-2026-11-26.json").read_text())
    scrape = TBENCH_SCRAPE
    scrape_40 = json.loads((HERE / "tbench" / "tbench-v40-scrape-2026-12-03.json").read_text())
    flight = _flight(scrape["scripts"])
    leaderboard = re.search(r'"id":"([0-9a-f-]+)","package_id":"[0-9a-f-]+","package":"terminal-bench/terminal-bench","dataset_version_ids":'
                            r'\[([^\]]*)\],"name":"([^"]+)","title":"([^"]+)","description":"([^"]+)"', flight)
    if leaderboard is None or leaderboard.group(4) != "Terminal-Bench 4.1":
        raise ValueError(f"the tbench.ai default leaderboard is no longer Terminal-Bench 4.1: {leaderboard and leaderboard.group(4)}")
    version = "4.1"
    rendered = {(row[1], row[2]) for row in scrape["rows"][1:] if len(row) == 7}
    rendered_40 = sum(1 for row in scrape_40["rows"][1:] if len(row) == 7)
    previous_by_key = {(r["model"], r["effort"], r["agent"]): r["accuracy"] for r in old_parsed["rows"]}
    board = {"key": "tbench-4", "name": "Terminal-Bench 4.1 (tbench.ai)", "version": version, "updated": parsed["leaderboardUpdatedAt"],
             "readAt": READ["tbench"], "sourceUrl": "https://www.tbench.ai/ (the /leaderboard/terminal-bench/4.0 and /4.1 paths redirect to the home page)",
             "leaderboard": {"id": leaderboard.group(1), "name": leaderboard.group(3), "title": leaderboard.group(4), "description": leaderboard.group(5),
                             "datasetVersionIds": json.loads("[" + leaderboard.group(2) + "]"),
                             "rowVersionRule": "The embedded payload has one leaderboard (id above, name 4-1-0) and no per-row version field; every "
                                               "row is therefore a Terminal-Bench 4.1 row (cell.version)."},
             "versionsOffered": {"4.1": f"default board ({parsed['rowCount']} payload rows, {len(rendered)} in the rendered table)",
                                 "4.0": f"older board, rendered with /?version=4.0 ({rendered_40} rows; saved only as tbench/tbench-v40-scrape-2026-12-03.json "
                                        "for reference, its rows are fetched client-side and are not in the embedded payload); 3.0 is also selectable "
                                        "(/leaderboard/terminal-bench/3.0 redirects to /?version=3.0). 4.0 values are never matched: AA's Index runs 4.1."},
             "note": f"Reference only: ValueRank's Terminal-Bench leaf comes from AA, whose Coding Agent Index v2.1 runs Terminal-Bench 4.1. The rendered "
                     f"table shows {len(rendered)} rows (one per model, its best effort); the page's own embedded leaderboard payload holds "
                     f"{parsed['rowCount']} rows (status 'display'), including lower-effort rows the default view hides.",
             "coverage": {}}
    old_41 = {(r["model"], r["effort"], r["agent"]): r for r in previous_41["rows"]}
    new_41 = {(r["model"], r["effort"], r["agent"]): r for r in parsed["rows"]}
    board[f"rowChangesSince{PREVIOUS_TAG}"] = {
        "previousLeaderboardUpdatedAt": previous_41["leaderboardUpdatedAt"], "previousRowCount": previous_41["rowCount"],
        "added": [{"row": f"{k[0]} ({k[1]}) [{k[2]}]", "accuracy": new_41[k]["accuracy"], "date": new_41[k]["date"]} for k in new_41 if k not in old_41],
        "removed": [f"{k[0]} ({k[1]}) [{k[2]}]" for k in old_41 if k not in new_41],
        "accuracyChanged": [{"row": f"{k[0]} ({k[1]}) [{k[2]}]", "before": old_41[k]["accuracy"], "now": new_41[k]["accuracy"]}
                            for k in new_41 if k in old_41 and old_41[k]["accuracy"] != new_41[k]["accuracy"]],
        "newestRowDate": max(r["date"] or "" for r in parsed["rows"])}
    if board[f"rowChangesSince{PREVIOUS_TAG}"]["newestRowDate"] >= CUTOFF[:10]:
        raise ValueError("tbench.ai row dated on or after the cutoff's day (O60/O69): review")
    for model_id, (family, effort) in COHORT.items():
        rows = [row for row in parsed["rows"] if row["model"] == TBENCH[family]]
        hit = [row for row in rows if row["effort"] == effort]
        if hit:
            row = hit[0]
            label = f"{row['model']} ({row['effort']})"
            shown = (label, row["agent"]) in rendered
            note = join_notes("" if shown else "In the page payload only, not in the default rendered table.", base_note(model_id))
            before = previous_by_key.get((row["model"], row["effort"], row["agent"]))
            if before is not None:
                note = join_notes(note, f"The 2026-11-01 read of the Terminal-Bench 4.0 board listed this row at {before}; that is a different version "
                                        "and is not used.")
            board["coverage"][model_id] = cell("exact", row["accuracy"], label, effort, note, agent=row["agent"], ci95=row["ci95"],
                                               date=row["date"], version=version, renderedInTable=shown)
        else:
            board["coverage"][model_id] = cell("absent", note=near_note([(f"{row['model']} ({row['effort']})", row["accuracy"]) for row in rows],
                                                                        "Terminal-Bench 4.1"))
    return annotate(board, "tbench-4", PREVIOUS_OTHER)


def _flight(scripts: list[str]) -> str:
    parts = []
    for script in scripts:
        for match in re.finditer(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)', script, re.S):
            parts.append(json.loads(match.group(1)))
    return "".join(parts)


def cognition() -> dict:
    """Cognition's FrontierCode 2.0 board (E234 cross-check source): rows, exact cohort mapping and artifact hashes."""
    path = HERE / "cognition" / "frontier-code-2.0-data.json"
    raw = json.loads(path.read_text())
    previous = json.loads((PREVIOUS / "cognition" / "frontier-code-2.0-data.json").read_text())  # the 2026-11-26 data.json
    page_text = vals_page_text(HERE / "cognition" / "frontiercode.html")
    changelog = []
    section = page_text[page_text.find("Changelog Models added"):]
    for part in re.split(r"(?=(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{1,2}, 2026 )", section)[1:]:
        changelog.append(part.strip())
    chunk = next(p for p in sorted((HERE / "cognition" / "next-static").glob("*.js")) if "frontier-code-2.0/data.json" in p.read_text())
    # 2026-12-03: the minifier renamed the spread variable (r to s); the patterns accept any one-letter name.
    lineage_match = re.search(r'let o=(\{"GPT-6\.2 Sol":.*?\}),\w=Object\.values', chunk.read_text())
    if lineage_match is None:
        raise ValueError(f"no lineage map in {chunk.name}")
    lineage = json.loads(lineage_match.group(1))
    lineage_models = sorted({m for models in lineage.values() for m in models})
    excluded_match = re.search(r'l=(\["Beam 1\.0".*?\.\.\.\w\])', chunk.read_text())
    if excluded_match is None:
        raise ValueError(f"no excluded-model list in {chunk.name}")
    defaults_hidden = re.findall(r'"([^"]+)"', excluded_match.group(1))
    previous_document = json.loads((PREVIOUS / "cognition" / "frontiercode-2.0-2026-11-26.json").read_text())
    ld = re.search(r'"@type":"ItemList","name":"FrontierCode 2\.0 Leaderboard".*?"itemListElement":(\[.*?\])\}</script>',
                   (HERE / "cognition" / "frontiercode.html").read_text(), re.S)
    top10 = json.loads(ld.group(1)) if ld else []
    rows = []
    best = {}
    for model in raw["models"]:
        scores = {effort: raw["data"][model][effort]["main"]["new_score"] for effort in raw["efforts"][model] if raw["data"][model][effort].get("main")}
        best[model] = max(scores, key=lambda e: scores[e])
        for effort in raw["efforts"][model]:
            sub = raw["data"][model][effort].get("main")
            if sub is None:
                continue
            rows.append({"model": model, "effort": effort, "harness": raw["harness"][model], "subset": "main", "subsetTaskCount": raw["subsets"]["main"],
                         "scorePct": fixed1(sub["new_score"]), "newScoreRaw": sub["new_score"],
                         "passRatePct": fixed1(sub["correct"]), "correctRaw": sub["correct"],
                         "costPerRolloutUsd": sub["cost"], "outputTokensPerRollout": sub["tokens"],
                         "flaggedRatePct": fixed1(sub["flagged_rate"]), "runsN": None,
                         "isModelBestEffort": effort == best[model], "historicalLineageOnly": model in lineage_models})
    top10_check = []
    for item in top10:
        score = float(re.search(r"([\d.]+)%", item["description"]).group(1))
        data_best = next(r for r in rows if r["model"] == item["name"] and r["isModelBestEffort"])
        top10_check.append({"model": item["name"], "ldJsonScorePct": score, "dataJsonBestEffort": data_best["effort"],
                            "dataJsonScorePct": data_best["scorePct"], "match": score == data_best["scorePct"]})
    mapping = []
    for model_id, (family, effort) in COHORT.items():
        config = next(c for c in CONFIGURATIONS if c["id"] == model_id)
        item = {"configurationId": model_id, "displayName": config["displayName"], "chartTier": config["chartTier"]}
        model = COGNITION[family]
        if model is None or model not in raw["models"]:
            name = {"ember": "Muse Ember", "terra": "GPT-6.1 Terra"}[family]
            item.update({"status": "no row", "reason": f"No {name} row on Cognition's FrontierCode 2.0 data.json ({len(raw['models'])} models; "
                                                        "none by that name)."})
        elif effort is None or effort not in raw["efforts"][model]:
            item.update({"status": "no row", "reason": f"Cognition lists {model} only at {raw['efforts'][model]}; no {effort} row, nothing transferred.",
                         "cognitionModel": model})
        else:
            sub = raw["data"][model][effort]["main"]
            lineage_only = model in lineage_models
            item.update({"status": "exact", "cognitionModel": model, "cognitionEffort": effort, "cognitionHarness": raw["harness"][model],
                         "cognitionScorePct": fixed1(sub["new_score"]), "cognitionCostPerRolloutUsd": sub["cost"],
                         "reason": "Exact model label and exact effort label on Cognition's board.",
                         "caveat": ("Cognition's board JS lists this model under another model's lineage (shown in the lineage animation on hover, "
                                    "excluded from the default list); its row is in data.json." if lineage_only else None)})
            if model_id in FALLBACK:
                item["fallbackNote"] = FALLBACK_NOTE
        mapping.append(item)
    exact = sum(1 for item in mapping if item["status"] == "exact")
    artifacts = []
    for rel, url in (("frontiercode.html", "https://cognition.com/frontiercode"),
                     ("frontiercode-leaderboard-data.404.html", "https://cognition.com/data/frontiercode-leaderboard/data.json (HTTP 404 on 2026-12-03)"),
                     ("frontier-code-2.0-data.json", "https://cognition.com/data/frontier-code-2.0/data.json"),
                     ("blog-frontier-code-2.0.html", "https://cognition.com/blog/frontier-code-2.0")):
        artifacts.append({"path": rel, "url": url, "sha256": hashlib.sha256((HERE / "cognition" / rel).read_bytes()).hexdigest()})
    for chunk_path in sorted((HERE / "cognition" / "next-static").glob("*.js")):
        artifacts.append({"path": f"next-static/{chunk_path.name}", "url": f"https://cognition.com/_next/static/immutable/chunks/{chunk_path.name}",
                          "sha256": hashlib.sha256(chunk_path.read_bytes()).hexdigest()})
    last_modified = re.search(r"last-modified: (.+)", (HERE / "cognition" / "frontier-code-2.0-data.json.headers").read_text(), re.I).group(1).strip()
    old_scores = {(m, e): previous["data"][m][e]["main"]["new_score"] for m in previous["models"] for e in previous["efforts"][m]
                  if previous["data"][m][e].get("main")}
    changed_since = {f"{r['model']} {r['effort']}": {PREVIOUS_TAG: fixed1(old_scores[(r["model"], r["effort"])]), TAG: r["scorePct"]}
                     for r in rows if (r["model"], r["effort"]) in old_scores and fixed1(old_scores[(r["model"], r["effort"])]) != r["scorePct"]}
    return {
        "schema": "valuerank-third-party-capture/cognition-frontiercode-2.0", "benchmark": "FrontierCode 2.0", "publisher": "Cognition",
        "sourceUrls": {"data": "https://cognition.com/data/frontier-code-2.0/data.json", "page": "https://cognition.com/frontiercode",
                       "blog": "https://cognition.com/blog/frontier-code-2.0",
                       "discoveredVia": f"Leaderboard client component (module 9623/60302 in /_next/static/immutable/chunks/{chunk.name}) config "
                                        "{label:'FrontierCode 2.0', dataUrl:'/data/frontier-code-2.0/data.json'}; read as text, not executed."},
        "capturedAt": READ["cognitionPage"], "dataJsonCapturedAt": READ["cognition"],
        "boardLastUpdated": "2026-11-24",
        "boardLastUpdatedNote": "Latest entry in the page's own Changelog ('Nov 24, 2026: Added SWE-2.1.', unchanged since 2026-11-26). "
                                f"data.json HTTP Last-Modified: {last_modified} (server header of a redeploy, not a board statement; the file "
                                "is byte-identical to the 2026-11-26 copy).",
        "dataJsonIdenticalTo20261126": path.read_bytes() == (PREVIOUS / "cognition" / "frontier-code-2.0-data.json").read_bytes(),
        "oldLeaderboardDataUrl": "https://cognition.com/data/frontiercode-leaderboard/data.json returned HTTP 404 on 2026-12-03 (it served the "
                                 "FrontierCode 1.x data on 2026-11-26); the 404 page is saved as frontiercode-leaderboard-data.404.html.",
        "chunkChangeNote": f"The board's data module is now in {chunk.name} (on 2026-11-26: " + next(q.name for q in sorted((PREVIOUS / "cognition" / "next-static").glob("*.js")) if "frontier-code-2.0/data.json" in q.read_text()) + "); its lineage map is "
                           "unchanged" + ("" if lineage == previous_document["lineageMap"] else " -- NO: the lineage map CHANGED") + " and its "
                           "excluded-model list is " + ("unchanged" if defaults_hidden == previous_document["excludedFromDefaultList"] else
                                                        "changed: " + json.dumps(defaults_hidden)) + ".",
        "blogPublished": "2026-10-27", "taskCount": raw["subsets"]["main"], "subsets": raw["subsets"],
        "scoring": {"scoreField": "new_score", "score": "Score is a weighted aggregate of the rubric items. Solutions that don't pass blocking criteria "
                                                         "receive 0; runs flagged for unfair internet use receive 0 (board text). Since 2026-11-11 the "
                                                         "cheating scanner combines rule-based checks with a filtering judge and every result was rescored.",
                    "passRate": "Field 'correct': fraction of trials satisfying every blocker rubric criterion (all-or-nothing per trial), averaged over tasks.",
                    "cost": "Field 'cost': mean USD spend per rollout at list API pricing, including public discounts (board label 'Cost / rollout').",
                    "tokens": "Mean output tokens per rollout.", "flaggedRate": "Fraction of runs flagged for unfair internet use (each scored 0).",
                    "headlineRanking": "The default table and ld+json top-10 rank each model at its best-scoring effort; a per-effort view lists every row.",
                    "rounding": "scorePct reproduces the page's JS (100*x).toFixed(1)."},
        "runsPerTask": None, "runsPerTaskNote": "Not stated for the board; runsN is null on every row.",
        "harnessLabelsNote": "data.json's harness map now holds display labels ('Devin CLI', 'Codex', 'Claude Code', 'Antigravity CLI', ...); on "
                             "2026-11-01 it held raw keys ('devin-cli', 'codex', 'claude-code').",
        "historicalLineageModels": lineage_models, "lineageMap": lineage,
        "historicalLineageNote": "Board JS (chunk above) lists these as lineage of the model that replaced them; they stay in data.json and are hidden from "
                                 "the default list (as on 2026-11-26: GPT-6.1 Sol, GPT-6 Astra and Claude Fable 5.1 among them).",
        "excludedFromDefaultList": defaults_hidden, "rowCount": len(rows), "modelCount": len(raw["models"]), "rows": rows,
        "ldJsonTop10Check": top10_check,
        "blogCrossCheck": "The blog (2026-10-27) was re-saved; the page's ld+json top 10 still equals data.json's best-effort scores (checked "
                          "above). Third-party mirrors were not used.",
        "changelogSinceLastRead": changelog[:next(i for i, c in enumerate(changelog) if c.startswith("Nov 24, 2026"))],
        f"valueChangesSince{PREVIOUS_TAG}": changed_since,
        "cohortMapping": {"rule": "Exact Cognition model label + exact Cognition effort label only; no best-of across efforts; no assumed efforts.",
                          "aaSource": "data/aa_metrics.json models.<id>.metrics.frontierCode20 (AA FrontierCode 2.0); the AA cross-check fields "
                                      "(aaFrontierCode20, aaMinusCognitionPts) are filled by the release build once the 2026-12-03 AA capture is merged: "
                                      "this capture carries Cognition's side only.",
                          "counts": {"cohort": len(mapping), "exact": exact, "noRow": sum(1 for i in mapping if i["status"] == "no row")},
                          "configurations": mapping},
        "artifacts": artifacts,
        "handling": "Downloaded files are untrusted data. Parsed with python3 -I; JS was read as text only, never executed.",
    }


def later_rows() -> str:
    return (f"No row on any board is dated after the cutoff {CUTOFF} (the 2026-12-03 chart capture), and none is dated on the cutoff's day; "
            "the build stops on a Bug Hunt, AI Coding Daily or tbench.ai row dated on or after that day. Newest rows: Bug Hunt 2026-12-02 "
            f"(Gemini 4 Neon Antigravity CLI 1.5.20 reruns, commit {BUGHUNT_COMMIT[:7]} at 2026-12-02T12:02:58Z), AI Coding Daily 2026-12-02 "
            "(Ergo 1.0, not a cohort row; the newest cohort rows 2026-12-01: GPT-6 Luna High and Xhigh, GPT-6.1 Terra Medium, High and Xhigh), Vals Vibe Code v1.1.1 updated 2026-12-02, tbench.ai 4.1 "
            "leaderboard updated 2026-12-01T23:53Z (newest row date 2026-11-18), Cognition changelog 2026-11-24 (data.json unchanged). "
            "Disclosed under O60/O69: LiveBench release 20261106's files carry HTTP Last-Modified 2026-12-03T02:36:29Z, on the cutoff's day "
            "and 23 minutes before the cutoff instant, from an in-place redeploy that added two non-cohort rows (Ergo 1.0, GLM-5.4); no "
            "cohort value changed. The LiveBench table has no per-row dates. See README.md.")


def main() -> None:
    bug = bughunt()
    boards = [bug, livebench(), aicd(bug), tbench()]
    other = {"capturedAt": max(READ[k] for k in ("bughunt", "livebench", "aicd", "tbench")),
             "readAt": {"bugHunt": READ["bughunt"], "bugHuntClone": READ["bughuntClone"], "liveBench": READ["livebench"],
                        "aiCodingDaily": READ["aicd"], "aiCodingDailyPage": READ["aicdPage"], "tbench": READ["tbench"],
                        "cognition": READ["cognition"]},
             "cutoff": CUTOFF, "previousCutoff": PREVIOUS_CUTOFF,
             "cohort": f"research/2026-12-03-recapture/cohort.json (31 configurations: 20 frontier, 11 near, 0 retained; sha256 {COHORT_SHA256})",
             "retained": [],
             "statusRule": "exact = source row names the same model version and the same reasoning effort as the AA configuration; plausible = "
                           "same model, effort not confirmable (a row without an effort); absent = no row at this effort or no row for the "
                           "model. No value is transferred across efforts or versions. Leaves (owner decisions of 2026-11-26): AI Coding Daily "
                           "value = Laravel + React-TS + Python + Edge-case (max 80; Bug Finding, Improve-Speed and the consistency penalty are "
                           "not in it, the components and diagnostics are stored per cell; a row without a Python Code Quality score is absent); "
                           "the Vals Vibe Code Bench leaf is v1.1.1 (each cell states version v1.1.1; v1.1 values are only in the vals "
                           "catalogue's predecessorReference).",
             "laterRowCheck": later_rows(),
             "benchmarks": boards}
    (HERE / "coverage-2026-12-03.json").write_text(json.dumps(other, indent=1, ensure_ascii=False) + "\n")
    vals_document = vals()
    (HERE / "vals-catalogue-2026-12-03.json").write_text(json.dumps(vals_document, indent=1, ensure_ascii=False) + "\n")
    cognition_document = cognition()
    print("wrote coverage-2026-12-03.json, vals-catalogue-2026-12-03.json and cognition/frontiercode-2.0-2026-12-03.json")
    print(f"{'board':34} {'exact':>5} {'plausible':>9} {'absent':>6}")
    for board in boards + vals_document["benchmarks"]:
        c = counts(board)
        print(f"{board.get('key') or board['slug']:34} {c['exact']:>5} {c['plausible']:>9} {c['absent']:>6}")
    exact = sum(1 for i in cognition_document["cohortMapping"]["configurations"] if i["status"] == "exact")
    print(f"{'cognition-frontiercode-2.0':34} {exact:>5} {0:>9} {len(COHORT) - exact:>6}")
    print(f"value or status changes since {PREVIOUS_TAG}:")
    for board in boards + vals_document["benchmarks"]:
        changes = board[f"valueChangesSince{PREVIOUS_TAG}"]
        print(f"  {board.get('key') or board['slug']}: " + ("; ".join(
            f"{m} {v[PREVIOUS_TAG]['status']} {v[PREVIOUS_TAG]['value']} -> {v[TAG]['status']} {v[TAG]['value']}" for m, v in changes.items()) or "-"))
    # The 2026-11-26 compiled Cognition capture kept the pre-remap ids (gpt-6-1-*, claude-haiku-5-5-xhigh); map them through the
    # 2026-11-26 id-remap note.
    remap = json.loads((PREVIOUS.parent / "id-remap-note.json").read_text())
    previous_cognition = {remap.get(i["configurationId"], i["configurationId"]): (i["status"], i.get("cognitionScorePct")) for i in
                          json.loads((PREVIOUS / "cognition" / "frontiercode-2.0-2026-11-26.json").read_text())["cohortMapping"]["configurations"]}
    cognition_changes = [i["configurationId"] for i in cognition_document["cohortMapping"]["configurations"]
                         if previous_cognition.get(i["configurationId"]) != (i["status"], i.get("cognitionScorePct"))]
    print(f"  cognition-frontiercode-2.0 (cohort mapping): {', '.join(cognition_changes) or '-'}")
    cognition_document["cohortMapping"][f"valueChangesSince{PREVIOUS_TAG}"] = {
        m: {PREVIOUS_TAG: {"status": previous_cognition[m][0], "value": previous_cognition[m][1]},
            TAG: {"status": i["status"], "value": i.get("cognitionScorePct")}}
        for i in cognition_document["cohortMapping"]["configurations"] for m in [i["configurationId"]] if m in cognition_changes}
    (HERE / "cognition" / "frontiercode-2.0-2026-12-03.json").write_text(json.dumps(cognition_document, indent=1, ensure_ascii=False) + "\n")
    print("new exact cells (not exact on 2026-11-26):")
    for board in boards + vals_document["benchmarks"]:
        hits = sorted(m for m, v in board[f"valueChangesSince{PREVIOUS_TAG}"].items()
                      if v[TAG]["status"] == "exact" and v[PREVIOUS_TAG]["status"] != "exact")
        print(f"  {board.get('key') or board['slug']}: {', '.join(hits) or '-'}")


if __name__ == "__main__":
    main()
