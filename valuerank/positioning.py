"""Positioning copy and plan-basis caveats shared by the Markdown emitter and the site.

The wording follows the decision record and handoff of
``research/2026-10-17-value-ranking-sites-landscape/``: the uniqueness claim is
narrow, it carries its conflict-of-interest note wherever it appears, and the
plan basis is presented with the unit it measures, the failure-rate caveat beside
the API cost, the dependence on one upstream, and the reason the Plan ranking
takes a configuration's most favourable plan tier rather than a median of
competing measurements. ``LICENSING_STATUS`` states the open reuse-terms check
recorded in ``AGENTS.md``; it is a statement of status, not legal advice.
"""

from __future__ import annotations

RESEARCH_DATE = "2026-10-17"
RESEARCH_PATH = "research/2026-10-17-value-ranking-sites-landscape/"
RESEARCH_SOURCE_COUNT = 131

CLAIM = (
    "ValueRank is the only site we found that joins per-variant benchmark quality to subscription-plan cost "
    "in one ranked figure, with every number graded as measured, claimed, estimated or assumed."
)
CONFLICT_OF_INTEREST = (
    f"That claim is self-assessed: the landscape search behind it ({RESEARCH_DATE}, {RESEARCH_SOURCE_COUNT} graded sources) "
    "was commissioned by ValueRank's owner, and it holds only for the sites that search found. It is not a claim to be "
    "the only value ranking; at least thirteen sites rank models on API price-performance and two publish measured plan allowances."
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
        "difference": "measure what a subscription allowance is worth at API rates, but do not join it to a model-level quality figure",
    },
)
VALUERANK_CONTRAST = (
    "ValueRank prices the same measured SDLC basket at API rates and on each subscription plan's measured or stated allowance, "
    "keeps every value pinned to the exact model configuration and date, and shows the evidence grade beside it."
)
HOW_VALUERANK_DIFFERS = "; ".join(f"{item['sites']} {item['difference']}" for item in NEIGHBOURS) + ". " + VALUERANK_CONTRAST

PLAN_UNIT_CLAIM = (
    "The plan unit is an API-equivalent allowance at list rates, measured on a cache-heavy workload and taken at full utilisation. "
    "It is not a cash saving, it is model-specific, and it can change without a price change."
)
FAILURE_RATE_CAVEAT = (
    "The API cost is Artificial Analysis' published spend to run the basket's evaluations at API rates. It covers every attempt, "
    "failed ones included, and is not divided by the number of successes; LiveBench's cost per successful task is a different unit."
)
MAXIMUM_RULE = (
    "Each configuration is ranked once, on its single most favourable plan tier (owner decision O219), with that plan's route chosen "
    "by the official comparator. The choice is between plan tiers, each carrying one admitted measurement, not between competing "
    "estimates of one plan, so taking the most favourable tier does not average noisy estimates upward. Independent measurements of "
    "one plan disagree by up to 1.7 times, so the measured range is published beside the route, and a route's plan cost moves by the "
    "same factor as its multiple. A median of competing measurements is not used because the eligible routes are not repeated "
    "measurements of one quantity."
)
LICENSING_STATUS = (
    "Open licensing check. Artificial Analysis' Website Terms of Use, revised 2026-09-15, grant a personal, noncommercial licence "
    "to site content, bar scraping and commercial exploitation, and require attribution for the free API; LiveBench states no data "
    "licence. Whether ValueRank's publication of Artificial Analysis cost and Index figures falls under those terms is unresolved. "
    "Confirming it with Artificial Analysis, and asking LiveBench for its data licence, is recorded in AGENTS.md as a required "
    "action before any commercial framing of the site. This is a statement of status, not legal advice."
)


def aa_dependence_note(index_version: str, observed_at: str) -> str:
    """The upstream-dependence note, naming the Index version and snapshot date of this publication."""

    return (
        f"Every API cost and Intelligence Index value comes from one upstream, Artificial Analysis ({index_version} and its "
        f"Coding Agent Index), snapshot observed {observed_at}. Five of the twelve price-performance aggregators surveyed on "
        f"{RESEARCH_DATE} inherit the same upstream, so agreement with them is not independent confirmation."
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
