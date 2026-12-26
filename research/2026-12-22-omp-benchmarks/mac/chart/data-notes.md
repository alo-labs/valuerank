# Data notes: pass rate, cost per task and cost per pass for OMP, Pi, Claude Code and Codex in six tests

This file explains chart/data.json. There are four agents (OMP, Pi, Claude Code, Codex) in each of six tests, so 24 records. Every number in data.json is either stated in the source named in that record or marked in the calculated field with the arithmetic shown. Nothing was filled in by guess. Where a source does not state a field, the field is null and the reason is given here and in the record.

Runta definition used where it applies: cost per pass equals average cost per task divided by pass rate. Quote from the FrontierHarness v1.1 post (curl raw HTML, see Sources): "Cost per pass: the average cost per task divided by the pass rate."

How each source was read in this run. All fresh curl fetches returned HTTP 200 unless an error is recorded below.

1. Harness Leaderboard: curl raw JSON API https://harness-hub-harness-leaderboard.hf.space/api/index and curl https://huggingface.co/buckets/harness-hub/harness-leaderboard/resolve/index/public.json . Local copies work/report/hl-api-index-live.json, work/report/hl-public-live.json, harness-leaderboard.md and captures/harness-leaderboard.txt were checked against the fresh fetches.
2. FrontierHarness Eval v1.1: curl raw HTML https://runta.com/blog/introducing-frontierharness-eval-v1-1/ , gh raw GitHub README at release/v1.1 (frontier-harness-eval/eval), curl raw HTML https://mer.vin/news/frontierharness-eval-v1-1-the-best-coding-agent-harness-per-model/ , plus captures/frontierharness.txt (built-in browser capture) and frontierharness.md checked against them.
3. MiniMax Code paper Table 15: curl raw HTML https://arxiv.org/html/2612.13801 . Local draft discovery.md section 1 was checked against the fresh table.
4. FrontierHarness Eval v1.0: curl raw HTML https://runta.com/blog/introducing-frontierharness-eval/ , gh raw GitHub README at release/v1.0, and curl raw JSON https://frontierharness.org/leaderboard/eval-data.json (fresh fetch, identical to the local copy in work/l2/eval-data.json).
5. Composio Kimi K3: curl raw HTML https://composio.dev/content/best-ai-agent-harnesses . Local drafts discovery.md section 6a, boards.md and verify.md section 2 were checked against the fresh page.
6. Composio DeepSeek V4 Flash: curl raw HTML https://composio.dev/content/pi-vs-omp and curl raw HTML https://composio.dev/content/best-agent-harness-deepseek-v4-flash . Local drafts discovery.md section 6b, boards.md and verify.md section 1 were checked against the fresh pages.

Captures checked before finishing: captures/harness-leaderboard.txt and captures/frontierharness.txt are relevant to this lane and are cited in the records as built-in browser capture. captures/fh-api-summary.json contains only study metadata and no scores, so it contributes no number. The other files in captures/ are search proxies with no cost or pass figures for these six tests.

## The full table (24 rows)

Pass rate is a proportion (0.88 means 88 percent). Cost per task means average cost per task or per trial as the source defines it; the exact cover is in cost_covers in data.json. A dash means null in data.json (not stated, not calculated). See Gaps and Why for every dash.

### 1. Harness Leaderboard, board v0.1.20, all-models view

Models: GLM-5.3-Flash, DeepSeek-V4.1-Flash, Flint, Inkling-2-Mini and Qwen4-35B-A3B-FP8, all efforts combined. Ripple is excluded from All models as deprecated. Tasks per setup: 195 (Terminal-Bench 2.1, 87 tasks, plus DeepSWE v1.1, 108 tasks), 3 attempts each.

| Agent | Passes / trials in record | Pass rate (macro) | Cost per task field (cost per trial, USD) | Cost per pass (USD) |
|---|---|---|---|---|
| OMP | 2072 / 4095 | 0.4829 | 0.1158 | 0.3362 |
| Pi | 2195 / 4095 | 0.5038 | 0.1089 | 0.3213 |
| Claude Code | 2233 / 4095 | 0.5137 | 0.1263 | 0.3706 |
| Codex | 2047 / 4095 | 0.4853 | 0.1141 | 0.343 |

Exact source fields (curl API, leaderboard._all.stages.full.efforts._all.harnesses): OMP macro 0.4829, cost_per_trial 0.1158, cost_per_pass 0.3362; Pi macro 0.5038, cost_per_trial 0.1089, cost_per_pass 0.3213; Claude Code macro 0.5137, cost_per_trial 0.1263, cost_per_pass 0.3706; Codex macro 0.4853, cost_per_trial 0.1141, cost_per_pass 0.343. Whether the board moved is answered under Board check.

Important mismatch on this test, stated plainly. The pass_rate field is the board macro score. Macro is the mean over tasks of each task share of passed attempts, averaged over the two benchmarks. It is not passes divided by trials. For example OMP 2072/4095 is about 0.506, not 0.4829. The passes and trials fields keep the raw n_pass and n_scored counts so the two ideas are not mixed. A second point: the all-models cost_per_pass is not all-models cost_per_trial divided by all-models macro. Dividing gives about 0.240 for OMP, but the board states 0.3362. My check on the fresh API file shows why: the all-models cost_per_pass equals the mean over the five models of the per-model cost_per_pass, and each per-model cost_per_pass equals that setup cost_per_trial divided by that setup macro (for example OMP on GLM-5.3-Flash at high effort: 0.1848 / 0.5774 gives 0.3201, and the board states 0.3208, the small gap being rounding in the printed fields). The same averaging holds for cost_per_trial. So both all-models cost fields are portfolio averages of per-model figures, and they must not be recombined with the all-models macro as if they were one cell. Infra-excluded trials are excluded from scoring and differ by agent (OMP 469, Pi 1539, Claude Code 1559, Codex 1027 in this view, from n_trials minus n_scored in the same fields).

### 2. FrontierHarness Eval v1.1, all models

Models: GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Muse Spark Open and Kimi-K3 on Baseten, maximum effort. 62 tasks, 4 attempts, 1240 scored trials per harness.

| Agent | Passes / trials | Pass rate | Cost per task (USD, mean) | Cost per pass (USD) |
|---|---|---|---|---|
| OMP | 711 / 1240 | 0.573 | 0.564 | 0.983 |
| Pi | 716 / 1240 | 0.577 | 0.563 | 0.976 |
| Claude Code | 730 / 1240 | 0.589 | 0.915 | 1.555 |
| Codex | 758 / 1240 | 0.611 | 0.573 | 0.937 |

All four fields are stated. Cost per pass is stated in the GitHub README at release/v1.1. Cost per task is stated in the mer.vin table and agrees with the built-in browser capture captures/frontierharness.txt. Definitions (Runta v1.1 post, curl raw HTML): "Average cost per task: the mean cost of the priced trials of each task, then the mean over the tasks." and "Cost per pass: the average cost per task divided by the pass rate." Dividing the rounded cost per task by the rounded pass rate reproduces the stated cost per pass to rounding (OMP 0.564/0.573 = 0.984 against stated 0.983; Pi 0.563/0.577 = 0.976 against 0.976; Claude Code 0.915/0.589 = 1.553 against 1.555; Codex 0.573/0.611 = 0.938 against 0.937). One rounding conflict is recorded: the GitHub README gives Claude Code cost per pass as $1.55, the mer.vin row gives $1.555. The record uses 1.555 and states both. The leads given for this test ($0.564/$0.983 for OMP, $0.563/$0.976 for Pi, $0.915/$1.555 for Claude Code, $0.573/$0.937 for Codex) were all verified against fresh sources, not copied.

### 3. MiniMax Code paper Table 15

Model: one M4 checkpoint. 230 assigned tasks, single run per harness.

| Agent | Score (pass rate) | Cost per task (USD) | Cost per pass (USD) | Raw candidate tokens per task (million) | Tau per task (million) |
|---|---|---|---|---|---|
| OMP | 0.5764 (57.64%) | null | null | 23.82 | 6.14 |
| Pi | 0.5419 (54.19%) | null | null | 17.35 | 4.21 |
| Claude Code | 0.5818 (58.18%) | null | null | 48.23 | 11.16 |
| Codex | 0.5690 (56.90%) | null | null | 21.31 | 5.03 |

Table 15 columns are Harness, Version, Score (%), Total (B), Per task (M), tau per task (M). Versions in the table: OMP (omp) 18.2.7, Pi 0.80.7, Claude Code (claude-code) 2.1.280, Codex 0.153.4. Totals over 230 assigned tasks are also stated (OMP 5.478B, Pi 3.991B, Claude Code 11.092B, Codex 4.901B raw candidate tokens) and are quoted in each record.

Why both dollar fields are null. The paper gives tokens, not dollars, for Table 15. The same paper states an M4 list price elsewhere, in the Table 10 caption: "Costs use ordinary-input/cache-read/output rates per million tokens of CNY 5 / 0.30 / 20 for M4". That price is recorded in data.json with its source, but it was not applied, because applying it needs the split of each harness tokens into ordinary input, cache reads and output, and Table 15 publishes only the raw total and the weighted tau total per harness. Cache reads dominate (the paper text states gateway cache reads are 94.5% for oh-my-pi to 97.7% for Claude Code of candidate tokens), so any single-rate conversion from raw tokens or from tau would invent the mix and is not shown as a dollar figure. Informational token figures per unit Score are calculated in the calculated field of each MiniMax record (raw tokens per task divided by Score, and tau per task divided by Score). They are in million tokens, not dollars, and Score is the paper quality measure below, so they must not be read as dollars per pass.

What Score means and the Pi conflict. Score is quality Q: "Quality Q averages normalized verifier scores over all scheduled runs (execution failures scored zero)" (paper text, curl raw HTML). It is therefore not an integer pass count, so passes is null and trials holds assigned tasks (230). For Pi there is a recorded conflict inside the paper: Table 15 Score is 54.19%, but the caption and Appendix D.2 state that one trailing Pi task was still in flight at capture (229/230) while token per-task columns divide by all 230 assigned tasks, and Appendix D.2 states the finished Pi Score as 53.99% once both trailing tasks finished. The record keeps the Table 15 value 0.5419 and records the 53.99% finished value here and in the record. No other agent in Table 15 has this trailing-task note except MiniMax Code itself (57.59% at capture, 57.75% finished), which is not one of the four agents.

Leads verified for this test: OMP 23.82M candidate tokens per task against Pi 17.35M (report.md section 4) matches the fresh Table 15 rows above.

### 4. FrontierHarness Eval v1.0, Kimi K3

Model: Kimi K3 via Fireworks (single model). 30 tasks, 1 attempt per task.

| Agent | Passes / trials | Pass rate | Cost per task (USD) | Cost per pass (USD, median) |
|---|---|---|---|---|
| OMP | 17 / 30 | 0.5667 (56.7%) | null | 4.75 |
| Pi | 18 / 30 | 0.6000 (60.0%) | null | 2.43 |
| Claude Code | 19 / 30 | 0.6333 (63.3%) | null | 18.34 |
| Codex | 20 / 30 | 0.6667 (66.7%) | null | 3.47 |

Cost per pass here is a MEDIAN ("Median cost per pass" is the post table header, curl raw HTML, and the GitHub README at release/v1.0 uses the same header). Precise data-file values in results/eval-data.json (curl https://frontierharness.org/leaderboard/eval-data.json, freshly fetched) are: OMP (oh-my-pi) effective_cost_per_pass 4.745542235294117, Pi (pi-responses) 2.4329655, Claude Code 18.33683390526316, Codex 3.468296325. The records use the rounded post and README values and quote the precise values.

Why cost per task is null. No average (mean) cost per task is published for v1.0 in the post, the README or eval-data.json. The eval-data.json per-task field cost_first_cold_usd is a normalised first-cold cost, not a mean cost per task, so it was not used. Multiplying the median cost per pass by the pass rate would give a number, but it would not be a stated mean cost per task, so it is not shown. Mismatch to keep: v1.0 medians must never be compared with v1.1 averages. The v1.1 post itself warns by construction, since v1.1 defines cost per pass from the average cost per task while v1.0 publishes a median cost per pass. For scale only, the gap is large (OMP median $4.75 in v1.0 against average $0.983 per pass in v1.1, on different tasks, models and scoring), which is why the two tests stay in separate records.

### 5. Composio Kimi K3

Model: Kimi K3 via OpenRouter, maximum reasoning (single model). 25 valid tasks, 1 run per task, 200 scored results over 8 harnesses.

| Agent | Passes / trials | Pass rate | Cost per task (USD) | Cost per pass (USD per success) |
|---|---|---|---|---|
| OMP | 22 / 25 | 0.88 | null | 0.52 |
| Pi | 18 / 25 | 0.72 | null | 0.57 |
| Claude Code | 19 / 25 | 0.76 | null | 1.96 |
| Codex | 17 / 25 | 0.68 | null | 0.66 |

Leads verified: OMP $0.52, Pi $0.57, Claude Code $1.96, Codex $0.66 per success all match the fresh page rows.

Mismatch, recorded as instructed. Costs cover a shared 24-task slice, while pass rate covers 25 valid tasks. Exact page lines (curl raw HTML): "Cost estimates use OpenRouter's Kimi K3 list prices and the shared 24-task usage slice." and "Cost per success uses the shared 24-task cost slice. One task was removed from the cost comparison because complete usage data was not available for every harness." The number of successes inside the 24-task slice is not published per harness, so cost per pass (slice) and pass rate (25 tasks) have different denominators. For that reason cost per task is null: cost_per_pass times pass_rate would mix the two slices and invent a per-task cost. The page also states the prices are OpenRouter list prices from July 30, 2026 and exclude subscriptions, tool-provider charges, local compute, storage and human review.

### 6. Composio DeepSeek V4 Flash

Model: DeepSeek V4 Flash (single model). 30 hard tasks, 1 run per task, 900-second limit per task. The two Composio pages (pi-vs-omp and best-agent-harness-deepseek-v4-flash) report the same run; cost per success values agree on both pages where both state them.

| Agent | Passes / trials | Pass rate | Cost per task (USD) | Cost per pass (USD per success) |
|---|---|---|---|---|
| OMP | 17 / 30 | 0.5667 (56.7%) | 0.058333333333333334 (calculated) | 0.103 (stated) |
| Pi | 20 / 30 | 0.6667 (66.7%) | 0.018666666666666668 (calculated) | 0.028 (stated) |
| Claude Code | 16 / 30 | 0.5333 (53.3%) | 0.104 (stated) | 0.195 (stated) |
| Codex | 16 / 30 | 0.5333 (53.3%) | 0.0432 (calculated) | 0.081 (stated) |

How each cost per task was got. OMP and Pi totals are stated in the pi-vs-omp results table (OMP total $1.75, Pi total $0.56), so cost per task is total divided by 30 trials. Claude Code cost per task is stated in prose on the DeepSeek page ("average cost of $0.104 per task", from $3.12 across 30 tasks). Codex has no stated total in the pages read, so its cost per task is calculated as stated cost per success times passes divided by trials (0.081 x 16 / 30 = 0.0432), using the page definition "Cost per success = total cost / successful tasks". That calculated value inherits the rounding of the stated $0.081 (three decimal places), so it is approximate to that rounding. Leads verified: OMP $0.103, Pi $0.028, Claude Code $0.195, Codex $0.081 per success all match fresh pages.

Warnings that travel with these costs. Pi ran on high reasoning instead of max, and 24 of its 30 trials went through the official DeepSeek API instead of OpenRouter (pi-vs-omp page NOTE, quoted in the Pi record). The DeepSeek page states the shorter form that Pi used a different reasoning setting and two model providers. Runtime tokens per task printed on the pages (Pi 558,885, OMP 742,283) are stated by the DeepSeek page to be separate from the input and output tokens used to calculate cost, so they were not used to recompute dollars. Claude Code cache note on the same page: only 1.5% of its tokens came from cache, against about 70% for Codex and 57% for OMP, and fresh input cost five times cached input. One prose conflict is recorded and not resolved: the DeepSeek page prose says "OMP had the highest comparable pass rate" while its own table ranks Pi first at 66.7%. The word comparable carries an exclusion (Pi settings and providers, and Prime Agent scoring exclusions) that the page does not fully define in the lines read. Both the table values and the prose sentence are recorded; the table values are used in data.json.

## Gaps and why (every null)

1. MiniMax, all four agents, cost_per_task and cost_per_pass in USD: null. Table 15 gives tokens only. The M4 list price in the same paper (CNY 5 / 0.30 / 20 per million tokens for ordinary input, cache reads and output, Table 10 caption) is recorded separately with its source, but no dollar figure was calculated because the per-harness token split by type is not published for Table 15. Token figures per task (raw and tau) and informational token figures per unit Score are in the records instead.
2. MiniMax, all four agents, passes: null. Score is an average of normalised verifier scores (quality Q), not a count of passed tasks, so no integer pass count is stated. Trials holds assigned tasks (230).
3. FrontierHarness v1.0, all four agents, cost_per_task: null. Only a median cost per pass is published. A median cannot be turned into a mean cost per task, and no mean cost per task is stated in the post, README or eval-data.json in the sources read.
4. Composio Kimi K3, all four agents, cost_per_task: null. Cost per success covers a shared 24-task slice while pass rate covers 25 valid tasks, and successes inside the slice are not published per harness. Combining them would mix denominators.
5. Composio DeepSeek Codex, cost_per_task is calculated (not null) from the rounded stated cost per success, because no total cost for Codex is stated. It is marked calculated in the record. This is the only dollar figure in the table derived from a rounded input rather than a stated total or a stated per-task figure, and it should be read as approximate.

No other gaps. Every other pass rate, cost per task and cost per pass field in the 24 records is stated in the source named in that record, except the three calculated cost per task values in test 6 above (OMP and Pi from stated totals, Codex from stated cost per success), each shown with its arithmetic in the calculated field.

## Every mismatch (slices, medians, tokens and definitions)

1. Harness Leaderboard slice-like mismatch: pass_rate (macro) is not passes/trials, and all-models cost_per_pass is a mean of per-model cost_per_pass values, not all-models cost_per_trial divided by all-models macro. See test 1 above. Infra-excluded trials are also excluded from the macro but counted in n_trials, and their counts differ sharply by agent.
2. FrontierHarness v1.1 rounding conflict: Claude Code cost per pass $1.55 (GitHub README) against $1.555 (mer.vin table). Both are recorded; the record uses 1.555. Dividing rounded cost per task by rounded pass rate reproduces stated cost per pass only to rounding for all four agents.
3. MiniMax token columns divide by all 230 assigned tasks, while Score at capture for Pi (and MiniMax Code) excludes one trailing in-flight task (229/230). Finished Pi Score 53.99% against table 54.19% is recorded as a conflict inside the paper. Token cost here is not dollars: raw tokens and weighted tau (cache reads weighted 0.2, output weighted 4) are different measures, and neither was converted to dollars (see Gaps).
4. FrontierHarness v1.0 median against v1.1 mean: v1.0 cost per pass is a median; v1.1 cost per pass is average cost per task divided by pass rate. The two must not be compared as the same measure. v1.0 also has a different single model (Kimi K3), different tasks (30) and 1 attempt, against v1.1 five models, 62 tasks and 4 attempts.
5. Composio Kimi K3 slice mismatch: cost per success uses a shared 24-task slice; pass rate uses 25 valid tasks. Denominators differ, so no cost per task was calculated.
6. Composio DeepSeek comparability mismatch: Pi used high reasoning (not max) and two providers (24 of 30 trials via the official DeepSeek API). Page prose ("highest comparable pass rate" for OMP) conflicts with the page table (Pi first at 66.7%). Both are recorded. Runtime tokens are separate from priced input and output tokens per the page, so token counts cannot be used to reprice this test.
7. Composio DeepSeek Prime Agent is excluded from the four-agent comparison by design (it is not one of the four), but its presence explains the prose: Prime Agent completed 15 of 24 valid runs (62.5%) with 6 runs excluded as unscored. It does not affect the four records, whose denominators are all 30.

## Whether the Harness Leaderboard moved

No. The board has not moved since v0.1.20 in any value used here. Evidence from fresh fetches in this run: curl https://harness-hub-harness-leaderboard.hf.space/api/index returned HTTP 200 with generated_at 2026-12-22T15:32:09Z and version 0.1.20, and curl https://huggingface.co/buckets/harness-hub/harness-leaderboard/resolve/index/public.json returned HTTP 200 with generated_at 2026-12-22T11:59:46Z and version 0.1.20. The leaderboard objects are identical to the saved v0.1.20 copies in work/report/hl-api-index-live.json (generated_at 2026-12-22T14:48:23Z) and work/report/hl-public-live.json, and the four all-models figures for OMP, Pi, Claude Code and Codex (macro, cost_per_trial, cost_per_pass, n_pass, n_scored) are unchanged. Only generated_at timestamps differ between fetches. The built-in browser capture captures/harness-leaderboard.txt is also v0.1.20 and agrees on rounded cost per trial ($0.11 Pi, $0.11 Codex, $0.12 oh-my-pi, $0.13 Claude Code in the capture Cost chart). Because nothing moved, there is only one set of Harness Leaderboard figures to give, and the v0.1.20 pass rates stay consistent with the costs in the same payload. No second, moved-board set exists to list.

## Other agents appearing with a pass rate and a cost in all six tests (names only)

Hermes Agent, OpenCode.

How this was checked, briefly, so the names can be trusted. Each name was checked against the agent lists with pass rate and cost in all six tests as read in this run. Hermes Agent appears in: Harness Leaderboard (hermes), FrontierHarness v1.1 (Hermes Agent), MiniMax Table 15 (hermes, tokens), FrontierHarness v1.0 (Hermes), Composio Kimi K3 (Hermes Agent) and Composio DeepSeek (Hermes Agent). OpenCode appears in all six as a family: Harness Leaderboard (opencode), FrontierHarness v1.1 (OpenCode v1 and OpenCode v2 as two separate configurations), MiniMax Table 15 (opencode, tokens), FrontierHarness v1.0 (OpenCode), Composio Kimi K3 (OpenCode) and Composio DeepSeek (OpenCode). Two cautions on the word cost. In MiniMax Table 15 cost means tokens for every agent including the four main agents, since no dollars are published there; on a dollars-only reading of cost, no agent (including the four) has a dollar cost in all six tests. And in FrontierHarness v1.1 OpenCode is two configurations (v1 and v2), counted here as the OpenCode family. No other agent meets the all-six condition on either reading. For example Grok Build is absent from MiniMax, FrontierHarness v1.0 and Composio DeepSeek, and Kimi Code is absent from MiniMax and Composio DeepSeek.

## Sources (URLs and how read)

1. Harness Leaderboard: https://huggingface.co/spaces/harness-hub/harness-leaderboard (canonical Space; data read from curl raw JSON API https://harness-hub-harness-leaderboard.hf.space/api/index , HTTP 200, and curl https://huggingface.co/buckets/harness-hub/harness-leaderboard/resolve/index/public.json , HTTP 200). Built-in browser capture: captures/harness-leaderboard.txt.
2. FrontierHarness Eval v1.1: https://runta.com/blog/introducing-frontierharness-eval-v1-1/ (curl raw HTML, HTTP 200); GitHub README at release/v1.1 via gh raw API (https://github.com/frontier-harness-eval/eval/tree/release/v1.1); https://mer.vin/news/frontierharness-eval-v1-1-the-best-coding-agent-harness-per-model/ (curl raw HTML, HTTP 200). Built-in browser capture: captures/frontierharness.txt.
3. MiniMax Code paper Table 15: https://arxiv.org/abs/2612.13801 (paper landing page named in the brief; table read from curl raw HTML https://arxiv.org/html/2612.13801 , HTTP 200).
4. FrontierHarness Eval v1.0: https://runta.com/blog/introducing-frontierharness-eval/ (curl raw HTML, HTTP 200); GitHub README at release/v1.0 via gh raw API; https://frontierharness.org/leaderboard/eval-data.json (curl raw JSON, HTTP 200).
5. Composio Kimi K3: https://composio.dev/content/best-ai-agent-harnesses (curl raw HTML, HTTP 200).
6. Composio DeepSeek V4 Flash: https://composio.dev/content/pi-vs-omp (curl raw HTML, HTTP 200) and https://composio.dev/content/best-agent-harness-deepseek-v4-flash (curl raw HTML, HTTP 200).

No page in this lane was unreadable in this run. Every fresh fetch above returned HTTP 200. Errors recorded in older lane files (for example the FrontierHarness Wayback CDX HTTP 503 in frontierharness.md) were not needed for any figure here and no figure depends on them.

Scratch files for this lane are in work/data/ (fresh curl bodies, stripped text and the build script). Only chart/data.json and chart/data-notes.md were written as outputs.
