### 73. Matt Wigdahl Substack — Claude Code vs Codex CLI [P1]
- Re-fetch: curl 200 (204,152 B).
- Results verbatim: "This is a qualitative evaluation, not a quantitative benchmark analysis. It is, however, a valid apples-to-apples comparison." / "I dusted off the mechanisms I used to do the test and ran them against Codex using GPT-5-Codex-high and Claude Code 2 using Sonnet 4.5."
- Verdict: **CONFIRMED**. Tier B qualitative (different models — not same-model), sells: no.

### 74. Medium Aditya Inamdar — Same Model 68% to 88% (capture-only) [P1]
- No primary URL in inventory/lane (capture q04 snippet only: "Eight different harnesses, the same 25 tasks, the same model underneath. The success rate went from 68% to 88%."). Lane leads record Medium search 200 shell / 403 bot wall, exact URL unknown.
- Verdict: **UNREADABLE / LEAD ONLY** — no primary fetched here; numbers unverified. Do not count.

### 75. MikeVeerman/cli-agent-benchmark — Overengineering Olympics [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| **Claude** | 10 | 11 |" / "| **Codex** | 11 | 2 |" / "| **Gemini** | 6 | 2 |" / "| **Vibe** | 9 | 9 |"
- Verdict: **CONFIRMED**. Tier B n=1 joke-scale (as inventoried), sells: no.

### 76. Mobile-use via Buddy (Reddit/Lemmy) [P1]
- Re-fetch: curl reddit 200 shell (8,487 B), no body.
- Verdict: **UNREADABLE (this lane)** — inventoried Lemmy lines ("Sonnet 5.5: 25 s, 10/10" etc., 5 tasks x2) not re-verified. Note also scope: models inside one phone app (not harness comparison) — inventory Tier B stands only via mirror.

### 77. Morph — Aider vs Claude Code (capture-only, primary 429) [P1]
- Lane URL: https://www.morphllm.com/comparisons/aider-vs-claude-code
- Re-fetch: curl 429 (25,225 B) "Vercel Security Checkpoint" / "<title>Vercel Security Checkpoint</title>" — bot check, not bypassed. Captures q08/q17 snippets contain the inventoried numbers (55.5%/745s/397K; 4.2x tokens; 78% vs 71%) — search-result snippets, not primary.
- Verdict: **UNREADABLE (primary 429)** — exact error above. Numbers remain capture-snippet only; do not count as verified primary. Sells: Morph (secondary aggregator).

### 78. narwhrl/harness-evals — Chinese-prompt Three.js shoot-outs [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results/design verbatim: "The same model and reasoning effort, selected in each harness's own settings. A harness that cannot select that exact model or effort is not comparable in that round"
- Verdict: **CONFIRMED (design/results gallery exists)**. Tier A manual, sells: no.

### 79. nexus-research-lab/nexus-harness-benchmark — 15 cases [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- README verbatim: "The public release contains 15 cases." / "quant-research-system-final is the public Final Test..." Inventoried quant-final table ("| 1 | **WorkBuddy** | glm-5.2 | **70/70** | **100%** | 0.884 |" … "| 16 | **Kimi Work** | kimi-k3 | 17/70 | 24.3% | 0.402 |") NOT in README fetched (grep NO WorkBuddy) — presumably in docs/results sub-file.
- Verdict: **CORRECTED (headline unverified from README)** — 15-case suite CONFIRMED; cross-harness table numbers not in README primary. Tier B overall as inventoried, sells: no.

### 80. Octomind — 25 Real PRs (octobench) [P1]
- Re-fetch: curl https://octomind.run/blog/coding-agent-benchmark-real-prs 200 (134,462 B).
- Results verbatim: "octomind + glm-5.2 24/25 2264 $63.43 3.6h claude code + claude-opus-5 23/25 2262 $81.79 6.7h codex + gpt-5.6-sol 21/25 2127 $14.86 1.0h opencode + glm-5.2 19/25 2093 $129.54 3.3h" / "Octomind with an open model solved 24/25 at half the cost."
- Verdict: **CONFIRMED**. Tier B pairs (one A slice glm-5.2 Octomind vs OpenCode), sells: yes (Octomind).

### 81. One-tool-agent — Freehand replication vs Claude Code (600 runs) [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "**Claude Code cost about twice as much for the same answers on short tasks.** That is 1.94× on Opus and 2.05× on Sonnet, and 1.41× and 1.31× on long tasks." / "Claude Code sent about 28,000 input tokens a call, the one-tool loop about 6,000, over about the same number of calls." Inventoried "0 edits in 96 runs" fragment NOT matched contiguous.
- Verdict: **CONFIRMED**. Tier A, sells: no (independent replication).

### 82. OpenBench (minghinmatthewlam/openbench) [P1]
- Re-fetch: curl HTML 200 + raw README 200 (25,017 B).
- Results verbatim: "The current local TB frontier run covers 45 cells (3 harnesses × 5 TB tasks × 3 trials) and lands at 12/15 per harness (mean score 0.80)" / "Wall-clock spread is up to ~4× and token tax up to ~8× on the early matrices; pi is repeatedly the fastest/leanest harness" (page: "`pi` is repeatedly..."). Inventoried "codex 15/15 (100%) [0.796, 1.000] … pi 5.3k → codex 42.5k" M3/M4 lines NOT in README fetched (RESULTS sub-file).
- Verdict: **CONFIRMED in part / CORRECTED location** — board/tb-tier CONFIRMED via README; M3 15/15 lines unverified from README. Tier A, sells: no.

### 83. Orbi dev.to — OpenCode vs Claude Code same-model headless [P1]
- Re-fetch: curl 200 (99,457 B).
- Results verbatim: "Default Claude Code used 1.9-3.0× OpenCode's input tokens per run; Claude Code --bare used 0.21-0.36× as many."
- Verdict: **CONFIRMED**. Tier A/D overhead, sells: no.

### 84. prompt2bot — Our harness on FrontierHarness GLM-5.3-Flash 8-task [P1]
- Re-fetch: curl 200 (51,419 B).
- Results verbatim: "the harness passed 6 out of 8 (75.0%), putting it right next to ZCode (75.6%) and ahead of Codex (66.7%), Pi (60.0%), and OpenCode (46.7%) on the same benchmark set" / "Median cost per solved task was approximately $0.0038"
- Verdict: **CONFIRMED**. Tier A subset (8 tasks — small), sells: yes (prompt2bot harness is contestant).

### 85. prompt2bot — Harness Tax ai-utils vs Pi same model [P1]
- Re-fetch: curl 200 (53,442 B).
- Results verbatim: "prompt2bot's open-source @uri/ai-utils harness solved the same bug with 51.4% fewer total tokens (120,857 vs 248,755), 55.5% fewer LLM calls (16 vs 36), and 89.2% fewer output toke..." / "Total Tokens 120,857 248,755" / "Pi solved the task in 29 calls and 7,600 output tokens. Our harness solved it in 20 calls and 1,239 output tokens" (note: two different call-count pairs on page — 16 vs 36 in headline vs 20 vs 29 in body section; both printed, do not merge).
- Verdict: **CONFIRMED** (with internal inconsistency flagged above). Tier A/D 1-task, sells: yes.

### 86. QCoda LAB-009 — 5 engines x 7 local models [P1]
- Re-fetch: curl 200 (18,678 B).
- Results verbatim: "aider:whole went 0/10 on qwen3-coder:30b. aider:diff went 10/10 on the same model." / "Pi went 10/10 on it at 24 seconds" / "Aider:diff finishes in 21 seconds on qwen2.5-coder:32b."
- Verdict: **CONFIRMED**. Tier A (inventory heading says B entry but body Tier A — body correct for crossed cells), sells: no.

### 87. Qiita AIHubMix — same-model informal test [P1]
- Re-fetch: curl 200 (205,384 B).
- Results verbatim (JP): "AIHubMix の非公式テストでは、Claude Sonnet 5.5 を Claude Code、Codex、OpenCode で、GPT-6.2 Sol を Codex と OpenCode で動かし、全15回の実行がすべて合格しました。" + "Sonnet 5.5 の1回あたりの推定コストは Claude Code で $0.051、OpenCode で $0.058、Codex で $0.100 でした。"
- Verdict: **CONFIRMED**. Tier A informal (1 task x3 x combos =15), sells: yes (AIHubMix sells access — flag; test is vendor's own).

### 88. Qiita — SWE-bench Verified 500 Codex vs AIVP v2 Shadow [P1]
- Re-fetch: curl 200 (220,671 B).
- Results verbatim (JP title/table): "【個人検証】SWE-bench Verified 500問でCodex単独と自作AI Agent Harnessを比較した：73.8% vs 81.0%" / "Resolved 369 405 / 解決率 73.80% 81.00%" (Vanilla Codex vs AIVP v2 Shadow columns).
- Verdict: **CONFIRMED**. Tier B (self-built harness vs vanilla, same Codex base as described), sells: no third-party (author's own harness is subject).

### 89. Qiita yanma0102 DGX Spark — OpenCode/Pi/Claude Code 30-task [P1]
- Re-fetch: curl 200 (157,297 B).
- Results verbatim (JP): "30タスクの実測（同一モデル） ハーネス 成功率 コスト/成功 中央値時間 ターン数 Pi 21/30（70%） $0.078 362.9秒 16.3 OpenCode 19/30（63%） $0.119 280.6秒 13.1 Claude Code 19/30（63%） — 181.8秒 12.1" Preamble figures also on page (Pi 1,382 / OpenCode ~6,900 / Claude Code 17,134 tokens).
- Verdict: **CONFIRMED**. Tier A/D, sells: no.

### 90. Qiita Yunany90 — Antigravity vs Claude Code vs Codex same Opus [P1]
- Re-fetch: curl 200 (132,885 B).
- Results verbatim (title): "同じOpus 5.5でトークンが68〜88%少なかった：Antigravity CLI vs Claude Code vs Codexを実測" [Same Opus 5.5, 68-88% fewer tokens...]
- Verdict: **CONFIRMED (title/headline)**. Tier B pairs (same model, different harnesses but vendor pairings), sells: no.

### 91. rajshah4/harness-benchmark — OpenHands/Pi/OpenCode [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| Pi | 8/8 | 85 | 573,137 | 6,743 | 678.0 s | $0.3345 |" / "| OpenCode | 8/8 | 100 | 1,233,824 | 12,338 | 838.6 s | $0.5711 |" / "| OpenHands | 8/8 | 113 | 3,028,731 | 26,803 | 1,140.8 s | $1.2489 |"
- Verdict: **CONFIRMED**. Tier A, sells: no.

### 92. raphaeldelors-code/harnessbench — pilot archive [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "The site ships empty by design." / "the 2026-11 pilot runs are quarantined in archive/runs-2026-11/ and are never comparable to v2 rows." Inventoried JSON ("mini resolved 5 calls 366; claude-code resolved 5 calls 484; pi resolved 5...") NOT in README (grep NO) — in archive/runs data file.
- Verdict: **CORRECTED (numbers in archive sub-file, not README)** — design + quarantine caveat CONFIRMED; 5/10 pilot numbers unverified from README primary here. Tier A pilot-archive only, sells: no.

### 93. red010182/agent-harness-benchmark — 5 SDK harnesses GLM-5.3-Flash [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| DSH | 111 (88.8%) |" / "| SDK | 110 (88.0%) |" / "| DA | 107 (85.6%) |" / "| ADK | 107 (85.6%) |" / "| OAI | 96 (76.8%) |"
- Verdict: **CONFIRMED**. Tier A SDK harnesses e-commerce tasks, sells: no.

### 94. Requesty via Agents Daily summary [P1]
- Re-fetch: curl https://agentsdaily.dev/archive/deepseek-v4-1-flash-1214-ties-for-4th-of-36-on-requesty-coding-benchmark 200 (26,028 B).
- Results verbatim: "Requesty says DeepSeek V4.1 Flash 1214 solved 113 of 129 real Go backend tasks (87.6%), tying Claude Sonnet 5.5 and GPT-6 Astra for 4th of 36 models." / "The run cost $14.86, or $0.132 per solved task"
- Verdict: **CONFIRMED as secondary summary** (Requesty primary not fetched here — trace required before counting as primary). Tier B models, sells: no (Agents Daily summarises).

### 95. roboco-io/coding-agent-benchmark — Ralph-loop [P1]
- Constructed URL https://github.com/roboco-io/coding-agent-benchmark — curl HTML 200 + raw README 200 (84,980 B large).
- Results verbatim FOUND: "PTE 1,128,420 vs Ralph 136,506 (8.27×)" (token proxy EXP-001 as inventoried).
- Verdict: **CONFIRMED**. Tier B model×harness completions, sells: no.

### 96. Habr NullPilot — GigaChat vs DeepSeek in Pi/OpenCode/DSH 240 runs [P1]
- Re-fetch: curl https://habr.com/ru/articles/1119324/ 200 (186,220 B).
- Results verbatim (RU, translated here): "Сравнил GigaChat 4 708B с DeepSeek V4.1 Flash 1017 в Pi, OpenCode и DeepSeek Harness. По десять попыток на каждую комбинацию - всего 240 прогонов." [Compared... 10 attempts per combination — 240 runs total] / "В трёх оболочках - Pi 1.8.0, OpenCode 2.4.5 и DeepSeek Harness 0.2.2-rc.5 - по десять попыток на каждую из четырёх задач, всего 240." Inventoried CSV fragment "CSV task on DeepSeek V4.1 Flash 6/10, 4/10 and 1/10" NOT matched verbatim (per-case tables in page, different rendering).
- Verdict: **CONFIRMED (design/size)**; per-case 6/10 fragment unverified verbatim here. Tier A known-update, sells: no.

### 97. Sakana Code + Fugu Max v2 vs Codex/Pi table [P1]
- Re-fetch: curl https://sakana.ai/sakana-code-release/ 200 (60,659 B).
- Results verbatim: "Sakana Code + Fugu Max v2 (xhigh) 65.6 80.5 90.6 58.1 82.3 59.5 75.4 0.57" / "Sakana Code + GPT-6.2 Sol (xhigh) 57.0 70.8 82.8 56.0 62.1 61.3 65.7 0.65" / "Codex + GPT-6.2 Sol (xhigh) 59.3 69.9 79.8 56.0 58.9 62.0 64.8 ..." / prose: "at xhigh it reaches the highest average resolve rate of the harnesses we tested (75.4% at $0.57 per task)"
- Verdict: **CONFIRMED**. Tier B pairs, sells: yes (Sakana Code/Fugu).

### 98. Search-Engine Bench arXiv:2612.16984 [P1]
- Re-fetch: HF papers API 200 + arXiv abs 200.
- Abstract verbatim FOUND: "Each task separates interactive development on public validation data from isolated evaluation on private held-out queries. We further evaluate representative proprietary and open-..." Inventoried lines with brackets "[build]" / "found all 10 nearest neighbors..." NOT in abstract fetched (full-text claims).
- Verdict: **CONFIRMED (abstract-level)**; bracketed headline details unverified from abstract. Tier B pairs, sells: no.

### 99. senna-lang/harness-bench — 5 harnesses Qwen3-Coder-30B [P1]
- Re-fetch: curl HTML 200 + raw README 200 (1,699 B — layout doc only: results/<date>-<model-slug>/results-*.csv structure).
- Inventoried table ("| Claude Code | 93.3% | 370,314 |..." etc.) NOT in README (grep NO Claude Code/93.3%). Results CSVs are in results/ subdirs not fetched here.
- Verdict: **CORRECTED (headline unverified from README)** — repo structure CONFIRMED; 93.3%/100% numbers need results CSV. Tier A claimed, sells: no.

### 100. Session-Bench jazzyalex [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "1 | DeepSeek Harness CLI | 96.9 | 3" / "2 | Pi | 96.4 | 3" / "6 | Claude Code CLI | 89.3 | 3" / "8 | Codex CLI | 87.5 | 3" / "12 | Cursor CLI | 78.1 | 3"
- Verdict: **CONFIRMED**. Tier B (session-format survival across harnesses), sells: no.

### 101. Ship Harness Bench grigio (github) [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "Each agent received the **same prompt** and produced a browser-based 3D ship simulator:" + prompt "Create a beautiful, relaxing, 3D ship simulator for the browser with the sun in the horizon alternating day and night and when you click on the sea the water makes a wave" / "The same model can produce vastly different results depending on the tooling around it." Inventoried "26 agents · same prompt · different results" / "Browser-use is key..." NOT matched contiguous in README fetched (agent list present incl. Codex/DSH/Jcode rows).
- Verdict: **CONFIRMED (design/prompt)**; "26 agents" count unverified verbatim here. Tier B pairs n=1 qualitative, sells: no.

### 102. Sigmabench [P1] — DUPLICATE-RISK boards slice
- Re-fetch: curl https://sigmabench.com/ 200 (123,830 B) + capture adv-04 (built-in browser capture).
- Homepage verbatim: "On production codebases, Sigmabench shows agent performance varies 30-60%" / "Codex CLI (GPT-5.2 Codex) is the most accurate we've tested, ranks #3 on Sigmabench" FOUND. Capture rows verbatim: "Cursor CLI Composer-1 Accuracy: 39.1% Consistency: 50.9% Speed: 39.5% 42.9%" / "Codex CLI GPT-5.3 Codex Accuracy: 46.7% Consistency: 63.5% Speed: 22.8% 40.7%" (not in curl homepage text — JS/gated board; capture is source).
- Verdict: **CONFIRMED via capture** (curl confirms positioning/methodology framing; rows via adv-04). Tier B, sells: no (benchmarking service).

### 103. Simon Shine — Claude Code vs OpenCode AutoAgents [P1]
- Re-fetch: curl 200 (32,292 B).
- Results verbatim: "Claude is considerably faster, but neglects testing. OpenCode's tests were not end-to-end."
- Verdict: **CONFIRMED**. Tier A qualitative, sells: no.

### 104. Sineframe M3 dev.to — Haiku 82% vs 65% MCP [P1]
- Re-fetch: curl 200 (85,855 B).
- Results verbatim: "the same Claude Haiku 5.5 scored 82.0% across 21 MCP servers when driven by OpenCode 1.19.5 and only 65.4% when driven by Claude Code 2.1.312" / "Across the full 21 the totals were 82.0% / 65.4% / 56.5%." / "OpenCode dropped to 66.3% while Claude Code collapsed to 34.5% and Codex to 17.2%."
- Verdict: **CONFIRMED** (secondary dev.to of #105 primary — do not double-count). Tier A, sells: yes (SineFrame).

### 105. SineFrame M3 primary — 17 points on 21 MCP servers [P1]
- Re-fetch: curl https://sineframe.com/blog/same-model-different-agent 200 (17,501 B).
- Results verbatim: "Through OpenCode it answered 82.0% of the tasks correctly from the server. Through Claude Code it answered 65.4%." Table: "11 with no built-in overlap 93.5% 96.2% 92.1% / 10 that overlap a built-in 34.5% 66.3% 17.2% / All 21 65.4% 82.0% 56.5%" Inventoried CI/"Five of ten features..." lines NOT matched verbatim (different page version/section).
- Verdict: **CONFIRMED (headline table)**. Tier A for Haiku pair, B for Codex row, sells: yes.

### 106. SlopCodeBench arXiv:2603.24755 [P1]
- Re-fetch: HF papers API 200 + arXiv abs 200.
- Results verbatim: "no agent fully solves any problem end-to-end, and the best agent passes 14.8% of checkpoints" / "structural erosion rising in 77% of trajectories and verbosity in 75.5%" / "agent code is 2.3x more verbose and 2.0x more eroded"
- Verdict: **CONFIRMED**. Tier B pairs + maintainability, sells: no.

### 107. SnowPR Snowflake Cortex Code [P1] — DUPLICATE-RISK vendor slice
- Re-fetch: curl https://www.snowflake.com/en/blog/engineering/Benchmarking-coding-agents/ 403 (5,331 B bot-check shell). Capture adv-08 (built-in browser capture) read.
- Capture verbatim: "Figure 1: Pass@3 against cost per trial for seven agents: opus-5 in four harnesses and haiku-5.5 in three, on 65 tasks with three trials each." / "With opus-5, all four harnesses pass 84.1% to 85.1% of trials, a spread too small for 65 tasks to detect (Figure 1). They differ in cost instead: Per trial, REM mode cost $6.34, Claude Code $6.51, Cursor $6.93 and code mode $8.19. ... It also solved the most tasks at least once, 62 of 65."
- Verdict: **CONFIRMED via capture; UNREADABLE via curl (403)** — exact curl: HTTP 403, 5,331 bytes Cloudflare shell (same as inventory). Tier A, sells: yes (Snowflake Cortex Code).

### 108. Stet leaderboard (stet.sh) [P1]
- Re-fetch: curl 200 (1,143,224 B).
- Results verbatim FOUND: "A directional read from 24 merged changes in Stet's own repo" / "2 directional Opus 5 medium claude-code · medium reasoning ... Stet score 60.6 ... Solved 15 of 24" (partial row in stripped text). Inventoried FAQ line "Each model ran in its native agent harness at default settings..." NOT matched verbatim here.
- Verdict: **CONFIRMED (board/size)**; FAQ wording unverified here. Tier B/C merged-PR flavour, sells: no.

### 109. Strands Agents — 94,000 trials harness cost [P1]
- Re-fetch: curl 200 (181,100 B).
- Results verbatim: "On OpenAI models, Strands harness has both the lowest estimated cost (~$0.20 per trial) and the highest accuracy (71.02%). The priciest harness, OMP (~$0.49), scores 69.73%." / "On open-weight models, the most expensive harness (OpenCode, ~$1.96) does post the top accuracy (42.93%), but it costs just over 3x the cheapest option, DeepSeek Harness (~$0.62)." / "cost per trial runs from about $0.74 to $1.57. That's roughly 2.1x the cost for the same models doing the same work"
- Verdict: **CONFIRMED**. Tier A/D, sells: yes (Strands harness is publisher's contestant).

### 110. TanXiao coding-agent-harness-eval mini-swe vs DSH vs Pi [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| 1 | DeepSeek Harness | **88** | 12 / 13 |" / "| 2 | Pi | **86** | 12 / 13 |" / "| 3 | mini-swe-agent | **62** | 9 / 13 |"
- Verdict: **CONFIRMED**. Tier A n=1 project, sells: no.

### 111. Trent AI — Claude/Codex/Semgrep/CodeQL/Trent 28 CVEs [P1]
- Re-fetch: curl 200 (211,685 B).
- Results verbatim: "Right bug type in the right file (Detection Rate): Trent 25%, Claude Code 8.7%, CodeQL 3.7%, Semgrep 3.6%, Codex 1.8%." / "Right bug type anywhere in the repo (Category Detection Rate): Claude Code 65%, Trent 64.3%, Semgrep 42.9%, Codex 17.9%, CodeQL 11.1%."
- Verdict: **CONFIRMED**. Tier B, sells: yes (Trent).

### 112. tsaol/harness-eval — pi vs dsh vs deepagents Opus 5.5 [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| 🟣 pi 1.8.0 | **81.8%** | **$0.138** | **2.9 分钟** |" (TB2.0 77 tasks x2) / "deepagents 0.7.44 **0.674** ... pi 1.8.0 0.671 ... dsh 0.2.2-rc.5 0.643" (Harness-Bench 272 tasks x1) / "所有两两差值的 95% 置信区间都跨过 0" [all pairwise 95% CIs cross 0]
- Verdict: **CONFIRMED**. Tier A, sells: no.
