I wrote the advice to `chart/ADVISOR.md`. The proposed method is close to sound, but it needs five changes before it goes on a chart. With those changes, the cost side holds up and the pass-rate side does not separate the four agents.

**Verdict on the method as proposed**
- **Geometric mean of raw costs:** changing units in one test (dollars to cents, millions of tokens to tokens) doesn't change the order, the frontier or the ratios between agents. But the printed number mixes dollars with millions of tokens, so it can never be labelled "$ per pass." This only holds while all four agents appear in every test, which they do here.
- **Arithmetic mean of raw costs:** this depends entirely on units. Counting MiniMax in raw tokens instead of millions lets that one test decide the result. Drop this sensitivity check.

**The five changes**
1. **Normalise cost within each test:** divide each agent's cost per pass by the geometric mean of the four agents in that test, then average those ratios across tests. The ranking matches the raw geometric mean, but the axis now means "times the typical agent's cost in that test."
2. **Plot pass rate as distance from each test's average:** show points above or below, not a "60%" figure. In the base case: OMP +0.71, Pi +0.11, Claude Code +0.14, Codex -0.96.
3. **Draw ±5 point bars (95%) on the combined pass rate:** that is the size of the uncertainty, while the four agents sit within 1.7 points. On pass rate this is a four-way tie.
4. **Always show the six per-test panels:** each test has a different Pareto frontier.
5. **Change the sensitivity checks:** add a bootstrap over tests and a tally of how often each agent lands on the frontier.

**What holds across 16 weighting variants plus a bootstrap over tests (20,000 draws)**
- **Always true:** Pi is always on the frontier and always cheapest. Claude Code is always the most expensive, and OMP always costs more than Codex.
- **Not stable:** OMP is on the frontier in 12 of 16 variants and in 47.9% of bootstrap draws. Leaving out the single 25-task Composio Kimi K3 test moves OMP from first to last on pass rate and takes it off the frontier.
- **Coding tests only (dropping both Composio tests):** the frontier becomes Pi and Codex.

**Other answers**
- **Median vs mean:** FrontierHarness v1.0 is only compared inside its own test, never against v1.1's mean costs.
- **Tokens vs dollars:** MiniMax uses its weighted token cost (τ), which counts only as a relative index.
- **Intervals:** the per-test 95% intervals are also in the file. The two Composio tests are tool-use tests, not coding tests.

**Ranked alternatives**
1. Per-test panels plus the normalised summary and frontier tally (recommended).
2. A pairwise table counting which agent beats which on both measures.
3. The original method, relabelled as an index.
4. Weighting by trials or by precision (in practice this hands the result to the Harness Leaderboard).
5. Separate coding and tool-use summaries.
6. The three large tests only.

The file also has the 12 required caveat lines, a suggested title and axis labels, and three open questions. One is whether the Harness Leaderboard's total cost includes trials that failed on infrastructure; I couldn't find out.

I re-read every input this session: the Harness Leaderboard via its API, FrontierHarness v1.1 via `gh`, and the MiniMax paper, FrontierHarness v1.0 and the Composio pages as raw HTML. Each value is quoted with its source line, and both relevant browser captures agree. No page failed to load. One finding: the board's all-models cost per pass is the plain average of the five per-model values, not total cost over total passes, but using either form doesn't change the result.

Scratch scripts and their outputs are in `work/adv2/`; no other file was changed.

<!-- tool calls: {"bash": 59} -->
