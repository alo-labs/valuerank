"""Positioning copy and plan-basis caveats shared by the Markdown emitter and the site.

The wording follows the decision record and handoff of
``research/2026-10-17-value-ranking-sites-landscape/``: the uniqueness claim is
narrow, it carries its conflict-of-interest note wherever it appears, and the
plan basis is presented with the unit it measures, the failure-rate caveat beside
the API cost, the dependence on one upstream, and the reason the Plan ranking
ranks a configuration on its lowest-cost plan. ``LICENSING_STATUS`` states the owner's
position on upstream terms (owner decision O229); it is a statement of status, not legal advice.
"""

from __future__ import annotations

RESEARCH_DATE = "2026-10-17"
RESEARCH_PATH = "research/2026-10-17-value-ranking-sites-landscape/"
RESEARCH_SOURCE_COUNT = 131

CLAIM = (
    "ValueRank is the only site we found that joins per-variant benchmark quality to subscription-plan cost "
    "in one ranked figure, with an evidence grade beside every figure. The Plan ranking that carries this join is "
    "exploratory: no Value Multiple is yet identified on the basket."
)
CONFLICT_OF_INTEREST = (
    f"That claim is self-assessed: the landscape search behind it ({RESEARCH_DATE}, {RESEARCH_SOURCE_COUNT} graded sources, "
    "not repeated since) was commissioned by ValueRank's owner, and it holds only for the sites that search found. It is not a "
    "claim to be the only value ranking: the search found at least thirteen sites that rank models on API price-performance "
    "(twelve tabled, plus LM Market Cap), and two sites that maintain dated plan-allowance measurements."
)
NEIGHBOURS = (
    {
        "family": "Measured cost per task",
        "sites": "Artificial Analysis",
        "difference": "publishes intelligence against measured cost per task and the total cost to run its Index, but prices nothing on a subscription plan",
    },
    {
        "family": "List-price aggregators",
        "sites": "BenchLM and the list-price aggregators (TokenCost, Model Price Watch, CostGoat and others)",
        "difference": "divide a score by a token list price or a blended price, so their value leaders depend on the formula chosen",
    },
    {
        "family": "Plan-allowance measurers",
        "sites": "Wokey and RemakeBench",
        "difference": "measure what a subscription allowance is worth at API rates; Wokey measures allowances only, and RemakeBench "
                      "shows quality evidence beside its allowance table but publishes no ranked figure joining them",
    },
)
VALUERANK_CONTRAST = (
    "ValueRank prices the same measured SDLC basket at API rates and on each subscription plan's measured or stated allowance, "
    "pins every benchmark value to the exact configuration and date, labels every plan multiple that is transferred from another "
    "model, and shows the evidence grade beside each figure."
)
HOW_VALUERANK_DIFFERS = "; ".join(f"{item['sites']} {item['difference']}" for item in NEIGHBOURS) + ". " + VALUERANK_CONTRAST

PLAN_UNIT_CLAIM = (
    "The plan unit is API-priced usage per dollar of fee at full use of the plan. What it rests on differs by route and is "
    "printed on each: a measured capacity, observed consumption, an owner-named transfer or a published quota. The Claude "
    "figures are Wokey's gateway medians (O235), measured as the API value of a full week of mixed-model, cache-heavy gateway traffic "
    "and corroborated by the owner's own accounts; the SemiAnalysis figures (ChatGPT) were measured on agentic, cache-heavy sessions. "
    "It is not a cash saving, it is model-specific, and it can change without a price change."
)
FAILURE_RATE_CAVEAT = (
    "The API cost is Artificial Analysis' published spend to run the basket's evaluations at API rates. Its definition does not "
    "condition on success, so the cost includes failed attempts and is not a cost per successful task."
)
MAXIMUM_RULE = (
    "Each configuration is ranked once, on the plan whose selected route gives the lowest Plan cost (owner decision O219). Taking "
    "the lowest of several plan costs favors the configuration when the multiples are uncertain. For GPT-6.1 Sol the tiers of one "
    "provider differ by a few percent, less than measurements of one plan disagree; Claude Pro (44.4×), Max (34.0×) and Ultra (42.8×) differ "
    "by up to a third on Wokey's medians, whose middle halves span about 6 to 10 percent of each median; for the other GPT models "
    "ChatGPT Plus differs from the Pro tiers by up to a third, on transferred or end-user-reported multiples. Either way the choice "
    "of tier is not established by the evidence. The other plans are published beside the row. Other parties' measurements exist "
    "for only some plans, and each plan's range says how many ranked Plan rows are priced on it."
)
LICENSING_STATUS = (
    "ValueRank's owner states that ValueRank is a non-commercial endeavour for public benefit and complies with Artificial "
    "Analysis' terms (owner statement of 2026-10-18, not independently verified). Artificial Analysis' Website Terms of Use, "
    "revised 2026-09-15, grant a personal, noncommercial licence to site content, bar scraping and commercial exploitation, and "
    "require attribution for the free API; LiveBench states no data licence. A script requests Artificial Analysis' model pages "
    "and coding-agents page and reads the data embedded in them, and a browser automation reads the frontier chart's tooltips and the "
    "cost charts; no paid export or signed-in state is used, and each value links to its source. ValueRank also uses LiveBench 2.0 "
    "Overall as a quality leaf in the Frontier Leaders ranking. This is a "
    "statement of status, not legal advice."
)


def index_version(scores: dict) -> str:
    """The Intelligence Index version of the capture (scores.json ``frontierSelection.indexVersion``, e.g. ``5.0.2``);
    without a frontier capture, the version at the end of ``benchmarkVersion``."""

    return (scores.get("frontierSelection") or {}).get("indexVersion") or scores["benchmarkVersion"].rsplit(" v", 1)[-1]


def aa_dependence_note(index_version: str, observed_at: str) -> str:
    """The upstream-dependence note, naming the Intelligence Index version of the capture and its observation date."""

    from valuerank import quality as _q

    leading = _q.TRACKS[_q.DEFAULT_TRACK]
    aa_leaves = sum(1 for leaf in leading if leaf.source == "aa")
    return (
        f"The basket's API cost, {aa_leaves} of the ValueRank ranking's {len(leading)} quality leaves and the cohort itself come from one upstream, "
        f"Artificial Analysis (Intelligence Index v{index_version}), observed {observed_at}. Five of the "
        f"twelve tabled price-performance aggregators surveyed on {RESEARCH_DATE} inherit the same upstream, so agreement with them "
        "is not independent confirmation."
    )


def positioning() -> dict:
    """The positioning block rendered on the README, the methodology and the plans page."""

    return {
        "claim": CLAIM,
        "conflictOfInterest": CONFLICT_OF_INTEREST,
        "neighbours": [dict(item) for item in NEIGHBOURS],
        "contrast": VALUERANK_CONTRAST,
        "differs": HOW_VALUERANK_DIFFERS,
    }


def basis_notes(index_version: str, observed_at: str) -> dict:
    """The plan-basis caveats for one publication snapshot."""

    return {
        "aaIndexVersion": index_version,
        "observedAt": observed_at,
        "unitClaim": PLAN_UNIT_CLAIM,
        "failureRate": FAILURE_RATE_CAVEAT,
        "aaDependence": aa_dependence_note(index_version, observed_at),
        "maximumRule": MAXIMUM_RULE,
    }
