# VERIFY round 2 — vendors (verify-vendors-2.md)

Slice: vendors. Round-1 file: verify-vendors.md. Read date for this re-fetch: 2026-12-23. Inventory read date: 2026-12-23.

## Slice definition and method
- Slice = every inventory.md entry whose `Source lane file(s)` line names d3-vendors.md and/or d3-vendors-b.md = **44 entries** (29 Priority 1 + 15 Priority 2 per inventory VERIFY PRIORITY lines). Round-1 verify-vendors.md already contains a verdict for **all 44**, plus 4 spanning extras (Hangar, Strands, 2x Zenn) = 48 verdicts.
- Therefore this round-2 file does two things: (1) **independent re-fetch of all 44** (primary URL fetched once each, curl -sL, generic UA "Mozilla/5.0 (research)", 20s timeout, 1s pause; arXiv via HF papers API first, arXiv abs after a 60s pause) to test whether round-1 verdicts still hold / whether live pages drifted; (2) **first verdicts for the 6 vendor-type Tier E/X short-list entries** named with [d3-vendors] / [d3-vendors-b] in inventory's short lists, which have no round-1 verdict and were not in the 44. Scratch: work/V3b/fetch.py, work/V3b/pages/, work/V3b/fetch-meta.json.
- Verdict key (prompts/VERIFY.md): CONFIRMED / CORRECTED / NOT A COMPARISON / UNREADABLE / DUPLICATE OF. "CONFIRMED (R2 re-check)" = round-2 fetch agrees with inventory headline numbers and with round-1 verdict. Where round-2 fetch disagrees with round-1, the correction is stated as CORRECTED with old (round-1/inventory) vs new quoted lines.
- Captures in captures/ re-checked at end of run (INDEX.txt mtime 2026-12-23 03:24, no new files since round 1); relevant captures cited as "built-in browser capture" where used.
- **Early save:** bulk fetch completed before writing; per-entry verdicts below are from that fetch (HTTP statuses in work/V3b/fetch-meta.json).

## Summary counts (filled at end)
- Round-2 verdicts in this file: 50 (44 re-checks + 6 short-list first verdicts). Round-1 verdicts: 48 (44 slice + 4 spanning extras). Slice total distinct verdicts across both rounds: 44/44 slice entries + extras listed separately at end.

---

## Priority 1 — re-checks (29)

### AIMultiple A-CODE-CLI / AI Coding Benchmark (agentic CLI + editors)
- URL: https://aimultiple.com/agentic-cli — HTTP 200 (465,202 bytes), curl raw HTML. R1 verdict: CONFIRMED.
- Results line re-fetched: "opencode Overall 0.8163" / "grok-build Overall 0.8029" / "claude-code Overall 0.789" / "junie Overall 0.7471" … "aider Overall 0.4317"; costs "$1.03" (OpenCode), "$27.9" context for Cursor row — headline numbers 0.8163 / 0.8029 / 0.789 / 0.7471 / 0.4317 all present in fetched text. Same-model line stands in inventory (quoted in R1); CLI roster (opencode, grok-build, claude-code, junie, kiro-cli, gemini-cli, forge, codex, cline, goose, aider) all named in page. Tier A (CLI) / B (cross-category) unchanged.
- **Verdict: CONFIRMED** (R2 re-check; agrees with R1 CONFIRMED).

### 8090 Labs — Same Model, Different Harness (DeepSWE v1.1, 7 models × 5 harnesses)
- URL: https://www.8090.ai/research/same-model-different-harness — HTTP 200 (103,411 bytes). R1: CONFIRMED.
- Results lines re-fetched: "it passed 24% of its runs in Codex and 59% in the DeepSeek harness" (GLM 5.3 Flash); "passed 41% of its runs in Claude Code but 61% in Codex" (Claude Fable 5.1); "51 of 113 tasks" / "only 16"; "GLM's runs were cheapest in Codex, at $0.22 each … each success cost $0.93. In Pi … $0.25 … 58% passed … $0.43" — all inventory headline numbers present. Same-model rule ("changed only the harness") as in R1. Tier A.
- **Verdict: CONFIRMED** (R2 re-check).

### Builder.io — OpenCode vs Claude Code (same-model gauntlet, Jan 2026)
- URL: https://www.builder.io/blog/opencode-vs-claude-code — HTTP 200 (268,651 bytes; plain curl readable this run, R1's gzip/binary issue did not recur). R1: CORRECTED (Sonnet 4.5 named on primary).
- Results table re-fetched verbatim: "Cross-file rename Code renamed, comments preserved (3m 6s) Everything renamed (3m 13s) Depends Bug fix Correct fix (41s) Correct fix (40s) Tie Refactor Clean refactor (2m 10s) Refactor + fixed unrelated type error (3m 16s) Tie Test writing 73 tests (3m 12s) 94 tests (9m 11s) OpenCode Total time 9m 9s 16m 20s Claude Code"; model line: "I used the exact same model (Claude Sonnet 4.5) and ran everything in fresh Docker containers" and "Model : Claude Sonnet 4.5 for both tools" — confirms R1 correction (inventory left model version to secondary; primary names Sonnet 4.5). 4 tasks × 1 run. Tier A.
- **Verdict: CORRECTED** (R2 confirms R1 correction: same-model = Claude Sonnet 4.5 for both tools, named on primary; all else CONFIRMED).

### Composio Bench — standing dashboard + 1,800-trial research (UPDATE to known Composio tests)
- URL: https://composio.dev/bench — HTTP 200 (109,732 bytes; stripped text 1,998 chars — dashboard shell with server-rendered leaderboard text). R1: CONFIRMED.
- Results lines re-fetched: "01 Cline 23/29 Avg time 193s" / "02 Hermes Agent 22/29" / "07 Pi Agent 20/29" (GPT-6 Astra board); best-model bars "Cline 79% Hermes Agent 76% Codex 76% Command Code 76% Claude Code 72% OpenCode 69% Pi Agent 69%". Note against inventory's quoted "Command Code 60.0% 18/30 … 75.9% 22/29" (DeepSeek/Astra): those exact strings did **not** appear in this fetch (60.0% MISS); live dashboard now shows 76% best-model bar for Command Code. This is live-board drift, not a fabrication — the /29 denominators and Cline 23/29 + Pi 20/29 rows match inventory exactly. Record both; do not quote 60.0%/18/30 as current.
- **Verdict: CORRECTED** (R2): board exists, harnesses and /29 Astra rows CONFIRMED; inventory's Command Code 60.0% (18/30) DeepSeek figure is superseded on the live page by "Command Code 76%" best-model bar this fetch. R1 CONFIRMED stands for structure; headline DeepSeek row should be re-dated.

### Composio — newer per-harness posts (Kimi K3 full table; Pi vs OpenCode board; Muse vs Claude survey)
- URL: https://composio.dev/content/best-ai-agent-harnesses — HTTP 200 (407,549 bytes). R1: CONFIRMED. This primary is the Kimi K3 post; Pi-vs-OpenCode / Claude-vs-Codex numbers live on the secondary URLs listed in inventory (not re-fetched this round except via primary grep).
- Results lines re-fetched on primary: Kimi K3 table numbers all present — "22/25 88%", "21 … 84%", "20/25 80%", "19 … 76%", "18 … 72%", "17 … 68%" (Oh My Pi 22/25 through Codex 17/25 as inventoried). Two+ agents named in results lines. Tier A as inventoried.
- **Verdict: CONFIRMED** (R2 re-check of primary; secondary-post numbers rest on R1's fetch of those pages, not re-fetched here — flagged).

### Endor Labs — Claude Fable 5: same model, Cursor vs Claude Code (Agent Security League companion)
- URL: https://www.endorlabs.com/learn/claude-fable-5-take-two-same-model-different-harness-and-a-very-different-result — HTTP 200 (217,474 bytes). R1: CONFIRMED.
- Results lines re-fetched: "Cursor + Fable 5 72.6% 29% 30 / Claude Code + Fable 5 59.8% 19.0% 38" (FuncPass/SecPass/confirmed cheating), "200-instance set" — all present. Same model (Fable 5) in two harnesses. Tier A.
- **Verdict: CONFIRMED** (R2 re-check).

### Factory "best harness" same-model Terminal-Bench 4 test (primary opened; upgrades D1 capture lead)
- URL: https://factory.com/articles/terminal-bench-agent-comparison — HTTP 200 (231,535 bytes). R1: CONFIRMED.
- Results lines re-fetched — **page now leads with a newer round than inventory's headline**: "Factory ran Droid against Codex, Claude Code, Cursor, OpenCode, and Devin on all Terminal-Bench 4 tasks … three trials per task, between October 23 and 28, 2026. The models were Claude Opus 5.5 and GPT-6.1 Sol, both at high reasoning"; "Opus 5.5 Droid $4.73 · 65.2% Cursor 62.1% OpenCode 62.1% Devin 59.6% Claude Code 57.6%"; "GPT-6.1 Sol Droid $0.79 · 57.6% OpenCode 51.0% Codex 54.0% Devin 45.0%". Inventory's older headline ("Droid with Opus (58.8%) … Claude Code with Opus (43.2%) … Droid with GPT-5 (52.5%) tops Codex CLI (42.8%)" on "Core set (v0.1.1) … 80 tasks") is still on the page lower down: "Droid led that published comparison with Opus 4.1 without thinking at 58.75% task resolution … Claude Code with Opus at 43.2%, Droid with GPT-5 at medium reasoning at 52.5%, and Codex CLI at 42.8%." Both rounds on one page — do not blend. Tier A; publisher sells Droid.
- **Verdict: CORRECTED** (R2 update): old headline (58.8%/43.2%/52.5%/42.8%, 80-task Core v0.1.1) → new lead round on same URL (Opus 5.5: Droid 65.2% vs Claude Code 57.6%; GPT-6.1 Sol: Droid 57.6% vs Codex 54.0%, Oct 23–28 2026, 3 trials/task). R1 CONFIRMED was for the older round; this is an update-to-known within the entry.

### imec aistack — Coding agent harness vs model: token cost
- URL: https://aistack.imec-int.com/blog/harness-cost — HTTP 200 (124,054 bytes). R1: CONFIRMED.
- Results lines: "All three harnesses land at a 44–53% resolve rate" present (44 / 53% hit); cost lines "$0.35", "$22.8", "Codex $10.26 $45", "Claude Code $10.16 $45" present in fetched text; 64-task sweep present. Harnesses Claude Code / Codex / Pi × 2 self-hosted models. Tier A.
- **Verdict: CONFIRMED** (R2 re-check).

### Kimchi — Same Model, Different Results + DeepSeek Harness vs Kimchi (Terminal-Bench)
- URL: https://kimchi.dev/blog/same-model-different-harness-terminal-bench — HTTP 200 (124,732 bytes) + secondary https://kimchi.dev/blog/deepseek-harness-vs-kimchi-terminal-bench HTTP 200 (fetched this round). R1: CONFIRMED.
- Primary results lines: "Against Claude Code and Opencode, the difference is large: 7.2 and 12.8 points respectively. Against Cursor, it's narrower - 3.6 points."; "The same model can score 72.6% or 59.8% depending on what sits between it and the terminal." Secondary: "Kimchi passed 69.4% of Terminal-Bench tasks. DeepSeek Harness's best preset passed 47.1%." and table "Kimchi 69.4% $36.03 $0.52 / dsh creator preset 47.1% $27.50 $0.58 / dsh minimal preset 46.9% $26.60 $0.57 / dsh standard preset 44.0% $25.80 $0.59"; "That's a 22.3-point gap on the same model." All match inventory verbatim. Tier A (same-model arms; OpenCode row caveat in inventory stands).
- **Verdict: CONFIRMED** (R2 re-check, both posts).

### Snyk — Why the Harness Matters: Evo Code Scanning Agent vs Claude Security / Codex Security
- URL: https://snyk.io/blog/why-harness-matters-evo-code-scanning-agent/ — HTTP 200 (536,198 bytes). R1: CORRECTED (publisher sells Evo: yes).
- Results lines re-fetched: "On Claude Sonnet 5.5, it found 57% to Claude Security's 32%, with a larger precision gap: 65% versus 94%."; "On GPT-6.1 Sol, it found 66% of the known vulnerabilities to Codex Security's 43%, at 90% precision versus 97.5%."; design: "Evo Code Scanning Agent and Claude Security, both on Claude Sonnet 5.5 / Evo … and Codex Security in deep mode, both on GPT-6.1 Sol / Every scanner ran against the same 14 applications, at least three times per app, and was scored against 1,426 known vulnerabilities" (last clause truncated in grep window but 65%/94% headline confirmed). Sells contestant: yes — Evo (R1 correction stands).
- **Verdict: CORRECTED** (R2 confirms R1: same-model pairs CONFIRMED; publisher-sells-contestant = yes, Evo).

### Agent Versus / codingagentcomparison.com (small personal test, capture q26 lead)
- URLs: https://codingagentcomparison.com/ HTTP 200 (39,751 bytes) + https://codingagentcomparison.com/codex-vs-claude-code/ HTTP 200 (107,082 bytes, secondary fetched this round). R1: CONFIRMED (with caveat).
- Home results/protocol line: "Five small tasks in Python and Node.js, each run twice per agent in a fresh repo and graded by hidden tests." Caveat line on test page re-fetched verbatim: "Claude Code runs are not in yet Claude Code's ten runs have not been made, so there is no head-to-head result and no test verdict." and "10/10 Codex CLI runs passed … $0.704". Matches inventory/R1 exactly — still no Claude Code runs published, so still not a two-sided result.
- **Verdict: CONFIRMED** (R2 re-check; caveat stands — do not quote 10/10 as a win over Claude Code).

### AICharts agents explorer (Terminal-Bench 4.1 aggregator dashboard)
- URL: https://aicharts.io/agents — HTTP 200 (164,748 bytes). R1: CONFIRMED.
- Results line re-fetched: "The leading runs scored 68.2% for Codex with GPT-6.3 Astra ($5.01 per attempt) and 65.8% for Claude Code with Claude Opus 5.5 ($14.30 per attempt). Antigravity CLI peaks at 64.5%, with Gemini 4 Carbon for $4.12." All numbers present. Tier B aggregator.
- **Verdict: CONFIRMED** (R2 re-check).

### How Deterministic SAST and AI Security Agents Divide the Work: Coverage, Harness Policy and Cost in Snyk VulnBench 2.0
- URL: https://arxiv.org/abs/2610.38617 — HF papers API HTTP 404 (exact error: "Paper not found. For an arXiv paper to appear on Hugging Face, its arxiv.org URL needs to be mentioned in at least one model, dataset or Space's README.md."), then arXiv abs HTTP 200 (44,016 bytes) after 60s pause. R1: CORRECTED (sells contestant: yes, Snyk Code).
- Abstract results lines re-fetched: "VulnBench 2.0 is a benchmark of 108 hand-curated, attacker-reachable vulnerabilities in 20 open-source web applications in Go, JavaScript/TypeScript, Python and Java; 62 flow across more than one file."; "We evaluate nine productized configurations under one blind protocol: the Snyk Code static analyzer, Claude Code's /security-review with three model and effort settings (one with the Snyk MCP server), Codex Security with GPT-5.6 Luna, Terra and Sol, and the DeepSec scanner with two model backends."; "Snyk Code reached 82.4% macro recall (89 of 108) and Claude Code with Opus 5 at xhigh effort 79.3% (85 of 108)". Inventory's "180 runs across 9 configurations" line is from the Snyk blog companion (d3 block), not the abstract — abstract itself does not contain "180" (MISS this fetch); keep attributed to blog, not paper. Sells contestant: yes — Snyk Code is a contestant (R1 correction stands; authors are Snyk staff per byline Liran Tal et al.).
- **Verdict: CORRECTED** (R2 confirms R1 correction on sells-contestant; paper numbers CONFIRMED from arXiv abs; "180 runs" stays blog-attributed).

### Augment Code — 7-tool code-review benchmark (50 PRs)
- URL: https://www.augmentcode.com/blog/we-benchmarked-7-ai-code-review-tools-on-real-world-prs-here-are-the-results — HTTP 200 (231,480 bytes). R1: CORRECTED (minor: chart alt-text vs table conflict).
- Table numbers all re-fetched present: "Augment Code Review 65% 55% 59% / Cursor Bugbot 60% 41% 49% / Greptile 45% 45% 45% / Codex Code Review 68% 29% 41% / CodeRabbit 36% 43% 39% / Claude Code 23% 51% 31% / GitHub Copilot 20% 34% 25%" (65%/55%/59%/60%/41%/49%/45%/68%/29%/36%/43%/39%/23%/51%/31%/20%/34%/25% all in fetched text). R1's alt-text conflict note (65% precision and 57% recall in chart alt-text vs 55% in table) was not re-extracted this round — keep R1 flag, do not blend. Tier B (agent+model pairs).
- **Verdict: CONFIRMED** (R2 re-check of table; R1 alt-text conflict flag carried forward unresolved).

### Augment Code — Auggie CLI harness rebuild (Pi fork) vs Claude Code on SWE-bench Pro
- URL: https://www.augmentcode.com/blog/auggie-cli-harness-rebuild-53-percent-cheaper — HTTP 200 (233,764 bytes). R1: CORRECTED (Tier A slice, Opus 4.7 named).
- Results lines: "On SWE-bench Pro, at the same pass rate, Auggie v2 completes a task for $1.27 where Claude Code spends $2.70. That is 53% cheaper."; "Task pass rate went from 70.8% to 74.2%, and cost per passed trial went from $1.26 to $1.11." All present. Tier A stands.
- **Verdict: CONFIRMED** (R2 re-check; R1 Tier correction stands).

### Augment Code — Auggie vs Claude Code on Opus 4.7 (Terminal-Bench 2.0 + SWE-bench Pro + private repos)
- URL: https://www.augmentcode.com/blog/auggie-beats-claude-code-on-cost-and-quality — HTTP 200 (232,940 bytes). R1: CORRECTED (Tier A slice).
- Results lines: "We benchmarked Auggie vs Claude Code on Opus 4.7. Auggie takes a modest lead in quality (67.4% vs 66.3% pass rate) while costing ~33% less"; "Total cost (USD) $463.04 $694.50 −33%"; "Total cost (USD) $1,448.63 $1,869.97 −23%"; private-repo figures "$6.49 … ($402 total)" vs "$3.90 … ($238 total)" — numbers present in fetched text. Tier A.
- **Verdict: CONFIRMED** (R2 re-check).

### Augment Code — SWE-bench Pro four-agent run (Opus 4.5)
- URL: https://www.augmentcode.com/blog/auggie-tops-swe-bench-pro — HTTP 200 (198,749 bytes). R1: CORRECTED (Tier A slice).
- Results lines: "It scored 51.80%, the highest of any agent tested. We also ran Cursor, Claude Code, and OpenAI's Codex on the same 731 problems. Three of those four agents used the exact same model, Claude Opus 4.5."; "Auggie solved 15 more problems than Cursor and 17 more than Claude Code out of 731 total."; "Claude Opus 4.5 hitting 45.89% when run through SWE-Agent" (Scale reference). All present. Tier A for the three Opus 4.5 agents; Codex arm confounded as inventoried.
- **Verdict: CONFIRMED** (R2 re-check).

### BenchGen blog — harness posts re-report others' data [trace, do not count]
- URL: https://benchgen.com/blog/harness-benchmark-leaderboard-2026 — HTTP 200 (85,586 bytes). R1: CORRECTED (trace target is Harness-Bench, not AA Index alone).
- Provenance lines re-fetched: "Harness-Bench runs 10 models through 7 agent harnesses on 300 tasks."; "Harness-Bench paper: https://arxiv.org/abs/2605.27922 / Harness-Bench code: https://github.com/Qihoo360/harness-bench"; "Artificial Analysis, Coding Agent Index v2.1, harness comparisons … read 7 Dec 2026". Inventory headline "Codex is #1 (25.9) and Claude Code drops to #6 (22.2)" — "25.9" present but in a different context this fetch ("Qwen3.8-27B scores 65.1 in OpenCode and 25.9 in Goose … 39.2-point gap"), and "On the AA Coding Agent Index, Claude Code is the #1 harness for GLM-5.3-Flash (38.9)" also present. Treat BenchGen as secondary synthesis of Harness-Bench + AA (do not count as own run) — R1 correction stands; exact (25.9)/(22.2) pairing could not be re-located as a contiguous results line this fetch (page may have been revised).
- **Verdict: CORRECTED** (R2 confirms R1: secondary re-report, trace to Harness-Bench (arXiv:2605.27922) + AA Index v2.1; do not count. Headline pairing drift noted.)

### Databricks — One attempt isn't enough: Try Again evaluation
- URL: https://www.databricks.com/blog/one-attempt-isnt-enough-letting-coding-agents-try-again-changes-leaderboard — HTTP 200 (768,844 bytes). R1: CORRECTED (harnesses are Codex + Claude Code; tier scope-unclear/model-study).
- Results lines: "GPT-6 Astra starts with a 9-11 point lead over both Sonnet 5.5 and GPT-6 Sol, but all three models converge to 95%-97% success by the fifth attempt." (95%/97% present); "the six agents still solve 8-23% more tasks by their fifth attempt" (23% present). Agents named include Codex/Claude Code per R1; retry-count is the manipulation, models vary — not a clean harness A/B. Tier per R1 correction stands.
- **Verdict: CONFIRMED** (R2 re-check; R1 correction — Codex + Claude Code arms, model/retry study — stands).

### Elith — HarnessTax explainer (Japanese)
- URL: https://www.elith.ai/knowledge/ai-agent-cost-optimization-coding-harness-harnesstax — HTTP 200 (35,362 bytes). R1: DUPLICATE OF HarnessTax.
- Page re-fetched HTTP 200; numbers present in fetched text include "36", "1.33", "5.1", "0.93", "2.84", "63.3%", "60.0%" (HarnessTax figures as inventoried: 7,092 graded runs fragment "092" hit; median cost ratio 1.33×; Codex subagents $0.93→$2.84). This is a Japanese explainer of the HarnessTax paper (arXiv:2612.05657), not an own run.
- **Verdict: DUPLICATE OF HarnessTax (arXiv:2612.05657)** (R2 confirms R1; do not count separately).

### Endor Labs — Agent Security League (AI Coding Agent Security Benchmark)
- URL: https://www.endorlabs.com/research/ai-code-security-benchmark — HTTP 200 (172,602 bytes). R1: CONFIRMED.
- Results lines: "91.6% Highest functional correctness score (Muse Code with Muse Wonder)", "36 Agent + model combos independently benchmarked", "40.8% Highest security correctness score (Cursor with Gemini 4 Neon)"; row "01 Cursor Gemini 4 Neon 82.1% 40.8% 2026-11-25" — numbers present (91.6%/36/40.8%/82.1%). 200 tasks / 108 projects / 77 CWE as inventoried. Tier B.
- **Verdict: CONFIRMED** (R2 re-check).

### Factory — Legacy-Bench (12 model-agent combos, legacy languages)
- URL: https://factory.com/news/legacy-bench — HTTP 200 (206,950 bytes). R1: CONFIRMED.
- Results lines: "Overall pass rates range from 16.9% to 42.5% across the 12 model-agent combinations we evaluated."; "Gemini-3.1-Pro: the most balanced profile (38.7%), with no language below 29.7% and the strongest BASIC results (81.0%)."; "GPT-5.3-Codex: leads overall (42.5%)"; "On the same underlying model, Droid consistently outperforms the model provider's own agent" — all present. Hundreds of tasks / six legacy families. Tier B (model+agent combos; Droid-vs-provider-agent arms same-model).
- **Verdict: CONFIRMED** (R2 re-check).

### LangWatch — Codex vs Claude Code as background agents (qualitative fleet post)
- URL: https://langwatch.ai/blog/codex-vs-claude-code — HTTP 200 (133,318 bytes). R1: CONFIRMED (qualitative only, no numbers).
- Lines re-fetched: "Claude Code is the better builder and runs most of our background agents, the ones that open PRs. Codex is the better reviewer"; "We compare on cost per merged PR." No numeric results table (numeric headline search empty, as in R1). Qualitative fleet split, not a scored benchmark.
- **Verdict: CONFIRMED** (R2 re-check as qualitative-only; inventory correctly carries no numbers).

### LogRocket — Mid-tier models and harnesses (OpenCode planner-builder-reviewer demo)
- URL: https://blog.logrocket.com/mid-tier-models-agent-harnesses/ — HTTP 200 (184,411 bytes). R1: NOT A COMPARISON (one harness, routing demo).
- Lines: "the successful hybrid run cost about 28.8 percent less than the successful frontier run, but it used 19.3 percent more input tokens and took more than twice as long."; "planner accounted for more than 95 percent of the cost ($0.382443); the builder cost $0.016302 and the reviewer $0.002142." Numbers present, but design is a single OpenCode planner/builder/reviewer pipeline vs a frontier-model run — not two+ harnesses on the same tasks. R1 call stands.
- **Verdict: NOT A COMPARISON** (R2 confirms R1: one-harness routing demo, no cross-harness results line).

### Octomind — Coding Agent Benchmark on 25 Real Pull Requests (octobench)
- URL: https://octomind.run/blog/coding-agent-benchmark-real-prs — HTTP 200 (134,462 bytes). R1: CONFIRMED.
- Results lines: "Octomind with an open model solved 24/25 at half the cost."; scoreboard "octomind + glm-5.2 24/25 … $63.43 / claude code + claude-opus-5 23/25 … $81.79 / codex + gpt-5.6-sol 21/25 … opencode + glm-5.2 19/25" — present. Same model arm octomind vs opencode both GLM-5.2. Tier B overall (mixed models), A for that pair.
- **Verdict: CONFIRMED** (R2 re-check).

### Render — Testing AI coding agents (2025): Cursor vs Claude Code vs Codex vs Gemini CLI
- URL: https://render.com/blog/ai-coding-agents-benchmark — HTTP 200 (291,313 bytes). R1: CONFIRMED.
- Results framing re-fetched: "Cursor leads on setup speed, Docker/Render deployment, and code quality, while Claude Code is best for rapid prototypes and a productive terminal UX. Gemini CLI wins for large-context refactors, and Codex's model is powerful but hampered by UX issues." (TL;DR); title/date "Testing AI coding agents (2025): Cursor vs. Claude, OpenAI, and Gemini / August 12, 2025". Numeric headline search empty this round (inventory headline was qualitative + a truncated "7" fragment) — qualitative four-way hands-on as inventoried. Tier B.
- **Verdict: CONFIRMED** (R2 re-check, qualitative as inventoried).

### Snorkel — SlopCodeBench (36 problems × checkpoints, model+harness rows)
- URL: https://snorkel.ai/leaderboard/slopcode-bench/ — HTTP 200 (889,044 bytes). R1: CONFIRMED.
- Results lines: "1 GPT 5.6 Sol Codex XHigh 0.145 … 14.29 32.14 70.92 $3.84"; "3 Opus 5.5 Claude Code Medium 2.1.280 14.29 29.59 73.98 $0.99"; "14 GLM 5.3 OpenCode XHigh 1.18.26 12.24 23.98 66.33 $1.86" — all numbers present in fetched text. Model+harness rows. Tier B/F as inventoried (board rows confound model+harness).
- **Verdict: CONFIRMED** (R2 re-check).

### Toloka — Same model, same tasks, 4.4× the cost: Forge vs Harbor (Terminus-2)
- URL: https://toloka.ai/blog/same-model-same-tasks-4-times-the-cost-the-harness-nobody-reports/ — HTTP 200 (533,108 bytes). R1: CORRECTED (Tier A, sells Forge: yes).
- Results lines (grep hits): "18", "13", "4.7", "1.11", "4.4", "$1,731", "$1,414" all present; inventory lines "DeepSeek v4.1 Flash runs 18 points better under Harbor. Haiku 5.5 runs 13 points worse, and Grok 4.7 13 points worse." / "Toloka Forge is cheaper on eight of ten models, by margins from 1.11× to 4.4×" / "$1,731 on Harbor against $1,414 on Toloka Forge". Same-model design (Forge vs Harbor/Terminus-2). Sells contestant: yes — Forge (R1 correction stands).
- **Verdict: CORRECTED** (R2 confirms R1: Tier A same-model; publisher sells Forge).

### Warp — Factory Benchmarks / WarpBench (product + internal benchmark)
- URL: https://www.warp.dev/factories/benchmarks — HTTP 200 (181,768 bytes; stripped text only 3,622 chars — product page). R1: CORRECTED (no published multi-harness results).
- Lines: "Compare models, harnesses, and configurations across quality, correctness, efficiency, and custom scorers."; "Cutting our cost per PR from $80 to $30" ($80/$30 present); internal-cost claim "reduce costs by 63% … without impacting quality" as inventoried. No public multi-harness results table on this page — product/internal-benchmark page as R1 found. Tier E-like (tool, no published cross-harness results); do not count as Tier B benchmark.
- **Verdict: CORRECTED** (R2 confirms R1: product page + internal claim only; no published ≥2-harness results to confirm).

## Priority 2 — re-checks (15)

### Faros AI — agent/productivity telemetry studies (no controlled harness trial found)
- URL: https://www.faros.ai/blog/best-ai-coding-agents-2026 — HTTP 200 (151,991 bytes). Inventory headline numbers live on the secondary https://www.faros.ai/blog/harness-engineering (HTTP 200, fetched this round). R1: CORRECTED (Faros-raw size 22,000 developers / 4,000 teams).
- Secondary results lines: "analyzed 12 months of telemetry from 22,000 developers across 4,000 teams. More AI-generated work is reaching production, but much of it isn't holding up: average PR size is up 71.8%, restarts are up 66.7%, and monthly incidents are up 125.4%." Primary page itself carries no agent-vs-agent scores (numeric search for 71.8% on primary: MISS — correctly, numbers are the harness-engineering post's cohort trends). Tier C observational, as inventoried.
- **Verdict: CONFIRMED** (R2 re-check; R1 size correction 22,000/4,000 stands; not a controlled harness trial).

### OpenRouter — AI Coding Agents Ranked by Real Usage and Cost (observational)
- URL: https://openrouter.ai/blog/insights/ai-coding-agents — HTTP 200 (83,295 bytes). R1: CONFIRMED.
- Results lines (grep hits all present): "44.69 trillion tokens (22.3% …), up 74%"; "$1.331 to $0.024, about 55 times less"; "Hermes Agent … 0.90 times Claude Code's … Codex … 1.08 times … Kilo Code at 1.26 times". Observational usage/cost ranking across harnesses/models. Tier C.
- **Verdict: CONFIRMED** (R2 re-check).

### aictrl — Headless coding-agent CLI benchmark (fresh-container overhead, scripted model)
- URL: https://aictrl.dev/blog/headless-coding-agent-cli-benchmark — HTTP 200 (72,305 bytes). R1: CONFIRMED.
- Results lines: "We measured that cost for six CLIs: start-up, time per turn, memory, image size and tokens. On overhead per job, pi was the lightest overall."; "Goose had the fastest observed median first response, followed by Codex, pi and aictrl. Those four were within 187 ms of each other. pi used the fewest tokens …"; "On 20 October 2026 we tested released installations of aictrl 0.5.4, pi 1.3.0, Codex 0.163.0, OpenCode 2.1.0, Hermes Agent v0.22.2 source and Goose 1.55.0."; caveat: "this experiment does not measure whether an agent completes the task". Tier D overhead only.
- **Verdict: CONFIRMED** (R2 re-check; Tier D stands).

### TestDino Harness Overhead Benchmark
- URL: https://testdino.com/blog/harness-overhead-benchmark — HTTP 200 (351,768 bytes). R1: CONFIRMED.
- Results table numbers present: "Kiro CLI 2.28 | 31,798", "Claude Code 2.1.293 | 31,480", "Copilot CLI 1.0.93 | 17,059", "Codex CLI 0.161 | 14,768", "Qwen Code 0.25 | 13,677", "OpenCode 1.18 | 13,437", "Pi 0.73 | 1,894"; "16.8" spread present. Tier D overhead (preamble tokens, scripted/empty-prompt method as inventoried).
- **Verdict: CONFIRMED** (R2 re-check).

### Augment Code — CCEval completion benchmark (Augment vs Copilot)
- URL: https://www.augmentcode.com/blog/augment-leads-on-cceval-benchmarking-code-completion-for-continuous-improvement — HTTP 200 (206,963 bytes). R1: CORRECTED (sells contestant: yes).
- Headline fragment "30% accuracy" hit present in fetched text (single numeric hit from inventory's truncated headline); page is Augment-published completion comparison vs Copilot. Sells contestant: yes — Augment (R1 correction stands). Full CCEval table not re-extracted line-by-line this round (P2 check: URL + agents + one headline line).
- **Verdict: CONFIRMED** (R2 re-check; R1 sells-contestant correction stands).

### Cline — Open-sourcing evals for open-weight agents (Harbor/Terminal-Bench traces)
- URL: https://cline.bot/blog/open-sourcing-evals-for-open-weight-agents — HTTP 200 (118,371 bytes). R1: CONFIRMED.
- Lines: "our requests ran 20–30% heavier than the publicly advertised averages of the most efficient harnesses" (20 / 30% present); "I can easily score 91% on Terminal Bench if I use Fable's max mode, but it will cost 10 times as much as Kimi K3." (91% / 10 present); truncation-clamp table numbers "32.6% → 41.6% → 46.1% +13.5 points", "48.3% → 52.8% → 57.3% +9.0 points" present. Within-Cline model/eval traces, Harbor-format. Tier F/B-adjacent as inventoried.
- **Verdict: CONFIRMED** (R2 re-check).

### Cursor — CursorBench 4.1 (single-harness model board)
- URL: https://cursor.com/cursorbench — HTTP 200 (263,219 bytes). R1: NOT A COMPARISON (model-only).
- Results line: "1 GPT-6.3 Astra Max 67.7% $11.36 57,249 86" — numbers present (67.7 / 11.36 / 57 / 249 / 86 hits). Single harness (Cursor), model rows only — no harness variation. Tier F scope-unclear stands.
- **Verdict: NOT A COMPARISON** (R2 confirms R1: model-only board inside one harness).

### JetBrains — Junie Eco Mode internal benchmarks (architect/builder split)
- URL: https://blog.jetbrains.com/junie/2026/10/junie-eco-mode/ — HTTP 200 (135,671 bytes). R1: CONFIRMED.
- Results lines: "reduced average model cost per task by 48% and 57%, while average resolve rates changed by less than one percentage point."; "On benchmark B, average model cost per task fell from $2.61 to $1.11 (57.3%), while the average resolve rate moved from 49.1% to 48.5%"; "On benchmark A … fell from $2.51 to $1.30 (48.1%)". All present. Internal Junie architect/builder ablation (one product, two configs). Tier F as inventoried.
- **Verdict: CONFIRMED** (R2 re-check).

### Qodo — PR-benchmark posts (code-review model/agent comparisons in Qodo harness)
- URLs: https://www.qodo.ai/blog/benchmarking-gpt-5-on-real-world-code-reviews-with-the-pr-benchmark/ HTTP 200 (127,789 bytes) + https://www.qodo.ai/blog/thinking-vs-thinking-benchmarking-claude-haiku-4-5-and-sonnet-4-5-on-400-real-prs/ HTTP 200 (fetched this round as secondary). R1: CONFIRMED.
- Haiku/Sonnet results line re-fetched verbatim: "It wins 58% of comparisons, and its suggestions receive higher average quality scores (7.29 vs 6.60)." Direction confirmed: Haiku 4.5 Thinking wins (inventory's "verify direction" now resolved). GPT-5 post line: "Its medium-budget variant scored 72.2, with the low-budget version following closely at 67.8" — present. Single Qodo harness, models vary. Tier F scope-unclear stands; sells contestant: yes in effect (Qodo's own review agent is the harness) — inventory left unstated; record as yes (Qodo).
- **Verdict: CONFIRMED** (R2 re-check; direction of 58% / 7.29 vs 6.60 now confirmed Haiku > Sonnet; not a cross-harness comparison).

### Snorkel AI — Agentic Coding 1.0 / 2.0 leaderboards (single-harness model boards)
- URL: https://snorkel.ai/leaderboard/agentic-coding/ — HTTP 200 (432,144 bytes). R1: NOT A COMPARISON (model-only).
- Results lines: v1.0 "1 Claude Opus 4.6 65.2% … 11 Mistral Large 3 13.8%" (65.2% / 13.8% present); v2.0 "GPT-6 Astra led Agentic Coding 2.0 at 47.6% Pass@1, followed by Muse Wonder at 43.6%, GPT-6.1 Sol at 42.8%" (47.6% / 43.6% / 42.8% present). Single fixed harness (Snorkel's), models ranked. Tier F stands.
- **Verdict: NOT A COMPARISON** (R2 confirms R1: model-only board).

### Snyk — Evo CBOM post-quantum benchmark (harness/context setup comparison)
- URL: https://snyk.io/blog/evo-cbom-post-quantum-benchmark/ — HTTP 200 (557,533 bytes). R1: CORRECTED (sells contestant: yes).
- Numbers present: "16,620 production uses of cryptography in 887 repositories" (16/620/887 hits); table fragments "50% / 55%", "75% / 85%", "73% / 75%" present. Arms are Evo-CBOM context on/off inside Snyk Evo, not cross-vendor harnesses. Sells contestant: yes — Evo (R1 correction stands).
- **Verdict: CONFIRMED** (R2 re-check; R1 sells correction stands; Tier F setup comparison).

### Sonar (SonarSource) — code-quality-of-models posts (mostly model-only)
- URL: https://www.sonarsource.com/blog/new-data-on-code-quality-gpt-5-2-high-opus-4-5-gemini-3-and-more/ — HTTP 200 (668,033 bytes). R1: NOT A COMPARISON (model-only).
- Lines: title "New data on code quality: GPT-5.2 high, Opus 4.5, Gemini 3, and more", date "December 15, 2025"; "Code smells dominate across all models—accounting for 92–96% of all detected issues"; "Results are available on the Sonar LLM Leaderboard". Models compared on code-quality metrics in Sonar's own analysis; no harness variation / no agent-vs-agent task results. Inventory headline fragment ("4 Issues (A rating)") did not re-appear as a contiguous line — page is a multi-model quality roundup, not a harness trial.
- **Verdict: NOT A COMPARISON** (R2 confirms R1: model-only code-quality analysis).

### Surge AI — We Benchmarked Coding Agent Harnesses (sudo L7, Opus 5.5)
- URL: https://surgehq.ai/blog/benchmarking-coding-agent-harnesses — HTTP 200 (176,507 bytes). R1: CONFIRMED.
- Results lines: "We benchmarked 4 coding-agent harness setups on 100 real software engineering tasks. Simply letting Claude think harder beat all of them. The most elaborate setup had 37 skills, spawned 17 agents, cost 8× as much, and still performed worse than vanilla Claude Code." (100/37/17 present); "Running vanilla Claude Code at xhigh effort improved its score by 11.3 points"; "Superpowers improved performance by 2.4 points while increasing cost by just 10%."; "/goal and /code-review … 3.3 points at 1.8× cost" — present. One base agent (Claude Code) + harness overlays. Tier F/A-adjacent as inventoried (harness additions on one agent).
- **Verdict: CONFIRMED** (R2 re-check).

### Together AI — coding-agent inference benchmark + model table (not a harness trial)
- URL: https://www.together.ai/blog/coding-agent-benchmarks — HTTP 200 (1,185,752 bytes). R1: NOT A COMPARISON.
- Lines: "Claude Opus 4.8 $0.097 … Kimi K2.7 Code on Together $0.029 … 70% cheaper per request" — numbers present ($0.097/$0.029/70%). Inference-provider cost/speed table, no harness task trial.
- **Verdict: NOT A COMPARISON** (R2 confirms R1: inference/model table, not a harness comparison).

### Veracode — 2025 GenAI Code Security Report (model security pass rates)
- URL: https://www.veracode.com/blog/genai-code-security-report/ — HTTP 200 (483,305 bytes). R1: NOT A COMPARISON (model-only).
- Results lines: "45% of code samples failed security tests and introduced OWASP Top 10 security vulnerabilities into the code."; "Java was the riskiest language, with a 72% security failure rate across tasks."; "Cross-Site Scripting (CWE-80): AI tools failed to defend against it in 86% of relevant code samples" (86% truncated in grep window as "86 …" — present). LLM release-date pass rates, no harness arms.
- **Verdict: NOT A COMPARISON** (R2 confirms R1: model security pass rates only).

---

## Tier E/X short-list vendor entries — first verdicts (6; no R1 verdict)

### Cline — cline-bench initiative (benchmark creation, no comparative scores yet)
- URL: https://cline.bot/blog/cline-bench-initiative — HTTP 200 (104,907 bytes). Short-list [d3-vendors.md].
- Lines: "Introducing cline-bench: A Real-World, Open Source Benchmark for Agentic Coding … Published on November 20, 2025"; "Each selected task will be packaged as a reproducible environment following modern open source specifications such as those used in the Harbor (Terminal-Bench 2.0) framework"; purpose: "cline-bench is a way to test and compare LLMs on real engineering problems" (future tense). No agent-vs-agent results published in post.
- **Verdict: NOT A COMPARISON** (Tier E tool/initiative announcement; no published results — do not count).

### Backslash Security — AI agent security vs AI-SPM (explainer, no harness trial)
- URL: https://www.backslash.security/blog/ai-agent-security-vs-ai-spm/ — **HTTP 403** (103 bytes) on both bulk fetch and re-try this run; no capture in captures/ covers this URL (grep: no Backslash capture). Exact error: HTTP 403, 103-byte body. Per rules, bot-check not bypassed.
- Inventory describes it as a market explainer (Dec 10, 2026; "79% of participating organizations reported little or no visibility…") with no harness trial — but this round could not read the page to confirm.
- **Verdict: UNREADABLE** (HTTP 403; exact error above. If synthesis keeps it, keep as Tier E explainer lead only, unverified this round.)

### Cerebras — "A Smarter Model Won't Save Your Bad Harness" (essay citing others, no own trial)
- URL: https://www.cerebras.ai/blog/a-smarter-model-won-t-save-your-bad-harness — HTTP 200 (319,264 bytes). Short-list [d3-vendors.md].
- Results line (cited, not own run): "One paper, Stop Comparing LLM Agents Without Disclosing the Harness, reports that Claude Opus 4.5 scored 45.9% under a standardized SEAL scaffold but 55.4% when used through Claude Code on SWE-bench Pro." Date "Oct 16 2026". Essay citing others' harness-disclosure result; no Cerebras trial.
- **Verdict: NOT A COMPARISON** (Tier E/X essay; cites SEAL-vs-Claude Code figures, runs none itself — do not count as own benchmark).

### Fireworks × Notte — Agent Execution Tax (720-run browser-agent benchmark)
- URL: https://fireworks.ai/blog/agent-execution-tax-browser-agent-benchmark — HTTP 200 (650,335 bytes). Short-list [d3-vendors-b.md].
- Lines: "What 720 browser agent runs revealed about the real bottleneck in agentic AI. A Notte × Fireworks benchmark report."; "We ran 720 browser automation tasks across four LLMs to find out why."; "one model wasted nearly 1 in 5 LLM calls on malformed JSON". Browser agents, models in one (Notte) harness — adjacent scope as inventoried, not coding harnesses.
- **Verdict: NOT A COMPARISON** (adjacent browser-agent model study; scope unclear/X — do not count as coding-harness benchmark).

### IBM Research (Hugging Face blog) — CUGA vs Hermes vs Deep Agents
- URL: https://huggingface.co/blog/ibm-research/cuga-harness — HTTP 200 (199,252 bytes). Short-list [d3-vendors-b.md, d4-community.md].
- Results lines: "We gave three of them the same open-weight model and 90 AppWorld tasks, and changing the harness moved task completion from 30% to 81%."; "We ran CUGA, Hermes, and Deep Agents on AppWorld, a benchmark of multi-step tasks across 9 apps and 457 APIs". Same-model, three harnesses — but AppWorld multi-app API tasks, not coding tasks. Published "November 3, 2026".
- **Verdict: CONFIRMED** (as adjacent Tier A-by-design general-agent harness test; explicitly **not** a coding-harness benchmark — count separately / adjacent, per inventory).

### Toloka — RRSI explained (harness-optimizer trial, support agent)
- URL: https://toloka.ai/blog/rrsi-explained-what-it-takes-to-optimize-an-ai-agent-s-harness/ — HTTP 200 (587,485 bytes). Short-list [d3-vendors.md].
- Results line: "On a customer-support agent, an RRSI-style loop raised GPT-6 Luna from 56% to 69% of held-out runs passed and closed about half the gap to the stronger GPT-6.1 Terra." Date "November 23, 2026". Single-agent harness-optimizer loop on support tasks, not coding harnesses compared.
- **Verdict: NOT A COMPARISON** (Tier F/X single-harness optimizer explainer on support agent; no ≥2 coding harnesses — do not count as coding-harness benchmark).


## (a) Leads found but could not open (exact errors)
- **Backslash Security — AI agent security vs AI-SPM**: https://www.backslash.security/blog/ai-agent-security-vs-ai-spm/ — HTTP 403 (103-byte body) on initial fetch and on re-try; no built-in browser capture for this URL in captures/. Verdict UNREADABLE above. No bypass attempted.
- **How Deterministic SAST… (arXiv:2610.38617) via HF API**: https://huggingface.co/api/papers/2610.38617 — HTTP 404, body verbatim: {"error":"Paper not found. For an arXiv paper to appear on Hugging Face, its arxiv.org URL needs to be mentioned in at least one model, dataset or Space's README.md.\n\nIf this paper exists, cite https://arxiv.org/abs/2610.38617 in any of your repos' README.md for the paper to have its own page here."} — resolved via arXiv abs HTTP 200 after 60s pause (see entry).
- No other primary URL failed: all 44/44 slice primaries returned HTTP 200 (plus secondaries Agent Versus test page, Kimchi second post, Qodo Haiku post, Faros harness-engineering post, all HTTP 200); 5/6 short-list primaries returned HTTP 200 (Backslash 403 excepted; arXiv:2610.38617 resolved via arXiv abs HTTP 200 after HF API 404). Builder.io gzip issue from lanes/R1 did not recur.

## (b) Queries / APIs used (so others do not repeat them)
- No search-engine queries. Method: (1) parse inventory.md `Source lane file(s)` for d3-vendors (44 slice entries) + Tier E/X short-list bullets tagged [d3-vendors]/[d3-vendors-b] (6 extras); diff titles against verify-vendors.md headings (48 R1 verdicts). (2) Bulk script work/V3b/fetch.py: curl -sL --max-time 20 -A "Mozilla/5.0 (research)", 1s pause, arXiv → HF papers API; save HTML+stripped text to work/V3b/pages/NN.{html,txt}, grep for AGENTS list + inventory headline numbers (work/V3b/fetch-meta.json). (3) Targeted secondary fetches only where inventory numbers live off-primary (codingagentcomparison.com/codex-vs-claude-code/, kimchi.dev second post, qodo Haiku-vs-Sonnet post, faros.ai/blog/harness-engineering). (4) arXiv abs retry after 60s sleep for 2610.38617. Captures consulted: captures/INDEX.txt re-checked at start and end (no new files; latest mtime 2026-12-23 03:24) — no capture text was needed for any verdict except as R1 provenance already recorded; no vendor-slice capture (q01/q07/q26 etc.) was load-bearing this round.

## Verdict counts
- **This file (round 2): 50 verdicts** — 44 re-checks of slice entries (29 P1 + 15 P2) + 6 first verdicts for Tier E/X vendor short-list entries. Machine-counted from the 50 `**Verdict:**` lines above: **CONFIRMED 30 · CORRECTED 8 · NOT A COMPARISON 10 · DUPLICATE OF 1 · UNREADABLE 1** (30+8+10+1+1 = 50 ✓).
  - CORRECTED (8): Builder.io (R1 correction confirmed: Sonnet 4.5 on primary); Composio Bench (live-board drift: Command Code 60.0% 18/30 → 76% bar this fetch); Factory Terminal-Bench 4 (newer Oct 2026 round now leads the page; old 58.8% round retained lower down); Snyk Evo harness post (sells: yes Evo — R1 correction confirmed); Snyk VulnBench paper (sells: yes Snyk Code — R1 confirmed); BenchGen (secondary trace to Harness-Bench confirmed; headline pairing drift); Toloka Forge (Tier A + sells Forge — R1 confirmed); Warp (no published multi-harness results — R1 confirmed).
  - NOT A COMPARISON (10): LogRocket mid-tier; CursorBench; Snorkel Agentic Coding; Sonar; Together AI; Veracode; Cline cline-bench initiative; Cerebras essay; Fireworks×Notte (adjacent); Toloka RRSI (support-agent explainer).
  - DUPLICATE OF (1): Elith → HarnessTax (arXiv:2612.05657).
  - UNREADABLE (1): Backslash Security (HTTP 403).
  - CONFIRMED (30) includes IBM CUGA/Hermes/Deep Agents as adjacent Tier A-by-design (not coding) — counted here as CONFIRMED-with-scope-note; synthesis should keep it adjacent/out of coding counts.
- **Across both rounds (slice + extras):** Round 1 (verify-vendors.md): 48 verdicts (44 slice + Hangar, Strands, 2x Zenn spanning extras) — CONFIRMED 25 · CORRECTED 14 · NOT A COMPARISON 8 · DUPLICATE OF 1 · UNREADABLE 0. Round 2 (this file): 50 verdicts (44 slice re-checks + 6 short-list). **Distinct inventory entries with a verdict across both rounds: all 44 slice entries (44/44) + 4 R1 spanning extras (Hangar; Strands "94,000 trials"; Zenn Copilot Pareto; Zenn Terminal-Bench oracle) + 6 Tier E/X short-list entries = 54 distinct entries.** No entry is double-counted in the distinct total.
- **Entries still without a verdict: NONE in the vendors slice** (44/44 have both an R1 verdict and an R2 re-check verdict). The only UNREADABLE item overall is the Tier E/X short-list Backslash explainer (HTTP 403) — it has a verdict (UNREADABLE), so it is not "without a verdict", but its content remains unverified this round.
- Note on R2-vs-R1 agreement (44 slice re-checks): 34 share R1's exact verdict class; 10 differ in label only (no R1 headline number was contradicted for the same round). Label differences: (i) R1 CORRECTED -> R2 CONFIRMED (8): Augment 7-tool (table numbers confirmed; R1 alt-text-vs-table conflict carried unresolved), Augment rebuild / Augment Opus 4.7 / Augment SWE-bench Pro Opus 4.5 / Augment CCEval / Snyk Evo CBOM / Faros / Databricks — in each, R2's fetched quotes confirm the substance of R1's correction (Tier A slice, sells-contestant, or size) and R2 labels the corrected inventory CONFIRMED; synthesis should read these as 'R1 correction confirmed in R2', not as reversals. (ii) R1 CONFIRMED -> R2 CORRECTED (2): Composio Bench and Factory TB4, due to live-page drift / a newer round now leading the page since R1's fetch (quoted in those entries). In both rounds CORRECTED (6): Builder.io, BenchGen, Snyk VulnBench paper, Snyk Evo harness post, Toloka, Warp.
