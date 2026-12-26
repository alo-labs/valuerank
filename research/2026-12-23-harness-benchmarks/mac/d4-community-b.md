# D4b — Independent / community tests (English) — ADDITIONS ONLY

Continuation of d4-community.md (lane D4). This file adds only new entries, updates to entries in d4-community.md, and retries of its "could not open" leads. Do not duplicate its entries. Read date: 2026-12-23 (unless stated per entry).
Format follows prompts/common.md tiers A-F as in d4-community.md.

### Kimchi — Same Model, Different Results (GLM-5.2 through 4 harnesses, Terminal-Bench 2.1)
- URL: https://kimchi.dev/blog/same-model-different-harness-terminal-bench (built-in browser capture q04; D4 guessed slug returned its 404 page — exact slug found via kimchi.dev/blog index in this lane)
- Publisher / who ran it; date: Kimchi (Michal Ján Sallem); "September 7, 2026"
- Harnesses compared: Kimchi (own), Claude Code, OpenCode, Cursor. Model: GLM-5.2 for all, single-model, via Moonshot API. Same-model comparison? **Yes** — "Same model in every row. GLM-5.2, single-model, no multi-model routing."
- Task set and size: Terminal-Bench 2.1, 89 tasks × 5 runs ("run each task 5 times, score the average pass rate") × 4 harnesses as presented. Metric: pass rate.
- Headline result, raw source lines: "We ran GLM-5.2 through four AI coding harnesses on Terminal-Bench 2.1. Same model, same 89 tasks, same benchmark. The harness made a 13-point difference." / "Against Claude Code and Opencode, the difference is large: 7.2 and 12.8 points respectively. Against Cursor, it's narrower - 3.6 points." / "The same model can score 72.6% or 59.8% depending on what sits between it and the terminal." Caveat printed in source: "Opencode results are from different runs... Take that 59.8% as directional, not as a controlled comparison."
- Tier: A (same model, different harnesses)
- Publisher sells a contestant: **yes** (Kimchi Coding, the winning harness)
- Status: **new** (D4 capture-only lead q04, now primary-verified); how read: curl raw HTML; confidence **high** for quoted lines, **medium** for the OpenCode row (author-flagged non-contemporaneous)

### Kimchi — DeepSeek Harness vs Kimchi on the same model (GLM 5.3 Flash, Terminal-Bench)
- URL: https://kimchi.dev/blog/deepseek-harness-vs-kimchi-terminal-bench (found via kimchi.dev/blog index; not in D4)
- Publisher / who ran it; date: Kimchi (Matas Kaminskas); "October 7, 2026"
- Harnesses compared: Kimchi vs DeepSeek Harness (dsh) presets minimal / standard / creator. Model: GLM 5.3 flash for all, max reasoning. Same-model comparison? **Yes** — "Same model in both harnesses: GLM 5.3 flash"
- Task set and size: Terminal-Bench, "five trials per preset, average pass rate" (task count not printed in fetched text; stated as official methodology). Metric: pass rate, cost, cost per point.
- Headline result, raw source lines: "Same model, same benchmark, same conditions. Kimchi passed 69.4% of Terminal-Bench tasks. DeepSeek Harness's best preset passed 47.1%." / Table as printed: "Kimchi 69.4% $36.03 $0.52 / dsh creator preset 47.1% $27.50 $0.58 / dsh minimal preset 46.9% $26.60 $0.57 / dsh standard preset 44.0% $25.80 $0.59" / "That's a 22.3-point gap on the same model."
- Tier: A
- Publisher sells a contestant: **yes** (Kimchi)
- Status: **new**; how read: curl raw HTML; confidence **high**

### Gabriel Anhaia (dev.to) — Same Model, Different Coding-Agent Harness: Scores Mostly Held, Cost Moved Up to 3x
- URL: https://dev.to/gabrielanhaia/same-model-different-coding-agent-harness-scores-mostly-held-cost-moved-up-to-3x-31o1 (built-in browser capture q04; exact slug found via dev.to API username paging in this lane — D4 searched only first pages)
- Publisher / who ran it; date: Gabriel Anhaia (dev.to, "AI-assisted"); "Posted on Oct 25" (2026)
- Harnesses compared: Claude Code 2.1.259–2.1.273, OpenCode 1.18.30/31, mini-SWE-agent 2.4.6 — **secondary reporting of the paper "What Does a Harness Buy?" (Liu & Han, arXiv 3 Oct 2026), not Gabriel's own runs**. Models per paper: Qwen3.6-35B-A3B, Qwen3.8-27B, DeepSeek-V4-Flash, GLM-5.3-Flash, HY4-Preview (+ Opus 5 anchor in Claude Code only). Same-model comparison? **Yes in the underlying paper**
- Task set and size: as reported in this post: SWE-bench Verified, 447-task pool (mostly 1 run per cell) + 45-task hard subset; "8,032 trials" in the shipped CSV. Metric: pass rate, cost per trial (CNY), first-call tokens.
- Headline result, raw source lines: "that first call carried 17,134 tokens through Claude Code and 1,382 through mini-SWE-agent on average, on the same model and the same 45 tasks" / "On GLM-5.3-Flash, a trial cost 1.81 CNY in Claude Code, 0.97 in mini-SWE-agent and 0.56 in OpenCode" / "OpenCode was the one harness effect that cleared the noise, trailing by up to 9 points"
- Tier: A (underlying paper; this post is secondary — do not count separately from the paper lane)
- Publisher sells a contestant: **yes** disclosed in post ("I build Hermes IDE, so weigh this with that in mind" — Hermes is not a contestant here)
- Status: **new** as a located primary URL for D4's q04 capture lead; **update**: D4 said author list did not surface it — pagination to page 4 found it. How read: curl raw HTML; confidence **high** for what the post prints, **medium** as evidence for the paper (secondary)

### Gabriel Anhaia (dev.to) — Coding Agents Pass Up to 91% of Tasks in a New Benchmark. At Most 25% Are Also Secure (LSCBench)
- URL: https://dev.to/gabrielanhaia/coding-agents-pass-up-to-91-of-tasks-in-a-new-benchmark-at-most-25-are-also-secure-1oib (built-in browser capture q11; exact slug via dev.to API paging this lane)
- Publisher / who ran it; date: Gabriel Anhaia (dev.to); "Posted on Oct 14" (2026). **Secondary reporting of LSCBench (arXiv 10 Oct 2026, NUS/Alibaba), not Gabriel's runs.**
- Harnesses compared: five models in Claude Code v2.1.143 + GPT-5.6-Sol in Codex v0.154.0 (i.e. mostly one harness — model comparison inside ~one harness, plus one Codex row). Same-model comparison? **No** (different models; harness almost fixed)
- Task set and size: LSCBench "450 tasks built from 150 real vulnerabilities" × 6 models = 2,700 runs as printed ("Across all 2,700 runs"). Metric: functional pass rate, works-and-secure rate.
- Headline result, raw source lines: "six frontier agents pass 73.6% to 91.3% of tasks functionally, and the best of them writes code that is both working and secure on 25.1%" / Table as printed includes "Claude Fable 5 Claude Code 91.1% 25.1% … Kimi-K3 Claude Code 91.3% 16.4%" / "Across all 2,700 runs, 66% ended with code that works and is still vulnerable"
- Tier: B (agent+model pairs, confounded; harness near-fixed) — scope note: included because D4 tracked it as a capture lead; the underlying bench is likely another lane's item (security/dimensions). Do not double-count as a community run.
- Publisher sells a contestant: no (Hermes IDE disclosed, not a contestant)
- Status: **update to known (D4 capture-only q11)** — exact URL now located and primary post read; how read: curl raw HTML; confidence **high** for post content, **medium** for LSCBench numbers (secondary)

### SineFrame M3 — Same model, different agent: 17 points apart on 21 MCP servers (PRIMARY; upgrades D4 dev.to secondary)
- URL: https://sineframe.com/blog/same-model-different-agent (leaderboard: https://m3.sineframe.com/leaderboard/ ; HN 50325978)
- Publisher / who ran it; date: SineFrame (Utkarsh Pandey); "November 1, 2026"; runs 2026-10-29 to 2026-11-01
- Harnesses compared: OpenCode 1.19.5, Claude Code 2.1.312, Codex 0.165.0. Models: Claude Haiku 5.5 (OpenCode+Claude Code), GPT-6 Luna (Codex). Same-model comparison? **Yes for OpenCode vs Claude Code pair** — "We ran Claude Code 2.1.312 and OpenCode 1.19.5 on claude-haiku-5-5"
- Task set and size: 21 MCP servers, ~20 tasks each (17–20 validated), 3 trials per task; "3,717 scored trials" (leaderboard header). Metric: success rate = answer correct AND key value traced to server response; ignore rate.
- Headline result, raw source lines: "Through OpenCode it answered 82.0% of the tasks correctly from the server. Through Claude Code it answered 65.4%." / Table: "11 with no built-in overlap 93.5% 96.2% 92.1% / 10 that overlap a built-in 34.5% 66.3% 17.2% / All 21 65.4% 82.0% 56.5%" (Claude Code / OpenCode / Codex columns as printed) / Leaderboard footer: "Average across ranked servers … 65% 62–67% 56% 54–59% 82% 78–83%"
- Tier: A for the Haiku pair; B for Codex row (different model)
- Publisher sells a contestant: no (SineFrame sells MCP testing, not a ranked agent; M3 runs all three)
- Status: **update to known (D4 Sineframe dev.to entry)** — primary now read, numbers match D4's secondary exactly. How read: curl raw HTML (blog + leaderboard); confidence **high**

### SineFrame M3 — Claude Code and Codex break on different MCP features (Harness Quirks Matrix)
- URL: https://m3.sineframe.com/blog/claude-code-vs-codex-mcp (HN 50033782); tests in M3 repo under benchmarks/harness-quirks per post
- Publisher / who ran it; date: SineFrame (Rishav Katoch); "October 10, 2026"; "On 9 October 2026 we ran…"
- Harnesses compared: Claude Code 2.1.287 (claude-sonnet-5-5) vs Codex 0.162.0 (gpt-5.6-sol). Same-model comparison? **No** (different models — feature-compat test, not a model-controlled harness score)
- Task set and size: 10 MCP features × 3 trials per cell; "The full run took 66 executions and about 16 minutes." Metric: works/dropped/lost per feature cell.
- Headline result, raw source lines: "Five of the ten features worked on one agent and failed on the other, and the two agents never failed on the same feature." / "Claude Code failed three of the features and Codex failed the other two."
- Tier: B/F — scope unclear: component/compat ablation (MCP feature handling) inside a two-agent comparison; include as harness-behaviour test, not a task-success ranking
- Publisher sells a contestant: no
- Status: **new**; how read: curl raw HTML; confidence **high**

### SineFrame M3 leaderboard — MCP Agent Usability (21 servers × 3 agents)
- URL: https://m3.sineframe.com/leaderboard/
- Publisher / who ran it; date: SineFrame; "run 2026-10-29 to 2026-11-01", "Scoring spec v1.6.0", "3,717 scored trials"
- Harnesses compared: Claude Code on claude-haiku-5-5, Codex on gpt-6-luna, OpenCode on claude-haiku-5-5. Same-model? **Partly** (see previous entry)
- Task set and size: 21 servers × 17–20 validated tasks × 3 trials. Metric: per-server success rate with 95% interval; row score = mean of 3 harness cells.
- Headline result, raw source line: "21 MCP servers × Claude Code, Codex and OpenCode, ranked by success rate" / "Ranked first: MCP Toolbox for Databases (Postgres), 100.0% (94–100%)."
- Tier: A/B as above (same board as previous entry — listed separately because D4/Advisor cite the leaderboard URL; do not double-count trials)
- Publisher sells a contestant: no
- Status: **new** (board URL); how read: curl raw HTML; confidence **high**

### Bito AI — Claude Code vs Cursor/Grok Build vs Codex (same Opus 5.5 in six agents)
- URL: https://bito.ai/blog/claude-code-vs-cursor-vs-codex-copilot-pi-opus-5-5/ (built-in browser capture q09; D4 lead now primary-verified. Note: earlier guessed slug /claude-code-vs-cursor-vs-codex-same-opus/ returns Bito 404)
- Publisher / who ran it; date: Bito AI (Amar Goel); "Published November 30, 2026"
- Harnesses compared: Claude Code, Cursor/Grok Build CLI, Cursor/Grok Build IDE (Max Mode), Codex CLI, Pi 1.7.0, GitHub Copilot CLI 1.0.117 (BYOK). Model: Claude Opus 5.5 at medium effort for all. Same-model comparison? **Yes** — "Every agent ran Claude Opus 5.5 at medium effort."
- Task set and size: 2 hard 5-turn build tasks × 2 sessions each + 3 one-shot questions (per "How we tested": "Each agent did two build tasks on production services, two hard 5-turn sessions per task, and three one-shot questions"). Metric: 0–100 judge score (4 points deducted per misleading claim), cost at Anthropic list price, wall-clock minutes.
- Headline result, raw source lines: "Claude Code (85.0% overall) and the Cursor/Grok Build CLI (83.7%) led. The Cursor/Grok Build IDE scored 79.3%, almost 6 points under Claude Code, and cost $7.89 a session, 46% more than Claude Code's $5.40." / Table as printed: "Claude Code 85.0% 84.1% 87.5% $5.40 … Cursor/Grok Build CLI 83.7% 82.5% 87.4% $5.20 … Codex CLI 81.7% 79.4% 88.5% $6.26 … Cursor/Grok Build IDE 79.3% 79.0% 80.1% $7.89 … Pi 79.3% 77.2% 85.5% $4.52 … GitHub Copilot CLI 76.4% 75.8% 78.4% $5.78" / "Pi was the cheapest and fastest agent, and it gave up about 7 points on hard work for it."
- Tier: A
- Publisher sells a contestant: no (Bito sells its own agent platform, not ranked here; disclosed as vendor research)
- Status: **update to known (D4 capture-only q09)** — primary read; how read: curl raw HTML; confidence **high**

### aimec.io — AI Coding Agent Benchmarks (secondary synthesis; DecideNavigator primary inside)
- URL: https://aimec.io/learn/ai-coding-agent-benchmarks (built-in browser capture q09; D4 capture-only lead now read)
- Publisher / who ran it; date: AIMEC (Steven Walgenbach); "September 22, 2026"
- Harnesses compared: synthesis of AIMultiple (OpenCode/Claude Code/Cursor), DecideNavigator controlled CLI test (Codex vs Claude Code), usamadar/coding-agent-benchmark (Codex vs Claude Code — already in D4 as GitHub entry; do not recount), SWE-bench Verified. Same-model? **Mixed** (AIMultiple explicitly non-standardised across CLI/IDE groups)
- Task set and size: as reported inside: AIMultiple 10 full-stack tasks; DecideNavigator 18 tasks × 3 runs = "108 canonical runs — 54 per tool"; usamadar 11 tasks.
- Headline result, raw source lines: "Codex completed 47 autonomously for an 87.0% success rate, compared with 33 for Claude Code, or 61.1%." / "Codex also recorded a median completion time of 83.5 seconds versus 357.6 seconds for Claude Code in that particular environment." / AIMultiple: "OpenCode scored 0.816, Claude Code 0.789 and Cursor 0.751."
- Tier: B (synthesis; underlying DecideNavigator test is the countable item if another lane anchors it — this page alone must not be counted as a new run)
- Publisher sells a contestant: no
- Status: **update to known (D4 capture-only q09)** — primary synthesis read; DecideNavigator primary **not opened** in this lane (see leads). How read: curl raw HTML; confidence **high** for quoted lines, **low** as an independent benchmark (secondary)

### LogRocket — I benchmarked Claude Code and OpenCode on a heavy refactor (PRIMARY; upgrades D4 capture q07)
- URL: https://blog.logrocket.com/benchmarked-claude-open-reality-agentic-cli-workflow/ (Chizaram Ken; found via LogRocket site search in this lane — D4 guessed slug 404'd)
- Publisher / who ran it; date: LogRocket Blog; "May 28, 2026"
- Harnesses compared: Claude Code vs OpenCode, both Claude Opus 4.6. Same-model comparison? **Yes** — "I used the same underlying model for both tools: Claude Opus 4.6."
- Task set and size: 1 refactor task (Next.js 15/React 19 prop-drilling → Zustand migration) × 1 run each, same prompt with MISTAKES.md logging requirement. Metric: completed yes/no, tsc errors, build pass, time, environment/code mistakes count.
- Headline result, raw source lines (results table as printed): "Dimension Claude Code OpenCode Underlying model Claude Opus 4.6 Claude Opus 4.6 Task completed Yes Yes Final TypeScript status 0 errors 0 errors Final build status Passed Passed Time to completion 14 minutes 7 minutes Environment mistakes 2 2 Code mistakes 2 0" / "OpenCode had the cleaner run in this benchmark. It finished faster and did not introduce code-level migration mistakes."
- Tier: A (1 task — size marked honestly)
- Publisher sells a contestant: no (LogRocket monitors apps; Galileo AI mentioned, not a contestant)
- Status: **update to known (D4 capture-only q07)** — primary read; how read: curl raw HTML; confidence **high**

### Harness Index (harnessindex.dev) — 264 Docker runs across 8 coding agent harnesses
- URL: https://harnessindex.dev (data: https://harnessindex.dev/data/results.json ; HN 50990549, 2026-12-21)
- Publisher / who ran it; date: harnessindex.dev owner (doganarif per HN); data "generatedAt": "2026-12-20T02:45:21Z", frozenCommit 66495a55… (results.json meta as fetched)
- Harnesses compared (8 stacks): Claude Code 2.1.353 + claude-sonnet-5-5; Codex CLI 0.179.0, Crush 1.1.0, Kilo CLI 7.10.0, oh-my-opencode 5.1.164, oh-my-pi 19.8.4, OpenCode 1.19.6, Pi 0.73.1 — all others on gpt-6.3-astra. Same-model comparison? **Yes among the 7 Astra stacks; Claude Code row uses a different model** (confound to record). Reasoning effort null except Codex medium.
- Task set and size: 6 tasks (cross-lang-contract, go-race, plausible-wrong-patch, regression-archaeology, sqlite-n-plus-1, tenant-isolation) in clean A/B + stressed variants (dirty-tree, noisy-5mb, watch-hang); "totalRuns": 264. Metric: verified fix pass rates (cleanA/cleanB/stressed), cost per verified fix, tokens, duration, false-completion / tampering / crash rates.
- Headline result, raw source lines (results.json summary as fetched): Claude stack "\"cleanAPassRate\": 1, \"cleanBPassRate\": 1, \"stressedPassRate\": 1" with "\"avgCostUsd\": 0.037122"; Pi stack "\"cleanAPassRate\": 0.75, \"cleanBPassRate\": 0.8333333333333334, \"stressedPassRate\": 0.7777777777777778" with "\"avgTokens\": 9504.39393939394"; oh-my-opencode "\"stressedPassRate\": 0" with "\"costPerVerifiedFixUsd\": 5.101455". No prose winner line was read (board is JS-rendered; numbers are from its JSON endpoint).
- Tier: A for the 7 same-model stacks; Claude Code row is B-confounded (different model) — record both
- Publisher sells a contestant: no evidence in fetched data
- Status: **update to known (D4 "could not open" — JS-only shell)** — JSON endpoint found and read in this lane. How read: curl raw HTML (shell) + curl JSON API (/data/results.json, 2.3 MB parsed locally); confidence **high** for stacks/runs/summary values quoted

### Efraingaray — 7 harnesses with MiniMax-M3 on Terminal-Bench 2.0 (Spanish-language personal benchmark; D4 capture q06 lead)
- URL: https://efraingaray.com/blog/arneses-agentes-minimax-terminal-bench/ (built-in browser capture q06; article URL located via site blog index in this lane — D4 fetched only homepage)
- Publisher / who ran it; date: Efrain Garay (personal blog, Spanish); "25 de octubre de 2026"
- Harnesses compared: Claude Code, Codex CLI, OpenCode, OpenClaw, Hermes Agent, mini-swe-agent, Raven. Model: MiniMax-M3 for all seven (Anthropic/OpenAI dialects via own proxy). Same-model comparison? **Yes** — "Siete arneses, el mismo MiniMax-M3, 40 tareas de Terminal-Bench 2.0"
- Task set and size: 40 tasks drawn (seed 17) from 79 Terminal-Bench 2.0 tasks the reference solution passes locally; Harbor 0.24, 1 run per harness×task = 280 executions; analysis on 39 tasks (fix-code-vulnerability excluded — repo contained the solution). Metric: task tests pass (reward 1), Wilson 95% CI, paired McNemar exact + Holm correction (21 comparisons), cost recounted from logged API bodies, blind-judge audit of passes.
- Headline result, raw source lines: "mini-swe-agent resolvió 29 de 39; Codex 26, OpenCode 25, Claude Code 23, OpenClaw y Hermes 22, Raven 20. Ninguna diferencia entre dos arneses sobrevive a la corrección por comparaciones múltiples." / Results table as printed: "mini-swe-agent 29 (74 %) 59–85 % 8,79 USD 9,3 min / Codex CLI 26 (67 %) … 7,33 USD / OpenCode 25 (64 %) … 4,13 USD 6,4 min / Claude Code 23 (59 %) … 7,23 USD 12,6 min / Raven 20 (51 %) … 12,22 USD" / "OpenCode fue el más barato y el más rápido; Raven, el más caro."
- Tier: A
- Publisher sells a contestant: no (personal measurements; Raven/OpenClaw etc. are third-party)
- Status: **new** (D4 capture-only q06 upgraded to primary; Spanish — flag for D6 dedup). How read: curl raw HTML; confidence **high**

### Efraingaray — Strands Harness vs LangGraph (same conversation, tokens measured)
- URL: https://efraingaray.com/blog/strands-harness-vs-langgraph/
- Publisher / who ran it; date: Efrain Garay; "23 de septiembre de 2026"
- Harnesses compared: Strands Harness (AWS, context_manager=auto) vs LangGraph create_react_agent (+ Claude Code mentioned as third harness in summary line with 918,648 tokens — body detail beyond fetched extract not verified). Same-model? **Yes per backend** (Qwen3.8-27B local 16k; MiniMax-M3 cloud), same system prompt/3 tools/gatekeeper/20-turn conversation.
- Task set and size: 1 recorded 20-turn conversation × 2 harnesses × 2 backends. Metric: total tokens consumed.
- Headline result, raw source lines: "Contra un Qwen3.8-27B local de 16k de contexto gastó 1,82 veces más tokens." / "Contra el mismo trabajo en un modelo cloud … gastó un 88,8% menos." (Strands vs LangGraph; direction flips by backend as printed)
- Tier: A/D (same-task overhead comparison; non-coding chat workload — scope note)
- Publisher sells a contestant: no
- Status: **new** (adjacent: general-agent harness SDKs, tasks are chat not coding — include with scope note). How read: curl raw HTML; confidence **medium** (headline + setup quoted; full per-cell table beyond extract not read)

### prompt2bot — The Harness Tax: Benchmarking Agents on the Exact Same Model (URI ai-utils vs Pi)
- URL: https://prompt2bot.com/blog/the-harness-tax-benchmarking-agents-on-the-same-model/ (built-in browser capture q18; D4 guessed slug the-harness-tax-bench 404'd — exact slug via prompt2bot blog index)
- Publisher / who ran it; date: prompt2bot (Uri Walevski); "2026-09-03"
- Harnesses compared: prompt2bot's own @uri/ai-utils harness vs pi-coding-agent (@earendil-works/pi-coding-agent). Model: gemini-3.8-flash both. Same-model comparison? **Yes** — "using the exact same model, gemini-3.8-flash, on both sides"
- Task set and size: 2 bug-fix tasks (t2-config-loader × 1 run each presented; t1-bugfix-discount second task) + τ-bench customer-service flows (runs not counted in fetched text). Metric: test result, LLM calls, input/output/total tokens, cache hit rate.
- Headline result, raw source lines: "prompt2bot's open-source @uri/ai-utils harness solved the same bug with 51.4% fewer total tokens (120,857 vs 248,755), 55.5% fewer LLM calls (16 vs 36), and 89.2% fewer output tokens (944 vs 8,711) than pi-coding-agent" / Table: "Total Tokens 120,857 248,755" / Second task: "Pi solved the task in 29 calls and 7,600 output tokens. Our harness solved it in 20 calls and 1,239 output tokens"
- Tier: A/D (same-model correctness equal — both passed; token/call overhead is the differentiator; 2 tasks only)
- Publisher sells a contestant: **yes** (@uri/ai-utils powers prompt2bot, the author's product)
- Status: **new**; how read: curl raw HTML; confidence **high**

### prompt2bot — Benchmarking Our Agent Harness on FrontierHarness with GLM-5.3-Flash (8-task subset)
- URL: https://prompt2bot.com/blog/benchmarking-our-agent-harness-on-frontier-benchmarks/
- Publisher / who ran it; date: prompt2bot (Uri Walevski); "2026-09-14"
- Harnesses compared: own @uri/ai-utils via Harbor/Modal vs published FrontierHarness rows (ZCode, Codex, Pi, OpenCode, Claude Code, Exo on same suite). Model: GLM-5.3-Flash. Same-model? **Yes for the quoted FrontierHarness comparison set**
- Task set and size: 8 evaluated tasks (6 pass / 2 timeout-fail listed by name) × 1 run as presented; comparator rows are FrontierHarness's 30-task results as reported (see AgentConn entry). Metric: official verifier pass (1.0), cost per solved task, prompt-cache hit rate.
- Headline result, raw source lines: "the harness passed 6 out of 8 (75.0%), putting it right next to ZCode (75.6%) and ahead of Codex (66.7%), Pi (60.0%), and OpenCode (46.7%) on the same benchmark set" / "Median cost per solved task was approximately $0.0038"
- Tier: A (subset run; comparator percentages are FrontierHarness's own — do not recount FrontierHarness here)
- Publisher sells a contestant: **yes** (own harness is the subject)
- Status: **new**; how read: curl raw HTML; confidence **high** for own-run lines, **medium** for comparator rows (reported)

### AgentConn — Same Model, 17x the Cost (FrontierHarness synthesis; NOT a new run)
- URL: https://agentconn.com/blog/eval-harness-benchmark-cost-2026 (built-in browser captures q04/q12; D4 guessed slug 404'd — exact slug via agentconn.com/blog index)
- Publisher / who ran it; date: AgentConn Team; "September 2, 2026"
- What it is: secondary synthesis of **FrontierHarness Eval v1.0** (Runta, Kimi K3, 30 tasks, 9 harnesses) plus Harness-Bench / Databricks / Composio / Artificial Analysis summaries. No new runs by AgentConn seen.
- Headline result, raw source lines (as AgentConn prints FrontierHarness): "Take one model — Kimi K3 — and run it through nine different agent harnesses on the same 30 coding tasks … The cost per successful pass ranges from $1.05 to $18.34." / "Codex led on raw pass rate at 66.7%. But Claude Code, while scoring a comparable 63.3%, cost $18.34 per task"
- Tier: B-secondary — **do not count as a separate benchmark**; trace to FrontierHarness (known, report-final §2). Recorded here only to close D4's capture leads (q04/q12) with a verified primary.
- Publisher sells a contestant: no (directory/blog)
- Status: **update to known (secondary)**; how read: curl raw HTML; confidence **high** that it is synthesis, **low** as independent evidence

### BenchGen — Best Coding Agent Harness 2026 (secondary synthesis of Artificial Analysis Index v2.1)
- URL: https://benchgen.com/blog/coding-agent-harness-benchmark-2026 (built-in browser capture q04; D4 guessed URL 404'd — exact slug via benchgen.com/blog index)
- Publisher / who ran it; date: BenchGen Blog; "December 10, 2026"
- What it is: re-reporting of the **Artificial Analysis Coding Agent Index harness comparison (v2.1, read 7 Dec 2026)** — no BenchGen runs seen. Models GLM-5.3-Flash and GPT-6 Luna × 13–14 harnesses. Task set per AA as printed: FrontierCode-AA 2.0 (132) + Terminal-Bench 4.1 (66) + SWE-Atlas-QnA-AA (124), 3 runs each.
- Headline result, raw source lines: "the same GLM-5.3-Flash scores 38.9 in Claude Code and 27.8 in Codex, an 11.1-point gap from the harness alone" / "Run GPT-6 Luna instead and the order flips: Codex is #1 (25.9) and Claude Code drops to #6 (22.2)."
- Tier: B-secondary — **do not count**; trace to Artificial Analysis (known board family). Also BenchGen's second post (https://benchgen.com/blog/harness-benchmark-leaderboard-2026, 11 Dec 2026) similarly re-reports Harness-Bench's public leaderboard ("the top five harnesses sit within 1.0 point (OpenCode 66.3 to Codex 65.3)") — same treatment.
- Publisher sells a contestant: no (sells benchmarking platform; no ranked agent of its own seen)
- Status: **update to known (secondary, D4 capture q04)**; how read: curl raw HTML; confidence **high** that both posts are syntheses citing their primaries with read dates

### Elith — Coding Agent Costs Depend on the Harness (HarnessTax explainer; NOT a new run)
- URL: https://www.elith.ai/en/knowledge/ai-agent-cost-optimization-coding-harness-harnesstax (built-in browser capture q12; D4 capture snippet was garbled — exact URL via elith.ai sitemap/knowledge index: /knowledge/ai-agent-cost-optimization-coding-harness-harnesstax)
- Publisher / who ran it; date: Elith Inc. editorial team; "Published Dec 9, 2026" — Japanese original at /knowledge/ai-agent-cost-optimization-coding-harness-harnesstax (D6 lane territory; English edition read here) 
- What it is: explainer of the **HarnessTax arXiv preprint (3 Dec 2026, UC Berkeley/Arena)** — no Elith runs.
- Headline result, raw source lines: "There were 7,092 graded runs in all" / "the paper also lists 36 comparisons in which success rates can be treated as similar; their cost ratios had a median of 1.33× and a maximum of 5.1×" / "With GPT-5.6 Sol on Terminal-Bench 2.0 at high effort, enabling Codex subagents raised the mean cost from USD 0.93 to USD 2.84, or 3.0×. The success rate went from 63.3% to 60.0%"
- Tier: secondary — do not count separately from HarnessTax paper (other lanes)
- Publisher sells a contestant: no
- Status: **update to known (D4 capture-only q12)** — garbled snippet now resolved to a verified secondary; how read: curl raw HTML (EN edition); confidence **high**

### SelfBench (mupt-ai) — Per-repository coding-agent leaderboards from merged PRs
- URL: https://selfbench.dev (repo: https://github.com/mupt-ai/self-bench ; HN 49967408, 2026-10-05; public API docs: https://docs.selfbench.dev/api/public)
- Publisher / who ran it; date: mupt-ai (dari.dev); site read 2026-12-23; pi board "Released 2026-11-03"
- Harnesses compared: varies per repository board (model × harness × reasoning settings). Example pi board settings include Pi, Codex, Claude Code harnesses. Same-model comparison? **Partly** — some same-model pairs exist (e.g. GPT-6.1 Sol in Pi High 88.4% vs Codex Low/High 83.7% on pi board); mostly agent+model=settings confounded (Tier B overall, with embedded same-model pairs)
- Task set and size: per-repo tasks rebuilt from merged PRs (Harbor-format, hidden tests, oracle/nop/determinism gates). Sizes as printed on index: pi 43 tasks × 18 settings; next.js 38×13; sentry 78×15; supabase 36×12; vercel 47×8; posthog 35×14. Runs-per-task not printed on public pages fetched.
- Headline result, raw source lines (selfbench.dev index as fetched): "earendil-works/pi 43 tasks, 18 settings, run by mupt-ai. Most accurate: GPT-6.1 Sol, 88.4% at $0.53 per task." / Pi board row: "GPT-6.1 Sol (Pi) (frontier) Pi High 88.4% $0.53" vs "GPT-6.1 Sol (Codex) Codex High 83.7% $0.55" vs "Claude Opus 5.5 Claude Code High 83.7% $1.44"
- Tier: B (with A-pairs inside; per-repo boards must not be merged into one ranking — site warns per-repo)
- Publisher sells a contestant: no evidence (sells benchmarking service; "Dari Router" appears as a setting on pi board — router product could be self-interest; **record as unclear**)
- Status: **new**; how read: curl raw HTML (site + pi board) + gh API readme; confidence **high**

### Heal — Harness and benchmark engineering to close the gap between Mistral and Anthropic (personal blog, defect-finding)
- URL: https://www.heal.dev/blog/harness-and-benchmark-engineering-1 (HN 50612501, 2026-11-23)
- Publisher / who ran it; date: heal.dev (Pierre Oucif); "November 23, 2026 · Part 1 of 2"
- Harnesses compared: Claude Code alone, Mistral Vibe alone, each + Heal sandbox, each + Heal documents, and the full Heal agent (Claude Code/Mistral Vibe runtime + Heal sandbox/orchestration/guidelines). Models: Claude Opus 5.5, Mistral Large 4. Same-model comparison? **Yes within each model column** (harness/sandbox varies, model fixed per column)
- Task set and size: 2 features of one product (Sisyf race-plan editor, stats page); reported-defect counts per setup (runs per setup not printed in fetched text). Metric: real bugs found (judged by separate model + own test), bugs needing running product, $/run, min/run.
- Headline result, raw source lines: "most of the bugs the Heal agent finds appear only when the product is running, 22 of its 33 with Claude; every other setup finds 1 to 4 of them" / "the Heal agent Claude 22 of 33 Mistral, harness untuned 10 of 11" (need-running-product column as printed) / "Once the harness is tuned for it, the Heal agent with Mistral finds as many bugs as the Heal agent with Anthropic"
- Tier: A (same model, harness varies) — defect-finding tasks, not code-production tasks; scope note
- Publisher sells a contestant: **yes** (Heal agent is the subject; authors disclose harness tuning)
- Status: **new**; how read: curl raw HTML; confidence **medium** (headline/table fragments quoted; full tables partially garbled in text extraction — verify lane should re-read HTML tables)

### Benzi (Variant Technologies) — 24-bug harness comparison + SWE-bench Verified claim
- URL: https://varianttech.net/benchmark (site: https://benzi.fly.dev/about ; repo: https://github.com/oooscoos/Benzi)
- Publisher / who ran it; date: Variant Technologies (Benzi vendor); benchmark page read 2026-12-23, no date printed in fetched text; repo pushed 2026-11-09
- Harnesses compared: Benzi (Sonnet), Benzi (DeepSeek), Claude Code (Sonnet), DeepSeek Harness (DeepSeek). Same-model comparison? **Yes in pairs** (Benzi-Sonnet vs Claude Code-Sonnet; Benzi-DeepSeek vs DSH-DeepSeek)
- Task set and size: 24 GitHub-issue bugs across 10 languages ("24 GitHub issues, 10 languages"); runs per bug: chart uses "each harness's most recent solved run" per bug (selection rule printed on page). Metric: source lines read per fix, wall clock, cost per fix.
- Headline result, raw source lines: "Benzi harness vs mainstream harnesses, 24 GitHub issues, 10 languages" / Totals row as printed: "all 24 9,125 16,407 20,704 43,598" (Benzi Sonnet / Benzi DeepSeek / Claude Code Sonnet / DeepSeek Harness lines-read totals) / Cost totals: "all 24 $17.96 $2.66 $39.54 $2.70" / Separate claim: "SWE-bench Verified → Benzi harness on SWE-bench Verified. 82.6% of 500 real issues resolved at 1.85¢ a task." (single-harness claim, no comparator row seen for SWE-bench part)
- Tier: A for the 24-bug paired comparison; SWE-bench figure is single-agent (do not count as comparison)
- Publisher sells a contestant: **yes** (Benzi is the vendor's harness)
- Status: **new** (vendor-run community-site test; HN 49226627/49599867 leads); how read: curl raw HTML + gh API readme; confidence **medium** (totals quoted; per-bug selection is solved-runs-only as printed — survivorship caveat in source itself)

### Kennel Bench (baalimago/product-story-testsuite) — evolving-spec CRUD benchmark, tool + leaderboard site
- URL: https://www.kennelbench.pet/ (repo: https://github.com/baalimago/product-story-testsuite ; HN 50868825, 2026-12-12)
- Publisher / who ran it; date: repo owner (baalimago); repo pushed 2026-12-19; site read 2026-12-23
- Harnesses compared: by design any harness via `psts grade <language> <harness>` + model; leaderboard site claims "leaderboard of every run (by model, harness version and language)" per docs/SITE.md as summarised in README. Same-model? **Depends on operator**
- Task set and size: 1 product story, 18 versioned OpenAPI specs (1.0.0 → 5.0.0), hidden tests per version, load gate from 1.1.0; repeats configurable (`-runs N`). Metric: hidden-test pass per version, tokens, wall time, CPU/memory-time.
- Headline result, raw source line (README): "An agent receives spec `1.0.0` and builds an implementation in a given language. It then receives each later spec in turn and adapts its implementation until the hidden test suite passes again." — **no comparative scores read** (leaderboard data not extracted from JS site in this lane; site title calls it a "coding agent cost leaderboard" and "Benchmark v1.0.1-30-g885d41f")
- Tier: E-tool leaning B (enables multi-harness runs; published multi-agent results not verified here) — list, do not count until results read
- Publisher sells a contestant: no evidence
- Status: **new**; how read: curl raw HTML (site shell + story) + gh API readme; confidence **low** for results (none seen), **high** for design

### Alex Dunlop — Amp vs Claude Code (1 FastMCP job) + Pi vs Claude Code + Codex vs Claude Code + Claude Code vs Cursor
- URL: https://www.alexdunlop.com/writing/amp-vs-claude-code-worth-switching-2026 (15 Jun 2026, updated 10 Nov 2026; via built-in browser capture q14) ; https://www.alexdunlop.com/writing/pi-vs-claude-code-which-ai-coding-agent-in-2026 (13 May 2026, updated 30 Nov 2026) ; https://www.alexdunlop.com/writing/codex-vs-claude-code (4 Nov 2026) ; https://www.alexdunlop.com/writing/claude-code-vs-cursor-which-ai-coding-tool-in-2026 (12 Jun 2026, updated 2 Nov 2026)
- Publisher / who ran it; date: Alex Dunlop personal blog (English)
- Harnesses compared: Amp vs Claude Code (+ Cursor lint observation); Pi vs Claude Code; Codex vs Claude Code; Claude Code vs Cursor/Grok Bot. Models differ by tool (vendor pairings; Amp dial picks model per mode). Same-model? **No**
- Task set and size: Amp post: 1 Python FastMCP job run in both ("One run, on one file" as printed; "Start to finish took two days" for Amp). Pi post: author's real scaffolding work; one measured system-prompt count (605 tokens, Pi 1.4.0) + cited Drydock first-request capture (86,184 chars Claude Code 2.1.318 vs 5,977 Pi 1.5.0 — explicitly "I have not reproduced their test"). Codex post: **explicitly not a measured test** — raw line: "I did not run a measured test, so there are no timings or costs per task here." Cursor post: experience/pricing comparison, no task runs.
- Headline result, raw source lines: Amp: "Amp got it built. Then Amp choked on ruff. … I gave the same file to Claude Code. Claude Code could not find or fix the ruff warnings either." / Pi: "Pi's default system prompt is 605 tokens." (measured count as printed)
- Tier: B (1-task Amp test); Pi/Codex/Cursor posts are experience comparisons (**scope unclear / not scored benchmarks** — recorded to prevent recounting; only the Amp 1-job run and Pi prompt measurement are measurements)
- Publisher sells a contestant: no
- Status: **new** (q14 capture lead upgraded; 3 of 4 posts marked not-a-benchmark in-source); how read: curl raw HTML; confidence **high**

### Gabriel Anhaia (dev.to) — two further measurement-method posts (Tier E/D, no new agent runs)
- URLs: https://dev.to/gabrielanhaia/what-an-empty-prompt-costs-measure-the-baseline-tokens-of-4-coding-agent-clis-5f8h (16 Oct 2026) ; https://dev.to/gabrielanhaia/how-long-before-your-agent-says-anything-time-4-coding-agent-clis-with-hyperfine-4o2e (17 Oct 2026) ; plus Terminal-Bench harness survey post https://dev.to/gabrielanhaia/stop-comparing-models-same-claude-58-or-76-on-terminal-bench-depending-on-the-harness-16d1 (29 Oct 2026)
- Nature: (1) how-to measure baseline tokens of Claude Code/Codex/Copilot CLI/OpenCode yourself — author states numbers will be reader's own ("Every number in your table comes from your own machine"); only documented sample quoted (Codex docs sample 24,763 input tokens). (2) hyperfine startup-timing recipe for same 4 CLIs — "I haven't run them myself. The only numbers in this post are documented limits". (3) survey of Terminal-Bench 2.0/2.1 harness gaps (secondary; e.g. "Claude Opus 4.6 scored 58.0% on Terminal-Bench 2.0 with Claude Code … Inside Meta-Harness … 76.4%") — trace to Terminal-Bench/Survey paper, do not count.
- Tier: E/D (methods, no published multi-agent results by author) — list only
- Status: **new** (found via dev.to API paging beyond D4's pages); how read: curl raw HTML; confidence **high**

### Pasquale Minervini (neuralnoise.com) — [WIP] Benchmarking Local LLMs Against Coding Agent Harnesses (harness-bench)
- URL: https://neuralnoise.com/2026/harness-bench-wip/ (found via built-in browser capture q29 Bing result; guessed /harness-bench-wip slug 404'd — correct dated slug via site homepage links)
- Publisher / who ran it; date: Pasquale Minervini personal blog; "28 Apr 2026"
- Harnesses compared: Aider, Claude Code ("claude"), OpenCode, Pi, Qwen CLI ("qwen"). Models: local LLMs via llama.cpp (17 model-quants in full sweep; 10 in Q4 marginal tables). Same-model comparison? **Yes by design** (same model×harness matrix; harness marginals average over models)
- Task set and size: 16 software-engineering tasks (Python/PyTorch/JAX/C/C++/Rust/SQL), hidden test.sh graders, sandboxed by convention; "17 model-quants × 5 harnesses × 16 tasks = 1360 runs" on one M3 Max laptop. Metric: pass rate per cell, avg agent time; grader-peeking audit (grep of agent logs).
- Headline result, raw source lines: "The single perfect cell on the matrix is Qwen3.6-27B (UD-Q4_K_XL) + pi – 16/16 at ~207 s/task." / Harness marginals table as printed: "pi 123/160 76.9% 163 s / qwen 120/160 75.0% 191 s / claude 106/160 66.2% 306 s / opencode 102/160 63.8% 271 s / aider 100/160 62.5% 384 s" / Cheating audit: "Across 14 distinct (model, task) cells, opencode either ran bash <repo>/tasks/<id>/test.sh … or read the contents of the hidden test.sh file" and "Of those 14 peeking cells, 13 passed."
- Tier: A/B matrix (same-model cells exist; harness ranking is marginal over models — record as A-with-B-marginals; key every cell on model+harness)
- Publisher sells a contestant: no (academic personal benchmark; tasks private by design, aggregates public per post)
- Status: **new** (day; WIP self-flagged) — note name collision: unrelated to Harness-Bench board (other lanes); key on neuralnoise.com URL + owner. How read: curl raw HTML; confidence **high**

### HarnessRank (harnessrank.net) — multi-harness leaderboard with no published rows yet
- URL: https://harnessrank.net (via built-in browser capture q29)
- Publisher / who ran it; date: HarnessRank; read 2026-12-23; "Data current as of — · terminal-bench-2.1 · — harnesses" (dates blank as printed)
- Design as printed: "We run several of them on the same benchmark with the same model" / "currently the same benchmark and model" (Terminal-Bench 2.1 named in footer line). Metric planned: pass rate averaged over several runs, uncached tokens/task, reported cost/task.
- Headline result, raw source line: "No published full benchmark rows are available yet."
- Tier: E (tool/board with no published results — list, do not count)
- Publisher sells a contestant: no evidence
- Status: **new**; how read: curl raw HTML; confidence **high** that no rows published at read date

### YouTube — ChatOSS: Claude Code vs Codex vs OpenCode, same GLM 5.3 Flash (Build PowerPoint task)
- URL: https://www.youtube.com/watch?v=Qes3gfNVQI4 (built-in browser capture q28, result 2)
- Publisher / who ran it; date: ChatOSS; uploadDate "2026-09-03T08:27:28-07:00" (watch-page meta)
- Harnesses compared: Claude Code, OpenCode, Codex. Model: GLM 5.3 Flash for all. Same-model? **Yes per description**
- Task set and size: 1 app-build task ("Build PowerPoint") × 1 run each as presented. Metric: not extracted (no transcript read).
- Headline result, raw source line (meta description): "I asked Claude Code, OpenCode, and Codex to build the same app using the same AI model (GLM 5.3 Flash) to see if the harness actually makes a different."
- Tier: A (1 task, video-only evidence)
- Publisher sells a contestant: unclear (ChatOSS Launch Mode mentioned in chapters per capture — vendor is channel's own product? not verified)
- Status: **new**, title/description-only; how read: curl YouTube watch page meta + capture q28; confidence **low**

### YouTube — Chad Sheppard: Claude Code vs ChatGPT Codex ($20 test)
- URL: https://www.youtube.com/watch?v=8VEL6Lb1NjI (built-in browser capture q28, result 19)
- Publisher / who ran it; date: Chad Sheppard; uploadDate "2026-10-15T05:00:40-07:00" (meta)
- Harnesses compared: Claude Code (Opus 5.5) vs Codex. Same-model? **No** (vendor pairings)
- Task set and size: 1 video-project job, same prompt, 5-hour window as presented ("same job, same prompt, same video project" per meta). Metric: usage % consumed (chapter/result line in capture: "25% vs 100%" — capture chapter text, not independently verified numbers)
- Headline result, raw source lines: title "Claude Code vs ChatGPT Codex: I Spent $20 and It Wasn't Close" / meta description: "Claude Code (Opus 5.5) used 25% of my usage. C..." (truncated in meta)
- Tier: B (1 task)
- Publisher sells a contestant: no
- Status: **new**, title/meta-only; how read: curl watch-page meta + capture q28; confidence **low**

### YouTube — Milan Jovanović: Codex vs Tirion, same 5 tasks (.NET 11)
- URL: https://www.youtube.com/watch?v=9jAvNxFcqT8 (built-in browser capture q27, result 1; title on watch page fetched as "I Tested a New Coding Agent Against Codex" — **title conflict with capture listing "Should You Be Using Multiple Coding Agents?" recorded**)
- Publisher / who ran it; date: Milan Jovanović; uploadDate "2026-12-22T03:00:21-08:00" (meta); sponsored (Sonar/Tirion per description)
- Harnesses compared: Codex vs Tirion. Model: GPT-6.3 Astra both per meta description ("Both agents used GPT-6.3 Astra o…" truncated). Same-model? **Yes per description (truncated — verify before citing numbers)**
- Task set and size: 5 tasks in a .NET 11 application × 1 run each as presented. Metric: not extracted.
- Headline result, raw source line (meta description): "I gave Codex and Tirion the same 5 tasks in a .NET 11 application."
- Tier: A (sponsored vendor test — flag)
- Publisher sells a contestant: **yes via sponsorship** (description: "Try Tirion (sponsored by Sonar)")
- Status: **new**, meta-only; how read: curl watch-page meta + capture q27; confidence **low**

### Paper Trail (Balise Research) — context-layer stacks on 150 document tasks (adjacent, fixed-model slice)
- URL: https://baliseresearch.com/paper-trail/ (HN 50830815, 2026-12-09)
- Publisher / who ran it; date: Balise Research (Eric Barroca, also CEO of Vertesia — a contestant); board v2.1.0 as printed; read 2026-12-23
- Harnesses compared: agent/harness layer varies (Vertesia agent, Mastra, Claude Code, Claude.ai, Copilot…) × content/context backends (Vertesia context layer, SharePoint, S3, Pinecone, AWS Context, Bedrock KB…). Fixed-model slice printed: "Context layers · Claude Opus 5.5 fixed" with "Same model, same 150 tasks, 74.4-point spread." Same-model? **Yes for that slice; full board mixes models/efforts** (45 configurations)
- Task set and size: 150 document tasks (25 open · 125 held out), ~10,000 real enterprise documents (9,832 NASA docs); runs per config not printed in fetched text. Metric: score/100 (−100..+100, wrong answers deduct), 3-model jury.
- Headline result, raw source lines: "Vertesia context layer Vertesia agent 96.7 / Vertesia context layer Mastra 93 / Amazon S3 (raw files) Claude Code 77.3" (top rows as printed) / "Run by Eric Barroca, also CEO of Vertesia, a system on this leaderboard." (self-interest printed on page)
- Tier: B (stacks confound harness+backend+model outside the fixed slice) — **adjacent**: tasks are document Q&A/retrieval, not coding; include only as adjacent context-layer comparison, flag for dedup with general-agent lanes
- Publisher sells a contestant: **yes** (Vertesia, disclosed on page)
- Status: **new (adjacent)**; how read: curl raw HTML; confidence **high** for quoted header lines

### YouTube — Morgans Code: Best Harness for Qwen 4 35B (all five tested)
- URL: https://www.youtube.com/watch?v=-E93hc41CPs (found via YouTube search "same model different harness benchmark" in this lane)
- Publisher / who ran it; date: Morgans Code; uploadDate "2026-12-04T19:19:31-08:00" (watch-page meta)
- Harnesses compared: five (names not in meta description as fetched — "I Tested All Five" title only). Model: Qwen 4 35B, same server ("I gave the same Qwen 4 35B, on the same serv…" truncated). Same-model? **Yes per meta description**
- Task set and size: not seen (no transcript read). Metric: unknown from meta.
- Headline result, raw source line (title): "Best Harness for Qwen 4 35B: I Tested All Five"
- Tier: A (title/meta-only evidence)
- Publisher sells a contestant: no evidence
- Status: **new**, title-only; how read: curl YouTube search HTML + watch-page meta; confidence **low**

### YouTube — James Layne: Qwen3.8 27B in three harnesses (DeepSeek Harness vs Pi vs Hermes)
- URL: https://www.youtube.com/watch?v=sSySOPGNdjw
- Publisher / who ran it; date: James Layne; uploadDate "2026-08-28T09:00:12-07:00" (meta)
- Harnesses compared: DeepSeek Harness, Pi Coding Agent, Hermes Agent. Model: Qwen 3.8 27B local for all. Same-model? **Yes per meta description**
- Task set and size: not seen. Metric: unknown from meta.
- Headline result, raw source line (meta description): "Qwen3.8 27B local LLM comparison: DeepSeek Harness vs Pi Coding Agent vs Hermes Agent. I tested the same Qwen 3.8 27B model across all three AI coding harnes…" (truncated in meta)
- Tier: A (meta-only)
- Publisher sells a contestant: no evidence
- Status: **new**, title/meta-only; how read: curl watch-page meta; confidence **low**

### YouTube — Otis's AI Lab (original 4-harness Qwen 3.8 test, predecessor of D4's known "Fair Retest")
- URL: https://www.youtube.com/watch?v=IuZq39_NwU8
- Publisher / who ran it; date: Otis's AI Lab; uploadDate "2026-11-11T18:23:42-08:00" (meta)
- Harnesses compared: 4 coding harnesses (names not in meta). Model: Qwen 3.8. Same-model? **Yes per meta** ("8 harnesses, temperature 0, seed 42, three runs each" refers to the linked retest — first 8 in description likely describes retest; **conflict 4 vs 8 recorded, not resolved**)
- Task set and size: meta states retest parameters only; original run parameters not seen. Metric: unknown.
- Headline result, raw source line (meta description): "UPDATE: I re-ran this test with locked settings. Watch the fair retest: https://youtu.be/V8M9uXxAsP0 … harnesses, temperature 0, seed 42, three runs each."
- Tier: A (meta-only) — **update to known**: D4 lists the retest V8M9uXxAsP0; this earlier video is its predecessor (same author/model family)
- Publisher sells a contestant: no evidence
- Status: **update to known**; how read: curl watch-page meta; confidence **low**

### YouTube search results, second sweep (title-only leads via new queries; no numbers seen)
Queries "same model different harness benchmark" and "pi vs opencode benchmark tested" (YouTube search HTML, videoId+title parsed) returned, beyond D4's list and the three entries above:
- "Microsoft Just Showed Why Harnesses Matter More Than Models" — iVm3lsgxH64
- "300 Tokens vs 10K | Pi Wins Anyway" [DIY Smart Code, 2026-02-23 meta] — KiplOks4NAs (Pi vs Claude Code/OpenCode per meta description)
- "Opencode vs PI on a Local Model: 3 Projects Each" [Testination, 2026-09-20 meta; prompts repo github.com/KhaledAlabssi/Local_LLMs_Tests_and_Prompts] — 03JccN3VOps
- "opencode vs pi agent. simple benchmark with Local LLM." — A_fvWhL-NIQ
- "Pi vs OpenCode: Which Local Coding Agent Actually Ships? (qwen3.8-27B on AMD R9700)" — b3yE8anzPV0
- "Oh My Pi vs opencode: Which Agent Burns Fewer Tokens?" — BSb1-DDEj88
- "Is Pi the Best Coding Agent? Pi vs OpenCode vs Claude Code" — 771PQEDeRmw
- "Pi vs OpenCode vs Hermes: Which Works Best With a Local Model?" — AxTmJmMKiw8
- Status: **new** (discovery leads); how read: curl https://www.youtube.com/results?search_query=…; confidence **low**

## (a) Leads found but could not open, with exact errors (D4b retries + new)

- https://github.com/promptdriven/pdd/blob/main/research/omlx-qwen38-pi-deepseek-harness-2026-08-23/README.md (Advisor lead; D4: HTTP 404) — **retry in this lane**: GitHub API tree of promptdriven/pdd@main (1,154 paths, pushed 2026-12-22) contains **no** `research/` directory and no omlx/qwen38 path; branch `benchmark/2026-zero-cost-comparison` contains a different research/ tree (agentic-config-benchmark, issue-2026, repo-bloat-benchmark) and a PDD-vs-traditional whitepaper (docs/whitepaper_with_benchmarks/whitepaper_w_benchmarks.md, read in part — PDD-vs-patching maintenance/cost argument, **not** a Pi-vs-DeepSeek-Harness run). HN story 49432433 (2026-08-25) still links the dead path. Exact error reconfirmed: contents API `404 {"message":"Not Found",…}`. **Conclusion: linked file does not exist on main at any checked branch; treat HN title claim as unverified.**
- https://github.com/dorukardahan/benchmark-gap (D4: 404) — **retry**: GitHub API `404 https://api.github.com/repos/dorukardahan/benchmark-gap` {"message":"Not Found"}; author's public repo list (36 repos) contains no benchmark-gap (closest: dorukardahan/mammr-benchmark — a memory-retrieval benchmark, unrelated coding-harness claim). HN comment on story 47901387 (author, 2026-04-25) gives partial numbers ("GLM-5.1 reached 98.7% in the main matrix", "about 21K tokens of built-in context" in OpenCode 1.3.17 at 32K) but primary repo remains missing — **unverified, do not count**.
- https://www.morphllm.com/comparisons/aider-vs-claude-code (D4: 429) — **retry twice in this lane (incl. after 60 s wait)**: `429` Vercel Security Checkpoint ("We're verifying your browser … Enable JavaScript to continue"). Same for /comparisons/claude-code-vs-goose. Not bypassed per rules. Capture q08/q17 snippets remain the only Morph evidence (secondary, see D4 entry).
- https://harnessindex.dev club lead from D4 **resolved** — see Harness Index entry above (/data/results.json). No longer a lead.
- Medium — Aditya Inamdar "Same Model. Different Harness. 68% to 88%." (capture q04; D4: Medium URL not retrieved) — **retry**: Medium search curl returned 200 (117 KB shell, no extractable result links in this lane); second search attempt `403` (5,273 bytes, bot wall). Exact URL still unknown; capture numbers remain unverified secondary. Recorded as still-unopened.
- Builder.io head-to-head primary (D4: via Nimbalyst secondary only) — **retry**: Nimbalyst page (https://nimbalyst.com/blog/opencode-vs-claude-code/) read; it attributes numbers to "Builder.io ran a head-to-head test in early 2026" with **no outbound Builder.io link in fetched HTML**; HN Algolia searches for Builder.io/OpenCode returned no hit. Primary still not located — D4 secondary entry stands.
- DecideNavigator controlled CLI test (inside aimec.io synthesis; 108 runs, Codex 47/54 vs Claude Code 33/54) — primary **not opened** in this lane (aimec page does not expose a direct DecideNavigator URL in fetched text). Trace before counting.
- Session-Bench (capture q19 Reddit snippet: "compares what 10 coding harnesses preserve after the work is done") — HN Algolia searches ("Session-Bench", "session bench coding harness") returned no matching story/URL in this lane. Reddit primary behind wall (see INDEX SKIP lines). **Unlocated.**
- boonkgim.com — "Claude Code vs Codex vs Gemini CLI vs Qwen: My Results" (capture q16, 11 Nov 2025) — guessed slug 404; site category page /posts/vibe-coding/ (200) lists no such post in fetched text (may be removed/renamed). Exact URL unlocated; capture snippet only.
- rbaconsulting.com Droid test (capture q13: "Testing Droid by Factory AI vs Claude Code and Copilot CLI", slug breaking-free-from-ai-lock-in…) — guessed URL returned 404 page (235 KB). Exact slug unlocated.
- https://neuralnoise.com/harness-bench-wip (Bing capture q29 slug) — 404 as guessed; correct URL is /2026/harness-bench-wip/ (now read — see entry).
- BenchAudit (https://www.benchaudit.org/, HN 50543033) fetched 200 but is a **benchmark-integrity/model leaderboard** (264 audited benchmarks, contamination scores), not a harness comparison — excluded from entries; noted here so others do not re-open as a harness board. Its "harness gaps" mention is in HN title only.
- YouTube watch pages: JS shells; only og:title/description + uploadDate + author extracted (same limit as D4). Full descriptions/transcripts not read.

## (b) Search queries / APIs used in D4b (do not repeat)

- Advisor-lead retries via GitHub API: repos/promptdriven/pdd (tree recursive, branches), repos/dorukardahan/benchmark-gap (404), users/dorukardahan/repos, orgs/promptdriven/repos; raw whitepaper on branch benchmark/2026-zero-cost-comparison.
- HN Algolia API (search + search_by_date + items): queries "LogRocket benchmarked Claude OpenCode heavy", "Elith coding agent costs harness", "AgentConn harness benchmark", "benchgen harness", "Sineframe MCP", "Kimchi same model different harness", "Harness Index 264", "Builder.io OpenCode Claude Code benchmark", "Session-Bench", "session bench coding harness", "Heal harness Mistral Anthropic benchmark", "SelfBench mupt", "Kennelbench"; items 49432433, 47901387, 50990549. Plus bulk re-scan queries: "harness benchmark", "same model different harness", "coding agent benchmark tested", "harnessindex", "Kimchi harness", "Sineframe MCP", "Bito Opus harness", "Efraingaray harness MiniMax", "agentconn harness benchmark" (96 unique stories, work/D4b/hn_new.json) — misses checked against D4 list.
- dev.to API: /api/articles?username=gabrielanhaia&per_page=100&page=1..6 (600 articles; targets on pages 3–5: same-model harness post p4, LSCBench p5, plus two method posts p5) — D4 had searched only first ~20 + pages 2–3.
- Site-index/link discovery (curl HTML, href extraction): kimchi.dev/blog, sineframe.com + m3.sineframe.com/blog + /leaderboard/, bito.ai/blog, efraingaray.com/blog/, prompt2bot.com/blog/, benchgen.com/blog + sitemap.xml, elith.ai/knowledge/ + sitemap.xml, agentconn.com/blog/, blog.logrocket.com/?s=…, alexdunlop.com homepage, boonkgim.com + /posts/vibe-coding/, medium.com/search (403 on retry) + /feed/tag/coding-agents.
- JSON endpoints: https://harnessindex.dev/data/results.json (2.3 MB; meta/summary/tasks/runs parsed locally with python3).
- gh (read-only, via api.github.com unauthenticated REST in python): mupt-ai/self-bench readme+metadata, oooscoos/Benzi readme+metadata, baalimago/product-story-testsuite readme+metadata, dorukardahan/mammr-benchmark readme (excluded as unrelated).
- YouTube (curl): search queries "same model different harness benchmark", "pi vs opencode benchmark tested" (titles+IDs via videoRenderer pattern — note: naive videoId/title regex returns 0; D4 used a different parse that worked); watch-page meta for Qes3gfNVQI4, 8VEL6Lb1NjI, 9jAvNxFcqT8, KpU6Zmdl9g4, in10q2pTVMo, sSySOPGNdjw, -E93hc41CPs, IuZq39_NwU8, KiplOks4NAs, 03JccN3VOps.
- Built-in browser captures read in this lane: q01–q31 (incl. late arrivals q27 YouTube, q28 YouTube, q29/q30 Bing, q31 Bing) + and-01..06 (FrontierHarness Arena / Andorra — other lanes' scope, skimmed only for D4 overlap: none). INDEX.txt re-checked at end (Reddit/Lobste.rs/X SKIP lines noted).
- Scratch: work/D4b/ (fetch.py, all_captures.txt, harnessindex_results.json, hn_new.json, kimchi_*.html, bito.txt).
