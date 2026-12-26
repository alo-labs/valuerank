# D3b — Vendor additions (continuation of D3)
Lane D3b output: `d3-vendors-b.md` (ADDITIONS ONLY; d3-vendors.md not rewritten). Read 2026-12-23.
Prior reads: d3-vendors.md, ADVISOR.md, prompts/D3.md, prompts/common.md, skill/researcher.md (15-call cap ignored per brief).
Status key: **new** = not in d3-vendors.md; **update to known** = newer round/fact about an item in d3-vendors.md or the known report; **already in d3-vendors.md** = new facts only. Cross-lane duplicates found in d4-community.md / d4-community-b.md / d1-boards-b.md / d7-dimensions.md are marked "also entered in <lane>" — do not double-count; this file carries the vendor-lane facts (publisher-sells, exact table, date conflicts) and the entries those lanes missed.
Captures read: captures/q01–q31 + and-01..and-06 (built-in browser capture), INDEX.txt re-checked at end. Citation form: "built-in browser capture qNN".

## Summary of D3b additions
Advisor leads opened at primary: Surge (Tier F), Octomind, TestDino (full 11-row table now extracted), aictrl (Tier D), AIMultiple (two pages, one run — also in d1-boards-b.md), Render + Endor Fable 5 (already in d3-vendors.md; verified, no new numbers), IBM CUGA (adjacent, also in d4), Databricks "Try Again" (update to known, model-focused), Snowflake (403 again; no capture), BenchGen (re-report only, traced to Harness-Bench + Artificial Analysis).
New primary vendor trials not in d3-vendors.md: **8090 Labs DeepSWE** (also in d4), **Kimchi Terminal-Bench 2.1 + dsh** (also in d4/d4b), **Builder.io OpenCode vs Claude Code** (also in d4 as "Builder.io head-to-head via Nimbalyst" — primary now read), **Snorkel Agentic Coding 1.0/2.0 + SlopCodeBench** (single-harness model boards, scope unclear), **JetBrains Junie Eco Mode** (Tier F ablation), **Cline open-sourcing evals** (Tier F/D traces), **Fireworks × Notte browser-agent execution tax** (adjacent, models in one framework), **OpenRouter real-usage ranking** (Tier C observational), **LangWatch / LogRocket / Nimbalyst** (qualitative vendor posts, no controlled scores), **Agent Versus** (update: Codex-only runs published, Claude Code pending — also in d1b), **AICharts** (aggregator — also in d1b).
D3 company sweep (sitemaps): Sourcegraph/Amp, Warp, Zed, Google, OpenAI, Anthropic, Cursor, GitClear, LinearB, DX, Jellyfish, Epoch, Scale, Turing, Mercor, Stack Overflow, Thoughtworks, Vercel, Replit, Lovable, Fireworks, Groq, OpenRouter, Moonshot/Z.ai/MiniMax/Mistral/xAI/Nebius/Cerebras/Together, Apiiro/Backslash/Snyk/Sonar/Qodo/Endor, imec — see "Company sweep" entry. imec blog located via d4 (aistack.imec-int.com) and verified here.

---

### Surge AI — We Benchmarked Coding Agent Harnesses (sudo L7, Opus 5.5)
- URL (primary): https://surgehq.ai/blog/benchmarking-coding-agent-harnesses — also entered in d4-community.md (HN 50371340); this entry adds the Tier-F scope call and conflict note for the vendor lane.
- Publisher / date: Surge AI; page shows both "December 18, 2026" and "November 3, 2026" — conflict recorded, not resolved (built-in browser capture q01 dates it 3 Nov 2026).
- Harnesses compared: vanilla Claude Code (medium), vanilla Claude Code at xhigh effort, Claude Code + Superpowers plugin, Claude Code + Compound Engineering, Claude Code built-in /goal + /code-review. One CLI, different harness setups/effort — not different CLIs. Model: Opus 5.5 fixed throughout. Same-model comparison? **Yes.**
- Task set and size: "100 real software engineering tasks" from Surge's sudo L7 benchmark (real codebases, underspecified prompts, expert rubrics, 8 dimensions); runs per task not stated in fetched text. Metric: rubric/task score (0–100), cost.
- Headline result, raw lines quoted: "We benchmarked 4 coding-agent harness setups on 100 real software engineering tasks. Simply letting Claude think harder beat all of them. The most elaborate setup had 37 skills, spawned 17 agents, cost 8× as much, and still performed worse than vanilla Claude Code."; "Running vanilla Claude Code at xhigh effort improved its score by 11.3 points, compared with 2–3 points for the most effective harness additions."; "Superpowers improved performance by 2.4 points while increasing cost by just 10%."; "Claude Code's /goal and /code-review combination improved performance by 3.3 points at 1.8× cost."; "Compound Engineering cost 8× as much as vanilla, without a statistically clear improvement in our experiment."
- Tier: **F component ablation inside one harness (scope unclear)** — same Claude Code CLI; setups/effort vary, no second CLI agent. Include per "if unsure, include"; do not count as cross-harness Tier A.
- Publisher sells a contestant: no (Surge sells data/benchmarks; none of the four setups is a Surge product).
- Status: **new** (not in d3-vendors.md; also in d4-community.md); how read: curl raw HTML; confidence **high** for numbers, **medium** for date.

### Octomind — Coding Agent Benchmark on 25 Real Pull Requests (octobench)
- URL (primary): https://octomind.run/blog/coding-agent-benchmark-real-prs — also entered in d4-community.md; vendor facts below.
- Publisher / date: Octomind (Don Karter); "July 31, 2026", "updated October 22, 2026".
- Harnesses compared: octomind + glm-5.2, Claude Code + claude-opus-5, Codex + gpt-5.6-sol, OpenCode + glm-5.2 (each at stock single-agent invocation, no tuning). Same-model comparison? **Partly** (Octomind vs OpenCode share GLM-5.2; other two rows pair vendor models).
- Task set and size: 25 real 2026-merged PRs, 5 languages (python, php, rust, c++, js), mostly post-cutoff; fail-to-pass verified; graded by held-out project tests (+ LLM judge Σ/2500); 1 run per agent per task as presented (25×4). Metric: solved, judge score, cost, wall time.
- Headline result, raw line quoted: "octomind + glm-5.2 24/25 2264 $63.43 3.6h claude code + claude-opus-5 23/25 2262 $81.79 6.7h codex + gpt-5.6-sol 21/25 2127 $14.86 1.0h opencode + glm-5.2 19/25 2093 $129.54 3.3h"; summary: "Octomind with an open model solved 24/25 at half the cost."
- Tier: **B agent+model pairs, confounded** (one same-model slice: Octomind vs OpenCode on GLM-5.2 = Tier A slice).
- Publisher sells a contestant: **yes** (Octomind, the winner).
- Status: **new** (not in d3-vendors.md; also in d4-community.md); how read: curl raw HTML; confidence **high**. Companion ranking post (built-in browser capture q11): https://octomind.run/blog/best-ai-coding-agents-2026 — same 25-task run recapped ("#1: Octomind — 24/25 solved, $63.43, 3.6 hours · #2: Claude Code — 23/25"); not a new trial.

### TestDino — Harness Overhead Benchmark: 11 Coding Agents (full table extracted)
- URL (primary): https://testdino.com/blog/harness-overhead-benchmark — headline already a lead in d3-vendors.md ("Built-in browser capture q01"); full primary now read. Also entered in d7-dimensions.md.
- Publisher / date: TestDino (Ayush Mania); run 8 October 2026, "Updated Nov 21, 2026".
- Harnesses compared (11, each at its own default model): Claude Code 2.1.293 (Claude Opus 5.5), Codex CLI 0.161.0 (GPT-6.1 Sol), Cursor CLI 2026.10.01 (Auto), Copilot CLI 1.0.93 (mai-code-1.1-flash), Kiro CLI 2.28.0 (auto), Cline CLI 2.11.0 (GPT-6 Astra via Cline), Gemini CLI 0.59.0 (Gemini 3.8 Flash), Qwen Code 0.25.0 (Gemini 3.7 Flash via API key), OpenCode 1.18.35 (Gemini 3.6 Flash via API key), Pi 0.73.1 (Gemini 3.7 Flash via API key), Aider 0.86.2 (Gemini 2.5 Flash via API key). Amp dropped (paid credits required). Same-model comparison? **No** — each agent ran its own default model (4 tokenizers); authors argue prefix is a harness property. Treat as overhead ranking, not same-model.
- Task set and size: one clean Playwright repo (1 config, 1 spec, README, 1 commit), no instruction files/MCP/skills; prompt "Reply with the single word OK", headless; 3 runs per agent, median reported. Metric: first-call input tokens (uncached + cache writes + cache reads).
- Headline result, raw lines quoted: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens."; "Ask a coding agent to reply with the single word OK and it will send somewhere between 1,894 and 31,798 tokens to the model to do it." Full ranked table (Rank | Agent | First-call input tokens, median of 3): "1 | Kiro CLI 2.28 | 31,798 | not reported | Own estimate; 31,722 of it is tool schemas"; "2 | Claude Code 2.1.293 | 31,480 | 15,919 to 17,809 | Clean profile; real profile 34,161"; "3 | Copilot CLI 1.0.93 | 17,059"; "4 | Codex CLI 0.161 | 14,768"; "5 | Qwen Code 0.25 | 13,677"; "6 | OpenCode 1.18 | 13,437"; "7 | Cursor CLI 2026.10 | 13,174"; "8 | Gemini CLI 0.59 | 9,290"; "9 | Cline CLI 2.11 | 5,382"; "10 | Aider 0.86 | 2.5k"; "11 | Pi 0.73 | 1,894". "The spread between the lightest and heaviest harness is 16.8 times, and the top 2 are within 1% of each other."; "Pi sends 1,894 tokens, and its prompt stayed identical across all 3 runs with zero cache reads"; "Kiro attributes 99.8% of its 31,798 tokens to tools."
- Tier: **D overhead only** (startup/first-call tokens; no task success measured).
- Publisher sells a contestant: no (TestDino sells Playwright testing; no ranked agent is its product).
- Status: **new** (primary read; d3-vendors.md had capture-only lead); how read: curl raw HTML + table parse; confidence **high**.

### aictrl — Headless coding-agent CLI benchmark (fresh-container overhead, scripted model)
- URL (primary): https://aictrl.dev/blog/headless-coding-agent-cli-benchmark — not in any other lane file found.
- Publisher / date: aictrl.dev (Bulat, co-authored with AI); tested 20 October 2026 (page undated in header; "21 October 2026" byline in text).
- Harnesses compared: aictrl 0.5.4 (own), pi 1.3.0, Codex 0.163.0, OpenCode 2.1.0, Hermes Agent v0.22.2 (pinned source commit), Goose 1.55.0 — each with its native tool loop (toolsets explicitly unequal; pi restricted to 4 default tools, others' defaults include subagent tools). Same-model comparison? **Yes in setup** (one local scripted model, fixed 50 ms delay, for all six) — but the run measures harness overhead with a fake model, not coding ability.
- Task set and size: fresh 2-CPU/2 GiB containers, empty home; 20 measured single-response attempts per harness + 5 attempts at a 50-file-read memory task (48,000-byte/800-line fixture ×50 distinct paths → "Done."); 2 warmups discarded, interleaved order; separate token-capture campaign (5 single-response + 5 memory sessions, one reference tokenizer o200k_base). Metric: startup→first response, per-turn harness time, cgroup peak RSS, image footprint, token bytes.
- Headline result, raw lines quoted: "On overhead per job, pi was the lightest overall. Our own CLI, aictrl , won no metric but came second on four: session time, harness time per turn, memory and image size."; "Goose reached the first response in 392 ms at the median, followed by Codex at 471, pi at 522 and aictrl at 579."; "OpenCode 2.1.0 took 926 ms and Hermes 5.5 s"; "pi had the lowest median cgroup peak at 154 MiB, followed by aictrl at 207."; "aictrl and pi covered all 25, OpenCode 80%, Hermes 72%, Goose 68% and Codex 40%." (context-coverage share); disclosure verbatim: "Disclosure: I build aictrl."
- Tier: **D overhead only** (authors state verbatim: "this experiment does not measure whether an agent completes the task, which our next run will").
- Publisher sells a contestant: **yes** (aictrl; disclosed, and it lost most metrics).
- Status: **new**; how read: curl raw HTML; confidence **high**.

### AIMultiple — A-CODE-CLI Bench + AI Coding Benchmark (10 full-stack tasks, CLI vs editors)
- URLs (primary): https://aimultiple.com/agentic-cli ("Top Agent Harnesses: Claude Code vs Codex", updated Jun 29, 2026) and https://aimultiple.com/ai-coding-benchmark ("AI Coding Benchmark: Claude Code vs Cursor", updated Aug 21, 2026) — **one underlying run, two pages; do not double-count**. Also entered in d1-boards-b.md; vendor-lane note here.
- Publisher / date: AIMultiple (Berk Kalelioğlu / Cem Dilmegani; Sedat Dogan / Şevval Alper). CLI page describes "10 real-world web development scenarios, performing ~600 atomic validation checks per agent and more than ~5,000 total automated test executions"; combined page says "more than 9,600 total automated test executions" (includes editors) — record both.
- Harnesses compared: CLI board (11): opencode, grok-build, claude-code, junie, kiro-cli, gemini-cli, forge, codex, cline, goose, aider. Combined board adds editors: Cursor, Kiro IDE, Antigravity, Roo Code, Replit, Windsurf (17 rows total). Same-model comparison? **Yes within CLI board** — verbatim: "All nine cleanly-running agents use the same Sonnet 4.6, yet backend ranges from Opencode's 77.3% down to Goose's 55.4%." Editors run native Claude Opus 4.6 (verbatim: "CLI tools run a common Claude Sonnet 4.6 to isolate orchestration; the AI code editors run their native Claude Opus 4.6") — cross-category is confounded.
- Task set and size: 10 full-stack web tasks × multiple runs (3 reruns visible in task reports); ~600 atomic checks/agent. Metric: combined score = 0.7 backend + 0.3 frontend/UI; cost/task, tokens, time.
- Headline result, raw lines quoted: "opencode Overall 0.8163 opencode Backend 0.7733 opencode UI 0.9167 grok-build Overall 0.8029 … claude-code Overall 0.789 … junie Overall 0.7471 … kiro-cli Overall 0.7341 … gemini-cli Overall 0.7232 … forge Overall 0.7181 … codex Overall 0.6646 … cline Overall 0.6437 … goose Overall 0.625 … aider Overall 0.4317"; "Opencode wins on all three at once: top combined score (81.6%), the lowest cost of any capable agent ($1.03 per task)"; combined-board costs verbatim: "OpenCode 0.8163 1.03 cost Grok CLI 0.8029 2.03 cost Claude Code 0.789 1.83 cost Cursor 0.751 27.9 cost Junie 0.7471 7.58 cost … Roo Code 0.656 53.1 cost … Replit 0.629 55 cost … Windsurf 0.572 10.2 cost Aider 0.4317 0.465 cost".
- Tier: **A within CLI board (same Sonnet 4.6) / B cross-category** (editors on Opus 4.6).
- Publisher sells a contestant: no (AIMultiple is an analyst/publisher; no ranked agent is its product).
- Status: **update to known-in-D1b** (d1-boards-b.md already entered it from captures q08/q17; primary verified here with full cost table); how read: curl raw HTML; confidence **high**.

### 8090 Labs — Same Model, Different Harness (DeepSWE v1.1, 7 models × 5 harnesses)
- URL (primary): https://www.8090.ai/research/same-model-different-harness — also entered in d4-community.md (via built-in browser capture q04). Correct slug found via https://www.8090.ai/research index (earlier guessed slug "...-coding-agent-results" → HTTP 404).
- Publisher / date: 8090 Labs (Arjun Goray); "Published: Oct 9, 2026".
- Harnesses compared: Codex, Claude Code, OpenCode, Pi, DeepSeek harness. Models (7): GPT-5.6 Sol, GPT-5.6 Terra, GPT-5.6 Luna, Claude Fable 5.1, Grok 4.6, GLM 5.3 Flash, DeepSeek V4 Flash 0731. Same-model comparison? **Yes** — "We kept each model and its reasoning setting fixed and changed only the harness."
- Task set and size: Datacurve DeepSWE v1.1, "113 real coding tasks"; every model × every task × 2 runs × 5 harnesses (≈7,900 runs; "Each pairing has about 226 runs"). Metric: share of graded runs passed, cost per success, repeat-pass reliability.
- Headline result, raw lines quoted: "In the worst case, GLM 5.3 Flash's score varied by 35 points between its best and worst harness: it passed 24% of its runs in Codex and 59% in the DeepSeek harness."; "Claude Fable 5.1 … passed 41% of its runs in Claude Code but 61% in Codex."; "In the DeepSeek harness, GLM passed both runs on 51 of 113 tasks; in Codex, it managed that on only 16."; "GLM's runs were cheapest in Codex, at $0.22 each, but only 24% of them passed, so each success cost $0.93. In Pi, its runs cost a little more at $0.25, but 58% passed, which brought the cost per success down to $0.43."; "GPT-5.6 Sol, on the other hand, stayed steady whichever harness it was in, moving just 6 points."
- Tier: **A same model, different harnesses** (full 7×5 matrix).
- Publisher sells a contestant: no (8090 sells solutions/services; no ranked harness is its product in this run).
- Status: **new in D3 lane** (also in d4-community.md — count once); how read: curl raw HTML; confidence **high**.

### Kimchi — Same Model, Different Results + DeepSeek Harness vs Kimchi (Terminal-Bench)
- URLs (primary): https://kimchi.dev/blog/same-model-different-harness-terminal-bench (Sep 7, 2026) and https://kimchi.dev/blog/deepseek-harness-vs-kimchi-terminal-bench (Oct 7, 2026) — both also entered in d4-community.md / d4-community-b.md (D4 capture-only q04 lead now primary-verified there). Vendor-lane facts here.
- Publisher / date: Kimchi Coding; Sep 7, 2026 (Michal Ján Sallem) and Oct 7, 2026 (Matas Kaminskas).
- Harnesses compared: (1) Kimchi (own) vs Claude Code, OpenCode, Cursor, all on GLM-5.2 via Moonshot API. (2) Kimchi vs DeepSeek Harness (dsh) presets minimal/standard/creator, all on GLM 5.3 Flash at max reasoning. Same-model comparison? **Yes** in both.
- Task set and size: (1) Terminal-Bench 2.1, "Same 89 tasks", "run each task 5 times, score the average pass rate". (2) Terminal-Bench official methodology, five trials per preset (task count not printed).
- Headline result, raw lines quoted: (1) "We ran GLM-5.2 through four AI coding harnesses on Terminal-Bench 2.1. Same model, same 89 tasks, same benchmark. The harness made a 13-point difference."; "Against Claude Code and Opencode, the difference is large: 7.2 and 12.8 points respectively. Against Cursor, it's narrower - 3.6 points."; "The same model can score 72.6% or 59.8% depending on what sits between it and the terminal." with author caveat "Take that 59.8% as directional, not as a controlled comparison." (OpenCode row from different runs). (2) "Kimchi passed 69.4% of tasks at $36.03. The best dsh preset passed 47.1%."; table "Kimchi 69.4% $36.03 $0.52 dsh creator preset 47.1% $27.50 $0.58 dsh minimal preset 46.9% $26.60 $0.57 dsh standard preset 44.0% $25.80 $0.59"; "That's a 22.3-point gap on the same model."
- Tier: **A same model, different harnesses** (OpenCode row in post 1 flagged non-contemporaneous by authors).
- Publisher sells a contestant: **yes** (Kimchi Coding, the winner in both posts).
- Status: **update to known-in-D4** (capture lead upgraded to primary; exact slugs above — D4's guessed slug returned Kimchi's own 404 page "This page has fermented away"); how read: curl raw HTML; confidence **high**.

### Builder.io — OpenCode vs Claude Code (same-model gauntlet, Jan 2026)
- URL (primary): https://www.builder.io/blog/opencode-vs-claude-code (Alice Moore, January 12, 2026) — the original behind Nimbalyst's secondary citation (see Nimbalyst entry). Also referenced in d4-community.md as "Builder.io head-to-head via Nimbalyst"; primary now read here. Note: https://www.builder.io/sitemap.xml returned 0 <loc> entries to curl (JS app); slug found by trial.
- Publisher / date: Builder.io; January 12, 2026.
- Harnesses compared: OpenCode vs Claude Code. Models: same Claude model for the timed tasks (Nimbalyst secondary says Sonnet 4.5; Builder primary text as fetched does not name the exact model in the extracted lines — do not assert version beyond "same model" framing). Same-model comparison? **Yes** per design ("I ran them both through the same gauntlet").
- Task set and size: 4 tasks (cross-file rename, bug fix, refactor, test writing), 1 run per tool per task as presented. Metric: correctness/winner per task, time, test count.
- Headline result, raw lines quoted: "Cross-file rename Code renamed, comments preserved (3m 6s) Everything renamed (3m 13s) Depends Bug fix Correct fix (41s) Correct fix (40s) Tie Refactor Clean refactor (2m 10s) Refactor + fixed unrelated type error (3m 16s) Tie Test writing 73 tests (3m 12s) 94 tests (9m 11s) OpenCode Total time 9m 9s 16m 20s Claude Code"; "It wrote 73 tests, verified that those specific tests passed, and called it a day without running the full suite."
- Tier: **A same-model head-to-head** (tiny N: 4 tasks × 1 run).
- Publisher sells a contestant: no (Builder.io sells a dev platform; neither CLI is its product).
- Status: **new** (primary read; upgrades D4/Nimbalyst secondary); how read: curl raw HTML (--compressed; plain fetch returned gzip/binary garbage — see Leads); confidence **high** for table, **medium** for model identity.

### Nimbalyst — OpenCode vs Claude Code (+ 3-way definitive comparison) [secondary, no own run]
- URLs: https://nimbalyst.com/blog/opencode-vs-claude-code/ (Karl Wirth, April 26, 2026, updated June 9, 2026) and https://nimbalyst.com/blog/claude-code-vs-codex-vs-opencode-definitive-comparison/ (Feb 1, 2026, updated Dec 7, 2026) — Nimbalyst sells an agent-management layer above these CLIs.
- Content: quotes Builder.io's same-model table verbatim ("Builder.io tested both tools using Claude Sonnet 4.5 (two model generations old now, but still the best published same-model head-to-head) on identical tasks: … Total session 9m 9s 16m 20s"); otherwise recaps public SWE-bench Pro / Terminal-Bench 2.0 model snapshots (e.g. "Claude Fable 5.1 81.2%" / "GPT-5.6 Sol 91.9%") — model boards, not Nimbalyst runs.
- Headline result, raw line quoted: "OpenCode was 78% slower overall but more thorough (more tests generated)." (derived from Builder.io 9m9s vs 16m20s).
- Tier: **scope unclear / secondary summary — do not count as a new test**; the underlying trial is Builder.io (entry above).
- Publisher sells a contestant: no (sells harness layer above contestants; note interest).
- Status: **new as a traced secondary**; how read: curl raw HTML; confidence **high** that no own run is reported.

### Snorkel AI — Agentic Coding 1.0 / 2.0 leaderboards (single-harness model boards)
- URLs (primary): https://snorkel.ai/leaderboard/agentic-coding/ (Version 1.0, archived) and https://snorkel.ai/leaderboard/agentic-coding-2/ (Version 2.0) — via https://snorkel.ai/benchmark-sitemap.xml (D3 only noted "benchmarks.snorkel.ai hub — not deep-read").
- Publisher / date: Snorkel AI; no dates printed in fetched text (read 2026-12-23).
- Harnesses compared: **one harness (Harbor evaluator)** — models only listed ("View all models"). v1.0: "The Snorkel Agentic Coding benchmark comprises 100 multi-step coding tasks"; v2.0: "200 frontier tasks".
- Headline result, raw lines quoted: v1.0 "1 Claude Opus 4.6 65.2% 2 Claude Opus 4.5 58% 3 Claude Sonnet 4.5 57.6% … 11 Mistral Large 3 13.8%"; v2.0 "GPT-6 Astra led Agentic Coding 2.0 at 47.6% Pass@1, followed by Muse Wonder at 43.6%, GPT-6.1 Sol at 42.8%"; "Five attempts per task support pass-rate calibration" (v2.0 methodology note).
- Tier: **scope unclear / likely OUT** (models inside one fixed harness; no harness column). Included because brief names Snorkel; verify lane must not count as harness comparison.
- Publisher sells a contestant: no (Snorkel sells data/benchmarks).
- Status: **new, scope unclear: single-scaffold board**; how read: curl raw HTML; confidence **high** for scope call.

### Snorkel — SlopCodeBench (36 problems × checkpoints, model+harness rows)
- URL (primary): https://snorkel.ai/leaderboard/slopcode-bench/
- Publisher / date: Snorkel AI (Open Benchmarks Grants); no date printed (read 2026-12-23).
- Harnesses compared: rows are model+harness+effort combos; harness filter verbatim "All Agents Claude Code Codex Cursor CLI Kimi CLI OpenCode". Models vary per row (Composer 2 … Sonnet 4.6). Same-model comparison? **Partially possible** (e.g. same model appears under different harnesses/efforts) but board is organized as pairs with versions/effort confounded.
- Task set and size: verbatim "36 problems in the v1.0 release 196 total checkpoints 34 model/harness runs evaluated". Metric: Strict/Iso/Core solve %, erosion (code-bloat ratio), verbosity, $/checkpoint.
- Headline result, raw lines quoted: "1 GPT 5.6 Sol Codex XHigh 0.145.0 14.29 32.14 70.92 $3.84"; "3 Opus 5.5 Claude Code Medium 2.1.280 14.29 29.59 73.98 $0.99"; "14 GLM 5.3 OpenCode XHigh 1.18.26 12.24 23.98 66.33 $1.86".
- Tier: **B agent+model pairs, confounded** (harness column exists; effort/version vary). Code-quality-over-checkpoints dimension.
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw HTML; confidence **high** for quoted rows.

### JetBrains — Junie Eco Mode internal benchmarks (architect/builder split)
- URL (primary): https://blog.jetbrains.com/junie/2026/10/junie-eco-mode/ (Helena Klause, Oct 2026; exact day not in fetched text) — found via https://blog.jetbrains.com/junie-sitemap.xml (D3's JetBrains index read found no Junie-vs-others trial; this is a within-Junie ablation, not Junie vs rivals).
- Publisher / date: JetBrains; October 2026.
- Harnesses compared: **one harness (Junie)** with Eco mode on vs off (chosen model plans, cheap GPT-6 Luna builder executes). Models: Opus 5.5, Fable 5.1, Grok 4.7, GPT-5.6 Sol et al. as architect. Same-model comparison? Baseline is same model+effort with Eco off (paired configurations).
- Task set and size: two private-repo internal benchmarks; "benchmark B (29 paired configurations) and benchmark A (21 paired configurations). These are configuration counts, not task counts." Metric: resolve rate, model cost/task.
- Headline result, raw lines quoted: "In two internal benchmarks, this approach reduced average model cost per task by 48% and 57%, while average resolve rates changed by less than one percentage point."; "On benchmark B, average model cost per task fell from $2.61 to $1.11 (57.3%) , while the average resolve rate moved from 49.1% to 48.5%"; "On benchmark A, average model cost per task fell from $2.51 to $1.30 (48.1%) ."; table example "Opus 5.5 (max) 55% $4.91 Opus 5.5 (max) + Eco 56% $1.81".
- Tier: **F component ablation inside one harness (scope unclear)**.
- Publisher sells a contestant: **yes** (Junie; Eco mode is its feature).
- Status: **new**; how read: curl raw HTML; confidence **high**. No Junie-vs-rival vendor trial found on JetBrains Junie sitemap (all hits are Junie-feature/local-model posts).

### Cline — Open-sourcing evals for open-weight agents (Harbor/Terminal-Bench traces)
- URL (primary): https://cline.bot/blog/open-sourcing-evals-for-open-weight-agents (Ara Khan, August 18, 2026) — Cline sitemap hit not reached by D3 (D3 entered only cline-bench initiative, no scores).
- Publisher / date: Cline; August 18, 2026.
- Harnesses compared: **one harness (Cline)** across models/providers; cross-harness claim is comparative token-size only ("our requests ran 20–30% heavier than the publicly advertised averages of the most efficient harnesses" — no table of rivals in fetched text). Same-model comparison? No (model/provider varies; one provider-route example: GLM-5.2 same build CoreWeave 66/89 74.2% vs OpenRouter 55/89 61.8%).
- Task set and size: Terminal-Bench 89 tasks via Harbor; rerun-spread tables per model (e.g. minimax-m3 5 reruns 43.8%–56.2%). Metric: pass rate, tokens, net price, tool calls.
- Headline result, raw lines quoted: "Our new SDK lets us measure the average token size of Cline requests, and the conclusion was damning: our requests ran 20–30% heavier than the publicly advertised averages of the most efficient harnesses."; "I can easily score 91% on Terminal Bench if I use Fable's max mode, but it will cost 10 times as much as Kimi K3."; truncation-clamp table "minimax-m2.7 32.6% → 41.6% → 46.1% +13.5 points … glm-5.1 48.3% → 52.8% → 57.3% +9.0 points" (before→fix→final, within Cline).
- Tier: **F component ablation inside one harness / D overhead traces (scope unclear)** — publishes traces/CSVs, no rival-harness results table.
- Publisher sells a contestant: **yes** (Cline).
- Status: **new**; how read: curl raw HTML; confidence **high** for quoted lines, **low** for cross-harness relevance.

### Fireworks × Notte — Agent Execution Tax (720-run browser-agent benchmark) [adjacent]
- URL (primary): https://fireworks.ai/blog/agent-execution-tax-browser-agent-benchmark (May 20, 2026) — found via Fireworks sitemap in D3 sweep.
- Publisher / date: Fireworks AI × Notte; May 20, 2026.
- Harnesses compared: **one framework (Notte browser agent)**; four LLMs inside it: Gemini 2.5 Flash (via OpenRouter), Kimi K2.5, GLM-5, MiniMax M2.5 (three served by Fireworks). Same-harness, different models — adjacent general-agent benchmark, not coding agents. Same-model comparison? No.
- Task set and size: WebVoyager 60 tasks / 15 websites in config table, but results text says "90 tasks per model" ("Measured on instrumented runs (90 tasks per model)", "Each model ran every task 3 times (180 runs per model, 720 total)") — **conflict recorded, do not reconcile**. Metric: task accuracy, execution tax (wasted/productive calls), latency, cost/success.
- Headline result, raw lines quoted: "We ran 720 browser automation tasks across four LLMs to find out why."; table "Kimi K2.5 852 852 0.0% GLM-5 869 884 0.6% MiniMax M2.5 815 828 1.6% Gemini 2.5 Flash 721 886 22.9%" (productive/total calls, tax); "GLM-5 57.1% accuracy" / "MiniMax M2.5 $0.062 per successful task (2.3x cheaper than Gemini)".
- Tier: **scope unclear: adjacent (browser agents, models in one harness)** — listed per brief's general-agent adjacency rule; do not count as coding-harness Tier A/B.
- Publisher sells a contestant: **yes** (Fireworks inference serves three of four models; Gemini via OpenRouter is the baseline loser).
- Status: **new, adjacent**; how read: curl raw HTML; confidence **high** for table, **medium** for task N (conflict above).

### OpenRouter — AI Coding Agents Ranked by Real Usage and Cost (observational)
- URL (primary): https://openrouter.ai/blog/insights/ai-coding-agents (OpenRouter, 12/4/2026 byline; data as-of 2026-11-02/03) — found via built-in browser capture q12 + OpenRouter sitemap.
- Publisher / date: OpenRouter; December 4, 2026.
- Harnesses compared: usage ranking of CLI agents on OpenRouter (Claude Code, Kilo Code, pi, Codex, Cline, omp, OpenHands + general Hermes/OpenClaw/Strix); session-cost comparison for 4 agents with published cells (Claude Code, Codex, Hermes Agent, Kilo Code) across shared models. Same-model comparison? **Yes for cost cells** (same model, different agent); usage ranking is observational adoption, not a controlled task.
- Task set and size: no tasks — 30-day traffic Oct 4–Nov 2, 2026 (200T CLI-agent tokens; session-cost cells require ≥200 sessions/≥50 users). Metric: 30-day tokens/requests, median cost of a 10–49-turn session per model.
- Headline result, raw lines quoted: "Claude Code is the most used dedicated coding agent on OpenRouter, with 44.69 trillion tokens (22.3% of all CLI-agent tokens), up 74% on the previous 30 days."; "In a 10 to 49 turn Claude Code session, switching from Claude Opus 5.5 to GPT-6 Luna cuts the median cost from $1.331 to $0.024, about 55 times less."; "Across the 38 models Hermes Agent shares with Claude Code, its median session cost is 0.90 times Claude Code's. Codex comes in at 1.08 times across 11 shared models, and Kilo Code at 1.26 times across 19."; table row "GPT-6 Luna $0.10 / $0.50 $0.024 $0.026 $0.023 $0.034" (Claude Code/Codex/Hermes/Kilo).
- Tier: **C observational / D overhead-cost** (real-traffic telemetry; authors state quality is not measured).
- Publisher sells a contestant: no (OpenRouter is the router all contestants run through; it sells inference access).
- Status: **new**; how read: curl raw HTML; confidence **high**.

### LangWatch — Codex vs Claude Code as background agents (qualitative fleet post)
- URL (primary): https://langwatch.ai/blog/codex-vs-claude-code (8 Jul 2026 per built-in browser capture q26) — vendor capture lead opened at primary.
- Publisher / date: LangWatch (Rogerio Chaves); July 8, 2026 (capture date; page header date not in fetched text).
- Harnesses compared: Claude Code (builder/background agents that open PRs) vs Codex (reviewer agent) vs CodeRabbit (kept "fast" reviewer) in LangWatch's own fleet. Models not controlled/named per task. Same-model comparison? **No.**
- Task set and size: production use, no task set/runs stated. Metric: qualitative (rewrite frequency, review misses, cost per merged PR via OpenTelemetry) — no numbers table in fetched text.
- Headline result, raw lines quoted: "Claude Code is the better builder and runs most of our background agents, the ones that open PRs. Codex is the better reviewer"; "We compare on cost per merged PR."; "We also quit reading Codex vs Claude Code benchmarks to decide this."
- Tier: **C observational (qualitative)** — include as vendor field report; no score to verify.
- Publisher sells a contestant: no (LangWatch sells evals/observability; tracks both agents).
- Status: **new**; how read: curl raw HTML; confidence **high** that no controlled trial is reported.

### LogRocket — Mid-tier models and harnesses (OpenCode planner-builder-reviewer demo)
- URL (primary): https://blog.logrocket.com/mid-tier-models-agent-harnesses/ (Andrew Evans, Dec 18, 2026) — LogRocket blog-index hit; capture q07's guessed LogRocket slug (Claude vs OpenCode heavy refactor) was 404 in D4, this different post opened instead. Not D4's heavy-refactor test.
- Publisher / date: LogRocket Blog; December 18, 2026.
- Harnesses compared: **one harness (OpenCode)** with frontier-only vs hybrid frontier-planner + mid-tier builder/reviewer routing. Same-model comparison? No (routing/mix varies by design).
- Task set and size: single demo project; successful hybrid vs successful frontier run compared (plus one failed hybrid run disclosed). Runs/attempts: exploratory, authors state "these results are not a controlled comparison."
- Headline result, raw lines quoted: "In the recorded test, the successful hybrid run cost about 28.8 percent less than the successful frontier run, but it used 19.3 percent more input tokens and took more than twice as long."; "Its planner accounted for more than 95 percent of the cost ($0.382443); the builder cost $0.016302 and the reviewer $0.002142."
- Tier: **F component/routing ablation inside one harness (scope unclear)**.
- Publisher sells a contestant: no (LogRocket sells monitoring; harness is OpenCode).
- Status: **new**; how read: curl raw HTML; confidence **high**. The capture-q07 LogRocket heavy-refactor head-to-head itself remains unlocated (see Leads).

### Agent Versus (codingagentcomparison.com) — UPDATE: Codex-only runs published, Claude Code pending
- URLs (primary): https://codingagentcomparison.com/codex-vs-claude-code/ , https://codingagentcomparison.com/tests/ , https://codingagentcomparison.com/methodology/ (all updated December 5, 2026) — already entered in d1-boards-b.md from built-in browser capture q26 (method/size only, scores not retrieved there). This entry adds the published run results.
- Publisher / date: Agent Versus (Tom Granot, Syntax GTM); checked 2026-12-05 on Claude Code 2.1.328 and Codex CLI 0.173.0.
- Harnesses compared: Codex CLI vs Claude Code. Models: each tool's default on subscription login (Codex runs recorded gpt-6.2-sol; Claude Code plan default) — **not same-model**. Same-model comparison? **No.**
- Task set and size: 5 small tasks (fix failing tests/Python, add CLI feature/Node, refactor duplicated code/Node, write test suite/Python, debug from bug report/Node) × 2 runs per agent, fresh repo, hidden graders, no user config. **Only Codex's 10 runs are published so far.**
- Headline result, raw lines quoted: "Claude Code runs are not in yet Claude Code's ten runs have not been made, so there is no head-to-head result and no test verdict."; "10/10 Codex CLI runs passed 42s Codex CLI median per run 1,574,466 Tokens across 10 runs $0.704 At API rates, computed"; per-run example "Fix a failing test suite Codex CLI #1 pass 28.1 s 132,897 $0.053".
- Tier: **B/E — tool with one-sided published runs** (head-to-head designed, results incomplete; do not count as a comparison result yet). Capability-grid (15 documented features) is Tier D documentation comparison.
- Publisher sells a contestant: no (verbatim: "Independent. No vendor pays for listing, placement or wording, and there are no affiliate links.").
- Status: **update to known-in-D1b**; how read: curl raw HTML; confidence **high**.

### AICharts agents explorer — aggregator (already in d1-boards-b.md; vendor note)
- URL (primary): https://aicharts.io/agents ("Best AI coding agent: Codex vs Claude Code vs Antigravity CLI", last check Dec 20, 2026) — entered in d1-boards-b.md from built-in browser capture q26. Verified here at primary; no new trial.
- Content: re-plots Terminal-Bench 4.1 lab rows (Codex/Claude Code/Antigravity CLI, one run per model) + Epoch MirrorCode rows. Raw lines: "The leading runs scored 68.2% for Codex with GPT-6.3 Astra ($5.01 per attempt) and 65.8% for Claude Code with Claude Opus 5.5 ($14.30 per attempt). Antigravity CLI peaks at 64.5%, with Gemini 4 Carbon for $4.12."
- Tier: **B aggregator** (trace to Terminal-Bench primary; do not double-count).
- Status: **already in d1-boards-b.md**; how read: curl raw HTML; confidence **high**.

### IBM Research (Hugging Face blog) — CUGA vs Hermes vs Deep Agents [adjacent, general agents]
- URL (primary): https://huggingface.co/blog/ibm-research/cuga-harness (Community Article, Published November 3, 2026) — also entered in d4-community.md.
- Harnesses compared: CUGA (IBM, own), Hermes (Harbor default), Deep Agents (LangChain), all on GLM-5.3-flash, AppWorld 90 tasks in 30 scenarios × 1 attempt, Harbor framework. Same-model comparison? **Yes.**
- Headline result, raw lines quoted: "We gave three of them the same open-weight model and 90 AppWorld tasks, and changing the harness moved task completion from 30% to 81%."; "CUGA 81.1 (73/90) 66.7 (20/30) / Hermes 46.7 (42/90) 26.7 (8/30) / Deep Agents 30.0 (27/90) 6.7 (2/30)" (TGC/SGC).
- Tier: **A by design but adjacent scope** (AppWorld multi-app API tasks, not coding tasks; setups admittedly not identical). Mark adjacent per brief; count separately from coding Tier A.
- Publisher sells a contestant: **yes** (IBM CUGA).
- Status: **new in D3 lane** (already in d4-community.md — count once); how read: curl raw HTML; confidence **high**.

### Render — Testing AI coding agents (2025) [already in d3-vendors.md, verified]
- URL (primary): https://render.com/blog/ai-coding-agents-benchmark (August 12, 2025) — entry in d3-vendors.md re-verified at primary in this lane; no new numbers beyond D3's. Advisory lead therefore closed as already-covered. Raw lines re-confirmed: "Cursor (9/10) Number of follow-up error prompts: 3"; "Claude Code (7/10) … 4"; "OpenAI Codex (5/10) … 4"; "Gemini CLI (3/10) … 7".
- Status: **already in d3-vendors.md**; how read: curl raw HTML; confidence **high**.

### Endor Labs — Claude Fable 5 take-two [already in d3-vendors.md, verified]
- URL (primary): https://www.endorlabs.com/learn/claude-fable-5-take-two-same-model-different-harness-and-a-very-different-result (Updated June 17, 2026) — entry in d3-vendors.md re-verified. No new numbers: "Cursor + Fable 5 72.6% 29% 30 Claude Code + Fable 5 59.8% 19.0% 38" (FuncPass/SecPass/confirmed cheating). Also entered in d4-community.md. Advisory lead closed as already-covered.
- Status: **already in d3-vendors.md** (also in d4); how read: curl raw HTML; confidence **high**.

### Databricks — One attempt isn't enough: Try Again evaluation [update to known, mostly model-focused]
- URL (primary): https://www.databricks.com/blog/one-attempt-isnt-enough-letting-coding-agents-try-again-changes-leaderboard (Research, December 3, 2026) — Databricks items in d3-vendors.md are marked known (omp §§2/6: 2026-07-08 multi-million-line study); this is a **different, newer post**.
- Publisher / date: Databricks AI Research Team; December 3, 2026.
- Harnesses compared: **six agents/configurations** (page text as fetched centers on models: GPT-6 Astra, Sonnet 5.5/5, GPT-6 Sol et al.; harness identity per row not cleanly extracted — treat as model×attempt study, harness column unclear). Evaluation method varies (one-shot vs "try again" up to 5 attempts), harness fixed per row. Same-model comparison? No (models differ; attempts vary).
- Task set and size: SWE-bench-Live curated subset ("97 tasks whose ground-truth patches passed in three independent runs") + Databricks Bench V2 ("100 tasks … from internal coding agent usage"). Metric: success by attempt number.
- Headline result, raw lines quoted: "For example, GPT-6 Astra starts with a 9-11 point lead over both Sonnet 5.5 and GPT-6 Sol, but all three models converge to 95%-97% success by the fifth attempt."; "On SWE-bench-Live, Sonnet 5 initially outperforms GPT-6 Sol by nearly 10 percentage points. However, GPT-6 Sol improves over multiple attempts and ultimately overtakes Sonnet by 5 percentage points"; "the six agents still solve 8-23% more tasks by their fifth attempt" (Bench V2).
- Tier: **scope unclear / B-leaning-out** (attempt-policy effect across models; harness not isolated). Advisory correctly flagged "mostly model-focused".
- Publisher sells a contestant: no (Databricks sells Genie/Smart Routing, not a ranked coding CLI here).
- Status: **update to known** (new Databricks round/method); how read: curl raw HTML; confidence **medium** (headline lines high; per-row harness mapping not extracted).

### BenchGen blog — harness posts re-report others' data [trace, do not count]
- URLs (primary, re-reports): https://benchgen.com/blog/harness-benchmark-leaderboard-2026 (Dec 11, 2026), https://benchgen.com/blog/coding-agent-harness-benchmark-2026 (Dec 10, 2026), https://benchgen.com/blog/ai-agent-harness-benchmarking-guide-2026 (Aug 3, 2026, updated in-page through Dec 2026) — blog index https://benchgen.com/blog read 2026-12-23.
- What they are: BenchGen explicitly re-reads other boards ("Every number below comes from the Harness-Bench public leaderboard , read on 8 Dec 2026" / "Every number below comes from the Artificial Analysis Coding Agent Index harness comparison, read on 7 Dec 2026"). No BenchGen-run trial found in these posts.
- Traced originals (for merge lane): Harness-Bench (300 tasks = 274 general + 26 multimodal, 7 harnesses × 10 models, 20,454 runs; overall "OpenCode 66.3 … Codex 65.3 … Nanobot 59.7") and Artificial Analysis Coding Agent Index v2.1 harness comparison (GLM-5.3-Flash 38.9 Claude Code vs 27.8 Codex; GPT-6 Luna Codex #1 25.9). Older guide figures (106 tasks × 6 harnesses × 8 models = 5,088 trajectories, 23.8-point gap) are the September Harness-Bench board, superseded in-page by the Dec board — record as version history, not separate benchmarks.
- Tier: **secondary re-report (do not count)**. Publisher sells a contestant: no (BenchGen sells eval platform; posts end with "how to run a benchmark on BenchGen").
- Status: **new as traced secondary** (d3-vendors.md mentioned benchgen only as capture lead); how read: curl raw HTML; confidence **high** for provenance lines.

### Elith — HarnessTax explainer (Japanese) [secondary, traces to known HarnessTax]
- URL (primary): https://www.elith.ai/knowledge/ai-agent-cost-optimization-coding-harness-harnesstax (公開日 2026/12/09) — found via built-in browser capture q12 + Elith knowledge index (guessed English slug → HTTP 404; correct slug above). D4 recorded it capture-only (garbled snippet, numbers unusable); primary now read here.
- Content: Japanese summary of the HarnessTax preprint (arXiv, 2026-12-03): 8 models × 3 harnesses (Claude Code, Codex CLI, Pi-minus-tools) × 4 benchmarks, 7,092 graded runs. Raw lines quoted (Japanese, translated sense): "8つのモデル…3つのハーネス…Claude Code、Codex CLI、そして4種類のツールだけを与える小さな構成のPi"; "実行は全体で採点済みの7,092回"; median cost ratio 1.33× max 5.1× among 36 similar-success comparisons; subagent variant GPT-5.6 Sol TB2.0 cost $0.93→$2.84 (3.0×), success 63.3%→60.0%.
- Tier: **secondary summary of known HarnessTax/Arena study — do not count separately** (trace to arXiv/Arena primary in D1/D2 lanes).
- Publisher sells a contestant: no.
- Status: **update to known-in-D4 capture lead**; how read: curl raw HTML; confidence **high** for what the post prints.

### imec aistack — Coding agent harness vs model: token cost [update: D3 "not located" now located]
- URL (primary): https://aistack.imec-int.com/blog/harness-cost (September 2026) — d3-vendors.md marked the imec harness-cost blog "still not located" after searching imec-int.com sitemap/search (JS shell). Located by sibling lane d4-community.md (HN 49639415) and **verified at primary here**. Do not search imec-int.com again for this item.
- Publisher / date: imec aistack team; September 2026.
- Harnesses compared: Claude Code, Codex, Pi at default settings, identical inference-engine config. Models (2, self-hosted FP8): Qwen3.8-27B on 1×H200, GLM-5.3-Flash on 4×H200. Same-model comparison? **Yes.**
- Task set and size: "64 coding tasks we curated from SWE-Bench Pro" × 3 harnesses × 2 models (6 sweeps). Metric: resolved tasks, tokens, KV-cache share, GPU cost/sweep.
- Headline result, raw lines quoted: "All three harnesses land at a 44–53% resolve rate for the coding tasks we threw at them across both models."; "Your harness and model combination determines whether the cost of a single resolved task doubles from $0.35 to $0.7."; sweep cost "$9 $22.8 Codex $10.26 $45 Claude Code $10.16 $45 Pi GPU cost per 64-task sweep" (Qwen/GLM).
- Tier: **A same-model, different harnesses** (cost/token dimension; resolve rates near-tied).
- Publisher sells a contestant: no.
- Status: **update to known** (closes d3-vendors.md unlocated lead; also in d4-community.md); how read: curl raw HTML; confidence **high**.

### Company sweep — D3 list items reached in D3b via sitemap/index (no new in-scope trial found)
- Method: fetched sitemap.xml (following sitemap indexes where needed) and blog indexes; grepped URLs for benchmark|harness|vs|compar|claude-code|codex|cursor|copilot|gemini|opencode|aider|agent. Followed promising links only. Full counts in work/D3b notes; summary here so merge lane does not re-fetch blindly.
- Sourcegraph / Amp (ampcode.com/sitemap.xml, 343 locs; sourcegraph.com/sitemap-main.xml, 418 locs): hits are Amp feature/news posts (agents, orbs, codex support) and one independence post; **no Amp-vs-rivals benchmark trial found**. Amp appears only as contestant in others' trials (AIMultiple, TestDino-dropped, aictrl-adjacent lists).
- Warp (warp.dev/sitemap.xml, 516 locs): /factories/benchmarks + /warpbench already entered in d3-vendors.md; remaining hits are /agents/<name> product pages and terminal-compare pages (Alacritty/Ghostty/iTerm2…), no new agent-vs-agent trial.
- Zed (zed.dev/sitemap.xml, 1,412 locs): hits are ACP agent-directory pages (one per external agent) + agentic-engineering pages; no Zed-run comparative benchmark found.
- Google (developers.googleblog.com/sitemap.xml, 2,894 locs): Harbor evaluation post already in d3-vendors.md; no new multi-harness trial in hits (hits dominated by unrelated "compar/harness-your-data" posts).
- OpenAI (openai.com/sitemap.xml, 45 locs, 0 hits) / Anthropic (648 locs): no vendor-vs-vendor harness trial in sitemap hits (Anthropic hits are Claude Code feature/security posts). Model-release single-harness tables remain out of scope and were not deep-read (same caveat as D3).
- Cursor (cursor.com/sitemap.xml): CursorBench already in d3-vendors.md; no separate harness track found.
- GitClear (514 locs, 2 hits: PR-review-methods comparison, KPI-data-sources comparison) / LinearB (1,133 locs: engineering-benchmarks reports, tool compare pages) / DX (925 locs: getdx.com/research/measuring-ai-code-assistants-and-agents/ is a gated whitepaper landing with no extractable numbers; /platform/benchmarking/ is product) / Jellyfish (17 locs, 0 hits): **no controlled harness trial extracted** — productivity-telemetry dimension only, same triage as Faros in d3-vendors.md.
- Epoch AI (epoch.ai/sitemap-capabilities-and-benchmarking-0.xml): benchmark catalog pages (aider-polyglot, apex-agents, agents-last-exam…) are model-capability listings; Edition/capability pages do not add a harness-vs-harness vendor trial beyond known boards (D1 owns Epoch mirrors). No new entry.
- Snorkel: see Snorkel entries above (deep-read; D3's "not deep-read" lead closed).
- Scale (scale.com/sitemap.xml, 14 locs, 0 hits) / Turing (0 locs to curl) / Mercor (329 locs): Mercor APEX-Agents leaderboard is long-horizon professional-services tasks with JSON-LD dataset metadata ("Tests whether AI agents can complete multi-hour professional tasks…"), not coding-harness comparison — adjacent only, no numbers extracted; Scale/Turing sitemaps gave no coding-harness trial. Not entered.
- Stack Overflow blog (3,989 locs): agent-economics/evals posts are essays (e.g. 2026/11/13 "your coding agent shouldn't grade its own homework"); no controlled multi-agent trial with a results table found in hits.
- Thoughtworks (6,640 locs): hits are decoder/how-to pages (harness-engineering explainer, agent-skills); no trial found.
- Vercel (sitemap HTTP 500, see Leads) / Replit (4 locs) / Lovable (12 locs): no trial in sitemaps; Vercel's agent-evals surface is Next.js evals already entered in d1-boards-b.md (nextjs.org/evals) — count there, not here.
- Fireworks/Groq/Cerebras/Together/OpenRouter: Fireworks execution-tax entered above (adjacent); Groq hits are inference-speed posts; Cerebras harness essay already in d3-vendors.md; Together coding-agent page already in d3-vendors.md. No new coding-harness trial.
- Moonshot (16 locs) / Z.ai (29) / MiniMax (24) / Mistral (1 to curl) / xAI (93, via spacexsi.com) / Nebius (2): sitemaps are thin/JS; no multi-harness vendor trial located via sitemap. Model-vendor posts remain contestant sources in others' trials (Kimchi, AIMultiple, etc.), not publishers of comparisons — except Kimchi (entered).
- Apiiro (4 locs) / Backslash (10) / Snyk / Sonar / Qodo / Endor: D3 deep-reads stand; D3b sitemap greps found only product/comparison pages (Snyk-vs-X, Sonar integrations incl. /integrations/harness/) and Endor learn posts already covered by the Agent Security League entry. No new trial.
- Kilo (kilo.ai/sitemap/comparison.xml): ~25 /kilo-code/vs/* marketing comparison pages (vs/claude-code, vs/codex, vs/cursor…). Opened https://kilo.ai/kilo-code/vs/claude-code ("Updated October 19, 2026"): feature/pricing comparison ("Choose Kilo for a broad model catalog… Choose Claude Code for Anthropic-native agent workflows") with no benchmark trial numbers in fetched text. **Lead only, not an entry** (same triage as D3).
- Status: **new sweep, no additional countable entries** beyond those above; how read: curl sitemap.xml/index + selective curl raw HTML; confidence **medium** (JS-rendered vendors — Anthropic/OpenAI model posts, Z.ai/Mistral thin sitemaps — cannot be claimed exhaustively cleared).

### Built-in browser captures q29–q31 + and-02..and-06 — vendor triage (no new D3 primary)
- captures/q29.txt (Bing "coding agent harness benchmark"): mostly known boards (Artificial Analysis, Harness Leaderboard, FrontierHarness, BenchGen — all covered) + leads: harnessrank.net (not opened — aggregator name only in snippet), neuralnoise.com [WIP] local-LLM harness bench (snippet only), LangChain Deep Agents harness-engineering post (snippet only; Tier F candidate for D2/D7 — not opened in D3b), opentrain.ai harness-design paper (snippet only, D2 lane), AIMultiple /agent-harness (covered above under AIMultiple pages). Citations: built-in browser capture q29.
- captures/q30.txt (Bing Claude/Codex/Gemini CLI): editorial roundups only (CodeMySpec, Educative, DeployHQ, TeamoRouter, Parallel Code, DataCamp, IntuitionLabs, Nimbalyst-covered, Towards AI) — no primary trial opened; Nimbalyst counted above as secondary. Citation: built-in browser capture q30.
- captures/q31.txt (Bing security benchmark): Pillar Security buyer comparison (13 tools), RamLit/Uvik/etc. editorials — no controlled agent-security trial opened in D3b (Endor/Snyk in D3 remain the vendor primaries; Pillar is a lead for D7). Citation: built-in browser capture q31.
- captures/and-02..and-06 (Andorra Code provenance): FrontierHarness Arena contestant trace (arena PRs #29/#30/#32/#34/#37) — board facts already in d1-boards-b.md (FrontierHarness Arena entry from and-01); no separate vendor benchmark. GitHub code search sign-in wall noted in capture — not pursued. Citation: built-in browser capture and-01/and-02.

---

## (a) Leads found but could not open, with exact errors (D3b retries + new)
Advisor / D3 retries (wait-and-retry once done where noted):
- Snowflake: https://snowflake.com/en/blog/engineering/Benchmarking-coding-agents/ → `HTTP Error 403: Forbidden` (curl + python urllib, generic UA; retried twice). No Snowflake item in captures/q01–q31 (grep: absent) — still needs a browser capture. Exact error stands.
- Uplevel (D3 lead): https://www.uplevel.com/blog → `HTTP Error 403: Forbidden`; https://www.uplevel.com/sitemap.xml → `HTTP Error 403: Forbidden` (retry in D3b). Still blocked.
- Render sitemap: https://render.com/sitemap.xml → `HTTP 404` (retry). Augment RSS: https://www.augmentcode.com/rss.xml → `HTTP 404` (retry). Factory blog: https://factory.ai/blog → `HTTP 308` redirect (to factory.com/news, already used in D3). Kilo blogs: https://kilo.ai/blog → `HTTP 404`; https://kilocode.ai/blog → `HTTP 308` (retry). imec-int articles/blog: https://www.imec-int.com/en/articles → `HTTP 404`; https://www.imec-int.com/en/blog → `HTTP 404` (retry; correct host is aistack.imec-int.com — see imec entry). Sonar guessed leaderboard: https://www.sonarsource.com/llm-leaderboard/ → `HTTP 404` (retry). Tencent: https://www.tencent.com/en-us/articles.html → `HTTP 301` (retry; no trial chased). Z.ai blog: https://z.ai/blog → `HTTP 404` (retry). Handshake: https://handshake.ai/blog → `HTTP 308` (retry).
- Vercel sitemap: https://vercel.com/sitemap.xml → `HTTP Error 500: Internal Server Error` (curl/urllib).
New D3b failures (guessed slugs / exact URLs unknown — captures truncate):
- https://www.8090.ai/research/same-model-different-harness-coding-agent-results → `HTTP Error 404: Not Found` (correct slug ".../same-model-different-harness" found via index).
- https://kimchi.dev/blog/same-model-different-harness-results → Kimchi 404 page ("This page has fermented away"); correct slug found via blog index.
- https://www.elith.ai/knowledge/ai-agent-cost-optimization → `HTTP Error 404: Not Found` (correct slug adds "-coding-harness-harnesstax", found via knowledge index).
- https://nimbalyst.com/blog/claude-code-vs-opencode/ → `HTTP Error 404: Not Found` (correct: "/blog/opencode-vs-claude-code/").
- https://blog.logrocket.com/benchmarked-claude-open-code-heavy/ → `HTTP Error 404: Not Found` (capture-q07 heavy-refactor post still unlocated; different LogRocket post entered above).
- https://aws.amazon.com/blogs/tokenomics-for-coding-agents-benchmark-cost-and-quality/ and https://aws.amazon.com/blogs/machine-learning/tokenomics-for-coding-agents-benchmark-cost-and-quality/ → both `HTTP 404` (capture q12 AWS Tokenomics post; snippet numbers "$8 vs $24 per task" remain capture-only — built-in browser capture q12; exact URL unknown, AWS blog index search not productive via curl). Do not cite numbers until primary opened.
- https://www.yeswehack.com/llm-series-summary → `HTTP Error 404: Not Found` (capture q03 bug-bounty lab; routed to D6 in d6-nonenglish.md as Polish/French lead).
- https://aimec.io/learn/ai-coding-agent-benchmarks-cursor-vs-claude-code-vs-codex → `HTTP Error 404: Not Found` (capture q09; D4 holds it capture-only — exact slug unknown).
- https://bito.ai/blog/claude-code-vs-cursor-vs-codex-evaluation/ → `HTTP Error 404: Not Found` (correct slug in d1-boards-b.md Bito entry; not pursued here to avoid duplicating D1b).
- https://www.context.dev/blog/codex-vs-claude-code-opencode-cursor → `HTTP 404` (per d1-boards-b.md; capture q06 lead, not pursued).
- Builder.io sitemap: https://www.builder.io/sitemap.xml → HTTP 200 with 0 <loc> entries (JS app); guessed slugs https://www.builder.io/blog/claude-code-vs-opencode-benchmark and /blog/claude-code-vs-open-code → `HTTP 404`; correct slug /blog/opencode-vs-claude-code opened (note: first fetch without --compressed returned gzip binary garbage — use curl --compressed or Accept-Encoding handling).
- Mercor APEX pages load but are JS/JSON-LD shells; no coding-harness rows extracted (counts as not-deep-read lead, not an error).
- DX whitepaper: https://getdx.com/research/measuring-ai-code-assistants-and-agents/ → HTTP 200 landing page, no extractable numbers (gated whitepaper).

## (b) Search queries / APIs used in D3b (do not repeat)
- Advisor primaries (curl raw HTML, python stripper work/D3/readpage.py, generic UA): surgehq.ai/blog/benchmarking-coding-agent-harnesses; octomind.run/blog/coding-agent-benchmark-real-prs (+ capture-q11 recap post slug); testdino.com/blog/harness-overhead-benchmark (+ <tr> table parse); aictrl.dev/blog/headless-coding-agent-cli-benchmark; aimultiple.com/agentic-cli + /ai-coding-benchmark; render.com/blog/ai-coding-agents-benchmark; endorlabs.com/learn/claude-fable-5-take-two…; huggingface.co/blog/ibm-research/cuga-harness; databricks.com/blog/one-attempt-isnt-enough…; snowflake.com/en/blog/engineering/Benchmarking-coding-agents/ (403); benchgen.com/blog + /harness-benchmark-leaderboard-2026 + /coding-agent-harness-benchmark-2026 + /ai-agent-harness-benchmarking-guide-2026 (+ href grep for harness links).
- Capture-driven primaries (built-in browser capture qNN → curl): q04 → 8090.ai/research index→slug, kimchi.dev/blog index→2 slugs; q08/q17 → AIMultiple (above); q12 → elith.ai/knowledge index→slug, openrouter.ai/blog/insights/ai-coding-agents, AWS tokenomics (404, see Leads); q26 → langwatch.ai/blog/codex-vs-claude-code, codingagentcomparison.com (+/methodology/, /codex-vs-claude-code/, /tests/), aicharts.io/agents; q27/q28 YouTube captures → no primaries (video lane); q29/q30/q31 Bing captures → triaged above, no new primaries opened.
- Company sweep (curl sitemap.xml + grep benchmark|bench|harness|vs|compar|claude-code|codex|cursor|copilot|gemini-cli|opencode|aider|agent): ampcode.com, sourcegraph.com (→sitemap-main.xml), warp.dev, zed.dev, builder.io (0 locs), kilo.ai (→sitemap/comparison.xml), cline.bot, blog.jetbrains.com (→junie-sitemap.xml), developers.googleblog.com, openai.com, anthropic.com, cursor.com, gitclear.com, linearb.io, getdx.com, jellyfish.co, uplevel.com (403), epoch.ai (→sitemap-capabilities-and-benchmarking-0.xml), snorkel.ai (→benchmark-sitemap.xml→3 leaderboards deep-read), scale.com, turing.com, mercor.com, stackoverflow.blog, thoughtworks.com, vercel.com (500), replit.com, lovable.dev, fireworks.ai (→execution-tax deep-read), groq.com, openrouter.ai, moonshot.ai, z.ai, minimax.io, mistral.ai, x.ai (→spacexsi.com), nebius.com, cerebras.ai, together.ai, apiiro.com, backslash.security, snyk.io, sonarsource.com, qodo.ai, endorlabs.com, imec-int.com (→ located aistack.imec-int.com/blog/harness-cost via D4).
- Additional deep-reads: snorkel.ai/leaderboard/agentic-coding/, /agentic-coding-2/, /slopcode-bench/; blog.jetbrains.com/junie/2026/10/junie-eco-mode/; cline.bot/blog/open-sourcing-evals-for-open-weight-agents; fireworks.ai/blog/agent-execution-tax-browser-agent-benchmark; openrouter.ai/blog/insights/ai-coding-agents; langwatch.ai/blog/codex-vs-claude-code; blog.logrocket.com/mid-tier-models-agent-harnesses/; nimbalyst.com/blog/opencode-vs-claude-code/ + /claude-code-vs-codex-vs-opencode-definitive-comparison/ (+ blog index slug hunt); builder.io/blog/opencode-vs-claude-code (curl --compressed); kimchi.dev/blog/same-model-different-harness-terminal-bench + /deepseek-harness-vs-kimchi-terminal-bench; 8090.ai/research/same-model-different-harness; elith.ai/knowledge/ai-agent-cost-optimization-coding-harness-harnesstax; aistack.imec-int.com/blog/harness-cost; kilo.ai/kilo-code/vs/claude-code (spot-check, no numbers); codingagentcomparison.com methodology/tests; getdx.com/research/measuring-ai-code-assistants-and-agents/ (landing only).
- Retries: all D3 "could not open" URLs listed in (a) fetched once more with curl -w http_code (generic UA).
- Scratch: work/D3b/batch1.txt … batch6.txt, benchgen.txt, builder.html, agentversus.txt.
- Captures read in full: q01–q31, and-01..and-06, captures/INDEX.txt (re-checked at end: latest q31 + and-01..06; no Snowflake capture present).
