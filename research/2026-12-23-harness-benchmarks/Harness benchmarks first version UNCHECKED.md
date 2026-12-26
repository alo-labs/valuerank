# Coding agent harness benchmarks: first version (NOT YET CHECKED), 2026-12-22 17:10 UTC

Built by Pi lanes on the Mac (Ember 1.1 Max). The full merged list (inventory.md, 430 entries, 1.5 MB) and its index (inventory-index.md) are in /Users/shafqat/projects/harness-benchmarks/ and will be copied here when the Mac run ends. The checked report follows.

## Counts
- 430 distinct finds merged (keyed on URL plus owner). 393 are new versus the earlier OMP report.
- By tier: A same model, different harnesses 107; B agent+model pairs (confounded) 204; C observational (e.g. GitHub PR studies) 13; D overhead only (tokens, start-up) 14; F ablation inside one harness 59; E tools with no results 19 (not counted); X adjacent/out of scope 14 (not counted).
- First source check (8 verify lanes; one still running): 266 confirmed, 25 corrected, 32 not a comparison, 10 unreadable, 1 duplicate, 96 not reached yet.
- Real comparisons (tiers A to D and F, minus "not a comparison" and duplicates): 373.

## Standing boards and arenas (most important)
- Terminal-Bench, tbench.ai: agent column on every version; 4.1 has 75 rows and 8 agent labels, 2.0 has 142 rows and 43 agents.
- SWE-bench, swebench.com: Verified 180 rows and 77 agent systems; bash-only view is one harness.
- FrontierHarness Eval and Arena, frontierharness.org / arena.frontierharness.org: same five open models for every harness; 38 configurations incl. community entries.
- Harness Leaderboard (Hugging Face), huggingface.co/spaces/harness-hub/harness-leaderboard.
- LiveSWEBench, liveswebench.ai: agent mode, same model.
- Vals Harness Benchmark, vals.ai/benchmarks/harness-benchmark.
- OpenBench, github.com/minghinmatthewlam/openbench.
- AIMultiple A-CODE-CLI, aimultiple.com/agentic-cli: 11 CLIs on the same Sonnet 4.6; OpenCode first (81.6%).
- Composio Bench, composio.dev/bench: nine harnesses on DeepSeek V4 Pro.
- Harness Index, harnessindex.dev: 264 Docker runs.
- HAL (Princeton), hal.cs.princeton.edu: scaffold comparisons.

## Strong same-model studies (tier A, first check passed unless noted)
- Strands Agents (AWS), 94,000 trials: strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice/
- HarnessTax, arXiv 2612.05657: Claude Code, Codex, Pi, 8 models.
- What Does a Harness Buy? Tokens, Mostly, arXiv 2610.04433 (corrected).
- The Scaffold Effect in Coding Agents, arXiv 2607.22585: "up to a 40x difference" in cost.
- When Agents Fail: Model or Harness, arXiv 2610.32483: OpenCode, Codex CLI, Pi CLI; "OpenCode ranks first".
- Freehand, arXiv 2612.02442 (Microsoft; corrected): beats each model's first-party harness.
- Harness or Model?, arXiv 2609.11987; Beyond the Model (NanoHarness), arXiv 2609.32459.
- Markdown Is Not a Firewall, arXiv 2611.27112: four CLIs, security.
- 8090 Labs, Same Model, Different Harness: 8090.ai/research/same-model-different-harness (Codex, Claude Code, OpenCode, Pi on DeepSWE).
- imec aistack, aistack.imec-int.com/blog/harness-cost: Claude Code, Codex, Pi, 64 tasks, 44-53%.
- Kimchi, kimchi.dev/blog/same-model-different-harness-terminal-bench: GLM-5.2 in four harnesses.
- Endor Labs, Cursor vs Claude Code on Fable 5, 200 tasks: functional vs security.
- Snowflake, Benchmarking coding agents: 65 tasks, four harnesses on Opus 5, 84.1% to 85.1%.
- Factory, same-model Terminal-Bench 4 (corrected; Factory sells Droid).
- HarnessMark (fariszr.com/benchmarks): four harnesses, six models, 560 trials (not checked yet).
