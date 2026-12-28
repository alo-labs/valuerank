"""ValueRank v3: the SDLC cost basket, the twelve-leaf quality vector, value scores and their checks.

This module assembles the engine modules (quality, basket, anchors, plan_routes,
intervals, scenarios, diagnostics) into the published v3 ranking:

1. ``assemble`` gathers exact-configuration evidence for every ranked
   configuration: quality observations (no transfer between efforts or
   versions; missing stays missing), basket cost components, the admitted
   workload (E26/E95/E101), each row's basket cost (O17 subset rows) and its
   Plan route (E85/E88/E93/E106).
2. ``freeze`` writes the frozen anchor objects per workload and basis (E20,
   E10) and the pinned bar references; a refresh never re-anchors silently.
3. ``score`` computes cost and value scores, ranks, gates, the cost-weight
   disclosures (E60, E91), the interval outputs (frontier and bar, E37/E38/E45)
   and the diagnostics.
4. ``run_scenarios`` draws the scenario shares with a published seed; they are
   released as a data file and attached to the scores only when their input
   hash matches the scored inputs.
"""

from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import math
import re
import platform
import random
import statistics
import sys
from datetime import date, datetime, time, timezone
from pathlib import Path

from valuerank import anchors as anchor_math
from valuerank import basket
from valuerank import cost_diagnostics
from valuerank import diagnostics
from valuerank import exact_match
from valuerank import intervals
from valuerank import plan_admission
from valuerank import plan_routes
from valuerank import quality as q
from valuerank import scenarios
from valuerank.clock import utcnow
from valuerank.paths import DATA, ROOT
from valuerank.plan_costs import COST_WEIGHT_PCT

METHODOLOGY_VERSION = "3.12.0"
BASKET_VERSION = "SDLC basket v1"
BETA = COST_WEIGHT_PCT / 100.0
BASES = ("api", "plan")
TB4_HALF_WIDTH_PCT = 0.05  # tbench.ai resolution rates are published to 0.1 percentage point
BUG_HUNT_PLANTED = 105.0  # O163: the planted bugs, the binomial part of the leaf's sampling noise
BUG_HUNT_HALF_WIDTH = 0.05  # owner means of bugs fixed are published to 0.1 bug
# O136: the v5 successors' page fields (FrontierCode 2.0, HLE-Diamond, Terminal-Bench-Science). E367-E369
# (2026-12-27): FrontierCode 2.0 reads `frontiercode20` first with the old `frontierCode20` as fallback (see
# `aa_fraction_leaves`); AutomationBench-AA v1.5 reads `automationbenchPartialScore` only (the old spelling never
# fills it); FrontierPhysics reads AA's `frontierphysics` field only — CritPt v2's `critptAgenticHard` is raw,
# unscored data and never fills the leaf.
FRACTION_LEAVES = {
    "frontierCode": "frontiercode20",
    "gdpPdf": "gdpPdfAllPass",
    "automationBench": "automationbenchPartialScore",
    "hle": "hleDiamond",
    "tbScience": "terminalBenchScience",
    "frontierPhysics": "frontierphysics",
}
# E369: FrontierCode 2.0's pre-rename page field, kept only as a fallback so older captures stay readable.
# The bare `frontiercode` field (FrontierCode 1.x) is never read for the 2.0 leaf.
FRONTIERCODE20_FALLBACK_FIELD = "frontierCode20"


def aa_fraction_leaves(page: dict) -> dict:
    """The AA page fields filling each fraction leaf for one page (E368/E369): the new spellings, with
    FrontierCode 2.0 alone falling back to its old spelling when the new one is absent."""

    fields = dict(FRACTION_LEAVES)
    if page.get(FRACTION_LEAVES["frontierCode"]) is None and page.get(FRONTIERCODE20_FALLBACK_FIELD) is not None:
        fields["frontierCode"] = FRONTIERCODE20_FALLBACK_FIELD
    return fields
CHART_SOURCES = {slug: f"AA {basket.COMPONENT_LABELS[slug]} total cost chart (labels rounded to USD 1)" for slug in basket.CHART_COMPONENTS}
DEFAULT_TB_HARNESS = "mini-SWE-agent"  # E125/O37: AA's Terminal-Bench harness; a leaf on any other agent is a gap fill
OMNISCIENCE_TOLERANCE = 0.05  # index points: half of AA's displayed 0.1-point precision (reviewer 78)
SCENARIO_COUNT = 10_000
# O154: S1T also runs with its recentred alternative kernel (appended, so the earlier strata keep their seeds).
SCENARIO_RUNS = (("S0", False), ("S1", False), ("S2", False), ("S1", True), ("S1M", False), ("S1T", False), ("S1T", True))
SAMPLING_STREAM = "S1T"  # O39: benchmark sampling noise, independent-task approximation (never a label)
# O39: each leaf's sampling unit, the published task count of the run the leaf reads (AA's evaluation pages and
# methodology; FrontierCode 1.1 Main's 100 tasks; Bug Hunt's 105 planted bugs).
SAMPLING_TASKS = {
    "frontierCode": basket.INDEX_SDLC_TASKS["frontiercode-2-0"], "terminalBench": basket.INDEX_SDLC_TASKS["terminalbench-4-1"], "gdpPdf": basket.INDEX_SDLC_TASKS["gdp-pdf"],
    "bugHunt": 105, "automationBench": basket.INDEX_SDLC_TASKS["automationbench-aa"],
    "tbScience": basket.INDEX_SDLC_TASKS["terminal-bench-science"], "hle": basket.INDEX_RESIDUAL_TASKS["hle-diamond"],
    # E367: FrontierPhysics's 54 tasks (x3 repeats), read as a binomial share — an approximation, since the leaf
    # is a partial-credit score. AutomationBench above follows its v1.5 count (100) automatically.
    "frontierPhysics": basket.INDEX_RESIDUAL_TASKS["frontierphysics"], "omniscience": basket.INDEX_RESIDUAL_TASKS["omniscience"],
    # O53-O55, O228: AI Coding Daily's eight graded projects (judged points read as a binomial share, an assumption). Vals
    # publishes a standard error per record, which the stream reads instead; LiveBench 2.0 Overall is read per category.
    "aiCodingDaily": 8,
    # O230: VulcanBench publishes a standard error per row, which the stream reads instead (23 is the suite's task count; a row may be
    # judged on fewer, its n); O231: Argo-Bench's mean task
    # score over 210 tasks read as a binomial share (an assumption; the board states one range for its 95% intervals, ±2 to 8 points, and no row's own error).
    "vulcanBench": 23, "argoBench": 210,
}
# O61, E264, O67, E311: LiveBench 2.0 Overall is the release's weighted mean of seven category means, so its SD is the weighted
# mean of seven category variance bounds p(1 - p)/n (exact for binary outcomes, an upper bound for fractional part scores). Counts are LiveBench's published task counts; Reasoning and Data Analysis publish only their parts (4
# and 3), each holding several short questions, so reading them as 4 and 3 trials overstates their noise (the wide reading).
LIVEBENCH_CATEGORY_TASKS = {"long_agentic": 18, "reasoning": 4, "coding": 29, "browser": 25, "data_analysis": 3, "research": 22, "design": 25}
SAMPLING_ASSUMPTIONS = (
    "tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate",
    f"AA-Omniscience: each of {SAMPLING_TASKS['omniscience']:,} questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate",
    "AI Coding Daily: judged points over its eight graded projects read as a binomial share of 80 points (an assumption; the board publishes no error) (O236)",
    "Argo-Bench: the mean task score over its 210 tasks read as a binomial share (an assumption; the board states one range for its 95% intervals, ±2 to 8 points, and no row's own error); VulcanBench's published standard error is read as it stands",
)
MEASUREMENT_STREAM = "S1M"  # E162/E165: S1 plus conventional range sensitivity inside published 95% intervals (Terminal-Bench today)
# E165: Terminal-Bench documents a 95% confidence interval (its leaderboard whiskers; accuracy_ci95_half_width with
# n_trials) but not its estimand, method or sampling unit, so S1M's draws inside it are a conventional sensitivity.
TB_INTERVAL_CONTRACT = {
    "leaf": "terminalBench",
    "source": "https://www.tbench.ai/leaderboard/terminal-bench/4.1",
    "sourceStatement": "The whiskers span the 95% confidence interval",
    "confidenceLevel": 0.95,
    "sourceFields": ["accuracy_ci95_half_width", "n_trials"],
    "sourceEstimand": scenarios.NOT_ESTABLISHED,
    "sourceIntervalMethod": scenarios.NOT_ESTABLISHED,
    "samplingUnit": scenarios.NOT_ESTABLISHED,
    "repeatedTaskTreatment": scenarios.NOT_ESTABLISHED,
    "kernelStatus": "conventional-within-CI",
    "kernel": "uniform on [z - h, z + h] clipped to [0, 100] (arcsine alternative), h the published half-width",
    "tailTreatment": "values outside the interval are not explored; no tail mass is invented",
}
FROZEN_FILE = "v3_frozen.json"
SCENARIO_FILE = "v3_scenarios.json"


def track_file(name: str, track: str) -> str:
    """O53: each ranking keeps its own anchor object and scenario run; the pre-O226 default ranking (q.FILE_TRACK) keeps the
    original names."""

    return name if track == q.FILE_TRACK else name.replace(".json", f"_{track}.json")


# --------------------------------------------------------------------------
# 1. Evidence
# --------------------------------------------------------------------------


# O36: a leaf the primary source lacks is taken, in this order, from another independent party that ran the same
# benchmark version on the exact configuration, else from the model provider's own published result (a provider claim).
SUPPLEMENT_ORDER = ("aa_recapture", "independent", "model_provider_claim")
LEAF_LABELS = {key: leaf.label for key, leaf in q.ALL_LEAVES.items()}
SUPPLEMENT_UNITS = {"percent": lambda value: q.percent_z(value), "fraction": lambda value: q.fraction_z(value),
                    "fixedOf105": lambda value: q.bug_hunt_z(value, BUG_HUNT_HALF_WIDTH)}
LEAF_SEARCH_MAX_AGE_DAYS = 7


# E237: the benchmark version a gap fill must state (O36: "the same benchmark version on the exact configuration").
SUPPLEMENT_VERSIONS = {"bugHunt": "Bug Hunt Bench", "frontierCode": "FrontierCode 2.0", "terminalBench": "Terminal-Bench 4.1"}


def check_comparability(entry: dict) -> None:
    """E237: a gap fill records the benchmark version (which must be the leaf's) and the metric it reports, or the build fails."""

    required = SUPPLEMENT_VERSIONS.get(entry["leaf"], LEAF_LABELS[entry["leaf"]])
    if entry.get("benchmarkVersion") != required or not entry.get("metric"):
        raise ValueError(f"{entry['modelId']}: the {entry['leaf']} gap fill must state benchmark version {required!r} and its metric (E237)")


def leaf_supplements(documents: dict) -> dict:
    """O36: the eligible supplementary observations per (model, leaf), best source first; Terminal-Bench provider claims
    recorded in the tbench.ai capture count as provider claims."""

    evidence = documents.get("leafEvidence") or {}
    entries = list(evidence.get("supplements", []))
    registry = evidence.get("sourceRegistry") or {}
    for entry in entries:
        check_comparability(entry)
        # E239: another party's or a newer AA result counts only from a source registered for that leaf; a provider claim
        # is the model provider's own document. A new source enters by a registry update, as E225 does for agents.
        if entry["sourceType"] != "model_provider_claim" and entry.get("publisher") not in registry.get(entry["leaf"], []):
            raise ValueError(f"{entry['modelId']}: {entry.get('publisher')!r} is not a registered {entry['leaf']} source (E239)")
    entries += [{"modelId": claim["cohortModelId"], "leaf": "terminalBench", "value": claim["valuePct"], "unit": "percent", "sourceType": "model_provider_claim",
                 "configuration": claim.get("evaluatedModel"), "url": claim.get("sourceUrl"), "publishedOn": claim.get("publishedOn"), "publisher": claim.get("publisher"),
                 "artifact": "tb4", "locator": f"providerClaims[claimId={claim.get('claimId')}].valuePct"}
                for claim in documents["tb4"].get("providerClaims", []) if claim.get("eligibleForRanking") is True]
    chosen = {}
    for entry in sorted(entries, key=lambda item: SUPPLEMENT_ORDER.index(item["sourceType"])):
        chosen.setdefault((entry["modelId"], entry["leaf"]), entry)
    return chosen


SITE_NOTE = "siteNote"
# O227: the site notes the owner has admitted, each by its own decision.
SITE_NOTES_ADMITTED = {("claude-fable-5-2", "livebench2Overall"): {"value": 84.2, "effort": "max"}}


def track_records(documents: dict) -> dict:
    """O53-O55: the added software-engineering leaves' exact-configuration records, keyed (model, leaf)."""

    tracks = documents.get("sweTracks") or {"sources": {}, "records": []}
    # O122: the coding-specific share reads LiveBench's release weights, so a record on other weights stops the build.
    for record in tracks["records"]:
        if record["leaf"] == q.LIVEBENCH and record.get("weights") and record["weights"] != q.LIVEBENCH_CATEGORY_WEIGHTS:
            raise ValueError(f"{record['modelId']}: LiveBench category weights {record['weights']} differ from the release's (O67, O122)")
        # E361: only an owner-admitted site note (O227) may lack LiveBench's category scores, and a site note has none.
        note = record.get("provenance") == SITE_NOTE
        if record.get("provenance") not in (None, SITE_NOTE):
            raise ValueError(f"{record['modelId']}: unknown record provenance {record['provenance']!r}")
        admitted = SITE_NOTES_ADMITTED.get((record["modelId"], record["leaf"]))
        if note and (admitted is None or any(record.get(field) != value for field, value in admitted.items())):
            raise ValueError(f"{record['modelId']}: a {record['leaf']} site note needs its own owner decision (O227)")
        if record["leaf"] == q.LIVEBENCH and note == bool(record.get("categories")):
            raise ValueError(f"{record['modelId']}: a LiveBench board row needs category scores and a site note has none (E361)")
    return {(record["modelId"], record["leaf"]): {**record, "sourceMeta": tracks["sources"][record["leaf"]]} for record in tracks["records"]}


TRACK_UNITS = {"percent": q.percent_z, "points of 80": q.aicd_z}  # O236


def leaf_evidence(model_id: str, effort: str | None, page: dict, tb4_rows: list[dict], bug_hunt: dict | None,
                  supplements: dict | None = None, tracks: dict | None = None) -> dict:
    """Exact-configuration observations for the quality leaves, with provenance, evidence locators (E159) and the clipping audit (E110)."""

    observations, provenance, audit = {}, {}, []

    def add(key: str, raw, observation: q.Observation, source: dict, artifact: str, locator: str) -> None:
        check = q.clip_audit(key, raw)
        if not check["domainValid"]:
            raise ValueError(f"{model_id}: {key} value {raw!r} is outside its documented domain")
        observations[key] = observation
        provenance[key] = {**source, "evidence": {"artifact": f"data/{EVIDENCE_FILES[artifact][0]}", "locator": locator, "publishedValue": raw}}
        audit.append(check)

    page_path = f"pages[model.slug={page.get('slug')}].model"

    if exact_match.bug_hunt_matches(model_id, effort, bug_hunt):
        # O163: the leaf is planted plus genuine unplanted bugs fixed (the board's per-run means), not its planted-only score.
        if bug_hunt.get("extras") is None:
            raise ValueError(f"{model_id}: the Bug Hunt record carries no unplanted-fix count, which the O163 leaf needs")
        found = bug_hunt["fixedOf105"] + bug_hunt["extras"]
        if found > q.BUG_HUNT_SCALE["scale"] + 1e-9:
            raise ValueError(f"{model_id}: Bug Hunt total {found} exceeds the board's planted plus unplanted maxima {q.BUG_HUNT_SCALE['scale']} (O170)")
        add("bugHunt", found, q.bug_hunt_z(found, BUG_HUNT_HALF_WIDTH),
            {"source": "Bug Hunt Bench owner-published runs", "configuration": bug_hunt.get("evaluatedModel"), "harness": bug_hunt.get("harness"), "runs": bug_hunt.get("sampleN"),
             "planted": bug_hunt["fixedOf105"], "unplanted": bug_hunt["extras"]},
            "bugHunt", f"models[modelId={model_id}].fixedOf105 + models[modelId={model_id}].extras")
    # O37: AA's own Terminal-Bench 4.1 run (one harness, every configuration) is the leaf; tbench.ai fills a gap. O136 precedent: AA's
    # Index v5.0.2 runs 4.1 (the same 66 tasks) where v5.0 ran 4.0, so the leaf takes the successor at its weight.
    if page.get("terminalBench41") is not None:
        add("terminalBench", 100.0 * page["terminalBench41"], q.percent_z(100.0 * page["terminalBench41"]),
            {"source": "AA Terminal-Bench 4.1 run (Intelligence Index, mini-SWE-agent harness)", "agent": "mini-SWE-agent"},
            "snapshot", f"{page_path}.terminalBench41")
    tb4 = None if "terminalBench" in observations else exact_match.select_tb4_row(model_id, effort, tb4_rows)
    if tb4 is not None:
        add("terminalBench", tb4["resolutionRatePct"], q.percent_z(tb4["resolutionRatePct"], TB4_HALF_WIDTH_PCT),
            {"source": "tbench.ai Terminal-Bench 4.1 leaderboard", "configuration": tb4["model"], "agent": tb4.get("agent"),
             "ci95HalfWidthPct": tb4.get("uncertaintyPct")},
            "tb4", f"rows[model={tb4['model']}, agent={tb4.get('agent')}].resolutionRatePct")
    for key, field in aa_fraction_leaves(page).items():
        if page.get(field) is not None:
            add(key, page[field], q.fraction_z(page[field]), {"source": f"AA field {field}"}, "snapshot", f"{page_path}.{field}")
    if page.get("omniscience") is not None:
        accuracy, hallucination = page.get("omniscienceAccuracy"), page.get("omniscienceHallucinationRate")
        rebuilt = (q.omniscience_index_from_rates(accuracy, hallucination)
                   if accuracy is not None and (hallucination is not None or accuracy == 1.0) else None)
        # Reviewer 78: the reconstruction (A = c/T over all T questions, h = i/(T - c), partial answers only in T) is tested
        # against AA's published index; a residual beyond half AA's displayed 0.1-point precision stops the build.
        if rebuilt is not None and abs(rebuilt - page["omniscience"]) > OMNISCIENCE_TOLERANCE:
            raise ValueError(f"{model_id}: AA-Omniscience index {page['omniscience']} does not reconstruct from accuracy and hallucination rate ({rebuilt:.3f})")
        # E128: with every question correct the conditional hallucination rate is undefined and nothing is unanswered.
        unanswered = 0.0 if accuracy == 1.0 else (1.0 - accuracy) * (1.0 - hallucination) if rebuilt is not None else None
        add("omniscience", page["omniscience"], q.omniscience_index_z(page["omniscience"]),
            {"source": "AA Omniscience Index (O28)", "accuracy": accuracy, "hallucinationRate": hallucination, "indexFromRates": rebuilt,
             "unansweredOrPartialShare": unanswered, "abstentionPenalisedZ": max(0.0, page["omniscience"])},
            "snapshot", f"{page_path}.omniscience")
    for leaf in q.LEAVES:
        record = (tracks or {}).get((model_id, leaf.key))
        if record is not None:
            meta = record["sourceMeta"]
            add(leaf.key, record["value"], TRACK_UNITS[meta["unit"]](record["value"]),
                {"source": f"{meta['publisher']}: {meta['benchmark']}", "configuration": record.get("sourceLabel"), "effort": record.get("effort"),
                 "harness": record.get("harness") or meta["harness"], "url": record.get("url") or meta["url"], "publishedOn": record.get("publishedOn") or meta["updated"], "stderr": record.get("stderr"), "match": record.get("match"),
                 **({"categories": record["categories"]} if record.get("categories") else {}),
                 **({"weights": record["weights"]} if record.get("weights") else {}),
                 **({"note": record["note"]} if record.get("note") else {}),
                 # O227: a value read from the board's notes, not a table row, says so beside the leaf.
                 **({"recordType": record["provenance"]} if record.get("provenance") else {}),
                 # I50 M2: a board that lists the configuration more than once names its selection and the other rows.
                 **({"selection": record["selection"], "alternates": record["alternates"]} if record.get("alternates") else {}),
                 **({"cutoffDayRow": record["cutoffDayRow"]} if record.get("cutoffDayRow") else {})},
                "sweTracks", f"records[modelId={model_id}, leaf={leaf.key}].value")
    for leaf in q.LEAVES:
        entry = (supplements or {}).get((model_id, leaf.key))
        if leaf.key not in observations and entry is not None:
            add(leaf.key, entry["value"], SUPPLEMENT_UNITS[entry["unit"]](entry["value"]),
                {"source": entry.get("publisher") or entry["sourceType"], "sourceType": entry["sourceType"], "configuration": entry.get("configuration"),
                 "url": entry.get("url"), "publishedOn": entry.get("publishedOn")},
                entry.get("artifact", "leafEvidence"), entry.get("locator", f"supplements[modelId={model_id}, leaf={leaf.key}].value"))
    return {"observations": observations, "provenance": provenance, "clipAudit": audit}


def incomplete_entry(configuration: dict, evidence: dict) -> dict | None:
    """O36: a configuration's missing leaves, or None when it has the full benchmark set."""

    missing = [leaf.key for leaf in q.LEAVES if leaf.key not in evidence["observations"]]
    return {"id": configuration["id"], "name": configuration["name"], "effort": configuration.get("effort"), "missing": missing} if missing else None


def incomplete_configurations(configurations: list[dict], documents: dict) -> list[dict]:
    """O36: the configurations the ranking must list but not rank, each with the leaves it lacks after every source."""

    set_bug_hunt_scale(documents)
    pages = {page["model"]["slug"]: page["model"] for page in documents["snapshot"]["pages"]}
    bug_hunt_by_id = {item["modelId"]: item for item in documents["bugHunt"]["models"]}
    supplements, tracks = leaf_supplements(documents), track_records(documents)
    entries = [incomplete_entry(configuration, leaf_evidence(configuration["id"], configuration.get("effort"), pages[configuration["aaSlug"]],
                                                             documents["tb4"]["rows"],
                                                             bug_hunt_by_id.get(configuration["id"]), supplements, tracks))
               for configuration in configurations]
    return [entry for entry in entries if entry is not None]


def check_leaf_searches(incomplete: list[dict], documents: dict, release_day: date, frontier: frozenset = frozenset()) -> None:
    """O36: every leaf a cohort configuration lacks has a logged exhaustive search at most 7 days before the cutoff;
    for a frontier or near-frontier family the log also holds an open-web discovery step whose every candidate is
    resolved (I28)."""

    evidence = documents.get("leafEvidence") or {}
    log = {(item["modelId"], item["leaf"]): item for item in evidence.get("searches", [])}
    for row in incomplete:
        for leaf in row["missing"]:
            entry = log.get((row["id"], leaf))
            if entry is None or (release_day - date.fromisoformat(entry["searchedOn"])).days > LEAF_SEARCH_MAX_AGE_DAYS:
                raise ValueError(f"{row['id']}: no exhaustive search for {leaf} logged within {LEAF_SEARCH_MAX_AGE_DAYS} days of the cutoff (O36)")
            if row["id"] in frontier:
                check_open_web(row["id"], leaf, entry.get("openWeb"), (evidence.get("sourceRegistry") or {}).get(leaf, []))


OPEN_WEB_RESOLUTIONS = ("register", "reject")


def check_open_web(model_id: str, leaf: str, step: dict | None, registry: list) -> None:
    """I28: the open-web discovery step of a listed frontier family's search; a candidate is either a dated registry
    addition (its publisher is now registered for the leaf) or a dated rejection with a reason."""

    if not step or not step.get("queries"):
        raise ValueError(f"{model_id}: the {leaf} search logs no open-web discovery step (I28)")
    for candidate in step.get("candidates", []):
        if candidate.get("resolution") not in OPEN_WEB_RESOLUTIONS or not candidate.get("reason"):
            raise ValueError(f"{model_id}: open-web candidate {candidate.get('url')} for {leaf} is unresolved (I28)")
        if candidate["resolution"] == "register" and candidate.get("publisher") not in registry:
            raise ValueError(f"{model_id}: open-web candidate {candidate.get('url')} for {leaf} awaits its registry addition (I28)")


def row_components(page: dict, cai_record: dict | None, chart_rows: dict) -> tuple[dict, dict]:
    """Basket components for one configuration: seven Index evaluations, the Coding Agent Index and chart totals."""

    components, reconciliation = basket.index_components(basket.page_evaluations(page), (page.get("intelligenceIndexCost") or {}).get("total"))
    agent_index = basket.coding_agent_component(cai_record)
    if agent_index is not None:
        components[basket.CODING_AGENT_INDEX] = agent_index
    for slug, row in chart_rows.items():
        chart = basket.chart_component(row, source=CHART_SOURCES[slug])
        if chart is not None:
            components[slug] = chart
    return components, reconciliation


# E131: each source token field's mapping onto the exclusive canonical coordinates.
TOKEN_ONTOLOGY = {
    "intelligenceIndexEvaluations[].outputTokensPerTask": {"canonical": ["reasoning", "answer"], "mapping": "inclusive"},
    "canonicalIntelligenceIndexTokenCount.output": {"canonical": ["reasoning", "answer"], "mapping": "inclusive"},
    "canonicalIntelligenceIndexTokenCount.reasoning": {"canonical": ["reasoning"], "mapping": "exclusive"},
    "canonicalIntelligenceIndexTokenCount.answer": {"canonical": ["answer"], "mapping": "exclusive"},
    "canonicalIntelligenceIndexTokenCount.input": {"canonical": ["uncached input", "cache read", "cache write"], "mapping": "inclusive"},
}
INDEX_COMPONENTS = {**basket.INDEX_SDLC_TASKS, **basket.INDEX_RESIDUAL_TASKS}


def demand_registry(page: dict, admitted: list[str]) -> dict:
    """E124/E130/E131: set-identified demand populations from AA's public telemetry (never rescaled).

    The ten Intelligence Index executions are one population, conserved against
    AA's Index-wide token totals, with the excluded evaluations kept as residual
    demand; the Coding Agent Index is its own population (AA publishes no category
    telemetry for it). Output token fields are inclusive of reasoning and answer.
    """

    evaluations = {item.get("slug"): item for item in basket.page_evaluations(page)}
    outputs = {
        slug: evaluations[slug]["outputTokensPerTask"] * tasks
        for slug, tasks in INDEX_COMPONENTS.items()
        if (evaluations.get(slug) or {}).get("outputTokensPerTask") is not None
    }
    totals = page.get("canonicalIntelligenceIndexTokenCount") or {}
    inclusive = totals.get("output") is not None and totals.get("reasoning") is not None and totals.get("answer") is not None
    populations = {
        "intelligence-index": {
            "conservationTotalId": "canonicalIntelligenceIndexTokenCount",
            "conservationTotal": totals or None,
            "scoredComponents": [slug for slug in basket.INDEX_SDLC_TASKS if slug in admitted],
            "residualComponents": list(basket.INDEX_RESIDUAL_TASKS),
            "componentOutputTokens": outputs,
            "outputEqualsReasoningPlusAnswer": (totals["output"] == totals["reasoning"] + totals["answer"]) if inclusive else None,
        },
    }
    # E307 (reviewer 81): every admitted component outside the Index is a population of its own (the Coding Agent Index and,
    # where a ranking admits it, each chart-costed component such as ITBench-AA), and the registry must cover exactly the
    # admitted components.
    for component in [basket.CODING_AGENT_INDEX, *basket.CHART_COMPONENTS]:
        if component in admitted:
            populations[component] = {"conservationTotalId": None, "status": "no public category telemetry; demand unconstrained beyond its cost identity"}
    covered = set(populations["intelligence-index"]["scoredComponents"]) | (set(populations) - {"intelligence-index"})
    if covered != set(admitted):
        raise ValueError(f"the demand registry covers {sorted(covered)}, not the admitted components {sorted(admitted)} (E307)")
    return {
        "status": "set-identified feasible region; M_W not identified",
        "populations": populations,
        "scoredVector": "d_iW = sum over the admitted execution manifest: the admitted Index components' d_ie plus each separately admitted component's own demand (E307)",
        "tokenOntology": TOKEN_ONTOLOGY,
        "identities": "p . d_ie = C_ie for each component under AA's category-linear valuation (E157: a banded provider tariff needs band-allocated demand, unavailable, so tariff-corrected valuation and transport stay unidentified); the Index totals bound the sum over all ten Index executions only",
        "missingForIdentification": ["category-specific burn coefficients for each plan meter", "or a controlled measurement on a workload compatible with W"],
    }


# E158: what each component's published cost covers. AA prices the contestant model's provider-reported tokens; for
# GDP.pdf it states that judge calls, PDF preparation and OCR are excluded. Nothing else is stated, so it stays unknown.
COST_LABEL = "contestant-model API token cost for the SDLC basket (not total agent or workflow operating cost)"
COST_BOUNDARY_SOURCE = "https://artificialanalysis.ai/methodology/intelligence-benchmarking (fetched 2026-10-19)"
CHARGE_CLASSES = ("contestantModelTokens", "otherModelCalls", "externalTools", "executionEnvironment", "preparation", "grading")
COMPONENT_BOUNDARY = {"gdp-pdf": {"otherModelCalls": "excluded", "preparation": "excluded", "grading": "excluded"}}


def cost_boundary(component: str) -> dict:
    """One component's charge classes: included / excluded / not applicable / unknown (unknown unless documented)."""

    return {charge: "included" if charge == "contestantModelTokens" else COMPONENT_BOUNDARY.get(component, {}).get(charge, "unknown") for charge in CHARGE_CLASSES}


# E176: AA's documented metering and cache rules (methodology page, 2026-10-20).
TOKEN_METERING_UNPUBLISHED = "not published per configuration (AA: provider-reported token counts where available, a canonical-tokenizer fallback otherwise)"
CACHE_RATE_PROVENANCE = "AA's live measurement of the model's typical cache-hit rate, not the run's one-off rate (measurement window not published)"
METERING_BASES = ("provider-reported", "canonical-tokenizer fallback", "not published per configuration")
# E174/E175: source facts the registry pins (each source's own displayed dates and documented interval levels).
SOURCE_INTERVALS = [
    {"leaf": "terminalBench", "status": "captured", "level": "95% (tbench.ai: \"The whiskers span the 95% confidence interval\")", "stream": "S1M"},
]
SOURCE_DATES = {"LiveBench 2.0": {"release": "2026-10-14", "lastUpdated": "2026-10-18", "observedOn": "2026-10-20", "role": "retired quality source (O26)"}}


def valuation_contract(caveat: str | None) -> dict:
    """E157: AA's valuation is linear in token categories, so category totals suffice to reconcile it; a provider tariff
    banded by request (e.g. context length) needs band-allocated demand or a request ledger, which no source publishes."""

    return {
        "costSourceRule": "AA: provider-reported token counts priced per token category at AA's recorded prices, cache pricing included",
        "valuationSufficiency": "category totals sufficient for AA's published valuation",
        "providerBillingRule": "banded tariff not reflected in AA's cost (AA cost caveat)" if caveat else "not recorded",
        "tariffCorrectedValuation": "unidentified: billing-band allocation unavailable" if caveat else "not assessed: provider billing rule not recorded",
        "tariffAllocationSupport": "unavailable",
        # E176: how AA metered the tokens and valued cached input (AA does not say per configuration which basis applies).
        "tokenMeteringBasis": TOKEN_METERING_UNPUBLISHED,
        "cacheRateProvenance": CACHE_RATE_PROVENANCE,
    }


# E170: the valuation-basis gate. AA's Index cost reconciles exactly with the prices AA displays for the configuration
# at capture (cache writes at the input rate where AA lists no cache-write price; exact to 1e-15 for every ranked row of
# the 2026-10-17 snapshot), which identifies the prices AA applied. Price records registered beyond AA's displayed
# prices (E141) name superseded or promotional tariffs; when AA's cost reconciles with one of them instead, the join
# decides between exact revaluation and owner decision O29.
# E366: a banded (in-force long-context) record explains a cost that prices part of the demand at the provider's long
# rates; the gate tries such records after the flat check and before superseded ones, and the compatible outcome
# carries the implied band tokens and the record id. Nothing else changes.
VALUATION_TOLERANCE = 1e-9
# E366: an implied band count must sit within this of a whole number. AA publishes category costs as binary floats
# derived from integer token counts at few-decimal prices, so an exactly-solved count lands within ~1e-6 tokens of an
# integer (measured <= 2e-6 over the flipped rows); a non-integer solution (Fable 5.2) is ~0.15-0.85 tokens away. The
# relative 1e-9 (the VALUATION_TOLERANCE scale) with a 1e-6-token floor separates the two by orders of magnitude.
BAND_TOKEN_TOLERANCE = 1e-9
BAND_TOKEN_FLOOR = 1e-6
INPUT_CATEGORIES = {"input": "nonCacheInput", "cacheRead": "cacheRead", "cacheWrite": "cacheWrite"}
GATE_COMPATIBLE = "compatible as captured"
GATE_REVALUED = "compatible after evidenced revaluation"
GATE_NOT_IN_FORCE = "AA's applied price not in force at V (O29)"
GATE_UNVERIFIED = "valuation basis unverified"
GATE_SCORED = (GATE_COMPATIBLE, GATE_REVALUED)
BOUND_UNAVAILABLE = "unavailable: a category priced at zero when AA valued the cost is priced at V (E185)"
NOT_IN_FORCE_FLAGS = {"superseded": "AA cost at superseded price", "promotional": "AA cost at standard price during a promotion"}


# AA-published cache-write premiums over the input price, by provider (every captured row through 2026-11-01: OpenAI and Anthropic 1.25, Google none).
CACHE_WRITE_PREMIUM = {"openai": 1.25, "anthropic": 1.25}


def displayed_prices(page: dict) -> dict | None:
    """AA's displayed per-category prices (USD per 1M tokens); cache writes at the input rate where none is listed."""

    prices = {"input": page.get("price1mInputTokens"), "cacheRead": page.get("cacheHitPrice"), "output": page.get("price1mOutputTokens")}
    prices["cacheWrite"] = page.get("cacheWritePrice")
    if prices["cacheWrite"] is None and isinstance(prices["input"], (int, float)) and not isinstance(prices["input"], bool):
        # AA's pages carried a cacheWritePrice through the 2026-11-01 capture (1.25x the input price for every OpenAI and Anthropic
        # row, the input price for the others) and no longer do; its Index cost still prices writes that way, so the registered rule
        # supplies the price (2026-11-26) where the page lists none.
        prices["cacheWrite"] = prices["input"] * CACHE_WRITE_PREMIUM.get((page.get("creator") or {}).get("slug"), 1.0)
    # A cache category may be free (E185); uncached input and output must carry a price.
    valid = all(isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) and value >= 0 for value in prices.values())
    return prices if valid and prices["input"] > 0 and prices["output"] > 0 else None


def reconciles(page: dict, prices: dict) -> bool | None:
    """p . d = C on AA's Index categories, or None when the category costs or token totals are not published.

    The output cost over the output price gives the output tokens; the input categories' costs over their prices
    give implied tokens that must sum to the input total.
    """

    cost, tokens = page.get("intelligenceIndexCost") or {}, page.get("canonicalIntelligenceIndexTokenCount") or {}
    if any(cost.get(field) is None for field in (*INPUT_CATEGORIES.values(), "output")) or not tokens.get("input") or not tokens.get("output"):
        return None
    if prices["output"] <= 0:
        return False  # a priced output cost cannot come from a free output tariff
    if any(prices[key] == 0 and cost[field] > 0 for key, field in INPUT_CATEGORIES.items()):
        return False
    output = cost["output"] / prices["output"] * 1e6
    inputs = sum(cost[field] / prices[key] for key, field in INPUT_CATEGORIES.items() if prices[key] > 0) * 1e6
    # E185: a free input category hides its tokens, so the priced ones may only fall short of the input total.
    free = any(prices[key] == 0 for key in INPUT_CATEGORIES)
    input_ok = inputs <= tokens["input"] * (1 + VALUATION_TOLERANCE) if free else abs(inputs - tokens["input"]) <= VALUATION_TOLERANCE * tokens["input"]
    return abs(output - tokens["output"]) <= VALUATION_TOLERANCE * tokens["output"] and input_ok


def _band_count(value: float, total) -> int | None:
    """E366: a solved band count, or None unless it is a whole number within [0, total] (BAND_TOKEN_TOLERANCE)."""

    rounded = round(value)
    if abs(value - rounded) > max(BAND_TOKEN_FLOOR, BAND_TOKEN_TOLERANCE * abs(value)):
        return None
    return rounded if 0 <= rounded <= total else None


def reconciles_banded(page: dict, record: dict) -> dict | None:
    """E366: implied band tokens {input, output} under an in-force banded record, or None/False.

    Solves sum_f c_f/p_f = T_in + (m_in - 1) L_in and c_out/p_out = T_out + (m_out - 1) L_out at the record's short
    prices p (which must be AA's displayed prices). Returns the whole-number band tokens when both solve within
    [0, T]; False when the page is published but no such band explains it; None when the equations are
    unidentified (unpublished costs/totals, a malformed record, or differing per-category input multipliers -- E157:
    category totals cannot split those, with or without a declaration).
    """

    short, long_prices = record.get("prices"), record.get("longPrices")
    keys = (*INPUT_CATEGORIES, "output")
    if not isinstance(short, dict) or not isinstance(long_prices, dict) or set(short) != set(keys) or set(long_prices) != set(keys):
        return None
    if any(not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value) or value < 0 for value in (*short.values(), *long_prices.values())):
        return None
    declared = record.get("inputMultipliers")
    if declared is not None and (not isinstance(declared, dict) or set(declared) != set(INPUT_CATEGORIES)
                                 or any(not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value) for value in declared.values())):
        return None
    multipliers = {}
    for key in keys:
        if short[key] == 0:
            multipliers[key] = None
        elif long_prices[key] == 0:
            return False  # a priced category's cost cannot come from a free long tariff
        else:
            multipliers[key] = long_prices[key] / short[key]
    if declared is not None and any(abs(multipliers[key] - declared[key]) > VALUATION_TOLERANCE * max(1.0, abs(declared[key]))
                                     for key in INPUT_CATEGORIES if multipliers[key] is not None):
        return None  # the declared split does not match the registered long prices
    page_prices = displayed_prices(page)
    if page_prices is None:
        return None
    if any(page_prices[key] != short[key] for key in keys):
        return False  # the record's short tariff is not the tariff AA displays for this page
    cost, tokens = page.get("intelligenceIndexCost") or {}, page.get("canonicalIntelligenceIndexTokenCount") or {}
    if any(cost.get(field) is None for field in (*INPUT_CATEGORIES.values(), "output")) or not tokens.get("input") or not tokens.get("output"):
        return None
    if any(short[key] == 0 and cost[field] > 0 for key, field in INPUT_CATEGORIES.items()):
        return False
    # sum_f c_f/p_f - T_in = sum_f (m_f - 1) L_f is one equation in the three unknown category band counts, so
    # L_in is identified only when the priced input categories share one multiplier. A record's declaration of
    # differing multipliers does not identify it either (still E157): the split of the band across categories is
    # unpublished, so no aggregate solve is honest. That check sits after the mismatch return above.
    if declared is not None and len(set(declared.values())) > 1:
        return None
    input_mults = [multipliers[key] for key in INPUT_CATEGORIES if multipliers[key] is not None]
    if not input_mults or max(input_mults) - min(input_mults) > VALUATION_TOLERANCE * max(1.0, max(input_mults)):
        return None  # differing input multipliers (beyond float noise): L_in unidentified (E157)
    mult_in = input_mults[0]
    implied_in = sum(cost[field] / short[key] for key, field in INPUT_CATEGORIES.items() if short[key] > 0) * 1e6
    implied_out = cost["output"] / short["output"] * 1e6
    if mult_in == 1:
        if abs(implied_in - tokens["input"]) > VALUATION_TOLERANCE * tokens["input"]:
            return False
        band_in = 0
    else:
        band_in = _band_count((implied_in - tokens["input"]) / (mult_in - 1), tokens["input"])
        if band_in is None:
            return False
    if multipliers["output"] == 1:
        if abs(implied_out - tokens["output"]) > VALUATION_TOLERANCE * tokens["output"]:
            return False
        band_out = 0
    else:
        band_out = _band_count((implied_out - tokens["output"]) / (multipliers["output"] - 1), tokens["output"])
        if band_out is None:
            return False
    return {"input": band_in, "output": band_out}


def valuation_gate(page: dict, records: list[dict], captured_at: str | None) -> dict:
    """E170: the one outcome of joining the prices AA applied with the price records in force at the release cutoff V.

    v1's records in force at V are AA's displayed prices at capture. A component without published category costs
    (the Coding Agent Index, the chart components) is valued by AA at the configuration's listed prices, so it shares
    the Index outcome. Ratios r = in-force price / applied price run over categories with a positive Index cost.
    E366: after the flat check fails, in-force banded records are tried (outcome compatible as captured, with
    impliedBandTokens and the record id) before any superseded record.
    """

    in_force = displayed_prices(page)
    gate = {"inForce": {"source": "AA's displayed prices at capture", "observedAt": captured_at, "prices": in_force}, "factor": None, "bounds": None, "flag": None, "appliedRecord": None, "impliedBandTokens": None}
    if in_force is None:
        return {**gate, "outcome": GATE_UNVERIFIED, "flag": GATE_UNVERIFIED, "reason": "AA displays no complete price vector for the configuration"}
    check = reconciles(page, in_force)
    if check is not False:
        reason = "AA's Index category costs reconcile exactly with its displayed prices" if check else "category costs not published: AA's documented rule (listed prices) names the basis"
        return {**gate, "outcome": GATE_COMPATIBLE, "reason": reason}
    for record in records:
        if record.get("kind") != "banded":
            continue
        band = reconciles_banded(page, record)
        if isinstance(band, dict):
            applied = {key: record[key] for key in ("id", "tariffStatus", "effectiveFrom", "effectiveUntil", "threshold", "observedAt") if key in record}
            return {**gate, "outcome": GATE_COMPATIBLE, "appliedRecord": applied, "impliedBandTokens": band,
                    "reason": "AA's Index category costs reconcile with its displayed prices plus the in-force long-context band of the registered record (E366)"}
    cost = page["intelligenceIndexCost"]
    active = [key for key in in_force if cost[INPUT_CATEGORIES.get(key, key)] > 0]
    for record in records:
        if record.get("kind") == "banded" or not reconciles(page, record.get("prices") or {}):
            continue
        applied = {key: record[key] for key in ("id", "tariffStatus", "effectiveFrom", "effectiveUntil") if key in record}
        flagged = {**gate, "outcome": GATE_NOT_IN_FORCE, "appliedRecord": applied, "flag": NOT_IN_FORCE_FLAGS[record.get("tariffStatus", "superseded")],
                   "reason": "AA's cost reconciles with a registered price record that is not in force at V"}
        # E185: a free category that is now priced may carry demand no published total bounds.
        if any(record["prices"][key] == 0 and in_force[key] > 0 for key in in_force):
            return {**flagged, "bounds": {"status": BOUND_UNAVAILABLE}}
        ratios = {key: in_force[key] / record["prices"][key] for key in active}
        low, high = min(ratios.values()), max(ratios.values())
        if high - low <= VALUATION_TOLERANCE * high:
            return {**gate, "outcome": GATE_REVALUED, "factor": high, "appliedRecord": applied, "reason": "every priced category moved by one common factor; C' = k C for any demand mix"}
        # C'/C and M'/M are demand- and consumption-weighted means of the same ratios; a zero price in force has no finite Plan upper end.
        return {**flagged, "bounds": {"status": "available", "ratios": ratios, "apiCost": [low, high], "planCost": [low / high, high / low if low > 0 else None]}}
    return {**gate, "outcome": GATE_UNVERIFIED, "flag": GATE_UNVERIFIED, "reason": "AA's cost reconciles with neither its displayed prices nor a registered price record"}


def revalue(components: dict, factor: float) -> dict:
    """E170 outcome 2: every component's cost and reporting half-width scaled by the common price factor."""

    return {key: {**value, "costUsd": value["costUsd"] * factor, "halfWidthUsd": value["halfWidthUsd"] * factor} if value.get("costUsd") is not None else value for key, value in components.items()}


def restricted_cost(components: dict, workload_components: list[str]) -> float | None:
    """A configuration's cost on a workload's components, or None unless it has every one of them."""

    if any(components.get(component) is None for component in workload_components):
        return None
    return sum(components[component]["costUsd"] for component in workload_components)


def _observation_json(observation: q.Observation) -> dict:
    return {"z": observation.z, "halfWidth": observation.half_width, "low": observation.low, "high": observation.high}


def _summary_json(summary: q.QualitySummary) -> dict:
    return {
        "displayed": summary.displayed,
        "lower": summary.lower,
        "upper": summary.upper,
        "coverage": summary.coverage,
        "provisional": summary.provisional,
        "provisionalReasons": list(summary.provisional_reasons),
        "sweLeaves": summary.swe_leaves,
        "sweWeight": summary.swe_weight,
    }


# E322 (reviewer 87): capture proximity alone does not show that the chart and the model pages are one AA revision, so the
# fields both surfaces publish are reconciled: each chart point linked to a captured page must carry that page's total
# Index cost (relative tolerance) and its displayed Index (the page's unrounded Index within half a display unit).
STATE_COST_TOLERANCE = 0.01
STATE_INDEX_TOLERANCE = 0.5


def aa_state_reconciliation(points: list[dict], pages: list[dict]) -> dict:
    """E322: the chart against the model pages on their shared fields; a mismatch stops the build for a re-capture."""

    by_slug = {page["model"]["slug"]: page["model"] for page in pages if (page.get("model") or {}).get("slug")}
    checked, unlinked = [], []
    for point in points:
        page = by_slug.get((point.get("url") or "").rstrip("/").split("/")[-1]) if point.get("url") else None
        if page is None:
            unlinked.append(point["model_name"])
            continue
        cost, index = (page.get("intelligenceIndexCost") or {}).get("total"), page.get("intelligenceIndex")
        if cost is None or index is None:
            unlinked.append(point["model_name"])
            continue
        if abs(point["total_cost_usd"] - cost) > STATE_COST_TOLERANCE * cost or abs(float(point["intelligence_index_display"]) - index) > STATE_INDEX_TOLERANCE:
            raise ValueError(f"{point['model_name']}: the chart (Index {point['intelligence_index_display']}, ${point['total_cost_usd']}) and its model page "
                             f"(Index {index:.2f}, ${cost:.2f}) disagree, so they are not one AA state; re-capture both (E217, E322)")
        checked.append(point["model_name"])
    return {"reconciled": len(checked), "notOnACapturedPage": sorted(unlinked),
            "status": "chart and model pages agree on every shared field; points without a captured page are within the capture window only (E322)"}


def configuration_family(configuration: dict) -> str:
    """The AA family of a ranked configuration (its chart points' family); the name for a record without one."""

    return configuration.get("family") or configuration["name"]


# E318 (reviewer 84): the sibling screen compares AA's total Index cost, not this ranking's workload cost C_W or a Plan cost,
# so every disclosure names its comparison object; a sibling dearer on the Index but cheaper on C_W cannot be named by it.
SIBLING_BASIS = "lower AA total Index cost; workload- and Plan-cost ordering unverified (E318)"


def cheaper_siblings(configuration: dict, page: dict, points: list[dict], ranked_efforts: set | frozenset = frozenset()) -> list[str]:
    """E201/O33: same-family configurations AA plots at a lower total Index cost that are not ranked (not plotted on or
    near the frontier with every leaf, O51); ``ranked_efforts`` are the efforts of the family's ranked configurations."""

    total = (page.get("intelligenceIndexCost") or {}).get("total")
    if total is None:
        return []
    family = configuration_family(configuration)
    return [point["model_name"] for point in points
            if point.get("family") == family and point["total_cost_usd"] < total
            and point.get("effort") != configuration.get("effort") and point.get("effort") not in ranked_efforts]


COST_EVIDENCE_MAX_AGE_DAYS = 45
PRICE_RECORD_MAX_AGE_DAYS = 7
REPORT_SEARCH_MAX_AGE_DAYS = 7
# O167 (2026-11-01, on reviewer 84): two clocks. The three-stage research (O71, O75 as amended by O164) runs per cell once a
# month, so the latest all-provider three-stage search is at most a month old at the cutoff; the release-time clock (E218's
# 7 days) is met by it or by a later all-provider freshness check, a single-stage search for limit, price and metering
# changes. A change the check finds opens its provider's cells to a new three-stage search before the release.
RESEARCH_MAX_AGE_DAYS = 31
CAPTURE_GAP_MAX_DAYS = 7


def _instant(stamp: str) -> datetime:
    return datetime.fromisoformat(stamp.replace("Z", "+00:00"))


SOURCE_MAX_AGE_DAYS = 30  # O59: non-AA quality evidence, like the end-user report window


def source_clocks(documents: dict) -> list[dict]:
    """O59/O60: each non-AA quality source's capture instant and the source's own last update."""

    tracks = documents.get("sweTracks") or {}
    clocks = [{"source": f"{source['publisher']}: {source['benchmark']}", "artifact": "data/swe_tracks.json",
               "capturedAt": source.get("capturedAt") or tracks.get("capturedAt"), "sourceUpdated": source.get("updated")}
              # O225: a board whose every leaf has left the rankings (Vals: O221, O225) is evidence, not a quality source.
              for key, source in (tracks.get("sources") or {}).items() if key in q.ALL_LEAVES]
    scoreboard = documents.get("bugHuntScoreboard") or {}
    if scoreboard:
        clocks.append({"source": "Bug Hunt Bench scoreboard", "artifact": "data/bug_hunt_scoreboard.json", "capturedAt": scoreboard.get("capturedAt"),
                       "sourceUpdated": scoreboard.get("sourceUpdated")})
    tb4 = documents.get("tb4") or {}
    if tb4:
        # I58 M2: the leaderboard scrape's own instant, not the build stamp of the derived file.
        clocks.append({"source": "tbench.ai Terminal-Bench 4.1 leaderboard", "artifact": "data/tb4.json",
                       "capturedAt": (tb4.get("source") or {}).get("capturedAt") or tb4.get("observedAt"), "sourceUpdated": tb4.get("sourceUpdated")})
    cognition = (documents.get("leafEvidence") or {}).get("cognitionCapture")
    if cognition:
        clocks.append({"source": "Cognition: FrontierCode leaderboard", "artifact": cognition["file"], "capturedAt": cognition["capturedOn"],
                       "sourceUpdated": cognition.get("lastModified")})
    # I60 L6: an O68 re-read that found the board unchanged is printed beside the pinned capture's clock.
    rereads = {item["source"]: item for item in (documents.get("sourceRereads") or {}).get("rereads", [])}
    for clock in clocks:
        if clock["source"] in rereads:
            item = rereads[clock["source"]]
            clock["reRead"] = {"at": item["reReadAt"], "result": item["result"], "file": item["file"],
                               **({"lastModified": item["lastModified"]} if item.get("lastModified") else {})}
    return clocks


O71_STAGES = ("plain web search", "Claude's Deep Research", "Silver Bullet's Deep Research")
# O222 (2026-12-02): HyperResearch is the fourth stage; a search from O222_FROM on must run all four, an earlier one three.
O222_STAGES = O71_STAGES + ("HyperResearch",)
O222_FROM = "2026-12-02"


def required_stages(searched_on: str) -> tuple:
    """The O71 stages a search of that date must record (O71, O222)."""

    return O222_STAGES if searched_on >= O222_FROM else O71_STAGES


def staged(entry: dict) -> bool:
    """A search log entry that ran every stage its date requires (O71, O75, O222)."""

    return tuple(_stage_names(entry)) == required_stages(entry.get("searchedOn") or "")


def all_provider(entry: dict) -> bool:
    """An all-provider search: neither a single provider's nor a search of named cells (O222's targeted searches)."""

    return not entry.get("singleProvider") and not entry.get("targetedCells")
# I62 L6: the providers an O71 search must cover are derived from the cohort's developers (named as the plans' sellers).
PLAN_PROVIDER = {"Google DeepMind": "Google", "Moonshot AI": "Kimi"}
O71_FROM = "2026-10-25"
# Reviewer 76: an O46 ceiling is stored to four decimals, so its recomputation agrees within half a unit of the last place.
CEILING_TOLERANCE = 0.00005


def cohort_providers(configurations: list[dict]) -> set[str]:
    return {PLAN_PROVIDER.get(item["developer"], item["developer"]) for item in configurations if item.get("developer")}


def check_o71_search(policy: dict, providers: set[str] = frozenset()) -> None:
    """O71, O75, I61 L3: from O71 on, the all-provider search that sets the cutoff ran all three stages over every cohort
    provider's plans, and records each stage."""

    entries = [entry for entry in policy.get("searchLog") or [] if entry.get("searchedOn") and all_provider(entry)
               and not entry.get("freshnessCheck")]
    latest = max(entries, key=lambda entry: entry["searchedOn"], default=None)
    if latest is None or latest["searchedOn"] < O71_FROM:
        return
    stages = tuple(stage.get("stage") for stage in latest.get("stages") or [])
    if stages != required_stages(latest["searchedOn"]) or not all(stage.get("record") and stage.get("outcome") for stage in latest["stages"]):
        raise ValueError(f"the all-provider search of {latest['searchedOn']} does not record the O71 stages in order (O71, O75, O222)")
    missing = sorted(set(providers) - set(latest.get("providers") or []))
    if missing:
        raise ValueError(f"the all-provider search of {latest['searchedOn']} omits {', '.join(missing)} (O71)")


# Reviewer 74 M1: each first-party plan's seller, by the plan's name in plan_reports.json's listed plans.
PLAN_SELLER = {"Claude": "Anthropic", "ChatGPT": "OpenAI", "Google AI": "Google", "MiMo": "Xiaomi", "Kimi": "Kimi", "MiniMax": "MiniMax", "Muse Code": "Meta", "Token Plan": "Tencent"}  # E4a: Meta cells counted (Advisor finding); E4c: Tencent International Token Plan tiers listed (first-party plans exist; China CNY tiers unlisted, the build lists no non-USD plan)


def check_freshness(policy: dict, release_day: date) -> dict | None:
    """O167: the monthly three-stage clock and the release-time freshness checks. Returns the clocks for publication."""

    log = [entry for entry in policy.get("searchLog") or [] if entry.get("searchedOn")]
    staged_entries = [entry for entry in log if staged(entry)]
    three_stage = max((entry["searchedOn"] for entry in staged_entries if all_provider(entry)), default=None)
    if three_stage is None or three_stage < O71_FROM:
        return None
    if (release_day - date.fromisoformat(three_stage)).days > RESEARCH_MAX_AGE_DAYS:
        raise ValueError(f"the latest all-provider three-stage search, {three_stage}, is more than {RESEARCH_MAX_AGE_DAYS} days before the release cutoff {release_day} (O164, O167)")
    checks = [entry for entry in log if entry.get("freshnessCheck")]
    for check in checks:
        found = check.get("changesFound") or []
        if not isinstance(found, list) or not all(isinstance(item, dict) for item in found):
            raise ValueError(f"the freshness check of {check['searchedOn']} records changesFound as a string, not a list of typed change dicts (E375)")
        for provider in sorted({change["provider"] for change in found}):
            if not any(entry["searchedOn"] >= check["searchedOn"] and provider in (entry.get("providers") or []) for entry in staged_entries):
                raise ValueError(f"the freshness check of {check['searchedOn']} found a {provider} change with no three-stage search after it (O167)")
    return {"threeStage": three_stage, "freshnessCheck": max((entry["searchedOn"] for entry in checks), default=None)}


def _stage_names(entry: dict) -> list:
    return [stage.get("stage") if isinstance(stage, dict) else stage for stage in entry.get("stages") or []]


def plan_seller(plan: str) -> str | None:
    return next((seller for prefix, seller in PLAN_SELLER.items() if plan.startswith(prefix + " ")), None)


def o71_coverage(policy: dict, configurations: list[dict], listed_plans) -> dict:
    """O71, O75 (reviewer 74 M1): research coverage is keyed by model and plan, not provider. A cell (model, plan) is
    covered by an O71-era search log entry that ran all three stages, names the plan's seller and names the model (efforts
    pool, O87). Returns {"cells": n, "uncovered": [(model, plan)]} over every cohort model's sellers' current plans."""

    plans = [plan for plan in listed_plans if "(" not in plan]
    entries = [entry for entry in policy.get("searchLog") or [] if (entry.get("searchedOn") or "") >= O71_FROM and staged(entry)]
    cells, uncovered = 0, []
    for model, provider in sorted({(configuration_family(item), PLAN_PROVIDER.get(item["developer"], item["developer"]))
                                   for item in configurations if item.get("developer")}):
        for plan in (plan for plan in plans if plan_seller(plan) == provider):
            cells += 1
            if not any(model in (entry.get("models") or []) and provider in (entry.get("providers") or [])
                       and plan in (entry.get("plans") or plans) for entry in entries):
                uncovered.append((model, plan))
    return {"cells": cells, "uncovered": uncovered}


def cell_search_dates(policy: dict, listed_plans) -> dict:
    """O161 (2026-11-01): each (model, plan) cell's latest staged (O71) search date, from the entries that name the model
    and the plan's seller (and the plan, when the entry lists plans). A cell's report window ends there."""

    plans = [plan for plan in listed_plans if "(" not in plan]
    entries = [entry for entry in policy.get("searchLog") or [] if (entry.get("searchedOn") or "") >= O71_FROM and staged(entry)]
    dates = {}
    for entry in entries:
        for model in entry.get("models") or []:
            for plan in entry.get("plans") or plans:
                if plan_seller(plan) in (entry.get("providers") or []):
                    dates[(model, plan)] = max(dates.get((model, plan), ""), entry["searchedOn"])
    return dates


def check_o71_coverage(policy: dict, configurations: list[dict], listed_plans) -> dict:
    coverage = o71_coverage(policy, configurations, listed_plans)
    if coverage["uncovered"]:
        cells = "; ".join(f"{model} on {plan}" for model, plan in coverage["uncovered"])
        raise ValueError(f"no three-stage O71 search names these cohort model and plan cells (O71, O75): {cells}")
    return coverage


def check_o222_unrouted(policy: dict, configurations: list[dict], routes: list[dict], listed_plans) -> list[tuple]:
    """O222 (2026-12-02), as amended by O224: a cohort configuration with no route record is not ranked on the Plan basis,
    and from O222_FROM on every such model's cell on each of its seller's listed plans must be named by a four-stage
    search. Returns the cells."""

    if not any((entry.get("searchedOn") or "") >= O222_FROM for entry in policy.get("searchLog") or []):
        return []
    routed = [model for route in routes for model in route.get("modelIds") or []]
    plans = [plan for plan in listed_plans if "(" not in plan]
    entries = [entry for entry in policy.get("searchLog") or [] if (entry.get("searchedOn") or "") >= O222_FROM and staged(entry)]
    cells, uncovered = [], []
    for item in configurations:
        if not item.get("developer") or any(item["id"] == model or item["id"].startswith(model + "-") for model in routed):
            continue
        model, provider = configuration_family(item), PLAN_PROVIDER.get(item["developer"], item["developer"])
        for plan in (plan for plan in plans if plan_seller(plan) == provider):
            if (model, plan) in cells:
                continue
            cells.append((model, plan))
            if not any(model in (entry.get("models") or []) and provider in (entry.get("providers") or [])
                       and plan in (entry.get("plans") or plans) for entry in entries):
                uncovered.append((model, plan))
    if uncovered:
        raise ValueError("these cells of configurations left out of the Plan ranking for lack of a route have no four-stage search (O222, O224): " + "; ".join(f"{model} on {plan}" for model, plan in uncovered))
    return cells


def check_rereads(documents: dict) -> None:
    """I60 L6: an O68 re-read record must name, by hash, the pinned capture the build uses; a record left behind by a
    newer capture stops the build (the tests compare each 'unchanged' result with the re-read file, `reread_matches`)."""

    for item in (documents.get("sourceRereads") or {}).get("rereads", []):
        key, *path = item["pinnedKey"].split(".")
        pinned = documents.get(key) or {}
        for part in path:
            pinned = (pinned or {}).get(part)
        if pinned != item["pinnedSha256"]:
            raise ValueError(f"{item['source']}: the O68 re-read at {item['reReadAt']} was compared with a capture ({item['pinnedSha256'][:12]}) that is not the pinned one ({str(pinned)[:12]})")


def _compared_hash(document: dict, fields: list[str]) -> str:
    return hashlib.sha256(json.dumps({field: document.get(field) for field in fields}, sort_keys=True).encode()).hexdigest()


def reread_matches(item: dict, root: Path = ROOT) -> bool:
    """Whether a re-read file equals the pinned capture: the file hash, or for a scrape the hash of its compared fields
    (recorded from the pinned scrape, which is not committed; checked against it too where it is present)."""

    reread = (root / item["file"]).read_bytes()
    if item["compare"] == "sha256":
        return hashlib.sha256(reread).hexdigest() == item["pinnedSha256"]
    pinned = root / item["pinned"]
    if pinned.exists() and _compared_hash(json.loads(pinned.read_bytes()), item["compare"]) != item["comparedSha256"]:
        return False
    return _compared_hash(json.loads(reread), item["compare"]) == item["comparedSha256"]


def check_bug_hunt_dates(records: list[dict], release_day: date) -> str | None:
    """O69, I60 L3: a Bug Hunt record dated after the cutoff's day stops the build; one dated on the cutoff's day has no
    recorded instant, so it stops too. Returns the newest record date, printed beside the scoreboard's clock."""

    days = [record["reportedOn"] for record in records if record.get("reportedOn")]
    for record in records:
        day = record.get("reportedOn")
        if day and date.fromisoformat(day) >= release_day:
            raise ValueError(f"Bug Hunt record {record['modelId']} is dated {day}, not before the release cutoff's day {release_day} (O69)")
    return max(days) if days else None


def check_source_clocks(clocks: list[dict], release_day: date, cutoff: datetime) -> None:
    """O59: a non-AA source is captured at most 30 days before the cutoff; O60: a capture after the cutoff stands only
    when the source's own last update is dated before the cutoff's day, so the capture shows the board as of the cutoff."""

    for clock in clocks:
        stamp = clock["capturedAt"]
        if not stamp:
            raise ValueError(f"{clock['source']}: no capture instant recorded (O59)")
        if (release_day - date.fromisoformat(stamp[:10])).days > SOURCE_MAX_AGE_DAYS:
            raise ValueError(f"{clock['source']}: captured {stamp[:10]}, more than {SOURCE_MAX_AGE_DAYS} days before the release cutoff {release_day} (O59)")
        # A date-only stamp on the cutoff's day cannot be placed after it.
        after = _instant(stamp) > cutoff if "T" in stamp else date.fromisoformat(stamp) > release_day
        updated = clock["sourceUpdated"]
        if after and not (updated and date.fromisoformat(updated[:10]) < release_day):
            raise ValueError(f"{clock['source']}: captured {stamp} after the release cutoff, and the source's last update "
                             f"({updated or 'not recorded'}) does not predate the cutoff's day (O60)")


# E267: the effort names AA prints; any other parenthesis after a model name is not a recognised form. Since the
# 2026-10-30 capture AA capitalises them and writes the fallback inside the parenthesis ("(Max, Default Fallback)").
AGENT_EFFORTS = "minimal|low|medium|high|xhigh|max|persistent"  # E4a: persistent is its own configuration, never another effort
_KEYED_EFFORT = re.compile(rf" \(\{{'reasoning_effort': '(?P<effort>{AGENT_EFFORTS})'\}}\)\Z")
_PLAIN_EFFORT = re.compile(rf" \((?P<effort>{AGENT_EFFORTS})(?:, default fallback)?\)\Z", re.IGNORECASE)
# O54: the owner stated that AA's effort-less MiMo-V2.6-Pro configuration is high, so a record at high is exact too.
# O140: MiMo-V2.6-Flash has one documented reasoning mode, thinking on by default, which AI Coding Daily's "High" row is.
OWNER_STATED_EFFORT = {"mimo-v2-6-pro": "high", "kimi-k3-1-pro": "max", "mimo-v2-6-flash": "high"}  # O66: Kimi K3.1 Pro at max


def parse_agent_label(label: str) -> dict | None:
    """E267: "<agent> - <model>[ (<effort>)][ ({'reasoning_effort': '<effort>'})][ (with fallback)]", read whole; a label
    naming more than one model (" + ") is never an exact record and parses to None."""

    agent, separator, rest = label.partition(" - ")
    if not separator or " + " in rest:
        return None
    rest = rest.removesuffix(" (with fallback)")
    efforts = []
    for pattern in (_KEYED_EFFORT, _PLAIN_EFFORT):
        if match := pattern.search(rest):
            efforts.append(match["effort"].lower())
            rest = rest[:match.start()]
    if len(set(efforts)) > 1:
        return None
    return {"agent": agent, "model": rest, "effort": efforts[0] if efforts else None}


def exact_agent_records(configuration: dict, agent_records) -> list[str]:
    """E267: the Coding Agent Index records that are this configuration's exact record: one model, the configuration's
    model identity (with or without the "Claude " prefix and the fallback token) and its effort."""

    family = configuration.get("family") or configuration["name"]
    names = {family, family.removeprefix("Claude ")}
    efforts = {configuration.get("effort")}
    if configuration.get("effort") is None and configuration["id"] in OWNER_STATED_EFFORT:
        efforts.add(OWNER_STATED_EFFORT[configuration["id"]])
    found = []
    for label in agent_records:
        parsed = parse_agent_label(label)
        if parsed and parsed["model"] in names and parsed["effort"] in efforts:
            found.append(label)
    return sorted(found)


def agent_safety(record: dict | None) -> dict | None:
    """O63 (owner decision, 2026-10-25): blocked attempts (AA's hard stops) and attempts a fallback model finished, summed
    over the record's components, with the fallback models. Disclosed and flagged; never a cost or quality change."""

    if record is None:
        return None
    safeties = [component.get("safety") for component in record.get("components") or []]
    if any(safety is None for safety in safeties):
        return {"status": "not captured"}
    attempts = sum(component.get("attempts") or 0 for component in record["components"])
    blocked = sum(safety["blocked"] or 0 for safety in safeties)
    fallback = sum(safety["fallback"] or 0 for safety in safeties)
    return {"status": "flagged" if blocked or fallback else "none", "attempts": attempts, "blocked": blocked, "fallback": fallback,
            "fallbackModels": sorted({model for safety in safeties for model in safety["fallbackModels"]})}


def check_agent_manifest(captured: list[dict], manifest: dict) -> None:
    """O64 (I56 M1): a closed world. Every Coding Agent Index row AA lists is registered by its row id in the reviewed
    manifest; a new row, a changed label, a row AA no longer lists or two rows sharing a label stops the build."""

    rows = manifest["rows"]
    labels = [record["label"] for record in captured]
    if duplicates := sorted({label for label in labels if labels.count(label) > 1}):
        raise ValueError(f"AA lists more than one Coding Agent Index row under the label(s) {duplicates} (O64)")
    problems = [f"{record['label']!r} (id {record['id']}) is not in the manifest" for record in captured if record["id"] not in rows]
    problems += [f"id {record['id']} is registered as {rows[record['id']]['label']!r} but AA now labels it {record['label']!r}"
                 for record in captured if record["id"] in rows and rows[record["id"]]["label"] != record["label"]]
    problems += [f"{row['label']!r} (id {row_id}) is registered but AA no longer lists it" for row_id, row in rows.items()
                 if row_id not in {record["id"] for record in captured}]
    if problems:
        raise ValueError("review the Coding Agent Index manifest (O64): " + "; ".join(problems))


def agent_record_for(configuration: dict, mapping: dict, agent_records, manifest: dict | None = None) -> str | None:
    """E267 (I50 H1, I51 M1, I52 M1): the configuration's Coding Agent Index record is derived from the capture: its one
    exact record. A pin is only a recorded choice among several exact records; a pin that is not an exact record, or
    several exact records with no pin, stops the build. No pin can price a row from another configuration's record."""

    exact = exact_agent_records(configuration, agent_records)
    if manifest is not None:
        # O64: the reviewed manifest decides; the E267 grammar is a cross-check, and any disagreement stops the build.
        registered = sorted(row["label"] for row in manifest["rows"].values()
                            if row["classification"] == "exact" and row.get("configurationId") == configuration["id"])
        if registered != exact:
            raise ValueError(f"{configuration['id']}: the manifest registers {registered} as its Coding Agent Index record(s) "
                             f"but the E267 grammar reads {exact} (O64)")
    pin = (mapping.get(configuration["id"]) or {}).get(basket.CODING_AGENT_INDEX)
    if pin is not None and pin not in exact:
        raise ValueError(f"{configuration['id']}: its Coding Agent Index pin {pin!r} is not an exact record; exact: {exact} (E267)")
    if pin is None and len(exact) > 1:
        raise ValueError(f"{configuration['id']}: AA's Coding Agent Index has several exact records {exact}; pin the choice (E267)")
    return pin or (exact[0] if exact else None)


def set_bug_hunt_scale(documents: dict) -> dict | None:
    """O170: the release's Bug Hunt scale from the live board (every run), set before any Bug Hunt leaf is read."""

    rows = (documents.get("bugHuntScoreboard") or {}).get("rows")
    return q.bug_hunt_scale(rows) if rows else None


def assemble(configurations: list[dict], documents: dict, *, release_day: date, pinned: list[str] | None = None) -> dict:
    """Evidence, admission, basket costs and Plan routes for every ranked configuration (no anchors yet)."""

    bug_hunt_scale = set_bug_hunt_scale(documents)
    pages = {page["model"]["slug"]: page["model"] for page in documents["snapshot"]["pages"]}
    bug_hunt_by_id = {item["modelId"]: item for item in documents["bugHunt"]["models"]}
    agent_records = {item["label"]: item for item in documents["codingAgents"]["configurations"]}
    chart_rows = {item["slug"]: {row["model"]: row for row in item["rows"]} for item in documents["costCharts"]["evaluations"]}
    mapping = documents["configurationMap"]["rows"]
    manifest = documents["codingAgentsManifest"]
    check_agent_manifest(documents["codingAgents"]["configurations"], manifest)
    agent_labels = {configuration["id"]: agent_record_for(configuration, mapping, agent_records, manifest) for configuration in configurations}
    # E208: a route inherits the token-category mix its source publishes for the measured workload.
    sources = documents["planRoutes"].get("sourceEvidence") or {}
    routes = [
        {**route, "workloadMix": sources[route["sourceEvidenceId"]]["workloadMix"]}
        if "workloadMix" not in route and (sources.get(route.get("sourceEvidenceId")) or {}).get("workloadMix") else route
        for route in documents["planRoutes"]["routes"]
    ]
    # O32: only end-user reports dated in the release's report window count toward admission.
    window = (documents["planRoutes"].get("evidencePolicy") or {}).get("reportingWindow")
    # O91: acknowledged accounting-fault windows apply to controlled measurements as well as to user reports.
    faults = ((documents["planRoutes"].get("evidencePolicy") or {}).get("reportEligibilityProfile") or {}).get("accountingFaultDays") or []
    # E213: one release cutoff; the report window is the 30 days ending on it (the evidence search cutoff is recorded apart).
    if window and window["end"] != release_day.isoformat():
        raise ValueError(f"the report window must end on the release cutoff {release_day} (E213), not {window['end']}")
    # E218: end-user reports are searched up to at most 7 days before the release cutoff, like the cohort capture (E211).
    policy = documents["planRoutes"].get("evidencePolicy") or {}
    searched = policy.get("searchCutoff")
    # I51 L6, I52 L1: the search cutoff is the date of the latest all-provider search in the log, never a free-standing date.
    all_provider_dates = [entry["searchedOn"] for entry in policy.get("searchLog") or [] if all_provider(entry)]
    if searched and searched != max(all_provider_dates, default=None):
        raise ValueError(f"the search cutoff {searched} is not the date of the latest all-provider search in the search log (E218)")
    # I77 L5: the registry's "as of" date is the evidence search cutoff it was last brought up to, never a stale stamp.
    if searched and documents["planRoutes"].get("asOf") and documents["planRoutes"]["asOf"] != searched:
        raise ValueError(f"the route registry is dated {documents['planRoutes']['asOf']}, not its search cutoff {searched} (E218)")
    check_o71_search(policy, cohort_providers(configurations))
    research_clocks = check_freshness(policy, release_day)
    research_coverage = None
    if any((entry.get("searchedOn") or "") >= O71_FROM for entry in policy.get("searchLog") or []):
        research_coverage = check_o71_coverage(policy, configurations, (documents.get("planReports") or {}).get("listedPlans") or {})
    check_o222_unrouted(policy, configurations, documents["planRoutes"]["routes"], (documents.get("planReports") or {}).get("listedPlans") or {})
    # O81: the build decides every O71 cell's admission from the report table, and refuses an unsupported report route.
    # O87: cells are keyed by the model (the configuration's AA family), so reports at any effort pool.
    families = {item["id"]: configuration_family(item) for item in configurations}
    reports = plan_admission.canonical_plans(documents.get("planReports") or {"reports": []}, policy.get("planAliases"))
    allowance_cells = plan_admission.evaluate(reports, policy.get("reportEligibilityProfile") or {}, release_day, families,
                                              cell_search_dates(policy, (documents.get("planReports") or {}).get("listedPlans") or {}))
    plan_admission.check_routes(documents["planRoutes"]["routes"], allowance_cells, set(families), plan_routes.REPORT_KINDS, families)
    plan_routes.check_same_model_routes(documents["planRoutes"], families)
    change_records = plan_admission.profile_records(policy.get("reportEligibilityProfile") or {})
    plan_admission.check_change_flags(documents["planRoutes"]["routes"], change_records)
    plan_admission.check_change_records(documents["planRoutes"]["routes"], change_records, release_day)
    plan_routes.check_lower_of_routes(documents["planRoutes"])
    plan_routes.check_source_rereads(documents["planRoutes"], release_day)
    # I51 L7: an O46 ceiling is recomputed from its recorded credits, rate and fee, so the stored multiple cannot drift.
    for route in documents["planRoutes"]["routes"]:
        if route.get("evidenceClass") == plan_routes.QUOTA_CEILING_CLASS:
            ceiling = route["quotaCredits"] * route["usdPerBillionCredits"] / 1e9 / route["planPriceUsd"]
            if abs(ceiling - route["valueMultiple"]) > CEILING_TOLERANCE:
                raise ValueError(f"{route['id']}: the stored multiple {route['valueMultiple']} is not the quota ceiling {ceiling:.4f} (O46)")
        # O198: a published dollar limit is recomputed from its recorded monthly limit and fee, at the seller's listed prices.
        if route.get("evidenceClass") == plan_routes.DOLLAR_LIMIT_CLASS:
            limit = route["monthlyLimitUsd"] / route["planPriceUsd"]
            if abs(limit - route["valueMultiple"]) > CEILING_TOLERANCE:
                raise ValueError(f"{route['id']}: the stored multiple {route['valueMultiple']} is not the published dollar limit {limit:.4f} (O198)")
    if window and (not searched or (release_day - date.fromisoformat(searched)).days > REPORT_SEARCH_MAX_AGE_DAYS):
        raise ValueError(f"end-user reports were last searched on {searched}, more than {REPORT_SEARCH_MAX_AGE_DAYS} days before the release cutoff {release_day} (E218)")
    # E216: the AA model-page snapshot and the price records are at most 45 days old at the release cutoff (the chart
    # and catalog capture that defines the cohort has its own 7-day gate, E211).
    # The price records decide which tariff is in force at V (E170), so they share the cohort capture's 7-day gate.
    for name, stamp, limit in (("AA model-page snapshot", documents["snapshot"].get("capturedAt"), COST_EVIDENCE_MAX_AGE_DAYS),
                               ("price records", documents["priceRecords"].get("observedAt"), PRICE_RECORD_MAX_AGE_DAYS)):
        if stamp and (release_day - date.fromisoformat(stamp[:10])).days > limit:
            raise ValueError(f"the {name} ({stamp[:10]}) is more than {limit} days old at the release cutoff {release_day} (E216)")
    # O59/O60: the non-AA quality sources have their own capture clock. The cutoff instant is the pinned clock on the
    # release day, otherwise the end of that day.
    now = utcnow()
    clocks = source_clocks(documents)
    check_rereads(documents)
    newest = check_bug_hunt_dates(documents["bugHunt"]["models"], release_day)
    for clock in clocks:
        if clock["source"] == "Bug Hunt Bench scoreboard":
            clock["newestRowDate"] = newest
    check_source_clocks(clocks, release_day, now if now.date() == release_day else datetime.combine(release_day, time.max, tzinfo=timezone.utc))
    # E217: the model pages (costs and AA-run leaves) and the chart that defines the cohort describe one AA state.
    chart, pages_at = (documents.get("frontierCapture") or {}).get("captured_at"), documents["snapshot"].get("capturedAt")
    if chart and pages_at and abs(_instant(chart) - _instant(pages_at)).total_seconds() > CAPTURE_GAP_MAX_DAYS * 86400:
        raise ValueError(f"the AA chart capture ({chart}) and model-page snapshot ({pages_at}) are more than {CAPTURE_GAP_MAX_DAYS} days apart (E217)")
    # I57 M1: the Coding Agent Index and cost-chart captures price the basket, so they describe the same AA state too, and
    # none is taken after the release cutoff (O65: AA data read after the cutoff moves the cutoff and is re-captured).
    cutoff = now if now.date() == release_day else datetime.combine(release_day, time.max, tzinfo=timezone.utc)
    for name, stamp in (("Coding Agent Index capture", (documents.get("codingAgents") or {}).get("capturedAt")),
                        ("cost-chart capture", (documents.get("costCharts") or {}).get("capturedAt")),
                        *((("AA frontier chart capture", chart),) if chart else ())):
        if pages_at and not stamp:
            raise ValueError(f"the {name} carries no capture instant (E217)")
        if stamp and pages_at and abs(_instant(stamp) - _instant(pages_at)).total_seconds() > CAPTURE_GAP_MAX_DAYS * 86400:
            raise ValueError(f"the {name} ({stamp}) and model-page snapshot ({pages_at}) are more than {CAPTURE_GAP_MAX_DAYS} days apart (E217)")
        if stamp and _instant(stamp) > cutoff:
            raise ValueError(f"the {name} ({stamp}) was taken after the release cutoff (O65)")
    price_records = documents["priceRecords"]["records"]
    points = (documents.get("frontierCapture") or {}).get("points", [])
    rows, supplements, tracks = [], leaf_supplements(documents), track_records(documents)
    check_captured_footnotes(documents.get("frontierCapture"), documents.get("aaFootnotes"))
    check_capture_twins(documents.get("frontierCapture"))
    aa_state = aa_state_reconciliation(points, documents["snapshot"].get("pages", []))
    # I89 L4, I90 L6: the editorial roster (the cohort roster O51, the same in every command), not every configuration-map row.
    check_register_subjects(documents.get("aaFootnotes"), {item["id"] for item in documents.get("roster") or []} | {item["id"] for item in configurations})
    check_shared_labels(mapping)
    carried_ids = {page["id"] for page in documents["snapshot"]["pages"] if page.get("carried")}  # the snapshot's carried page wrappers
    check_regime_bounds(documents["planRoutes"]["routes"], {item["id"]: pages.get(item["aaSlug"]) for item in configurations}, change_records,
                        carried_ids=carried_ids)
    check_surface_notes(documents, documents.get("aaFootnotes"))
    for configuration in configurations:
        model_id, effort = configuration["id"], configuration.get("effort")
        page = pages.get(configuration["aaSlug"])
        if page is None:
            raise ValueError(f"{model_id}: AA model page {configuration['aaSlug']} is missing from the pinned snapshot")
        # E267: the agent record is derived from the capture; a row without a chart label in the map has no chart cost (flagged).
        labels = mapping.get(model_id) or {}
        evidence = leaf_evidence(model_id, effort, page, documents["tb4"]["rows"], bug_hunt_by_id.get(model_id), supplements, tracks)
        # E370: a carried stub takes no AA-sourced cost, the Coding Agent Index included, so it gets no agent record.
        components, reconciliation = row_components(
            page,
            None if model_id in carried_ids else agent_records.get(agent_labels[model_id]),
            {slug: chart_rows.get(slug, {}).get(labels.get(slug)) for slug in basket.CHART_COMPONENTS},
        )
        # E366: a banded record scopes a model line (aaSlugs); a superseded record scopes one configuration (aaSlug).
        gate = valuation_gate(page, [item for item in price_records if item.get("aaSlug") == configuration["aaSlug"] or configuration["aaSlug"] in item.get("aaSlugs", [])], documents["snapshot"].get("capturedAt"))
        if gate["outcome"] == GATE_REVALUED:
            components = revalue(components, gate["factor"])
        candidates = plan_routes.route_candidates(model_id, effort, routes, release_day, window=window, faults=faults, families=families)
        if gate["outcome"] == GATE_NOT_IN_FORCE:
            # O29: the Plan cost divides only by a multiple valued on the row's own (superseded) price record.
            for candidate in candidates:
                if candidate["route"].get("valuationPriceRecord") != gate["appliedRecord"].get("id"):
                    candidate.update(grade="diagnostic", valuation="different")
        rows.append({
            "valuationGate": gate,
            "page": page,
            "routeCandidates": candidates,
            **configuration,
            "evidence": evidence,
            "summary": q.summarize(evidence["observations"]),
            "components": components,
            "indexReconciliation": reconciliation,
            "configurationMapped": model_id in mapping,
            # O63: AA's safety-refusal outcomes on the row's Coding Agent Index record, disclosed and flagged only.
            "agentSafety": agent_safety(agent_records.get(agent_labels[model_id])),
            "routeSelection": plan_routes.favorable_selection(candidates),
            # O100, O106: the registered class of every AA note on the row's chart point, model page, Coding Agent Index record
            # and cost-chart rows (and their charts), combined (the build stops on an unregistered note).
            # O109: the notes by surface; the class is combined after admission, from the admitted components only.
            "aaNoteSources": note_sources(configuration, page, agent_records.get(agent_labels[model_id]), documents, labels),
            "aaNote": chart_footnote(configuration, points),
            "admissionTable": plan_routes.admission_table(model_id, effort, routes, release_day, window, faults, families),
        })
    # O36: only configurations with every leaf are ranked; the rest stay listed with their missing leaves and searches.
    incomplete = [entry for entry in (incomplete_entry(row, row["evidence"]) for row in rows) if entry is not None]
    check_leaf_searches(incomplete, documents, release_day, frozenset(row["id"] for row in rows if row.get("frontierFamily")))
    # O41: a listed frontier or near-frontier family keeps its assembled evidence for the separated indicative value.
    listed = [row for row in rows if incomplete_entry(row, row["evidence"]) is not None and row.get("frontierFamily")]
    rows = [row for row in rows if incomplete_entry(row, row["evidence"]) is None]
    # O33: several efforts of one family can be ranked; only unranked cheaper configurations (an O36-incomplete one
    # included) are listed as unchecked.
    ranked_efforts: dict[str, set] = {}
    for row in rows:
        ranked_efforts.setdefault(configuration_family(row), set()).add(row.get("effort"))
    for row in rows:
        row["cheaperSiblings"] = cheaper_siblings(row, row["page"], points, ranked_efforts[configuration_family(row)])
    ids = [row["id"] for row in rows]
    admission = basket.admission_panel({row["id"]: row["components"] for row in rows}, ids)
    admitted = admission["admitted"]
    # E184: a deferred migration keeps the frozen admitted set; the newly admissible components stay pending.
    deferred = [component for component in admitted if pinned is not None and component not in pinned]
    # O169 (2026-11-01, on reviewer 92): an admitted component stays in the workload until the next re-freeze whatever its
    # coverage does meanwhile (entrants without its cost, failed reconstructions); a row lacking it is a subset row (O17),
    # and the component's coverage is re-tested only at the next freeze. The frozen components below the admission
    # threshold at this refresh are published, never acted on.
    below = [component for component in pinned or [] if component not in admitted]
    admitted = ([component for component in basket.TARGET_COMPONENTS if component in pinned] if pinned is not None
                else [component for component in admitted if component not in deferred])
    main = basket.workload_hash(admitted)
    for row in rows + listed:
        row["aaNoteClass"] = admitted_note_class(row, admitted, documents.get("aaFootnotes"))
        row["aaUncountedNotes"] = uncounted_notes(row, admitted, documents.get("aaFootnotes"))
        row["cost"] = basket.row_cost(row["components"], admitted)
        selected = row["routeSelection"]["selected"]
        row["plan"] = plan_routes.plan_cost(row["cost"]["costUsd"], selected, release_day)
    return {
        "rows": rows, "admission": admission, "admitted": admitted, "deferred": [{"component": component, "reason": DEFERRED_MIGRATION} for component in deferred],
        "frozenBelowThreshold": [{"component": component, "status": FROZEN_BELOW} for component in below],
        "mainWorkload": main, "releaseDay": release_day.isoformat(), "tb4Rows": documents["tb4"]["rows"], "incomplete": incomplete, "listed": listed,
        "cognition": documents.get("cognitionFrontierCode") or {"v1_1": {"data": {}}},
        "fallbackPrices": documents.get("fallbackPrices") or {},
        "sourceClocks": clocks,
        "aaStateReconciliation": aa_state,
        "planAllowanceCells": allowance_cells,
        "planResearchCoverage": research_coverage,
        "planResearchClocks": research_clocks,
        "bugHuntScale": bug_hunt_scale,
        # O166: the previous release's published coverage for this ranking (None at the first v3 release).
        "previousRankingCoverage": documents.get("previousRankingCoverage"),
        # O144, O146: the route registry and its shared token mix, for the route brackets.
        "planRoutes": documents["planRoutes"]["routes"],
        "changeRecords": change_records,
        "costMix": documents["planRoutes"].get("costMix"),
        "codingAgents": documents.get("codingAgents"),
        "pages": documents["snapshot"]["pages"],
    }


DEFERRED_MIGRATION = "anchor migration unavailable — insufficient valuation-eligible references (E184)"
FROZEN_BELOW = "below the two-thirds admission threshold at this refresh; stays admitted until the next re-freeze (O169), rows lacking it are subset rows"


def assemble_for_release(configurations: list[dict], documents: dict, frozen: dict, *, release_day: date) -> dict:
    """E184: assemble, deferring a main-workload migration whose new workload could not be anchored.

    A component that gained admission since the anchors were frozen stays pending, and the release publishes on
    the frozen workload, when the new workload has fewer than two valuation-eligible anchor references; any other
    workload change is an ordinary migration (run `freeze`).
    """

    assembled = assemble(configurations, documents, release_day=release_day)
    frozen_components = frozen["workloads"][frozen["mainWorkload"]]["components"]
    gained = set(assembled["admitted"]) > set(frozen_components)
    # O169: a frozen component that lost coverage stays admitted until the next re-freeze, so only a gain whose new
    # workload can be anchored is a migration; every other change publishes on the frozen workload.
    if assembled["mainWorkload"] != frozen["mainWorkload"] and (not gained or len(anchor_population(assembled, assembled["admitted"], freezing=True)) < MIN_ANCHOR_REFERENCES):
        return assemble(configurations, documents, release_day=release_day, pinned=frozen_components)
    return assembled


def workload_catalog(assembled: dict) -> dict:
    """Every workload a ranked row is scored on: the main workload and any O17 subset workloads."""

    catalog = {assembled["mainWorkload"]: {"components": list(assembled["admitted"]), "role": "main"}}
    for row in assembled["rows"]:
        workload = row["cost"]["workload"]
        if workload is not None and workload not in catalog:
            catalog[workload] = {"components": list(row["cost"]["components"]), "role": "subset"}
    return catalog


PLAN_ROW_RULE = ("O219 (amending O48): the Plan basis ranks each configuration once, on its most favorable plan: of the plans on which "
                 "it has an eligible (non-diagnostic) route, each plan's route chosen by the official comparator among that plan's "
                 "candidates (E85, E88), the plan whose route gives the lowest Plan cost (a tie keeps the comparator's choice, then the "
                 "plan name); its other plans are disclosed as alternatives, never ranked; a configuration with no eligible route has "
                 "no Plan row and is listed as not ranked on the Plan basis (O224, amending O13 and O219)")


def plan_slug(plan: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", plan.lower()).strip("-")


def plan_variants(assembled: dict) -> dict:
    """O48 as amended by O219: the Plan-basis population, one row per configuration (``<configuration>@<plan>``) on its most
    favorable plan, carrying the configuration's evidence and cost with that plan's selected route; ``configurationId`` names
    the configuration and ``representative`` is always true (kept for the row contract)."""

    rows = []
    for row in assembled["rows"]:
        selection = row["routeSelection"]
        plan = selection.get("plan")
        if selection["selected"] is None:
            continue  # O224: no eligible route, no Plan row (never an API-cost fallback)
        rows.append({
            **row,
            "id": f"{row['id']}@{plan_slug(plan)}",
            "configurationId": row["id"],
            "planName": plan,
            "plan": plan_routes.plan_cost(row["cost"]["costUsd"], selection["selected"], date.fromisoformat(assembled["releaseDay"])),
            "representative": True,
        })
    return {**assembled, "rows": rows}


def basis_cost_on(row: dict, workload_components: list[str], basis: str) -> float | None:
    """E152: a row's cost on a workload, typed by basis: the API sum A, or P = A / m with the row's selected
    displayed multiple m (a configuration without a selected route has no Plan cost, O224)."""

    return restricted_cost(row["components"], workload_components) if basis == "api" else _plan_cost_on(row, workload_components)


def _plan_cost_on(row: dict, workload_components: list[str]) -> float | None:
    cost = restricted_cost(row["components"], workload_components)
    if cost is None:
        return None
    selected = row["routeSelection"]["selected"]
    return None if selected is None else cost / plan_routes.comparison_multiple(selected["route"])


# --------------------------------------------------------------------------
# 2. Frozen anchors and bar references
# --------------------------------------------------------------------------


def _gated_box(row: dict, low: float, high: float, basis: str) -> intervals.Box | None:
    """E170: a row's admissible box after the valuation-basis gate, or None when it is not interval-eligible.

    A row on an unverified basis competes at its published record, flagged provisional so it never earns a label but
    can still deny one (E222: O25 protects the published record). A row on a price not in force at V (O29) competes
    over the hull of its published record and its current-tariff bound, flagged provisional likewise.
    """

    gate, summary = row["valuationGate"], row["summary"]
    if gate["outcome"] == GATE_NOT_IN_FORCE and blocker_domain(gate, basis) is None:
        return None
    # O94: a row whose AA cost omits a pricing term competes over [C, factor x C] and earns no label (like O29); O98: a
    # caveat without a stated factor competes over [C, infinity) (every label test reads a competitor's lower cost, C).
    if aa_cost_caveat(row):
        factor = caveat_factor(row)
        high, gate_provisional = (math.inf if factor is None else high * factor), True
    else:
        gate_provisional = False
    provisional = summary.provisional or gate["outcome"] == GATE_UNVERIFIED or gate_provisional
    if gate["outcome"] == GATE_NOT_IN_FORCE:
        ratio_low, ratio_high = blocker_domain(gate, basis)
        low, high, provisional = low * min(1.0, ratio_low), high * max(1.0, ratio_high), True
    return intervals.Box(row["id"], low, high, summary.lower, summary.upper, provisional)


FOOTNOTE_KINDS = ("pricing omission", "not a pricing omission")


def classify_footnote(note: str | None, register: dict | None) -> dict | None:
    """O100: an AA chart footnote's registered class, looked up by its exact text; the build stops on an unregistered or
    changed note (a closed-world register on the O64 pattern, never a keyword reading)."""

    if not note:
        return None
    entry = next((item for item in (register or {}).get("notes", []) if item.get("text") == note), None)
    if entry is None:
        raise ValueError(f"unregistered AA footnote: {note!r}; classify it in data/aa/aa_footnote_register.json (O100)")
    if entry.get("kind") not in FOOTNOTE_KINDS or (entry.get("factor") is not None and not entry["factor"] >= 1.0):
        raise ValueError(f"AA footnote register entry needs a kind in {FOOTNOTE_KINDS} and a factor of at least 1 or null (O100): {note!r}")
    return entry


def chart_footnote(configuration: dict, points: list[dict]) -> str | None:
    """I84 M1: the footnote the chart capture itself records for the configuration's point (family and effort), which the
    reconciliation inventory's note must equal; without a captured point the inventory's note stands."""

    notes = {point["footnote"] for point in points if point.get("footnote") and point.get("family") == configuration_family(configuration)
             and point.get("effort") == configuration.get("effort")}
    matched = any(point.get("family") == configuration_family(configuration) and point.get("effort") == configuration.get("effort") for point in points)
    if len(notes) > 1 or (matched and next(iter(notes), None) != configuration.get("aaNote")):
        raise ValueError(f"{configuration['id']}: AA footnote differs between the reconciliation inventory and the chart capture (O100)")
    return configuration.get("aaNote")


# I86 L4: O103 binds every AA capture later than the captures it was decided on (the 2026-10-25 release captures).
O103_AFTER = "2026-10-25T09:56:47Z"
NOTE_SURFACES = {
    "snapshot": lambda document: [page["model"] for page in document.get("pages", [])],
    "codingAgents": lambda document: [document, *document.get("configurations", [])],
    "costCharts": lambda document: [item for evaluation in document.get("evaluations", []) for item in (evaluation, *evaluation.get("rows", []))],
}


def check_surface_notes(documents: dict, register: dict | None) -> None:
    """O103, I85 L2, I86 L1: an AA capture taken after O103 must record the verbatim notes AA prints (``notes``, an empty
    list allowed) on every row, page and chart (the Coding Agent Index and each cost chart included), and every note must
    be registered (O100); the build stops otherwise."""

    for key, items_of in NOTE_SURFACES.items():
        document = documents.get(key) or {}
        if not document.get("capturedAt") or _instant(document["capturedAt"]) <= _instant(O103_AFTER):
            continue
        for item in items_of(document):
            if not isinstance(item.get("notes"), list):
                raise ValueError(f"{key}: a capture after O103 records no notes for a row or chart; capture AA's notes verbatim (O103)")
            for note in item["notes"]:
                classify_footnote(note, register)


# I86 L4: the fields only a frontier list carries (its position and the near-gap arithmetic) are not compared.
TWIN_LIST_FIELDS = {"order", "tier", "intelligence_gap", "cost_ratio"}


def check_shared_labels(mapping: dict) -> None:
    """I90 L5: no two configurations share one basket-chart label (a shared label prices both from one row)."""

    for slug in basket.CHART_COMPONENTS:
        seen: dict[str, str] = {}
        for model_id, labels in sorted(mapping.items()):
            label = (labels or {}).get(slug)
            if label is not None and seen.setdefault(label, model_id) != model_id:
                raise ValueError(f"{slug}: {seen[label]} and {model_id} share the label {label!r} (I90 L5)")


def check_regime_bounds(routes: list[dict], pages: dict, records: list[dict], carried_ids: frozenset | set = frozenset()) -> None:  # pages keyed by configuration ID
    """O110, I90 L1: a route's ``modelLaunchedOn`` equals AA's release date for its model, and its ``scheduleFrom`` is the
    date of a recorded change for its provider (the schedule's start); the build stops otherwise. Only configuration
    IDs in ``carried_ids`` (E370 carried stubs, which fold no release date) are exempt from the date check."""

    for route in routes:
        launched = route.get("modelLaunchedOn")
        model = (route.get("modelIds") or [None])[0]
        # E370/WBS 2.1: a carried stub page (slug/effort/notes only) folds no release date, so modelLaunchedOn cannot
        # be checked against it; only ids the snapshot marks carried are exempt, any other page is checked exactly.
        if launched is not None and model in pages and model not in carried_ids:
            page = pages[model]
            if page is None or page.get("releaseDate") != launched:
                raise ValueError(f"route {route['id']}: modelLaunchedOn {launched} is not AA's release date {(page or {}).get('releaseDate')} (I90 L1)")
        schedule = route.get("scheduleFrom")
        if schedule is not None and not any(record["date"][:10] == schedule and record.get("provider") == route.get("provider") for record in records):
            raise ValueError(f"route {route['id']}: scheduleFrom {schedule} is no recorded change for its provider (I90 L1)")


def check_register_subjects(register: dict | None, known: set) -> None:
    """I88 L1: every configuration a chart-level note's ``appliesTo`` names is a known configuration (the build stops on a
    typo, a family name or any other ID that would silently match no row)."""

    for entry in (register or {}).get("notes", []):
        unknown = sorted(set(entry.get("appliesTo") or []) - known)
        if unknown:
            raise ValueError(f"AA note register entry {entry.get('text')!r} applies to unknown configurations {unknown} (I88 L1)")


def check_capture_twins(capture: dict | None) -> None:
    """I85 L3: each frontier and near-frontier entry equals its twin in ``points`` (same page URL and circle) on every shared
    field but its list position, the footnote included; the build stops otherwise."""

    points = {(point.get("url"), point.get("circle_id")): point for point in (capture or {}).get("points", [])}
    for entry in (capture or {}).get("frontier", []) + (capture or {}).get("near_frontier", []):
        twin = points.get((entry.get("url"), entry.get("circle_id")))
        if twin is None or any(entry.get(key) != twin.get(key) for key in (set(entry) | set(twin)) - TWIN_LIST_FIELDS
                               if not key.startswith("nearest_frontier")):
            raise ValueError(f"{entry.get('model_name')}: the chart capture's frontier list entry differs from its point (I85 L3)")


def check_captured_footnotes(capture: dict | None, register: dict | None) -> None:
    """O100, I84 M1: every footnote the chart capture records, on any point, is registered; the build stops otherwise."""

    for point in (capture or {}).get("points", []) + (capture or {}).get("frontier", []) + (capture or {}).get("near_frontier", []):
        classify_footnote(point.get("footnote"), register)


def page_notes(page: dict | None) -> list[str]:
    """O103, O106: the notes a post-O103 capture records on a model page."""

    return list((page or {}).get("notes") or [])


def basket_label(capture: dict | None, labels: dict, slug: str, configuration: dict | None = None, points: list[dict] | tuple = ()) -> str | None:
    """I87 L4: a row's mapped label on a basket cost chart, which must name a row the chart holds; I88 L3: a null label while
    the chart holds a row named as the configuration ("Name (effort)") would silently drop its cost and notes. The build
    stops on either. I89 L2: the configuration's name on AA's charts is its point's name in the chart capture (same family
    and effort), with "Name (effort)" as a fallback."""

    label = labels.get(slug)
    evaluation = next((item for item in (capture or {}).get("evaluations", []) if item.get("slug") == slug), None)
    models = {row.get("model") for row in (evaluation or {}).get("rows", [])}
    if label is not None and evaluation is not None and label not in models:
        raise ValueError(f"{slug}: the configuration map's label {label!r} names no row on the captured chart (I87 L4)")
    expected = {f"{configuration.get('name')} ({configuration.get('effort')})"} | {point.get("model_name") for point in points
                if point.get("family") == configuration_family(configuration) and point.get("effort") == configuration.get("effort")} if configuration else set()
    if label is None and configuration and expected & models:
        raise ValueError(f"{slug}: the chart holds a row for {configuration['id']} but the configuration map gives it no label (I88 L3)")
    # I90 L5: when the chart holds the configuration's own row, the label must name it, not another configuration's row.
    if label is not None and configuration and expected & models and label not in expected:
        raise ValueError(f"{slug}: {configuration['id']}'s label {label!r} names another row than its own ({sorted(expected & models)}) (I90 L5)")
    return label


def chart_notes(capture: dict | None, labels: dict, slug: str, configuration: dict | None = None, points: list[dict] | tuple = ()) -> list[str]:
    """O106: the notes on the row's own row of one basket cost chart."""

    label = basket_label(capture, labels, slug, configuration, points)
    evaluation = next((item for item in (capture or {}).get("evaluations", []) if item.get("slug") == slug), {})
    return [note for row in evaluation.get("rows", []) if label is not None and row.get("model") == label for note in row.get("notes") or []]


def chart_level_notes(capture: dict | None, labels: dict, slug: str) -> list[str]:
    """O106, I87 L3: the notes printed on one basket cost chart that holds the row (they name no row themselves)."""

    evaluation = next((item for item in (capture or {}).get("evaluations", []) if item.get("slug") == slug), {})
    # I90 L6: only on a chart that actually holds the row's label.
    holds = labels.get(slug) is not None and any(row.get("model") == labels[slug] for row in evaluation.get("rows", []))
    return list(evaluation.get("notes") or []) if holds else []


def note_sources(configuration: dict, page: dict | None, record: dict | None, documents: dict, labels: dict) -> dict:
    """O106, O108, O109: a row's AA notes by surface: always (the chart footnote and the model page), and per basket component
    its own row's notes and the notes printed for that whole chart or index."""

    charts = documents.get("costCharts") or {}
    agents = documents.get("codingAgents") or {}
    return {
        "always": [configuration.get("aaNote"), *page_notes(page)],
        "rows": {basket.CODING_AGENT_INDEX: list((record or {}).get("notes") or []), **{slug: chart_notes(charts, labels, slug, configuration, (documents.get("frontierCapture") or {}).get("points", [])) for slug in basket.CHART_COMPONENTS}},
        "shared": {basket.CODING_AGENT_INDEX: list(agents.get("notes") or []) if record else [], **{slug: chart_level_notes(charts, labels, slug) for slug in basket.CHART_COMPONENTS}},
        # O108, I89 L3: notes on charts outside the basket, disclosed only.
        "other": {evaluation["slug"]: [*(note for row in evaluation.get("rows", []) if row.get("model") == labels.get(evaluation["slug"]) for note in row.get("notes") or []),
                                      *chart_level_notes(charts, labels, evaluation["slug"])]
                  for evaluation in charts.get("evaluations", []) if evaluation.get("slug") not in basket.CHART_COMPONENTS and labels.get(evaluation.get("slug")) is not None},
    }


def uncounted_notes(row: dict, admitted: list[str], register: dict | None = None) -> list[dict]:
    """O108, O109, I89 L3: the row's notes that change nothing (a pending component's, or a chart outside the basket's),
    published as disclosures with their surface."""

    sources = row.get("aaNoteSources") or {}
    pending = [{"surface": slug, "note": note, "reason": "component not admitted to this ranking's cost workload (O109)"}
               for kind in ("rows", "shared") for slug, notes in (sources.get(kind) or {}).items() if slug not in admitted for note in notes]
    other = [{"surface": slug, "note": note, "reason": "chart outside the cost basket (O108)"} for slug, notes in (sources.get("other") or {}).items() for note in notes]
    # I90 L6: each disclosure carries its registered class and factor.
    return [{**item, **{key: entry.get(key) for key in ("kind", "factor")}} for item in pending + other
            if (entry := classify_footnote(item["note"], register)) is not None]


def admitted_note_class(row: dict, admitted: list[str], register: dict | None) -> dict | None:
    """O109 (2026-10-28): the row's note class from its chart footnote, its model page and the components admitted to this
    ranking's cost workload; a pending component's notes change nothing until it is admitted."""

    sources = row.get("aaNoteSources") or {"always": [row.get("aaNote")], "rows": {}, "shared": {}}
    return combined_note_class([*sources["always"], *(note for slug in admitted for note in sources["rows"].get(slug, []))],
                               [note for slug in admitted for note in sources["shared"].get(slug, [])], register, row["id"])


def combined_note_class(notes: list[str | None], shared: list[str], register: dict | None, model_id: str | None = None) -> dict | None:
    """O106: every registered note on the row's AA surfaces; a pricing omission anywhere makes the row an O94 row, with the
    largest stated factor, or none when any omission states none (O98). I87 L3: a note printed for a whole chart or index
    (``shared``) names no row, so as a pricing omission it applies only to the configurations its register entry lists in
    ``appliesTo``, and the build stops on one that lists none."""

    classes = [entry for note in dict.fromkeys(note for note in notes if note) if (entry := classify_footnote(note, register))]
    for note in dict.fromkeys(shared):
        entry = classify_footnote(note, register)
        if entry["kind"] == "pricing omission":
            if not entry.get("appliesTo"):
                raise ValueError(f"chart-level AA pricing note {note!r} must list the configurations it applies to (appliesTo, I87 L3)")
            if model_id in entry["appliesTo"]:
                classes.append(entry)
    omissions = [entry for entry in classes if entry["kind"] == "pricing omission"]
    if not omissions:
        return classes[0] if classes else None
    factors = [entry.get("factor") for entry in omissions]
    return {"kind": "pricing omission", "text": " ".join(entry["text"] for entry in omissions),
            "factor": None if None in factors else max(factors)}


def aa_cost_caveat(row: dict) -> str | None:
    """E141, O94, O100, O106: AA's own notes when their registered class is a pricing omission, else None."""

    entry = row.get("aaNoteClass") or {}
    return entry.get("text") if entry.get("kind") == "pricing omission" else None


def caveat_factor(row: dict) -> float | None:
    """O94, O100: the registered factor of the omitted pricing term (the largest the note states); None when the row has no
    caveat or the note states no factor (O98: the row then competes over [C, infinity))."""

    return (row.get("aaNoteClass") or {}).get("factor") if aa_cost_caveat(row) else None


def provider_claimed(row: dict) -> bool:
    """E233: a row with a leaf taken from the model provider's own published result (O36's last source)."""

    return any(source.get("sourceType") == "model_provider_claim" for source in row["evidence"]["provenance"].values())


def blocker_domain(gate: dict, basis: str) -> tuple[float, float] | None:
    """E183/E185: the current-tariff ratio range a blocker's box is widened by, or None when it cannot be constructed.
    E339 (on reviewer 95): an established positive lower ratio with no finite upper end is a domain, [low, infinity), like
    O98's factorless caveat; the interval decisions then settle what a finite witness or the lower bound settles."""

    bounds = gate["bounds"]
    if bounds["status"] != "available":
        return None
    low, high = bounds["apiCost" if basis == "api" else "planCost"]
    return (low, math.inf if high is None else high) if low > 0 else None


def api_candidates(assembled: dict, components: list[str] | None = None) -> list[tuple[dict, float, float]]:
    """The rows (with their cost range) R_W admits on the API basis before the valuation gate: ranked rows with FullCost on
    the main workload (E37), or on the subset workload of ``components`` (E190)."""

    found = []
    for row in assembled["rows"]:
        cost = row["cost"] if components is None else basket.row_cost(row["components"], components)
        on_workload = components is not None or cost["workload"] == assembled["mainWorkload"]
        if cost["fullCost"] and on_workload and anchor_math.scoreable(cost["lowUsd"]):
            found.append((row, cost["lowUsd"], cost["highUsd"]))
    return found


def adverse_hull(assembled: dict, row: dict) -> dict | None:
    """O196 (reviewer 154): for a Plan row whose selected route a detected change may have superseded (a blocker, E228), the
    adverse or unclear limit, price or credit changes after its evidence, with their combined worst-case factor on the
    multiple (None: no factor stated, so the cost is open above); None when the route is current or the changes are benign."""

    selected = row["routeSelection"]["selected"]
    release_day = date.fromisoformat(assembled["releaseDay"]) if assembled.get("releaseDay") else None
    if selected is None or not plan_routes.label_denied(selected, release_day):
        return None
    earliest = selected.get("earliestEvidenceDate") or selected.get("evidenceDate")
    return plan_admission.adverse_changes(selected["route"], assembled.get("changeRecords", []), earliest, release_day)


def plan_candidates(assembled: dict) -> list[tuple[dict, float, float]]:
    """The rows R_W admits on the Plan basis before the valuation gate: FullCost on the main workload and an identified,
    finite M_W (E106 PlanIntervalEligible)."""

    found = []
    for row in assembled["rows"]:
        selected = row["routeSelection"]["selected"]
        cost = row["cost"]
        if selected is None or not cost["fullCost"] or cost["workload"] != assembled["mainWorkload"]:
            continue
        bounds = plan_routes.identified_bounds(selected)
        # E138: an unrecorded or different valuation basis is never interval-eligible.
        if bounds is None or not anchor_math.scoreable(bounds[1]) or selected["valuation"] not in {"release", "revalued"}:
            continue
        high = cost["highUsd"] / bounds[0]
        # O196: a flagged route that an adverse change postdates may cost more than its published record, so it competes over
        # [C, C / factor] (or [C, infinity) with no stated factor); it still earns no label and denies one only across the hull.
        hull = adverse_hull(assembled, row)
        if hull is not None:
            high = math.inf if hull["factor"] is None else high / hull["factor"]
        found.append((row, cost["lowUsd"] / bounds[1], high))
    return found


def _boxes(candidates: list[tuple[dict, float, float]], basis: str) -> list[intervals.Box]:
    return [box for row, low, high in candidates if (box := _gated_box(row, low, high, basis)) is not None]


def api_boxes(assembled: dict, components: list[str] | None = None) -> list[intervals.Box]:
    """R_W on the API basis as admissible boxes."""

    return _boxes(api_candidates(assembled, components), "api")


def plan_boxes(assembled: dict) -> list[intervals.Box]:
    """R_W on the Plan basis as admissible boxes."""

    return _boxes(plan_candidates(assembled), "plan")


# E192: the bar is a quality level. A configuration on the frontier it tests can never be beaten there, so a
# configuration reference made the cheapest-above-the-bar output its own answer (version 1, superseded before release).
BAR_POLICY = {
    "policyId": "quality-quartile-ladder",
    "version": 3,
    "selectionMode": "deterministic at anchor freeze, before any bar outcome is computed",
    "populationRule": "non-provisional ranked configurations with a displayed quality",
    "order": "displayed quality ascending, then configuration ID",
    "position": "lower quartile, lower median (the headline bar) and upper quartile, each the displayed quality at zero-based position floor((n - 1) * k / 4), k = 1, 2, 3 (O34)",
    "reference": "the displayed quality at each ladder position, frozen as a level; the configuration at that position is recorded for audit and competes like any other",
    "minimumPopulation": 2,
    "emptyPopulation": "fewer than two population configurations: no bar pinned; the bar is published as unavailable",
    "ladderPopulation": "fewer than four population configurations: only the headline bar is pinned, because the quartile positions would coincide with it (E215)",
    "nonTautology": "a frozen level is never a configuration, so no bar can return its setter by construction; whether a result compares alternatives is published per result (possibleQualifierN, E198)",
    "lifetime": "fixed for the anchor version; replaced only by a versioned re-freeze that publishes old- and new-bar results on the common evaluable panel",
}
BAR_ID = "bar:median-quality"
MIN_BAR_POPULATION = 2
# E215: below four configurations the quartile positions coincide with the headline's, so only the headline is pinned.
MIN_LADDER_POPULATION = 4


# O34: the ladder of frozen levels, the median first (it is the headline bar). Each level is the displayed quality at
# zero-based position floor((n - 1) * k / 4) of the ascending population, so k = 2 is the lower median.
BAR_LADDER = (
    (BAR_ID, 2, "lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)"),
    ("bar:lower-quartile-quality", 1, "lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)"),
    ("bar:upper-quartile-quality", 3, "upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)"),
)


def bar_levels(assembled: dict) -> tuple[list[str], list[dict]]:
    """E156/E192/O34: the bar population and the frozen quality ladder, chosen before any bar outcome is computed."""

    rows = [row for row in assembled["rows"] if row["summary"].displayed is not None and not row["summary"].provisional]
    ordered = sorted(rows, key=lambda row: (row["summary"].displayed, row["id"]))
    if len(ordered) < MIN_BAR_POPULATION:
        return [row["id"] for row in ordered], []
    bars = []
    for bar_id, quarter, rule in BAR_LADDER:
        if quarter != 2 and len(ordered) < MIN_LADDER_POPULATION:
            continue
        row = ordered[(len(ordered) - 1) * quarter // 4]
        # E352 (reviewers 127, 128): the setter's analytic quality SD is frozen with the bar, so the pointwise screen pairs the frozen
        # level with the noise of the observation that set it.
        bars.append({"id": bar_id, "level": row["summary"].displayed, "levelConfiguration": row["id"], "levelSd": quality_sd(row), "rule": rule})
    return [row["id"] for row in ordered], bars


# E160: the registered rule that selects each workload's anchor references (separate from workload admission).
ANCHOR_POLICY = {
    "policyId": "complete-evidence-panel",
    "version": 15,  # a15: re-frozen for the 2026-12-26/27 re-capture (v3.14.0; cohort 41 ids from research/2026-12-27-refresh/aa/cohort.json; the previous a14 objects are kept in research/2026-12-27-refresh/release/previous-anchors/ for the O12 dual run); a14: re-frozen for the 2026-12-17 re-capture (the 38-row cohort: Muse Ember 1.1, GPT-6.3 Astra and Tencent Hy4 Flash enter, nine O145-retained rows stay listed, and the AI Coding Daily leaf follows the board weights at 80 points, O236; the previous a13 objects are kept in research/2026-12-17-ember-1-1-admission/e4c/previous-anchors/ for the O12 dual run); a13: re-frozen for O230 and O231 (VulcanBench joins every ranking and Argo-Bench the AI Coding Daily ranking, so leaf weights and the ranked populations change); a12: re-frozen for O227 and O228 (Claude Fable 5.2 (max) enters the LiveBench leaf from its site note, and the AI Coding Daily leaf becomes 90 points with Improve-Speed, so leaf scores and the ranked populations change); a11: re-frozen for O225 (Vibe Code Bench leaves the max-effort ranking, whose leaf weights and ranked population change); a10: re-frozen for O223 (the 2026-12-03 re-capture: the cohort moves to the new cutoff and O145 drops the 14 retained configurations, so every ranked population changes); a9: re-frozen for O224 (no API-cost fallback: a configuration without an eligible Plan route has no Plan row; the Plan rule text changes, its reference population does not); a8: re-frozen for O222 (GPT-6.2 Sol and Astra gain their O45 ChatGPT routes, so their Plan rows leave the API-cost fallback); a7: re-frozen for O221 (Code Migration leaves the max-effort ranking, whose ranked population grows); a6: re-frozen for O220 (GDPval-AA and AA-LCR leave every ranking, so the ranked populations grow); a5: re-frozen for O219 (the Plan anchors over one row per configuration, on its most favorable plan); a4: O170's 0-100 Bug Hunt scale
    "populationRule": "ranked configurations with complete cost evidence (exact cost, no AA missing- or declined-task marker) on every component of the workload at the freeze cutoff; on the main workload this is the admission reference panel",
    "planRule": "the same configurations' ranked plan rows (one per configuration, on its most favorable plan, O219) whose displayed Plan cost is measured (a controlled measurement or concordant reports, O157); owner assumptions are scored on these anchors and flagged, and are outside the Plan clip gate; a configuration without an eligible route has no Plan row (O224)",
    "gateRule": "on each basis, the clip-gate population G (E312) also excludes a ranked row whose configuration fails the valuation part of anchor eligibility: E170 outcome 3 or 4 (valuationGate.outcome not in GATE_SCORED: GATE_NOT_IN_FORCE or GATE_UNVERIFIED) and, from the anchor freeze that applies it, an O94 pricing omission (aa_cost_caveat(row) true). No re-freeze can take such a row as a reference (E184), so the O120 remedy cannot reach it (analog of O157 and O29); O120's remedy applies to anchor-eligible rows (E380). The row stays ranked, is scored on the frozen anchors with its cost score clipped to 0-100, and keeps its flags and its E183/E222 blocker treatment unchanged. It is listed per gate entry in valuationOutsideGate with its reason, cost, side (above/below), factor to the anchor, whether it exceeds the factor-2 limit, its unclipped cost score and value, and the rank it would have without clipping. A non-holding review flag fires when the valuation-outside rows beyond an anchor exceed max(1, 10% of the ranking's ranked rows on that basis), or when any such row's clipped and unclipped ranks differ; it never holds a release. Partial-evidence rows (E37) stay in G.",
    "minimumReferences": 2,
    "belowMinimum": "anchors unavailable: configurations on that workload get no cost score (the main workload must meet the minimum)",
    "lifetime": "reference IDs and costs are frozen; a population or rule change is a new anchor version with an old/new bridge, and evidence lost after freezing never rebuilds an anchor",
}
MIN_ANCHOR_REFERENCES = 2


def plan_measured(row: dict) -> bool:
    """O157: a plan row whose displayed Plan cost is measured (a controlled measurement or concordant reports), not an
    owner assumption; a configuration without an eligible route has no Plan row (O224)."""

    return not row["plan"].get("notRanked") and row["plan"].get("grade") in {"controlled", "reports"}


def anchor_eligibility(assembled: dict, components: list[str]) -> list[dict]:
    """E184: each row's anchor-reference eligibility on a workload, with the reason it is excluded."""

    table = []
    for row in assembled["rows"]:
        complete = all((row["components"].get(component) or {}).get("completeness") == basket.COMPLETE for component in components)
        outcome = row["valuationGate"]["outcome"]
        reason = None if complete and outcome in GATE_SCORED else "incomplete cost evidence" if not complete else f"valuation gate: {outcome}"
        # O94, I80 M1: a row whose AA cost omits a pricing term leaves the anchor population at the next re-freeze only; the
        # current anchors and the diagnostics that rebuild them by the same rule keep it, so their effects stay separable.
        table.append({"row": row["id"], "completeEvidence": complete, "valuationGate": outcome, "eligible": reason is None, "reason": reason,
                      "leavesAtNextFreeze": "AA cost omits a pricing term (O94)" if reason is None and aa_cost_caveat(row) else None})
    return table


# E380: the O94 part of the valuation gate applies only from the anchor freeze that
# applies it — a freeze with freezing=True (anchor_population leaves O94 rows out only
# then). freeze() now records "freezing": True on its frozen objects, so freezes written
# from this change record it; older a15 files (written before the record) are recognised
# instead by the anchorVersion's aN suffix at or after a15.
O94_GATE_FROM_VERSION = 15


def _freeze_applies_o94(frozen: dict) -> bool:
    """E380: whether the freeze that produced ``frozen`` already leaves O94 rows out of
    its references (``anchor_population(..., freezing=True)``), so no later re-freeze can
    take such a row either. Detected from the frozen object: an explicit ``freezing``
    record, else its ``anchorVersion`` aN suffix at or after ``O94_GATE_FROM_VERSION``
    (a15 is the first freeze whose policy leaves O94 rows out); no version, no application."""

    if "freezing" in frozen:
        return frozen["freezing"] is True
    match = re.search(r"-a(\d+)(?:-|$)", frozen.get("anchorVersion") or "")
    return match is not None and int(match.group(1)) >= O94_GATE_FROM_VERSION


def valuation_outside_reason(row: dict, *, o94_applies: bool) -> str | None:
    """E380: why a ranked row is outside the clip gate on the valuation part of anchor
    eligibility, or None when it is anchor-eligible and stays in G (E37 partial rows
    included). On the Plan basis the row carries its configuration's valuationGate."""

    outcome = (row.get("valuationGate") or {}).get("outcome")
    if outcome is not None and outcome not in GATE_SCORED:
        return outcome
    if o94_applies and aa_cost_caveat(row):
        return "AA cost omits a pricing term (O94)"
    return None


def anchor_population(assembled: dict, components: list[str], *, freezing: bool = False) -> list[str]:
    """E160: ranked configurations with complete cost evidence on every component of a workload; a new freeze also leaves
    out rows whose AA cost omits a pricing term (O94)."""

    # E170/O29: a row whose AA cost is not on the price in force at V is never an anchor reference.
    return sorted(item["row"] for item in anchor_eligibility(assembled, components) if item["eligible"] and not (freezing and item["leavesAtNextFreeze"]))


def freeze(assembled: dict, *, frozen_at: str) -> dict:
    """Anchor objects per workload and basis from the registered anchor population (E160), and the bar reference."""

    workloads = {}
    by_id = {row["id"]: row for row in assembled["rows"]}
    for workload, entry in workload_catalog(assembled).items():
        components = entry["components"]
        population = anchor_population(assembled, components, freezing=True)
        if len(population) < MIN_ANCHOR_REFERENCES:
            if entry["role"] == "main":
                raise ValueError(f"the main workload has {len(population)} complete-evidence anchor references; at least {MIN_ANCHOR_REFERENCES} are required")
            workloads[workload] = {**entry, "anchors": {"api": None, "plan": None}, "anchorStatus": f"unavailable: fewer than {MIN_ANCHOR_REFERENCES} complete-evidence references"}
            continue
        api = {row_id: restricted_cost(by_id[row_id]["components"], components) for row_id in population}
        # O48: the Plan anchor references are the plan rows of the reference configurations; O157: measured rows only.
        plan = {item["id"]: _plan_cost_on(item, components) for item in plan_variants(assembled)["rows"]
                if item["configurationId"] in population and plan_measured(item)}
        if len(plan) < MIN_ANCHOR_REFERENCES and entry["role"] == "main":
            raise ValueError(f"the main workload has {len(plan)} measured Plan anchor references; at least {MIN_ANCHOR_REFERENCES} are required (O157)")
        workloads[workload] = {
            **entry,
            "anchors": {
                "api": anchor_math.anchor_object(api, basis="api", workload=workload),
                "plan": anchor_math.anchor_object(plan, basis="plan", workload=workload) if len(plan) >= MIN_ANCHOR_REFERENCES else None,
            },
            "anchorStatus": "frozen",
        }
    # E156/E192: the bar comes from the registered policy, at freeze, before any bar outcome is computed.
    population, references = bar_levels(assembled)
    return {
        "schemaVersion": 1,
        "methodologyVersion": METHODOLOGY_VERSION,
        # O157: an anchor-policy change is a new anchor version even on the same cutoff day.
        "anchorVersion": f"v3-{frozen_at}-a{ANCHOR_POLICY['version']}" + ("" if q.TRACK == q.FILE_TRACK else f"-{q.TRACK}"),
        "frozenAt": frozen_at,
        "basketVersion": BASKET_VERSION,
        "mainWorkload": assembled["mainWorkload"],
        "workloads": workloads,
        "barReferences": references,
        "anchorPolicy": ANCHOR_POLICY,
        # E380: recorded so score() need not infer the O94 gate from the version alone.
        "freezing": True,
        "barPolicy": {**BAR_POLICY, "selectionCutoff": frozen_at, "population": sorted(population), "bars": [{key: item[key] for key in ("id", "level", "levelConfiguration")} for item in references]},
    }


# --------------------------------------------------------------------------
# 3. Scores, gates, interval outputs and diagnostics
# --------------------------------------------------------------------------


def competition_ranks(values: dict) -> dict:
    """1 = highest value; equal values share the better rank (E96)."""

    scored = {key: value for key, value in values.items() if value is not None}
    return {key: 1 + sum(1 for other in scored.values() if other > value) for key, value in scored.items()}


# O184 (2026-11-05, on reviewer 105, reading O17/O117): a subset-workload row stays scored and in the table, but its cost is on
# another workload and anchor object, so it takes no rank among the main-workload rows; it is ranked within its own workload.
SUBSET_RANK_NOTE = "subset workload: no cross-workload rank; ranked within its own workload (O184)"


def workload_ranks(values: dict, workload_of: dict, main: str) -> tuple[dict, dict]:
    """O184: competition ranks among main-workload rows, and within-workload ranks for every subset-workload row."""

    headline = competition_ranks({key: value for key, value in values.items() if workload_of.get(key) == main})
    within = {}
    for workload in sorted({workload_of.get(key) for key in values if workload_of.get(key) != main}, key=str):
        within.update(competition_ranks({key: value for key, value in values.items() if workload_of.get(key) == workload}))
    return headline, within


def _basis_cost(row: dict, basis: str) -> float | None:
    return row["cost"]["costUsd"] if basis == "api" else row["plan"]["costUsd"]


def _anchors_for(frozen: dict, workload: str | None, basis: str) -> dict | None:
    if workload is None:
        return None
    entry = frozen["workloads"].get(workload)
    if entry is None:
        raise ValueError(f"workload {workload} has no frozen anchors; anchoring a new workload is a versioned migration (run `freeze`)")
    return entry["anchors"][basis]


def shared_uncertain_donors(candidates: list[tuple[dict, float, float]]) -> list[str]:
    """E273: donor routes whose set-identified (non-point) multiple is used by more than one interval candidate."""

    users: dict[str, set] = {}
    for row, _, _ in candidates:
        selected = row["routeSelection"]["selected"]
        bounds = plan_routes.identified_bounds(selected)
        if bounds is not None and bounds[0] != bounds[1]:
            users.setdefault(selected.get("donorRouteId") or selected["route"]["id"], set()).add(row.get("configurationId", row["id"]))
    return sorted(donor for donor, rows in users.items() if len(rows) > 1)


def interval_outputs(assembled: dict, frozen: dict, basis: str, components: list[str] | None = None) -> dict:
    """Frontier and bar results over R_W for one basis, with the universe and the unevaluable rows (E38).

    With ``components``, the outputs are for that subset workload (E190; API basis only: no Plan multiple is
    identified for a subset workload).
    """

    candidates = api_candidates(assembled, components) if basis == "api" else plan_candidates(assembled)
    if basis != "plan":
        return _interval_outputs(assembled, frozen, basis, candidates)
    # O155: a hard-expired (in grace) or fault-window Plan route stops blocking at expiry: it is listed, flagged and out of
    # the competition, so it can deny no other row a label.
    stale = sorted(row["id"] for row, _, _ in candidates if plan_routes.stops_blocking(row["routeSelection"]["selected"]))
    outputs = _interval_outputs(assembled, frozen, basis, [item for item in candidates if item[0]["id"] not in stale])
    outputs["unevaluable"] = [row_id for row_id in outputs["unevaluable"] if row_id not in stale]
    return {**outputs, "staleListed": stale}


def _interval_outputs(assembled: dict, frozen: dict, basis: str, candidates: list) -> dict:
    """interval_outputs over the given candidates."""

    # E273 (reviewer 71): E89's separability needs every row's cost to rest on its own primitives; two Plan rows sharing one
    # donor multiple known only as a range share an uncertain factor, so the outputs are unresolved, never computed by corners.
    shared = shared_uncertain_donors(candidates) if basis == "plan" else []
    if shared:
        return {"universe": sorted(row["id"] for row, _, _ in candidates), "unevaluable": [], "status": intervals.UNRESOLVED,
                "reason": "rows share an uncertain donor multiple, so the separability condition (E89) fails (E273): " + ", ".join(shared)}
    boxes = _boxes(candidates, basis)
    # E183: competitors range over U_W = R_W plus the O29 blockers B_W; labels go to R_W only.
    not_in_force = {row["id"] for row in assembled["rows"] if row["valuationGate"]["outcome"] == GATE_NOT_IN_FORCE}
    # E183: an O29 blocker without a constructible domain leaves the outputs unresolved, never silently computed without it;
    # I82 L3: only where the row would compete (the rows R_W would otherwise admit on this workload and basis). O98: an O94
    # row is always constructible (a factorless caveat competes over [C, infinity)).
    unconstructible = sorted(row["id"] for row, _, _ in candidates
                             if row["id"] in not_in_force and blocker_domain(row["valuationGate"], basis) is None)
    # E222/E228/E233: an unverified basis, a provider-claimed leaf, or (Plan) a route whose evidence a detected change may
    # have superseded, competes but earns no label, exactly like an O29 blocker (O118 and O119's blocker status ended by O155).
    blocked = not_in_force | {row["id"] for row in assembled["rows"] if row["valuationGate"]["outcome"] == GATE_UNVERIFIED or provider_claimed(row) or aa_cost_caveat(row)}
    if basis == "plan":
        blocked |= {row["id"] for row in assembled["rows"] if plan_routes.label_denied(row["routeSelection"]["selected"], date.fromisoformat(assembled["releaseDay"]) if assembled.get("releaseDay") else None)}
    universe = sorted(box.row for box in boxes if box.row not in blocked)
    blockers = sorted(box.row for box in boxes if box.row in blocked)
    unevaluable = sorted(row["id"] for row in assembled["rows"] if row["id"] not in universe and row["id"] not in blockers)
    if not boxes:
        reason = "no row has FullCost and an identified M_W (E61/E67)" if basis == "plan" else "no row has FullCost on the main workload"
        return {"universe": [], "unevaluable": unevaluable, "status": intervals.UNEVALUABLE, "reason": reason}
    if unconstructible:
        unevaluable = [row_id for row_id in unevaluable if row_id not in unconstructible]
        return {"universe": universe, "blockers": sorted(set(blockers) | set(unconstructible)), "unevaluable": unevaluable, "status": intervals.UNRESOLVED,
                "reason": "a blocker's current-tariff domain cannot be constructed (E183, E185): " + ", ".join(unconstructible)}
    frontier, bars = intervals.frontier(boxes), _bar_results(boxes, assembled, frozen)
    # E170/O29: a blocker competes over its hull but earns no interval label of its own; I79: each says why.
    by_id = {row["id"]: row for row in assembled["rows"]}
    # E315 (reviewer 83): a blocker that can qualify makes a comparison substantive, though it earns no label, so it is counted
    # before its row is replaced by its withheld-label status.
    for bar in bars:
        if "rows" in bar:
            bar["possibleBlockerQualifierN"] = sum(1 for row_id in blockers if (bar["rows"].get(row_id) or {}).get("possible") == intervals.CERTIFIED)
    for row_id in blockers:
        status = withheld_label(by_id[row_id])
        frontier[row_id] = {"status": status}
        for bar in bars:
            if "rows" in bar:
                bar["rows"][row_id] = {"status": status}
                bar["possibleCheapest"] = [item for item in bar["possibleCheapest"] if item != row_id]
                bar["uncheckedCheaperSiblings"].pop(row_id, None)
    for bar in bars:
        if "rows" in bar:
            _comparison(bar)
    result = {"universe": universe, "blockers": blockers, "unevaluable": unevaluable, "status": "evaluated", "frontier": frontier, "bars": bars}
    if basis == "plan":
        # O196: each flagged blocker's hull, so a reader sees how many denials rest on a widened stale cost.
        result["adverseHulls"] = {row_id: hull for row_id in blockers if (hull := adverse_hull(assembled, by_id[row_id])) is not None}
    return result


WITHHELD_LABEL = "no interval label: AA cost on a price not in force at V (O29); competes over its current-tariff hull"
WITHHELD_CAVEAT = "no interval label: AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor"
WITHHELD_OTHER = ("no interval label: unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228)"
                  " Plan route; competes at its published record")


def withheld_label(row: dict) -> str:
    """Why a blocker earns no interval label of its own (O29, O94, E222, E233, E228)."""

    if row["valuationGate"]["outcome"] == GATE_NOT_IN_FORCE:
        return WITHHELD_LABEL
    return WITHHELD_CAVEAT if aa_cost_caveat(row) else WITHHELD_OTHER


SUBSET_PLAN_INTERVALS = "unevaluable: no Plan multiple is identified for a subset workload (E149, E190)"


def subset_interval_outputs(assembled: dict, frozen: dict, gate: str | None = None) -> dict:
    """E190: frontier and bar outputs on each subset workload over every row with FullCost there. E349 (reviewer 124): the
    ranking's label gate (O182, O183, O187) withholds the cheapest labels on its subset workloads as well."""

    return {
        workload: {"components": entry["components"], "api": withhold_bars(interval_outputs(assembled, frozen, "api", entry["components"]), gate),
                   "plan": {"status": intervals.UNEVALUABLE, "reason": SUBSET_PLAN_INTERVALS}}
        for workload, entry in sorted(frozen["workloads"].items())
        if entry.get("role") == "subset"
    }


def _bar_reference(bar: dict) -> intervals.Reference:
    """E192: a frozen quality level is a reference with no uncertainty of its own."""

    return intervals.Reference(bar["id"], bar["level"], bar["level"])


def _bar_results(boxes: list[intervals.Box], assembled: dict, frozen: dict) -> list[dict]:
    """Each bar's interval outcome; every row also gets its displayed-quality margin to the level (E198)."""

    by_id = {row["id"]: row for row in assembled["rows"]}
    results = []
    for bar in frozen["barReferences"]:
        outcome = intervals.cheapest_above_bar(boxes, _bar_reference(bar))
        for row_id, item in outcome.get("rows", {}).items():
            displayed = by_id[row_id]["summary"].displayed
            item["displayedMargin"] = None if displayed is None else displayed - bar["level"]
        if "possibleCheapest" in outcome:
            # E201/O33: cheaper plotted configurations of each candidate's family that are not ranked were not evaluated.
            outcome["uncheckedCheaperSiblings"] = {row_id: by_id[row_id].get("cheaperSiblings", []) for row_id in outcome["possibleCheapest"]}
            outcome["uncheckedCheaperSiblingsBasis"] = SIBLING_BASIS
        results.append({"reference": bar, **outcome})
    return results


VACUOUS_COMPARISON = "vacuous: fewer than two evaluable configurations, label-eligible or blocker, can qualify"

DISPLAYED_CHEAPEST_LABEL = "displayed record on the headline scale, not a claim: the lowest-cost scored main-workload row whose displayed quality reaches each bar (E203)"


def quality_margin(assembled: dict) -> float | None:
    """O44: the quality gap two typical rows need to separate under O39's task-sampling noise, 1.96 x sqrt(2) x the
    median row's quality SD (independent-task approximation, correlation 0)."""

    sds = [quality_sd(row) for row in assembled["rows"]]
    return 1.96 * math.sqrt(2.0) * statistics.median(sds) if sds else None


# O171 (2026-11-03, on reviewer 94, amending O25/O39's scope): beside each cheapest-above-bar answer, a pointwise noise-margin
# screen, at correlation 0 with each row's analytic quality SD (O39) and the SD of the configuration that set the bar:
# Δ_i = (Q_i − H) / √(σ_i² + σ_H²). Each comparison is separate, all share the setter, so passing the screen is not a
# simultaneous confidence statement (E337, on reviewer 95). Labels are unchanged; this is read beside them.
NOISE_SEPARATED = ("screen passed: the answer clears the bar by the pointwise 95% noise margin and every cheaper row falls below it by "
                   "the same margin (O171; separate comparisons sharing the bar setter, not a simultaneous confidence statement, E337)")
NOISE_CONTESTED = "contested: the answer clears the bar by the pointwise margin, but a cheaper row reaches it within that margin (O171)"
NOISE_ROUNDING_ONLY = "rounding-stable only: the answer does not clear the bar by the pointwise 95% noise margin (O171)"
NOISE_SETTER_GONE = "rounding-stable only: the bar's setter has left the ranking, so its noise cannot be read and the pointwise margin is not tested (O171, E351)"
NOISE_Z = 1.96


def noise_companion(answer: str | None, level: float, setter_sd: float | None, candidates: list[tuple[str, float, float, float]],
                    setter: str | None = None) -> dict | None:
    """O171: the noise status of a cheapest-above-bar answer. ``candidates`` holds (row, cost, displayed quality, quality SD)
    for every row the answer was chosen from; a cheaper row whose Δ exceeds −1.96 contests the answer."""

    if answer is None:
        return None
    if setter_sd is None:
        # E351 (reviewer 127): a departed setter's noise is unknown, not zero, so the screen cannot pass; the answer reads rounding-stable only.
        return {"status": NOISE_SETTER_GONE, "delta": None, "contestedBy": [], "cheaperCompared": 0, "setter": setter}
    by_id = {row: (cost, quality, sd) for row, cost, quality, sd in candidates}
    cost, quality, sd = by_id[answer]

    def delta(value: float, spread: float) -> float:
        scale = math.sqrt(spread * spread + setter_sd * setter_sd)  # x*x, not x**2: libm pow() differs by 1 ulp across platforms (golden byte-diff)
        return (value - level) / scale if scale else (math.inf if value >= level else -math.inf)

    own = delta(quality, sd)
    rivals = sorted(row for row, other_cost, other_quality, other_sd in candidates if other_cost < cost and delta(other_quality, other_sd) > -NOISE_Z)
    status = NOISE_ROUNDING_ONLY if own < NOISE_Z else NOISE_CONTESTED if rivals else NOISE_SEPARATED
    cheaper = sum(1 for _row, other_cost, _quality, _sd in candidates if other_cost < cost)
    return {"status": status, "delta": own, "contestedBy": rivals, "cheaperCompared": cheaper, "setter": setter}


def displayed_cheapest(assembled: dict, frozen: dict, basis: str, margin: float | None = None) -> dict:
    """E203: per bar, the cheapest non-provisional scored main-workload rows whose displayed quality reaches the level (ties
    listed); O44: beside it, the cheapest whose displayed quality clears the level by at least the quality noise margin."""

    rows = [row for row in assembled["rows"] if row["cost"]["workload"] == assembled["mainWorkload"] and not row["summary"].provisional
            and row["summary"].displayed is not None and _basis_cost(row, basis) is not None]

    def cheapest(level: float) -> tuple[list[dict], float | None, list[str]]:
        qualifying = [row for row in rows if row["summary"].displayed >= level]
        low = min((_basis_cost(row, basis) for row in qualifying), default=None)
        return qualifying, low, sorted(row["id"] for row in qualifying if _basis_cost(row, basis) == low)

    sds = {row["id"]: quality_sd(row) for row in rows}
    every = {row["id"]: row for row in assembled["rows"]}
    candidates = [(row["id"], _basis_cost(row, basis), row["summary"].displayed, sds[row["id"]]) for row in rows]
    bars = []
    for bar in frozen["barReferences"]:
        qualifying, low, rows_at = cheapest(bar["level"])
        entry = {"bar": bar["id"], "level": bar["level"], "qualifierN": len(qualifying), "costUsd": low, "cheapest": rows_at}
        setter = every.get(bar.get("levelConfiguration"))
        entry["noise"] = noise_companion(rows_at[0] if rows_at else None, bar["level"], bar["levelSd"] if bar.get("levelSd") is not None else (quality_sd(setter) if setter else None), candidates,
                                         bar.get("levelConfiguration"))
        # O143 (2026-11-01): the headline answer names the cheaper same-family efforts AA plots that this ranking could not
        # evaluate (E201c), so a reader sees where the leading ranking cannot look.
        by_id = {row["id"]: row for row in rows}
        entry["uncheckedCheaperSiblings"] = {row_id.split("@")[0]: by_id[row_id].get("cheaperSiblings", []) for row_id in rows_at
                                             if by_id[row_id].get("cheaperSiblings")}
        entry["uncheckedCheaperSiblingsBasis"] = SIBLING_BASIS
        if margin is not None:
            above, above_low, above_rows = cheapest(bar["level"] + margin)
            entry["margin"] = {"level": bar["level"] + margin, "qualifierN": len(above), "costUsd": above_low, "cheapest": above_rows}
        bars.append(entry)
    return {"label": DISPLAYED_CHEAPEST_LABEL, "margin": margin, "bars": bars}


def _comparison(bar: dict) -> None:
    """E198: how many configurations of R_W can possibly qualify, so a one-candidate result is never read as a comparison."""

    count = sum(1 for item in bar["rows"].values() if item.get("possible") == intervals.CERTIFIED)
    bar["possibleQualifierN"] = count
    # E201: confirmed qualification needs a row's full-composite lower bound (missing leaves at 0, O25) to clear the level.
    bar["confirmedQualifierN"] = sum(1 for item in bar["rows"].values() if item.get("confirmed") == intervals.CERTIFIED)
    blockers = bar.get("possibleBlockerQualifierN", 0)
    bar["comparison"] = (VACUOUS_COMPARISON if count + blockers < 2 else f"compares {count} configurations that can qualify"
                         + (f" and {blockers} blocker(s) that can qualify but earn no label (E315)" if blockers else ""))


# E146: registered deletion branches. Displayed-score sensitivity removes the leaf set R globally and
# renormalises the remaining observed weights: Q(-R) = sum_{b in O\R} w_b z_b / sum_{b in O\R} w_b (a zero
# denominator leaves the row unevaluable); cost, workload, route and anchors stay primary.
LEAVE_OUT_MIN_WEIGHT = 0.40


# E258: the publisher of each independently run leaf; a publisher with two or more leaves in a ranking is a multi-leaf source.
LEAF_PUBLISHERS = {"vibeCode": "Vals AI", "codeMigration": "Vals AI", "livebench2Overall": "LiveBench",
                   "vulcanBench": "VulcanBench", "argoBench": "TextQL"}


def source_leaves() -> dict:
    """The active ranking's multi-leaf sources: the AA-run leaves and every publisher of two or more independent leaves."""

    groups = {"Artificial Analysis": tuple(leaf.key for leaf in q.LEAVES if leaf.source == "aa")}
    for leaf in q.LEAVES:
        if leaf.key in LEAF_PUBLISHERS:
            groups.setdefault(LEAF_PUBLISHERS[leaf.key], ())
            groups[LEAF_PUBLISHERS[leaf.key]] += (leaf.key,)
    return {source: keys for source, keys in groups.items() if len(keys) >= 2}


# E178: the leaves whose benchmarks O15 excludes from the cost basket (basket.INDEX_RESIDUAL_TASKS), removed jointly.
BASKET_SCOPE_EXCLUDED = ("hle", "frontierPhysics", "omniscience")
# E327 (reviewer 88): the branch removes three recall/science leaves; it is not an execution-matched quality-cost comparison.
BASKET_SCOPE_LABEL = "recall/science-leaf removal sensitivity (not an execution-matched quality-cost comparison; see the matched-cost diagnostic)"


def deletion_branches() -> list[dict]:
    """Every registered branch: one per leaf (leave-one-benchmark-out) and one per multi-leaf source.

    A single-leaf source (Bug Hunt Bench, Terminal-Bench) coincides with its
    leaf's branch, which carries both labels; the Bug Hunt branch is the
    standing Bug Hunt removal.
    """

    multi = {key for keys in source_leaves().values() for key in keys}
    single = {leaf.key: leaf for leaf in q.LEAVES if leaf.source != "aa" and leaf.key not in multi}
    branches = []
    for leaf in q.LEAVES:
        labels = ["leave-one-benchmark-out"] + (["leave-one-source-out"] if leaf.key in single else [])
        branches.append({"id": f"leave-out:{leaf.key}", "labels": labels, "removed": [leaf.key]})
    for source, keys in source_leaves().items():
        branches.append({"id": f"leave-source-out:{source}", "labels": ["leave-one-source-out"], "removed": list(keys)})
    branches.append({"id": "basket-scope", "labels": [BASKET_SCOPE_LABEL], "removed": list(BASKET_SCOPE_EXCLUDED)})
    return branches


def deletion_quality(observations: dict, removed: set) -> float | None:
    """Q(-R) for one row: the observed leaves outside R, renormalised (None when none remain)."""

    return q.summarize({key: value for key, value in observations.items() if key not in removed}).displayed


def _deletion_sensitivity(rows: list[dict], per_row: dict) -> list[dict]:
    """E146: each registered deletion branch's rank changes on the common panel (E65), per basis."""

    results = []
    for branch in deletion_branches():
        removed = set(branch["removed"])
        retained = sum(leaf.weight for leaf in q.LEAVES if leaf.key not in removed) / 100.0
        entry = {**branch, "retainedNominalWeight": retained}
        if retained < LEAVE_OUT_MIN_WEIGHT:
            results.append({**entry, "status": "not identifiable under the coverage rule"})
            continue
        unevaluable = sorted(row["id"] for row in rows if deletion_quality(row["evidence"]["observations"], removed) is None)
        bases = {}
        for basis in BASES:
            primary, branched = {}, {}
            for row in rows:
                quality = deletion_quality(row["evidence"]["observations"], removed)
                scores = per_row[row["id"]][basis]
                if scores["value"] is None or quality is None:
                    continue
                primary[row["id"]] = scores["value"]
                branched[row["id"]] = anchor_math.value_score(scores["costScore"], quality, BETA)
            panel = sorted(primary)
            bases[basis] = {
                "rankChanges": diagnostics.paired_rank_change(primary, branched),
                "kendallTauB": diagnostics.kendall_tau_b([primary[key] for key in panel], [branched[key] for key in panel]),
            }
        results.append({**entry, "status": "evaluated", "unevaluableRows": unevaluable, "bases": bases})
    return results


GAP_FILL_TYPES = ("independent", "model_provider_claim")


def gap_filled_leaves(row: dict) -> list[str]:
    """E234: the leaves a row takes from another party or the provider (O36), a tbench.ai Terminal-Bench fill included."""

    provenance = row["evidence"]["provenance"]
    return [key for key, source in provenance.items()
            if source.get("sourceType") in GAP_FILL_TYPES or (key == "terminalBench" and source.get("agent") not in (None, DEFAULT_TB_HARNESS))]


def gap_fill_sensitivity(rows: list[dict], per_row: dict) -> dict:
    """E234: rank changes when each row's gap-filled leaves are removed and its other leaves renormalised (no score changes)."""

    filled = {row["id"]: gap_filled_leaves(row) for row in rows if gap_filled_leaves(row)}
    bases = {}
    for basis in BASES:
        primary, branched = {}, {}
        for row in rows:
            scores = per_row[row["id"]][basis]
            if scores["value"] is None:
                continue
            primary[row["id"]] = scores["value"]
            quality = deletion_quality(row["evidence"]["observations"], set(filled.get(row["id"], [])))
            branched[row["id"]] = anchor_math.value_score(scores["costScore"], quality, BETA)
        bases[basis] = {"rankChanges": diagnostics.paired_rank_change(primary, branched)}
    return {"label": "gap-fill removal: each row's leaves from another party or the provider removed, the rest renormalised (E234; diagnostic)",
            "rows": filled, "bases": bases}


# O173 (2026-11-03, on reviewer 95, keeping O170's live scale): how far a ±10% move of the live Bug Hunt scale moves value
# and rank, every row's Bug Hunt z rescaled (capped at 100), the other leaves and the cost score held (a diagnostic).
BUG_HUNT_SCALE_FACTORS = (0.9, 1.1)
BUG_HUNT_SCALE_STRESS_LABEL = ("Bug Hunt scale stress: the live board maxima (O170, kept live by O173) moved by ±10%, every row's "
                               "Bug Hunt z rescaled, other leaves and cost held (diagnostic; no score changes)")


def bug_hunt_scale_stress(rows: list[dict], per_row: dict) -> dict:
    """O173: value and rank changes when the live Bug Hunt scale is 10% smaller or larger."""

    bases = {}
    for basis in BASES:
        primary = {row["id"]: per_row[row["id"]][basis]["value"] for row in rows if per_row[row["id"]][basis]["value"] is not None}
        factors = {}
        for factor in BUG_HUNT_SCALE_FACTORS:
            branch, largest = dict(primary), 0.0
            for row in rows:
                observations = row["evidence"]["observations"]
                if row["id"] not in primary or "bugHunt" not in observations:
                    continue
                share = q.LEAF_BY_KEY["bugHunt"].weight / sum(q.LEAF_BY_KEY[key].weight for key in observations)
                z = observations["bugHunt"].z
                quality = row["summary"].displayed + share * (min(100.0, z / factor) - z)
                branch[row["id"]] = anchor_math.value_score(per_row[row["id"]][basis]["costScore"], quality, BETA)
                largest = max(largest, abs(branch[row["id"]] - primary[row["id"]]))
            factors[f"{factor:.1f}"] = {"largestValueMove": largest, "rankChanges": diagnostics.paired_rank_change(primary, branch)}
        bases[basis] = factors
    return {"label": BUG_HUNT_SCALE_STRESS_LABEL, "scale": dict(q.BUG_HUNT_SCALE), "bases": bases}


def bug_hunt_harness_sensitivity(rows: list[dict], per_row: dict, bars: list[dict] | None = None) -> dict:
    """Reviewer 78: how far the record's harness choice moves value and rank. Each row the owner ran on two or more harnesses
    has its Bug Hunt leaf set to its lowest and to its highest harness result (E224's per-harness largest-sample means),
    the other rows kept; the largest value movement and the rank changes are published (a diagnostic; no score changes)."""

    spans = {}
    for row in rows:
        results = row.get("bugHuntCrossHarness") or []
        if len(results) > 1 and "bugHunt" in row["evidence"]["observations"]:
            # O163: each harness's leaf value is its planted plus unplanted bugs fixed.
            found = {item["harness"]: item.get("totalFound", item["fixedOf105"]) for item in results}
            spans[row["id"]] = {"low": min(found.values()), "high": max(found.values()), "harnesses": found}
    bases = {}
    for basis in BASES:
        primary = {row["id"]: per_row[row["id"]][basis]["value"] for row in rows if per_row[row["id"]][basis]["value"] is not None}
        branches, largest = {}, 0.0
        for end in ("low", "high"):
            branch = dict(primary)
            for row in rows:
                if row["id"] not in spans or row["id"] not in primary:
                    continue
                observations = row["evidence"]["observations"]
                share = q.LEAF_BY_KEY["bugHunt"].weight / sum(q.LEAF_BY_KEY[key].weight for key in observations)
                quality = row["summary"].displayed + share * (q.bug_hunt_z(spans[row["id"]][end]).z - observations["bugHunt"].z)
                branch[row["id"]] = anchor_math.value_score(per_row[row["id"]][basis]["costScore"], quality, BETA)
                largest = max(largest, abs(branch[row["id"]] - primary[row["id"]]))
            branches[end] = diagnostics.paired_rank_change(primary, branch)
        bases[basis] = {"largestValueMove": largest if spans else None, "rankChanges": branches}
    # O162 (2026-11-01): a bar's displayed-record cheapest qualifying configuration that changes when the multi-harness rows
    # take their other harness results is flagged beside that label.
    def cheapest(level: float, end: str | None) -> str | None:
        qualifying = []
        for row in rows:
            quality = row["summary"].displayed
            if quality is None:
                continue
            if end and row["id"] in spans:
                observations = row["evidence"]["observations"]
                share = q.LEAF_BY_KEY["bugHunt"].weight / sum(q.LEAF_BY_KEY[key].weight for key in observations)
                quality += share * (q.bug_hunt_z(spans[row["id"]][end]).z - observations["bugHunt"].z)
            if quality >= level and row["cost"]["costUsd"] is not None:
                qualifying.append((row["cost"]["costUsd"], row["id"]))
        return min(qualifying)[1] if qualifying else None

    flags = []
    for bar in bars or []:
        shown, low, high = cheapest(bar["level"], None), cheapest(bar["level"], "low"), cheapest(bar["level"], "high")
        flags.append({"bar": bar["id"], "displayed": shown, "low": low, "high": high, "flagged": len({shown, low, high}) > 1})
    return {"label": "Bug Hunt harness sensitivity: each multi-harness row's leaf at its lowest and highest harness result (reviewer 78; diagnostic)",
            "rows": spans, "bases": bases, "labelFlags": flags}


FALLBACK_REPRICING_LABEL = ("fallback-model re-pricing: each flagged row's Coding Agent Index cost with its fallback-attempt share (by attempts) "
                            "re-priced from the fallback model's list price to the row's own, at the lower and the higher of the input and "
                            "output price ratios (O158; scenario layer, scores unchanged)")


def fallback_repricing(rows: list[dict], per_row: dict, anchors: dict | None, prices: dict) -> dict:
    """O158 (2026-11-01): how the API value and rank would move if the attempts AA's fallback models finished (O63) had
    been priced at the row's own model. The fallback share of the Coding Agent Index component is taken by attempts; a
    fallback model without a captured list price leaves the row unpriced. A sensitivity only; no score changes."""

    listed = prices.get("models") or {}
    entries, low_branch, high_branch = {}, {}, {}
    primary = {row["id"]: per_row[row["id"]]["api"]["value"] for row in rows if per_row[row["id"]]["api"]["value"] is not None}
    for row in rows:
        safety = row.get("agentSafety") or {}
        component = row["components"].get("coding-agent-index") or {}
        if not safety.get("fallback") or component.get("costUsd") is None or row["id"] not in primary:
            continue
        page = row.get("page") or {}
        own = {"input": page.get("price1mInputTokens"), "output": page.get("price1mOutputTokens")}
        missing = [model for model in safety["fallbackModels"] if model not in listed]
        if missing or None in own.values():
            entries[row["id"]] = {"status": "unpriced: " + (", ".join(missing) if missing else "the row's own list price is not captured")}
            continue
        ratios = [own[kind] / listed[model][kind] for model in safety["fallbackModels"] for kind in ("input", "output")]
        share = safety["fallback"] / safety["attempts"]
        entry = {"status": "evaluated", "fallbackShare": share, "priceRatio": [min(ratios), max(ratios)], "costUsd": {}, "value": {}}
        for end, ratio, branch in (("low", min(ratios), low_branch), ("high", max(ratios), high_branch)):
            cost = row["cost"]["costUsd"] + component["costUsd"] * share * (ratio - 1.0)
            entry["costUsd"][end] = cost
            entry["value"][end] = branch[row["id"]] = anchor_math.value_score(anchor_math.cost_score(cost, anchors), row["summary"].displayed, BETA) if anchors else None
        entries[row["id"]] = entry
    return {"label": FALLBACK_REPRICING_LABEL, "rows": entries,
            "rankChanges": {end: diagnostics.paired_rank_change(primary, {**primary, **{k: v for k, v in branch.items() if v is not None}})
                            for end, branch in (("low", low_branch), ("high", high_branch))}}


def gap_fill_bars(assembled: dict, frozen: dict, offset: float | None) -> dict:
    """E234 (as extended after I25): the displayed-record cheapest row at each frozen bar on both bases with the gap
    fills as published, removed (the rest renormalised), and with each third-party fill moved onto AA's scale by subtracting
    the signed measured mean offset (third party minus AA, so a negative offset raises the fill; E316: a signed correction,
    not a downward stress); a sensitivity that changes no score and no label."""

    def variants(row: dict) -> dict:
        observations, filled = row["evidence"]["observations"], gap_filled_leaves(row)
        third_party = [key for key in filled if row["evidence"]["provenance"][key].get("sourceType") == "independent"]
        lowered = {**observations, **{key: q.Observation(max(0.0, observations[key].z - (offset or 0.0))) for key in third_party}}
        return {"published": row["summary"].displayed, "removed": deletion_quality(observations, set(filled)), "lowered": q.summarize(lowered).displayed}

    rows = [row for row in assembled["rows"] if row["cost"]["workload"] == assembled["mainWorkload"] and not row["summary"].provisional]
    quality = {row["id"]: variants(row) for row in rows}
    result = {"meanOffset": offset, "bases": {}}
    for basis in BASES:
        costs = {row["id"]: _basis_cost(row, basis) for row in rows if _basis_cost(row, basis) is not None}
        bars = []
        for bar in frozen["barReferences"]:
            entry = {"bar": bar["id"], "level": bar["level"]}
            for variant in ("published", "removed", "lowered"):
                qualifying = [row_id for row_id in costs if quality[row_id][variant] >= bar["level"]]
                low = min((costs[row_id] for row_id in qualifying), default=None)
                entry[variant] = sorted(row_id for row_id in qualifying if costs[row_id] == low)
            entry["survives"] = entry["published"] == entry["removed"] == entry["lowered"]
            bars.append(entry)
        result["bases"][basis] = bars
    return result


COGNITION_PUBLISHER = "Cognition (FrontierCode's author)"


def cognition_score(cognition: dict, configuration_id: str) -> float | None:
    """O153: Cognition's FrontierCode 2.0 main score (percent) for a configuration at its exact model and effort, read through
    the registered map (v2_0Map; never best-of across efforts), or None."""

    entry = (cognition.get("v2_0Map") or {}).get(configuration_id)
    if entry is None:
        return None
    score = ((((cognition.get("v2_0") or {}).get("data") or {}).get(entry["model"]) or {}).get(entry["effort"] or "na") or {}).get("main", {}).get("new_score")
    return None if score is None else 100.0 * score


def frontiercode_cross_source(rows: list[dict], cognition: dict) -> dict:
    """E234 revived by O153: AA's FrontierCode 2.0 run against Cognition's own 2.0 board at the exact model and effort, over
    the configurations both run. A Cognition-filled leaf is not AA's run, so it never enters the panel on the AA side."""

    aa, other = {}, {}
    for row in rows:
        source = row["evidence"]["provenance"].get("frontierCode") or {}
        if source.get("sourceType") in (None, "aa_recapture") and "frontierCode" in row["evidence"]["observations"]:
            aa[row["id"]] = row["evidence"]["observations"]["frontierCode"].z
        score = cognition_score(cognition, row.get("configurationId", row["id"]))
        if score is not None:
            other[row["id"]] = score
    result = diagnostics.agreement(aa, other, label="FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153)")
    offsets = [other[row_id] - aa[row_id] for row_id in result["panel"]]
    result["meanOffset"] = statistics.fmean(offsets) if offsets else None
    result["maxAbsOffset"] = max((abs(value) for value in offsets), default=None)
    result["scale"] = "tested" if result["tau"] is not None else "scale equivalence not tested"
    return result


def check_cognition_fills(rows: list[dict], cognition: dict) -> None:
    """O153: a configuration without AA's FrontierCode 2.0 run whose exact model and effort Cognition's board publishes must
    carry Cognition's value as its gap fill, so a usable registered source is never left unread."""

    for row in rows:
        if "frontierCode" in row["evidence"]["observations"] or cognition_score(cognition, row.get("configurationId", row["id"])) is None:
            continue
        raise ValueError(f"{row['id']}: Cognition publishes FrontierCode 2.0 at this exact configuration but no gap fill records it (O153)")


# E226: renormalising over each row's own leaves is not neutral when the sparse leaves are the hard ones. The common-leaf
# branch drops, for every row, the leaves fewer than 90% of the ranking's ranked rows observe, and publishes each row's effect
# (displayed minus common-leaf quality, also in cost-doubling equivalents), the rank changes and the bar reach. It is a
# deletion diagnostic like E146: nothing is imputed and no score changes (O8).
COMMON_LEAF_SHARE = 0.90
COMMON_LEAF_LABEL = "common leaf set: leaves observed by fewer than 90% of the ranking's ranked rows removed for every row (E226; diagnostic; a within-ranking completeness check, distinct from O121's common-leaf ranking)"


def common_leaf_diagnostic(rows: list[dict], per_row: dict, frozen: dict, quality_per_doubling: float) -> dict:
    """E226: each row's leaf-availability effect, the value-rank changes and the frozen bars' reach on the common leaves."""

    counts = {leaf.key: sum(1 for row in rows if leaf.key in row["evidence"]["observations"]) for leaf in q.LEAVES}
    sparse = sorted(key for key, count in counts.items() if count < COMMON_LEAF_SHARE * len(rows))
    common = {row["id"]: deletion_quality(row["evidence"]["observations"], set(sparse)) for row in rows}
    effects = {}
    for row in rows:
        displayed = row["summary"].displayed
        if displayed is not None and common[row["id"]] is not None:
            effect = displayed - common[row["id"]]
            effects[row["id"]] = {"effect": effect, "costDoublings": effect / quality_per_doubling}
    bases = {}
    for basis in BASES:
        primary = {row_id: per_row[row_id][basis]["value"] for row_id in effects if per_row[row_id][basis]["value"] is not None}
        branched = {row_id: anchor_math.value_score(per_row[row_id][basis]["costScore"], common[row_id], BETA) for row_id in primary}
        panel = sorted(primary)
        bases[basis] = {"rankChanges": diagnostics.paired_rank_change(primary, branched),
                        "kendallTauB": diagnostics.kendall_tau_b([primary[key] for key in panel], [branched[key] for key in panel])}
    population = [row for row in rows if row["summary"].displayed is not None and not row["summary"].provisional and common[row["id"]] is not None]
    reach = [{"bar": bar["id"], "level": bar["level"], "displayedReachN": sum(1 for row in population if row["summary"].displayed >= bar["level"]),
              "commonLeafReachN": sum(1 for row in population if common[row["id"]] >= bar["level"])} for bar in frozen["barReferences"]]
    flagged = sorted(row_id for row_id, item in effects.items() if abs(item["costDoublings"]) > 1.0)
    return {"label": COMMON_LEAF_LABEL, "sparseLeaves": sparse, "coverage": counts, "rows": effects, "flagged": flagged, "bases": bases, "barReach": reach}


# E64/E149: the standing cost-component removal. The Coding Agent Index runs Terminal-Bench v4 too, so the
# column removes AA's Index-run Terminal-Bench 4.1 cost; quality stays primary (E146 governs quality deletion).
STANDING_COST_REMOVAL = "terminalbench-4-1"
FIXED_ANCHOR_LABEL = "cost-component removal, original anchors"
RECALIBRATED_LABEL = "alternative workload, recalibrated anchors"
FIXED_MULTIPLE_LABEL = "fixed-multiple arithmetic stress (not identified Plan economics for the altered workload)"


def cost_removal(assembled: dict, frozen: dict, per_row: dict, component: str = STANDING_COST_REMOVAL) -> dict:
    """The cost-deletion branch object D_cost = (R_C, W - R_C, anchor, route, multiple and panel policies).

    Two calculations on the main-workload panel, each compared with the primary
    ranks on the common panel (E65): the removed component's cost subtracted and
    scored on the original anchor object, and the alternative workload scored on
    anchors rebuilt by the freeze rule (its exchange rate published). The Plan
    basis keeps each row's selected route and displayed multiple, labelled as a
    fixed-multiple arithmetic stress.
    """

    main = assembled["mainWorkload"]
    if component not in assembled["admitted"]:
        return {"component": component, "status": "not in the admitted basket"}
    remaining = [item for item in assembled["admitted"] if item != component]
    workload = basket.workload_hash(remaining)
    rows = [row for row in assembled["rows"] if row["cost"]["workload"] == main]
    by_id = {row["id"]: row for row in assembled["rows"]}
    # E317 (reviewer 84): the recalibrated anchors read the registered anchor population on the reduced workload (E160, E184),
    # and on the Plan basis its measured rows only (O157), never every row with a cost.
    population = anchor_population(assembled, remaining)
    bases = {}
    for basis in BASES:
        costs = {row["id"]: basis_cost_on(row, remaining, basis) for row in assembled["rows"]}
        original = frozen["workloads"][main]["anchors"][basis]
        primary = {row["id"]: per_row[row["id"]][basis]["value"] for row in rows}
        fixed = {row["id"]: anchor_math.value_score(anchor_math.cost_score(costs[row["id"]], original), row["summary"].displayed, BETA) for row in rows}
        references = {row_id: costs[row_id] for row_id in population if basis == "api" or plan_measured(by_id[row_id])}
        bases[basis] = {
            "multiplePolicy": FIXED_MULTIPLE_LABEL if basis == "plan" else None,
            "fixedAnchors": {"label": FIXED_ANCHOR_LABEL, "rankChanges": diagnostics.paired_rank_change(primary, fixed)},
            "recalibrated": {"label": RECALIBRATED_LABEL, "status": f"unavailable: fewer than {MIN_ANCHOR_REFERENCES} eligible references (E160, E184, O157)",
                             "excluded": sorted(set(costs) - set(references))},
        }
        if len(references) >= MIN_ANCHOR_REFERENCES:
            rebuilt = anchor_math.anchor_object(references, basis=basis, workload=workload)
            recalibrated = {row["id"]: anchor_math.value_score(anchor_math.cost_score(costs[row["id"]], rebuilt), row["summary"].displayed, BETA) for row in rows}
            bases[basis]["recalibrated"].update({
                "status": "evaluated",
                "anchors": {key: rebuilt[key] for key in ("low", "high", "referenceIds")},
                "exchangeRate": anchor_math.exchange_rate(rebuilt, BETA),
                "rankChanges": diagnostics.paired_rank_change(primary, recalibrated),
            })
    return {
        "component": component,
        "status": "evaluated",
        "alternativeWorkload": {"id": workload, "components": remaining},
        "routePolicy": "each row's selected route on the primary workload",
        "panelRule": "main-workload rows with a value in both runs (E65)",
        "bases": bases,
    }


# E171: every admissible route-measurement pair beside the selected one. No separate "best" route ranking exists: the
# owner's highest-eligible Value Multiple rule is comparator key 3, and a larger displayed score here is arithmetic.
ALTERNATIVE_IDENTIFIED = "identified on the scored workload"
ALTERNATIVE_ARITHMETIC = "observed-workload arithmetic only (target-workload ordering not identified)"


def route_alternatives(row: dict, anchors: dict | None) -> dict:
    """E171/E179: the route-alternative table for one row, in comparator order, with its selection summary."""

    selection = row["routeSelection"]
    selected = selection["selected"]
    api_cost = row["cost"]["costUsd"]
    table = []
    for candidate in sorted((item for item in row["routeCandidates"] if item["grade"] != "diagnostic"), key=plan_routes.comparator_key):
        route = candidate["route"]
        multiple = plan_routes.comparison_multiple(route)
        cost = api_cost / multiple if anchor_math.scoreable(api_cost) else None
        score = anchor_math.cost_score(cost, anchors) if anchors and cost is not None else None
        dominated_by = selection["dominated"].get(route["id"])
        tuple_ = plan_routes.comparison_tuple(candidate)
        table.append({
            "routeId": route["id"],
            "identification": candidate["identification"],
            "grade": candidate["grade"],
            "measurementWorkload": route.get("measurementWorkload", "the route's measurement workload"),
            "valuationStatus": candidate["valuation"],
            "displayedMultiple": multiple,
            "displayedPlanValue": anchor_math.value_score(score, row["summary"].displayed, BETA),
            "comparisonTuple": [item if math.isfinite(item) else None for item in tuple_],
            "status": "selected" if selected is candidate else f"dominated by {dominated_by} (E88)" if dominated_by else "not selected by the comparator",
            "comparisonWithSelected": ALTERNATIVE_IDENTIFIED if candidate["identification"] in plan_routes.IDENTIFIED else ALTERNATIVE_ARITHMETIC,
        })
    # E179: the comparator's pick with the selected pair removed shows what choosing the largest observed multiple gained.
    runner_up = plan_routes.route_selection([item for item in row["routeCandidates"] if item is not selected])["selected"] if selected else None
    by_route = {item["routeId"]: item for item in table}
    return {
        "pairs": table,
        "admissiblePairs": len(table),
        "unidentifiedPairs": sum(1 for item in table if item["identification"] not in plan_routes.IDENTIFIED),
        "leaveSelectedOut": None if runner_up is None else {key: by_route[runner_up["route"]["id"]][key] for key in ("routeId", "displayedMultiple", "displayedPlanValue")},
    }


FRONTIER_ANCHOR_LABEL = "anchors from frontier and near-frontier configurations only (diagnostic; the frozen anchors stay primary)"


POLICY_BAR_ID = "bar:policy-cohort-median"


def costed_bar_ladder(assembled: dict, per_row: dict) -> dict:
    """I28: the bar population keeps full-benchmark rows without a cost by choice; this sensitivity recomputes the
    ladder over the scored rows alone (the frozen ladder is unchanged)."""

    scored = [row for row in assembled["rows"] if per_row[row["id"]]["api"]["value"] is not None]
    population, bars = bar_levels({**assembled, "rows": scored})
    return {"excluded": sorted(row["id"] for row in assembled["rows"] if row not in scored), "population": len(population),
            "levels": [bar["level"] for bar in bars]}


def policy_cohort_bar(assembled: dict, frozen: dict) -> dict:
    """E199: the bar recomputed over the frontier and near-frontier configurations alone, with its API result (a sensitivity)."""

    population, bars = bar_levels({**assembled, "rows": [row for row in assembled["rows"] if row.get("plotted", True)]})
    if not bars:
        return {"status": f"unavailable: fewer than {MIN_BAR_POPULATION} non-provisional frontier-family configurations", "population": population}
    bar = {**bars[0], "id": POLICY_BAR_ID, "rule": "lower-median displayed quality of the non-provisional frontier and near-frontier configurations (E199)"}
    result = interval_outputs(assembled, {**frozen, "barReferences": [bar]}, "api")
    return {"status": "evaluated", "population": population, "bar": bar, "api": result["bars"][0] if result["status"] == "evaluated" else {"status": result["status"]}}


def frontier_anchor_diagnostic(assembled: dict, frozen: dict, per_row: dict) -> dict:
    """E187: each basis rescored on anchors built from the frontier and near-frontier references alone (and E199's bar)."""

    by_id = {row["id"]: row for row in assembled["rows"]}
    references = [row_id for row_id in anchor_population(assembled, assembled["admitted"]) if by_id[row_id].get("plotted", True)]
    policy_bar = policy_cohort_bar(assembled, frozen)
    # Reviewer 79: the O145 retained rows the frontier-only population leaves out, named.
    retained = sorted(row["id"] for row in assembled["rows"] if not row.get("plotted", True))
    if len(references) < MIN_ANCHOR_REFERENCES:
        return {"label": FRONTIER_ANCHOR_LABEL, "status": f"unavailable: fewer than {MIN_ANCHOR_REFERENCES} frontier-family references", "references": references,
                "retainedExcluded": retained, "bar": policy_bar}
    return {"label": FRONTIER_ANCHOR_LABEL, "status": "evaluated", "references": references, "retainedExcluded": retained,
            "bases": _rebuilt_anchor_bases(assembled, frozen, per_row, references), "bar": policy_bar}


def _rebuilt_anchor_bases(assembled: dict, frozen: dict, per_row: dict, references: list[str]) -> dict:
    """Each basis rescored on anchors rebuilt from ``references`` by the freeze rule, against the frozen anchors."""

    main = assembled["mainWorkload"]
    by_id = {row["id"]: row for row in assembled["rows"]}
    rows = [row for row in assembled["rows"] if row["cost"]["workload"] == main]
    bases = {}
    for basis in BASES:
        # O157: Plan anchors rebuild from measured references only, as the freeze does.
        costs = {row_id: basis_cost_on(by_id[row_id], assembled["admitted"], basis) for row_id in references
                 if basis == "api" or plan_measured(by_id[row_id])}
        if len(costs) < MIN_ANCHOR_REFERENCES:
            bases[basis] = {"status": f"unavailable: fewer than {MIN_ANCHOR_REFERENCES} measured references (O157)"}
            continue
        rebuilt = anchor_math.anchor_object(costs, basis=basis, workload=main)
        primary = {row["id"]: per_row[row["id"]][basis]["value"] for row in rows}
        rescored = {row["id"]: anchor_math.value_score(anchor_math.cost_score(_basis_cost(row, basis), rebuilt), row["summary"].displayed, BETA) for row in rows}
        bases[basis] = {
            "anchors": {key: rebuilt[key] for key in ("low", "high", "referenceIds")},
            "exchangeRate": anchor_math.exchange_rate(rebuilt, BETA),
            "frozenExchangeRate": anchor_math.exchange_rate(frozen["workloads"][main]["anchors"][basis], BETA),
            "rankChanges": diagnostics.paired_rank_change(primary, rescored),
        }
    return bases


FAMILY_PRIMARY_LABEL = "one row per family, each family's primary configuration (diagnostic, E205); the frozen ladder and anchors stay primary"


def family_primary_diagnostic(assembled: dict, frozen: dict, per_row: dict) -> dict:
    """E205: the bar ladder and the anchors recomputed with one row per family, so the effect of how many efforts a family
    has evidenced is separable from E199's narrowing to frontier families (same rules, primary rows only)."""

    keep = {row["id"] for row in assembled["rows"] if row.get("familyPrimary", True)}
    population, bars = bar_levels({**assembled, "rows": [row for row in assembled["rows"] if row["id"] in keep]})
    references = [row_id for row_id in anchor_population(assembled, assembled["admitted"]) if row_id in keep]
    result = {
        "label": FAMILY_PRIMARY_LABEL, "population": population, "references": references,
        "ladder": [{key: bar[key] for key in ("id", "level", "levelConfiguration")} for bar in bars],
        "frozenLadder": [{key: bar[key] for key in ("id", "level")} for bar in frozen["barReferences"]],
    }
    if len(references) < MIN_ANCHOR_REFERENCES:
        return {**result, "status": f"unavailable: fewer than {MIN_ANCHOR_REFERENCES} family-primary references"}
    return {**result, "status": "evaluated", "bases": _rebuilt_anchor_bases(assembled, frozen, per_row, references)}


def cost_component_family(assembled: dict, frozen: dict, per_row: dict) -> list[dict]:
    """E172: the E149 cost-deletion object registered once per admitted basket unit (the Coding Agent Index is one unit)."""

    return [cost_removal(assembled, frozen, per_row, component) for component in assembled["admitted"]]


def _spread(values: list[float]) -> dict:
    """Median and range of a list, or nulls when it is empty."""

    if not values:
        return {"median": None, "min": None, "max": None, "n": 0}
    return {"median": statistics.median(values), "min": min(values), "max": max(values), "n": len(values)}


def subset_bridges(assembled: dict, frozen: dict, per_row: dict, expenditure: dict) -> list[dict]:
    """E10/E173: each subset workload's paired full/subset results and the missing components' expenditure shares.

    The rows evidenced on both the main workload W and the subset W_S are the
    main-workload rows (W_S is a subset of W). Each is scored on both workloads
    against that workload's own frozen anchors; missing costs are never filled.
    The missing components' shares come from the E22 expenditure object, so a
    subset row's readers see how large the omitted spend is among full rows.
    """

    main = assembled["mainWorkload"]
    main_components = frozen["workloads"][main]["components"]
    paired = [row for row in assembled["rows"] if row["cost"]["workload"] == main]
    bridges = []
    for workload, entry in sorted(frozen["workloads"].items()):
        if entry.get("role") != "subset":
            continue
        components = entry["components"]
        members = sorted(row["id"] for row in assembled["rows"] if row["cost"]["workload"] == workload)
        missing = [component for component in main_components if component not in components]
        shares = {component: _spread([item["shares"][component] for item in expenditure.values() if component in item["shares"]]) for component in missing}
        bases = {}
        for basis in BASES:
            anchors = entry["anchors"][basis]
            if anchors is None:
                bases[basis] = {"status": entry.get("anchorStatus", "unavailable")}
                continue
            full = {row["id"]: per_row[row["id"]][basis]["value"] for row in paired}
            restricted = {
                row["id"]: anchor_math.value_score(anchor_math.cost_score(basis_cost_on(row, components, basis), anchors), row["summary"].displayed, BETA)
                for row in paired
            }
            changes = diagnostics.paired_rank_change(full, restricted)
            differences = [restricted[key] - full[key] for key in full if full[key] is not None and restricted[key] is not None]
            bases[basis] = {
                "status": "evaluated",
                "exchangeRates": {"main": anchor_math.exchange_rate(frozen["workloads"][main]["anchors"][basis], BETA), "subset": anchor_math.exchange_rate(anchors, BETA)},
                "valueDifference": _spread(differences),
                "rows": {key: {"fullValue": full[key], "subsetValue": restricted[key]} for key in sorted(full)},
                "rankChanges": changes,
            }
        bridges.append({
            "workload": workload, "components": components, "subsetRows": members, "missingComponents": missing,
            "missingExpenditureShare": shares, "pairedRows": sorted(row["id"] for row in paired),
            "label": "paired full/subset bridge on rows evidenced on both workloads (E10); missing costs are never filled",
            "direction": "not known: a subset row's effect depends on its unobserved share of the missing components relative to the reference configurations",
            "bases": bases,
        })
    return bridges


# E219: the quality section's sensitivity band applied to the bar outputs. Each missing leaf is bounded by the cohort's
# observed range for that leaf instead of 0-100, which shows how much of the possible/confirmed gap is missing-leaf
# ignorance. It is a sensitivity, never evidence: it enters no label, no Θ and no published claim (O19, O25).
BAND_LABEL = "observed-range sensitivity, not evidence: missing leaves bounded by the cohort's observed range for that leaf (E219)"


def leaf_ranges(assembled: dict) -> dict:
    """The cohort's observed z range for each leaf (a leaf no row observes keeps its 0-100 domain)."""

    ranges = {}
    for leaf in q.LEAVES:
        values = [row["summary"].observations[leaf.key].z for row in assembled["rows"] if leaf.key in row["summary"].observations]
        ranges[leaf.key] = (min(values), max(values)) if values else (0.0, q.MISSING_UPPER.get(leaf.key, 100.0))
    return ranges


def band_summary(summary, ranges: dict):
    """A row's quality bounds with each missing leaf inside the cohort's observed range (E219)."""

    lower = upper = 0.0
    for leaf in q.LEAVES:
        observation = summary.observations.get(leaf.key)
        low, high = (observation.low, observation.high) if observation else ranges[leaf.key]
        lower, upper = lower + leaf.weight * low, upper + leaf.weight * high
    return dataclasses.replace(summary, lower=lower / 100.0, upper=upper / 100.0)


def observed_range_bars(assembled: dict, frozen: dict) -> dict:
    """E219: the API bar results recomputed on the band bounds, beside the published ones."""

    ranges = leaf_ranges(assembled)
    banded = {**assembled, "rows": [{**row, "summary": band_summary(row["summary"], ranges)} for row in assembled["rows"]]}
    result = interval_outputs(banded, frozen, "api")
    bars = [{key: bar.get(key) for key in ("status", "possibleQualifierN", "confirmedQualifierN", "confirmedCheapest", "possibleCheapest")} | {"bar": bar["reference"]["id"]}
            for bar in result.get("bars", [])]
    return {"label": BAND_LABEL, "status": result["status"], "ranges": ranges, "bars": bars}


# E221: for each row that can but need not reach a bar, the mean score its missing leaves would need (at the observed
# leaves' point values) for its full composite to reach the bar. It says what evidence would settle the row; it is a
# deterministic reading of published values, never a claim and never a label.
REQUIRED_LABEL = "required mean score on the missing leaves for the full composite to reach the bar (E221; not a claim)"
# E338 (on reviewer 95): u* holds the observed leaves at their point values, while qualification reads their rounding
# intervals, so an open row's u* can fall outside 0–100; it is published unclipped with this status, never as a guarantee.
REQUIRED_OUT_OF_DOMAIN = "outside the missing leaves' 0–100 domain at the observed point values: observed-score rounding decides this row (E338)"


def required_missing_score(summary, level: float) -> float | None:
    """u* = (100 H - sum of observed w z) / sum of missing w; None when no leaf is missing."""

    missing = sum(leaf.weight for leaf in q.LEAVES if leaf.key not in summary.observations)
    if not missing:
        return None
    observed = sum(leaf.weight * summary.observations[leaf.key].z for leaf in q.LEAVES if leaf.key in summary.observations)
    return (100.0 * level - observed) / missing


def required_domain(required: float | None) -> str | None:
    """E338: the status of a u* outside the missing leaves' 0–100 domain (published unclipped)."""

    return REQUIRED_OUT_OF_DOMAIN if required is not None and not 0.0 <= required <= 100.0 else None


def required_missing_scores(assembled: dict, frozen: dict) -> dict:
    """E221: the API rows that can possibly but not certainly reach each bar, with u* and their missing leaves."""

    by_id = {row["id"]: row for row in assembled["rows"]}
    result = interval_outputs(assembled, frozen, "api")
    bars = []
    for bar in result.get("bars", []):
        level = bar["reference"]["level"]
        open_rows = [row_id for row_id, status in bar["rows"].items() if status.get("possible") == "certified" and status.get("confirmed") != "certified"]
        rows = [{"row": row_id, "required": (required := required_missing_score(by_id[row_id]["summary"], level)), "domain": required_domain(required),
                 "missing": [leaf.key for leaf in q.LEAVES if leaf.key not in by_id[row_id]["summary"].observations]} for row_id in open_rows]
        bars.append({"bar": bar["reference"]["id"], "level": level, "rows": sorted(rows, key=lambda item: (item["required"] is None, item["required"] or 0.0, item["row"]))})
    return {"label": REQUIRED_LABEL, "status": result["status"], "bars": bars}


# O166 (2026-11-01): each ranking publishes the share of its cohort it ranks beside the previous release's share, and a drop
# is flagged (informational, never a hold), so a benchmark withdrawal cannot shrink a ranking without a rule noticing.
COVERAGE_DROP_FLAG = "ranks a smaller share of its cohort than the previous release (O166; informational, no hold)"
NO_PREVIOUS_COVERAGE = "first v3 release: no previous v3 release to compare"
PREVIOUS_COVERAGE_FILE = "previous_ranking_coverage.json"


def ranking_coverage(ranked: int, listed: int, previous: dict | None) -> dict:
    """O166: ranked ÷ cohort (ranked plus listed-not-ranked) for one ranking, against the previous release's published share."""

    cohort = ranked + listed
    share = ranked / cohort if cohort else None
    before = (previous or {}).get("share")
    flag = COVERAGE_DROP_FLAG if before is not None and share is not None and share < before else None
    out = {"ranked": ranked, "cohort": cohort, "share": share, "previousShare": before, "flag": flag,
           "status": NO_PREVIOUS_COVERAGE if before is None else "dropped" if flag else "held or rose"}
    if before is not None:
        out.update({"previousRanked": previous.get("ranked"), "previousCohort": previous.get("cohort"), "previousVersion": previous.get("version")})
        if previous.get("cohort") not in (None, cohort):
            out["status"] += f" (the cohort changed from {previous['cohort']} to {cohort} configurations, so the shares are of different cohorts)"
    return out


def coverage_text(coverage: dict) -> str:
    """O166's release-manifest line: this release's share against the previous release's, and why they differ in kind."""

    text = f"ranks {coverage['ranked']} of {coverage['cohort']} cohort configurations"
    if coverage["previousShare"] is None:
        return f"{text}; {NO_PREVIOUS_COVERAGE}"
    text += (f" ({coverage['share']:.0%}) against {coverage['previousRanked']} of {coverage['previousCohort']} "
             f"({coverage['previousShare']:.0%}) at {coverage['previousVersion']}")
    if coverage.get("previousCohort") not in (None, coverage["cohort"]):
        text += "; the cohort changed, so the shares are of different cohorts"
    return f"{text}; {coverage['flag']}" if coverage["flag"] else text


# E207: the frozen ladder's standing in the current population, so a bar most rows have outgrown is flagged, not silent.
BAR_LIFETIME = "until the next anchor re-freeze or methodology version, whichever comes first"
BAR_STALE_LOW = "headline bar below the current population's lower quartile: re-freeze the ladder at the next anchor version (informational; no score changes)"
BAR_STALE_HIGH = "headline bar above the current population's upper quartile: re-freeze the ladder at the next anchor version (informational; no score changes)"


def bar_currency(assembled: dict, frozen: dict, margin: float | None = None) -> dict:
    """E207: each frozen bar's reach in the current bar population, the ladder this population would freeze, and a flag
    when the headline bar has left the current interquartile range."""

    population, current = bar_levels(assembled)
    displayed = [row["summary"].displayed for row in assembled["rows"] if row["id"] in set(population)]
    bars = [{"bar": bar["id"], "level": bar["level"], "reachN": sum(1 for value in displayed if value >= bar["level"]), "populationN": len(displayed)}
            for bar in frozen["barReferences"]]
    levels = {bar["id"]: bar["level"] for bar in current}
    headline = next((bar["level"] for bar in frozen["barReferences"] if bar["id"] == BAR_ID), None)
    flag = None
    if headline is not None and len(levels) == len(BAR_LADDER):
        flag = BAR_STALE_LOW if headline < levels[BAR_LADDER[1][0]] else BAR_STALE_HIGH if headline > levels[BAR_LADDER[2][0]] else None
    # Reviewer 76: adjacent frozen bars closer than the quality noise margin (O44) are not statistically distinct levels.
    levels_sorted = sorted(bar["level"] for bar in frozen["barReferences"])
    spacing = min((high - low for low, high in zip(levels_sorted, levels_sorted[1:])), default=None)
    spacing_flag = (f"adjacent bars {spacing:.1f} quality points apart at the closest, under the {margin:.1f}-point noise margin (O44): "
                    "the ladder's levels are not statistically distinct, so read the noise-margin companions") if spacing is not None and margin is not None and spacing < margin else None
    return {"lifetime": BAR_LIFETIME, "bars": bars, "currentLadder": [{key: bar[key] for key in ("id", "level")} for bar in current], "flag": flag,
            "minSpacing": spacing, "spacingFlag": spacing_flag}


INDICATIVE_LABEL = "not ranked, not comparable: quality on the leaves the configuration has, renormalised, with no imputation (O41)"


def listed_indicative(assembled: dict, frozen: dict) -> list[dict]:
    """O41: for each frontier or near-frontier family listed under O38, an indicative value on its remaining leaves,
    published apart from the ranking with no rank and no label."""

    result = []
    for row in assembled.get("listed", []):
        entry = {"id": row["id"], "name": row["name"], "label": INDICATIVE_LABEL, "workload": row["cost"]["workload"],
                 "missing": [leaf.key for leaf in q.LEAVES if leaf.key not in row["evidence"]["observations"]],
                 "quality": row["summary"].displayed, "coverage": row["summary"].coverage}
        for basis in BASES:
            # A workload no ranked row uses has no frozen anchors, so the indicative row then has no cost score.
            anchors = (frozen["workloads"].get(row["cost"]["workload"]) or {}).get("anchors", {}).get(basis)
            cost = _basis_cost(row, basis)
            cost_score = anchor_math.cost_score(cost, anchors) if anchors and cost is not None else None
            entry[basis] = {"costUsd": cost, "costScore": cost_score, "value": anchor_math.value_score(cost_score, row["summary"].displayed, BETA)}
        result.append(entry)
    return result


def listed_beyond_anchors(listed: list[dict], frozen: dict) -> list[dict]:
    """O58: listed configurations whose cost lies outside a ranking's frozen anchors. The clip gate counts ranked rows
    only, so these never hold a release; they are disclosed with the factor, and a rendered-frontier point is marked."""

    result = []
    for row in listed:
        for basis in BASES:
            # As for the indicative value, a workload no ranked row uses has no frozen anchors to lie beyond.
            anchors = (frozen["workloads"].get(row["cost"]["workload"]) or {}).get("anchors", {}).get(basis)
            cost = _basis_cost(row, basis)
            if not anchors or cost is None or cost <= 0:
                continue
            factor = anchor_math.beyond_factor(cost, anchors)
            if factor > 1.0:
                result.append({"id": row["id"], "name": row["name"], "basis": basis, "workload": row["cost"]["workload"], "costUsd": cost,
                               "side": "below the low anchor" if cost < anchors["low"] else "above the high anchor", "factor": factor,
                               "beyondFactorLimit": factor > anchor_math.BEYOND_FACTOR_LIMIT, "renderedFrontier": row.get("aaTier") == "frontier"})
    return result


def _rule(rule: str, status: str, detail: str) -> dict:
    return {"rule": rule, "status": status, "detail": detail}


def _valuation_outside_entries(members: list[dict], basis: str, anchors: dict, scores_of: dict,
                               workload_values: dict, ranks_main: dict, ranks_within: dict,
                               main: str, *, o94_applies: bool) -> list[dict]:
    """E380: the valuation-outside rows of one gate entry, each with its reason, cost, side,
    factor to the anchor, factor-limit breach, unclipped cost score and value, and the rank
    it would have without clipping (competition rank of that unclipped value among the other
    rows' published values on the same panel/workload; None when it has no quality). Rows
    inside the anchors are listed too (factor 1.0); only beyond-anchor rows count toward
    the review flag. Scoring itself is untouched: these rows keep their clipped figures.
    An outcome-3 row (GATE_NOT_IN_FORCE) with available bounds also carries
    ``currentTariffCostUsd``: its applied cost scaled by the basis's current-tariff ratio
    bounds (apiCost on the API basis, planCost on Plan, whose upper end stays None when
    the bound is open); None for outcome-4 rows, O94-only rows and unavailable bounds."""

    entries = []
    for row in members:
        reason = valuation_outside_reason(row, o94_applies=o94_applies)
        if reason is None:
            continue
        cost = _basis_cost(row, basis)
        if cost is None or cost <= 0:
            continue
        factor = anchor_math.beyond_factor(cost, anchors)
        unclipped_score = anchor_math.unclipped_score(cost, anchors)
        unclipped_value = anchor_math.value_score(unclipped_score, row["summary"].displayed, BETA)
        if row["cost"]["workload"] == main:
            clipped_rank = ranks_main.get(row["id"])
        else:
            clipped_rank = ranks_within.get(row["id"])
        unclipped_rank = None
        if unclipped_value is not None:
            unclipped_rank = 1 + sum(1 for other_id, value in workload_values.items()
                                     if other_id != row["id"] and value is not None and value > unclipped_value)
        gate = row.get("valuationGate") or {}
        bounds = gate.get("bounds") or {}
        tariff = None
        if gate.get("outcome") == GATE_NOT_IN_FORCE and bounds.get("status") == "available":
            low, high = bounds["apiCost" if basis == "api" else "planCost"]
            tariff = [cost * low, None if high is None else cost * high]
        entries.append({
            "row": row["id"],
            "reason": reason,
            "costUsd": cost,
            "currentTariffCostUsd": tariff,
            "side": "above" if cost > anchors["high"] else "below" if factor > 1.0 else "inside",
            "beyondFactor": factor,
            "exceedsFactorLimit": factor > anchor_math.BEYOND_FACTOR_LIMIT,
            "unclippedCostScore": unclipped_score,
            "unclippedValue": unclipped_value,
            "unclippedRank": unclipped_rank,
            "clippedRank": clipped_rank,
        })
    return sorted(entries, key=lambda entry: entry["row"])


# O144, O146 (2026-11-01): route brackets. A Claude transfer (an Opus 5.5 multiple applied to another Claude model) and a
# same-model cross-effort route (O88) assume one API-dollar multiple; a plan meter counting tokens makes the multiple scale
# with the target's price per metered token. Each such Plan row is rescored at M x min(1, r) and M x max(1, r), the others
# held at their displayed values, and its value and rank ranges published (an S2-style sensitivity; scores unchanged).
BRACKET_RULES = {"claude-transfer": "O144", "cross-effort": "O146"}


def price_per_token(page: dict, mix: dict | None = None) -> float | None:
    """USD per million tokens: over a fixed token mix (O144; the registry's shared mix, cache writes excluded), else over the
    configuration's own Intelligence Index token mix from its category costs (O146)."""

    prices = {"input": page.get("price1mInputTokens"), "cache": page.get("cacheHitPrice"), "output": page.get("price1mOutputTokens")}
    if any(not isinstance(value, (int, float)) or value <= 0 for value in prices.values()):
        return None
    if mix is not None:
        return (mix["uncachedInputPct"] * prices["input"] + mix["cacheReadPct"] * prices["cache"] + mix["outputPct"] * prices["output"]) / (
            mix["uncachedInputPct"] + mix["cacheReadPct"] + mix["outputPct"])
    cost = page.get("intelligenceIndexCost") or {}
    spend = {"input": cost.get("nonCacheInput"), "cache": cost.get("cacheRead"), "output": cost.get("output")}
    if any(not isinstance(value, (int, float)) for value in spend.values()):
        return None
    tokens = sum(spend[key] / prices[key] for key in spend)
    return sum(spend.values()) / tokens if tokens > 0 else None


BRACKET_CATEGORIES = {"input": "price1mInputTokens", "cacheRead": "cacheHitPrice", "cacheWrite": "cacheWritePrice", "output": "price1mOutputTokens"}


def category_bracket(target: dict, donor: dict, multiple: float) -> list[float] | None:
    """Reviewer 78: the wider bracket beside O144's shared-mix one, [M * min_k min(1, r_k), M * max_k max(1, r_k)] over every
    priced token category k, cache writes included, so a category whose price ratio departs from the mix's is not hidden."""

    ratios = [target[field] / donor[field] for field in BRACKET_CATEGORIES.values()
              if isinstance(target.get(field), (int, float)) and isinstance(donor.get(field), (int, float)) and donor[field] > 0]
    if len(ratios) < len(BRACKET_CATEGORIES):
        return None
    return [multiple * min(1.0, min(ratios)), multiple * max(1.0, max(ratios))]


def route_bracket_kind(route: dict) -> str | None:
    if route.get("sameModelAcrossEfforts"):
        return "cross-effort"
    if route.get("provider") == "Anthropic" and route.get("valueMultipleKind") == "user_assumption" and route.get("donorRouteId"):
        return "claude-transfer"
    return None


def route_brackets(plan_rows: list[dict], per_plan: dict, frozen: dict, routes: list[dict], pages: dict, mix: dict) -> list[dict]:
    """O144, O146: each bracketed Plan row's multiple, value and rank ranges."""

    by_id = {route["id"]: route for route in routes}
    values = {row_id: entry["plan"]["value"] for row_id, entry in per_plan.items()}
    out = []
    for row in plan_rows:
        selected = row["routeSelection"]["selected"]
        kind = route_bracket_kind(selected["route"]) if selected else None
        multiple = (row.get("plan") or {}).get("multiple")
        if kind is None or not multiple or values.get(row["id"]) is None:
            continue
        donor = by_id.get(selected["route"].get("donorRouteId")) or {}
        donor_id = (donor.get("modelIds") or [None])[0]
        target, source = pages.get(row["configurationId"]), pages.get(donor_id)
        fixed = mix if kind == "claude-transfer" else None
        target_price = price_per_token(target, fixed) if target else None
        donor_price = price_per_token(source, fixed) if source else None
        entry = {"rowId": row["id"], "configurationId": row["configurationId"], "routeId": selected["route"]["id"], "kind": kind, "rule": BRACKET_RULES[kind],
                 "donorConfigurationId": donor_id, "multiple": multiple}
        if target_price is None or donor_price is None:
            out.append({**entry, "status": "not computable: a price or category cost is missing"})
            continue
        ratio = target_price / donor_price
        anchors = _anchors_for(frozen, row["cost"]["workload"], "plan")
        api_cost = row["cost"]["costUsd"]
        ends = []
        for factor in (min(1.0, ratio), max(1.0, ratio)):
            cost_score = anchor_math.cost_score(api_cost / (multiple * factor), anchors) if anchors and api_cost else None
            value = anchor_math.value_score(cost_score, row["summary"].displayed, BETA)
            rank = 1 + sum(1 for other, other_value in values.items() if other != row["id"] and other_value is not None and value is not None and other_value > value)
            ends.append((multiple * factor, value, rank))
        out.append({**entry, "status": "evaluated", "priceRatio": ratio, "multipleRange": [ends[0][0], ends[1][0]],
                    "valueRange": [ends[0][1], ends[1][1]], "rankRange": [ends[1][2], ends[0][2]],
                    "displayedValue": values[row["id"]],
                    **({"categoryMultipleRange": category_bracket(target, source, multiple)} if kind == "claude-transfer" else {})})
    return out


# O186 (2026-11-05, on reviewer 106): a route measured before a provider-announced limit change that states its factor (a
# limit-change record's "announcedFactor", e.g. OpenAI doubling every Pro tier's limits on 2026-10-29) is rescored at its
# multiple times that factor, a sensitivity only: a provider figure never enters a numerator or a score (O72).
ANNOUNCED_CHANGE_LABEL = "announced-change sensitivity: multiple x the provider's announced limit factor (sensitivity; provider announcement, not a measurement; O186)"


def announced_change_sensitivity(plan_rows: list[dict], per_plan: dict, frozen: dict, records: list[dict]) -> dict:
    """O186: each flagged Plan row whose route predates a quantified limit change, rescored at multiple x factor."""

    values = {row_id: entry["plan"]["value"] for row_id, entry in per_plan.items()}
    quantified = [record for record in records if record.get("type") == "limit" and record.get("announcedFactor")]
    out = []
    for row in plan_rows:
        selected = row["routeSelection"]["selected"]
        multiple = (row.get("plan") or {}).get("multiple")
        if not selected or not multiple or values.get(row["id"]) is None:
            continue
        route = selected["route"]
        measured = route.get("sourcePublicationDate") or route.get("validFrom") or ""
        for record in quantified:
            # E360: a record naming models applies only to those models' routes (plan_admission.applies).
            if not plan_admission.applies(record, route) or not measured < record["date"]:
                continue
            factor = float(record["announcedFactor"])
            anchors = _anchors_for(frozen, row["cost"]["workload"], "plan")
            api_cost = row["cost"]["costUsd"]
            cost_score = anchor_math.cost_score(api_cost / (multiple * factor), anchors) if anchors and api_cost else None
            value = anchor_math.value_score(cost_score, row["summary"].displayed, BETA)
            rank = 1 + sum(1 for other, other_value in values.items() if other != row["id"] and other_value is not None and value is not None and other_value > value)
            out.append({"rowId": row["id"], "routeId": route["id"], "change": record["date"], "factor": factor, "multiple": multiple,
                        "scaledMultiple": multiple * factor, "displayedValue": values[row["id"]], "value": value, "rank": rank,
                        "direction": "likely understated" if factor > 1 else "likely overstated"})
    return {"label": ANNOUNCED_CHANGE_LABEL, "rows": out}


CROSSCHECK_COMPONENT = "terminalbench-4-1"


# O182 (2026-11-03, on reviewer 103, amending O160): while a ranking's workload cross-check (E41) reads "low agreement" (τ_b
# below 0.5), it issues no confirmed-cheapest interval label and no scenario-supported cheapest label; the tables, the
# displayed-record answers and the attribution stay, and the release is not held. "Uncertain agreement" (the point estimate
# at least 0.5, the interval reaching below it) keeps the labels, each carrying the warning.
LABEL_GATE = "labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) is below 0.5 (O182, O183)"


LABEL_GATE_UNCHECKED = ("labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) "
                        "cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187)")


def label_gate(rows: list[dict], main: str) -> str | None:
    """O182: the withholding reason when the ranking's E41 cross-check reads low agreement, else None. O187 (2026-11-05, on
    reviewer 107): a check that cannot be computed fails safe and withholds the labels as well."""

    check = workload_cross_check(rows, main).get("attemptCheck") or {}
    if check.get("tau") is None:
        return LABEL_GATE_UNCHECKED
    return LABEL_GATE if check.get("warning") == "low agreement" else None


def withhold_bars(result: dict, gate: str | None) -> dict:
    """O182: an interval output whose bar answers are withheld; the evaluated status and answer are kept beside the gate."""

    if not gate:
        return result
    bars = [{**bar, "status": gate, "evaluatedStatus": bar["status"], "confirmedCheapest": None, "withheldConfirmedCheapest": bar.get("confirmedCheapest")}
            for bar in result.get("bars", [])]
    return {**result, "bars": bars, "labelGate": gate}


def workload_cross_check(rows: list[dict], main: str, components: list[str] | None = None) -> dict:
    """E41, E68 (reviewer 77): Terminal-Bench 4.1's cost per solved task on AA's own execution (the component's cost per
    attempted task over AA's resolved fraction, never a tbench.ai gap fill) against the basket-cost rank, over the main-
    workload rows that have both; the statistic is suppressed below 8 rows, and the panel and its size are always published."""

    per_solve, per_attempt, basket = {}, {}, {}
    for row in rows:
        component = (row["components"].get(CROSSCHECK_COMPONENT) or {}).get("detail") or {}
        observation = row["evidence"]["observations"].get("terminalBench")
        source = (row["evidence"]["provenance"].get("terminalBench") or {}).get("source", "")
        if row["cost"]["workload"] != main or row["cost"]["costUsd"] is None or observation is None or not source.startswith("AA "):
            continue
        value = diagnostics.cost_per_solve(component.get("costPerTaskUsd"), observation.z / 100.0)
        if value is not None:
            per_solve[row["id"]], basket[row["id"]] = value, row["cost"]["costUsd"]
            per_attempt[row["id"]] = component["costPerTaskUsd"]
    result = diagnostics.workload_crosscheck(per_solve, basket, label="Terminal-Bench 4.1 cost per solved task (AA execution) against basket cost")
    # O183 (2026-11-05, on reviewer 105, amending O182): cost per solved task also reads success, so a ranking whose basket
    # tracks the execution's cost per attempted task exactly can still read low agreement; the like-for-like check (cost per
    # attempted task against basket cost) is the one that gates labels, the success-adjusted one stays a diagnostic.
    attempt = diagnostics.workload_crosscheck(per_attempt, basket, label="Terminal-Bench 4.1 cost per attempted task (AA execution) against basket cost")
    return {**result, "benchmark": "Terminal-Bench 4.1", "n": len(result["panel"]), "minRows": diagnostics.CROSSCHECK_MIN_ROWS,
            "attemptCheck": {key: attempt[key] for key in ("tau", "interval", "warning")},
            "attribution": cross_check_attribution(rows, per_solve, components) if components and result["tau"] is not None else None}


def cross_check_attribution(rows: list[dict], per_solve: dict, components: list[str]) -> dict:
    """Reviewer 78: what drives a disagreement between the basket-cost order and cost per solved task, from captured data
    only: the tau-b with each basket component left out of the basket cost in turn, and the five most discordant rows with
    their component-cost shares (a diagnostic beside E41's warning; nothing changes a score)."""

    by_id = {row["id"]: row for row in rows if row["id"] in per_solve}
    leave_one_out = {}
    for component in components:
        rest = [item for item in components if item != component]
        basket = {row_id: restricted_cost(row["components"], rest) for row_id, row in by_id.items()}
        leave_one_out[component] = diagnostics.agreement(per_solve, basket, label=f"without {component}", min_rows=diagnostics.CROSSCHECK_MIN_ROWS)["tau"]
    basket = {row_id: row["cost"]["costUsd"] for row_id, row in by_id.items()}
    solve_rank = diagnostics.competition_ranks(per_solve, lower_is_better=True)
    basket_rank = diagnostics.competition_ranks(basket, lower_is_better=True)
    gaps = sorted(by_id, key=lambda row_id: (-abs(solve_rank[row_id] - basket_rank[row_id]), row_id))[:5]
    total = lambda row: sum(by_id[row]["components"][item]["costUsd"] for item in components)  # noqa: E731
    inversions = [{"row": row_id, "basketRank": basket_rank[row_id], "costPerSolveRank": solve_rank[row_id],
                   "componentShares": {item: by_id[row_id]["components"][item]["costUsd"] / total(row_id) for item in components}}
                  for row_id in gaps]
    return {"leaveOneOut": leave_one_out, "largestRankGaps": inversions}


def score(assembled: dict, frozen: dict) -> dict:
    """Scores per basis, ranks, gates, disclosures, interval outputs, diagnostics and the active-rules manifest."""

    main = assembled["mainWorkload"]
    if frozen["mainWorkload"] != main:
        raise ValueError("the admitted main workload changed since the anchors were frozen; this is a workload migration (run `freeze`)")
    rows = assembled["rows"]
    per_row = {}
    for row in rows:
        entry = {}
        for basis in BASES:
            anchors = _anchors_for(frozen, row["cost"]["workload"], basis)
            cost = _basis_cost(row, basis)
            cost_score = anchor_math.cost_score(cost, anchors) if anchors else None
            entry[basis] = {"costUsd": cost, "costScore": cost_score, "value": anchor_math.value_score(cost_score, row["summary"].displayed, BETA)}
        per_row[row["id"]] = entry
    # O48: the Plan basis is ranked over one row per configuration and plan; each configuration's own Plan figures are
    # those of its representative row (its selected route).
    plan_assembled = plan_variants(assembled)
    plan_rows = plan_assembled["rows"]
    per_plan = {}
    for row in plan_rows:
        anchors = _anchors_for(frozen, row["cost"]["workload"], "plan")
        cost = _basis_cost(row, "plan")
        cost_score = anchor_math.cost_score(cost, anchors) if anchors else None
        per_plan[row["id"]] = {"plan": {"costUsd": cost, "costScore": cost_score, "value": anchor_math.value_score(cost_score, row["summary"].displayed, BETA)}}
    plan_ranks, plan_within = workload_ranks({row_id: entry["plan"]["value"] for row_id, entry in per_plan.items()},
                                             {row["id"]: row["cost"]["workload"] for row in plan_rows}, main)
    brackets = route_brackets(plan_rows, per_plan, frozen, assembled.get("planRoutes", []), {row["id"]: row.get("page") or {} for row in rows},
                              assembled.get("costMix") or {})
    representative = {row["configurationId"]: row["id"] for row in plan_rows if row["representative"]}
    api_ranks, api_within = workload_ranks({row_id: entry["api"]["value"] for row_id, entry in per_row.items()},
                                           {row["id"]: row["cost"]["workload"] for row in rows}, main)
    ranks = {"api": api_ranks, "plan": {row_id: plan_ranks[plan_id] for row_id, plan_id in representative.items() if plan_id in plan_ranks},
             "apiWithin": api_within, "planWithin": {row_id: plan_within[plan_id] for row_id, plan_id in representative.items() if plan_id in plan_within}}
    gates, influence, exchange = {}, {}, {}
    o94_applies = _freeze_applies_o94(frozen)
    valuation_flag = {"status": "vacuous", "detail": "no valuation-outside ranked row beyond an anchor and no rank changed by clipping, on either basis (E380)"}
    valuation_fired_details = []
    valuation_passed_details = []
    for basis in BASES:
        basis_rows, scores_of = (rows, per_row) if basis == "api" else (plan_rows, per_plan)
        basis_ranks_main, basis_ranks_within = (api_ranks, api_within) if basis == "api" else (plan_ranks, plan_within)
        clip = []
        for workload in frozen["workloads"]:
            # O157: assumed plan rows are scored and flagged but outside the Plan clip-gate population.
            # E380: a row failing the valuation part of anchor eligibility is likewise scored and
            # flagged but outside G on each basis and never holds the gate, because no re-freeze
            # can take it as a reference (E184), so O120's remedy cannot reach it. It stays in
            # `members` for scoring and is disclosed in valuationOutsideGate. E37 partial rows stay.
            members = [row for row in basis_rows if row["cost"]["workload"] == workload]
            outside_reasons = {row["id"]: valuation_outside_reason(row, o94_applies=o94_applies) for row in members}
            costs = {row["id"]: _basis_cost(row, basis) for row in members
                     if outside_reasons[row["id"]] is None and (basis == "api" or plan_measured(row))}
            anchors = frozen["workloads"][workload]["anchors"][basis]
            if anchors:
                workload_values = {row["id"]: scores_of[row["id"]][basis]["value"] for row in members}
                outside_entries = _valuation_outside_entries(
                    members, basis, anchors, scores_of, workload_values, basis_ranks_main, basis_ranks_within, main,
                    o94_applies=o94_applies)
                if costs:
                    outside = sorted(row["id"] for row in members if basis == "plan" and not plan_measured(row))
                    clip.append({"workload": workload, **anchor_math.clip_gate(costs, anchors),
                                 **({"outsideGate": outside} if basis == "plan" else {}),
                                 "valuationOutsideGate": outside_entries})
                elif outside_entries:
                    # G is empty here (every ranked row on this workload is valuation-outside or,
                    # on Plan, assumed): the gate tests nothing and cannot hold, but the
                    # disclosure and the review flag still publish.
                    entry = {"workload": workload, "basis": basis, "rows": 0, "clipped": [],
                             "allowance": max(1.0, anchor_math.CLIP_SHARE_LIMIT * 0),
                             "beyondFactorLimit": [], "hold": False, "remedy": None,
                             "valuationOutsideGate": outside_entries}
                    if basis == "plan":
                        entry["outsideGate"] = sorted(row["id"] for row in members if not plan_measured(row))
                    clip.append(entry)
                # E380 review flag (informational, never holds): fired when the valuation-outside
                # rows beyond an anchor exceed max(1, 10% of the ranking's ranked rows on this
                # basis), or any such row's clipped and unclipped ranks differ.
                beyond = [e for e in outside_entries if e["beyondFactor"] > 1.0]
                ranked_on_basis = sum(1 for row in basis_rows if scores_of[row["id"]][basis]["value"] is not None)
                allowance = max(1.0, anchor_math.CLIP_SHARE_LIMIT * ranked_on_basis)
                rank_differs = [e for e in outside_entries
                                if e["unclippedValue"] is not None and e["clippedRank"] != e["unclippedRank"]]
                if beyond or rank_differs:
                    fire = len(beyond) > allowance or bool(rank_differs)
                    if fire:
                        detail = (f"valuation-outside rows beyond an anchor on {basis}: "
                                  + ", ".join(e["row"] for e in beyond)
                                  + f" ({len(beyond)} beyond; allowance max(1, 10% of {ranked_on_basis} ranked rows on the basis) = {allowance:g}); "
                                  + ("clipped and unclipped ranks differ for: " + ", ".join(e["row"] for e in rank_differs) if rank_differs else "no rank differs under clipping")
                                  + "; informational review only (E380), never holds a release")
                        valuation_fired_details.append(detail)
                    else:
                        valuation_passed_details.append(
                            f"{len(beyond)} valuation-outside row(s) beyond an anchor within the allowance on the {basis} basis; clipped and unclipped ranks agree; informational only (E380), never holds")
        gates[basis] = clip
        influence[basis] = anchor_math.panel_cost_influence(
            [{"id": row["id"], "workloadId": row["cost"]["workload"], "costScore": scores_of[row["id"]][basis]["costScore"], "qualityScore": row["summary"].displayed} for row in basis_rows],
            BETA,
            main,
        )
        # E189: how closely the cost-only and quality-only orderings follow the value ordering on the same panel.
        panel_rows = [row for row in basis_rows if row["cost"]["workload"] == main and scores_of[row["id"]][basis]["value"] is not None]
        values = [scores_of[row["id"]][basis]["value"] for row in panel_rows]
        influence[basis]["orderingAgreement"] = {
            "costVsValue": diagnostics.kendall_tau_b([scores_of[row["id"]][basis]["costScore"] for row in panel_rows], values) if len(panel_rows) >= 2 else None,
            "qualityVsValue": diagnostics.kendall_tau_b([row["summary"].displayed for row in panel_rows], values) if len(panel_rows) >= 2 else None,
        }
        main_anchors = frozen["workloads"][main]["anchors"][basis]
        exchange[basis] = {**anchor_math.exchange_rate(main_anchors, BETA), "curve": anchor_math.exchange_rate_curve(BETA, [4.0, 16.0, 64.0, 256.0, 1024.0]),
                           "anchorLow": main_anchors["low"], "anchorHigh": main_anchors["high"]}
    if valuation_fired_details:
        valuation_flag = {"status": "fired", "detail": "; ".join(valuation_fired_details)}
    elif valuation_passed_details:
        valuation_flag = {"status": "passed", "detail": "; ".join(valuation_passed_details)}
    hold = any(item["hold"] for basis in BASES for item in gates[basis])
    yield_ = plan_routes.identification_yield({row["id"]: row["routeSelection"]["selected"] for row in plan_rows})
    agreement = _quality_agreement(rows)
    cohort_rows = rows + assembled.get("listed", [])
    check_cognition_fills(cohort_rows, assembled["cognition"])
    measured = _measured_only_view(rows, frozen, per_row, plan_rows)
    readiness = cost_diagnostics.basket_readiness(rows, assembled["admission"], main)
    interval_rows = sorted(row["id"] for row in rows if (row["evidence"]["provenance"].get("terminalBench") or {}).get("ci95HalfWidthPct"))
    # I63 L5: the lifecycle entry counts plan rows, where the route flags sit.
    lifecycle_flagged = sorted(row["id"] for row in plan_rows if {"possibly-superseded", "expired"} & set((row.get("plan") or {}).get("flags", [])))
    fault_flagged = sorted(row["id"] for row in plan_rows if plan_routes.FAULT_FLAG in row["plan"].get("flags", []))
    caveated = sorted((row for row in rows if aa_cost_caveat(row)), key=lambda row: row["id"])
    coverage = ranking_coverage(len(rows), len(assembled.get("incomplete", [])), assembled.get("previousRankingCoverage"))
    manifest = [
        _rule("clip gate (E20)", "fired" if hold else "passed", f"release held; remedy: {anchor_math.CLIP_REMEDY}" if hold else f"no anchor-eligible row exceeds the clipping allowance (E380: valuation-outside rows are outside G and never hold; see valuationOutsideGate)"),
        _rule("valuation outside gate (E380)", valuation_flag["status"], valuation_flag["detail"]),
        _rule("cost influence flag (E91)", "fired" if influence["api"]["flag"] or influence["plan"]["flag"] else "passed", "cost not discriminating (< 10%); informational only; beta never changes (O2)"),
        _rule("realised influence (E272)", "fired" if offsetting(influence) else "passed",
              "; ".join(offsetting(influence)) + "; informational only, beta never changes (O2)" if offsetting(influence)
              else "cost's value-variance allocation lies within 0-100% on both bases"),
        _rule("quality influence flag (E126)", "fired" if influence["api"]["qualityFlag"] or influence["plan"]["qualityFlag"] else "passed", "quality not discriminating (cost share > 90%); informational only"),
        _rule("subset scoring (O17)", "fired" if any(row["cost"]["subset"] for row in rows) else "vacuous", "subset rows scored on their own workload and anchors"),
        _rule("partial component flag (E37)", "fired" if any(row["cost"]["partialComponents"] for row in rows) else "vacuous", "AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209)"),
        _rule("route dominance filter (E88)", "fired" if any(row["routeSelection"]["dominated"] for row in rows) else "vacuous", "certifiably dearer routes set aside"),
        _rule("Plan exploratory label (E61)", "fired" if yield_["exploratory"] else "passed", "fewer than half of Plan rows have an identified M_W"),
        # I62 L7: the evidence lifecycle, valuation and clock gates are rules too.
        _rule("Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79)",
              "fired" if lifecycle_flagged else "passed",
              f"{len(lifecycle_flagged)} of {len(plan_rows)} plan rows carry a possibly-superseded or expired route: " + ", ".join(lifecycle_flagged)
              if lifecycle_flagged else "every selected route is fresh"),
        # I77 M1: O91/O92 fault windows, with the rows they flag.
        _rule("acknowledged accounting-fault windows (O91, O92, O93, O95, O96)", "fired" if fault_flagged else "passed",
              f"{len(fault_flagged)} of {len(plan_rows)} plan rows rest on a measurement inside an acknowledged fault window; they stay selected and "
              "yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: " + ", ".join(fault_flagged)
              if fault_flagged else "no selected route rests on a measurement in a fault window"),
        # I80 L5: O94 rows, with the factor each competes over.
        _rule("AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114)", "fired" if caveated else "passed",
              "ranked at the published cost; compete in interval outputs and the scenario labels' BlockerSafe test over [C, factor × C] ([C, ∞) without a stated factor, O98) without a label (scenario frequencies draw them at the published cost, O114), and leave the anchor "
              "population at the next freeze: " + ", ".join(f"{row['id']} (up to {caveat_factor(row):g}×)" if caveat_factor(row) else f"{row['id']} (no factor stated: [C, ∞), O98)" for row in caveated)
              if caveated else "no AA cost note names an omitted pricing term"),
        _rule("valuation-basis gate (E170)", "fired" if any(row["valuationGate"]["outcome"] not in GATE_SCORED for row in rows) else "passed",
              "rows outside the scored valuation outcomes: " + ", ".join(sorted(row["id"] for row in rows if row["valuationGate"]["outcome"] not in GATE_SCORED))
              if any(row["valuationGate"]["outcome"] not in GATE_SCORED for row in rows) else "every ranked row is compatible as captured or after evidenced revaluation"),
        _rule("source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218)", "passed",
              "every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise"),
        _rule("build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225)", "passed",
              "the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), a staged all-provider plan search (three O71 stages, four from O222, 2026-12-02) (O71, O75), "
              "the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) "
              "and the frontier path checks (E195, E204) hold; the build stops otherwise"),
        _rule("score swing gate (E177)", "vacuous", "not evaluated: no cross-release replay bridge is built (E177)"),
        _rule("ranking coverage (O166)", "fired" if coverage["flag"] else "vacuous" if coverage["previousShare"] is None else "passed",
              coverage_text(coverage)),
        _rule("anchor migration (E184)", "fired" if assembled.get("deferred") else "vacuous",
              "deferred: " + ", ".join(item["component"] for item in assembled["deferred"]) if assembled.get("deferred") else "no main-workload migration deferred"),
        _rule("frozen admission (O169)", "fired" if assembled.get("frozenBelowThreshold") else "vacuous",
              "below the admission threshold, kept until the next re-freeze: " + ", ".join(item["component"] for item in assembled["frozenBelowThreshold"])
              if assembled.get("frozenBelowThreshold") else "every frozen component still meets the admission threshold"),
        _rule("configuration map coverage", "fired" if not all(row["configurationMapped"] for row in rows) else "passed",
              "cohort rows without a configuration-map entry (chart labels; the agent record is derived, E267): " + ", ".join(sorted(row["id"] for row in rows if not row["configurationMapped"])) if not all(row["configurationMapped"] for row in rows) else "every cohort row has a configuration-map entry"),
        _rule("quality clipping audit (E110)", "fired" if any(item["anchorPosition"] != "inside" for row in rows for item in row["evidence"]["clipAudit"]) else "passed", "saturation disclosed; domain violations block the build"),
        _rule("full benchmark set (O36, O38)", "fired" if assembled.get("incomplete") else "passed",
              "listed, not ranked: " + ", ".join(item["id"] for item in assembled["incomplete"]) if assembled.get("incomplete") else "every cohort configuration has every leaf"),
        # E235: the missing-leaf rules stay defined but cannot fire on a ranked row while O36 holds.
        _rule("missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226)", "fired" if any(row["summary"].coverage < 1.0 - 1e-9 for row in rows) else "vacuous",
              "no ranked row has a missing leaf (O36)"),
        _rule("S1M interval stream (E145)", "fired" if interval_rows else "vacuous",
              "widens the published confidence intervals of: " + ", ".join(interval_rows) if interval_rows
              else "dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236)"),
        _rule("provider-claim label denial (E233)", "fired" if any(provider_claimed(row) for row in rows) else "vacuous",
              "competes, earns no label: " + ", ".join(sorted(row["id"] for row in rows if provider_claimed(row))) if any(provider_claimed(row) for row in rows) else "no row has a provider-claimed leaf"),
    ]
    return {
        "methodologyVersion": METHODOLOGY_VERSION,
        "basketVersion": BASKET_VERSION,
        "beta": BETA,
        "anchorVersion": frozen["anchorVersion"],
        "barPolicy": frozen["barPolicy"],
        # I73 L1: the frozen anchor policy with the current wording of its Plan panel rule (the rule itself is unchanged).
        # E380: likewise the gate rule's current wording (a15 is unreleased; its refreeze regenerates the text).
        "anchorPolicy": {**frozen["anchorPolicy"], "planRule": ANCHOR_POLICY["planRule"], "gateRule": ANCHOR_POLICY["gateRule"]},
        "costBoundary": {
            "label": COST_LABEL,
            "source": COST_BOUNDARY_SOURCE,
            "chargeClasses": list(CHARGE_CLASSES),
            "components": {component: cost_boundary(component) for component in assembled["admitted"]},
        },
        "mainWorkload": main,
        "admission": {key: value for key, value in assembled["admission"].items() if key != "matrices"},
        "deferredComponents": assembled.get("deferred", []),
        "frozenBelowThreshold": assembled.get("frozenBelowThreshold", []),
        "admissionMatrices": assembled["admission"]["matrices"],
        "workloads": {
            workload: {"components": entry["components"], "role": entry["role"], "anchors": entry["anchors"], "anchorStatus": entry["anchorStatus"]}
            for workload, entry in frozen["workloads"].items()
        },
        "exchangeRate": exchange,
        # E176: rows by token metering basis; AA does not publish the basis per configuration today.
        "meteringMix": {basis_name: (len(rows) if basis_name == METERING_BASES[-1] else 0) for basis_name in METERING_BASES},
        "sourceIntervals": SOURCE_INTERVALS,
        "sourceDates": SOURCE_DATES,
        "sourceClocks": assembled.get("sourceClocks", []),
        "aaStateReconciliation": assembled.get("aaStateReconciliation"),
        "planAllowanceCells": assembled.get("planAllowanceCells", []),
        "planResearchCoverage": assembled.get("planResearchCoverage"),
        "planResearchClocks": assembled.get("planResearchClocks"),
        "bugHuntScale": assembled.get("bugHuntScale"),
        "costInfluence": influence,
        "planRouteBrackets": brackets,
        "announcedChangeSensitivity": announced_change_sensitivity(plan_rows, per_plan, frozen, assembled.get("changeRecords", [])),
        "gates": {"clip": gates, "hold": hold, "listedBeyondAnchors": listed_beyond_anchors(assembled.get("listed", []), frozen),
                  "population": "ranked rows only; listed rows beyond the anchors are disclosed and never hold a release (O58)"},
        "identificationYield": yield_,
        "rows": [{**_row_json(row, per_row[row["id"]], ranks, route_alternatives(row, _anchors_for(frozen, row["cost"]["workload"], "plan"))),
                  "planRowId": representative.get(row["id"]),
                  # O219: the configuration's other plans, disclosed and never ranked.
                  "planAlternatives": row["routeSelection"].get("alternatives", [])} for row in rows],
        "planRowRule": PLAN_ROW_RULE,
        "planRows": [_plan_row_json(row, per_plan[row["id"]]["plan"], plan_ranks.get(row["id"])) for row in plan_rows],
        "intervals": {basis: withhold_bars(interval_outputs(source, frozen, basis), label_gate(rows, main))
                      for basis, source in (("api", assembled), ("plan", plan_assembled))},
        "labelGate": label_gate(rows, main),
        "incompleteEvidence": assembled.get("incomplete", []),
        "rankingCoverage": coverage,
        "listedIndicative": listed_indicative(assembled, frozen),
        "displayedCheapest": {basis: displayed_cheapest(assembled if basis == "api" else plan_assembled, frozen, basis, quality_margin(assembled)) for basis in BASES},
        "barCurrency": bar_currency(assembled, frozen, quality_margin(assembled)),
        "observedRangeBars": observed_range_bars(assembled, frozen),
        "requiredMissingScores": required_missing_scores(assembled, frozen),
        "subsetIntervals": subset_interval_outputs(assembled, frozen, label_gate(rows, main)),
        "measuredOnlyPlanView": measured,
        "diagnostics": {
            "rankSeparability": rank_separability(assembled, per_row, exchange, plan_assembled, per_plan),
            "costedBarLadder": costed_bar_ladder(assembled, per_row),
            "terminalBenchSameHarness": _tb_same_harness(rows, assembled["tb4Rows"]),
            "workloadCrossCheck": workload_cross_check(rows, main, frozen["workloads"][main]["components"]),
            # E260: the AA-against-Cognition comparison ranges over every cohort configuration (ranked or listed in this
            # ranking), so both rankings estimate one offset from one panel.
            "frontierCodeCrossSource": frontiercode_cross_source(cohort_rows, assembled["cognition"]),
            "gapFillSensitivity": gap_fill_sensitivity(rows, per_row),
            "bugHuntHarnessSensitivity": bug_hunt_harness_sensitivity(rows, per_row, frozen.get("barReferences")),
            "bugHuntScaleStress": bug_hunt_scale_stress(rows, per_row),
            "fallbackRepricing": fallback_repricing(rows, per_row, frozen["workloads"][main]["anchors"]["api"], assembled.get("fallbackPrices") or {}),
            "harnessCostStress": harness_cost_stress(assembled, frozen),
            "gapFillBars": gap_fill_bars(assembled, frozen, frontiercode_cross_source(cohort_rows, assembled["cognition"])["meanOffset"]),
            "anchorStability": _anchor_stability(rows, frozen, main, per_row),
            "omniscienceAbstentionSensitivity": _abstention_sensitivity(rows, per_row),
            "qualitySourceShares": q.source_shares(),
            "qualityAgreement": agreement,
            "qualitySubstitutionAgreement": _substitution_agreement(rows, per_row),
            "disjointEvidenceAgreement": _disjoint_agreement(rows),
            "nonDiscriminatingLeaves": diagnostics.non_discriminating(_z_by_leaf(rows)),
            "groupDrift": _group_drift(rows),
            "qualityDispersion": _panel_dispersion(rows),
            "deletionSensitivity": _deletion_sensitivity(rows, per_row),
            "commonLeaf": common_leaf_diagnostic(rows, per_row, frozen, exchange["api"]["qualityPointsPerCostDoubling"]),
            "costRemoval": cost_removal(assembled, frozen, per_row),
            "costComponentFamily": cost_component_family(assembled, frozen, per_row),
            "frontierAnchors": frontier_anchor_diagnostic(assembled, frozen, per_row),
            "familyPrimary": family_primary_diagnostic(assembled, frozen, per_row),
            "subsetBridges": subset_bridges(assembled, frozen, per_row, readiness["expenditure"]),
            "basketReadiness": readiness,
            "anchorEligibility": anchor_eligibility(assembled, assembled["admitted"]),
            "sweCompanion": cost_diagnostics.swe_companion(rows, main),
            "matchedCost": cost_diagnostics.matched_cost(rows, main),
        },
        "manifest": manifest,
    }


MEASURED_VIEW_SPEC = {
    "admission": "measurement candidates of grade controlled (exact effort, or the same model at another effort, O90) or concordant reports (no owner assumption of any kind, no diagnostics)",
    "selection": "the official selector (E111, E88, E85, then the most favorable plan, O219) rerun among the admitted candidates",
    "anchors": "the official Plan anchor object of the row's workload",
    "panel": "rows with an admitted measured candidate; others listed as 'no measured route' (O224: no API-cost row)",
}


def _measured_only_view(rows: list[dict], frozen: dict, per_row: dict, plan_rows: list[dict] = ()) -> dict:
    """E113: the measured-only Plan view D_measured, compared with the official Plan ranks on the common panel."""

    entries, values = {}, {}
    for row in rows:
        selection = plan_routes.measured_only_selection(row["routeCandidates"])
        selected = selection["selected"]
        if selected is None or row["cost"]["costUsd"] is None:
            entries[row["id"]] = {"status": "no measured route"}
            continue
        cost = row["cost"]["costUsd"] / plan_routes.comparison_multiple(selected["route"])
        anchors = _anchors_for(frozen, row["cost"]["workload"], "plan")
        score_value = anchor_math.cost_score(cost, anchors) if anchors else None
        value = anchor_math.value_score(score_value, row["summary"].displayed, BETA)
        status = "measured, target-workload identified" if selected["identification"] in plan_routes.IDENTIFIED else "measured, target-workload unmatched"
        # I74 L2: a row measured on the same model at another effort (an O88 route, O90) says so.
        entries[row["id"]] = {"status": status, "routeId": selected["route"]["id"], "crossEffort": bool(selected["route"].get("sameModelAcrossEfforts")),
                              "faultWindow": selected.get("faultWindow"),
                              "costUsd": cost, "costScore": score_value, "value": value}
        values[row["id"]] = value
    ranks = competition_ranks(values)
    for row_id, rank in ranks.items():
        entries[row_id]["rank"] = rank
    official = {row_id: entry["plan"]["value"] for row_id, entry in per_row.items() if entry["plan"]["value"] is not None}
    specification = dict(MEASURED_VIEW_SPEC)
    specification["id"] = hashlib.sha256(json.dumps(specification, sort_keys=True).encode()).hexdigest()[:16]
    return {
        "specification": specification,
        "rows": entries,
        "rankChangeVsOfficial": diagnostics.paired_rank_change(official, values),
        "calibration": _measured_calibration(rows, frozen, entries, plan_rows),
    }


MEASURED_CALIBRATION_RULE = (
    "each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, "
    "c_H = dearest x 2 (diagnostic only; the official anchors are unchanged)"
)


def _plan_evidence(row: dict | None) -> str:
    """How a row's displayed Plan cost is supported: measured route or an owner assumption (by kind); a configuration
    without an eligible route is not ranked on the Plan basis (O224)."""

    if row is None:
        return "not in the current table"
    if row["plan"].get("notRanked"):
        return "not ranked (no eligible Plan route)"
    if row["plan"]["grade"] == "assumption":
        return plan_routes.OWNER_ASSUMPTIONS[row["plan"].get("assumptionKind") or "transfer"][0]
    # I75 L3: an O88 route is a controlled measurement of the same model at another effort, named as such.
    if plan_routes.CROSS_EFFORT_FLAG in row["plan"].get("flags", []):
        return "same-model measurement from another effort"
    return {"controlled": "controlled measurement", "reports": "concordant reports"}[row["plan"]["grade"]]


def _reversals(baseline: dict, branch: dict) -> list[list[str]]:
    """Pairs ordered one way by ``baseline`` and the other way by ``branch`` (ties are not reversals)."""

    panel = sorted(row for row in set(baseline) & set(branch) if baseline[row] is not None and branch[row] is not None)
    return [
        [a, b]
        for index, a in enumerate(panel)
        for b in panel[index + 1:]
        if (baseline[a] - baseline[b]) * (branch[a] - branch[b]) < 0
    ]


def _measured_calibration(rows: list[dict], frozen: dict, entries: dict, plan_rows: list[dict] = ()) -> dict:
    """E164: the measured-only rows rescored on anchors built from measured evidence alone.

    The official Plan anchors include owner assumptions of every kind (E160, O157), so an
    assumption can move measured-only ranks through the exchange rate even though no assumed route
    is in the view. Holding rows, routes, costs and quality fixed, this reports what calibration alone does.
    """

    by_id = {row["id"]: row for row in rows}
    # O48: the official Plan anchors are set over plan rows, so their provenance is read from those rows.
    anchor_rows = {**by_id, **{row["id"]: row for row in plan_rows}}
    measured = {row_id: entry for row_id, entry in entries.items() if "costUsd" in entry}
    workloads, official, calibrated = {}, {}, {}
    for workload, frozen_entry in frozen["workloads"].items():
        members = [row_id for row_id in measured if by_id[row_id]["cost"]["workload"] == workload]
        anchors_official = frozen_entry["anchors"]["plan"]
        provenance = None
        if anchors_official:
            references = anchors_official["referenceCosts"]
            low, high = min(references, key=references.get), max(references, key=references.get)
            provenance = {"low": {"row": low, "evidence": _plan_evidence(anchor_rows.get(low))}, "high": {"row": high, "evidence": _plan_evidence(anchor_rows.get(high))}}
        # E170/O29: a row whose AA cost is not on the price in force at V is never a measured reference.
        references = {
            row_id: measured[row_id]["costUsd"] for row_id in members
            if not by_id[row_id]["cost"]["partialComponents"] and by_id[row_id]["valuationGate"]["outcome"] in GATE_SCORED
        }
        entry = {"rows": sorted(members), "references": sorted(references), "officialAnchorProvenance": provenance}
        if len(references) < MIN_ANCHOR_REFERENCES:
            workloads[workload] = {**entry, "status": "measured-evidence calibration unavailable (fewer than two measured references)"}
            continue
        anchors = anchor_math.anchor_object(references, basis="plan", workload=workload)
        workloads[workload] = {
            **entry,
            "status": "evaluated",
            "anchors": anchors,
            "exchangeRate": anchor_math.exchange_rate(anchors, BETA),
            "officialExchangeRate": anchor_math.exchange_rate(anchors_official, BETA) if anchors_official else None,
        }
        for row_id in members:
            official[row_id] = measured[row_id]["value"]
            calibrated[row_id] = anchor_math.value_score(anchor_math.cost_score(measured[row_id]["costUsd"], anchors), by_id[row_id]["summary"].displayed, BETA)
    return {
        "rule": MEASURED_CALIBRATION_RULE,
        "status": "evaluated" if calibrated else "measured-evidence calibration unavailable",
        "workloads": workloads,
        "values": calibrated,
        "rankChange": diagnostics.paired_rank_change(official, calibrated),
        "reversals": _reversals(official, calibrated),
        "maxAbsValueChange": max(
            (abs(calibrated[row_id] - official[row_id]) for row_id in calibrated if calibrated[row_id] is not None and official[row_id] is not None), default=None
        ),
    }


def _complete_panel(rows: list[dict]) -> tuple[list[str], dict, dict]:
    """The declared common complete panel (rows with every leaf observed), its z values and nominal weights."""

    complete = [row for row in rows if len(row["evidence"]["observations"]) == len(q.LEAVES)]
    z = {leaf.key: [row["evidence"]["observations"][leaf.key].z for row in complete] for leaf in q.LEAVES}
    return sorted(row["id"] for row in complete), z, {leaf.key: leaf.weight for leaf in q.LEAVES}


def _group_drift(rows: list[dict]) -> dict:
    """E114 on the common complete panel."""

    panel, z, weights = _complete_panel(rows)
    return {**diagnostics.group_drift(z, weights, {leaf.key: leaf.group for leaf in q.LEAVES}), "panel": panel}


def _panel_dispersion(rows: list[dict]) -> dict:
    """E153/E81: the normalised weighted spread and the signed covariance allocation on the common complete panel."""

    panel, z, weights = _complete_panel(rows)
    return {"panel": panel, "weightedSpread": diagnostics.dispersion_shares(z, weights), "covarianceAllocation": diagnostics.covariance_allocation(z, weights)}


def _tb_same_harness(rows: list[dict], tb4_rows: list[dict]) -> dict:
    """E125 (as amended by O37): the leaf is AA's own run on one harness; rows whose leaf came from another agent are
    harness-mixed, and the leaf's agreement with tbench.ai's vendor-agent results is published on their common panel."""

    primary, restricted, mixed = {}, {}, []
    for row in rows:
        source = row["evidence"]["provenance"].get("terminalBench")
        if source is not None and "terminalBench" in row["evidence"]["observations"]:
            primary[row["id"]] = row["evidence"]["observations"]["terminalBench"].z
            if source.get("agent") != DEFAULT_TB_HARNESS:
                mixed.append(row["id"])
        selected = exact_match.select_tb4_row(row["id"], row.get("effort"), tb4_rows)
        if selected is not None:
            restricted[row["id"]] = selected["resolutionRatePct"]
    return {
        "defaultHarness": DEFAULT_TB_HARNESS,
        "restricted": restricted,
        "harnessMixed": sorted(mixed),
        "agreement": diagnostics.agreement(primary, restricted, label="Terminal-Bench cross-source agreement (AA's run against tbench.ai)"),
    }


def _anchor_stability(rows: list[dict], frozen: dict, main: str, per_row: dict) -> dict:
    """E126: the exchange-rate series across anchor versions and the trimmed-anchor rank-shift diagnostic (API basis)."""

    anchors = frozen["workloads"][main]["anchors"]["api"]
    trimmed = anchor_math.trimmed_anchor_object(anchors["referenceCosts"], basis="api", workload=main)
    primary, shifted = {}, {}
    for row in rows:
        if row["cost"]["workload"] == main and per_row[row["id"]]["api"]["value"] is not None:
            primary[row["id"]] = per_row[row["id"]]["api"]["value"]
            shifted[row["id"]] = anchor_math.value_score(anchor_math.cost_score(row["cost"]["costUsd"], trimmed), row["summary"].displayed, BETA)
    return {
        "exchangeRateSeries": [{"anchorVersion": frozen["anchorVersion"], **anchor_math.exchange_rate(anchors, BETA)}],
        "trimmedAnchors": trimmed,
        "trimmedRankShifts": diagnostics.paired_rank_change(primary, shifted),
    }


def _abstention_sensitivity(rows: list[dict], per_row: dict) -> dict:
    """E128: API ranks with the Omniscience leaf at z_pen = max(0, I) (total abstention scores 0); O28 is unchanged."""

    primary, penalised = {}, {}
    for row in rows:
        value = per_row[row["id"]]["api"]["value"]
        if value is None:
            continue
        # O36: every scored row has the Omniscience leaf.
        observations = {**row["evidence"]["observations"], "omniscience": q.Observation(row["evidence"]["provenance"]["omniscience"]["abstentionPenalisedZ"])}
        primary[row["id"]] = value
        penalised[row["id"]] = anchor_math.value_score(per_row[row["id"]]["api"]["costScore"], q.summarize(observations).displayed, BETA)
    return {"rule": "z_pen = max(0, I)", "rankChanges": diagnostics.paired_rank_change(primary, penalised)}


def _z_by_leaf(rows: list[dict]) -> dict:
    return {leaf.key: [row["evidence"]["observations"][leaf.key].z for row in rows if leaf.key in row["evidence"]["observations"]] for leaf in q.LEAVES}


def _independent_quality(rows: list[dict]) -> dict:
    """Q_ind = the mean z of the independently executed leaves (Bug Hunt alone since O37 moved Terminal-Bench to AA's
    run) on the matched panel: rows with every such leaf."""

    independent = {}
    for row in rows:
        values = row["evidence"]["observations"]
        if all(leaf.key in values for leaf in independent_leaves()):
            independent[row["id"]] = sum(values[leaf.key].z for leaf in independent_leaves()) / len(independent_leaves())
    return independent


def _quality_agreement(rows: list[dict]) -> dict:
    """E62 (a): Kendall tau-b between observed quality and the independent-only quality on the matched panel."""

    independent = _independent_quality(rows)
    observed = {row["id"]: row["summary"].displayed for row in rows if row["id"] in independent}
    return diagnostics.agreement(observed, independent, label="quality agreement (matched-panel sensitivity)", identity_of=_identities(rows))


def _identities(rows: list[dict]) -> dict:
    """E329: each row's model identity (its AA family), the resampling unit of the identity bootstrap."""

    return {row["id"]: row.get("family") or row.get("name") or row["id"] for row in rows}


def _substitution_agreement(rows: list[dict], per_row: dict) -> dict:
    """E62 (b): tau-b between displayed value and value with Q_ind in place of quality (cost, anchors, basis, route fixed)."""

    independent = _independent_quality(rows)
    result = {}
    for basis in BASES:
        displayed = {row_id: per_row[row_id][basis]["value"] for row_id in independent}
        substituted = {row_id: anchor_math.value_score(per_row[row_id][basis]["costScore"], independent[row_id], BETA) for row_id in independent}
        result[basis] = diagnostics.agreement(displayed, substituted, label=f"quality-substitution value agreement, {basis} basis (matched-panel sensitivity)",
                                              identity_of=_identities(rows))
    return result


def aa_leaves() -> tuple:
    return tuple(leaf for leaf in q.LEAVES if leaf.source == "aa")


def independent_leaves() -> tuple:
    return tuple(leaf for leaf in q.LEAVES if leaf.source == "independent")


def _disjoint_agreement(rows: list[dict]) -> dict:
    """E71 (c): tau-b between AA-executed-only quality and independently-executed-only quality on the matched panel."""

    independent = _independent_quality(rows)
    aa_only = {}
    for row in rows:
        values = row["evidence"]["observations"]
        observed = [leaf for leaf in aa_leaves() if leaf.key in values]
        if row["id"] in independent and observed:
            aa_only[row["id"]] = sum(leaf.weight * values[leaf.key].z for leaf in observed) / sum(leaf.weight for leaf in observed)
    result = diagnostics.agreement(aa_only, independent, label="disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking)",
                                   identity_of=_identities(rows))
    result["retainedLeaves"] = {"aaExecuted": {leaf.key: leaf.weight for leaf in aa_leaves()}, "independent": {leaf.key: 100.0 / len(independent_leaves()) for leaf in independent_leaves()}}
    return result


# E15: the workday-feasible multiple re-solves the route's capacity program with consumption only in a pre-registered
# 40-hour week. No route records an evidenced quota schema, so there is no program to re-solve; a route that records one
# fails the build until the capacity program (E70, E117) exists, rather than being skipped silently.
WORKDAY_RULE = "capacity program re-solved with consumption allowed only in a 40-hour week (8 h x 5 days, versioned calendar, E117); diagnostic, never scored"


def workday_status(selected: dict | None) -> dict:
    """E15: the workday-feasible Plan multiple's status for the selected route."""

    if selected is None:
        return {"status": "not applicable: no Plan route selected", "rule": WORKDAY_RULE}
    route = selected["route"]
    if route.get("quotaSchema"):
        raise ValueError(f"{route['id']}: a recorded quota schema needs the E70 capacity program and the E15 workday solve")
    return {"status": "not evaluated: no evidenced quota schema for this route", "rule": WORKDAY_RULE}


# E166: what the selected measurement's API-priced amount measures, so a displayed amount never reads as capacity it
# does not establish. A configuration without an eligible route has no Plan row and no Plan amount (O224).
AMOUNT_KINDS = {
    "transfer": "assumed API-equivalent consumption (owner-named transfer)",
    "identified": "identified target-workload capacity",
    "capacity": "measured-workload capacity",
    "observed": "observed eligible consumption (capacity not established)",
    "ceiling": "provider quota ceiling: the full quota at API rates (O46; full use assumed)",
    "dollarLimit": "published dollar limit: the full monthly limit at the seller's listed token prices (O198; full use assumed)",
    "sameModel": "API-equivalent consumption measured on the same model at another effort (O88, O90)",
}
AMOUNT_TARGETS = {"ceiling": "full-quota consumption", "dollarLimit": "full-limit consumption", "sameModel": "measured-workload consumption (another effort)", "transfer": "assumed consumption", "identified": "target-workload capacity", "capacity": "measured-workload capacity", "observed": "measured-workload consumption"}
NO_TARGET_LINEAGE = "not derivable: the target solution's cash lineage is not established"


def _amount_derivation(kind: str, route: dict, multiple: float, gross: float) -> tuple[float | None, str]:
    """E168: an amount and how it was derived; M x F reproduces an amount only within one object."""

    if kind == "ceiling":
        return (multiple * gross if math.isfinite(gross) else None), "quota ceiling: the tier's credits at the provider's API rate"
    if kind == "dollarLimit":
        return (multiple * gross if math.isfinite(gross) else None), "published dollar limit: the model's monthly limit at the seller's listed token prices"
    if kind == "sameModel":
        return (multiple * gross if math.isfinite(gross) else None), "same-model measurement: the multiple measured at another effort times this route's cash (O88, O90)"
    if kind == "transfer":
        return (multiple * gross if math.isfinite(gross) else None), "authorised assumption: the donor's multiple times this route's cash"
    if kind == "identified":
        if route.get("targetCapacityUsd") is not None:
            return float(route["targetCapacityUsd"]), "capacity solver projection (U_W*)"
        if route.get("paymentRule") == "fixed" and math.isfinite(gross):
            return multiple * gross, "valid multiplication: fixed cash, U_W* = M_W x F_0"
        return None, NO_TARGET_LINEAGE
    if route.get("apiEquivalentUsd") is not None:
        kind_of_numerator = str(route.get("numeratorKind", "kind not recorded")).replace("_", " ")
        return float(route["apiEquivalentUsd"]), f"measurement record: its recorded numerator U_obs = M_obs x F_obs ({kind_of_numerator})"
    return (multiple * gross if math.isfinite(gross) else None), "measurement identity: U_obs = M_obs x F_obs"


def plan_amount(selected: dict | None, workload: str | None = None) -> dict | None:
    """E166/E168: the selected measurement's amount with its kind, cash, statuses and lineage."""

    if selected is None:
        return None
    route = selected["route"]
    if route.get("evidenceClass") == plan_routes.QUOTA_CEILING_CLASS:
        kind = "ceiling"
    elif route.get("evidenceClass") == plan_routes.DOLLAR_LIMIT_CLASS:
        kind = "dollarLimit"
    elif route.get("sameModelAcrossEfforts"):
        kind = "sameModel"
    elif selected["grade"] == "assumption":
        kind = "transfer"
    elif selected["identification"] in plan_routes.IDENTIFIED:
        kind = "identified"
    elif selected.get("measurementCapacityStatus") == "capacity established on the measurement workload":
        kind = "capacity"
    else:
        kind = "observed"
    gross = plan_routes.gross_cash(route)
    period = route.get("feePeriod", "month")
    amount, derivation = _amount_derivation(kind, route, plan_routes.comparison_multiple(route), gross)
    return {
        "amountKind": AMOUNT_KINDS[kind],
        "amountTarget": AMOUNT_TARGETS[kind],
        "amountUsd": amount,
        "derivation": derivation,
        "feePeriod": period,
        "subscriptionCashUsd": route.get("planPriceUsd"),
        "additionalCashUsd": float(route.get("additionalCashUsd") or 0.0),
        "grossCashUsd": gross if math.isfinite(gross) else None,
        "workload": f"scored workload {workload}" if kind == "identified" else route.get("measurementWorkload", "the route's measurement workload"),
        "measurementObjectId": selected.get("measurementObjectId", route["id"]),
        "capacitySolutionId": route.get("capacitySolutionId") if kind == "identified" else None,
        "cashObjectId": f"{route['id']}:{period} cash",
        "purchasePolicyId": route.get("purchasePolicy", "subscription fee for the fee period, no additional cash declared"),
        "capacityStatus": selected.get("measurementCapacityStatus"),
        "valuationStatus": selected.get("valuation"),
        "donorRouteId": selected.get("donorRouteId"),
        "interpretationLabel": f"{AMOUNT_KINDS[kind]}, API-priced USD per {period}",
    }


AGENT_EXECUTION = ("the Coding Agent Index runs the model in this vendor agent, while the FrontierCode and Terminal-Bench leaves come from"
                   " AA's own model runs, so the agent's token use is charged to the configuration but not measured on the quality side (O123)")


def coding_agent_execution(components: dict) -> dict | None:
    """O123: the agent behind a row's Coding Agent Index cost, with the execution-match flag."""

    component = components.get(basket.CODING_AGENT_INDEX)
    if component is None:
        return None
    return {"agent": component["detail"].get("agent"), "configuration": component["configuration"], "sameExecutionAsQuality": False, "reason": AGENT_EXECUTION}


def agent_effects(configurations: list[dict]) -> dict:
    """O123: per-agent cost effects h_a from log C(m, a) = alpha_m + h_a, fitted over AA's Coding Agent Index rows of the models
    it lists under two or more agents (centred within each connected group of agents); other agents are unidentified."""

    costs = [(item["model"], item["agent"], math.log(item["meanCostPerTaskUsd"])) for item in configurations if item.get("meanCostPerTaskUsd") and item.get("model") and item.get("agent")]
    agents_of: dict[str, set] = {}
    for model, agent, _ in costs:
        agents_of.setdefault(model, set()).add(agent)
    shared = {model for model, agents in agents_of.items() if len(agents) > 1}
    if not shared:
        return {}
    data = [item for item in costs if item[0] in shared]
    effects = {agent: 0.0 for _, agent, _ in data}
    for _ in range(500):  # backfitting converges for this two-way layout
        alpha = {model: statistics.fmean(cost - effects[agent] for m, agent, cost in data if m == model) for model in shared}
        effects = {agent: statistics.fmean(cost - alpha[model] for model, a, cost in data if a == agent) for agent in effects}
    groups, seen = [], set()
    for agent in sorted(effects):
        if agent in seen:
            continue
        group, frontier = set(), [agent]
        while frontier:
            current = frontier.pop()
            if current not in group:
                group.add(current)
                frontier.extend(a for model in shared if current in agents_of[model] for a in agents_of[model])
        seen |= group
        groups.append(group)
    # A group is a set, whose order changes with the process's hash seed; sorted, the published order is the same on every run.
    return {agent: effects[agent] - statistics.fmean(effects[item] for item in group) for group in groups for agent in sorted(group)}


HARNESS_UNEVALUABLE = "no model is listed under two or more agents in AA's Coding Agent Index capture, so no agent effect is identified (O123)"


def harness_cost_stress(assembled: dict, frozen: dict) -> dict:
    """O123: a named S2 stress: each row's Coding Agent Index cost with its agent's effect removed (C x exp(-h_a)), and the API
    ranks that follow; it never changes a score."""

    effects = agent_effects(((assembled.get("codingAgents") or {}).get("configurations")) or [])
    if not effects:
        return {"id": "harness cost (O123)", "stratum": "S2", "status": "unevaluable", "reason": HARNESS_UNEVALUABLE}
    anchors = frozen["workloads"][assembled["mainWorkload"]]["anchors"]["api"]
    values, adjusted = {}, {}
    for row in assembled["rows"]:
        cost = row["cost"]
        if cost["workload"] != assembled["mainWorkload"] or cost["costUsd"] is None or row["summary"].displayed is None:
            continue
        agent = (coding_agent_execution(row["components"]) or {}).get("agent")
        shift = 0.0
        if basket.CODING_AGENT_INDEX in cost["components"] and agent in effects:
            component = row["components"][basket.CODING_AGENT_INDEX]["costUsd"]
            shift = component * (math.exp(-effects[agent]) - 1.0)
        adjusted[row["id"]] = cost["costUsd"] + shift
        values[row["id"]] = anchor_math.value_score(anchor_math.cost_score(adjusted[row["id"]], anchors), row["summary"].displayed, BETA)
    ranks = competition_ranks(values)
    return {"id": "harness cost (O123)", "stratum": "S2", "status": "evaluated", "agentEffects": effects,
            "rows": {row_id: {"adjustedCostUsd": adjusted[row_id], "value": values[row_id], "rank": ranks.get(row_id)} for row_id in sorted(values)}}


def _row_json(row: dict, scores: dict, ranks: dict, alternatives: list[dict]) -> dict:
    selection = row["routeSelection"]
    selected = selection["selected"]
    caveat = aa_cost_caveat(row)
    return {
        "id": row["id"],
        "name": row["name"],
        "effort": row.get("effort"),
        "aaSlug": row["aaSlug"],
        "configurationMapped": row["configurationMapped"],
        "agentSafety": row.get("agentSafety"),
        # O123: the Coding Agent Index's agent, part of the costed configuration, and whether its run is the quality leaves' run.
        "codingAgent": coding_agent_execution(row["components"]),
        # E141: AA's own note on what its cost omits (e.g. a long-context surcharge), shown as a cost caveat.
        "aaCostCaveat": caveat,
        # O94, I80 L5: the most the omitted term multiplies the cost by, and the cost range the row competes over.
        "aaCostCaveatFactor": caveat_factor(row) if caveat else None,
        "aaUncountedNotes": row.get("aaUncountedNotes", []),
        "aaCostCaveatRangeUsd": [row["cost"]["costUsd"], row["cost"]["costUsd"] * caveat_factor(row)] if caveat and caveat_factor(row) and row["cost"]["costUsd"] is not None else None,
        "valuation": valuation_contract(caveat),
        # E170: the valuation-basis gate's outcome for this row's AA cost (O29 governs a price not in force at V).
        "valuationGate": row["valuationGate"],
        "tariffStatus": row["valuationGate"]["outcome"],
        # Outputs item 4: AA's Index figures for the exact configuration (diagnostics only, never scored).
        "indexDiagnostics": cost_diagnostics.index_diagnostics(row["page"]),
        "demandRegistry": demand_registry(row["page"], row["cost"]["components"]),
        "quality": {
            **_summary_json(row["summary"]),
            "status": "scored" if row["summary"].displayed is not None else "quality not scoreable — no observed leaves",
            "leaves": {key: {**_observation_json(value), **row["evidence"]["provenance"][key]} for key, value in row["evidence"]["observations"].items()},
            "clipAudit": row["evidence"]["clipAudit"],
        },
        "cost": {
            **row["cost"],
            "componentsDetail": row["components"],
            "indexReconciliation": row["indexReconciliation"],
        },
        "plan": {
            **row["plan"],
            "selectionReason": selection["reason"],
            "dominatedRoutes": selection["dominated"],
            # Strict JSON: an unknown fee (infinite gross cash) is written as null.
            "comparisonTuples": {key: [item if math.isfinite(item) else None for item in value] for key, value in selection["tuples"].items()},
            "selectedIdentification": selected["identification"] if selected else None,
            "amount": plan_amount(selected, row["cost"]["workload"]),
            "workday": workday_status(selected),
            "routeAlternatives": alternatives,
            "admission": [
                {
                    "routeId": item["route"]["id"], "case": item["case"], "officialDisplayEligible": item["officialDisplayEligible"],
                    "planIntervalEligible": item["planIntervalEligible"],
                    # E144/E151: the evidence clock behind the classification.
                    "expiry": item.get("expiry"), "evidenceDate": item.get("evidenceDate"), "donorRouteId": item.get("donorRouteId"),
                    # I77 M1: the acknowledged fault window a measurement (or its donor) falls in (O91, O92).
                    "faultWindow": item.get("faultWindow"),
                    "contributingReportIds": item["route"].get("reportIds"), "excludedReportIds": item["route"].get("excludedReportIds"),
                }
                for item in row["admissionTable"]
            ],
        },
        "api": {**scores["api"], "rank": ranks["api"].get(row["id"]), **_within(ranks.get("apiWithin"), row["id"])},
        "planScore": {**scores["plan"], "rank": ranks["plan"].get(row["id"]), **_within(ranks.get("planWithin"), row["id"])},
    }


def _within(within: dict | None, row_id: str) -> dict:
    """O184: a subset-workload row's within-workload rank and its note (nothing for a main-workload row)."""

    return {"rankWithinWorkload": within[row_id], "rankNote": SUBSET_RANK_NOTE} if within and row_id in within else {}


def _plan_row_json(row: dict, scores: dict, rank: int | None) -> dict:
    """O48: one Plan-basis row: a configuration on one plan."""

    selected = row["routeSelection"]["selected"]
    return {
        "id": row["id"], "configurationId": row["configurationId"], "name": row["name"], "plan": row["planName"],
        "representative": row["representative"], "routeId": selected["route"]["id"] if selected else None,
        "planLabel": selected["route"].get("planLabel") if selected else None, "grade": row["plan"].get("grade"),
        "assumptionKind": row["plan"].get("assumptionKind"), "multiple": row["plan"].get("multiple"), "flags": row["plan"].get("flags", []),
        "selectionReason": row["routeSelection"]["reason"], "quality": row["summary"].displayed, **scores, "rank": rank,
    }


# --------------------------------------------------------------------------
# 4. Scenario shares (released as a data file)
# --------------------------------------------------------------------------


# E155: uncertainty outside every v1 stream, printed beside the scenario outputs.
NOT_QUANTIFIED = (
    "benchmark repeatability beyond S1T's independent-task approximation (correlated tasks, harness and attempt effects): not quantified in v1 scenario shares",
)

# E147: the registered kernel-check object for v1 (multiples and price lists are fixed inputs, not drawn).
REGISTERED_DEPENDENCY = ("every row its own dependency component: no shared varying primitive in v1 streams; on the Plan basis the plan rows "
                         "of one configuration form one group sharing every draw (O48)")


def _binomial_variance(score: float, tasks: int) -> float:
    """I28: the Jeffreys-type plug-in proportion's binomial variance for one share scored 0-100."""

    p = (min(1.0, max(0.0, score / 100.0)) * tasks + 0.5) / (tasks + 1.0)
    return p * (1.0 - p) / tasks


# E354, E355 (reviewers 131, 134, 137): any non-negative dependence between LiveBench's seven categories raises its Overall SD
# by at most sqrt(7) (Cauchy-Schwarz); the separability statement, bands and margin are restated at that factor.
LIVEBENCH_DEPENDENCE_FACTOR = math.sqrt(7.0)


def sampling_sd(key: str, observation: q.Observation, source: dict, tasks_of: dict | None = None,
                bug_hunt_rho: float = 0.0, livebench_factor: float = 1.0) -> float:
    """O39: the plug-in standard error of one leaf's z score under the independent-task approximation (binomial
    leaves with the Jeffreys-type proportion, I28)."""

    z = observation.z
    if source.get("stderr") is not None:
        return source["stderr"]  # Vals' published standard error, in percentage points (the leaf's z unit)
    if key == "bugHunt" and source.get("planted") is None:
        # O163: a Bug Hunt count without a planted/unplanted split (another party's fill) is read as one Poisson count; O170
        # rescales its SD with the leaf.
        to_z = 100.0 / q.BUG_HUNT_SCALE["scale"]
        return math.sqrt(max(z / to_z, 0.5)) * to_z
    if key == "bugHunt":
        # O163: a count of bugs fixed. The planted part is binomial over the 105 planted bugs (Jeffreys plug-in) and the
        # unplanted part, with no answer key or ceiling, is read as a Poisson count; the two add in variance.
        p = (min(source["planted"], BUG_HUNT_PLANTED) + 0.5) / (BUG_HUNT_PLANTED + 1.0)
        planted, unplanted = BUG_HUNT_PLANTED * p * (1.0 - p), max(source.get("unplanted") or 0.0, 0.5)
        # E309 (reviewer 82): the two counts come from the same runs; the primary SD sets their correlation to 0, and the
        # separability statement is restated at correlations -1 and +1 as a specification stress.
        # O170: the count's SD is rescaled with the leaf (100 / the board's planted + unplanted maxima).
        return math.sqrt(max(0.0, planted + unplanted + 2.0 * bug_hunt_rho * math.sqrt(planted * unplanted))) * 100.0 / q.BUG_HUNT_SCALE["scale"]
    if key == "livebench2Overall":
        # O67: LiveBench's Overall is the release's weighted mean, so the category draws carry the same weights.
        categories, weights = source.get("categories"), source.get("weights") or {name: 1.0 for name in LIVEBENCH_CATEGORY_TASKS}
        if categories is None and source.get("recordType") != SITE_NOTE:
            raise ValueError(f"{key}: a LiveBench board row without category scores (E361 admits only a site note)")
        if categories is None:
            # E361 (O227): a note-sourced Overall has no category scores; its SD reads the Overall as every category's
            # score, under the release's weights.
            categories, weights = {name: observation.z for name in LIVEBENCH_CATEGORY_TASKS}, q.LIVEBENCH_CATEGORY_WEIGHTS
        variance = sum(weights[name] * weights[name] * _binomial_variance(categories[name], tasks) for name, tasks in LIVEBENCH_CATEGORY_TASKS.items())  # x*x not x**2 (libm pow determinism)
        return livebench_factor * 100.0 * math.sqrt(variance) / sum(weights[name] for name in LIVEBENCH_CATEGORY_TASKS)
    tasks = (tasks_of or SAMPLING_TASKS)[key]
    if key == "omniscience" and source.get("accuracy") is not None and source.get("hallucinationRate") is not None:
        correct = source["accuracy"]
        wrong = source["hallucinationRate"] * (1.0 - correct)
        index_sd = 100.0 * math.sqrt(max(0.0, correct + wrong - (correct - wrong) * (correct - wrong)) / tasks)  # x*x not x**2 (libm pow determinism)
        return index_sd / 2.0  # O28: z = (I + 100) / 2
    # I28: a Jeffreys-type plug-in, (k + 1/2) / (n + 1), keeps the SD positive at a 0% or 100% score.
    p = (min(1.0, max(0.0, z / 100.0)) * tasks + 0.5) / (tasks + 1.0)
    return 100.0 * math.sqrt(p * (1.0 - p) / tasks)


def binomial_leaf(key: str, source: dict) -> bool:
    """O142: a leaf whose S1T noise is the plug-in binomial over its published task count (not AA-Omniscience's three-outcome index, LiveBench's category mixture or a Vals published standard error)."""

    return key in SAMPLING_TASKS and key not in ("omniscience", "bugHunt") and source.get("stderr") is None


def sampling_kernel(key: str, observation: q.Observation, source: dict) -> scenarios.Kernel:
    """O39 as amended by O142: the task-sampling kernel of one leaf. A binomial leaf draws from its Jeffreys posterior,
    Beta(k + 1/2, n - k + 1/2) with k = n x z / 100, which stays inside 0-100 without clipping; every other leaf draws
    from a normal with its plug-in SD, clipped to the 0-100 score domain."""

    derivation = scenarios.PUBLISHED_PRECISION
    if binomial_leaf(key, source):
        tasks = SAMPLING_TASKS[key]
        successes = min(1.0, max(0.0, observation.z / 100.0)) * tasks
        return scenarios.Kernel("beta", (successes + 0.5, tasks - successes + 0.5, observation.z), scenarios.MEAN_PRESERVING, scenarios.TASK_SAMPLING, derivation)
    return scenarios.Kernel("normal", (observation.z, sampling_sd(key, observation, source), 0.0, observation.upper), None, scenarios.TASK_SAMPLING, derivation)


def quality_sd(row: dict, tasks_of: dict | None = None, bug_hunt_rho: float = 0.0,
               livebench_factor: float = 1.0) -> float:
    """O39: a row's analytic quality SD from its leaves' task-sampling SDs (cost is not drawn)."""

    observations, provenance = row["evidence"]["observations"], row["evidence"]["provenance"]
    # x*x, not x**2: float ** int calls C pow(), whose last ulp differs between macOS and glibc libm; multiplication is IEEE-exact everywhere.
    return math.sqrt(sum((lambda term: term * term)(q.LEAF_BY_KEY[key].weight / 100.0 * sampling_sd(key, value, provenance.get(key) or {}, tasks_of, bug_hunt_rho, livebench_factor))
                         for key, value in observations.items()))


def rank_separability(assembled: dict, per_row: dict, exchange: dict | None = None, plan_assembled: dict | None = None,
                      per_plan: dict | None = None) -> dict:
    """O39: how far apart two values must be to separate under the task-sampling approximation, and how many
    adjacent ranks are separable, per basis (a diagnostic beside the ranks; scores and labels unchanged)."""

    sd = {row["id"]: (1.0 - BETA) * quality_sd(row) for row in assembled["rows"]}
    # E263, O228; O236: AI Coding Daily's noise reads its eight graded projects as n = 8 trials of the points share (wide); the
    # narrow reading, n = 80 (one trial per point), is a named sensitivity in the ranking that has the leaf.
    narrow = {row["id"]: (1.0 - BETA) * quality_sd(row, tasks_of={**SAMPLING_TASKS, "aiCodingDaily": AICD_NARROW_TASKS}) for row in assembled["rows"]}
    # O48: the Plan basis is ranked over plan rows; a plan row carries its configuration's quality noise.
    plan_rows = (plan_assembled or assembled)["rows"]
    configuration_of = {row["id"]: row.get("configurationId", row["id"]) for row in plan_rows}
    configuration_of.update({row_id: row_id for row_id in sd})
    plan_scores = per_plan if per_plan is not None else per_row
    # I27: the Plan basis also carries owner-assumption error, which this noise does not include.
    assumed = sorted(row["id"] for row in plan_rows if transfer_dependent(row))
    result = {"assumptions": list(SAMPLING_ASSUMPTIONS), "bias": SEPARABILITY_BIAS, "bandRule": BAND_RULE, "valueSd": sd,
              "qualityMargin": quality_margin(assembled), "planAssumedRouteRows": assumed,
              # I71: rows per owner-assumption kind, so every published enumeration is generated.
              "planAssumedRouteKinds": {kind: sum(1 for row in plan_rows if transfer_dependent(row) and (row["plan"].get("assumptionKind") or "transfer") == kind)
                                        for kind in plan_routes.OWNER_ASSUMPTIONS}}
    for basis in BASES:
        ids, scores_of = (list(sd), per_row) if basis == "api" else ([row["id"] for row in plan_rows], plan_scores)
        ranked = sorted((scores_of[row_id][basis]["value"], row_id) for row_id in ids if scores_of[row_id][basis]["value"] is not None)
        ranked.reverse()

        # O48: two plan rows of one configuration share every quality draw, so only the plans' multiples order them; such
        # pairs are counted apart, and the threshold, its median and the separable count range over pairs of different
        # configurations (E258), so the median is not pulled to zero by a configuration's many plan rows.
        pairs = list(zip(ranked, ranked[1:]))
        # Reviewer 73 (O17, O117): a subset-workload row stays ranked, but its order against a row on another workload is not
        # identified, so such adjacent pairs are counted apart and never tested, and the row joins no noise band.
        workload_of = {row["id"]: row["cost"]["workload"] for row in assembled["rows"]}
        main = assembled.get("mainWorkload")
        off = {row_id for _, row_id in ranked if main is not None and workload_of.get(configuration_of[row_id], main) != main}
        across = [pair for pair in pairs if (pair[0][1] in off) != (pair[1][1] in off)]
        # Reviewer 158 (Gemini 4 Neon, E277): adjacent ranks are those of one workload's own order (O184), so a subset-workload
        # row sitting between two main-workload rows in the mixed display does not break their pair; pairs are formed within
        # each workload's value-ordered list, and the mixed-display neighbours across workloads are only counted.
        strata: dict = {}
        for entry in ranked:
            strata.setdefault(workload_of.get(configuration_of[entry[1]], main), []).append(entry)
        pairs = [pair for stratum in strata.values() for pair in zip(stratum, stratum[1:])]
        cross = [pair for pair in pairs if configuration_of[pair[0][1]] != configuration_of[pair[1][1]]]

        def adjacent(sds: dict, rho: float) -> tuple[int, float | None]:
            thresholds = [separation(sds[configuration_of[first]], sds[configuration_of[second]], rho) for (_, first), (_, second) in cross]
            separable = sum(high - low >= threshold and high > low for ((high, _), (low, _)), threshold in zip(cross, thresholds))
            return separable, statistics.median(thresholds) if thresholds else None

        separable, median = adjacent(sd, 0.0)
        result[basis] = {
            "adjacentPairs": len(cross), "separableAdjacentPairs": separable, "medianSeparation": median,
            "sameConfigurationAdjacentPairs": sum(1 for (_, first), (_, second) in pairs if configuration_of[first] == configuration_of[second]),
            "crossWorkloadAdjacentPairs": len(across),
            # I26: a shared task set correlates two rows' errors, which narrows the true threshold; the grid shows how far.
            "byCorrelation": {f"{rho:.1f}": adjacent(sd, rho)[0] for rho in SEPARABILITY_CORRELATIONS},
            **({"aicdNarrow": dict(zip(("separableAdjacentPairs", "medianSeparation"), adjacent(narrow, 0.0)))} if "aiCodingDaily" in q.LEAF_BY_KEY else {}),
            "bands": _bands_on_workload(ranked, off, sd, configuration_of),
        }
        # E309: the separability statement, noise bands and noise margin under a planted/unplanted correlation of -1, 0, +1.
        covariance = {}
        for rho in BUG_HUNT_RHOS:
            stressed = {row["id"]: (1.0 - BETA) * quality_sd(row, bug_hunt_rho=rho) for row in assembled["rows"]}
            count, middle = adjacent(stressed, 0.0)
            sds = [quality_sd(row, bug_hunt_rho=rho) for row in assembled["rows"]]
            covariance[f"{rho:+.0f}"] = {"separableAdjacentPairs": count, "medianSeparation": middle,
                                         "qualityMargin": 1.96 * math.sqrt(2.0) * statistics.median(sds) if sds else None,
                                         "bandsUnchanged": _bands_on_workload(ranked, off, stressed, configuration_of) == result[basis]["bands"]}
        result[basis]["bugHuntCovariance"] = covariance
        # E355: the same statement with LiveBench's category dependence at its sqrt(7) envelope (a specification stress).
        dependent = {row["id"]: (1.0 - BETA) * quality_sd(row, livebench_factor=LIVEBENCH_DEPENDENCE_FACTOR) for row in assembled["rows"]}
        count, middle = adjacent(dependent, 0.0)
        dependent_sds = [quality_sd(row, livebench_factor=LIVEBENCH_DEPENDENCE_FACTOR) for row in assembled["rows"]]
        result[basis]["liveBenchDependence"] = {
            "factor": LIVEBENCH_DEPENDENCE_FACTOR, "separableAdjacentPairs": count, "medianSeparation": middle,
            "qualityMargin": 1.96 * math.sqrt(2.0) * statistics.median(dependent_sds) if dependent_sds else None,
            "bandsUnchanged": _bands_on_workload(ranked, off, dependent, configuration_of) == result[basis]["bands"]}
        # E356 (reviewer 147): the three LiveBench and Bug Hunt stresses applied together (half task counts, which multiply the
        # LiveBench SD by sqrt(2), category dependence at sqrt(7), and a planted/unplanted correlation of +1), the widest SDs
        # the specification stresses allow; a result that holds here holds under each stress alone.
        joint_factor = LIVEBENCH_DEPENDENCE_FACTOR * math.sqrt(2.0)
        joint = {row["id"]: (1.0 - BETA) * quality_sd(row, bug_hunt_rho=1.0, livebench_factor=joint_factor) for row in assembled["rows"]}
        count, middle = adjacent(joint, 0.0)
        joint_sds = [quality_sd(row, bug_hunt_rho=1.0, livebench_factor=joint_factor) for row in assembled["rows"]]
        result[basis]["jointAdverseStress"] = {
            "liveBenchFactor": joint_factor, "bugHuntRho": 1.0, "separableAdjacentPairs": count, "medianSeparation": middle,
            "qualityMargin": 1.96 * math.sqrt(2.0) * statistics.median(joint_sds) if joint_sds else None,
            "bandsUnchanged": _bands_on_workload(ranked, off, joint, configuration_of) == result[basis]["bands"]}
        doubling = ((exchange or {}).get(basis) or {}).get("valuePointsPerCostDoubling")
        # I28: the factor by which a cost (on the Plan basis, a transferred multiple) can be wrong before the value moves
        # by the median separation threshold; a tolerance, not an estimate of any transfer's error.
        result[basis]["costTolerance"] = None if median is None or not doubling else math.exp2(median / doubling)  # exp2, not 2.0**: libm pow determinism
        # E272 as corrected by E305 (reviewer 81): a clipped assumption row has slope 0 at its anchor, but a large enough error
        # in its multiple moves its cost back across the anchor, so its tolerance is finite in one direction and unreachable
        # in the other; each is published.
        result[basis]["clippedTolerance"] = {
            row_id: clipped_tolerance(plan_scores[row_id][basis], (exchange or {}).get(basis) or {}, median, doubling)
            for row_id in (assumed if basis == "plan" else [])
            if (plan_scores.get(row_id) or {}).get(basis, {}).get("costScore") in (0.0, 100.0)
        }
    return result


def clipped_tolerance(scores: dict, exchange: dict, median: float | None, doubling: float | None) -> dict:
    """E305: for a row whose cost score is clipped at an anchor, the factor by which its multiple must move (in the one
    direction that can move its value) before the value changes by the median separation threshold; the other direction
    cannot move it. A row clipped at the high anchor needs a larger multiple (lower cost), one at the low anchor a smaller."""

    if median is None or not doubling or exchange.get("anchorLow") is None:
        return {"status": "unavailable"}
    low, high, cost = exchange["anchorLow"], exchange["anchorHigh"], scores["costUsd"]
    reach = math.exp2(median / doubling)  # exp2, not 2.0**: libm pow determinism
    if reach > high / low:
        return {"status": "unreachable in either direction: the threshold exceeds the whole cost scale"}
    if scores["costScore"] == 0.0:
        return {"status": "evaluated", "direction": "multiple larger", "factor": cost / high * reach, "otherDirection": "cannot move the value"}
    return {"status": "evaluated", "direction": "multiple smaller", "factor": low / cost * reach, "otherDirection": "cannot move the value"}


SEPARABILITY_CORRELATIONS = (0.0, 0.3, 0.6)
BUG_HUNT_RHOS = (-1.0, 0.0, 1.0)  # E309: planted/unplanted correlation stress endpoints (not estimates)
AICD_NARROW_TASKS = 80  # E263: one trial per point of 80 (O236), the narrow reading of AI Coding Daily's noise
SEPARABILITY_BIAS = ("net direction not established: treating two rows' errors as independent overstates the threshold, because every row "
                     "is scored on the same tasks and attempts are averaged within a task; sources it omits (run-to-run and harness "
                     "variance, AA's single cost run and, on the Plan basis, owner-assumption error) work the other way")
BAND_RULE = ("O42: rows in value order; a row joins the current band while its value is not separable from the band's first row at "
             "correlation 0 (1.96 x sqrt(SD_i^2 + SD_j^2), analytic quality-leaf SDs, cost not drawn), otherwise it starts a new band; "
             "every row is inseparable from its band's first row, and adjacent rows in different bands may also be inseparable. O48: on "
             "the Plan basis a plan row takes its configuration's SD; a row of the band's first configuration on another plan stays in "
             "the band, and adjacent plan rows of one configuration are counted apart from the separability pairs (E258)")


def _separable(gap: float, first: str, second: str, sd: dict) -> bool:
    """O42/O48: whether a row leaves the current band: its value gap to the band's first row separates them at correlation
    0. A row of the band's first configuration on another plan stays in the band: their order is certain, but the rows
    between them cannot be told apart from either."""

    return first != second and gap >= separation(sd[first], sd[second], 0.0)


def separation(first: float, second: float, rho: float) -> float:
    """O39: the 95% separation threshold for two value SDs whose errors correlate at rho."""

    return 1.96 * math.sqrt(max(0.0, first * first + second * second - 2.0 * rho * first * second))  # x*x not x**2 (libm pow determinism)


def _bands_on_workload(ranked: list[tuple[float, str]], off: set, sd: dict, configuration_of: dict) -> dict:
    """Reviewer 73: the O42 bands over the main-workload rows only, with each band's positions read in the full value order."""

    kept = [item for item in ranked if item[1] not in off]
    position = {row_id: index for index, (_, row_id) in enumerate(ranked, 1)}
    at = [position[row_id] for _, row_id in kept]
    return {row_id: [at[first - 1], at[last - 1]] for row_id, (first, last) in rank_bands(kept, sd, configuration_of).items()}


def rank_bands(ranked: list[tuple[float, str]], sd: dict, configuration_of: dict | None = None) -> dict:
    """O42: each row's band, as the first and last positions of the rows it cannot be separated from by the band rule
    (O48: a plan row takes its configuration's SD; a row of the band's first configuration on another plan stays in the band)."""

    of = configuration_of or {}
    bands, current = [], []
    for value, row_id in ranked:
        if current and _separable(current[0][0] - value, of.get(current[0][1], current[0][1]), of.get(row_id, row_id), sd):
            bands.append(current)
            current = []
        current.append((value, row_id))
    if current:
        bands.append(current)
    result, position = {}, 0
    for band in bands:
        first, last = position + 1, position + len(band)
        result.update({row_id: [first, last] for _, row_id in band})
        position = last
    return result


def _kernel(low: float, high: float, point: float) -> scenarios.Kernel:
    return scenarios.Kernel("uniform", (low, high), "endpoint-heavy") if high > low else scenarios.Kernel("fixed", (point,))


# E154: rounded published records linked by an accounting identity that is used as a sampling constraint form one
# compiled component, which needs a registered joint law. v1 uses no identity as a sampling constraint (AA's Index
# total and the Coding Agent Index published sum are validation identities), so every rounded record is a singleton.
SAMPLING_IDENTITIES: tuple = ()
JOINT_LAWS = {"singleton": "independent uniform within the reporting interval (arcsine alternative)"}


def rounding_components(records: list[str], identities: tuple = SAMPLING_IDENTITIES) -> list[list[str]]:
    """E154: connected components of rounded records under the sampling identities; only singletons have a registered law."""

    components = [{record} for record in records]
    for identity in identities:
        members = set(identity)
        linked = [component for component in components if component & members]
        if linked:
            components = [component for component in components if not component & members] + [set().union(*linked)]
    unregistered = sorted(sorted(component) for component in components if len(component) > 1)
    if unregistered:
        raise ValueError(f"no registered joint rounding law (E154) for the rounded-record components {unregistered}")
    return sorted(sorted(component) for component in components)


def _cost_kernel(row: dict, cost: float) -> scenarios.Kernel:
    """E154: the basis cost derived from its components' draws, never one uniform on the summed interval.

    Each rounded component record is a primitive with its own uniform kernel (arcsine
    alternative); exact components are a fixed offset; a single rounded component is
    a plain uniform. Plan costs scale every term by the row's API-to-Plan ratio.
    """

    ratio = cost / row["cost"]["costUsd"]
    detail = row["components"]
    rounding_components([key for key in row["cost"]["components"] if detail[key]["halfWidthUsd"] > 0])
    rounded = [detail[key] for key in row["cost"]["components"] if detail[key]["halfWidthUsd"] > 0]
    if len(rounded) <= 1:
        return _kernel(row["cost"]["lowUsd"] * ratio, row["cost"]["highUsd"] * ratio, cost)
    exact = sum(detail[key]["costUsd"] for key in row["cost"]["components"] if detail[key]["halfWidthUsd"] <= 0)
    terms = tuple(((item["costUsd"] - item["halfWidthUsd"]) * ratio, (item["costUsd"] + item["halfWidthUsd"]) * ratio) for item in rounded)
    return scenarios.Kernel("uniform-sum", (exact * ratio, *terms), "endpoint-heavy")


# E167: the core scenario branches run with owner-named transfers off. On the Plan basis a row whose selected route is
# a transfer is unevaluable there (selected-evidence removal: never reselected, never replaced by API cost; the
# measured-only view answers reselection). S0 describes the displayed record, transfers included.
def assumption_exclusion(row: dict) -> str:
    """E167, I72 L2: why a row is unevaluable with owner assumptions off, naming its assumption kind from the registry."""

    name = plan_routes.OWNER_ASSUMPTIONS[row["plan"].get("assumptionKind") or "transfer"][0]
    return f"{name}: unevaluable with owner assumptions off (never reselected or replaced by API cost)"


def transfers_on(stratum: str) -> bool:
    """E167: only S0, the displayed record's reporting precision, keeps owner-named transfers."""

    return stratum == "S0"


def transfer_dependent(row: dict) -> bool:
    """A row whose selected Plan route is an owner assumption of any kind (a configuration without an eligible route has no grade and no Plan row, O224)."""

    return row["plan"].get("grade") == "assumption"


def scenario_panel(assembled: dict, basis: str, *, measurement: bool = False, transfers: bool = True, harness: float | None = None,
                   sampling: bool = False) -> list[scenarios.RowInputs]:
    """The declared panel for one basis (E96): rows with a cost on the main workload, in a fixed order.

    With ``measurement`` (the E162 stream), a leaf whose source documents a 95%
    confidence interval (Terminal-Bench's published half-width) is drawn inside that
    interval under a conventional kernel (E165): uniform with the arcsine
    alternative, never assumed normal, clipped to the leaf's domain. With
    ``harness`` (the E19 band width), Bug Hunt is drawn inside the harness-mismatch
    band centred on its observed score, a specification stress for S2 only.
    """

    panel = []
    # O48: the Plan panel is the plan rows; rows of one configuration share every draw (one dependency group).
    for row in (plan_variants(assembled)["rows"] if basis == "plan" else assembled["rows"]):
        cost = _basis_cost(row, basis)
        if row["cost"]["workload"] != assembled["mainWorkload"] or not anchor_math.scoreable(cost):
            continue
        if basis == "plan" and not transfers and transfer_dependent(row):
            continue
        observations = row["evidence"]["observations"]
        leaves = {key: _kernel(value.low, value.high, value.z) for key, value in observations.items()}
        if sampling:  # O39: the S1T stream redraws every leaf with its task-sampling noise
            leaves = {key: sampling_kernel(key, value, row["evidence"]["provenance"].get(key) or {}) for key, value in observations.items()}
        half = (row["evidence"]["provenance"].get("terminalBench") or {}).get("ci95HalfWidthPct")
        if measurement and half:
            z = observations["terminalBench"].z
            low, high = max(0.0, z - half), min(100.0, z + half)
            # E182: an interval clipped off-centre keeps the published point as its median.
            family, params = ("uniform", (low, high)) if math.isclose(z - low, high - z) else ("split-uniform", (low, z, high))
            leaves["terminalBench"] = scenarios.Kernel(family, params, "endpoint-heavy", scenarios.INTERVAL_RANGE)
        if harness is not None:
            for key in agent_run_leaves(row):
                z = observations[key].z
                leaves[key] = scenarios.Kernel("uniform", (max(0.0, z - harness / 2.0), min(observations[key].upper, z + harness / 2.0)), "endpoint-heavy", scenarios.SPECIFICATION_STRESS)
        meta = {"group": row["configurationId"], "costRatio": cost / row["cost"]["costUsd"]} if basis == "plan" else {}
        panel.append(scenarios.RowInputs(row["id"], leaves, _cost_kernel(row, cost), row["summary"].provisional, meta))
    return panel


def scenario_hash(assembled: dict, frozen: dict, *, n: int, seed: int) -> str:
    """Identity of every scenario input: panels, kernels, anchors, beta, scenario count and seed, and (I83 L1) what decides
    the bar labels: the bar levels, the interval boxes and the blocker and non-candidate sets."""

    blocked, claimed = label_exclusions(assembled)
    finite = lambda value: value if math.isfinite(value) else None  # noqa: E731 - O98's unbounded box hashes as null
    payload = {
        "bars": [[reference["id"], reference["level"]] for reference in frozen.get("barReferences", [])],
        "boxes": [[box.row, box.c_low, finite(box.c_high), box.q_low, box.q_high, box.provisional] for box in api_boxes(assembled)],
        "blocked": sorted(blocked), "claimed": sorted(claimed),
        "beta": BETA,
        "n": n,
        "seed": seed,
        "anchors": {basis: frozen["workloads"][assembled["mainWorkload"]]["anchors"][basis] for basis in BASES},
        "harnessBand": harness_band(assembled["tb4Rows"])["width"],
        "panels": {
            f"{basis}{'-measurement' if measurement else ''}{'-sampling' if sampling else ''}{'' if transfers else '-transfers-off'}": [
                {
                    "row": item.row, "provisional": item.provisional, "cost": [item.cost.family, list(item.cost.params)],
                    "leaves": {key: [kernel.family, list(kernel.params), kernel.target] for key, kernel in sorted(item.leaves.items())},
                }
                for item in scenario_panel(assembled, basis, measurement=measurement, transfers=transfers, sampling=sampling)
            ]
            for basis in BASES
            for measurement, sampling in ((False, False), (True, False), (False, True))
            for transfers in (True, False)
        },
    }
    return hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


# E19/E227: Bug Hunt runs each lab's model in that lab's own agent (and so does a tbench.ai Terminal-Bench gap
# fill; AA's own Terminal-Bench run uses one harness, O37), so a named S2 branch draws those leaves inside a harness-mismatch
# band whose width is the median spread of one configuration's Terminal-Bench score across agents on tbench.ai (pre-registered).
HARNESS_BAND_RULE = (
    "width = median over leaderboard configurations listed under two or more agents of (highest - lowest resolution rate, "
    "percentage points); each agent-run leaf (Bug Hunt, and Terminal-Bench when it is a tbench.ai gap fill rather "
    "than AA's single-harness run, O37) drawn uniformly within the band centred on its observed score (E227); S2 "
    "specification stress, never in Θ"
)


def agent_run_leaves(row: dict) -> list[str]:
    """E227/O37: the observed leaves scored in a lab's own agent, which the harness band stresses."""

    evidence = row["evidence"]
    agent_tb = (evidence["provenance"].get("terminalBench") or {}).get("agent") not in (None, DEFAULT_TB_HARNESS)
    return [key for key in ("bugHunt", "terminalBench") if key in evidence["observations"] and (key != "terminalBench" or agent_tb)]
# E34 and E122: the other named S2 branches, unevaluable from the captured evidence (stated, never silently skipped).
CACHE_BRANCH = {
    "id": "cache-hit variation (E34)", "stratum": "S2", "status": "unevaluable",
    "reason": "AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)",
}
PRICE_RULE_BRANCH = {
    "id": "first-party list versus cross-provider median price rule (E122)", "stratum": "S2", "status": "unevaluable",
    "reason": "AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured",
}


def harness_band(tb4_rows: list[dict]) -> dict:
    """E19: the pre-registered harness-mismatch band from same-configuration cross-agent spreads, or why it is unevaluable."""

    by_configuration = {}
    for item in tb4_rows:
        if item.get("resolutionRatePct") is not None:
            by_configuration.setdefault(item["model"], {})[item.get("agent")] = item["resolutionRatePct"]
    spreads = {model: max(rates.values()) - min(rates.values()) for model, rates in sorted(by_configuration.items()) if len(rates) >= 2}
    if not spreads:
        return {
            "id": "Bug Hunt harness band (E19)", "stratum": "S2", "rule": HARNESS_BAND_RULE, "status": "unevaluable", "spreads": {}, "width": None,
            "reason": "the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists",
        }
    return {"id": "Bug Hunt harness band (E19)", "stratum": "S2", "rule": HARNESS_BAND_RULE, "status": "evaluated", "spreads": spreads, "width": statistics.median(spreads.values())}


MEAN_SHIFT_DRAWS = 2_000  # O154: draws per binomial-leaf kernel when estimating the recentred kernel's clip rate


def sampling_mean_shift(panel: list[scenarios.RowInputs], seed: int) -> dict:
    """O154: per binomial leaf, the largest |Jeffreys mean - published score| over the S1T panel (points, with its row) and
    the share of the recentred alternative's draws that clip at 0 or 100; reviewer 102: per clipped-normal leaf, the realised
    post-clip displacement and the share of draws at a bound (its maxShift is 0: the kernel is centred on the record)."""

    rng, summary = random.Random(seed), {}
    for item in panel:
        for key, kernel in sorted(item.leaves.items()):
            if kernel.family == "normal":
                # Reviewer 102: a clipped normal kernel (Bug Hunt's single-run dispersion, Vals' standard errors, LiveBench)
                # also moves its mean at a bound; publish the realised displacement and the clipped share too.
                mean, _sd, low, high = kernel.params
                entry = summary.setdefault(key, {"maxShift": 0.0, "row": item.row, "draws": 0, "clipped": 0, "maxPostClipShift": 0.0, "postClipRow": None})
                total = 0.0
                for _ in range(MEAN_SHIFT_DRAWS):
                    value = kernel.draw(rng)
                    entry["clipped"] += value in (low, high)
                    total += value
                entry["draws"] += MEAN_SHIFT_DRAWS
                post = total / MEAN_SHIFT_DRAWS - mean
                if entry["postClipRow"] is None or abs(post) > abs(entry["maxPostClipShift"]):
                    entry["maxPostClipShift"], entry["postClipRow"] = post, item.row
                continue
            if kernel.family != "beta":
                continue
            shift = scenarios.mean_shift(*kernel.params)
            entry = summary.setdefault(key, {"maxShift": 0.0, "row": None, "draws": 0, "clipped": 0, "maxPostClipShift": 0.0, "postClipRow": None})
            if entry["row"] is None or abs(shift) > abs(entry["maxShift"]):
                entry["maxShift"], entry["row"] = shift, item.row
            alpha, beta, published = kernel.params
            total = 0.0
            for _ in range(MEAN_SHIFT_DRAWS):
                value = 100.0 * rng.betavariate(alpha, beta) - scenarios.mean_shift(alpha, beta, published)
                entry["clipped"] += not 0.0 <= value <= 100.0
                total += min(100.0, max(0.0, value))
            entry["draws"] += MEAN_SHIFT_DRAWS
            # Reviewer 80 (E303): clipping at 0 or 100 moves the recentred draw's mean again; publish that realised shift.
            post = total / MEAN_SHIFT_DRAWS - published
            if entry["postClipRow"] is None or abs(post) > abs(entry["maxPostClipShift"]):
                entry["maxPostClipShift"], entry["postClipRow"] = post, item.row
    return {key: {"maxShift": entry["maxShift"], "row": entry["row"], "clipRate": entry["clipped"] / entry["draws"],
                  "maxPostClipShift": entry["maxPostClipShift"], "postClipRow": entry["postClipRow"]} for key, entry in summary.items()}


def run_scenarios(assembled: dict, frozen: dict, *, n: int = SCENARIO_COUNT, seed: int) -> dict:
    """Per-basis, per-stratum scenario shares with the published seed and the input hash."""

    results = {}
    reasons = {
        row["id"]: assumption_exclusion(row) for row in plan_variants(assembled)["rows"]
        if row["cost"]["workload"] == assembled["mainWorkload"] and anchor_math.scoreable(_basis_cost(row, "plan")) and transfer_dependent(row)
    }
    excluded = sorted(reasons)
    for basis in BASES:
        anchors = frozen["workloads"][assembled["mainWorkload"]]["anchors"][basis]
        results[basis] = []
        for index, (stratum, alternative) in enumerate(SCENARIO_RUNS):
            panel = scenario_panel(assembled, basis, measurement=stratum == MEASUREMENT_STREAM, transfers=transfers_on(stratum), sampling=stratum == SAMPLING_STREAM)
            run = scenarios.shares(panel, stratum, n, seed + index, anchors, BETA, alternative=alternative)
            if basis == "plan":
                run["transfers"] = "on (the displayed record)" if transfers_on(stratum) else "off"
                run["excluded"] = [] if transfers_on(stratum) else [{"row": row_id, "reason": reasons[row_id]} for row_id in excluded]
            results[basis].append(run)
    band = harness_band(assembled["tb4Rows"])
    if band["width"] is not None:
        band["results"] = {}
        for basis in BASES:
            anchors = frozen["workloads"][assembled["mainWorkload"]]["anchors"][basis]
            run = scenarios.shares(scenario_panel(assembled, basis, transfers=False, harness=band["width"]), "S2", n, seed + len(SCENARIO_RUNS), anchors, BETA)
            if basis == "plan":
                run["transfers"], run["excluded"] = "off", [{"row": row_id, "reason": reasons[row_id]} for row_id in excluded]
            band["results"][basis] = run
    return {
        "schemaVersion": 1,
        "inputHash": scenario_hash(assembled, frozen, n=n, seed=seed),
        "seed": seed,
        "scenarios": n,
        # Reviewer 78: Python guarantees only random() across versions, not its Beta and normal samplers, so the version that
        # drew these scenarios is recorded beside the seed.
        "generator": {"module": "random (Mersenne Twister)", "python": platform.python_version()},
        # E155: uncertainty descriptions come from the stream manifests, including what v1 does not quantify.
        "streamDescriptions": dict(scenarios.TARGET_PROFILES),
        "notQuantified": list(NOT_QUANTIFIED),
        "intervalInterpretation": {MEASUREMENT_STREAM: [scenarios.interval_interpretation(TB_INTERVAL_CONTRACT)]},
        "jointRoundingLaw": {"samplingIdentities": list(SAMPLING_IDENTITIES), "registeredLaws": JOINT_LAWS, "components": "every rounded record is a singleton"},
        "results": results,
        # O154: how far the Jeffreys draw moves each binomial leaf's mean, and how often its recentred alternative clips.
        "samplingMeanShift": sampling_mean_shift(scenario_panel(assembled, "api", sampling=True), seed),
        "namedBranches": [band, CACHE_BRANCH, PRICE_RULE_BRANCH],
        "barLabels": bar_labels(assembled, frozen, seed=seed, batch=n),
    }


def label_exclusions(assembled: dict) -> tuple[set, set]:
    """The scenario labels' blockers and non-candidates (E186, E233, E222, O94)."""

    # O94: a row whose AA cost omits a pricing term is a blocker like an O29 row: scenario draws keep its published cost, so
    # a label also needs BlockerSafe against its widened box.
    blocked = {row["id"] for row in assembled["rows"] if row["valuationGate"]["outcome"] == GATE_NOT_IN_FORCE or aa_cost_caveat(row)}
    # E233: a provider-claimed row competes in every scenario but is never a candidate for a label; I76 L1, E92/E222: nor
    # is a row on an unverified valuation basis.
    claimed = {row["id"] for row in assembled["rows"] if provider_claimed(row) or row["valuationGate"]["outcome"] == GATE_UNVERIFIED or aa_cost_caveat(row)}
    return blocked, claimed


def bar_labels(assembled: dict, frozen: dict, *, seed: int, batch: int) -> list[dict]:
    """E100/E112: kernel-robust scenario-supported cheapest labels for each pinned bar on the API basis."""

    panel = scenario_panel(assembled, "api")
    boxes = api_boxes(assembled)
    # E147: the compiled dependency graph must be the registered kernel-check object, or the build fails.
    if any(len(component) > 1 for component in scenarios.dependency_components(panel)):
        raise ValueError(f"compiled dependency graph differs from the registered kernel-check object ({REGISTERED_DEPENDENCY})")
    blocked, claimed = label_exclusions(assembled)
    gate = label_gate(assembled["rows"], assembled["mainWorkload"])
    labels = []
    for reference in frozen["barReferences"]:
        bar = _bar_reference(reference)
        # E186: a blocker is never a candidate.
        candidates = [item for item in intervals.cheapest_above_bar(boxes, bar)["possibleCheapest"] if item not in blocked | claimed]
        results = {}
        for candidate in candidates:  # interval rows are main-workload rows with a cost, so all are panel members
            result = scenarios.kernel_robust_cheapest(panel, candidate, reference["level"], seed, batch=batch)
            if result["label"] and not blocker_safe(candidate, bar, boxes, blocked):
                result = {**result, "label": False, "reading": BLOCKER_UNRESOLVED}
            if result["label"] and gate:
                result = {**result, "label": False, "reading": gate}
            results[candidate] = result
        labels.append({"reference": reference["id"], "level": reference["level"], "status": "evaluated", "candidates": results})
    return labels


# I81 L4: an O29, E222, E228, E233 or O94 blocker alike.
BLOCKER_UNRESOLVED = "scenario frequency passes; blocker unresolved"

DUAL_RUN_FILE = "v3_dual_run.json"


def dual_run(assembled: dict, previous: dict, current: dict) -> dict:
    """O12/E197: a re-anchoring scores the same evidence on the previous and the new anchor objects, side by side.

    Each row's cost score, value and rank are published under both anchor versions, and each bar's result under
    both bar objects (a reference-policy transition, E156), so the migration's effect is separated from any change
    in evidence.
    """

    old, new = score(assembled, previous), score(assembled, current)
    fields = ("costScore", "value", "rank")
    rows = [
        {"row": before["id"], **{basis: {"previous": {field: before[key][field] for field in fields}, "current": {field: after[key][field] for field in fields}}
                                 for basis, key in (("api", "api"), ("plan", "planScore"))}}
        for before, after in zip(old["rows"], new["rows"])
    ]
    bars = {basis: {"previous": old["intervals"][basis].get("bars", []), "current": new["intervals"][basis].get("bars", [])} for basis in ("api", "plan")}
    return {"previousAnchorVersion": previous["anchorVersion"], "anchorVersion": current["anchorVersion"], "rows": rows, "bars": bars}


def blocker_safe(candidate: str, bar: intervals.Reference, boxes: list[intervals.Box], blocked: set) -> bool:
    """E186: no superseded-price blocker can qualify at the bar and be no dearer than the candidate in any state.

    Over independent boxes, some state has Q_b >= the bar and C_b <= C_i exactly when b's best quality reaches the bar
    level (E192) and b's lowest cost reaches the candidate's highest; a blocker without a constructible box is never safe.
    """

    by_row = {box.row: box for box in boxes}
    if any(row_id not in by_row for row_id in blocked):
        return False
    own = by_row[candidate]
    for row_id in blocked:
        box = by_row[row_id]
        if box.q_high >= bar.q_low and box.c_low <= own.c_high:
            return False
    return True


def attach_scenarios(scored: dict, document: dict | None, expected_hash: str) -> dict:
    """Scenario shares join the scores only when computed from exactly these inputs; otherwise a held release."""

    if document is None or document.get("inputHash") != expected_hash:
        status = "missing" if document is None else "stale (inputs changed since the scenario run)"
        scored["scenarios"] = {"status": status}
        scored["gates"]["hold"] = True
        scored["manifest"].append(_rule("scenario outputs current (E72)", "fired", f"scenario outputs {status}; release held"))
        return scored
    scored["scenarios"] = {"status": "current", **document}
    scored["manifest"].append(_rule("scenario outputs current (E72)", "passed", "scenario input hash matches the scored inputs"))
    return scored


# --------------------------------------------------------------------------
# 5. Loading and the command line
# --------------------------------------------------------------------------


# E159: every captured artifact the v3 build reads, with the code or procedure that produced it. The build never
# consults live pages, so the committed artifacts are the release's evidence bundle.
EVIDENCE_FILES = {
    "snapshot": ("aa/aa_v432_snapshot.json", "valuerank.capture_aa"),
    "bugHunt": ("bug_hunt.json", "editorial capture of the owner's published results (source commit recorded)"),
    "tb4": ("tb4.json", "research/2026-12-27-refresh/third-party/tools/rebuild_tbench_scrape.py from the saved rendered rows (data/tb4.json source.captureMethod), then valuerank.build_tb4; scripts/scrape-tb4.js is the live capture when the page renders"),
    "codingAgents": ("aa/coding_agents_capture.json", "valuerank.capture_coding_agents"),
    "costCharts": ("aa/cost_charts_capture.json", "scripts/capture-aa-cost-charts.js"),
    "configurationMap": ("v3_configuration_map.json", "editorial pinning from the research capture"),
    "codingAgentsManifest": ("aa/coding_agents_manifest.json", "editorial manifest of every AA Coding Agent Index row, reviewed at each capture (O64)"),
    "frontierCapture": ("aa_frontier_capture.json", "browser capture of AA's Intelligence Index vs cost chart from public tooltips (frontier membership, E195; unevaluated cheaper siblings, E201)"),
    "roster": ("aa_mapping.json", "editorial roster: every configuration AA plots on its rendered frontier or within 3 Index points of it (O51)"),
    "bugHuntScoreboard": ("bug_hunt_scoreboard.json", "the owner's combined scoreboard at the pinned commit (O31 roster check)"),
    "planRoutes": ("plan_cost_routes.json", "editorial Plan evidence registry"),
    "priceRecords": ("price_records.json", "editorial E141/E366 price-record registry (superseded, promotional and in-force banded tariffs)"),
    "leafEvidence": ("leaf_evidence.json", "editorial supplementary leaf evidence and the exhaustive-search log (O36)"),
    "cognitionFrontierCode": ("cognition_frontiercode.json", "Cognition's FrontierCode leaderboard data (https://cognition.com/data/frontiercode-leaderboard/data.json), captured unchanged (O37)"),
    "sweTracks": ("swe_tracks.json", "research/2026-12-27-refresh/third-party/e4b/build_third_party.py from the 2026-12-26 board captures, carrying the VulcanBench and Argo-Bench records first written by research/2026-12-08-adopt-vulcan-argo/update_tracks.py (O230, O231); first built by research/2026-10-23-swe-benchmarks/build_swe_tracks.py (O53-O55)"),
    "planReports": ("plan_reports.json", "editorial table of every O71 user report with the facts E270 needs; the build derives admission from it (O81)"),
    "aaPreviousCapture": ("aa/aa_previous_capture.json", "valuerank.capture_aa: digest of the model-page capture this one replaced (I60)"),
    "fallbackPrices": ("fallback_prices.json", "editorial capture of the list API prices of AA's named fallback models (O158 sensitivity only)"),
    "sourceRereads": ("source_rereads.json", "editorial record of the O68 re-reads, each 'unchanged' result verified against the re-read file"),
    "aaFootnotes": ("aa/aa_footnote_register.json", "editorial register of every AA note the captures record (the chart's footnotes, and from O103 the model pages, Coding Agent Index and cost charts), by exact text, each classified once (O100, O103)"),
}
CAPTURE_FIELDS = ("capturedAt", "observedAt", "snapshotDate", "asOf", "frozenAt")
SOURCE_INSTANTS = {
    # I84 L4: the register classifies the chart capture's footnotes, so it carries the capture's instant (I60 L6).
    "aaFootnotes": lambda document, documents: (documents.get("frontierCapture") or {}).get("captured_at"),
    "tb4": lambda document, documents: (document.get("source") or {}).get("capturedAt"),
    "bugHunt": lambda document, documents: max((record["observedAt"] for record in document.get("models", []) if record.get("observedAt")), default=None),
    "leafEvidence": lambda document, documents: max((day for search in document.get("searches", [])
                                                     for day in (search.get("searchedOn"), (search.get("openWeb") or {}).get("searchedOn")) if day), default=None),
    # I61 L2: every artifact carries an instant: editorial files take their review or search date, derived files the
    # instant of what they were derived from.
    "codingAgentsManifest": lambda document, documents: document.get("reviewedOn"),
    "frontierCapture": lambda document, documents: document.get("captured_at"),
    "roster": lambda document, documents: (documents.get("frontierCapture") or {}).get("captured_at"),
    "cognitionFrontierCode": lambda document, documents: ((documents.get("leafEvidence") or {}).get("cognitionCapture") or {}).get("capturedOn"),
    "sourceRereads": lambda document, documents: max((item["reReadAt"] for item in document.get("rereads", [])), default=document.get("recordedOn")),
    "planReports": lambda document, documents: max((report["windowEnd"][:10] for report in document.get("reports", [])), default=document.get("recordedOn")),
    "planRoutes": lambda document, documents: max((entry["searchedOn"] for entry in (document.get("evidencePolicy") or {}).get("searchLog") or []),
                                                  default=document.get("asOf")),
}


def load_documents(data: Path) -> dict:
    documents = {key: json.loads((data / relative).read_text()) for key, (relative, _extractor) in EVIDENCE_FILES.items()}
    plan_routes.check_report_window(documents["planRoutes"])
    plan_routes.check_allocation_regimes(documents["planRoutes"])
    plan_routes.check_report_independence(documents["planRoutes"])
    plan_routes.check_selected_analysis(documents["planRoutes"])
    return documents


def evidence_bundle(data: Path) -> dict:
    """E159: content hashes, capture times and extractors of the release's input artifacts (plus the anchor object)."""

    artifacts = []
    anchors = [(f"anchors:{track}" if track != q.FILE_TRACK else "anchors", (track_file(FROZEN_FILE, track), "valuerank.value_v3 freeze"))
               for track in q.TRACKS if (data / track_file(FROZEN_FILE, track)).exists()]
    loaded = {key: json.loads((data / relative).read_bytes()) for key, (relative, _extractor) in EVIDENCE_FILES.items()}
    for key, (relative, extractor) in [*EVIDENCE_FILES.items(), *anchors]:
        content = (data / relative).read_bytes()
        document = json.loads(content)
        # The roster is a bare list with no capture time of its own.
        captured = next((document[field] for field in CAPTURE_FIELDS if isinstance(document.get(field), str)), None) if isinstance(document, dict) else None
        # I60 L6: a derived or editorial artifact carries its source's own latest instant, not its build stamp.
        captured = (SOURCE_INSTANTS[key](document, loaded) or captured) if key in SOURCE_INSTANTS else captured
        if not captured:
            raise ValueError(f"{key}: the evidence bundle has no capture instant for data/{relative} (I61 L2)")
        artifacts.append({"key": key, "artifact": f"data/{relative}", "sha256": hashlib.sha256(content).hexdigest(), "capturedAt": captured, "extractor": extractor})
    return {
        "artifacts": artifacts,
        "bundleHash": hashlib.sha256("".join(item["sha256"] for item in artifacts).encode()).hexdigest(),
        "rebuild": "every published output is rebuilt from these artifacts at the pinned publication clock (npm run verify:docs), never from live pages",
    }


RETAINED_REASON = "Plotted on or within the near gap of AA's rendered frontier (O51)"
LEFT_COHORT_REASON = "Left AA's rendered frontier and near gap at this release; kept one more release, flagged 'left cohort' (O145)"


def configuration(row: dict) -> dict:
    """A ranked score row's AA identity and whether it is ranked as a frontier or near-frontier family (E187)."""

    return {
        "id": row["id"], "name": row["name"], "family": row.get("family") or row["name"], "effort": row.get("aaVariant"), "aaSlug": row["aaSlug"],
        "aaNote": row.get("aaFrontierFootnote"),
        # O51: every cohort configuration is plotted on or near the frontier, so any inclusion reason makes it a frontier family row.
        "frontierFamily": bool(row.get("rankingInclusionReasons")),
        # Reviewer 79: plotted on or near the rendered frontier at this release; an O145 retained row is a cohort row
        # (ranked, searched, listed) but not plotted, so the frontier-only diagnostics (E187, E199) leave it out.
        "plotted": any(reason != LEFT_COHORT_REASON for reason in row.get("rankingInclusionReasons") or []),
        "familyPrimary": row.get("familyPrimary", True),
        # O58: whether AA plots the configuration on its rendered frontier or within the near gap.
        "aaTier": row.get("aaFrontierTier"),
        "developer": row.get("developer"),
        # E224: Bug Hunt's largest-sample result per harness, when the owner ran the configuration on two or more.
        "bugHuntCrossHarness": row.get("bugHuntCrossHarness"),
    }


def configurations_from_scores(scores: dict) -> list[dict]:
    """The cohort the score build passes to every ranking (each cohort row with an inclusion reason, in table order) with
    each AA identity. A row the leading rankings cannot rank (O36) is still a row of the common-leaf ranking (O121), so
    selecting only the leading rankings' ranking-eligible rows left that ranking's scenarios stale."""

    return [configuration(row) for row in scores["models"] if row.get("rankingInclusionReasons")]


def scenario_seed(release_day: date) -> int:
    return int(release_day.strftime("%Y%m%d"))


def track_summary(track: str) -> dict:
    """O53: which ranking a v3 section is, with its leaves and weights."""

    return {"key": track, "label": q.TRACK_LABELS[track], "default": track == q.DEFAULT_TRACK,
            # O122: the software-engineering group's nominal share and its coding-specific part.
            "softwareEngineeringShare": sum(leaf.weight for leaf in q.TRACKS[track] if leaf.group == "swe"),
            "codingSpecificShare": q.coding_specific_share(q.TRACKS[track]),
            "leaves": [{"key": leaf.key, "label": leaf.label, "group": leaf.group, "weight": leaf.weight, "source": leaf.source} for leaf in q.TRACKS[track]]}


def build_tracks(configurations: list[dict], data: Path, *, release_day: date) -> dict:
    """O53: one v3 section per ranking, each scored on its own leaf set, anchors and bars."""

    sections = {}
    for track in q.TRACKS:
        with q.active_track(track):
            sections[track] = build(configurations, data, release_day=release_day)
    for track, answers in common_answers(sections).items():
        sections[track]["commonAnswer"] = answers
    # E274: the agreement of the two rankings that add a board to the ValueRank ranking's leaves (O226).
    sections[q.DEFAULT_TRACK]["rankingAgreement"] = ranking_agreement(*(sections[track] for track in q.LEADING_TRACKS if track != q.DEFAULT_TRACK))
    return sections


def ranking_agreement(first: dict, second: dict) -> dict:
    """E274 (reviewer 71): descriptive tau-b of the Frontier Leaders and AI Coding Daily rankings' API values on the configurations ranked in both;
    the values are not comparable across rankings, so only their order is compared."""

    values = [{row["id"]: row["api"]["value"] for row in section["rows"]} for section in (first, second)]
    # Reviewer 77: on a handful of shared configurations tau-b takes a few values and its interval says nothing, so it is
    # published only from E41's floor of 8 shared configurations; below that the panel is published with the reason.
    return diagnostics.agreement(*values, label="API value order on configurations ranked in both the Frontier Leaders and AI Coding Daily rankings (descriptive)",
                                 min_rows=diagnostics.CROSSCHECK_MIN_ROWS)


def build(configurations: list[dict], data: Path, *, release_day: date) -> dict:
    """The v3 section of scores.json for this release, for the active ranking (O53)."""

    track = q.TRACK
    frozen = json.loads((data / track_file(FROZEN_FILE, track)).read_text())
    documents = load_documents(data)
    # O166 (review M4): the previous release's published coverage of this ranking, when the release records it.
    previous = data / PREVIOUS_COVERAGE_FILE
    if previous.exists():
        record = json.loads(previous.read_text())
        if record["tracks"].get(track):
            documents["previousRankingCoverage"] = {**record["tracks"][track], "version": record["version"]}
    assembled = assemble_for_release(configurations, documents, frozen, release_day=release_day)
    scored = score(assembled, frozen)
    scored["evidenceBundle"] = evidence_bundle(data)
    scored["track"] = track_summary(track)
    scenario_path = data / track_file(SCENARIO_FILE, track)
    document = json.loads(scenario_path.read_text()) if scenario_path.exists() else None
    seed = document["seed"] if document else scenario_seed(release_day)
    count = document["scenarios"] if document else SCENARIO_COUNT
    scored = attach_scenarios(scored, document, scenario_hash(assembled, frozen, n=count, seed=seed))
    return scored


def offsetting(influence: dict) -> list[str]:
    """E272: a basis whose cost value-variance allocation (E189) leaves [0, 1]: below 0 the cost term offsets quality
    differences, above 1 the quality term offsets cost differences. The E126 SD ratio cannot show either, as it lies in (0, 1)."""

    found = []
    for basis in BASES:
        share = (((influence.get(basis) or {}).get("commonWorkload") or {}).get("varianceAllocation") or {}).get("cost")
        if share is not None and share < 0.0:
            found.append(f"{basis.upper() if basis == 'api' else 'Plan'}: cost term offsetting ({share:.0%} of value variance)")
        elif share is not None and share > 1.0:
            found.append(f"{basis.upper() if basis == 'api' else 'Plan'}: quality term offsetting (cost {share:.0%} of value variance)")
    return found


COMMON_ANSWER_LABEL = ("the ValueRank ranking's displayed-record answer at the same bar position, at its own bar level, "
                       "printed beside this ranking's answer (O172, O226); a displayed record, not a claim")


def common_answers(sections: dict) -> dict:
    """O172 (2026-11-03, on reviewer 94), O226: each other ranking carries the ValueRank ranking's answer at each bar position,
    so its headline shows the low-effort configurations it cannot rank where the ValueRank ranking can."""

    if q.DEFAULT_TRACK not in sections:
        return {}
    own = sections[q.DEFAULT_TRACK]["displayedCheapest"]
    bases = {basis: [{key: bar[key] for key in ("bar", "level", "cheapest", "costUsd")} for bar in own[basis]["bars"]] for basis in own if basis in BASES}
    return {track: {"label": COMMON_ANSWER_LABEL, "ranking": q.DEFAULT_TRACK, "bases": bases} for track in sections if track != q.DEFAULT_TRACK}


def main(argv: list[str] | None = None, *, data: Path = DATA) -> int:
    parser = argparse.ArgumentParser(description="ValueRank v3: freeze anchors, run the scenario engine, or compare two anchor versions")
    parser.add_argument("command", choices=("freeze", "scenarios", "dual-run"))
    parser.add_argument("--scenarios", type=int, default=SCENARIO_COUNT)
    parser.add_argument("--previous", type=Path, help="dual-run: the previous anchor object (a v3_frozen.json)")
    parser.add_argument("--track", choices=tuple(q.TRACKS), help="one ranking only (default: every ranking, O53)")
    args = parser.parse_args(argv)
    if args.command == "dual-run" and args.previous is None:
        parser.error("dual-run needs --previous")
    scores = json.loads((data / "scores.json").read_text())
    release_day = utcnow().date()
    configurations, documents = configurations_from_scores(scores), load_documents(data)
    for track in [args.track] if args.track else list(q.TRACKS):
        with q.active_track(track):
            if args.command == "freeze":
                document = freeze(assemble(configurations, documents, release_day=release_day), frozen_at=release_day.isoformat())
                target = data / track_file(FROZEN_FILE, track)
            elif args.command == "dual-run":
                frozen = json.loads((data / track_file(FROZEN_FILE, track)).read_text())
                document = dual_run(assemble_for_release(configurations, documents, frozen, release_day=release_day), json.loads(args.previous.read_text()), frozen)
                target = data / track_file(DUAL_RUN_FILE, track)
            else:
                frozen = json.loads((data / track_file(FROZEN_FILE, track)).read_text())
                assembled = assemble_for_release(configurations, documents, frozen, release_day=release_day)
                document = run_scenarios(assembled, frozen, n=args.scenarios, seed=scenario_seed(release_day))
                target = data / track_file(SCENARIO_FILE, track)
        target.write_text(json.dumps(document, indent=2, ensure_ascii=False, default=_json_default) + "\n")
        print(json.dumps({"wrote": str(target.relative_to(data.parent)), "command": args.command, "track": track}))
    return 0


def _json_default(value):
    raise TypeError(f"not JSON serializable: {type(value).__name__}")


if __name__ == "__main__":
    sys.exit(main())
