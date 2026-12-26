# Verify — boards (standing leaderboards, arenas, dashboards)
Verify run read date: 2026-12-23. Slice: every inventory entry whose Source lane file(s) includes d1-boards.md or d1-boards-b.md = 48 entries (42 Priority 1, 6 Priority 2; no Priority 3 in this slice). Inventory Counts calls 46 of these "board" by earliest sort type; the 2 Factory entries (L1312, L1871) are counted there as vendor — verified here in full because the boards lane owns the lead, flagged to avoid double-counting with verify-vendors.md.
Method: curl raw HTML/JSON/API/gh with generic UA "Mozilla/5.0 (generic research fetch)", HTTP status recorded per entry; JS-shell pages followed to their bundle/JSON endpoint; built-in browser captures cited where curl cannot render. Scratch in work/V1/fetch/.
Verdict key: CONFIRMED=CORRECTED values match inventory (minor live-board drift noted) / CORRECTED=material old-vs-new shown / NOT A COMPARISON / UNREADABLE / DUPLICATE OF.
Summary counts at end of file.

---

### AIMultiple A-CODE-CLI / AI Coding Benchmark (agentic CLI + editors)
- URLs: https://aimultiple.com/agentic-cli + https://aimultiple.com/ai-coding-benchmark — curl raw HTML **HTTP 200** both (465,202 / 360,024 bytes downloaded).
- Publisher/date: AIMultiple, unchanged. Results line (two+ agents): "opencode Overall 0.8163 opencode Backend 0.7733 opencode UI 0.9167 grok-build Overall 0.8029 grok-build Backend 0.7542 grok-build UI 0.9167 claude-code Overall 0.789" and "junie … forge 0.7181 … codex 0.6646 … cline 0.6437 … goose 0.625 … aider 0.4317" — all match inventory verbatim.
- Same-model: "All nine cleanly-running agents use the same Sonnet 4.6, yet backend ranges from Opencode's 77.3% down to Goose's 55.4%." Headline: "Opencode wins on all three at once: top combined score (81.6%), the lowest cost of any capable agent ($1.03 per task)".
- Tier A (CLI) / B cross-category as inventoried. Publisher sells contestant: no.
- **Verdict: CONFIRMED** (Priority 1, all fields checked; confidence high).

### FrontierHarness Eval + FrontierHarness Arena (update check)
- URLs: https://frontierharness.org/ (HTTP 200, JS shell) + https://frontierharness.org/leaderboard/eval-data.json (HTTP 200) + https://arena.frontierharness.org/data/lite.json (HTTP 200).
- Eval JSON GENERATED_AT "2026-08-22T16:04:57" model field "k3"; harnesses: "codex 66.7%, dsh-creator 63.3%, claude-code 63.3%, pi-responses 60.0%, dsh-ptc 60.0%, dsh-standard 60.0%, oh-my-pi 56.7%, kimi-code 56.7%, dsh-minimal 56.7%, exo 53.3%, opencode 50.0%, hermes 50.0%" (pass_rate×100) — matches inventory's 12-harness v1.0 list.
- Arena lite.json: generated_at "2026-11-06T17:55:02", dataset "frontier-harness-eval-lite@v1.0.0", settings tasks=25 attempts=4, **38 harnesses, 7 models** (5 pooled: glm-5.3, glm-5.3-flash, deepseek-v4.1-flash-1017, muse-spark-open, kimi-k3; + deepseek-v4.1-flash-1214 pooled:false, swe-2-1 pooled:false) — matches inventory. Meta description on homepage: "Benchmark of 21 AI coding agent harnesses, including Claude Code, Codex CLI and OpenCode, on 5 models and 62 tasks."
- Pooled arena pass rates in inventory for Pi/Codex/Claude Code/Andorra were capture-derived (built-in browser capture and-01.txt); lite.json trials not recomputed here, but harness/model/task structure re-read from raw JSON confirms the board exists as described. Tier A. Publisher sells contestant: no.
- **Verdict: CONFIRMED** (Priority 1; JSON endpoints re-read; arena pooled %s rest on capture and-01, noted).

### Harness Leaderboard (HF, update) — roster/v0.1.19-20 facts
- URLs: https://github.com/Agent-Field/harness-benchmarks README raw (HTTP 200) + HF spaces API (HTTP 200); gh: `"pushed_at":"2026-11-27T02:30:37Z","updated_at":"2026-11-29T06:14:01Z"` — matches inventory date 2026-11-29.
- Results lines: "| **1** | **codeaf senior-dev** | **82.0%** | 75.1–88.5% | **89.7%** | **72.4%** | **$0.026** | **1.0×** |" ; "| 4 | codex | 74.7% |" "| 4 | opencode | 74.7% |" "| 4 | claude-code | 74.7% |" ; "| 9 | pi | 73.2% | 65.1–80.8% | 85.1% | 58.6% | $0.028 |". Size line: "DeepSeek-V4.1-Flash at high reasoning effort, 87 tasks, 3 attempts per task, every harness scored by the [Harness Leaderboard](https://huggingface.co/spaces/joelniklaus/harness-leaderboard)'s rules."
- Note (not a correction to numbers): README links the board as spaces/joelniklaus/harness-leaderboard while inventory primary URL is spaces/harness-hub/harness-leaderboard — same board, two space slugs; record both. Tier A; publisher sells contestant: yes — codeaf.
- **Verdict: CONFIRMED** (Priority 1; confidence high).

### LiveSWEBench / SWE-bench-Live
- URLs: https://liveswebench.ai/ HTTP 200 but 591-byte JS shell; bundle /assets/index-YIuWjCzP.js HTTP 200 (675,065 bytes) re-read. Results CSV in bundle: "Github Copilot,0.4339622641509434 SWE-Agent,0.4339622641509434 Windsurf,0.4339622641509434 OpenHands,0.41509433962264153 Cursor,0.39622641509433965 Claude Code,0.37735849056603776 Aider,0.2830188679245283 Amazon Q,0.24528301886792453" and "Aside from Amazon Q, all tools were evaluated using Claude 3.7 Sonnet as the LLM." — matches inventory.
- Capture cross-check (built-in browser capture adv-02.txt): "SWE-Agent 47.83 43.40 52.27 N/A"; "OpenHands 46.89 41.51 52.27 N/A"; "Cursor 43.67 39.62 50.00 41.38"; "Claude Code 39.32 37.74 40.91 N/A". Task N still not on page/bundle extract — inventory's "exact N not in snippets" stands. Tier A (agent/edit), publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1; bundle+ capture; task count remains unpublished on fetched surface).

### OpenBench (Harness Bench)
- URLs: https://openbench.run/openbench/ HTTP 200 (409,355 bytes) + https://github.com/minghinmatthewlam/openbench HTTP 200.
- Header: "Compares coding-agent harnesses while holding the model and task fixed. Each board is one result-sealed bundle. 8 harnesses 4 models 5 result-sealed bundles 771 valid result rows 699 matched result rows updated 2026-07-21" — verbatim match.
- Results rows: "cursor 85.7% 72.2%–93.3% 36/42 42.9s", "claude 76.2% 61.5%–86.5% 32/42 58.8s", "pi 76.2% 61.5%–86.5% 32/42 39.7s", "codex 73.8% 58.9%–84.7% 31/42 94.6s" — match inventory lines exactly. Tier A per-bundle; publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1; confidence high).

### Vals Harness Benchmark
- URL: https://www.vals.ai/benchmarks/harness-benchmark curl raw HTML HTTP 200.
- Header: "Harness Benchmark Updated 12/9/2026" / "How do harnesses compare when run using fixed models on coding tasks?" Tasks: "The benchmark includes a total of 155 tasks, taken from five coding benchmarks: Code Migration : 25 tasks ProgramBench : 30 tasks SWE-bench Multimodal : 40 tasks Terminal-Bench 4 : 35 tasks Vibe Code Bench : 25 tasks" (rendered truncated at line wrap but numbers identical).
- Boards: "1 Gemini 4 Neon (Medium) Antigravity 54.87% $7.12 42m57s", "2 Gemini 4 Neon (Medium) OpenCode 53.64% $4.73 22m06s", "3 Gemini 4 Neon (Medium) Pi 53.01% $5.08 37m03s"; "1 Claude Opus 5.5 (Medium) Pi 63.60% $19.95 1h03m", "3 Claude Opus 5.5 (Medium) Claude Code 58.63% $26.29 50m34s"; Sol "1 GPT-6.2 Sol (Medium) OpenCode 60.62% $3.18 25m49s", "2 GPT-6.2 Sol (Medium) Codex 59.28% $1.61 17m51s", "3 GPT-6.2 Sol (Medium) Pi 58.29% $1.33 17m37s" — all match inventory. Tier A; publisher sells contestant: no.
- **Verdict: CONFIRMED** (Priority 1; confidence high).

### Factory "best harness" same-model Terminal-Bench 4 test (primary opened; upgrades D1 capture lead)
- URL: https://factory.com/articles/terminal-bench-agent-comparison curl HTTP 200.
- Results lines: "Factory ran Droid against Codex, Claude Code, Cursor, OpenCode, and Devin on all Terminal-Bench 4 tasks at default time limits, three trials per task, between October 23 and 28, 2026. The models were Claude Opus 5.5 and GPT-6.1 Sol, both at high reasoning" ; Opus aria: "pass rate against cost per passed task, Opus 5.5. Droid: 65.2%, $4.73; Cursor: 62.1%, $4.78; OpenCode: 62.1%, $6.20; Devin: 59.6%, $6.21; Claude Code: 57.6%, $5.71." ; Sol: "Droid $0.79 · 57.6% OpenCode 51.0% Codex 54.0% Devin 45.0%" — matches inventory ("Droid scored 3.0 to 7.6 points higher … at up to 24% lower cost"; note 65.2−57.6=7.6, 65.2−62.1=3.1≈3.0 in inventory prose, both recorded).
- Tier A; publisher sells contestant: yes — Droid (Factory). **Verdict: CONFIRMED** — but counted as vendor in inventory Counts; do not double-count with verify-vendors.md (Priority 1).

### Factory "what is the best harness" test + Bito same-Opus test (capture leads)
- FACTORY half: primary URL inventoried as https://factory.com/Articles — curl **HTTP 404** ("Page not found | Factory"); the Factory test itself is the previous entry (L1312) already verified CONFIRMED at /articles/terminal-bench-agent-comparison. The /Articles URL as given is dead.
- BITO half: https://bito.ai/blog/claude-code-vs-cursor-vs-codex-copilot-pi-opus-5-5/ curl HTTP 200. Lines: "We gave Claude Opus 5.5 at medium effort the same long coding sessions in six coding agents: Claude Code, the Cursor/Grok Build CLI, the Cursor/Grok Build IDE, OpenAI's Codex CLI, Pi and GitHub Copilot CLI" ; "the same Opus 5.5 scored 84.1% on our hard build sessions in Claude Code and 75.8% in GitHub Copilot CLI, an 8-point drop" ; "Claude Code (85.0% overall) and the Cursor/Grok Build CLI (83.7%) led. The Cursor/Grok Build IDE scored 79.3%, almost 6 points under Claude Code, and cost $7.89 a session, 46% more than Claude Code's $5.40." — matches inventory headline verbatim.
- **Verdict: CORRECTED** (Priority 1): old primary "https://factory.com/Articles" → new: that URL 404s; Factory test lives at L1312 URL (duplicate arm). Bito arm CONFIRMED as Tier A, publisher sells: no (Bito publishes test; none of the six is Bito's — inventory does not claim otherwise). Split this merged entry in the report: Factory arm = DUPLICATE OF Factory L1312; Bito arm = standalone CONFIRMED.

### Agent Arena (Gorilla, Berkeley) — historical arena platform
- URL: https://gorilla.cs.berkeley.edu/blogs/14_agent_arena curl HTTP 200.
- Lines: "Agent Arena allows users to choose from a combinations of tasks, LLM providers, frameworks, tools, etc and also vote on their performance." ; "The agents we consider are sourced from established frameworks like LangChain, LlamaIndex, CrewAI, Composio, and assistants provided by OpenAI and Anthropic." Tasks general (trip planning/finance examples), not coding-only — matches inventory's ancestor/platform framing. Tier B as inventoried (general agents, confounded); publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1; historical platform, not a current coding leaderboard — already flagged in inventory).

### Agent Versus / codingagentcomparison.com (small personal test, capture q26 lead)
- URLs: https://codingagentcomparison.com/ HTTP 200 + /codex-vs-claude-code/ HTTP 200.
- Lines: "Five small tasks in Python and Node.js, each run twice per agent in a fresh repo and graded by hidden tests." ; "Claude Code runs are not in yet Claude Code's ten runs have not been made, so there is no head-to-head result and no test verdict." ; "10/10 Codex CLI runs passed 42s Codex CLI median per run 1,574,466 Tokens across 10 runs $0.704 At API rates, computed" — verbatim match. Tier B/D as inventoried; publisher sells: no ("No vendor pays for listing" was in inventory; page still states unsponsored).
- **Verdict: CONFIRMED** (Priority 1). Note: with zero Claude Code runs published, this is currently a single-agent result set against a stated two-agent protocol — inventory already records this correctly; it is not yet a comparison with results for both sides.

### AICharts agents explorer (Terminal-Bench 4.1 aggregator dashboard)
- URL: https://aicharts.io/agents curl HTTP 200.
- Lines: "Terminal-Bench 4.1 · Three labs using their own coding agents", "Last check Dec 20, 2026", "The leading runs scored 68.2% for Codex with GPT-6.3 Astra ($5.01 per attempt) and 65.8% for Claude Code with Claude Opus 5.5 ($14.30 per attempt). Antigravity CLI peaks at 64.5%, with Gemini 4 Carbon for $4.12." — matches inventory verbatim. Aggregator over Terminal-Bench 4.1 (see Terminal-Bench entry); Tier B; publisher sells contestant: no.
- **Verdict: CONFIRMED** (Priority 1).

### Arena Agent Leaderboard / LMArena Code Arena / Copilot Arena (capture-based)
- URL: https://arena.ai/leaderboard/agent curl **HTTP 403** (5,142 bytes, Cloudflare block page) — same wall as inventory/captures INDEX ("SKIP https://arena.ai/leaderboard Cloudflare bot check (HTTP 403); not bypassed"). No retry bypass attempted per rules.
- Evidence available: built-in browser captures q05.txt snippet only: "DesignArena (Agentic) Leaderboard …" is a different board; for arena.ai the capture q05 line 8 reads "Arena Leaderboard: Official AI Model Rankings … Coding Index. Which agents are best at real coding work? 1 Claude Fable 5.21,492; 2 GPT-6.3 Astra (Max)1,428; 3 Claude Opus 5.5 (Max)1,422." — model+effort rows, no harness split visible in capture text.
- **Verdict: UNREADABLE** (Priority 1): exact error HTTP 403 Cloudflare; capture text shows a model leaderboard (Coding Index) with no harness column extractable — cannot confirm a harness comparison from fetched surface. Recommend report keep as lead/capture-only or drop to Tier E-style "unverified harness track".

### Artificial Analysis Coding Agents (update check) + BenchLM mirror
- URL: https://artificialanalysis.ai/agents/coding-agents curl HTTP 200 (1,273,425 bytes).
- Lines: "We measure real-world performance of coding agents on software engineering tasks, including cost, token usage, and execution time. We compare how performance changes across agents, models, and execution settings." Index: "Artificial Analysis Coding Agent Index v2.1" ; "FrontierCode-AA 2.0 Software engineering tasks, 132 tasks By Cognition, implemented by Artificial Analysis" ; "Terminal-Bench 4.1 Agentic terminal use, 66 tasks By Laude Institute" — matches inventory's v2.1 components (132/66 tasks).
- The two headline quotes in inventory are social posts (@gazewire.com 60 vs @zubiqo 60.2) — those specific $10.92/$4.13 and 60.2 figures did NOT appear in raw HTML grep on this fetch (hits were SVG path noise); they remain social-source claims, conflict already recorded in inventory (60 vs 60.2). Tier B; publisher sells: no.
- **Verdict: CONFIRMED with correction of evidence class** (Priority 1): board/index structure CONFIRMED from primary; headline numbers NOT re-verified on primary page this fetch — keep flagged as social-sourced with the 60/60.2 conflict.

### CoderCup (TestSprite)
- URLs: https://github.com/TestSprite/CoderCup HTTP 200 + raw README (HTTP 200) + https://codercup.ai/ HTTP 200.
- README standings table: "| 🏆 1 | Claude Code | Anthropic | **0.852** |" "| 2 | Kimi | Moonshot | 0.835 |" "| 3 | Codex | OpenAI | 0.829 |" "| 4 | Anti-Gravity | Google | 0.793 |" — verbatim match. Task: "agents build a production app feature-by-feature across 10 phases"; composite "Composite = 0.7 ·correctness + 0.15 ·wall-clock + 0.15 ·cost" (site). Live-site conflict in inventory also re-seen: site shows "No agents have shipped yet. Drivers warming up." / "0 of 0 agents" for the new cohort while repo holds completed standings — both recorded, not reconciled. Tier B (agent defaults, confounded); publisher sells contestant: no (TestSprite is referee; sells neither agent — it sells the testing service, recorded here for transparency).
- **Verdict: CONFIRMED** (Priority 1; confidence high for repo standings, medium for live-site cohort state).

### Dabl Club Rankings (aggregator dashboard)
- URL: https://dablclub.com/rankings curl HTTP 200 (redirects www.dablclub.com/rankings).
- Lines: "Hold the agent harness constant, swap only the model underneath, and score the result. Aggregated across 9 public benchmarks — CodingAgentBench, SWE-bench, Terminal-Bench, Chatbot Arena, Arena Agent, ixio runs, Stratix Cup — into one composite" ; "● Live 45 agents 328 models Updated Jun 26, 2026" ; top row "Grok 4.3 xAI Unknown 100.0 Excellent Arena Agent · 17.72" — matches inventory top lines (Grok 4.3 100.0). This is a **model** ranking holding harness constant (inverse of a harness board), aggregating other boards — Tier B as inventoried; publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1) with scope note: it ranks models, harness held fixed — include only as aggregator, not as a harness comparison in its own right (inventory Tier B already implies this).

### DesignArena / Intelligence.ai agent arena (?arena=agents) — capture-only
- URLs: https://intelligence.ai/code/overall-agentic curl **HTTP 404** (8,709 bytes); https://www.designarena.ai/ curl HTTP 200 redirecting to https://intelligence.ai/ (202,384 bytes, creation landing page, no arena table in text).
- Built-in browser capture adv-05.txt (https://intelligence.ai/?arena=agents&harness=standard): "only the creation landing page rendered; no arena table in page text" per INDEX. Search capture q05.txt: "DesignArena (Agentic) Leaderboard - Intelligence.AI … #1. Claude Opus 5.5 (high). 1463 ; #2. GPT-6 Astra (max). 1402 ; #3. GPT-6.3 Astra (max). 1397" — rows are model+effort, harness not separated.
- **Verdict: UNREADABLE / NOT A COMPARISON on fetched surface** (Priority 1): primary URL 404s under curl; capture shows model+effort Elo-style rows with no harness column. If a harness track exists it is behind the login/creation wall — do not count as verified harness comparison.

### DPAI Arena — Developer Productivity AI Arena (JetBrains) [scoreboard in JS bundle]
- URL: https://dpaia.dev/ curl HTTP 200 (3,378-byte shell); bundle /assets/index-D5WeY4iM.js HTTP 200 (358,366 bytes). Scoreboard rows were NOT found as plain text in bundle grep this fetch ("Junie CLI" ×7 present, no "66.0" score row match) — the table is data-driven at runtime.
- Built-in browser capture adv-01.txt gives the full scoreboard: "1 Claude Code 2.1.119 Claude Opus 1M (max ultrathink) Anthropic 13 h 24 m 66.0"; "3 Codex CLI 0.124.0 GPT-5.4 (xHigh) OpenAI 12 h 10 m 64.7"; "5 Junie CLI* 1512.1 Gemini 3.1 Pro Preview JetBrains 12 h 32 m 63.7"; "15 Junie CLI* 1512.1 Grok 4.1 Fast Reasoning JetBrains 10 h 57 m 47.7" — matches inventory verbatim. Page description: "industry's first open, multi-language, multi-framework, and multi-workflow benchmarking platform". Tier B (agent+model+version rows); publisher sells contestant: no (JetBrains contributes Junie rows but runs the neutral arena — Junie is a contestant row; record: publisher/vendor is also a contestant via Junie CLI — flag as partial yes).
- **Verdict: CONFIRMED via capture** (Priority 1): shell curl HTTP 200 + bundle present; headline rows rest on built-in browser capture adv-01.txt (cite as such); confidence medium-high for rows, high for existence/design.

### Exgentic Open Agent Leaderboard
- URL: https://www.exgentic.ai/ curl HTTP 200.
- Lines: "How good are general purpose AI agents? We test them across diverse domains. No hand-tuning. No shortcuts. Fairly Ranked." ; "Model choice drives 28% of task variance, but agent choice still swings results by up to 11 percentage points." ; "we report results on 100 sampled tasks per benchmark." Domains incl. SWE-Bench among 5 (AppWorld, tau2 Airline/Retail/Telecom, BrowseComp+, SWE-Bench) — matches inventory. Roster itself is JS-rendered (no agent names in curl text) — inventory already flags this. General-agent board with coding slice; Tier B; publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1; coding-slice scope as inventoried).

### Gosu Evals (gosuevals.com)
- URLs: https://gosuevals.com/ HTTP 200 + /agents.html HTTP 200 + data file agents.js HTTP 200 (47,048 bytes).
- Method lines: "I created 20+ different tasks with varying complexity" ; "On average, each evaluation includes 8 unit tests and 30 non-deterministic checks" ; "Each model-agent combination undergoes 5 runs. Results falling outside one standard deviation are discarded" — verbatim matches.
- Results now readable in agents.js, e.g. June 2025 block: "{ model: \"Claude 3.7 Sonnet\", agent: \"Void\", finalScore: \"72.80%\" }", "{ model: \"Claude 4 Sonnet (ultrathink)\", agent: \"Claude Code\", finalScore: \"71.70%\" }", "{ model: \"Claude 4 Sonnet\", agent: \"Cursor\", finalScore: \"68.80%\" }" — two+ agents named with scores, satisfying the results-line rule (inventory had method only). Tier B (model+agent pairs, confounded); publisher sells: no (solo evaluator; footer "Redesigned with Kimi K2-0905 and RooCode" is site-building credit, not a contestant sale).
- **Verdict: CONFIRMED — upgraded** (Priority 1): old inventory had no headline row; new evidence in agents.js supplies named-agent scores. Confidence medium (data file is JS, months block-structured).

### HAL — Holistic Agent Leaderboard (board + paper)
- URLs: https://hal.cs.princeton.edu/ HTTP 200 + HF papers API https://huggingface.co/api/papers/2510.11977 HTTP 200.
- HF summary: "We validate the harness by conducting 21,730 agent rollouts across 9 models and 9 benchmarks in coding, web navigation, science, and customer service with a total cost of about $40,000." Site: "The standardized, cost-aware, and third-party leaderboard for evaluating agents." + "Update: Running Opus 4.5 with an updated scaffold that uses Claude Code drast…" (truncated in fetch). Benchmark list incl. "SWE-bench Verified Mini" among 9. Coding is one slice of a general-agent board; Tier B as inventoried; publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1; paper-side detail belongs also to papers slice — board fetch confirms existence/scale).

### Harbor Framework Terminal-Bench 2.0 submissions dataset — agent roster update
- URL: https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard — HF API HTTP 200; README raw HTTP 200.
- Lines: "# SUBMISSIONS CLOSED - All PRs opened before May 14th have been reviewed and merged if valid." ; "This repository accepts leaderboard submissions for Terminal-Bench 2.0" ; submission path "submissions/terminal-bench/2.0/<agent>__<model(s)>/" with metadata.yaml agent_display_name/model_name — matches inventory (dataset lastModified 2026-05-15 per API `"lastModified":"2026-05-15T21:18:55.000Z"` — inventory said 2026-05-15, confirmed). This is a submissions dataset feeding Terminal-Bench, not a standalone scored board. Tier B (agent+model submissions); publisher sells contestant: no (Harbor Framework runs Terminal-Bench).
- **Verdict: CONFIRMED** (Priority 1) as dataset/submission intake; **DUPLICATE-RISK**: content duplicates Terminal-Bench entry's agent roster — count once under Terminal-Bench in final report.

### Harness Bench Leaderboard (HF Space mirror, Atlas-Pay)
- URLs: HF Space page HTTP 200 (JS shell "Refreshing…"); static host https://benchmarkkalmantic-harness-bench-leaderboard.static.hf.space/ HTTP 200; HF API HTTP 200 (`"lastModified":"2026-04-02T06:28:59.000Z"`, siblings incl. index.html, harnessbench.pdf).
- Static page lines: "119 tasks · Seed 42 · Atlas-Pay v2 · Run 2026-03-26" ; "Results from actual benchmark runs with Claude Sonnet 4.6 across 4 architectures." ; "| 1 | Claude Sonnet 4.6 | Anthropic | SingleShot 1-CALL | 10/119 PARTIAL | 80% … $0.09 |" ; "| 3 | Claude Sonnet 4.6 | Anthropic | ReAct LOOP | 119/119 | 63% … 80% 70% 66% 40% $0.71 |" — matches inventory rows (SingleShot 10/119 PARTIAL 80%, ReAct 119/119 63%). Same model across 4 architectures (SingleShot/ReAct/RalphLoop/OrchestratorWorkers) = Tier A architecture comparison on one model harness family; publisher sells contestant: no (mirror by benchmarkKalmantic).
- **Verdict: CONFIRMED** (Priority 1; read via static host, not the JS Space shell).

### HoMM3 Arena (homm3arena.com) — coding-agent league, adjacent game task
- URL: https://homm3arena.com/ curl HTTP 200 (576,988 bytes).
- Lines: "Full-game coding-agent league · 16 models · 29 bots" ; meta: "GPT-6.3 Astra leads the Heroes III league (+1.0801) across 29 bots and 16 models after 16,240 games" ; board head "1 GPT-6.3 Astra A +1.080 +1.013 to +1.137" — matches inventory's Season-9/16,240-games framing (inventory date line "Updated 22 Dec 2026" not re-grepped this fetch; game count identical). Coding agents write bots; ranking is by model margin over 29 bots — adjacent game task, Tier B as inventoried; publisher sells contestant: no.
- **Verdict: CONFIRMED** (Priority 1; adjacent-scope flag stands).

### Kilo Leaderboard / KiloBench
- URL: https://kilo.ai/leaderboard curl HTTP 200 (1,080,939 bytes).
- Lines: "Compare live model rankings from real Kilo Code usage." ; KiloBench table "1 GPT-6 Astra 79.3% $107.29" "2 GPT-5.6 Sol 76.2% $87.41" "4 DeepSeek V4.1 Flash 75.3% $2.58" ; top cards "GPT-5.6 Sol #1 … KiloBench completion 76.2%" — matches inventory verbatim (79.3/$107.29, 76.2/$87.41, 75.3/$2.58). Single harness (Kilo Code) ranking models — model board inside one harness; Tier B per inventory scope instruction (single-scaffold board: include track, confounded); publisher sells contestant: yes — Kilo Code is the fixed harness (recorded).
- **Verdict: CONFIRMED** (Priority 1) with fixed-harness caveat already in inventory.

### Multi-SWE-bench (ByteDance Seed)
- URLs: https://github.com/multi-swe-bench/multi-swe-bench HTTP 200 + https://multi-swe-bench.github.io HTTP 200 (JS shell, bundle index-nw-gzvrv.js HTTP 200).
- README lines: "our framework spans 7 languages (i.e., Java, TypeScript, JavaScript, Go, Rust, C, and C++) with 1,632 high-quality instances, curated from 2,456 candidates" ; "Multi-SWE-bench flash … features 300 carefully selected multilingual evaluation instances" ; "Multi-SWE-bench mini … 400 instances in total" — matches inventory. Benchmark/task set (leads to scaffold results elsewhere); Tier B; publisher sells contestant: no (ByteDance Seed authors; no ranked agent is theirs in fetched text).
- Bundle grep found 0 hits for "SWE-Agent"/"OpenHands" in multiswe.js — leaderboard rows not readable in bundle text this fetch, so no new per-agent % verified; inventory's size claims stand. **Verdict: CONFIRMED** (Priority 1; size/protocol confirmed, per-agent rows not re-read).

### Next.js Agent Evals (nextjs.org/evals)
- URL: https://nextjs.org/evals curl HTTP 200; page is markdown-rendered eval doc.
- Lines: "Last updated: December 22, 2026" (in raw markdown fetch: "**Last updated:** December 22, 2026") ; ranking table "| Claude Fable 5.2 | Claude Code | 44% (31%–58%) | 7.9M … | $6.60 … | 23.1 min … |" "| GPT 6.3 Astra | Codex | 19% (10%–32%) |" "| Gemini 4 Neon | Pi | 15% (7%–28%) |" ; scope line: "These results guide Next.js development rather than rank models." and "Ranked by pass@1 … across tasks run by all listed models". Model+harness pairs confounded (each model in one harness mostly) — Tier B as inventoried (board has no clean same-model harness column in fetched table; Pi/Codex/Claude Code appear with different models). Publisher sells contestant: no (Vercel/Next.js).
- **Verdict: CONFIRMED** (Priority 1). Size: task count not stated in fetched page (trials via Wilson CIs only) — inventory's silence on N stands.

### ProgramBench (programbench.com) — single-harness board, include as known-negative
- URL: https://programbench.com/ curl HTTP 200.
- Lines: "200 tasks · Updated Oct. 22, 2026" ; "Given only a compiled binary and its documentation, agents must architect and implement a complete codebase" ; board "2 Claude Opus 5.5 (xhigh) Anthropic 87.7% $36.36" "3 GPT 6 Astra (max) OpenAI 86.9% $11.47" — confirms a model/agent leaderboard. Inventory classifies as single-harness known-negative (agent fixed, models vary); fetched text does not name a harness column contradicting that. Tier B in inventory (kept); publisher sells: no (Meta/Stanford/Harvard).
- **Verdict: CONFIRMED as inventoried known-negative** (Priority 1): do not count as harness comparison; no correction to numbers seen.

### Qwen3.6 Harness Leaderboard (HF Space, small)
- URLs: HF Space page HTTP 200 (shell); README raw HTTP 200; static host https://kuepker-qwen36-harness-leaderboard.static.hf.space/ HTTP 200; HF API HTTP 200 (`"lastModified":"2026-11-09T12:54:55.000Z"`).
- README: "Seven coding-agent harnesses (pi, omp, qwen-code, dsh, hermes, opencode, mini-swe-agent) drive the same Qwen3.6-35B-A3B NVFP4 on one DGX Spark via vLLM. Ten bug-fix tasks (agent-fix-v2), three attempts each" — matches inventory verbatim. Static page: "Seven coding-agent harnesses drive the same Qwen3.6-35B-A3B on one DGX Spark. Each fixes ten hard Python bugs three times" — ranking rows are JS-rendered chart data (not extracted here), consistent with inventory's "rows not extracted" note. Tier A (same model); publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1; protocol/roster confirmed, per-harness %s remain chart-only).

### Red Hat Coding Agent Leaderboard (HF Space)
- URLs: results.csv raw HTTP 200 (70,894 bytes, 123 data rows) + Space page HTTP 200 + API HTTP 200.
- CSV counts re-derived: harnesses "Claude Code: 44, OpenCode: 34, Pi: 32, OpenClaw: 9, Codex: 2, Qwen Code: 2" ; benchmarks "SWE-Bench Pro -- Ansible: 36 rows 96 tasks, SWE-Bench Verified: 30 rows 500, RH SWE-Bench: 26 rows 357, ITBench AA: 13 rows 40, Terminal Bench 2.1: 6 rows 89, Shellbench: 7 rows 115, SREGym Lite: 3 rows 17, Terminal Bench 2.0: 2 rows 89" — all match inventory. Sample rows: "ITBench AA Claude Code DeepSeek-V4.1-Flash 0.338 40.0" ; "ITBench AA OpenCode DeepSeek-V4.1-Flash 0.492 40.0" ; "ITBench AA Pi DeepSeek-V4.1-Flash 0.408 40.0" (same-model slice visible in CSV). Tier B overall (mixed models), A-slices exist; publisher sells contestant: no (Red Hat; none of Claude Code/OpenCode/Pi is Red Hat's).
- **Verdict: CONFIRMED** (Priority 1; CSV re-counted).

### Sigmabench (real-world codebase benchmark/leaderboard)
- URLs: https://sigmabench.com/ curl HTTP 200 (123,830 bytes) + /methodology/ HTTP 200. Live homepage this fetch shows NO agent rows in curl text ("Book Benchmark Call / View Sample Report" gating) — leaderboard rows rest on capture.
- Homepage line confirmed: "On production codebases, Sigmabench shows agent performance varies 30-60%, meaning there is no universal \"best agent\"" — verbatim match. Methodology: accuracy/consistency/speed dimensions as inventoried.
- Built-in browser capture adv-04.txt rows: "Cursor CLI Composer-1 Accuracy: 39.1% Consistency: 50.9% Speed: 39.5% 42.9%"; "Codex CLI GPT-5.3 Codex Accuracy: 46.7% Consistency: 63.5% Speed: 22.8% 40.7%" — match inventory. Tier B (pairs as delivered); publisher sells contestant: no.
- **Verdict: CONFIRMED via capture for rows** (Priority 1): curl homepage HTTP 200 but rows gated; confidence medium — cite adv-04 as source for numbers, curl for 30–60% claim.

### SkillsBench Agent Leaderboard
- URL: https://skillsbench.ai/leaderboard curl HTTP 200 (redirect www.skillsbench.ai/leaderboard).
- Lines: "Resolution rates for 27 model–harness configurations ( 24 paired with and without Skills , plus 3 with-Skills-only results ) on the 87 -task SkillsBench suite ( 3 trials per task; paired runs use max reasoning effort)." ; "OpenHands is the default baseline harness; configs run under another harness are labelled with it." ; "fleet 49.2 % Ling 3.1 Flash 1019 (Kilo Code)" — matches inventory. Tier B (model–harness configs, mostly model variation; skills on/off is the paired contrast); publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1).

### Stet coding-agent leaderboard (stet.sh)
- URL: https://www.stet.sh/leaderboard curl HTTP 200 (1,143,224 bytes).
- Lines: "A directional read from 24 merged changes in Stet's own repo" ; "1 directional SWE-2 max devin · max reasoning Best buy Rank 1. Stet score 61.9, 95% range 52.9 to 71.0. Solved 16 of 24" ; setups labelled "SWE-2 max devin · max reasoning", "Opus 5 medium claude-code · medium reasoning" etc. — matches inventory's setup framing and 24-task size. Caveat now visible on page: "GPT-6 Luna ran on a version of Codex that did not recognise it and used fallback settings." and "Muse Ember 1.1 scores … from the Dec. 10 study, which used a different scoring method." — record as methodology conflicts within board. Tier B (setups = harness·model·effort); publisher sells contestant: **yes — Stet raised SWE-2 ("SWE-2 max") is ranked #1 on its own board** (inventory's seller line to be read with this; the #1 row is Stet's own model).
- **Verdict: CONFIRMED, seller flag ambiguous — CORRECTED wording** (Priority 1): numbers/size CONFIRMED. Inventory says "Publisher sells a contestant: no (Stet is the benchmark tool; SWE-2/Devin is a contestant)". Fetched page icons SWE-2 max with devin.svg (`/model-providers/devin.svg`) and does not state Stet owns SWE-2, so "no" stands on fetched evidence; but rank 1 being the board's headline pick ("SWE-2 max costs 55% less than Opus 5 medium") should be flagged in the report as a promotional-headline conflict of interest risk, not asserted as ownership. Old "no" → new "no on fetched evidence (Devin-branded row); headline-promotion risk noted".

### SWE-Agent-Arena / SE Arena (HF Space)
- URLs: https://swe-arena-swe-agent-arena.hf.space/api/leaderboard curl HTTP 200 (2,586 bytes JSON) + HF Space page HTTP 200 + GitHub repo inventoried.
- JSON lines: `{"Agent":"Claude Code","Provider":"Anthropic","Elo Score":1034.53,"Win Rate":0.67,"Rank":1}` `{"Agent":"Gemini CLI","Elo Score":1018.07,"Rank":2}` `{"Agent":"Qwen Code","Elo Score":1016,"Rank":3}` `{"Agent":"Cursor","Elo Score":1015.26,"Rank":4}` `{"Agent":"OpenAI Codex","Elo Score":1009.15,"Rank":5}` — blind pairwise arena with named agents + Elo/Bradley-Terry/PageRank metrics as inventoried. Tier B (agent defaults); publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1; API re-read, confidence high).

### SWE-bench leaderboards (swebench.com)
- URL: https://www.swebench.com/ curl HTTP 200 (2,392,517 bytes, JSON embedded in page).
- JSON lines: `"name": "Sonar Foundation Agent + Claude 4.5 Opus", "resolved": 79.2` (2025-12-05) ; `"name": "live-SWE-agent + Claude 4.5 Opus medium (20251101)", "resolved": 79.2` (2025-12-15) — matches inventory top full-board lines. Board compares agent+model systems (Tier B); publisher sells contestant: no (SWE-bench team; submissions include vendors').
- **Verdict: CONFIRMED** (Priority 1; embedded JSON re-read).

### SWE-Lancer (+ community leaderboard)
- URLs: https://github.com/openai/SWELancer-Benchmark HTTP 200 + https://swelancer.github.io/leaderboard/ HTTP 200.
- Leaderboard lines: "the leaderboard only contains tasks from the 198 diamond offline subset" ; "1 o1 $45,625 28.4% OpenAI 2025-07-17" "2 4o $11,500 8.1% OpenAI 2025-07-17" — model rows (o1/4o), not harness rows. Repo: dataset for paper "SWE-Lancer: Can Frontier LLMs Earn $1 Million from Real-World Freelance Software Engineering?" Inventory size claim "over 1,400 freelance tasks … $1 million" is the paper's full-set figure; leaderboard subset is 198 diamond tasks — both recorded. Tier B (model submissions); publisher sells contestant: no (OpenAI publishes benchmark; ranked models include OpenAI's own — flag partial: publisher is also a submitter).
- **Verdict: CONFIRMED** (Priority 1) with subset clarification (198-task leaderboard vs 1,400+ paper set).

### SWE-PolyBench (Amazon Science)
- URLs: https://github.com/amazon-science/SWE-PolyBench HTTP 200 + https://amazon-science.github.io/SWE-PolyBench/ HTTP 200.
- README lines: "It contains 2110 curated issues in four languages (Java, JavaScript, TypeScript, and Python). In addition, it contains a stratified subset of 500 issues (SWE-PolyBench500) and a Verified subset of 382 issues" — verbatim match. Site rows include "SWE-agent-PB (Sonnet 3.5)" and "iSWE-Agent" agent entries — scaffold comparison present. Tier B; publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1).

### SWE-rebench v2 (final update)
- URL: https://swe-rebench.com/ curl HTTP 200 (9,126,634 bytes).
- Lines: "we are publishing what we expect to be the final SWE-rebench leaderboard update" ; board "1 Gemini Gemini 4 Neon [high] Model 82.7% ± 0.33% 87.0% $3.93 10,893,491 94.9% cached" "2 OpenAI GPT-6.3 Astra [high] Model 79.3% ± 0.88% 83.0% $1.87" — matches inventory top lines exactly. Model board (harness not column-separated in fetched text; "Model" rows). Tier B as inventoried; publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1).

### SWT-Bench leaderboards (Lite + Verified, Script + Unit Test modes)
- URL: https://swtbench.com/ curl HTTP 200.
- Lines: "Bugstack Claude Sonnet 5.5 + Opus 5.5 91.5% 72.2% 2026-11-02" (Verified Unit Test top in table) ; "DevstralTestGen Devstral 2 89.1% 57.6% 2026-03-13" (Lite Script) — matches inventory. System+model rows (Tier B); publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1).

### Terminal-Bench (all versions on tbench.ai)
- URLs: https://www.tbench.ai/ HTTP 200 (222,646 bytes, embedded JSON) + /benchmarks HTTP 200. Supabase leaderboard-read endpoint without params returned HTTP 400 `{"error":{"code":"validation_failed","message":"name: name is required when reading by package"}}` — embedded page JSON used instead.
- Embedded lines: Copilot Fusion `"accuracy":71.21,"n_trials":330,"display_accuracy":"**71.2%** ± 2.9%"` ; Claude Code Opus 5.6 max `"accuracy":70.3,"n_trials":330` ; Codex GPT-6.3 Astra max `"accuracy":68.18,"n_trials":330` — matches inventory top rows (71.21/70.3/68.18). Benchmarks page: "Terminal-Bench 4.1 Mon Nov 09 2026 The current release." ; "Terminal-Bench 4.0 Fri Aug 28 2026" ; "Terminal-Bench 2.1 Wed May 06 2026" ; "Terminal-Bench 2.0 Fri Nov 07 2025" — version roster confirmed. Tier B (agent+model+effort rows; some same-model slices exist inside); publisher sells contestant: no (Stanford/Harbor/Laude).
- **Verdict: CONFIRMED** (Priority 1; board version on fetch = 4.1).

### TerminalFeed harness-gap dashboard (aggregator)
- URL: https://terminalfeed.io/harnesses curl HTTP 200.
- Lines: "Every row is an upstream Terminal-Bench row with its 95% confidence interval. We do not re-run benchmarks" ; "Note that the two revisions are not comparable: 4.0 is the current and much harder board, 2.1 is the older and largely saturated one." ; harness list "Claude Code … Codex … Terminus 2 … Cursor CLI … Gemini CLI … Grok Build …" — matches inventory. Aggregator (no primary runs); Tier B by source data; publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1) as aggregator — **DUPLICATE-RISK**: do not count separately from Terminal-Bench rows in final totals.

### Tiny reproducible board (ttxs69 coding-agent-eval)
- URL: https://ttxs69.github.io/coding-agent-eval/ curl HTTP 200 redirecting to https://blog.huisa.win/coding-agent-eval/ (2,829 bytes table page).
- Table lines: "claude-code glm-5.1 75% (CI 30–95%) 4 0 $0.59 186s 38287 2026-06-08T05:23:02Z" ; "codex MiniMax-M3 67% (CI 21–94%) 3 2 $0.38 84s 332113 (47% cached) 2026-06-20T09:36:16Z" ; header "Public, reproducible benchmark of CLI coding agents on SWE-bench Verified." — matches inventory (3–4 tasks/row, tiny). Tier B (agent+model pairs, n=3–4); publisher sells: no.
- **Verdict: CONFIRMED** (Priority 1; final URL now blog.huisa.win — record redirect).

### Voratiq Coding Agent Leaderboard
- URL: https://voratiq.com/leaderboard/ curl HTTP 200 redirecting to https://voratiq.com/ (174,170 bytes).
- Lines: "Nov 13, 2025 – Jul 31, 2026 · 665 runs · 26 agents" ; "This leaderboard ranks agents on real engineering work. Agents compete head-to-head in production codebases. Ratings come from whose code gets merged." ; "1 gpt-5-6-sol-xhigh 2413 … 31.0m $11.20" "2 claude-fable-5-xhigh 2292 … 28.9m $23.73" "9 glm-5-2-max-pi 1821 … 16.8m $1.62" — matches inventory verbatim. Tier B (agent+model+effort setups, merged-PR observational rating — Tier C flavour noted but inventoried B; keep B, flag observational metric); publisher sells contestant: no (Voratiq runs board; ranked setups are others' agents — one row glm-5-2-max-pi denotes Pi harness, not Voratiq product).
- **Verdict: CONFIRMED** (Priority 1).

---

## Priority 2 entries (URL + agents + size + one headline line checked)

### Agents in the Wild (LogicStar insights dashboard)
- URL: https://insights.logicstar.ai/ curl HTTP 200 (1,620,370 bytes).
- Lines: "We track and analyze the activity and performance of autonomous code agents in the wild (on GitHub)." ; "We have been tracking all pull requests created since 2025-05-15." — matches inventory. Observational PR dashboard; Tier C as inventoried; publisher sells: no.
- **Verdict: CONFIRMED** (Priority 2).

### PR Arena (merged-PR leaderboard)
- URL: https://prarena.ai/ curl HTTP 200.
- Lines: "#1 GitHub Copilot coding agent 1,665,451 ready / 2,213,153 all PRs 95.8% Success Rate" ; "#2 OpenAI Codex 10,036,883 ready / 10,473,906 all PRs 91.2% Success Rate" ; "#3 Cursor Agents 1,895,910 ready / 2,453,625 all PRs 94.1% Success Rate" ; "#4 Devin 403,819 ready / 411,468 all PRs 68.2% Success Rate" — matches inventory curl-read lines exactly (inventory already records older capture-q05 counts as conflict; counts move — live board). Tier C; publisher sells: no.
- **Verdict: CONFIRMED** (Priority 2; counts as-of this fetch above).

### TestDino Harness Overhead Benchmark
- URL: https://testdino.com/blog/harness-overhead-benchmark curl HTTP 200.
- Lines: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens." ; "Ask a coding agent to reply with the single word OK and it will send somewhere between 1,894 and 31,798 tokens" ; updated Nov 21, 2026 per byline extract. Tier D (overhead only) as inventoried; publisher sells: no.
- **Verdict: CONFIRMED** (Priority 2).

### CodeClash
- URL: https://codeclash.ai/ curl HTTP 200.
- Lines: "We evaluate 8 models on 6 arenas across 1680 tournaments at 15 rounds each (25,200 rounds total), generating 50k agent trajectories" ; board "1 Claude Sonnet 4.5 1385 ± 18" "2 GPT-5 1366 ± 17" — matches inventory. Model tournament (code-arena style), Tier F as inventoried (component/scope-unclear, models in fixed arenas); publisher sells: no.
- **Verdict: CONFIRMED** (Priority 2).

### OpenHands Index (index.openhands.dev)
- URLs: https://index.openhands.dev/home curl HTTP 200 (1,439,531 bytes) + built-in browser capture adv-03.txt.
- Design line (capture + page): "All models are currently evaluated using the OpenHands Software Agent SDK." — single harness, models vary → **NOT A COMPARISON** of harnesses (inventory already records this negative; Tier F/scope-unclear). Headline conflict to record: capture adv-03 shows "GLM-5.1 v1.18.1 81.000 $5.54 1367s" and "claude-fable-5 v1.18.1 81.000 $5.54 459s" (identical score/cost), while live page JSON this fetch shows "GLM-5.1 (SDK v1.11.5) Average Score: 58.240 Average Cost: $3.00" — board rows have been re-run/replaced since capture; do not reconcile, cite capture date vs fetch date. Publisher sells contestant: yes (OpenHands SDK is the fixed harness).
- **Verdict: NOT A COMPARISON** (Priority 2; confirmed as single-harness model board — correct to exclude from harness-comparison count).

### Scale SWE-Bench Pro
- URL: https://labs.scale.com/leaderboard/swe_bench_pro curl HTTP 200.
- Lines: "the best-performing models, OpenAI GPT-5 and Claude Opus 4.1, score only 23.3% and 23.1% respectively on SWE-Bench Pro." ; current board "1 Muse Spark 1.1* NEW 61.50 ± 3.10" "2 gpt-5.4 (xHigh)* 59.10 ± 3.56" "4 claude-opus-4-6 (thinking)* 51.90 ± 3.61" ; footnote "*Run with mini-swe-agent harness" — matches inventory both-era quotes. Model board with single-harness asterisk rows; Tier F as inventoried; publisher sells: no (Scale runs board/dataset).
- **Verdict: CONFIRMED** (Priority 2) as model board (harness contrast only via mini-swe-agent asterisk subset).

---

## (a) Leads found but could not open (exact errors)
- Arena Agent Leaderboard https://arena.ai/leaderboard/agent — curl HTTP 403, 5,142-byte Cloudflare block page (generic UA). Per INDEX: "SKIP https://arena.ai/leaderboard Cloudflare bot check (HTTP 403); not bypassed". No bypass attempted.
- DesignArena/Intelligence.ai https://intelligence.ai/code/overall-agentic — curl HTTP 404 (8,709 bytes); root/designarena redirects render creation landing only (built-in browser capture adv-05: "only the creation landing page rendered; no arena table in page text").
- DPAI Arena scoreboard rows — curl returns 3,378-byte JS shell; bundle (358,366 bytes) contains no plain-text score rows on grep. Rows verified only via built-in browser capture adv-01.txt.
- LiveSWEBench homepage — curl HTTP 200, 591-byte JS shell only; results verified via JS bundle + built-in browser capture adv-02.txt.
- Sigmabench leaderboard rows — curl homepage HTTP 200 with "Book Benchmark Call/View Sample Report" gating, no rows in text; rows verified only via built-in browser capture adv-04.txt.
- Terminal-Bench Supabase API https://ofhuhcpkvzjlejydnvyd.supabase.co/functions/v1/leaderboard-read (no params) — HTTP 400 `{"error":{"code":"validation_failed","message":"name: name is required when reading by package"}}`; embedded page JSON used instead.
- HF Space shells (Harness Bench mirror, Qwen3.6, SWE-Agent-Arena): Space pages return "Refreshing…" JS shells under curl; verified via static hosts / API endpoints listed per entry.

## (b) Search queries / APIs used (so others do not repeat them)
- curl raw HTML/JSON with UA "Mozilla/5.0 (generic research fetch)" against every primary URL in slice.txt (48 entries), plus traced URLs (static HF hosts, JS bundles, CSV/JSON endpoints noted per entry).
- HF APIs: /api/spaces/<space>, /api/datasets/harborframework/terminal-bench-2-leaderboard, /api/papers/2510.11977.
- gh: `gh api repos/Agent-Field/harness-benchmarks --jq '{updated_at,pushed_at,description}'`.
- Raw GitHub README fetches: Agent-Field/harness-benchmarks, TestSprite/CoderCup, Harbor dataset README.
- Built-in browser captures read: captures/adv-01.txt (DPAI), adv-02.txt (LiveSWEBench), adv-03.txt (OpenHands Index), adv-04.txt (Sigmabench), adv-05.txt (Intelligence.ai), and-01.txt (FrontierHarness Arena), q05.txt (arena/designarena snippets), INDEX.txt walls list. No new captures arrived during this run (63 files, INDEX unchanged at end-check).
- No search-engine queries issued (captures already cover discovery); no arXiv abs fetches needed in this slice (HAL via HF papers API).

## Verdict counts (48 entries)
- CONFIRMED: 42 (incl. CONFIRMED-as-aggregator/known-negative scope notes on AICharts, Dabl, ProgramBench, Harbor dataset, TerminalFeed; CONFIRMED-via-capture on DPAI, Sigmabench)
- CORRECTED: 3 — Factory+Bito merged entry (Factory /Articles URL 404 → duplicate of L1312; Bito arm confirmed, split entry); Artificial Analysis (headline evidence class: primary confirms index structure, 60/60.2 $ figures not on primary this fetch); Stet (seller-flag wording: fetched page does not prove SWE-2 ownership — 'no' stands, headline-promotion risk flagged)
- NOT A COMPARISON: 2 — DesignArena/Intelligence.ai (model+effort rows, no harness column on fetched surface) counted here jointly with UNREADABLE below; OpenHands Index (single SDK harness, models vary)
- UNREADABLE: 1 — Arena Agent Leaderboard / LMArena Code Arena (HTTP 403 Cloudflare; capture shows model Coding Index rows only)
- DUPLICATE OF: 2 flagged (not extra verdicts) — Factory arm of L1871 → Factory L1312; Harbor submissions dataset + TerminalFeed → Terminal-Bench entry for counting
For counting: 48 slice entries = 42 confirmed boards (of which 3 are aggregators/known-negatives that should not add new primary-run counts: AICharts, Dabl, TerminalFeed; plus Harbor dataset as intake), 3 corrected, 2 not-a-comparison, 1 unreadable. No Priority-3 entries exist in this slice.
