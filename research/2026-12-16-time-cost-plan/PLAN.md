# Plan: add a time cost to ValueRank's cost

Status: **draft for owner approval** (2026-12-16). Nothing in the build, data or site changes until Shafqat approves it.
Owner ask (2026-12-16 15:52 UTC): use the time benchmarks take as a proxy for one average time per task for each
model-effort pair, and add a money proxy of that time to the monetary cost.

Evidence in this folder: `simulate.py` (illustrative re-scoring from the published data) and `simulation.md` (its output).

## 1. Smallest user-visible result and how to verify it

**Result.** Every ranked row on the live site shows, beside its money cost, a time per task, a time cost and a total cost,
and all three rankings (API and Plan bases) are scored on the total cost. The methodology page states the method, the
rate and the sources.

**Verification.**
- Tests written first (TDD) fail for the intended reason, then pass: the time field is captured, the time cost is
  `rate x seconds per task x basket tasks / 3600`, the Plan basis adds time cost after dividing money by the Value Multiple
  (never dividing time), a row without a time follows the missing-time rule, and the anchors are re-frozen.
- The release's dual run publishes the old and new rankings side by side (O12/O120 re-freeze).
- On the live site, the table columns and the methodology text are read back from the built-in browser, and one row's
  total is recomputed by hand from the published inputs.

## 2. Which benchmarks publish usable timing data

| Source | What it publishes | Coverage of the 28 ranked rows | Fit |
|---|---|---|---|
| AA Intelligence Index (model pages, `intelligenceIndexTimePerTask`) | Mean wall-clock seconds per task, Index-weighted over its nine evaluations (same weighting as AA's `intelligenceIndexCostPerTask`, which we verified: weighted cost per task 0.0051 vs unweighted 0.0018 for GPT-6 Luna low). Already present in our 2026-12-03 capture, not yet used by the build. | **28 of 28** | Same AA runs whose cost forms the SDLC basket. Best fit. |
| AA Coding Agent Index | "Cost, token usage and execution time per task" in vendor agents (noted in earlier research). Our capture keeps cost only. | 15 of 28 (not admitted to the basket) | Agentic, closer to daily coding; partial coverage. |
| VulcanBench Frontier v4 (`mean_minutes`) | Mean minutes per task in the vendor harness (Claude Code, Codex, Antigravity). | **28 of 28** (it is a required leaf) | Agentic; long tasks; timeouts included. |
| Bug Hunt Bench | Board rows carry cost, not time, in our extract (`data/bug_hunt_board.json`); an older file has `wallMinutes` for 6 models. | Unknown; to check upstream | Cross-check only. |
| FrontierCode (Cognition `duration_min`) | Per-model durations, but for FrontierCode 1.1, which ended with O136. | Stale | Not usable. |
| LiveBench, Argo-Bench, AI Coding Daily, Terminal-Bench (AA run) | No per-configuration time in our captures. | None | Not usable. |

AA's and VulcanBench's times agree only loosely (Spearman 0.44 over the 28 rows). Small models in agent harnesses
run much longer on VulcanBench than AA suggests (GPT-6 Luna low: 30 s on AA, 5.6 min on VulcanBench), because they
loop or hit timeouts; frontier models are close to AA's figure (VulcanBench seconds / AA seconds, median 0.95).

## 3. One average time per task per model-effort pair

**Recommended: AA's Intelligence Index time per task, as published, for the exact configuration.** It covers every
ranked row, comes from one harness and one capture, and is measured on the same runs that ValueRank already prices,
so the time and money of a row describe one execution. It is captured with the AA pages at the release cutoff (O65), so
no new freshness rule is needed.

Cross-benchmark normalisation (used only as a published sensitivity, and to fill a missing AA time; see section 4):
fit `ln t[c,b] = a[c] + d[b]` over every source b with a time for configuration c, with AA as the reference
(`d[AA] = 0`), so `a[c]` is in AA-equivalent seconds. With two sources this reduces to: scale each source by its cohort
median ratio to AA, then take the geometric mean. The simulation shows a blended time moves ranks by at most about two
places against AA alone. The owner can instead choose the blend as the scored time (decision card).

No time moves across efforts or model versions (project rule).

## 4. Pairs with no timing data

Today none of the 28 ranked rows lacks an AA time. For a future row:
1. AA time for the exact configuration, else
2. the normalised time from the other sources for the exact configuration (flagged "time from <source>, normalised"), else
3. the **slowest** time per task among the ranking's rows (flagged "time not measured"), so a missing time never makes a
   row look cheaper; the row earns no label until a measured time exists.

## 5. Turning time into money and adding it to cost

Units match the existing cost, which is USD per workload pass (`valuerank/anchors.py`):

- `TimeCostUsd = R x t x N / 3600`, where `t` is seconds per task (section 3), `N` the workload's task count (1,116 today:
  the six AA Index SDLC evaluations; it grows if the Coding Agent Index is admitted) and `R` the **time rate** in USD per
  hour, one owner-set constant beside `COST_WEIGHT_PCT` in `valuerank/plan_costs.py`.
- **API basis:** `Cost = BasketApiCost + TimeCostUsd`.
- **Plan basis:** `Cost = BasketApiCost / ValueMultiple + TimeCostUsd`. A subscription buys tokens, not time, so the time
  cost is never divided by the multiple.
- Cost keeps its fixed 25% weight (owner, 2026-10-19, `COST_WEIGHT_PCT`); quality keeps 75%. The log-scale score and the
  O12 anchors work unchanged on the total.

**The rate is the main choice.** AA's times are long once multiplied over the basket: GPT-6.2 Astra (xhigh) takes about
189 hours of wall clock for one basket pass. Time therefore equals the money cost at only a few dollars an hour on the
API basis (median break-even about $5/h) and well under $1/h on the Plan basis. At any rate from $10/h up, the time cost
is most of the total, and ranks barely change between $10 and $100 an hour (simulation). The rate mainly sets the
dollar figures shown; the ranking effect saturates.

Recommended default: **$25 per hour**, presented as the cost of a developer's attention while an agent runs (a share
of a loaded developer hour, not a full one, because work runs alongside it). It is an owner assumption, labelled as
such, with a published sensitivity table at $0, $10, $25, $50 and $100 an hour. The wage reference used to justify it
(a current BLS or survey figure) is sourced at implementation.

## 6. Effect on the Value Multiple and the rankings

- **Value Multiple:** unchanged in definition and value (it is an allowance ratio). What falls is the plan's effective
  advantage, `(API cost + time) / (Plan cost + time)`, which the site will print as a diagnostic: at $25/h it drops from
  10.8x to 1.4x for GPT-6.2 Astra (xhigh), from 57x to 2.0x for Claude Fable 5.2 (max) and to about 1.03x for the cheap
  fast rows. Plans still win on money, but time now dominates both bases.
- **Rankings (ValueRank ranking, $25/h, AA time, simulation with re-padded anchors):** top three API become GPT-6.2 Astra
  (high), Astra (xhigh), Astra (medium) (Astra medium 6 -> 3); GPT-6.2 Sol (medium) 8 -> 4; slow, cheap rows fall:
  GPT-6.2 Sol (max) 3 -> 8, GPT-6.1 Sol (max) 9 -> 14, GPT-6.1 Sol (medium) 13 -> 17. The Plan basis moves the same way
  and ends close to the API order, since time is most of both. Frontier Leaders: GPT-6.1 Sol (max) 2 -> 4; Opus 5.5 Plan
  4 -> 6. AI Coding Daily: GPT-6.2 Astra (high) leads at $25/h. Full tables: `simulation.md`.
- **Anchors and gates:** total costs sit on a different, narrower range, so the release needs an O12 versioned re-freeze
  of every ranking's anchors with a dual run; the clip gate, intervals, scenario shares, cheapest-at-bar companions and
  the Pareto/frontier charts all switch to the total cost. The Bug Hunt ranking (a board view) is unchanged.
- **Noise:** AA publishes no spread for time per task; the interval outputs treat it as exact and say so.

## 7. Disclosure on the site

- Ranking tables: new columns "Time per task", "Time cost" and "Total cost" beside the money cost, with the rate in the
  column header; the Plan table also shows the effective plan advantage.
- Methodology page and `methodology.md`: a "Time cost" section with the formula, the rate and why, the source (AA
  Intelligence Index time per task: Index-weighted mean wall-clock seconds on AA's chosen API endpoints, so it includes
  the provider's serving speed and any queueing AA met), the missing-time rule, and the sensitivity table.
- Caveats stated plainly: AA measures through API endpoints, not the plan apps, so plan users' real speed (priority
  tiers, fast modes, rate-limit waits) can differ; the basket task count stands in for the time of exactly those tasks.
- The owner decision is recorded in `AGENTS.md` and the decision ledger under the next free owner-decision number, with the rate.

## 8. Implementation steps (after approval)

1. Tests first: capture keeps `intelligenceIndexTimePerTask`; time cost formula; Plan basis adds undivided time; missing-time
   rule; output fields in `data/scores.json`; site columns.
2. Capture and metrics: keep the field in `valuerank/capture_aa.py` / `build_aa_metrics.py`; optionally add the Coding Agent
   Index time per task and VulcanBench minutes for the cross-check.
3. Scoring: `TIME_RATE_USD_PER_HOUR` in `valuerank/plan_costs.py`; workload task count from `valuerank/basket.py`; total cost
   in `valuerank/value_v3.py` and `build_scores.py`; diagnostics (effective plan advantage, sensitivity).
4. Re-freeze anchors (O12) with the dual run, following `research/2026-12-08-adopt-vulcan-argo/refreeze.py`.
5. Site and docs: table columns, methodology section, `docs/site-data-contract.md`.
6. Testing: CI runs on GitHub from the pushed branch; any heavy pre-CI testing (full suites, coverage) runs in a Claude
   cloud session on the Claude ladders, and only light checks run on the Mac (project instructions, 2026-12-16).
7. Release per `docs/refresh-and-release.md`: merge once CI is green, green CI on main, tag and GitHub release from the
   Mac, changelog, live check.

## 9. Open choices for the owner

1. **Time rate** (recommended $25/h; alternatives $10, $50, $100).
2. **Scored time** (recommended AA Index time only; alternative the AA + VulcanBench normalised blend).
