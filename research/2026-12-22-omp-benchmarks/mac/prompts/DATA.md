
---
LANE DATA. Objective: a sourced table of pass rate, average cost per task (or per trial) and cost per pass for four agents (OMP, Pi, Claude Code, Codex) in each of six tests. Write ONLY chart/data.json and chart/data-notes.md (scratch in work/data/). Change no other file. Work limit 30 minutes.

TESTS: Harness Leaderboard (https://huggingface.co/spaces/harness-hub/harness-leaderboard, board v0.1.20), FrontierHarness Eval v1.1 (https://runta.com/blog/introducing-frontierharness-eval-v1-1/), MiniMax Code paper Table 15 (https://arxiv.org/abs/2612.13801), FrontierHarness Eval v1.0 (https://runta.com/blog/introducing-frontierharness-eval/), Composio Kimi K3 (https://composio.dev/content/best-ai-agent-harnesses), Composio DeepSeek V4 Flash (https://composio.dev/content/pi-vs-omp and https://composio.dev/content/best-agent-harness-deepseek-v4-flash).

Start from report.md, frontierharness.md, harness-leaderboard.md, discovery*.md, work/report/*.json, captures/. Then curl the raw page or data for anything missing (arXiv HTML at https://arxiv.org/html/2612.13801 for the full MiniMax table; the Harness Leaderboard /api/index and index/public.json live data).

DEFINITION (Runta): cost per pass = average cost per task divided by pass rate.

data.json: an array of records {test, agent, models, passes, trials, pass_rate, cost_per_task, cost_per_pass, stated (which fields the source states), calculated (which fields you calculated and how), source_url, quote_or_field (exact quote or data field path), cost_covers (what the cost covers: tasks, slice, currency, mean or median, tokens)}.

Leads to VERIFY, not copy: FrontierHarness v1.1 cost per task / per pass: OMP $0.564 / $0.983, Pi $0.563 / $0.976, Claude Code $0.915 / $1.555, Codex $0.573 / $0.937. Composio DeepSeek per success: OMP $0.103, Pi $0.028, Claude Code $0.195, Codex $0.081. Composio Kimi K3 per success: OMP $0.52, Pi $0.57, Claude Code $1.96, Codex $0.66 (the page says costs cover a shared 24-task slice: record that mismatch with the 25-task pass rate).
Still needed: Harness Leaderboard costs from live data (keep v0.1.20 pass rates consistent with the costs; if the board has moved since v0.1.20, say so and give both); MiniMax per-harness token cost (full table); FrontierHarness v1.0 (median cost per pass; per-task cost if given). If a source gives tokens but no dollars, record the tokens, and the published list price separately with its source, and mark any dollar figure as calculated. Never fill a gap with a guess: leave it null and say why.

Also list any other agent that appears with a pass rate and cost in all six tests (names only).

data-notes.md: the full table (24 rows), every gap and why, every mismatch (slices, medians, tokens), whether the Harness Leaderboard moved, and the other-agents list. Plain English, no em-dashes.
