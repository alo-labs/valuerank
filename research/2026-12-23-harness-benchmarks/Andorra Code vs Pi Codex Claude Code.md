# Andorra Code vs Pi, Codex and Claude Code: every benchmark found (2026-12-22)

Full lane notes (Pi, Ember 1.1 Max): /Users/shafqat/projects/harness-benchmarks/andorra.md on the Mac. Figures below were checked against the built-in browser capture of the Arena page (captures/and-01.txt).

## Benchmarks that score all four
Only one: the **FrontierHarness Arena** "All models" board (https://arena.frontierharness.org/, data/lite.json). Same five open models for every harness (GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Muse Spark Open, Kimi-K3, max effort), 25 tasks x 4 attempts x 5 models = 500 trials each.

| Harness (version) | Pass rate | Cost per task | Cost per pass | Rank by cost per pass (of 30) | Rank by pass rate |
|---|---|---|---|---|---|
| Andorra Code 0.1.23 (community, self-run) | 88.8% (444/500) | $0.159 | $0.180 | 1 | 5 |
| Pi 1.4.0 | 78.2% (391/500) | $0.178 | $0.227 | 5 | 21 |
| Codex CLI 0.164.0 | 79.6% (398/500) | $0.198 | $0.249 | 7 | 17 |
| Claude Code 2.1.308 | 78.4% (392/500) | $0.286 | $0.364 | 26 | 20 |

Andorra Code is first on cost per pass, not on pass rate: Tunc CLI (93.2%), Arcus (91.4%), angelX and hya (89.4%) score higher; all are community entries.
Caveats: community entries are run by their makers and then reviewed (10 Andorra passes were flagged and scored as failures: Stockfish use on the chess task, one online lookup of a test file). Andorra Code also calls its own hosted "Decision Model" (Andorra One) beside the named model; the Arena's cost counts only main-model tokens, so that model's cost is not included. The maker says reproducing its runs is subject to Decision Model quota.

## Benchmarks with Andorra Code against only some of the four
None found. Checked and absent: FrontierHarness Eval v1.0 and v1.1 (full), Terminal-Bench 2.0 to 4.1, SWE-bench, Hugging Face Harness Leaderboard, Vals harness benchmark, Artificial Analysis coding-agents index, Composio tests, OpenBench, and all other lane files.

## Self-published by the maker (Andorra Labs, LLC)
- andorracode.com chart: "Andorra Code solved 92% at $0.026 a task ... of all 23" on the Arena. Matches no current Arena board (likely an older single-model snapshot, model not named). Don't quote it as the Arena result.
- andorracode.com: "165 of 200 solved on SWE-bench Verified, the most of the eight harnesses we ran" (Andorra Code 0.1.13, Nov 2026). The other seven harnesses are not named, so it can't count as a comparison with Pi, Codex or Claude Code.
- Blog, 2026-12-15: Andorra One on vs off, 50 SWE-bench tasks, DeepSeek Flash, 45/50 both ways, 48.9% fewer tokens. Ablation inside one harness.

## Who makes it
Andorra Labs, LLC (andorralabs.com). npm @andorra-labs/code (CLI `andorra`), closed source, Closed Beta; public repo Andorra-Labs/Andorra-Code holds docs and plugins only. Arena submissions PRs #29, #30, #32, #34, #37 by the maker, merged 2026-12-10.

## Searched
Arena JSON and PRs; Google and Bing (built-in browser); GitHub repo and code search; npm, PyPI, crates.io, Hugging Face; HN Algolia; Harbor Terminal-Bench API; the boards above. Bluesky (403), Lobsters (bot check), Harbor Hub jobs (sign-in) and X/LinkedIn could not be read.
