
---
LANE REPORT. Write the final report to report.md in the working folder (create it; there is no earlier local copy, it replaces a cloud draft). Change no other existing file. Scratch notes go in work/report/.

INPUTS (read all of them fully, in chunks if large, before writing):
ADVISOR.md, discovery.md, boards.md, verify.md, frontierharness.md, harness-leaderboard.md, discovery2-code.md, discovery2-web.md, discovery3-papers.md (if present), the *.report.md files, and every file in captures/ (cite those as "built-in browser capture").
Where a lane file's summary line and its detailed section disagree, use the detailed section and say so if it matters (example: discovery2-code.md summary says Strands' plotted six exclude both coding benchmarks, but section (d) shows Terminal-Bench 2.1 is inside the six and only SWE-bench Pro is dropped; the same file's summary says no same-dataset OMP-vs-Pi exists, but section A4 shows Pi on the v2 dataset for 3 models).

QUESTION: Which coding-agent benchmarks on the web, beyond Artificial Analysis, include OMP next to plain Pi and/or Claude Code (CC) or Codex, and what do they show?

STRUCTURE (in this order):
1. Short answer, at most 120 words: how many tests have OMP numbers, how many have both OMP and Pi, and what they show.
2. Table A, one row per test: test + link | who ran it | date | models | tasks/runs | OMP | Pi | CC | Codex | versions | limits. Write "not tested" where an agent is missing. Order rows by evidence strength (strongest first) and say what "strength" meant.
3. Per-model tables for the Harness Leaderboard and FrontierHarness v1.1, plus the Strands per-model points.
4. Cost and time for OMP vs Pi in each test. Never compare v1.0 median cost with v1.1 average cost.
5. OMP's own edit-format test and outside repeats of it, marked as not agent comparisons.
6. Table B: tests with Pi but no OMP, one line each.
7. Boards checked that had neither OMP nor Pi, and what could not be read (with the error).

RULES:
- Count copies once. The Korean page, deuts.org and the Reddit post are all Composio's Kimi K3 test. Check the new leads in captures/l6-* and discovery2-web.md the same way: a page that repeats another test's numbers is a copy, not a new test.
- FrontierHarness Arena is a 25-task sample of v1.1, re-scored. List it under v1.1, not as its own test.
- On FrontierHarness, 61.9% is ZCode's score alone. Pi is 57.7%.
- Harness Leaderboard: use the board's macro score with its interval, plus the read time and the board version.
- Say who sells a competing product (e.g. MiniMax sells MiniMax Code, Strands sells its harness, Composio, SoL-Pi authors built their own Pi-derived harness, the AWS fork's judge is OpenAI's model).
- Cite Artificial Analysis through its coding-agents index page as "Pi, no OMP"; its pair pages returned 404.
- Grok Code Fast 1's 6.7% to 68.3% is measured against patch; plain replace already scored 66.7%.
- Every number must appear in a lane file, a capture or the facts below, with its link. Mark your own arithmetic as "(my arithmetic)". If sources disagree, show both.
- Plain English, full sentences, no em-dashes (use commas, colons or parentheses), no slogans. About 1,200 to 1,800 words plus tables.

TIES AND MARGINS (required):
- Overlapping separate intervals do not prove a tie. The Harness Leaderboard groups harnesses with a paired bootstrap over the same tasks. On Performance across all models its groups put Pi and Claude Code at =7 and oh-my-pi and Codex at =14. Report those groups next to the scores and intervals.
- A group is formed against the first harness in it. So say that oh-my-pi sits in a lower group than Pi. Do not say the board tested OMP against Pi directly, unless a pairwise result for that pair is in the board's /api/index or index/public.json. Look for one (in harness-leaderboard.md, the captures, and if needed by curl of those endpoints) and quote it if it exists; if not, say none was found.
- Where a source gives an interval for the difference, quote it. MiniMax does, but only against its own harness / Claude Code. The AWS fork gives one for OMP vs Codex (+2.22, 95% CI -1.32 to +5.75). Where a source gives only a general margin, quote that. For FrontierHarness v1.1 the margin is about plus or minus 10 points per model pass rate, and "a gap of a few points is a tie".
- For single-run tests of 25 or 30 tasks, say the gap is a few tasks in one run and is too small to settle the order.
- On the Harness Leaderboard, state that OMP costs more per trial than Pi on four of the five models counted (GLM, DeepSeek, Inkling, Qwen4). Flint is the exception (0.194 vs 0.2598); Ripple is deprecated and not counted. Re-verify this against section 5 of harness-leaderboard.md and report any difference.
- Also state that OMP is ahead of Pi on macro score only on Qwen4-35B-A3B (0.5763 vs 0.536) and Inkling-2-Mini (0.4439 vs 0.4377). Re-verify the same way.

EXTRA FACTS FOR TABLE B (from the coordinator; mark each "not re-checked against the raw page" unless a lane file confirms it):
- Composio Bench, https://composio.dev/bench/compare/harnesses, 30 tool-use tasks. DeepSeek V4 Pro: Pi 17/30, Codex 16/30, CC 15/30. GPT-6 Astra (29 tasks): Codex 22, CC 21, Pi 20.
- HarnessTax, https://arxiv.org/pdf/2612.05657: Pi, CC and Codex on SWE-bench Lite and Terminal-Bench.
- NullPilot on Habr, https://habr.com/ru/articles/1119324, 13 Dec 2026: 240 runs, Pi 1.8.0 vs OpenCode and DeepSeek Harness. CSV task with DeepSeek V4.1 Flash: 6/10, 4/10 and 1/10.
- d1-m4ss/harness-benchmark, https://github.com/d1-m4ss/harness-benchmark: Codex, Pi, CC and OpenCode on 2 to 4 tasks.
- Databricks, https://databricks.com/blog/benchmarking-coding-agents-databricks-multi-million-line-codebase, 8 Jul 2026: names Pi; its charts could not be read.
- YuGiMob/pi-edit-benchmark, https://github.com/YuGiMob/pi-edit-benchmark: Pi edit tools only, 3,060 runs.
Note: if a lane file shows one of these also has OMP numbers (e.g. Composio DeepSeek: Pi 20/30, OMP 17/30), it belongs in Table A, not B; record the conflict between the figures.

REQUIRED TESTS FROM L7 (must appear in Table A):
- SoL-Pi (arXiv 2609.20519), EdgeBench (51 public tasks), GPT-5.6 Sol: OMP 26.921, Codex 34.738, Pi 44.833 (Avg. Score). Claude Code was run only with Opus 5 there (Table 2), so it is not in the same comparison. The authors promote their own Pi-based harness (SoL-Pi). Runs per task are not stated.
- The aarora79 fork of aws-samples/sample-agentic-coding-harness-benchmarks, mcp-gateway-registry-v2, 21 tasks, one run each, scored 0 to 100 by a GPT-5.6 Sol judge: OMP vs Pi on claude-opus-5 (82.83 vs 77.62), claude-sonnet-5 (76.97 vs 72.53), claude-haiku-4-5 (56.18 vs 57.26). State plainly that the repository warns against comparing these two tables and quote its line (docs/results-swe3-v2.md: "Different task sets and harnesses, so the scores here do not compare with it."). Also OMP 59.23 vs Codex 61.45 on Qwen3.6-35B-A3B FP8, which the repository keeps out of its charts (do-not-include/) and whose interval for the difference includes zero (+2.22, 95% CI -1.32 to +5.75).
  BEFORE WRITING: open both source tables again (gh api repos/aarora79/agentic-coding-harness-benchmarks/contents/docs/harness-omp-swe3.md and docs/results-swe3-v2.md with -H "Accept: application/vnd.github.raw", ref abdc7c80f5af74f797152fd93244e8cec927150b; also sample run-summary.json / metrics.json files for each side) and confirm that dataset, skill, judge and task reference (ref) are the same for the OMP rows and the Pi rows. Note where the 76.97 claude-sonnet-5 OMP figure comes from (it is not in the quoted headline rows). If any of these differ, move the OMP-vs-Pi pair out of the head-to-head count and say why. Record what you checked in work/report/aws-check.txt and summarise it in the report.

CONFLICTS OF INTEREST (state them in a Table A column or note, only as far as lane files support):
- Hugging Face runs the Harness Leaderboard and also makes Oppi, a Pi plugin ranked on it.
- MiniMax sells the M4 model and MiniMax Code (ranked in its own Table 15).
- Strands (AWS) sells/publishes the Strands harness, which wins its own comparison.
- Composio sells tool-integration products and runs Composio Bench.
- The SoL-Pi authors built SoL-Pi, which wins their Table 1.
- The AWS fork's judge is OpenAI's GPT-5.6 Sol via Codex, and Codex is a contestant.
Say what each one is.

COUNTING: the short answer's count of tests must equal the number of rows in Table A, and must separate (i) tests with OMP and Pi both scored, from (ii) tests with OMP and only other agents (CC, Codex, others).

Before finishing, re-read report.md once against these rules and fix what fails. Your final message is a short summary.
