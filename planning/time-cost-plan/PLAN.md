# Plan: count the time a model takes in ValueRank's cost

Status: **approved by the owner** (2026-12-16 17:35 UTC: money 15 / time 10, configurable on the website; AA +
VulcanBench blend). Revision 4. Planning only: not to be implemented now (owner, 2026-12-16 17:36 UTC).
Owner ask (2026-12-16 15:52 UTC): use the time benchmarks take as a proxy for one average time per task for each
model-effort pair, and add a money proxy of that time to the monetary cost.

Evidence in this folder: `simulate.py` (illustrative re-scoring from the published data) and `simulation.md` (its output).
The simulation re-pads anchors over each ranking's rows (lowest / 2, highest x 2) instead of using the frozen anchors, so
its "today" ranks can differ slightly from the live site.

## 1. Smallest user-visible result and how to verify it

**Result.** Every ranked row on the live site shows a time per task and a basket time beside its money cost. All three
rankings (API and Plan bases) score cost with time included, by the method the owner picks below. The methodology page
states the method, the sources and their limits.

**Verification.**
- Tests are written first (TDD) and fail for the intended reason, then pass. They cover: the time fields captured, the
  normalisation constants and time anchors frozen, the basket hours, the chosen cost formula on both bases, the
  missing-time rule, the output fields in `data/scores.json` and the site columns.
- The release's dual run (O12/O120 re-freeze) publishes the old and new rankings side by side.
- On the live site, the columns and methodology text are read back in the built-in browser, and one row is recomputed by
  hand from the published inputs.

## 2. What timing data exists

| Source | What the number is | Ranked rows covered | Use |
|---|---|---|---|
| AA Intelligence Index, `intelligenceIndexTimePerTask` (model pages; already in our 2026-12-03 capture but unused) | **Derived, not timed.** In all 28 rows it equals AA's Index-weighted output tokens per task divided by the first-party endpoint's headline output speed, to machine precision. It leaves out time to first token, input processing, tool execution, turns and queueing. | 28 of 28 | Generation-time proxy. |
| VulcanBench Frontier v4, `mean_minutes` | **Measured wall clock** per task in the vendor harness (Claude Code, Codex, Antigravity): 23 tasks per row. Timeouts are included, so long runs are cut off at the cap. | 28 of 28 (a required leaf) | The only measured elapsed time we hold. |
| AA Coding Agent Index | AA reports "execution time per task" for agent runs, but our capture keeps cost only. Whether it is timed or derived is unverified. | 15 of 28 | Add once captured and verified, if it reaches the two-thirds admission bar. |
| Bug Hunt Bench | No time in our extract; check the upstream results repo at implementation. | Unknown | Cross-check only. |
| FrontierCode 1.1 (Cognition `duration_min`) | Retired version (O136). | Stale | Not used. |
| LiveBench, Argo-Bench, AI Coding Daily | No per-configuration time. | None | Not used. |

AA's and VulcanBench's times agree only loosely (Spearman 0.44; per-row ratios from 0.41 to 11). Small models run far
longer in agent harnesses than AA's figure implies (GPT-6 Luna low: 30 s derived on AA, 5.6 min measured on
VulcanBench), because they loop or time out. Even among the frontier rows the VulcanBench/AA ratio runs from 0.41 to 1.48
(the all-row median is 0.95).

## 3. One average time per task per model-effort pair

**Recommended: a blend of the two full-coverage sources.**
- Each source's seconds per task are rescaled to the AA scale by one constant per source, `k[b]`: the median of source
  time over AA time across every ranked configuration (all rankings together). It is frozen at each re-freeze, so one
  model's entry never moves another's time, and a configuration has the same time on every tab.
- The blend is the geometric mean of the rescaled times.
- It adds a measured elapsed time, so looping and tool time count.
- It also limits double counting. AA's derived time is output tokens divided by speed, and the basket hours (below) scale
  with the basket's money cost, so AA-only time tracks money closely (correlation of log money with log hours 0.91 on the
  API basis, 0.82 on Plan). With the blend it is 0.60 and 0.42. This is the main reason to prefer the blend.

The time sources are fixed per ranking, as the leaves are (O52). A row with only one of them earns no label (section 4).
Moving the VulcanBench leaf to v5, which runs top effort only, needs its own owner decision and a re-freeze.

The owner can choose an alternative instead:
- AA's derived time only. It is the simplest, but it rewards fast serving and short outputs, never sees tool loops and
  largely repeats the money cost.
- VulcanBench only. It is measured, but it covers 23 tasks per row and the v4 board is archived.

No time moves across efforts or model versions (project rule).

**Basket time.** `BasketHours = t x N_eff / 3600`, where `N_eff = published BasketApiCost / AA Index cost per task` is the
number of Index-weighted average tasks the basket's cost represents (never the O94 or O123 stressed cost).
- Time and cost share AA's Index weighting, so this is the consistent scaling: 660 to 1,554 tasks per row, median 803.
- It also handles O17 subset rows, because it scales with the subset's own cost.
- The plain 1,116 basket tasks would be wrong by -28% to +69% per row.

## 4. Pairs with no timing data

Today every ranked row has both sources. For a future row:
1. One source missing: use the other, rescaled by its frozen `k[b]`, flagged "time from one source". The row earns no
   label, because one source is not comparable with the blend.
2. No time at all: the row competes over the frozen time range of its ranking's anchors (the O94 pattern). It is scored at
   the slow end, earns no label and is never an anchor reference until a time exists. The range is frozen, so no other
   row's entry changes it. This **amends** the rule that a configuration without a cost gets no value score; it is listed
   for the owner's decision in section 9.

## 5. How time enters cost: the main choice

**Adding dollars makes time most of the cost.** Benchmark time is long once it is multiplied over the basket: GPT-6.2
Astra (xhigh) takes about 107 hours per basket pass with the blend (140 with AA time only). On the API basis, time is
the median row's larger cost part above about $5 an hour with the blend ($6 with AA only). On the Plan basis, plan money
is tiny (a median 1.7% of the total at $25/h with the blend), so the Value Multiple stops mattering: with time added at
$5/h, dropping plan money entirely moves Plan ranks by at most one or two places, and at $25/h by none.

**Recommended: time as its own part of the cost score.**
- Cost keeps its fixed 25% of value (owner, 2026-10-19), split into money and time, each log-scaled against its own frozen
  anchors and clip-gated on its own range.
- The weights' nominal shares are not the trade-off, because the ranges differ: money spans about 2,460x on the
  ValueRank API basis and 547x on Plan, blended time only 11x. The table shows what one doubling costs in value points.

| Ranking, basis | Today: money doubling | 15/10: money | 15/10: time | 20/5: money | 20/5: time | Value Multiple reach today / 15/10 / 20/5 |
|---|---|---|---|---|---|---|
| ValueRank, API | 1.88 | 1.13 | 1.83 | 1.51 | 0.91 | - |
| ValueRank, Plan | 2.25 | 1.35 | 1.83 | 1.80 | 0.91 | 9 / 6 / 7 |
| Frontier Leaders, API | 3.65 | 2.19 | 2.53 | 2.92 | 1.26 | - |
| Frontier Leaders, Plan | 5.49 | 3.30 | 2.53 | 4.39 | 1.26 | 5 / 3 / 4 |
| AI Coding Daily, API | 3.04 | 1.82 | 2.34 | 2.43 | 1.17 | - |
| AI Coding Daily, Plan | 2.72 | 1.63 | 2.34 | 2.18 | 1.17 | 3 / 2 / 2 |

"Value Multiple reach" is the largest Plan rank move when plan money is dropped from the score. It shows how much the plan
evidence still moves the Plan ranking.

- **15/10 (recommended):** a doubling of time costs a little more than a doubling of money on most rankings. That matches
  the finding above that time outweighs token money at any rate over about $5 an hour. The Value Multiple keeps about
  two-thirds of its reach.
- **20/5:** time counts about half as much as money per doubling, and the Value Multiple keeps more of its reach.
- A dollar figure for time is still published at a stated rate, for reading only.

**Alternative, exactly as asked: add `rate x BasketHours` to the money cost.**
- Formulas: `API cost = BasketApiCost + time$`, and `Plan cost = BasketApiCost / ValueMultiple + time$`. The time cost is
  never divided by the multiple.
- The rate is a money-to-time exchange rate, not a wage: an agent running in the background does not take 107 attended
  hours.
- On the API basis ranks keep moving, by up to 3 places, between $10, $25 and $50 an hour. The Plan basis saturates above
  about $5.
- The sensitivity table would show $2, $5, $10, $25 and $50 an hour, and the site would print the plan's effective
  advantage, `(API cost + time$) / (Plan cost + time$)`. For example, at $25/h, Astra (xhigh) drops from 10.8x to 1.7x
  with the blend (1.5x with AA time).

## 6. Effect on the rankings (recommended option; full tables in `simulation.md`)

- **ValueRank, API:** GPT-6.2 Astra (high) moves 2 -> 1 and Astra (medium) 6 -> 3, and GPT-6.2 Sol (medium) moves 8 -> 5.
  Slow rows fall: GPT-6.2 Sol (max) 3 -> 7, GPT-6.1 Sol (medium) 13 -> 17. No row moves more than four places.
- **ValueRank, Plan:** Astra (medium) 9 -> 3, Sol (max) 3 -> 7, Opus 5.5 16 -> 18. The largest move is six places.
- **Frontier Leaders and AI Coding Daily:** moves of up to two or three places. In AI Coding Daily, GPT-6.2 Astra
  (high) moves 3 -> 1 on both bases, and GPT-6.2 Sol (medium) moves 2 -> 3.
- **Value Multiple:** unchanged in definition and value; its reach on the Plan ranking falls by about a third (table above).
- **Anchors and gates:**
  - Every ranking needs an O12 versioned re-freeze with a dual run, adding time anchors and the frozen `k[b]`.
  - The clip gate applies to money and time separately.
  - Scenario shares, cheapest-at-bar companions and frontier charts use the new cost score.
  - O94 cost ranges and the O123 harness stress apply to the money part only.
  - The Bug Hunt ranking is unchanged.
- **Noise:** the interval outputs (O25) get a time stream, labelled an approximation. Each row's width is half the gap
  between its two sources' times, with a frozen floor, because the gap ranges from 1.07x to 11.5x. Before the release, a
  simulation counts how many labels survive.

## 7. Disclosure on the site

- **Ranking tables:** beside money cost, "Time per task" (the blend, with both sources on hover), "Basket time" and, for
  reading only, "Time at $X/h".
- **Methodology page and `methodology.md`:** a "Time" section with the formula, the weights and their per-doubling
  effect, the sources and their limits, stated plainly:
  - AA's figure is output tokens divided by output speed on the first-party API, so it moves when serving speed changes,
    even with no model change.
  - VulcanBench's figure is a measured agent run on 23 tasks, cut off at its timeout.
  - Neither is the speed a plan app gives, which fast modes, priority tiers and rate-limit waits change.
- **Decision record:** the owner's choices go into `AGENTS.md` and the decision ledger under the next free
  owner-decision number, including any departure from adding time as dollars.

## 7a. Visitor-configurable money/time split (owner, 2026-12-16)

- Each ranking page gets a control for the split of the 25% cost share between money and time (for example a slider
  from money 25 / time 0 to money 0 / time 25), defaulting to the published 15 / 10.
- The build publishes each row's frozen-anchor money score, time score and quality score in `data/scores.json`, so the
  page recomputes cost score, value and rank in the browser with the same formula, with no other data needed.
- The published ranking (labels, release gates, intervals, scenario shares, noise bands and the dual run) stays the one
  at 15 / 10. A visitor's other split shows a re-ranked table marked "custom split, not the published ranking", with
  labels and noise bands hidden, because those are computed only for the published weights.
- The chosen split is kept in the page address, so a custom view can be shared, and it resets to 15 / 10 by default.
- Tests: the in-browser recomputation reproduces the build's published values at 15 / 10 exactly, and at a few other
  splits it matches a Python reference computed in the test suite.

## 8. Implementation steps (after approval)

1. Tests first, as in section 1.
2. Capture:
   - Keep `intelligenceIndexTimePerTask`, output tokens per task and headline speed (`valuerank/capture_aa.py`,
     `build_aa_metrics.py`).
   - Carry VulcanBench `mean_minutes` into its leaf data.
   - Check the Coding Agent Index time field.
3. Scoring:
   - Time per task, `k[b]` and the time anchors go in the frozen anchor objects (`valuerank/anchors.py`).
   - `N_eff` and basket hours go in `valuerank/basket.py`.
   - The cost-score change goes in `valuerank/value_v3.py` and `build_scores.py`, with the money/time weights (or the
     rate) beside `COST_WEIGHT_PCT` in `valuerank/plan_costs.py`.
   - Add the per-part clip gate and the interval time stream.
4. Re-freeze anchors (O12) with the dual run, following `research/2026-12-08-adopt-vulcan-argo/refreeze.py`.
5. Site and docs: table columns, the split control (7a), the methodology section and `docs/site-data-contract.md`.
6. Testing: CI runs on GitHub from the pushed branch. Any heavy pre-CI testing (full suites, coverage) runs in a Claude
   cloud session on the Claude ladders. Only light checks run on the Mac (project instructions, 2026-12-16).
7. Release per `docs/refresh-and-release.md`: merge once CI is green, check CI is green on main, publish the tag and
   GitHub release from the Mac, update the changelog and check the live site.

## 9. Open choices for the owner

1. **How time enters cost:** decided 2026-12-16 17:35 UTC, the owner chose money 15 / time 10 inside the 25% cost share,
   **user-configurable on the website** (section 7a).
2. **Time source:** decided 2026-12-16 17:35 UTC, the owner chose the AA + VulcanBench blend.
3. **Missing-time rule (section 4.2):** a row with no time is scored at the slow end of the frozen range, with no label.
   This amends "no cost, no value score". It affects no row today and is settled together with choice 1.
