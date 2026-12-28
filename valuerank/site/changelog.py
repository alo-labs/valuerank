"""Version history and rank changes from ``data/ranking_history_v1.5.json`` plus the current release.

``build_changelog(history, current, names)`` returns the ``changelog.json`` document, newest first. Each version
carries ``ranks`` ({slug: rank}, API basis, only models with a record) next to its ``rankChanges``; slugs are the
model id with dots replaced by hyphens.
``model_history(history, current, model_id)`` returns one model's ``history`` list for ``models/<slug>.json``.

``history`` is the ranking-history document (keys ``v150``, ``v190``, ``v3100`` ... map model id to a rank).
``current`` describes the published release: ``version``, ``dateIso``, ``dateHuman``, ``modelCount``,
``dimensionCount`` and ``ranks`` (model id -> ``{"api", "plan"}`` for ranked models only).

Historic ranks predate the plan basis, so they are recorded as API-basis ranks (``plan`` is ``null``)
and rank changes between consecutive versions compare API-basis ranks. A version that has no record for
a model contributes nothing for it: ranks and dates are never inferred. Only dates documented in
``VERSION_DATES`` are shown; every other historic date is ``null``.
"""

from __future__ import annotations

import datetime as dt
import re

# Release dates that are stated in the repository (the v1.5.0 page header; valuerank/release.py at v2.0.0, v3.0.0, v3.1.0, v3.2.0, v3.3.0, v3.4.0, v3.5.0, v3.6.0, v3.7.0, v3.8.0, v3.9.0, v3.10.0, v3.11.0 and v3.12.0; the v3.12.0 and v3.13.0 tags, both dated 2026-12-17, for v3.13.0); all others are unknown.
VERSION_DATES = {"v1.5.0": "2026-09-06", "v2.0.0": "2026-10-19", "v3.0.0": "2026-10-19", "v3.1.0": "2026-11-26", "v3.2.0": "2026-11-27", "v3.3.0": "2026-12-01", "v3.4.0": "2026-12-02", "v3.5.0": "2026-12-02", "v3.6.0": "2026-12-03", "v3.7.0": "2026-12-03", "v3.8.0": "2026-12-04", "v3.9.0": "2026-12-04", "v3.10.0": "2026-12-04", "v3.11.0": "2026-12-08", "v3.12.0": "2026-12-17", "v3.13.0": "2026-12-17"}

# Dimension counts for historic releases, on the same record: each release's committed site/data/changelog.json
# (v3.11.0, v3.12.0 and v3.13.0 each show 11: the cost score and ten quality leaves). A release that was current
# took its count from the view model; once it moved into the ranking history it would otherwise lose it (finding 8a).
VERSION_DIMENSIONS = {"v3.11.0": 11, "v3.12.0": 11, "v3.13.0": 11}

# O226: a release whose headline ranking differs from the previous release's; its ranks are not compared with that release's.
RANKING_CHANGES = {"v3.9.0": ("The headline ranking changed (owner decision O226): from v3.9.0 it is the ValueRank ranking (the common-leaf ranking "
                              "until then), and the ranks recorded up to v3.8.0 are the max-effort ranking's (now the Frontier Leaders ranking), "
                              "so this release's ranks are not compared with v3.8.0's. "
                             "The data file /data/rankings.json now holds the ValueRank ranking; the Frontier Leaders ranking is /data/rankings-max.json, "
                             "and /data/rankings-common.json is withdrawn.")}

# A release's own note when its headline ranking is the same ranking as the previous release's (its ranks stay comparable with that release's).
RELEASE_NOTES = {"v3.10.0": ("Two owner decisions; the ValueRank ranking is unchanged. O227: Claude Fable 5.2 (max) takes the LiveBench 2.0 Overall "
                             "that LiveBench published in a note (84.2, no board row or category scores, flagged as a site-note leaf) and enters "
                             "the Frontier Leaders ranking, which now has 8 configurations; at 8 its like-for-like workload check can run, so that "
                             "ranking's interval labels are issued again (O187). O228: the AI Coding Daily leaf adds the board's Improve-Speed "
                             "project and is out of 90 points; GPT-6.1 Sol (medium) has no Improve-Speed result and leaves that ranking. "
                             "Anchors re-frozen as a12."),
                 "v3.11.0": ("Two owner decisions add a leaf. The headline is still the ValueRank ranking, so rank changes against v3.10.0 are listed; "
                             "they come from the new leaves, weights and rows. O230: VulcanBench "
                             "(Frontier v4, archived by its publisher on 2026-12-05) joins every ranking at 10 of the 60 software-engineering "
                             "points, the other coding leaves sharing the rest in proportion. Gemini 4 Carbon has no VulcanBench row and leaves "
                             "every ranking; Frontier Leaders drops to 7 configurations, below the 8 its like-for-like workload check needs, "
                             "so that ranking's interval labels are withheld again (O187). O231: Argo-Bench joins the AI Coding Daily ranking "
                             "at 5 of the 20 general-professional-work points; Gemini 4 Neon (xhigh) has no Argo-Bench row and leaves that "
                             "ranking. Anchors re-frozen as a13."),
                 "v3.14.0": ("The 2026-12-27 re-capture under Intelligence Index v5.1.1 (anchors re-frozen as a15). The headline is still the ValueRank ranking, so rank changes against v3.13.0 are listed. E367: FrontierPhysics (54 tasks) takes CritPt v2 (hard)'s weight under a new leaf key, CritPt staying raw and unscored. E368: AutomationBench-AA v1.5 (100 tasks) replaces v1.x. E370: the GPT-6.2 Astra and GPT-6.1 Sol stub pages are listed with no AA-sourced leaf or cost, taking only Cognition's FrontierCode 2.0 supplement. E380: a ranked row whose AA cost cannot be valued at the tariff in force (E170 outcomes 3 and 4, and O94 rows from the a15 freeze) no longer counts in the clip gate, because no re-freeze can make it an anchor reference; it stays ranked with its clipped score and is disclosed with its factor to the anchor and its unclipped score, value and rank. Ranked coverage fell: ValueRank 20 of 41 ranked against 29 in v3.13.0; Frontier Leaders 5 of 41 against 8, below its 8-row floor, so its interval labels are withheld again (O187); AI Coding Daily 10 of 41 against 14. Most of the upward moves come from 11 configurations leaving the ranking: six left the cohort under O145 (Claude Haiku 5.5 (three efforts), Claude Opus 5.5, GPT-6.1 Sol (medium), GPT-6 Luna (xhigh)), and five stay one more release as listed stubs with no AA leaves (GPT-6.1 Sol, GPT-6.2 Astra (four efforts); E370); Claude Opus 5.6 and Claude Sonnet 5.6 (nine configurations, including the top of AA's Intelligence Index) and GPT-6.3 Astra are listed, not ranked, because they have no VulcanBench Frontier v4 row (O36, O230)."),
                 "v3.13.0": ("The 2026-12-17 re-capture admits Muse Ember 1.1 and re-freezes the anchors as a14. The headline is still the ValueRank ranking, so rank changes against v3.12.0 are listed; they come from the new cohort rows, the re-frozen anchors and the AI Coding Daily leaf, not from a ranking change. Muse Ember 1.1 (max) is ranked in the ValueRank and Frontier Leaders rankings and listed in AI Coding Daily (Argo-Bench has no max rung); with eight configurations Frontier Leaders' interval labels are issued again (O187); GPT-6.3 Astra (every effort) and Tencent Hy4 Flash are listed with their missing leaves. O236: the AI Coding Daily leaf follows the board's 2026-12-06 weights (80 points excluding Bug Finding and the consistency penalty, scaled to 0-100). GPT-6.3 Astra takes the O45 common-GPT routes on each ChatGPT plan; Tencent's International Token Plan tiers are listed with no admitted report, so Tencent Hy4 Flash has no Plan row. LiveBench stays on release 20261106, which was edited in place on 2026-12-16 to add five models including Muse Ember 1.1. E366: AA's category costs now price the providers' long-context band, so eleven configurations verify banded against four in-force banded records and a14 was re-frozen in place with them as references; the clip gate clears on every ranking (Claude Fable 5.2 stays valuation-basis unverified, no long rates published for it)."),
                 "v3.12.0": ("One owner decision changes every Claude Plan multiple; the ValueRank ranking is the same ranking as v3.11.0's, so rank "
                             "changes against it are listed. O235: Wokey's 2026-12-14 gateway medians (Claude Pro $205 a week, 44.42x; Claude Max 5x $785, "
                             "34.02x; Claude Max 20x $1,974, 42.77x; monthly = weekly x 52/12), corroborated by the owner's own measurement, replace "
                             "SemiAnalysis's Opus 5.5 figures as the Claude plan multiples (Opus 5.5 at the reports grade; every other Claude model, "
                             "Fable 5.1 included, as the labelled transfer). The SemiAnalysis Opus routes stay recorded and are outranked; the O218 Ultra "
                             "report route and SemiAnalysis's Fable 5.1 routes are excluded. The evidence is dated after the 2026-12-03 cutoff and admitted "
                             "by the owner's decision without moving it; no anchors are re-frozen.")}

# A history key is "v" plus major, minor and patch with no separators (v190, v3100); major and patch are one digit.
_KEY = re.compile(r"^v(\d)(\d+)(\d)$")


def slugify(model_id: str) -> str:
    return model_id.replace(".", "-")


def _label(key: str) -> str:
    major, minor, patch = _KEY.match(key).groups()
    return f"v{major}.{minor}.{patch}"


def _human(iso: str | None) -> str | None:
    if iso is None:
        return None
    day = dt.date.fromisoformat(iso)
    return f"{day:%B} {day.day}, {day.year}"


def _records(history: dict) -> list[tuple[str, dict[str, int]]]:
    keys = sorted((key for key in history if _KEY.match(key)), key=lambda key: tuple(int(part) for part in _KEY.match(key).groups()))
    return [(_label(key), history[key]) for key in keys]


def _snapshots(history: dict, current: dict) -> list[dict]:
    snapshots = [
        {"version": label, "dateIso": VERSION_DATES.get(label), "ranks": dict(ranks), "models": len(ranks), "dimensions": VERSION_DIMENSIONS.get(label)}
        for label, ranks in _records(history)
    ]
    snapshots.append(
        {
            "version": current["version"],
            "dateIso": current["dateIso"],
            # A configuration without a cost has no value score and no rank (AGENTS.md), so it is left out.
            "ranks": {model_id: ranks["api"] for model_id, ranks in current["ranks"].items() if ranks["api"] is not None},
            "models": current["modelCount"],
            "dimensions": current["dimensionCount"],
        }
    )
    return snapshots


def _summary(snapshot: dict, names: dict) -> str:
    ranks = snapshot["ranks"]
    if not ranks:
        return "No model is ranked in this release record."
    top = min(ranks, key=lambda model_id: (ranks[model_id], model_id))
    name = names.get(top, top)
    count = len(ranks)
    plural = "" if count == 1 else "s"
    if snapshot["dimensions"] is None:
        return f"{count} model{plural} ranked; {name} first."
    return f"{count} model{plural} ranked on {snapshot['dimensions']} dimensions; {name} is first on the API basis."


def build_changelog(history: dict, current: dict, names: dict) -> dict:
    snapshots = _snapshots(history, current)
    versions = []
    previous: dict[str, int] = {}
    for snapshot in snapshots:
        ranks = snapshot["ranks"]
        note = RANKING_CHANGES.get(snapshot["version"])
        if note:
            previous = {}
        note = note or RELEASE_NOTES.get(snapshot["version"])
        changes = sorted(
            (
                {"slug": slugify(model_id), "name": names.get(model_id, model_id), "from": previous[model_id], "to": rank}
                for model_id, rank in ranks.items()
                if model_id in previous and previous[model_id] != rank
            ),
            key=lambda change: (change["to"], change["name"]),
        )
        versions.append(
            {
                "version": snapshot["version"],
                "date": _human(snapshot["dateIso"]),
                "models": snapshot["models"],
                "dimensions": snapshot["dimensions"],
                "summary": _summary(snapshot, names),
                "rankChanges": changes,
                "ranks": {slugify(model_id): rank for model_id, rank in sorted(ranks.items())},
                "note": note,
                "added": sorted(slugify(model_id) for model_id in set(ranks) - set(previous)) if previous else [],
                "removed": sorted(slugify(model_id) for model_id in set(previous) - set(ranks)),
            }
        )
        previous = ranks
    return {"versions": versions[::-1]}


def model_history(history: dict, current: dict, model_id: str) -> list[dict]:
    entries = [
        {"version": label, "date": VERSION_DATES.get(label), "rank": {"api": ranks[model_id], "plan": None}}
        for label, ranks in _records(history)
        if model_id in ranks
    ]
    if model_id in current["ranks"]:
        entries.append({"version": current["version"], "date": current["dateIso"], "rank": dict(current["ranks"][model_id])})
    return entries
