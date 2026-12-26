
---
LANE CHART. Build a Pareto frontier chart, pass rate against cost per pass, like FrontierHarness's own chart, aggregating the six tests that score all four agents (OMP, Pi, Claude Code, Codex). Write ONLY inside chart/. Do not change any other file.

THE SIX TESTS (from report.md Table A; take every number from report.md or its sources: frontierharness.md, harness-leaderboard.md, discovery.md, discovery2-web.md, discovery3-papers.md, work/report/*.json, captures/):
1. Harness Leaderboard (all-models macro pass rate; cost per trial all efforts)
2. FrontierHarness Eval v1.1 (pass rate; average cost per pass)
3. MiniMax Code paper Table 15 (pass rate; tokens per task only, no dollars)
4. FrontierHarness Eval v1.0 (Kimi K3; pass rate; median cost per pass)
5. Composio Kimi K3 (pass rate; cost per success)
6. Composio DeepSeek V4 Flash (pass rate; cost per success)

STEP 1. chart/data.json: for each test and each of the 4 agents: pass_rate, cost_per_pass, unit, how derived ("printed" or "derived: X / Y"), and source file:line. Cost per pass = printed figure where one exists; otherwise cost per trial or per task divided by pass rate (mark derived). MiniMax: tokens per task divided by pass rate (unit tokens). If any value cannot be found in the sources, write null and say so; never invent or estimate one.

STEP 2. Aggregate, because units differ by test (dollars, medians, tokens):
- y = unweighted mean pass rate over the tests the agent has.
- x = relative cost: for each test, agent cost_per_pass divided by the geometric mean of the four agents' cost_per_pass in that test; then the geometric mean of those ratios over the tests. 1.0 = average cost. Log scale.
- Mark the Pareto frontier: agents not beaten on both higher pass rate and lower relative cost; draw the frontier as a step line.
- Also compute the same aggregate over the five dollar tests only (MiniMax left out) as a check, and say in the page whether the frontier changes.
Write chart/aggregate.json with every intermediate number.

STEP 3. chart/index.html, one self-contained page (inline SVG and script, no remote fetch; fonts from fonts.googleapis.com allowed). Begin with <!DOCTYPE html>; <title>OMP, Pi, Claude Code and Codex: pass rate against cost</title>, then <meta name="claude:search" content="..."> (2 to 4 plain sentences on what the chart shows). Contents:
- Title stating the finding in plain words (e.g. which agents are on the frontier).
- Main chart: the aggregate scatter, x relative cost (log, lower is better, labelled "Cost per pass, relative to the average of the four agents"), y mean pass rate %, each agent labelled in place (no legend), frontier step line in an accent colour.
- Below: six small panels, one per test, raw cost per pass (with unit) against pass rate, frontier marked, test name linked to its source page (links from report.md).
- A short "How this was built" note: which tests, the relative-cost method, that MiniMax costs are tokens and FrontierHarness v1.0 uses medians, that Harness Leaderboard cost per pass is derived from cost per trial, that the tests use different models and task sets so this is an indicative aggregate, and the five-test check result. Data read 22 December 2026.
- Style: white ground, ink #13242e, Overpass font (Google Fonts) with system fallback, one accent magenta #d6127e for the frontier, muted points. Draw SVG at its clientWidth with a ResizeObserver; readable at 360px wide; works with data-theme dark/light (use light-dark() colours); script last in body, wrapped in { }. No em-dashes. No process words (lane, coordinator, file paths) in the page.
STEP 4. If node playwright is available (require('playwright')), save chart/chart.png of the page at 1200 px wide, deviceScaleFactor 2. Skip if not available.
Finally write chart/chart-log.md: the table of all 24 values with sources, the aggregate result, the frontier, and the five-test check.
