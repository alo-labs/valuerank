# ADVISOR (lane ADV2): how to merge six tests into one point per agent

Read-only advice. Nothing was built. Scratch scripts and outputs: work/adv2/ (sens.py, boot.py, extra.py, centred.py, rng.py and their .out files). All numbers marked "(my arithmetic)" come from those scripts. Every input number is quoted below with its source line and how it was read.

## 1. Short answer

The proposed method is close to sound, but it needs five changes before it can go on a chart:

1. Normalise cost inside each test first (each agent's cost per pass divided by the geometric mean of the four agents in that test), then take the geometric mean of those ratios. This gives exactly the same order and the same ratios between agents as the geometric mean of raw values (checked: raw and normalised ratios to Pi are both 1.455, 1.0, 3.058, 1.332 for OMP, Pi, Claude Code, Codex; my arithmetic), but the axis then has a meaning ("1.0 = the typical agent in that test") instead of a number in mixed dollars and millions of tokens.
2. Plot pass rate as points above or below each test's own average, not as a "60%" pass rate. The plain mean of six raw pass rates is not a pass rate of anything.
3. Draw intervals. The combined pass rate has a 95% half width of about 5 points per agent (my arithmetic), while the four agents sit within 1.7 points of each other in the base case. On the pass axis this is a four-way tie, and the chart must say so.
4. Show the six per-test panels next to the summary. The summary point hides that each test picks a different winner.
5. Change the sensitivity list: drop "arithmetic mean of raw cost" (it depends on units), and add "Composio DeepSeek left out of cost only", "coding tests only", "one vote per publisher" and a bootstrap over tests. Report how often each agent lands on the frontier across all variants.

What survives every variant I ran (16 variants, section 5): Pi is always on the frontier and always cheapest; Claude Code is always the most expensive; OMP's cost index is always above Codex's. What does not survive: any order on pass rate, and OMP's place on the frontier (OMP is on it in 12 of 16 variants, and in 47.9% of 20,000 bootstrap draws over tests; my arithmetic). Leaving out the single 25-task Composio Kimi K3 test moves OMP from first to last on pass rate and off the frontier.

## 2. Inputs as read (one line per test and agent)

Order in every list: OMP, Pi, Claude Code, Codex.

| Test | How read (this lane) | Pass input | Cost input | Raw source lines |
|---|---|---|---|---|
| Harness Leaderboard, https://harness-hub-harness-leaderboard.hf.space/api/index | curl API, HTTP 200, 1,233,630 bytes, "generated_at" 2026-12-22T15:44:45Z (values identical to the 14:05:37Z read in harness-leaderboard.md) | macro 0.4829, 0.5038, 0.5137, 0.4853 | cost_per_pass 0.3362, 0.3213, 0.3706, 0.343 dollars | `"oh-my-pi":{"cost_per_trial":0.1158,"cost_per_pass":0.3362,"n_trials":4564,"n_scored":4095,"n_pass":2072,"n_infra":469,"cost_usd":507.4,"macro":0.4829,"ci":[0.4567,0.509]` / `"pi":{"cost_per_trial":0.1089,"cost_per_pass":0.3213,...,"n_infra":1539,"cost_usd":614.9,"macro":0.5038,"ci":[0.4777,0.5299]` / `"claude-code":{"cost_per_trial":0.1263,"cost_per_pass":0.3706,...,"macro":0.5137,"ci":[0.488,0.5393]` / `"codex":{"cost_per_trial":0.1141,"cost_per_pass":0.343,...,"macro":0.4853,"ci":[0.4598,0.5108]` (fields between trimmed by me) |
| FrontierHarness v1.1, README at release/v1.1 | gh api raw, exit 0 | 57.3%, 57.7%, 58.9%, 61.1% | cost per pass 0.983, 0.976, 1.55, 0.937 dollars (mean cost per task divided by pass rate) | "\| Oh My Pi \| $0.983 \| 57.3% \| 93.1% \| 59m 13s \| `18.12.6` \|", "\| Pi \| $0.976 \| 57.7% \| 94.5% \| 54m 01s \| `1.4.0` \|", "\| Claude Code \| $1.55 \| 58.9% \| 94.3% \| 1h 10m \| `2.1.308` \|", "\| **Codex CLI** \| **$0.937** \| 61.1% \| 93.9% \| 43m 48s \| `0.164.0` \|" |
| MiniMax paper Table 15, https://arxiv.org/html/2612.13801 | curl raw HTML, HTTP 200, 2,135,727 bytes | 57.64, 54.19, 58.18, 56.90 | tokens per task and weighted cost τ per task, no dollars | "omp 18.2.7 57.64 5.478 23.82 6.14", "pi 0.80.7 54.19 3.991 17.35 4.21", "claude-code 2.1.280 58.18 11.092 48.23 11.16", "codex 0.153.4 56.90 4.901 21.31 5.03" (columns: Score (%), Total (B), Per task (M), τ per task (M)) |
| FrontierHarness v1.0, https://runta.com/blog/introducing-frontierharness-eval/ | curl raw HTML, HTTP 200, 32,420 bytes | 56.7%, 60.0%, 63.3%, 66.7% (17, 18, 19, 20 of 30 per frontierharness.md) | MEDIAN cost per pass 4.75, 2.43, 18.34, 3.47 dollars | stripped table cells: "Oh My Pi\|$4.75\|56.7%\|82.2%\|6m 46s", "Pi\|$2.43\|60.0%\|79.4%\|7m 33s", "Claude Code\|$18.34\|63.3%\|67.8%\|9m 38s", "Codex\|$3.47\|66.7%\|88.0%\|6m 43s" |
| Composio Kimi K3, https://composio.dev/content/best-ai-agent-harnesses | curl raw HTML, HTTP 200, 407,521 bytes | 22/25, 18/25, 19/25, 17/25 | cost per success 0.52, 0.57, 1.96, 0.66 dollars, on a 24-task slice | table cells "Oh My Pi 22/25 88% 231.7s 248 $0.52", "Pi Agent 18/25 72% 156.2s 223 $0.57", "Claude Code 19/25 76% 330.5s 293 $1.96", "Codex 17/25 68% 233.4s 297 $0.66"; "Cost per success uses the shared 24-task cost slice. One task was removed from the cost comparison because complete usage data was not available for every harness." |
| Composio DeepSeek V4 Flash, https://composio.dev/content/best-agent-harness-deepseek-v4-flash and https://composio.dev/content/pi-vs-omp | curl raw HTML, HTTP 200, 332,771 and 362,284 bytes | 56.7%, 66.7%, 53.3%, 53.3% | cost per success 0.103, 0.028, 0.195, 0.081 dollars | "Pi Agent\|66.7%\|132.2s\|$0.028\|...\|OMP\|56.7%\|272.4s\|$0.103\|Claude Code\|53.3%\|122.7s\|$0.195\|Codex\|53.3%\|245.0s\|$0.081"; "⚠️ NOTE : Pi ran on high reasoning instead of max, and 24 of its 30 trials went through the official DeepSeek API instead of OpenRouter. The cost numbers especially should be read with those two catches in mind." |

Built-in browser captures checked: captures/harness-leaderboard.txt (its Pareto chart text: "Each dot is a harness running the same model. Up and to the left is better. The highlighted staircase is the Pareto frontier: harnesses no other harness beats on both accuracy and cost.") and captures/frontierharness.txt (v1.1 all models: "Pi 57.7% · $0.563 · 31m11s", "Oh My Pi 57.3% · $0.564 · 33m57s", which are cost per task, not per pass). Both agree with the curl and gh reads above. No other capture is relevant to this lane. No page in this lane failed to load.

Two facts found while checking inputs that the chart builder needs:

- The Harness Leaderboard all-models cost_per_pass is the plain mean of the five per-model values, so it is pulled up by Flint. OMP per model (curl /api/index, `_all` effort): 0.2712, 0.1084, 0.9458, 0.2681, 0.08741; their mean is 0.3362 (my arithmetic), equal to the printed 0.3362. Pi: 0.1921, 0.08778, 1.085, 0.2043, 0.03694, mean 0.3212 (printed 0.3213). It is not total cost over total passes: 507.4 / 2072 = 0.2449 for OMP (my arithmetic). Using either form, or normalising within each model first, barely moves the composite (OMP index 0.911 to 0.949 against base 0.932; frontier unchanged; my arithmetic).
- Harness Leaderboard infrastructure failures differ a lot ("n_infra":469 for OMP, 1539 for Pi, 1559 for Claude Code, 1027 for Codex). I did not find whether their cost is inside "cost_usd". Not inferred; listed as an open question.

## 3. Answers to the specific questions

**Is a geometric mean of raw dollars across tests unit-dependent?** Partly. If every agent has a value in every test, multiplying one test's numbers by a constant (dollars to cents, millions of tokens to tokens) multiplies all four agents' geometric means by the same factor. So the order, the frontier and the ratios between agents do not change. But the printed value does change, and it has no unit: in the base case it is 0.98, 0.67, 2.06, 0.90 (my arithmetic), a blend of dollars and millions of tokens. Printing "$0.98 per pass" would be false. The arithmetic mean is fully unit-dependent: with MiniMax in millions of tokens the raw arithmetic means are 2.9, 2.0, 6.9, 2.4; with MiniMax in tokens they become about 1.8 million, 1.3 million, 3.2 million, 1.5 million, i.e. MiniMax alone decides the result (my arithmetic). Never use an arithmetic mean of raw costs. The unit argument breaks completely if any agent is missing a test, so the four-agent set must be complete in every test used (it is, for these six).

**Should cost be normalised within each test?** Yes. Divide each agent's cost per pass by the geometric mean of the four agents in that test, then take the geometric mean of those ratios across tests. Same order as the raw geometric mean, but the axis now reads as "times the typical agent's cost", which is honest and comparable across tests. Per-test indices (my arithmetic):

| Test | OMP | Pi | Claude Code | Codex |
|---|---|---|---|---|
| Harness Leaderboard | 0.982 | 0.939 | 1.083 | 1.002 |
| FrontierHarness v1.1 | 0.905 | 0.898 | 1.427 | 0.862 |
| MiniMax (τ per task divided by score) | 0.979 | 0.714 | 1.762 | 0.812 |
| FrontierHarness v1.0 (median) | 0.912 | 0.467 | 3.523 | 0.667 |
| Composio Kimi K3 | 0.661 | 0.724 | 2.491 | 0.839 |
| Composio DeepSeek | 1.254 | 0.341 | 2.374 | 0.986 |
| Geometric mean (base) | 0.932 | 0.641 | 1.960 | 0.854 |

The base frontier is OMP and Pi (my arithmetic).

**Median against mean.** Normalising removes the scale problem but not the shape problem: a ratio of medians is not a ratio of means, and a few very expensive runs move a mean much more than a median. Since all four agents in v1.0 use the same statistic, the within-test ratio is still a fair comparison inside that test. Keep it, and add a caveat line. Do not compare $4.75 (v1.0) with $0.983 (v1.1) on any axis.

**Mixing tokens with dollars.** Acceptable only after normalising, and only as a relative index. Use MiniMax's weighted cost τ (column "τ per task (M)", which discounts cache reads at "αc = 0.2" and weights output at "αo = 4", per the paper's Table 15 caption "τ uses αc = 0.2, αo = 4"), not raw tokens, because τ is closer to how providers bill. The choice barely matters here (OMP index 0.979 with τ against 0.918 with raw tokens; frontier the same; my arithmetic). Also note MiniMax tokens are divided "by all 230 assigned tasks", so tokens per pass is my division by the score, not a printed figure. The safest variant drops MiniMax from the cost axis and keeps it on the pass axis: same frontier (OMP, Pi; my arithmetic).

**Pass rate.** All six tests have all four agents, so a plain mean of raw rates keeps the differences between agents, but its level (about 60%) is meaningless because tests differ in difficulty (Composio Kimi K3 rates run 68% to 88%, Harness Leaderboard 48% to 51%). Plot each agent's mean distance from the test's four-agent average, in points. Base case: OMP +0.71, Pi +0.11, Claude Code +0.14, Codex -0.96 points (my arithmetic). Equal weight per test also means the two noisiest tests (25 and 30 tasks, single run) drive the order: the spread between agents is 20 points in Composio Kimi K3 and 13 points in Composio DeepSeek, against 3 points on the Harness Leaderboard (my arithmetic).

**Pass-rate intervals.** Needed, and they will cover every gap:

- Per test, 95% Wilson intervals (my arithmetic): FrontierHarness v1.0 OMP 39.2 to 72.6, Pi 42.3 to 75.4, Claude Code 45.5 to 78.1, Codex 48.8 to 80.8; Composio Kimi K3 OMP 70.0 to 95.8, Pi 52.4 to 85.7, Claude Code 56.6 to 88.5, Codex 48.4 to 82.8; Composio DeepSeek OMP 39.2 to 72.6, Pi 48.8 to 80.8, Claude Code and Codex 36.1 to 69.8. Harness Leaderboard: use its own printed "ci". FrontierHarness v1.1: the post says "each pass rate has a 95% interval of about ±10 points, so a gap of a few points is a tie" (curl of the runta.com v1.1 post, work/adv_runta.html), a per-model statement, so for all-models use 62 tasks as the unit as a conservative approximation.
- Combined (equal-weight mean of six, tests independent, tasks as the unit): about ±5.2 to ±5.6 points at 95% (my arithmetic). The four agents' base values span 1.7 points.
- These intervals are unpaired. The same tasks were run by all agents, so paired intervals would be narrower, but only MiniMax prints paired intervals and none is OMP against Pi ("−0.05 pt [−3.93, +3.76] vs. oh-my-pi" is MiniMax Code against OMP).
- An inverse-variance random-effects pool of the centred pass rates finds no spread between tests beyond noise (estimated between-test spread 0.0 points for every agent) and gives the Harness Leaderboard 77% to 79% of the weight. Pooled: OMP -0.68 ±2.29, Pi +0.29 ±2.31, Claude Code +1.51 ±2.27, Codex -0.88 ±2.27 points (my arithmetic). Every interval covers zero.

**Should per-test panels be shown?** Yes, always. Each test's own frontier differs (my arithmetic): Harness Leaderboard Pi and Claude Code; FrontierHarness v1.1 Codex only; MiniMax all four; FrontierHarness v1.0 Pi and Codex; Composio Kimi K3 OMP only; Composio DeepSeek Pi only. Head to head over six tests, OMP has the higher pass rate than Pi in 2 of 6 and the lower cost in 1 of 6; Pi beats Codex on cost in 5 of 6; Claude Code is never cheapest against any of the three (my arithmetic).

## 4. Ranked alternatives

1. **Recommended: panels plus a normalised summary with a frontier tally.** Six small panels (each in its own units, log cost axis, pass-rate intervals, its own frontier), plus one summary panel: x = geometric mean of within-test cost ratios (log scale, 1.0 = typical), y = mean points above or below the test average, with ±95% bars, frontier drawn dashed and labelled indicative, and a text box: "On the frontier in N of 16 variants: Pi 16, OMP 12, Codex 5, Claude Code 3." Pros: honest units, robust cost axis, shows uncertainty, readers see per-test disagreement. Cons: more ink; the summary still treats a 25-task test the same as a 4,095-trial board.
2. **Pairwise dominance table, no averaging.** For each pair, count tests where one beats the other on both pass and cost. Pros: needs no units, no weights, no mean or median choice. Cons: not a single point per agent; ties and partial wins need explaining. Good as a companion table to option 1.
3. **The proposed method as written (raw geometric mean, equal weight).** Pros: simple, same order and frontier as option 1. Cons: the cost number has no unit and must not be printed as dollars; "60.8% pass rate" invites misreading; arithmetic-of-raw-cost sensitivity check is invalid. Acceptable only if relabelled as an index and given intervals, which turns it into option 1.
4. **Weight by trials or inverse variance.** Pros: statistically efficient. Cons: the Harness Leaderboard takes about 78% of the weight, so the "combined" point is essentially one board; trial weights also need a fixed definition (195 tasks x 3 = 585, or "n_scored":4095 over 5 models, which gives different frontiers: Pi and Codex, or Pi and Claude Code; my arithmetic). Better to show the Harness Leaderboard panel itself.
5. **Two summary points, coding tests and tool-use tests.** The two Composio tests are not coding tests: "Coding ability was outside the main scope." and "A software-development benchmark can produce a different ranking." (Composio Kimi K3 page, curl). Coding-only summary (Harness Leaderboard, both FrontierHarness, MiniMax): frontier Pi and Codex; OMP -1.72 points, Pi -1.13, Claude Code +1.25, Codex +1.60 (my arithmetic). Pros: like with like. Cons: tool-use summary rests on 55 tasks in two single runs.
6. **Three large tests only.** Pros: least noise. Cons: drops three of six tests; frontier Pi, Claude Code, Codex, with OMP off it (my arithmetic).

Not acceptable: arithmetic mean of raw costs (unit-dependent, FrontierHarness v1.0 Claude Code at $18.34 dominates); any mixed dollar and token number printed as dollars; comparing v1.0 median cost with v1.1 mean cost on one axis; a frontier with no interval or tally.

## 5. Sensitivity results (my arithmetic, work/adv2/sens.out, extra.out, boot.out)

Cells: mean pass rate (%), cost index. MiniMax cost uses τ.

| Variant | OMP | Pi | Claude Code | Codex | Frontier |
|---|---|---|---|---|---|
| Base: equal weight, normalised geometric mean | 60.76, 0.932 | 60.16, 0.641 | 60.19, 1.960 | 59.09, 0.854 | OMP, Pi |
| Harness Leaderboard normalised within each model first | 60.76, 0.949 | 60.16, 0.624 | 60.19, 1.971 | 59.09, 0.856 | OMP, Pi |
| Leave out Harness Leaderboard | 63.25, 0.923 | 62.11, 0.594 | 61.95, 2.207 | 61.20, 0.827 | OMP, Pi |
| Leave out FrontierHarness v1.1 | 61.45, 0.938 | 60.65, 0.599 | 60.44, 2.089 | 58.69, 0.852 | OMP, Pi |
| Leave out MiniMax | 61.38, 0.923 | 61.35, 0.627 | 60.59, 2.002 | 59.53, 0.862 | OMP, Pi |
| Leave out FrontierHarness v1.0 | 61.58, 0.937 | 60.19, 0.683 | 59.56, 1.743 | 57.57, 0.897 | OMP, Pi |
| Leave out Composio Kimi K3 | 55.31, 0.999 | 57.79, 0.625 | 57.02, 1.868 | 57.31, 0.857 | Pi |
| Leave out Composio DeepSeek | 61.58, 0.879 | 58.85, 0.727 | 61.56, 1.886 | 60.24, 0.829 | OMP, Pi, Codex |
| Weight by attempts (585, 1240, 230, 30, 25, 30) | 55.21, 0.934 | 55.65, 0.865 | 56.95, 1.389 | 57.26, 0.891 | Pi, Codex |
| Weight by tasks (195, 62, 230, 30, 25, 30) | 55.64, 0.964 | 55.01, 0.756 | 56.73, 1.560 | 55.31, 0.879 | all four |
| Three large tests only | 54.41, 0.955 | 54.09, 0.844 | 56.15, 1.396 | 55.51, 0.889 | Pi, Claude Code, Codex |
| FrontierHarness v1.0 and v1.1 as one (half weight each) | 61.52, 0.937 | 60.42, 0.640 | 60.00, 1.908 | 58.13, 0.874 | OMP, Pi |
| One vote per publisher (Runta halves, Composio halves) | 58.81, 0.944 | 58.19, 0.681 | 58.83, 1.796 | 57.49, 0.865 | OMP, Pi, Claude Code |
| Arithmetic mean of normalised cost | 60.76, 0.949 | 60.16, 0.680 | 60.19, 2.110 | 59.09, 0.861 | OMP, Pi |
| Coding tests only (no Composio) | 54.97, 0.944 | 55.57, 0.728 | 57.95, 1.760 | 58.30, 0.827 | Pi, Codex |
| Dollar tests only (no MiniMax) | 61.38, 0.923 | 61.35, 0.627 | 60.59, 2.002 | 59.53, 0.862 | OMP, Pi |

Extra checks: Composio DeepSeek kept for pass rate but left out of cost (Pi caveat): 60.76, 0.879 / 60.16, 0.727 / 60.19, 1.886 / 59.09, 0.829, frontier OMP, Pi. Weight by scored trials (4095, 1240, 230, 30, 25, 30): frontier Pi, Claude Code.

Tally over the 16 table rows: Pi 16, OMP 12, Codex 5, Claude Code 3. Bootstrap over tests (6 tests drawn with replacement, 20,000 draws, seed 1): on the frontier Pi 98.7%, OMP 47.9%, Codex 35.0%, Claude Code 13.3%; 95% range of cost index OMP 0.794 to 1.081, Pi 0.477 to 0.840, Claude Code 1.446 to 2.678, Codex 0.764 to 0.942; 95% range of centred pass rate OMP -2.7 to +5.6, Pi -2.6 to +4.0, Claude Code -1.8 to +1.4, Codex -4.5 to +2.3 points.

Reading: the cost axis is stable (ranges across the 16 rows: Pi 0.594 to 0.865, Codex 0.827 to 0.897, OMP 0.879 to 0.999, Claude Code 1.389 to 2.207). The pass axis is not (centred pass ranges: OMP -1.72 to +1.86, Pi -1.70 to +0.93, Claude Code -0.18 to +1.25, Codex -2.15 to +1.60 points). OMP's frontier place rests on Composio Kimi K3, where it passed 22 of 25.

## 6. What the chart must state

The title must not say "best agent" or "OMP beats Pi". Suggested title: "Pass rate against relative cost, six public tests combined (indicative)". Axis labels: "Cost per pass, relative to the typical agent in each test (geometric mean of six ratios, log scale)" and "Pass rate, points above or below each test's average (mean of six tests)".

Required caveat lines (put all on the chart or directly under it):

1. Six tests by six different setups, with different models, tasks, versions and prices; each test counts once.
2. Cost is a relative index, not dollars: 1.0 is the typical agent within a test.
3. MiniMax reports tokens, not dollars (weighted τ used); FrontierHarness v1.0 reports median cost per pass, the others mean or total-based cost.
4. Composio Kimi K3 costs use a 24-task slice; pass rates use 25 tasks.
5. In Composio DeepSeek, Pi ran on high reasoning instead of max, and 24 of its 30 trials used a different provider.
6. The two Composio tests are tool-use tests, not coding tests.
7. Three tests are single runs of 25 to 30 tasks: one task moves a rate by 3 to 4 points.
8. Pass-rate bars are about ±5 points at 95%; the four agents lie within 1.7 points, so pass rate does not separate them.
9. The frontier changes with the method: Pi is on it in 16 of 16 variants, OMP in 12, Codex in 5, Claude Code in 3. Leaving out Composio Kimi K3 removes OMP.
10. Agent versions differ across tests (OMP 17.4.0 to 18.18.3, Pi 0.80.7 to 1.4.0 where stated; Composio states none).
11. Two publishers have a stake: MiniMax sells MiniMax Code (ranked in its own table), and Composio sells the MCP tool layer its tests use. The Harness Leaderboard is run by Hugging Face, which also makes Oppi, a Pi plugin (not one of the four agents here).
12. Per-test panels show each test's own result; read those first.

## 7. Open questions (not inferred)

- Whether Harness Leaderboard "cost_usd" includes the cost of infrastructure-failed trials (n_infra 469 to 1559). Not found in the read fields.
- No source prints a paired OMP against Pi interval for any of the six tests.
- FrontierHarness v1.1 all-models interval: the post prints only "about ±10 points" per pass rate; no all-models interval was read.
