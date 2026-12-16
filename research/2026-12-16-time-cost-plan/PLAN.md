# Plan: count the time a model takes in ValueRank's cost

Status: **revised draft for owner approval** (2026-12-16, revision 2 after an Advisor review). Nothing in the build,
data or site changes until Shafqat approves it.
Owner ask (2026-12-16 15:52 UTC): use the time benchmarks take as a proxy for one average time per task for each
model-effort pair, and add a money proxy of that time to the monetary cost.

Evidence in this folder: `simulate.py` (illustrative re-scoring from the published data) and `simulation.md` (its output).

## 1. Smallest user-visible result and how to verify it

**Result.** Every ranked row on the live site shows a time per task and a basket time beside its money cost. All three
rankings (API and Plan bases) score cost with time included, by the method the owner picks below. The methodology page
states the method, the sources and their limits.

**Verification.**
- Tests are written first (TDD) and fail for the intended reason, then pass. They cover: the time fields captured, the
  normalisation constants frozen with the anchors, the basket hours, the chosen cost formula on both bases, the
  missing-time rule, the output fields in `data/scores.json` and the site columns.
- The release's dual run (O12/O120 re-freeze) publishes the old and new rankings side by side.
- On the live site, the columns and methodology text are read back in the built-in browser, and one row is recomputed by
  hand from the published inputs.

## 2. What timing data exists

| Source | What the number is | Ranked rows covered | Use |
|---|---|---|---|
| AA Intelligence Index, `intelligenceIndexTimePerTask` (model pages; already in our 2026-12-03 capture but unused) | **Derived, not timed.** In all 28 rows it equals AA's Index-weighted output tokens per task divided by the first-party endpoint's headline output speed, to machine precision. It leaves out time to first token, input processing, tool execution, turns and queueing. | 28 of 28 | Generation-time proxy. |
| VulcanBench Frontier v4, `mean_minutes` | **Measured wall clock** per task in the vendor harness (Claude Code, Codex, Antigravity): 23 tasks per row, timeouts included. | 28 of 28 (a required leaf) | The only measured elapsed time we hold. |
| AA Coding Agent Index | AA reports "execution time per task" for agent runs, but our capture keeps cost only. Whether it is timed or derived is unverified. | 15 of 28 | Add once captured and verified, if it reaches the two-thirds admission bar. |
| Bug Hunt Bench | No time in our extract; check the upstream results repo at implementation. | Unknown | Cross-check only. |
| FrontierCode 1.1 (Cognition `duration_min`) | Retired version (O136). | Stale | Not used. |
| LiveBench, Argo-Bench, AI Coding Daily | No per-configuration time. | None | Not used. |

AA's and VulcanBench's times agree only loosely (Spearman 0.44). Small models run far longer in agent harnesses than
AA's figure implies (GPT-6 Luna low: 30 s derived on AA, 5.6 min measured on VulcanBench), because they loop or time
out. Even among the frontier rows the VulcanBench/AA ratio runs from 0.41 to 1.48 (the all-row median is 0.95).

## 3. One average time per task per model-effort pair

**Recommended: a blend of the two full-coverage sources.** Each source's seconds per task are rescaled to the AA scale by
a constant `k[b]`: the cohort median of source time over AA time, frozen in the anchor object at each re-freeze so that
one model's entry never moves another's time. The blend is the geometric mean over the sources a configuration has. It
keeps AA's consistent coverage and adds a measured elapsed time, so looping and tool time count.

The owner can choose an alternative instead:
- AA's derived time only. It is the simplest, but it is output tokens divided by speed, so it rewards fast serving and
  short outputs and never sees tool loops.
- VulcanBench only. It is measured, but it covers 23 tasks per row and the v4 board is archived.

No time moves across efforts or model versions (project rule).

**Basket time.** `BasketHours = t x N_eff / 3600`, where `N_eff = BasketApiCost / AA Index cost per task` is the number
of Index-weighted average tasks that the basket's cost represents.
- Time and cost share AA's Index weighting, so this is the consistent scaling: 660 to 1,554 tasks per row, median 803.
- It also handles O17 subset rows, because it scales with the subset's own cost.
- Using the plain 1,116 basket tasks instead would overstate time by about 40% for the median row, and unevenly.

## 4. Pairs with no timing data

Today every ranked row has both sources. For a future row:
1. One source missing: use the other, rescaled by its frozen `k[b]`, flagged "time from one source".
2. No time at all: the row competes over the frozen time range of its ranking's anchors (the O94 pattern). It is scored at
   the slow end, earns no label and is never an anchor reference until a time exists. The range is frozen with the
   anchors, so no other row's entry changes it.

## 5. How time enters cost: the main choice

Adding `rate x BasketHours` to the money cost makes time most of the cost even at low rates. Benchmark time is long once
it is multiplied over the basket: GPT-6.2 Astra (xhigh) takes about 140 hours of generation time per basket pass.
- **API basis:** time becomes the median row's larger cost part above about $6 an hour.
- **Plan basis:** plan money is tiny (a median 1.9% of the total at $25/h), so the plan's Value Multiple stops mattering.
  With time added at $5/h, dropping plan money entirely moves no Plan rank by more than one place, and at $25/h it moves
  none. The plan-route evidence programme would then be invisible in the Plan ranking.

**Recommended: time as its own part of the cost score.**
- Cost keeps its fixed 25% of value (owner, 2026-10-19), split into money 15 and time 10.
- Money and time are each log-scaled against their own frozen anchors, so cost ratios and time ratios keep their
  magnitude.
- The Value Multiple keeps its reach: dropping plan money moves Plan ranks by up to 6 places, as it should.
- A dollar figure for time is still published at a stated rate, for reading only.

**Alternative, exactly as asked:** add `rate x BasketHours` to the money cost.
- Formulas: `API cost = BasketApiCost + time$`, and `Plan cost = BasketApiCost / ValueMultiple + time$`. The time cost is
  never divided by the multiple.
- The rate is framed as a money-to-time exchange rate, not a wage: an agent running in the background does not take 140
  attended hours.
- The rate changes rankings between about $1 and $10 an hour and has little further effect above that.
- The sensitivity table would show $2, $5, $10, $25 and $50 an hour.

## 6. Effect on the rankings (simulation with re-padded anchors; full tables in `simulation.md`)

- **ValueRank, API** (recommended split, blended time): GPT-6.2 Astra (high) moves 2 -> 1 and Astra (medium) 6 -> 3,
  and GPT-6.2 Sol (medium) moves 8 -> 5. Slow rows fall: GPT-6.2 Sol (max) 3 -> 7, GPT-6.1 Sol (medium) 13 -> 17. No row
  moves more than four places.
- **ValueRank, Plan:** Astra (medium) 9 -> 3, Sol (max) 3 -> 7, Opus 5.5 16 -> 18. The largest move is six places.
- **Frontier Leaders and AI Coding Daily:** moves of up to two or three places. In AI Coding Daily, GPT-6.2 Astra
  (high) moves 3 -> 1 on both bases under the recommended option, and GPT-6.2 Sol (medium) moves 2 -> 3.
- **Value Multiple:** unchanged in definition and value.
  - Under the split it keeps its effect.
  - Under the additive option its effect nearly disappears (section 5). The site would then print the effective plan
    advantage `(API cost + time$) / (Plan cost + time$)`. For example, at $25/h, Astra (xhigh) drops from 10.8x to 1.4x.
- **Anchors and gates:**
  - Every ranking needs an O12 versioned re-freeze with a dual run: new time anchors, plus new total anchors under the
    additive option.
  - The clip gate, scenario shares, cheapest-at-bar companions and frontier charts use the new cost score.
  - O94 cost ranges and the O123 harness stress apply to the money part only.
  - The Bug Hunt ranking is unchanged.
- **Noise:** the interval outputs (O25) get a time stream, labelled an approximation, whose width is the frozen
  cross-source log dispersion. Labels are then not awarded on time differences that the sources cannot separate.

## 7. Disclosure on the site

- **Ranking tables:** beside money cost, "Time per task" (the blend, with both sources on hover), "Basket time" and, for
  reading only, "Time at $X/h".
- **Methodology page and `methodology.md`:** a "Time" section with the formula, the sources and their limits, stated
  plainly:
  - AA's figure is output tokens divided by output speed on the first-party API, so it moves when serving speed changes,
    even with no model change.
  - VulcanBench's figure is a measured agent run on 23 tasks.
  - Neither is the speed a plan app gives, which fast modes, priority tiers and rate-limit waits change.
- **Decision record:** the owner decision goes into `AGENTS.md` and the decision ledger under the next free
  owner-decision number.

## 8. Implementation steps (after approval)

1. Tests first, as in section 1.
2. Capture:
   - Keep `intelligenceIndexTimePerTask`, output tokens per task and headline speed (`valuerank/capture_aa.py`,
     `build_aa_metrics.py`).
   - Carry VulcanBench `mean_minutes` into its leaf data.
   - Check the Coding Agent Index time field.
3. Scoring:
   - Time per task, `k[b]` and the time anchors go in the anchor object (`valuerank/anchors.py`).
   - `N_eff` and basket hours go in `valuerank/basket.py`.
   - The cost-score change goes in `valuerank/value_v3.py` and `build_scores.py`, with the money/time split (or the rate)
     beside `COST_WEIGHT_PCT` in `valuerank/plan_costs.py`.
   - Add the interval time stream.
4. Re-freeze anchors (O12) with the dual run, following `research/2026-12-08-adopt-vulcan-argo/refreeze.py`.
5. Site and docs: table columns, the methodology section and `docs/site-data-contract.md`.
6. Testing: CI runs on GitHub from the pushed branch. Any heavy pre-CI testing (full suites, coverage) runs in a Claude
   cloud session on the Claude ladders. Only light checks run on the Mac (project instructions, 2026-12-16).
7. Release per `docs/refresh-and-release.md`: merge once CI is green, check CI is green on main, publish the tag and
   GitHub release from the Mac, update the changelog and check the live site.

## 9. Open choices for the owner

1. **How time enters cost:** split the 25% cost share into money 15 and time 10 (recommended), or add a money proxy at a
   rate ($5/h or $25/h).
2. **Time source:** the AA + VulcanBench blend (recommended), AA's derived time only, or VulcanBench only.
