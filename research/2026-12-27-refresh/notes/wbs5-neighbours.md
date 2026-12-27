# WBS 5 — Neighbour watch (2026-12-27)

Scope: RemakeBench, Wokey (weekly), BenchLM, Klu, SuperCLUE — changes since the
2026-12-17 release. Previous records found by grepping `data/`,
`valuerank/site/`, `valuerank/positioning.py` and `research/2026-12-17-*`
(plus the landscape research they cite). Plain HTTPS fetches only; no
repository file other than this note was changed. Quotes are at most one
per neighbour and under 15 words.

## 1. RemakeBench

- Fetched: `https://remakebench.com/` at 2026-12-27T07:28:26Z (HTTP 200);
  `https://remakebench.com/capacity` at 2026-12-27T07:28:41Z (HTTP 200);
  `https://remakebench.com/capacity/plans/claude-max-20x` at
  2026-12-27T07:28:42Z (HTTP 200).
- Now: the homepage leads with the 8 October 2026 Launch 006 comparison
  (Opus 5.5 / GPT-6 Astra / Sonnet 5.5 / GPT-6.1 Sol), still presented as
  per-round evidence with no aggregate score. The Capacity Index still
  shows the same three-plan table snapshotted 25 September 2026, and the
  Claude Max 20x receipt still reports ~$2,155/week from one account
  (58% of weekly quota, 24 Sep–1 Oct window, plan string reads "Pro").
- Changed since recorded state: nothing found. The recorded state in
  `data/plan_allowance_measurements.json` (Claude Max 20x: ~$2,155/week,
  window 2026-09-24 to 2026-10-01, reportDate 2026-09-25; ChatGPT Pro
  200: ~$1,532/week, reportDate 2026-09-25, marked supersededBy the
  September 29 allocation change) matches the live pages.
- Update needed: none. Positioning copy (`valuerank/positioning.py`
  `NEIGHBOURS` entry "Wokey and RemakeBench … publishes no ranked figure
  joining them"), the named-neighbour list, and
  `data/plan_allowance_measurements.json` fields `reportedFigure`,
  `weeklyEquivalentUsd`, `window`, `reportDate` all stand.

## 2. Wokey (weekly) — new week exists; would change O235 figures

- Fetched: `https://wokey.ai/claude-pro-vs-max` at 2026-12-27T07:28:28Z
  (HTTP 200); `https://wokey.ai/claude-max-limits` at
  2026-12-27T07:28:28Z (HTTP 200). Both pages carry embedded JSON with
  `generatedAt` 2026-12-27T02:23:43.914Z, and state "Data updated
  2026-12-21".
- Route fields (value-bearing `data/plan_cost_routes.json`
  independent-report subfields that change with a new week):
  `weeklyMedianUsd`, `weeklyValueLowerUsd`,
  `weeklyValueUpperUsd`, `multiple`, `accounts`, `measurementWindow`,
  `reportDate`, `observer`. The provenance keys `id`, `sourceUrl`,
  `archive`, `comparability` (and `feeNote`, `note`, `planVariant` on
  non-Wokey items) stay unchanged.
- Now: a new measurement week 2026-12-14 to 2026-12-21 has replaced the
  2026-12-07 to 2026-12-14 week for Claude Pro and Claude Ultra, while
  Claude Max 5x is unchanged (still the 2026-11-30 to 2026-12-07 week).
  New medians: Pro $213/week (middle half $191–$226, 32 accounts,
  ~$925/mo (Wokey's own rounding; computed $923/mo), ~46x); Max 5x $785/week ($741–$826, 10 accounts, unchanged);
  Ultra $2,045/week ($2,002–$2,078, 13 accounts, ~$8,861/mo, ~44x).
- Changed since recorded state: yes. O235 (2026-12-17 release) recorded
  Pro $205/week (49 accounts, week 12-07 to 12-14, 44.42x), Max 5x
  $785/week (10 accounts, week 11-30 to 12-07, 34.02x) and Ultra
  $1,974/week (25 accounts, week 12-07 to 12-14, 42.77x) — see
  `data/plan_cost_routes.json` `claudeApplication`, `wokey-2026-12-14`
  and routes `claude-pro-wokey-o235`, `claude-max5x-wokey-o235`,
  `claude-max20x-wokey-o235` (and their `independentReports`,
  `planLabel`, `notes`). Ultra's page also now states its limit change
  against the prior week as none, despite the $1,974 → $2,045 median move.
- O235 impact: **yes — a new week exists and it would change the O235
  figures** for Pro and Ultra (Max 5x unchanged). Monthly equivalents:
  Pro $213 × 52/12 ≈ $923 (Wokey's own rounding: ~$925/mo; computed
  $923; vs $888.33; multiple ≈46.2x vs 44.42x);
  Ultra $2,045 × 52/12 ≈ $8,862 (vs $8,554; ≈44.3x vs 42.77x). Per
  WBS 5, this is raised as a decision for the Orchestrator/owner; no
  change was applied here.
- Update needed (Orchestrator to apply if the owner adopts the new
  week): `data/plan_cost_routes.json` — `wokey-2026-12-14` source block,
  and routes `claude-pro-wokey-o235` / `claude-max20x-wokey-o235` fields
  `planLabel`,
  `independentReports[].{weeklyMedianUsd, weeklyValueLowerUsd,
  weeklyValueUpperUsd, multiple, accounts, measurementWindow,
  reportDate, observer}`, `valueMultiple`, `notes`, `checkedOn`/
  `sourcePublicationDate`; consequently every route with
  `donorRouteId` naming those two inherits the change. Also
  `data/plan_allowance_measurements.json` Wokey `measurements[]` rows
  (`reportedFigure`, `weeklyEquivalentUsd`, `impliedMonthlyMultiple`,
  `window`, `reportDate`) if a comparison row is kept current.
  Positioning copy `NEIGHBOURS` ("Wokey … measure what a subscription
  allowance is worth at API rates") needs no wording change.

## 3. BenchLM

- Fetched: `https://benchlm.ai/` at 2026-12-27T07:28:29Z (HTTP 200);
  `https://benchlm.ai/methodology` at 2026-12-27T07:28:42Z (HTTP 200);
  `https://benchlm.ai/best-value` at 2026-12-27T07:28:42Z — exact fetch
  error: `HTTP Error 404: Not Found`.
- Now: the homepage presents a "BenchLM Leaderboard" headed by a
  BenchAlign leader (GPT-6.3 Astra, 95.20, 227 models ranked, Dec 2026)
  with best-value/best-overall list links in navigation; the methodology
  page is live. (The 404 above is for the guessed `/best-value` path
  only; no claim is made from it.)
- Changed since recorded state: no positioning-relevant change found.
  Recorded state (`valuerank/positioning.py` `NEIGHBOURS`: "BenchLM and
  the list-price aggregators … divide a score by a token list price";
  landscape triangulation C6: value = overall weighted score ÷ output
  price per 1M tokens, cheap-model caveat stated) is still consistent
  with the live homepage/methodology pages fetched. A best-value leader
  name was not recorded before and is not asserted now.
- Update needed: none. `NEIGHBOURS` entry for BenchLM, the
  named-neighbour list, and `data/plan_allowance_measurements.json`
  (which carries no BenchLM row) all stand.

## 4. Klu

- Fetched: `https://klu.ai/benchmarks` at 2026-12-27T07:28:29Z
  (HTTP 200, final URL `https://klu.ai/benchmarks`);
  `https://www.klu.ai/benchmarks` at 2026-12-27T07:28:31Z (HTTP 200,
  redirected to `https://klu.ai/benchmarks`); `https://klu.ai/` at
  2026-12-27T07:28:44Z (HTTP 200).
- Now: the benchmarks page lists 32 named benchmarks with leaders and
  spreads (e.g. Terminal-Bench 4.0 current record 67.2% Kimi K3.1 Pro,
  results dated Dec 17, 2026), and the homepage sells per-use-case
  evaluation (find your frontier) with cost-per-task figures. One
  short quote from the benchmarks page: "Scores, leaderboards, and test methods".
- Changed since recorded state: nothing positioning-relevant found.
  Recorded state (landscape: Klu Index blends accuracy/use-case/human
  preference/speed, retains Artificial Analysis measured pricing, price
  excluded from the index; neighbouring copy in `positioning.py` does
  not name Klu at all — it appears only in the landscape research) is
  not contradicted by the fetched pages, which show benchmark
  leaderboards and per-task cost but no subscription-plan value join.
- Update needed: none. No `NEIGHBOURS` entry names Klu (only BenchLM,
  Wokey/RemakeBench and Artificial Analysis are named), so neither the
  positioning copy nor the named-neighbour list changes;
  `data/plan_allowance_measurements.json` carries no Klu row and none
  is warranted.

## 5. SuperCLUE

- Fetched: `https://superclueai.com/` at 2026-12-27T07:28:31Z (HTTP 200,
  final URL `https://www.superclueai.com/`); `https://www.superclueai.com/`
  at 2026-12-27T07:28:44Z (HTTP 200, 4,816 bytes). Both returned only the
  page title as readable text (client-rendered shell) — no fetch error.
- Now: the fetched HTML contains a title identifying it as a Chinese
  large-model evaluation benchmark / AI evaluation leaderboard, and no
  further readable body text via plain HTTPS.
- Changed since recorded state: none detectable. This matches the
  recorded state exactly: the landscape research already recorded the
  owner page as client-rendered with only the title retrievable, the
  June 30 "Token cost quadrant" claim held secondary-only (B2,
  secondary), and `positioning.py` names no SuperCLUE entry.
- Update needed: none. Positioning copy and named-neighbour list stand
  (SuperCLUE is not named there); `data/plan_allowance_measurements.json`
  carries no SuperCLUE row. The quadrant remains unconfirmed on the
  primary page by this fetch method — unchanged from the recorded gap.

## Summary for the Orchestrator

- Actionable: Wokey new week (2026-12-14 to 2026-12-21) for Pro and
  Ultra — would change O235 multiples (≈44.42x → ≈46.2x Pro;
  ≈42.77x → ≈44.3x Ultra; Max 5x unchanged). Raised as a decision per
  WBS 5; exact fields listed under Wokey above. No file was changed.
- No change: RemakeBench, BenchLM, Klu, SuperCLUE — positioning copy,
  named-neighbour list (`valuerank/positioning.py` `NEIGHBOURS`) and
  `data/plan_allowance_measurements.json` all stand. One guessed URL
  (`benchlm.ai/best-value`) 404'd; the BenchLM homepage and methodology
  pages fetched fine.
