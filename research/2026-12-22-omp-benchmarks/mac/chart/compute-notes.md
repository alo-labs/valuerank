# Compute notes: how chart/points.json was produced and how it compares with the Advisor

## Run command and output

Command (run from the repository root, exactly as specified):

```
python3 -I chart/compute.py
```

The script uses only the Python standard library. It reads `chart/data.json` (24 records: 6 tests by 4 agents) and writes `chart/points.json`. Fixed seed 1 and 20000 bootstrap resamples throughout, so the output is reproducible. Actual output of the run that produced the current `points.json`:

```
combined (agent, pass %, cost index, on frontier):
  OMP           60.76  0.932  True  passCI [51.29, 73.37] costCI [0.794, 1.081]
  Pi            60.16  0.641  True  passCI [53.17, 68.54] costCI [0.477, 0.84]
  Claude Code   60.19  1.961  False  passCI [52.68, 68.86] costCI [1.446, 2.64]
  Codex         59.09  0.853  False  passCI [51.76, 67.08] costCI [0.764, 0.943]
frontier: Pi, OMP
variant tally (of 16): {'OMP': 12, 'Pi': 16, 'Claude Code': 3, 'Codex': 5}
bootstrap frontier share (20000 draws, seed 1): {'OMP': 0.4388, 'Pi': 0.988, 'Claude Code': 0.2286, 'Codex': 0.3825}
bootstrap test-only replication: {'OMP': 0.4806, 'Pi': 0.9877, 'Claude Code': 0.1331, 'Codex': 0.3474}
without Composio Kimi K3, frontier: Pi
wrote /Users/shafqat/projects/omp-benchmarks/chart/points.json
```

(The last line is the absolute path on this machine; it follows the script location and is the only machine-specific part of the output. It goes to stdout only, not into `points.json`.)

## Method in plain English

Each of the six tests counts equally in the base case. For each test, every agent's cost per pass is divided by the geometric mean of the four agents' cost per pass in that test, giving a unit-free ratio where 1.0 is the typical agent in that test. The combined cost index is the geometric mean of an agent's six ratios. The combined pass rate is the plain arithmetic mean of the six pass rates in percent, with the MiniMax Score taken as a percent and Pi's MiniMax Score kept at 54.19. An agent is on the frontier if no other agent has both lower or equal cost and higher or equal pass rate with at least one strict; frontier agents are listed cheapest first.

Two cost inputs need naming exactly. MiniMax gives tokens, not dollars, and `chart/data.json` stores its dollar fields as null. The field used is the weighted token cost tau per task (the Table 15 column "tau per task (M)", in million tokens, where cache reads are weighted 0.2 and output 4), parsed from the record's `cost_covers` text ("Weighted cost tau per assigned task: X million tokens") and divided by the Score (`pass_rate`). For OMP that is 6.14 divided by 0.5764, which is 10.6523 million weighted tau tokens per unit Score. FrontierHarness v1.0 publishes a median cost per pass; that median, stored in `cost_per_pass`, is used for that test.

Intervals and frontier shares come from a joint bootstrap: 20000 resamples, seed 1. Each resample draws six tests with replacement (the same draw for all four agents), binomially resamples each drawn test's pass count per agent from its trials and pass rate, then recomputes the combined pass rate and cost index and records who is on the frontier. The cost interval therefore reflects resampling the six tests, and the pass interval reflects both test resampling and binomial resampling of tasks. Interval ends are the 2.5th and 97.5th percentiles. Because the assigned method requires binomial resampling, the headline shares differ from the Advisor's tests-only bootstrap; the test-only replication on the same draws is recorded in `points.json` under `bootstrap.test_only_frontier_share` so the two can be compared directly.

## Comparison with the Advisor, number by number

Advisor numbers are from `chart/ADVISOR.md` sections 3 and 5 and the outputs in `work/adv2/` (`sens.out`, `extra.out`, `boot.out`). "This run" numbers are from the current `chart/points.json`. Pass rates are in percent.

### Combined cost index (base case)

| Agent | Advisor | This run | Difference |
|---|---|---|---|
| OMP | 0.932 | 0.932 | none at 3 decimals |
| Pi | 0.641 | 0.641 | none at 3 decimals |
| Claude Code | 1.960 (brief also allows 1.961) | 1.961 | 0.001, explained below |
| Codex | 0.854 | 0.853 | 0.001, explained below |

### Combined mean pass rate (base case)

| Agent | Advisor | This run | Difference |
|---|---|---|---|
| OMP | 60.8 (60.76 unrounded) | 60.76 | none |
| Pi | 60.2 (60.16 unrounded) | 60.16 | none |
| Claude Code | 60.2 (60.19 unrounded) | 60.19 | none |
| Codex | 59.1 (59.09 unrounded) | 59.09 | none |

### Frontier, tally and the Composio Kimi check

| Item | Advisor | This run | Difference |
|---|---|---|---|
| Base frontier | OMP, Pi | Pi, OMP (cheapest first) | none, listed in cost order here |
| Variant tally (of 16) | Pi 16, OMP 12, Codex 5, Claude Code 3 | Pi 16, OMP 12, Codex 5, Claude Code 3 | none |
| Leaving out Composio Kimi K3 | OMP off the frontier, frontier Pi only | frontier Pi only | none |

### The 16 variants

All 16 variant pass rates match the Advisor's table exactly at 2 decimals, and every variant frontier matches. Cost indices match to within 0.002. The largest gaps are Claude Code under "weight by attempts" (Advisor 1.389, this run 1.391) and Pi under the same variant (Advisor 0.865, this run 0.864). Both come from the same input difference described next, and neither changes any frontier or ordering. The full variant table is in `points.json` under `variants`, with the same values as the Advisor's section 5 table at the stated rounding.

### Bootstrap frontier share (20000 draws, seed 1)

| Agent | Advisor (tests only) | This run, test-only replication | This run, joint (headline) |
|---|---|---|---|
| Pi | 98.7% | 98.77% | 98.80% |
| OMP | 47.9% | 48.06% | 43.88% |
| Codex | 35.0% | 34.74% | 38.25% |
| Claude Code | 13.3% | 13.31% | 22.86% |

The Advisor's 95% cost-index ranges also reproduce under the test-only replication: OMP 0.794 to 1.081, Pi 0.477 to 0.840, Claude Code 1.446 to 2.678 (this run 1.446 to 2.679 with the $1.555 input; see below), Codex 0.764 to 0.942. The centred pass-rate ranges match exactly (OMP -2.7 to 5.6, Pi -2.6 to 4.0, Claude Code -1.8 to 1.4, Codex -4.5 to 2.3 points).

### Per-test frontiers

| Test | Advisor | This run | Difference |
|---|---|---|---|
| Harness Leaderboard | Pi and Claude Code | Pi, Claude Code | none |
| FrontierHarness v1.1 | Codex only | Codex | none |
| MiniMax | all four | all four (Pi, Codex, OMP, Claude Code in cost order) | none |
| FrontierHarness v1.0 | Pi and Codex | Pi, Codex | none |
| Composio Kimi K3 | OMP only | OMP | none |
| Composio DeepSeek | Pi only | Pi | none |

The per-test cost indices in the Advisor's section 3 table also reproduce (for example Composio DeepSeek 1.254, 0.341, 2.374, 0.986), except Claude Code in FrontierHarness v1.1: Advisor 1.427 using $1.55, this run 1.430 using $1.555. See below.

## Differences: which number is right and why

1. Claude Code combined cost index, 1.961 here against 1.960 in the Advisor, and Codex 0.853 against 0.854. The cause is one input. FrontierHarness v1.1 Claude Code cost per pass is $1.55 in the GitHub README at release/v1.1 (quoted in `chart/ADVISOR.md` section 2) and $1.555 in the mer.vin table. The Advisor's scratch script used 1.55. `chart/data.json`, the settled input for this lane, stores 1.555 and records both readings ("the GitHub README row rounds cost per pass to $1.55 while the mer.vin row gives $1.555; the numeric field uses $1.555"). This run reads `data.json`, so it uses 1.555 and gets Claude Code 1.961 and Codex 0.853 (Codex moves only through the shared geometric-mean denominator). Neither number is an arithmetic error: 1.960 is the correct answer for the $1.55 input, and 1.961 is the correct answer for the $1.555 input in `data.json`. Which input is right cannot be settled from the two scripts alone, since $1.55 may be $1.555 rounded to two decimals rather than a different measurement. The right handling is the one `data.json` already takes: use the more precise stated figure, $1.555, record the conflict, and note that the difference (0.001 on the index) changes no frontier, order or tally. The brief's expected values explicitly allow either 1.960 or 1.961 for Claude Code. A scratch replication with the $1.55 input reproduces the Advisor's 1.960 and 0.854 exactly, confirming that this single input accounts for the whole gap.
2. Headline bootstrap shares (OMP 43.88%, Claude Code 22.86%) differ from the Advisor's (47.9%, 13.3%). This is a method difference, not an error in either. The Advisor resampled only the six tests, keeping each test's pass rate fixed. The assigned method for this lane also resamples pass counts binomially within each drawn test, which adds noise that moves the nearer agents on and off the frontier more often. Pi is near 99% under both methods, which is the robust finding. The test-only replication in `points.json` (48.06%, 13.31%, 98.77%, 34.74%) matches the Advisor to within Monte Carlo noise: the replication shares the same draws and seed but consumes no randomness for binomial draws, so its draw sequence differs from the Advisor's, and at 20000 draws the standard error of a share near 50% is about 0.35 points. A separate scratch run that replays the Advisor's boot.py logic draw for draw (seed 1, `random.choice` over the six tests, FH11 Claude Code at $1.55) reproduces the Advisor's shares and intervals exactly, which confirms the replication is measuring the same thing. For the chart, the joint shares are the ones to quote alongside the joint intervals, since both come from the same resamples; the test-only shares are kept as a labelled cross-check.
3. Pass intervals here are wider than a tasks-only calculation would suggest (for example OMP 51.29 to 73.37). That is expected: the joint bootstrap adds test-selection variation on top of binomial noise, so it answers "how much would the combined point move if different tests had been run", not only "how much would it move if the same tests were rerun". The Advisor reports the two pieces separately (tasks-as-unit half widths of about 5 points, and test-bootstrap ranges); this run combines them into one interval as assigned, and `points.json` states the method so the interval is not misread as pure sampling error.
4. One approximation to flag: binomial resampling for the Harness Leaderboard uses its 4095 scored trials with the macro rate as the probability. The macro rate is a mean over tasks of per-task pass shares, not passes divided by trials (OMP 2072 of 4095 is about 50.6%, against a macro of 48.29%), so the binomial spread for that test is approximate. It affects only the width of the Harness Leaderboard contribution to the pass interval, not any point estimate, frontier, tally or share ranking. The same applies in miniature to MiniMax, where Score is an average of normalised verifier scores over 230 tasks rather than a count of passes; using 230 trials is the available analogue and is stated in `points.json`.
5. Rounding: this run rounds cost indices to 3 decimals and pass rates to 2 decimals in `points.json`, as the marks require. Two Advisor table entries differ by 0.001 from a fresh rounding of the same underlying value in a few variant cells (for example three-large-tests Codex 0.889 in the Advisor table against 0.888 here, driven by the $1.555 input). All frontier decisions were made on unrounded values, so no frontier or tally depends on rounding.

## Bottom line

Every Advisor number that the brief lists as expected reproduces: cost index OMP 0.932, Pi 0.641, Claude Code 1.961 (Advisor 1.960 with the $1.55 input), Codex 0.853 (Advisor 0.854); mean pass rate OMP 60.76, Claude Code 60.19, Pi 60.16, Codex 59.09; base frontier Pi and OMP; variant tally Pi 16, OMP 12, Codex 5, Claude Code 3; leaving out Composio Kimi K3 takes OMP off the frontier. The bootstrap Pi share (98.8%) matches the Advisor (98.7%) under both methods; the OMP share is 43.9% under the assigned joint method and 48.1% under the Advisor's tests-only method, and the difference is the added binomial resampling, as explained above.

Sources read for this lane: `chart/data.json`, `chart/data-notes.md`, `chart/ADVISOR.md`, `work/adv2/sens.py`, `work/adv2/boot.py`, `work/adv2/extra.py`, `work/adv2/centred.py`, `work/adv2/rng.py` and their `.out` files. No web page was fetched; every input number comes from those files.
