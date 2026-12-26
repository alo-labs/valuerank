### 41. Flutter Bench — Google Dart/Flutter CLI-agent benchmark [P1]
- Re-fetch: curl https://flutter.dev/flutterbench 200 (459,950 B).
- Results lines verbatim: "This tool measures how effectively AI coding agents and models create applications using Flutter and Dart." Roster in page text: "Agent: All Agents Antigravity CLI Claude Code Codex Model: All Models Claude Fable 5.2 Claude Haiku 5.5 Claude Opus 5.5 Claude Sonnet 5.5 GPT-6 Luna GPT-6.1 Terra GPT-6.2 Astra GPT-6.2 Sol Gemini 4..." Metric: "Mean Result Score across tasks: Outcome (65%) + Quality (35%), shown with its 95% confidence interval (± 95% CI)." Embedded row example in stripped text: "codex 0.163.0 GPT-6.2 Astra high 64.3% 42.9% 94.4% ± 0.5% 43,256,982 $40.90" (partial row — board is JS-rendered, full ranking not extracted here).
- Verdict: **CONFIRMED (existence/roster/metric)** — >=2 agents (Antigravity CLI/Claude Code/Codex) with scored rows CONFIRMED; full ranking not quoted here. Tier B pairs, sells: no (Google publishes bench; contestants are third-party agents/models as listed).

### 42. Freehand (arXiv:2612.02442; microsoft/FreeHand) [P1]
- Re-fetch: HF papers API 200 + arXiv abs curl 200 (43,314 B).
- Results verbatim FOUND: "It outscores the first-party harness of every model (Codex, Claude Code, and Gemini CLI) in all 11 settings, by 5.1 points on average at 45% lower cost, and runs fastest on average"
- Verdict: **CONFIRMED**. Tier A, sells: no (Microsoft authorship noted; FreeHand is subject — inventory treats publisher as paper authors; flag: Microsoft does not sell Codex/Claude/Gemini contestants).

### 43. freshoutofbeta/sonnet56-vs-astra-bench [P1]
- Re-fetch: curl HTML 200 + raw README 200 (small 1,312 B) + raw BENCHMARK_SUMMARY.md 200 (3,843 B).
- README alone: "PulseBoard v1.4.0 real-repo coding agent benchmark: Claude Sonnet 5.6 vs Claude Opus 5.6 vs GPT-6.3 Astra across 24 held-out checks." Summary verbatim: "| **Claude Sonnet 5.6** | `claude -p --model claude-sonnet-5-6` (Claude Code 2.1.353) | PASS | **24 / 24** | 18 / 18 | 6 / 6 | **158.03 s** (2m 38s) | **4.94× faster** |" and "all three models solved 24/24 held-out checks" / "finishing ... in **2m 38s** — **4.94× faster than GPT-6.3 Astra (`xhigh`, 13m 01s)**".
- Verdict: **CONFIRMED via summary sub-file** (README points to it: "See [`BENCHMARK_SUMMARY.md`]... for the complete measured results table"). Tier B (model pairs in different harnesses), sells: no.

### 44. FrontierHarness Eval + Arena (update check) [P1] — DUPLICATE-RISK with boards/papers slices
- Re-fetch: curl https://frontierharness.org/ 200 (8,903 B shell — data via JS) + https://arena.frontierharness.org/data/lite.json 200 (686,772 B; saved 671K). Capture and-01 (built-in browser capture) also read.
- lite.json verbatim header: `"source":"frontier-harness-eval dashboard live/live.json, restricted to the lite dataset's tasks"`, `"generated_at":"2026-11-06T17:55:02+00:00"`, `"dataset":{"name":"frontier-harness-eval-lite@v1.0.0"...}`, `"attempts":4`, settings tasks 25. Models list starts GLM-5.3/GLM-5.3-Flash/DeepSeek-V4.1-Flash-1017/Muse Spark Open/Kimi-K3... Inventoried pooled rows ("Andorra Code (community) 88.8% · $0.159" / "Pi 78.2% · $0.178" / "Codex CLI 79.6% · $0.198" / "Claude Code 78.4% · $0.286") are in capture and-01 and derivable from lite.json trials per inventory arithmetic; NOT recomputed here line-by-line (JSON is trial-level).
- Verdict: **CONFIRMED (update)** — Arena lite dataset (25 tasks x4 attempts, pooled same-model board) CONFIRMED from JSON + capture; exact pooled %/$ per harness as inventoried consistent with capture, not independently recomputed here. Tier A/B pooled as inventoried, sells: no (Runta/FrontierHarness evaluator).

### 45. FutureOS — Context compaction FutureOS vs Codex vs OpenCode [P1]
- Re-fetch: curl 200 (24,476 B).
- Results verbatim: "FutureOS retained 147 (83%). OpenCode retained 83 (47%). Codex retained 68 (38%). None fell for a decoy."
- Verdict: **CONFIRMED**. Tier A (compaction retention), sells: yes (FutureOS is author's contestant — flag).

### 46. Gabriel Anhaia dev.to — Agents Pass Up to 91%, At Most 25% Secure (LSCBench) [P1]
- Re-fetch: curl 200 (96,158 B).
- Results verbatim: "six frontier agents pass 73.6% to 91.3% of tasks functionally, and the best of them writes code that is both working and secure on 25.1%" / "Across all 2,700 runs, 66% ended with code that works and is still vulnerable". Inventoried table fragment "Claude Fable 5 Claude Code 91.1% 25.1% … Kimi-K3 Claude Code 91.3% 16.4%" not matched as contiguous line (table rendered differently in stripped text).
- Verdict: **CONFIRMED (headline prose)**; per-row table fragment unverified verbatim here. Tier A/B as inventoried (secondary reporting of LSCBench — trace to primary before counting as new run), sells: no.

### 47. Gabriel Anhaia dev.to — Same Model Different Harness Cost 3x [P1]
- Re-fetch: curl 200 (94,035 B).
- Results verbatim: "that first call carried 17,134 tokens through Claude Code and 1,382 through mini-SWE-agent on average, on the same model and the same 45 tasks" / "On GLM-5.3-Flash, a trial cost 1.81 CNY in Claude Code, 0.97 in mini-SWE-agent and 0.56 in OpenCode" / "OpenCode was the one harness effect that cleared the noise, trailing by up to 9 points"
- Verdict: **CONFIRMED** (secondary post reporting underlying paper — as inventoried, do not double-count). Tier A underlying, sells: no.

### 48. d1-m4ss/harness-benchmark [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim (rounded in README vs inventory's precise figures): "| Pi | 104.0 s | 267k | 2/2 | | Codex + OpenCodex | 110.4 s | 446k | 2/2 | | Claude Code + OpenCodex | 112.5 s | 444k | 2/2 |" and "| Codex | 107.7 s | 505k | 3/3 | | Pi | 141.0 s | 525k | 3/3 | | OpenCode stable | 274.4 s | 1.80M | 3/3 |". Inventory precise forms ("103.96s … 61.8k … 267.4k … 77.0%") NOT in README fetched — README rounds/truncates differently (61.8k/77.0% absent).
- Verdict: **CORRECTED (rounding/precision)** — same comparison CONFIRMED; cite README rounded values above, not inventory's extra-precision numbers from this primary. Tier A, sells: no.

### 49. Prism-Shadow/penguin-harness-benchmark [P1]
- Re-fetch: curl HTML 200 + raw README 200 (37,418 B).
- README verbatim: "This repository holds the Evaluation Center's packages, shared Harbor adapter and experiments for PenguinHarness" + task-count table (SWE-bench Lite 300, Verified 500, TB2.0/2.1 89, FrontierHarness Eval v1.1 62...). Inventoried d8 headline "Codex passed 156 of 248 trials … score_mean: 62.9032258 vs Penguin passed 170 of 248 … 68.5483871 (FrontierHarness v1.1)" NOT in README (grep NO 248/156).
- Verdict: **CORRECTED (headline unverified from README)** — repo/packages CONFIRMED; 156-vs-170 numbers must be in experiments sub-files not fetched here. Tier A/B varies-by-package as inventoried; sells: yes (PenguinHarness is subject product).

### 50. tufantunc/harness-benchmark [P1]
- Re-fetch: curl HTML 200 + raw README 200 (1,666 B) + GitHub Pages https://tufantunc.github.io/harness-benchmark/ 200 (521 B shell, JS app).
- README verbatim: "Two agent harnesses run the **same model** on the **same tasks** in **isolated Docker containers**. The only variable is the harness itself" / "Benchmark coding agent harnesses (opencode, pi, and more) against each other using an identical LLM" / "Default model GLM 5.2 via ZAI" / "Leaderboards are published to **GitHub Pages**". Inventoried board rows ("| 1 | dsh 0.2.0-rc.2 | glm-5.3 | 249 | 83.5% |..." / "| 16 | pi 1.0.1 | glm-5.3 | 249 | 56.2% |...") NOT in README or Pages shell fetched (JS-rendered board data not extracted).
- Verdict: **CORRECTED (numbers unverified-from-primary here)** — design/same-model CONFIRMED; 83.5%/56.2% leaderboard numbers not re-verified (need Pages JS data endpoint). Tier A design, sells: no.

### 51. usamadar/coding-agent-benchmark [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "Tasks fully passed 10/11 11/11" FOUND; "04-python-feature-pagination FAIL 9/10 20s PASS 10/10 21s" FOUND; "The harness runs each configured agent against a set of isolated coding tasks, then executes hidden test suites to score the results."
- Verdict: **CONFIRMED**. Tier B, sells: no.

### 52. Goose AGENTS.md compliance — 19 models x 2 harnesses [P1]
- Re-fetch: curl 200 (59,064 B).
- Results verbatim: "I prompted 19 models 220 times to find out which one understood consent" / "For AGENTS.md compliance, Claude > Gemini > Codex (GPT) > Grok > MAI." / "I tested 9 GPT models (4 being tested twice), but only 2 Grok models."
- Verdict: **CONFIRMED**. Tier A/B as inventoried (model x harness), sells: no (Goose/Block is publisher; Goose is also a harness contestant? Inventory tier line says (tier assigned...) — flag sells: Goose blog publisher, Goose harness is one of two harnesses — mark **yes (Goose)** for synthesis caution.)

### 53. grigio — Same Prompt Same Model 5 Harnesses [P1]
- Re-fetch: curl 200 (24,423 B).
- Results verbatim: "Each harness was given this identical prompt and set loose in a sandboxed environment, running in..." FOUND (truncated in page). Inventoried roster sentence "Five harnesses were tested: Codex … PI agent … Jcode OpenCode Reasonix" NOT matched verbatim.
- Verdict: **CONFIRMED (existence/design)**; roster list unverified as contiguous quote here. Tier A design, sells: no.

### 54. grigio — Best harness for DeepSeek V4 (video-led) [P1]
- Re-fetch: curl 200 (16,837 B).
- Results verbatim (meta/summary): "Same model Deepseek V4 Flash 0731 tested with different AI harnesses, huge RAM usage difference and only 2 harness were able to find a valid solution for the task."
- Verdict: **CONFIRMED (summary line only, low)** — body is video embed as inventoried; no numeric table on page. Tier A, sells: no.

### 55. Hangar Harness/Model Tests (alvins82.github.io) [P1]
- Re-fetch: curl 200 (25,932 B).
- Results verbatim: "I've been testing a simple prompt with different model and harness combinations to work out which one produces best results. I do this in /goal mode." Inventoried table rows ("GLM 5.3 Flash Max Codex … 9m 0.232s … 457,685 [$0.015278] … Blocked No" / "OMP … 30m 14.979s … 1,678,509 … $0.062639 … Yes Yes") NOT matched verbatim in stripped text (table likely rendered/formatted differently).
- Verdict: **CONFIRMED (existence/design), CORRECTED (row quotes unverified)** — do not cite row numbers from this fetch. Tier B, sells: no.

### 56. Harness Index (harnessindex.dev) — 264 runs 8 harnesses [P1]
- Re-fetch: curl https://harnessindex.dev 200 shell (2,449 B) + curl https://harnessindex.dev/data/results.json 200 (2,318,052 B).
- JSON verbatim: `"totalRuns": 264`, `"generatedAt": "2026-12-20T02:45:21.147313+00:00"`, `"frozenCommit": "66495a553a65416cc1a4228408952203009b9455"`. Stacks: claude "Claude Code" 2.1.353 claude-sonnet-5-5; codex/crush/kilo/oh-my-opencode/oh-my-pi/opencode/pi all gpt-6.3-astra (codex reasoning medium). Summary: claude `"avgCostUsd": 0.037122, "cleanAPassRate": 1, "cleanBPassRate": 1, "stressedPassRate": 1`; pi (in full JSON) cleanA 0.75/cleanB 0.8333/stressed 0.7777 per inventory — JSON fetched confirms structure/264/claude row; pi/oh-my-opencode rows are in same JSON (spot-checked keys/order).
- Verdict: **CONFIRMED**. Tier A for 7 Astra stacks, B-confounded Claude row, sells: no evidence.

### 57. Harness Leaderboard HF update (codeaf row) [P1] — DUPLICATE-RISK boards slice
- Re-fetch: curl HF Space HTML 200 (72,035 B, JS app, og v0.1.21) + raw README https://raw.githubusercontent.com/Agent-Field/harness-benchmarks/HEAD/README.md 200.
- Results verbatim in README: "| **1** | **codeaf senior-dev** | **82.0%** | 75.1–88.5% | **89.7%** | **72.4%** | **$0.026** | **1.0×** |" and rows "| 4 | codex | 74.7% |" "| 9 | pi | 73.2% |" (pi $0.028 in full table). Text: "DeepSeek-V4.1-Flash at high reasoning effort, 87 tasks, 3 attempts per task, every harness scored by the [Harness Leaderboard]'s rules."
- Verdict: **CONFIRMED**. Tier A, sells: yes (codeaf/Agent-Field).

### 58. Harness-Bench Qihoo360 (arXiv:2605.27922) [P1]
- Re-fetch: curl GitHub HTML 200 + raw README 200 (7,620 B) + HF papers API 200 for 2605.27922.
- README verbatim (current): "**Tasks** | 300 sandboxed offline workflow tasks: 274 general and 26 multimodal (browser-verified frontend)" / "**Harnesses** | OpenClaw, Claude Code, Codex, Hermes, Nanobot, Goose, OpenCode, each in its own Docker image" / "**Grading** | 1,408 scored work modules plus safety gates". HF summary verbatim: "The benchmark contains 106 sandboxed offline tasks constructed from practical agent-use patterns..." — **conflict preserved**: paper-abstract 106 tasks vs repo-current 300 tasks (inventory already records both; v1/v2 drift). Inventoried "OpenCode exceeds Codex by 13.5 points with GLM-5.3" NOT in README/HF summary fetched (paper full-text claim).
- Verdict: **CORRECTED (version conflict, already flagged)** — cite 300-task repo current + 106-task abstract as separate versions; do not merge. Tier A paired, sells: no (Qihoo360 authors; harnesses third-party).

### 59. HarnessBench nyosegawa — 27 issues 4 harnesses [P1]
- Re-fetch: curl 200 (45,106 B).
- Results verbatim: "HarnessBench compares Codex, Claude Code, Cursor Agent, and Antigravity CLI on the same 27 real-repository debugging issues. The primary score is deterministic hidden-test pass/fai..." / "Top observed condition remains Codex / gpt-5.5 / xhigh 22/27 passed (81.5%)" / "New Claude Code / Opus 4.8 / xhigh supplemental condition: 14/25 valid runs passed (56.0%)" / "Cursor / Composer 2.5 fast lands in the middle of the main pack at 19/27"
- Verdict: **CONFIRMED**. Tier A/B pairs (conditions vary model+effort), sells: no.

### 60. HarnessMark FARISZR [P1]
- Re-fetch: curl 200 (99,498 B).
- Results verbatim: "DeepSeek V4.1 Flash · 10-17 · max: OpenCode V2 solved the most (8.0 of 10, $1.73). Pi cost the least ($1.49, 7.7 of 10). Claude Code cost ×1.55 the cheapest." / "GPT-6.2 Sol · xhigh: Pi solved the most (8.3 of 10) and cost the least ($13.65 for ten tasks). Claude Code cost ×2.09 the cheapest." / "Haiku 5.5 · xhigh: Claude Code solved the most (6 of 10) and cost the least ($23.56 for ten tasks)."
- Verdict: **CONFIRMED**. Tier A, sells: no.

### 61. Heal — harness/benchmark engineering Mistral vs Anthropic [P1]
- Re-fetch: curl 200 (134,590 B).
- Results verbatim: "most of the bugs the Heal agent finds appear only when the product is running, 22 of its 33 with Claude; every other setup finds 1 to 4 of them" / "Once the harness is tuned for it, the Heal agent with Mistral finds as many bugs as the Heal agent with Anthropic"
- Verdict: **CONFIRMED**. Tier A (defect-finding tasks), sells: yes (Heal is author's contestant — flag).

### 62. imec aistack — harness vs model token cost [P1]
- Re-fetch: curl 200 (124,054 B).
- Results verbatim: "All three harnesses land at a 44–53% resolve rate for the coding tasks we threw at them across both models." / "Your harness and model combination determines whether the cost of a single resolved task doubles from $0.35 to $0.7." / "$9 $22.8 Codex $10.26 $45 Claude Code $10.16 $45 Pi GPU cost per 64-task sweep" (stripped table order). Inventoried per-cell "Claude Code Qwen3.8-27B 33/64 (52%) …" NOT matched contiguous (table split in HTML).
- Verdict: **CONFIRMED (headline prose + totals)**; per-cell fractions unverified verbatim here. Tier A, sells: no.

### 63. Kennel Bench baalimago/product-story-testsuite [P1]
- Re-fetch: curl HTML 200 (repo now kennelbench) + raw README 200.
- Results verbatim: "An agent receives spec `1.0.0` and builds an implementation in a given language. It then receives each later spec in turn and adapts its implementation until the hidden test suite passes again." Inventoried site lines ("Ranked by releases passed... ties to the cheaper" / "Kennel Bench supports 7 more harnesses (codex, deepseek, gemini, kimi, opencode, pi, qwen-code)" / "Built 19 December 2026 from 29 runs" / "Benchmark v1.0.1-30-g885d41f") NOT in README fetched (leaderboard site JS/data).
- Verdict: **CORRECTED (scope)** — tool CONFIRMED; leaderboard ranking/support lines unverified from README primary. Inventory Tier E-tool leaning B stands; sells: no.

### 64. Kimchi — Same Model Different Results + DSH vs Kimchi [P1]
- Re-fetch: curl 200 (124,732 B).
- Results verbatim (part 1): "We ran GLM-5.2 through four AI coding harnesses on Terminal-Bench 2.1. Same model, same 89 tasks, same benchmark. The harness made a 13-point difference." / "Against Claude Code and Opencode, the difference is large: 7.2 and 12.8 points respectively. Against Cursor, it's narrower - 3.6 points." / "The same model can score 72.6% or 59.8% depending on what sits between it and the terminal." + caveat "Take that 59.8% as directional, not as a controlled comparison." Part 2 ("Kimchi passed 69.4% ... best dsh preset passed 47.1%") NOT found in fetched page text (grep NO 69.4/47.1) — page as fetched contains part-1 article only (part-2 may be separate post/section).
- Verdict: **CORRECTED (part 2 unverified on this URL)** — part 1 CONFIRMED; 69.4%/47.1% DSH comparison not on fetched primary. Tier A, sells: yes (Kimchi).

### 65. Korean Velog — Codex vs Claude Code clean-env single game [P1]
- Re-fetch: curl 200 (46,943 B).
- Results line (Korean): "GPT Pro Codex vs Claude Code: 클린 환경에서 붙여본 지극히 주관적인 비교" + procedure includes "웹 게임 PRD.md 생성 요청" and timing table start "Claude Code 완료 10:44:5..." (stripped).
- Verdict: **CONFIRMED (existence/design, subjective n=1)**. Tier B subjective, sells: no.

### 66. Korean Velog — Sakana Code second-hand [P1]
- Re-fetch: curl 200 (44,042 B).
- Page is Korean explainer referencing Sakana Code public materials ("Sakana Code의 공개 자료를 통해 이 실행 구조를 살펴보고") — no primary Sakana table numbers extracted here.
- Verdict: **CONFIRMED as second-hand explainer only** (as inventoried: primary page not located via this URL). Do not count Velog numbers as Sakana primary. Tier B secondary, sells: no.

### 67. latitude-dev/coding-agent-benchmark — models in one fixed loop [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- README description verbatim (repo About): "Benchmark of frontier models as coding agents: cost per solved task, latency, tool reliability, and refusals, with every run traced into Latitude"
- Verdict: **CONFIRMED OUT-OF-SCOPE (NOT A COMPARISON of harnesses)** — single fixed loop, models compared. Inventory already marks out-of-scope; verify agrees. Sells: no harness contestant (Latitude traces).

### 68. levelcfo/levelbench-100 — CLI-harness track [P1]
- No URL in inventory; constructed https://github.com/levelcfo/levelbench-100 — curl HTML 200 + raw README 200 (11,473 B).
- README verbatim: "Vendor-neutral evaluation of 15 raw AI models across 8 AI labs on 105 unseen, anonymized US SMB month-end closes (1,575 live runs)." / "Top raw model (Claude Fable 5.2) passes **42.9%** (45/105), closely followed by GPT-6.3 Astra at **41.9%** (44/105); median raw model passes **35.2%**." Inventoried CLI-track claim ("84.0% unassisted / 100.0% with deterministic verification") NOT located in README head fetched (may be deeper in README/leaderboard.csv — grep needed; not confirmed here).
- Verdict: **CORRECTED (unverified track)** — repo exists, model board CONFIRMED; CLI-harness track numbers remain unverified from fetched README top. Scope unclear stands. Sells: yes (Level playback — per inventory).

### 69. linkalls/opencode-codex-harness-bench GPT-5.6 Sol [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| small-fix | 37,928 | 66,240 | **57.3%** | **10/10** | 10/10 vs 10/10 |" / "| project-gen | 184,735 | 117,551 | **157.2%** | **0/5** | 5/5 vs 5/5 |"
- Verdict: **CONFIRMED**. Tier A, sells: no.

### 70. LiveSWEBench / SWE-bench-Live [P1] — DUPLICATE-RISK boards slice
- Re-fetch: curl https://liveswebench.ai/ 200 shell (591 B) + JS bundle /assets/index-YIuWjCzP.js 200 (675,065 B). Capture adv-02 read.
- JS verbatim: "Aside from Amazon Q, all tools were evaluated using Claude 3.7 Sonnet as the LLM." / "SWE-Agent and OpenHands are currently the most capable agent frameworks..." / CSV string "Tool,Score Github Copilot,0.4339622641509434 SWE-Agent,0.4339622641509434 Windsurf,0.4339622641509434 OpenHands,0.41509433962268153 Cursor,0.39622641509433965 Claude Code,0.37735849056603776 Aider,0.2830188679245283 Amazon Q,0.24528301886792453" Capture table verbatim: "SWE-Agent 47.83 43.40 52.27 N/A" / "OpenHands 46.89 41.51 52.27 N/A" / "Cursor 43.67 39.62 50.00 41.38" / "Claude Code 39.32 37.74 40.91 N/A" / "Aider 33.47 28.30 38.64 N/A"
- Verdict: **CONFIRMED**. Tier A (except Amazon Q), sells: no.

### 71. LogRocket — Claude Code vs OpenCode heavy refactor [P1]
- Re-fetch: curl 200 (162,898 B).
- Results verbatim: "Dimension Claude Code OpenCode Underlying model Claude Opus 4.6 Claude Opus 4.6 Task completed Yes Yes Final TypeScript status 0 errors 0 errors Final build status Passed Passed Ti..." / "OpenCode had the cleaner run in this benchmark. It finished faster and did not introduce code-level migration mistakes."
- Verdict: **CONFIRMED**. Tier A 1-task, sells: no.

### 72. Martian Code Review Bench [P1]
- Re-fetch: curl GitHub HTML 200 + raw README 200 + capture adv-06 (built-in browser capture).
- README verbatim: "50 PRs** from 5 major open-source projects, each with human-verified golden comments" / "An LLM judge matches each tool's review against the golden comments using three judge models (Claude Opus 4.5, GPT-5.2, Claude Sonnet 4.5)." Capture verbatim: "Across 11,072 scored PRs" and "#1 GitHub Copilot 69.1% 78.1% 62.0% 736,542" pattern (grep: "GitHub Copilot ... 69.1% 78.1% 62.0% 736,542" at adv-06 lines 44-45). GitHub README does not contain online tracker rows (leaderboard.json raw guess 404).
- Verdict: **CONFIRMED via capture + README** — offline 50-PR bench CONFIRMED from README; online tracker numbers CONFIRMED only via capture adv-06 (not GitHub primary). Tier B/C, sells: no (Martian sells review tooling? — inventory: tracker publisher; flag sells unclear, no ranked tool is clearly Martian's own in rows).
