
---
LANE COMPUTE. Objective: a small, readable Python script chart/compute.py that reads chart/data.json and writes chart/points.json. Write ONLY chart/compute.py, chart/points.json and chart/compute-notes.md (scratch in work/compute/). Change no other file. Work limit 30 minutes. Use only the Python standard library. Run it with `python3 -I chart/compute.py`.

INPUTS: chart/data.json (24 records: 6 tests x 4 agents OMP, Pi, Claude Code, Codex), chart/data-notes.md, chart/ADVISOR.md (its numbers are what you must reproduce), work/adv2/*.py and *.out (the Advisor's scratch scripts and their outputs; read them to match its method).

METHOD (settled, do not change):
- Each of the six tests counts equally.
- Cost per test: each agent's cost per pass divided by the geometric mean of the four agents' cost per pass in that test. MiniMax gives tokens, not dollars: use its weighted token cost per task divided by its score (as the Advisor did; say exactly which field). FrontierHarness v1.0 uses its median cost per pass.
- Combined cost index per agent: geometric mean of its six per-test ratios. 1.0 = average of the four agents in the same test.
- Combined pass rate per agent: plain arithmetic mean of its six pass rates in percent (MiniMax score taken as a percent). Keep Pi's MiniMax score at 54.19.
- Frontier (Pareto): an agent is on it if no other agent has both lower-or-equal cost index and higher-or-equal pass rate with at least one strict. List frontier agents in order of cost.
- 95% intervals on both axes: bootstrap over tasks where pass/trial counts are available (binomial resampling of each test's passes per agent), and for cost resample the six tests (or state the method you used). Name the method and the number of resamples (at least 10000, fixed seed) in points.json.
- 16 variants: reproduce the Advisor's 16 ways of combining the tests (as listed in ADVISOR.md, e.g. leave-one-test-out, mean vs geometric mean, with and without MiniMax, deviation form). For each give its name, the four points and who is on the frontier. Tally how many variants each agent is on the frontier.
- Bootstrap share: fraction of bootstrap resamples in which each agent is on the frontier.
- Per-test frontier: for each of the six tests, in its own units (cost per pass in dollars; tokens for MiniMax; median dollars for FH v1.0), which agents are on the frontier.

EXPECTED (from the Advisor, to reproduce): cost index OMP 0.932, Pi 0.641, Claude Code 1.960 or 1.961, Codex 0.854. Mean pass rate OMP 60.8, Claude Code 60.2, Pi 60.2, Codex 59.1. Base frontier Pi and OMP. Variant tally Pi 16, OMP 12, Codex 5, Claude Code 3. Bootstrap Pi 98.7%, OMP 47.9% (your bootstrap may differ slightly; say so). Also check: leaving out Composio Kimi K3 takes OMP off the frontier.

points.json: {method: {...plain-English description of every step...}, combined: [{agent, cost_index, cost_ci95:[lo,hi], pass_rate, pass_ci95:[lo,hi], on_frontier}], frontier: [...], variants: [{name, description, points:[...], frontier:[...]}], variant_tally: {...}, bootstrap: {resamples, seed, frontier_share:{...}}, per_test: [{test, units, n_tasks, models, source_url, points:[{agent, pass_rate, cost}], frontier:[...]}], without_composio_kimi: {frontier:[...]}}.

compute-notes.md: the run command and its output, a table comparing every computed number with the Advisor's, and for any difference which one is right and why. Plain English, no em-dashes.

PACING: write a first compute.py and points.json within 10 minutes, then refine.
