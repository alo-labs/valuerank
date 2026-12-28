"""ValueRank v3 quality: the leaf table, normalisation, coverage and the provisional rule.

Every leaf is normalised on its raw magnitude with frozen anchors (never by rank),
so a model's quality does not move when another model enters or leaves the
cohort. Missing leaves stay missing: the displayed quality is the weighted mean
of the observed leaves, and the formal bounds put each missing leaf anywhere in
its 0-100 domain (owner decision O25: the interval outputs protect the published
record, so observed leaves contribute only their reporting-precision intervals).
"""

from __future__ import annotations

import math
from contextlib import contextmanager
from dataclasses import dataclass

# Group shares of the quality score (percent); the leaf weights below sum to them.
GROUPS = {"swe": 60.0, "professional": 20.0, "reliability": 10.0, "knowledge": 10.0}
GROUP_LABELS = {
    "swe": "Software engineering",
    "professional": "General professional work",
    "reliability": "Reliability",
    "knowledge": "Long context, science & knowledge",
}
# Provisional rule thresholds (shares of total quality weight).
MIN_COVERAGE = 0.70
MIN_SWE_LEAVES = 2
MIN_SWE_WEIGHT = 0.40
REQUIRED_LEAF_WEIGHT = 20.0  # leaves at or above this nominal weight must be observed
BUG_HUNT_BUGS = 105.0
# O170 (2026-11-03, on reviewer 94, amending O163): the Bug Hunt leaf is planted plus genuine unplanted bugs fixed as a
# percentage of the live board's largest planted count plus its largest unplanted count, both taken over every run on the
# whole board and recomputed at every release, so the leaf lies on 0-100 like every other leaf. bug_hunt_scale sets the
# denominator from the board; the default before it is set is the planted count alone (fixtures).
BUG_HUNT_SCALE = {"maxPlanted": BUG_HUNT_BUGS, "maxUnplanted": 0.0, "scale": BUG_HUNT_BUGS}
MISSING_UPPER: dict = {}
AICD_POINTS = 80.0  # O236 (2026-12-17): the board's new weights -- Laravel 10 + React-TS 10 + Python 20 + Improve-Speed 20 + Edge 20 = 80 points, scaled to 0-100 (supersedes O215/O228's 90-point mix; the Bug Finding column and consistency penalty stay out)


@dataclass(frozen=True)
class Leaf:
    key: str
    label: str
    group: str
    weight: float  # percent of quality
    source: str  # "aa" (AA-run) or "independent"


# The six leaves outside software engineering (since O220), shared by every ranking.
COMMON_LEAVES = (
    # O220 (2026-12-01): GDPval-AA (5) and AA-LCR (5) are excluded for now (AA stopped publishing both for the newest
    # models, which O213/O214 had left listed but unranked). Each domain keeps its share: GDPval-AA's 5 points are split
    # over the professional leaves in proportion (GDP.pdf 5 -> 20/3, AutomationBench-AA 10 -> 40/3), and AA-LCR's 5
    # equally over the three knowledge leaves (5/3 -> 10/3 each). Their AA values stay in the raw data, unscored.
    Leaf("gdpPdf", "GDP.pdf (AA)", "professional", 20.0 / 3.0, "aa"),
    Leaf("automationBench", "AutomationBench-AA", "professional", 40.0 / 3.0, "aa"),
    # LiveBench instruction following is retired (owner decision O26): Omniscience takes the group's 10%.
    Leaf("omniscience", "AA-Omniscience v1.1", "reliability", 10.0, "aa"),
    # O136 (2026-10-30): AA Intelligence Index v5 replaced HLE, SciCode and CritPt; each slot takes its successor (SciCode's
    # goes to Terminal-Bench-Science). O220: AA-LCR's 5 points are split equally over the three. E367 (2026-12-27):
    # FrontierPhysics succeeds CritPt v2 (hard) in this slot at the same weight, under the new key; CritPt v2 stays
    # in the raw AA data, unscored.
    Leaf("hle", "HLE-Diamond", "knowledge", 10.0 / 3.0, "aa"),
    Leaf("tbScience", "Terminal-Bench-Science 0.1", "knowledge", 10.0 / 3.0, "aa"),
    Leaf("frontierPhysics", "FrontierPhysics", "knowledge", 10.0 / 3.0, "aa"),
)
# O230 (2026-12-08): VulcanBench Frontier v4, a software-engineering leaf in every ranking, read from the archived v4 board
# (archived 2026-12-05 when Frontier v5 launched; its last update 2026-11-24 stays as published). O231: Argo-Bench, a
# general-professional-work leaf in the AI Coding Daily ranking only.
VULCAN = "vulcanBench"
VULCAN_LABEL = "VulcanBench Frontier v4 (archived)"
VULCAN_WEIGHT = 10.0
ARGO = "argoBench"
# Owner decisions O53-O55 (2026-10-23): ValueRank publishes two rankings, each over the configurations with its complete
# leaf set (O36, O52). The max-effort ranking adds LiveBench 2.0 Overall (O61, 2026-10-23; O67, 2026-10-25: LiveBench's
# weighted Overall of its seven categories from the 2026-10-23 release, all needed in the SDLC, weighted no lower than any single AA leaf, tying FrontierCode) and two Vals boards, run at each vendor's top effort (both
# since dropped: Code Migration by O221, Vibe Code Bench by O225);
# the AI Coding Daily ranking adds AI Coding Daily (80 points, O236; its sixth project column and the consistency penalty excluded). O49 dropped
# DeepSWE; software engineering stays 60% of quality in both. O136: FrontierCode is version 2.0, the v5 Index's.
TRACKS = {
    # O221 (2026-12-02): Vals Code Migration v1.1 (6) leaves the max-effort ranking (Vals has not run GPT-6.2, GPT-6.1 Terra,
    # Gemini 4 Neon or Gemini 4 Carbon on it); software engineering keeps its 60%, the other leaves sharing the 6 in proportion
    # (x 60/54), so LiveBench still ties FrontierCode (O61).
    # O225 (2026-12-04): Vals Vibe Code Bench v1.1 (50/9) leaves the max-effort ranking too (owner: "drop Vibe Code Bench
    # altogether"); software engineering keeps its 60%, the other leaves sharing it in proportion again (x 54/49), so
    # LiveBench still ties FrontierCode (O61).
    # O230 (2026-12-08): VulcanBench Frontier v4 takes 10 of software engineering's 60 points in every ranking; the other
    # software-engineering leaves share the remaining 50 in proportion (x 5/6), so LiveBench still ties FrontierCode (O61).
    "max": (
        Leaf("frontierCode", "FrontierCode 2.0", "swe", 750.0 / 49.0, "aa"),
        Leaf("terminalBench", "Terminal-Bench 4.1 (AA run)", "swe", 550.0 / 49.0, "aa"),
        Leaf("bugHunt", "Bug Hunt Bench", "swe", 400.0 / 49.0, "independent"),
        Leaf("livebench2Overall", "LiveBench 2.0 Overall", "swe", 750.0 / 49.0, "independent"),
        Leaf(VULCAN, VULCAN_LABEL, "swe", VULCAN_WEIGHT, "independent"),
        *COMMON_LEAVES,
    ),
    # O231 (2026-12-08): Argo-Bench takes 5 of general professional work's 20 points in this ranking only; GDP.pdf and
    # AutomationBench-AA share the remaining 15 in proportion (x 3/4).
    "aicd": (
        Leaf("frontierCode", "FrontierCode 2.0", "swe", 17.5, "aa"),
        Leaf("terminalBench", "Terminal-Bench 4.1 (AA run)", "swe", 85.0 / 6.0, "aa"),
        Leaf("bugHunt", "Bug Hunt Bench", "swe", 10.0, "independent"),
        Leaf("aiCodingDaily", "AI Coding Daily (excl. bug finding)", "swe", 25.0 / 3.0, "independent"),
        Leaf(VULCAN, VULCAN_LABEL, "swe", VULCAN_WEIGHT, "independent"),
        Leaf("gdpPdf", "GDP.pdf (AA)", "professional", 5.0, "aa"),
        Leaf("automationBench", "AutomationBench-AA", "professional", 10.0, "aa"),
        Leaf(ARGO, "Argo-Bench v1.4.3 (TextQL)", "professional", 5.0, "independent"),
        *COMMON_LEAVES[2:],
    ),
    # O121 (2026-10-29): the ranking on the leaves AA's runs (and Bug Hunt) share across efforts, so the cheap efforts the
    # other two rankings cannot rank are compared too. Diagnostic until O226 (2026-12-04), which made it the main ValueRank
    # ranking, with labels and release gates like the others.
    "common": (
        Leaf("frontierCode", "FrontierCode 2.0", "swe", 125.0 / 6.0, "aa"),
        Leaf("terminalBench", "Terminal-Bench 4.1 (AA run)", "swe", 50.0 / 3.0, "aa"),
        Leaf("bugHunt", "Bug Hunt Bench", "swe", 12.5, "independent"),
        Leaf(VULCAN, VULCAN_LABEL, "swe", VULCAN_WEIGHT, "independent"),
        *COMMON_LEAVES,
    ),
}
TRACKS = {key: TRACKS[key] for key in ("common", "max", "aicd")}  # O226: the ValueRank ranking first
# O226 (2026-12-04): the common-leaf ranking becomes the main ranking, named the ValueRank ranking, with full status (labels
# and release checks; O121's diagnostic rules are retired); the max-effort ranking, whose rows are no longer all at top effort
# (O225), is renamed the Frontier Leaders ranking; the AI Coding Daily ranking is the third. The track keys stay as they were.
TRACK_LABELS = {"common": "ValueRank ranking", "max": "Frontier Leaders ranking", "aicd": "AI Coding Daily ranking"}
TRACK_NAMES = {"common": "ValueRank ranking", "max": "Frontier Leaders ranking", "aicd": "AI Coding Daily ranking"}  # in a sentence
TRACK_SHORT = {"common": "ValueRank", "max": "Frontier Leaders", "aicd": "AI Coding Daily"}  # O226: tab labels
DEFAULT_TRACK = "common"  # O226: the ValueRank ranking leads (O54's max-effort lead retired)
# O226: file names and anchor-version suffixes keep the pre-O226 default (the max-effort ranking, now Frontier Leaders) as the
# unsuffixed track, so no anchor object is renamed or re-versioned by the change of lead.
FILE_TRACK = "max"
# O122 (2026-10-29): the software-engineering group keeps its 60% (LiveBench 2.0 Overall counts as SDLC work, O61), and
# each ranking prints its coding-specific share beside it: every software-engineering leaf except LiveBench, plus
# LiveBench's weight times the share its Coding and Long Agentic categories carry in its own Overall (release weights, O67).
LIVEBENCH = "livebench2Overall"
LIVEBENCH_CATEGORY_WEIGHTS = {"long_agentic": 2.0, "reasoning": 1.0, "coding": 1.5, "browser": 1.0, "data_analysis": 1.0, "research": 1.0, "design": 1.5}
LIVEBENCH_CODING_CATEGORIES = ("long_agentic", "coding")


def coding_specific_share(leaves) -> float:
    """O122: the percent of quality on coding-specific evidence (LiveBench decomposed by its own category weights)."""

    coding = sum(LIVEBENCH_CATEGORY_WEIGHTS[key] for key in LIVEBENCH_CODING_CATEGORIES) / sum(LIVEBENCH_CATEGORY_WEIGHTS.values())
    return sum(leaf.weight * (coding if leaf.key == LIVEBENCH else 1.0) for leaf in leaves if leaf.group == "swe")


# O226 retired O121's diagnostic ranking: every ranking earns labels and can hold the release, the ValueRank ranking first.
LEADING_TRACKS = (DEFAULT_TRACK, *(track for track in TRACKS if track != DEFAULT_TRACK))
# Every leaf of every ranking, for labels and domains.
ALL_LEAVES = {leaf.key: leaf for track in TRACKS.values() for leaf in track}
# O220: leaves no ranking scores any more, labelled where earlier evidence about them is still published (the leaf-search log).
RETIRED_LEAF_LABELS = {"gdpval": "GDPval-AA v2.1 (excluded, O220)", "lcr": "AA-LCR v1.1 (excluded, O220)",
                       "codeMigration": "Code Migration v1.1 (Vals) (excluded, O221)",
                       "vibeCode": "Vibe Code Bench v1.1 (Vals) (excluded, O225)"}

# The active ranking's leaves; every scoring function reads these, and ``active_track`` switches them.
TRACK = DEFAULT_TRACK
LEAVES = TRACKS[TRACK]
LEAF_BY_KEY = {leaf.key: leaf for leaf in LEAVES}


@contextmanager
def active_track(track: str):
    """Score inside one ranking: the module's leaf table is that ranking's for the duration of the block."""

    global TRACK, LEAVES, LEAF_BY_KEY
    previous = TRACK
    TRACK, LEAVES, LEAF_BY_KEY = track, TRACKS[track], {leaf.key: leaf for leaf in TRACKS[track]}
    try:
        yield TRACKS[track]
    finally:
        TRACK, LEAVES, LEAF_BY_KEY = previous, TRACKS[previous], {leaf.key: leaf for leaf in TRACKS[previous]}


@dataclass(frozen=True)
class Observation:
    """A published leaf value on its z scale with its reporting-precision half-width."""

    z: float
    half_width: float = 0.0
    upper: float = 100.0  # every leaf, Bug Hunt included since O170, lies on 0-100

    @property
    def low(self) -> float:
        return max(0.0, self.z - self.half_width)

    @property
    def high(self) -> float:
        return min(self.upper, self.z + self.half_width)


def clip(value: float, low: float = 0.0, high: float = 100.0) -> float:
    return max(low, min(high, value))


def percent_z(value: float, half_width_pct: float = 0.0) -> Observation:
    """A 0-100 percentage on anchors 0 and 100."""

    return Observation(clip(value), half_width_pct)


def fraction_z(value: float, half_width: float = 0.0) -> Observation:
    """A 0-1 fraction on anchors 0 and 100%."""

    return Observation(clip(100.0 * value), 100.0 * half_width)


def aicd_z(points: float) -> Observation:
    """AI Coding Daily points out of 80 at the board's new weights (O236; Bug Finding column and consistency penalty excluded), on anchors 0 and 80."""

    return Observation(clip(100.0 * points / AICD_POINTS))


def bug_hunt_scale(rows: list[dict]) -> dict:
    """O170: the live board's largest planted and largest unplanted counts over every run, and their sum, the leaf's
    denominator; it becomes the release's scale."""

    planted = max(row["fixedOf105"] for row in rows)
    unplanted = max(row.get("extras") or 0.0 for row in rows)
    # Reviewer 96: the runs that set each maximum are published, so a scale move names its source.
    setters = lambda key, value: sorted(f"{row.get('model')} / {row.get('harness')}" for row in rows if (row.get(key) or 0.0) == value)
    BUG_HUNT_SCALE.update({"maxPlanted": planted, "maxUnplanted": unplanted, "scale": planted + unplanted,
                           "maxPlantedRuns": setters("fixedOf105", planted), "maxUnplantedRuns": setters("extras", unplanted)})
    return dict(BUG_HUNT_SCALE)


def bug_hunt_z(bugs_found: float, half_width_bugs: float = 0.0) -> Observation:
    """O170: planted plus genuine unplanted bugs fixed as a percentage of the board's largest planted plus largest
    unplanted counts (O163's count, rescaled to 0-100)."""

    scale = BUG_HUNT_SCALE["scale"]
    return Observation(clip(100.0 * bugs_found / scale), 100.0 * half_width_bugs / scale)


def omniscience_index_z(index: float) -> Observation:
    """Owner decision O28: z = (I + 100) / 2 for AA's Omniscience Index I in [-100, 100] (monotone in outcomes)."""

    return Observation(clip((index + 100.0) / 2.0))


def omniscience_index_from_rates(accuracy: float, hallucination_rate: float | None) -> float:
    """I = 100 [A - h (1 - A)] from AA's accuracy and conditional hallucination rate (fractions): the reconciliation check.
    Reviewer 99: with every question correct (A = 1) h is undefined (0/0), and I = 100 directly."""

    if accuracy == 1.0:
        return 100.0
    return 100.0 * (accuracy - hallucination_rate * (1.0 - accuracy))


def omniscience_from_counts(correct: int, partial: int, incorrect: int, abstained: int) -> tuple[float, float]:
    """(I, z) from AA's counts: I = 100 (correct - incorrect) / all questions; partial answers and abstentions count zero."""

    index = 100.0 * (correct - incorrect) / (correct + partial + incorrect + abstained)
    return index, omniscience_index_z(index).z


@dataclass(frozen=True)
class QualitySummary:
    observations: dict
    coverage: float  # observed share of total quality weight, 0-1
    displayed: float | None  # observed-only quality, 0-100
    lower: float  # formal bound with missing leaves at 0 and observed leaves at their low ends
    upper: float  # formal bound with missing leaves at 100 and observed leaves at their high ends
    provisional: bool
    provisional_reasons: tuple
    swe_leaves: int
    swe_weight: float  # observed SWE share of total quality weight, 0-1


def summarize(observations: dict) -> QualitySummary:
    """Coverage, displayed quality, formal bounds and the provisional rule for one row."""

    unknown = set(observations) - set(LEAF_BY_KEY)
    if unknown:
        raise ValueError(f"unknown quality leaves: {', '.join(sorted(unknown))}")
    observed = [leaf for leaf in LEAVES if leaf.key in observations]
    coverage = sum(leaf.weight for leaf in observed) / 100.0
    weighted = sum(leaf.weight * observations[leaf.key].z for leaf in observed)
    displayed = weighted / (100.0 * coverage) if coverage else None
    lower = sum(leaf.weight * observations[leaf.key].low for leaf in observed) / 100.0
    # A missing leaf is bounded by 100 (O170 put Bug Hunt back on 0-100, retiring E302's 210 bound).
    upper = (sum(leaf.weight * observations[leaf.key].high for leaf in observed)
             + sum(leaf.weight * MISSING_UPPER.get(leaf.key, 100.0) for leaf in LEAVES if leaf.key not in observations)) / 100.0
    swe = [leaf for leaf in observed if leaf.group == "swe"]
    swe_weight = sum(leaf.weight for leaf in swe) / 100.0
    reasons = []
    if coverage < MIN_COVERAGE - 1e-12:
        reasons.append(f"coverage {coverage:.0%} below {MIN_COVERAGE:.0%}")
    if len(swe) < MIN_SWE_LEAVES:
        reasons.append(f"{len(swe)} SWE leaves observed (need {MIN_SWE_LEAVES})")
    if swe_weight < MIN_SWE_WEIGHT - 1e-12:
        reasons.append(f"observed SWE weight {swe_weight:.0%} below {MIN_SWE_WEIGHT:.0%}")
    for leaf in LEAVES:
        if leaf.weight >= REQUIRED_LEAF_WEIGHT and leaf.key not in observations:
            reasons.append(f"{leaf.label} missing")
    return QualitySummary(
        observations=dict(observations),
        coverage=coverage,
        displayed=displayed,
        lower=lower,
        upper=upper,
        provisional=bool(reasons),
        provisional_reasons=tuple(reasons),
        swe_leaves=len(swe),
        swe_weight=swe_weight,
    )


def composite(values: dict) -> float:
    """Full-composite quality for one state: every leaf must have a value (observed or a missing-leaf draw)."""

    missing = [leaf.key for leaf in LEAVES if leaf.key not in values]
    if missing:
        raise ValueError(f"full composite needs every leaf; missing: {', '.join(missing)}")
    return sum(leaf.weight * values[leaf.key] for leaf in LEAVES) / 100.0


# E110: each leaf's documented raw domain (unit, low, high); a value outside it is a data-validation error.
LEAF_DOMAINS = {
    "bugHunt": ("bugs fixed, planted plus unplanted (O163, O170)", 0.0, math.inf),
    "frontierCode": ("fraction", 0.0, 1.0),
    "terminalBench": ("percent", 0.0, 100.0),
    "gdpPdf": ("fraction", 0.0, 1.0),
    "automationBench": ("fraction", 0.0, 1.0),
    "omniscience": ("AA Omniscience Index", -100.0, 100.0),
    "hle": ("fraction", 0.0, 1.0),
    "tbScience": ("fraction", 0.0, 1.0),
    "frontierPhysics": ("fraction", 0.0, 1.0),
    "livebench2Overall": ("percent", 0.0, 100.0),
    "aiCodingDaily": ("points of 80", 0.0, AICD_POINTS),
    "vulcanBench": ("percent", 0.0, 100.0),
    "argoBench": ("percent", 0.0, 100.0),
}


def unclipped_z(key: str, raw) -> float:
    """The leaf's z before clipping to 0-100 (the value kept in the data release)."""

    if key == "omniscience":
        return (raw + 100.0) / 2.0
    if key == "bugHunt":
        return 100.0 * raw / BUG_HUNT_SCALE["scale"]
    if key == "aiCodingDaily":
        return 100.0 * raw / AICD_POINTS
    return raw if LEAF_DOMAINS[key][0] == "percent" else 100.0 * raw


def clip_audit(key: str, raw) -> dict:
    """E110: domain validity, anchor position, clipping amount, affected weight and action for one observation."""

    unit, low, high = LEAF_DOMAINS[key]
    valid = isinstance(raw, (int, float)) and not isinstance(raw, bool) and math.isfinite(raw) and low <= raw <= high
    z = unclipped_z(key, raw) if valid else None
    ceiling = 100.0
    position = None if z is None else "below" if z < 0.0 else "above" if z > ceiling else "inside"
    if not valid:
        action = "reject: outside the metric's documented domain"
    else:
        action = "none" if position == "inside" else "disclose saturation"
    return {
        "leaf": key,
        "raw": raw,
        "unit": unit,
        "domainValid": valid,
        "anchorPosition": position,
        "unclippedZ": z,
        "clippingAmount": None if z is None else z - clip(z, 0.0, ceiling),
        "weight": LEAF_BY_KEY[key].weight if key in LEAF_BY_KEY else ALL_LEAVES[key].weight,
        "action": action,
    }


def source_shares() -> dict:
    """Share of nominal quality weight by data source (AA-run vs independent)."""

    shares: dict[str, float] = {}
    for leaf in LEAVES:
        shares[leaf.source] = shares.get(leaf.source, 0.0) + leaf.weight / 100.0
    return shares
