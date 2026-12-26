# Lane D1 — Standing leaderboards, arenas and dashboards ranking coding agents/harnesses

Scope: standing leaderboards/boards/arenas/dashboards that rank coding agents or harnesses (not models inside one fixed harness). Known items from ../omp-benchmarks/report-final.md §§2,6,7 are marked known/update; harness lists/details not in that report are new facts.
Method note: curl raw HTML/API/gh only. Captures/ was empty at start (checked again later). Verbatim source lines quoted for numbers.

### Terminal-Bench (all versions on tbench.ai)
- URL (primary): https://www.tbench.ai/ (?version=4.1|4.0|3.0|2.1|2.0) ; benchmarks index https://www.tbench.ai/benchmarks ; data via Harbor Hub / Supabase function `leaderboard-read` found in page JS chunk 3-tghtogtxwk2.js: `fetch("https://ofhuhcpkvzjlejydnvyd.supabase.co/functions/v1/leaderboard-read",{method:"POST",...body:JSON.stringify({package:e,name:t})})` — copies: hub.harborframework.com datasets terminal-bench/terminal-bench versions.
- Publisher: Stanford / Harbor / Laude Institute (footer: "Hosted by Stanford / Harbor / Laude Institute"). Dates on /benchmarks: "Terminal-Bench 4.1 Mon Nov 09 2026 The current release."; "Terminal-Bench 4.0 Fri Aug 28 2026"; "Terminal-Bench 3.0 Thu Jul 30 2026"; "Terminal-Bench 2.1 Wed May 06 2026 A revision of Terminal-Bench 2.0 that fixes 28 tasks."; "Terminal-Bench 2.0 Fri Nov 07 2025". Also listed (no leaderboard link): Terminal-Bench-Science 0.1 Thu Aug 27 2026, Terminal-Bench Challenges Thu Jun 18 2026, Terminal-Bench 1.0 Mon May 19 2025.
- Status: update to known (known only as "no Pi/OMP"; harness lists below are new). How read: curl raw HTML + Harbor API JSON (Supabase leaderboard-read). Confidence: high for retrieved boards; medium for 4.1 date vs row dates (see note).
- IMPORTANT API QUIRK: `/?version=2.0` etc in server HTML still embeds only 4.1 ("title":"Terminal-Bench 4.1", 75 rows). Per-version rows must be fetched via the API with (package,name): 4.1=(terminal-bench/terminal-bench,4-1-0), 4.0=(same,4-0-0), 3.0=(same,3-0-0), 2.1=(terminal-bench/terminal-bench-2-1,main), 2.0=(terminal-bench/terminal-bench-2,2-0). n_trials per row: 4.1/4.0 = 330; 2.1 = 445; 3.0 top rows have n_trials=370 at row level; 2.0 API rows have n_trials=0 (accuracy only). Metric: "Resolution rate of Terminal-Bench 4.1 tasks. The whiskers span the 95% confidence interval." Same-model comparison? Partially — board mixes agent×model×effort; many models appear under multiple agents (e.g. Claude Opus 4.5 under Claude Code, Codex? no — under Terminus 2, Goose, OpenHands, Mini-SWE-Agent on 2.0), but ranking is agent+model jointly, not pure same-model harness ablation.

#### Terminal-Bench 4.1 — 75 rows, 8 agent labels (7 distinct + case-variant duplicate)
- Agents (row counts): GitHub Copilot (1), Claude Code (31), Codex (16), Antigravity CLI (6), Muse Code (4), mini-swe-agent (12), Grok Build (3), mini-SWE-agent (2) [case-variant, counted separately by API].
- Top rows (verbatim API): `"label": "GitHub Copilot"` / `"label": "Copilot Fusion"` `"reasoning_effort": "max"` `"accuracy": 71.21, "n_trials": 330` `"display_accuracy": "**71.2%** ± 2.9%"`; Claude Code Opus 5.6 max 70.3; Codex GPT-6.3 Astra max 68.18; Antigravity CLI Gemini 4 Carbon high 64.55; Muse Code Muse Ember 1.1 xhigh 47.27; mini-swe-agent Qwen4 Max xhigh 45.15; Grok Build Grok 4.7 xhigh 38.79; mini-SWE-agent Gemini 3.8 Flash high 18.18.
- Note conflict: /benchmarks says 4.1 dated "Mon Nov 09 2026" but rank-1 row metadata `"date": "2026-11-17"` and `"display_date": "Nov 17, 2026"`. Recorded as conflict, not resolved.

#### Terminal-Bench 4.0 — 57 rows, 7 agent labels
- Agents: Claude Code (27), Codex (13), Antigravity CLI (2), Muse Code (2), Grok Build (3), mini-swe-agent (8), mini-SWE-agent (2).
- Top: Claude Code Opus 5.5 max `"accuracy": 64.85` `"display_accuracy": "**64.8%** ± 3.1%"`; Codex GPT-6 Astra max 58.18; Antigravity Gemini 4 Argon high 54.85 (Gemini 3.1 Pro only 2.73 on same agent — verbatim); Muse Wonder xhigh 46.97; Grok 4.7 xhigh 37.58; mini-swe-agent MiMo V2.6 Pro none 26.97; mini-SWE-agent Gemini 3.8 Flash high 19.09.

#### Terminal-Bench 3.0 — 12 rows, 6 agent labels
- Agents: mini-SWE-agent (1), Codex (3), Claude Code (5), Grok Build (1), Devin (1), Cursor CLI (1).
- Top: mini-SWE-agent Opus 5 max `"accuracy": 42.7` `"display_accuracy": "**42.7%** ± 3.1%"`, row `"n_trials": 370`; Codex GPT-5.6 Sol 34.59; Claude Code Fable 5 34.05; Grok Build Grok 4.6 26.49; Devin SWE-1.7 Lightning 18.65; Cursor CLI Grok 4.5 15.68.

#### Terminal-Bench 2.1 — 22 rows, 6 agent labels
- Agents: Codex (8), Claude Code (5), Terminus 2 (5), Cursor CLI (1), mini-SWE-agent (1), Gemini CLI (2).
- Top: Codex GPT-6 Astra high `"accuracy": 87.42, "n_trials": 445` `"display_accuracy": "**87.4%** ± 1.8%"`; Claude Code Fable 5 xhigh 83.82; Terminus 2 Fable 5 high 80.45; Cursor CLI Grok 4.5 high 79.33; mini-SWE-agent Muse Spark 1.1 xhigh 76.18; Gemini CLI Gemini 3 Pro high 65.84.

#### Terminal-Bench 2.0 — 142 rows, 43 agent labels (seeded community board; description: "The official leaderboard for Terminal-Bench 2.0, seeded from tbench.ai.")
- Agents with counts: NexAU-AHE 1, LemonHarness 2, Capy 2, Codex CLI 7, Polaris 1, TongAgents 2, WOZCODE 1, SageAgent 2, Droid 5, Meta-Harness 1, CodeBrain-1.5 2, Codelia 1, Simple Codex 1, Terminus-KIRA 2, Mux 4, MAYA-V2 2, spoox-o-m 3, Junie CLI 2, Ante 1, IndusAGI Coding Agent 2, Crux 5, Deep Agents 1, clnkr 1, Terminus 2 (33), II-Agent 1, hookele 1, Gemini CLI 5, Warp 3, Letta Code 3, Abacus AI Desktop 1, Claude Code 5, Grok CLI 1, Goose 3, Simplai Agent 1, OpenHands 12, OpenCode 1, CAMEL-AI 1, Harness Agent 1, cchuter 1, Mini-SWE-Agent 13, Dakou Agent 1, little-coder 3, Bash Agent 1. Full JSON saved in work/D1/harbor-2-0.json; count verified by grouping = 43 labels / 142 rows.
- Top: NexAU-AHE GPT-5.5 `"accuracy": 84.7191011236` `"display_accuracy": "**84.7%** ± 2.1"`; LemonHarness Multiple 84.4943820225; Capy GPT-5.5 83.1460674157; Codex CLI GPT-5.5 82.2471910112. Among named CLI harnesses: Droid GPT-5.3-Codex 77.3033707865; Junie CLI Multiple 71.0112359551; Warp Multiple 61.2359550562; Claude Code Claude Opus 4.6 57.9775280899; Goose Claude Opus 4.5 54.3258426966; OpenHands Claude Opus 4.5 51.9101123596; OpenCode Claude Opus 4.5 51.6853932584; Mini-SWE-Agent Claude Sonnet 4.5 42.5280898876. No Pi/OMP label in any TB version retrieved (agent labels listed above complete for 2.1/3.0/4.0/4.1; 2.0 list above).

### SWE-bench leaderboards (swebench.com)
- URL (primary): https://www.swebench.com/ (all boards embedded JSON `leaderboard-data` in homepage HTML); subpages /verified.html /lite.html /multilingual.html /multimodal.html /original.html
- Publisher: SWE-bench team (Princeton/Stanford; footer "© 2026 SWE-bench Team"). Board names in JSON: Multilingual, Test (full), Verified, Lite, Multimodal. There is NO separate "bash-only" board page — bash-only is a Verified view: verbatim "we evaluate all LMs using mini-SWE-agent in a minimal bash environment. No tools, no special scaffold structure; just a simple ReAct agent loop." and "On the leaderboard, use the Agent dropdown to select between the mini-SWE-agent results and the full leaderboard with all agents."
- Status: new (known report only noted absence of Pi/OMP on Verified/Multilingual/experiments). How read: curl raw HTML, parsed embedded JSON. Confidence: high.
- Task sets (verbatim): Verified "A human-validated subset of 500 SWE-bench instances"; Lite "300 tasks" / "SWE-bench Lite provides a smaller, carefully selected subset of 300 tasks"; Multilingual "300 curated SWE-bench style tasks from 42 repositories representing 9 programming languages"; Multimodal v2 "V2 retains 480 tasks selected for reproducible evaluation" (Sep 1, 2026); original "We collect 2,294 task instances". Metric: resolved % (+ instance_cost where present).

#### SWE-bench Verified — 180 visible rows (warning-filtered), 77 agent labels (full list in work/D1/swe-all-boards.json)
- Largest agents: mini-SWE-agent 47, OpenHands 9, SWE-agent 8, EPAM AI/Run Developer Agent 6, RAG baseline 6, Tools 5, Amazon Q Developer Agent 4, nFactorial 4, Lingma Agent 4, TRAE 3, devlo 3, Solver 3, Sonar Foundation Agent 2, live-SWE-agent 2, Warp 2, Refact.ai Agent 2, Salesforce AI Research SAGE 2, Nemotron-CORTEXA 2, Undisclosed 2, EntroPO + R2E 2, Emergent E1 2, Gru 2, Agentless-1.5 2, Skywork-SWE-32B 2, SWE-Fixer 2, plus 1-row agents incl. Atlassian Rovo Dev, Augment Agent v0/v1, AutoCodeRover/v2.0/v2.1, Bytedance MarsCode Agent, CodeStory Midwit Agent, Composio SWE-Kit/SWEkit, DeepSWE-Preview, Factory Code Droid, Google Jules, Honeycomb, JoyCode, MASAI, Moatless Tools, Qodo Command, Skywork-SWE-32B, Zencoder, AppMap Navie/v2, Agentless Lite/Mini, PatchPilot/v1.1, Prometheus-v1.2/v1.2.1, ACoder, Artemis Agent v1/v2, Bloop, Bracket.sh, CodeShellAgent, CodeSweep - SWE-agent, Engine Labs, FrogBoss-32B-2510, FrogMini-14B-2510, Harness AI, Learn-by-interact, Lingxi v1.5 / Lingxi-v1.5, MCTS-Refine-7B, Nebius AI, R2E-Gym, SWE-Exp, SWE-Rizzo, W&B Programmer O1 crosscheck5, Blackbox AI Agent, Aime-coder v1, Amazon Nova Premier 1.0, ugaiforge.
- No row with agent label Claude Code / Codex CLI / Cursor / Copilot / Devin / Cline / Goose / OpenCode / Aider on Verified (search of agent+name: only model-name hits "GPT 5.2 Codex" / "GPT 5.1 Codex (medium)" under mini-SWE-agent). Same-model? No — arbitrary systems, different models; bash-only mini-SWE-agent view IS same-harness across models (47 rows).
- Top full-board: `"resolved": 79.2` Sonar Foundation Agent + Claude 4.5 Opus (2025-12-05) and live-SWE-agent + Claude 4.5 Opus medium 79.2 (2025-12-15) [values from JSON fields]; TRAE + Doubao-Seed-Code 78.8. Top bash-only (mini-SWE-agent): Claude 4.5 Opus (high) 76.8, mini-swe-agent_version 2.0.0, 2026-02-17; Gemini 3 Flash (high) 75.8; MiniMax M2.5 (high) 75.8.

#### SWE-bench Test (full) — 24 rows, 13 agents
- Agents: RAG baseline 6, Amazon Q Developer Agent 4, SWE-agent 4, SWE-agent 1.0 1, Sonar Foundation Agent 1, Salesforce AI Research SAGE 1, Atlassian Rovo Dev 1, OpenHands 1, AutoCodeRover 1, AutoCodeRover-v2.0 1, Honeycomb 1, Factory Code Droid 1, AppMap Navie 1.
- Top: Sonar Foundation Agent + Claude 4.5 Opus 52.62 (2025-12-19).

#### SWE-bench Lite — 84 rows, 58 agents
- Agents incl. SWE-agent 6, RAG baseline 6, Moatless Tools 5, KGCompass 3, OpenHands 2, Agentless-1.5 2, AutoCodeRover 2, Amazon Q Developer Agent 2, Bytedance MarsCode Agent 2, SWE-Fixer 2, Refact.ai Agent 1, Aider 1 (only named CLI harness of lane list on Lite), Factory Code Droid 1, plus KGCompass/ExpeRepair-v1.0/Isoform/EntroPO+R2E/Gru etc. (full in JSON).
- Top: ExpeRepair-v1.0 + Claude 4 Sonnet 60.33 (2025-06-25); Refact.ai Agent 60.0.

#### SWE-bench Multilingual — 13 rows, 1 agent (mini-SWE-agent only; NOT a multi-harness board currently)
- Verbatim headline in page text: "Using the SWE-agent framework, Claude 3.7 Sonnet achieves a 43% resolution rate on SWE-bench Multilingual , compared to 63% on SWE-bench Verified" (blog-era figure; current board top differs). Current top: Gemini 3 Flash 72.7 (2026-02-13, agent mini-SWE-agent, instance_cost 0.3518); Claude 4.6 Opus 72.0.

#### SWE-bench Multimodal — 22 rows, 12 agents
- Agents: GUIRepair 4, OpenHands-Versa 2, Zencoder 2, SWE-agent Multimodal 2, SWE-agent 2, SWE-agent JavaScript 2, Agentless 2, RAG 2, Codefuse_Pycfuse_SVR 1, Refact.ai Agent 1, Globant Code Fixer Agent 1, Agentless Lite 1.
- Top: GUIRepair + o3 35.98; Codefuse_Pycfuse_SVR 35.98.

### HAL — Holistic Agent Leaderboard (Princeton)
- URL (primary): https://hal.cs.princeton.edu/ ; boards: /swebench_verified_mini /usaco /corebench_hard /assistantbench /gaia /online_mind2web /scicode /scienceagentbench /taubench_airline ; reliability: /reliability
- Publisher: SAgE team, Princeton University. Verbatim: "The HAL paper has been accepted to ICLR 2026!" homepage stats "26 597 Rollouts 9 Benchmarks" [page text: "26 597 Rollouts 9 Benchmarks"]; "Note: We have paused updating HAL leaderboard with new models and are currently focusing on measuring reliability in AI agents."
- Status: new. How read: curl raw HTML. Confidence: high. Same-model? Each board has 2–3 scaffolds × many models, so same-model scaffold contrasts exist for overlapping models (e.g. SWE-Agent vs HAL Generalist on same Claude models).
- Caveat verbatim on boards: "Known issue (October 5, 2026): Reported costs and token counts are overstated. Nested trace spans counted the same API response twice, so affected models are inflated by exactly 2×."

#### HAL SWE-bench Verified Mini — 33 evaluations, 2 scaffolds, 18 models, 50 tasks
- Verbatim: "SWE-bench Verified (Mini) is a random subset of 50 tasks of the original SWE-bench Verified" ; "33 Evaluations (2 scaffolds, 18 models)"
- Scaffolds: SWE-Agent, HAL Generalist Agent. Top: "1 SWE-Agent Pareto optimal Claude Sonnet 4.5 High (September 2025) ✓ 72.00% $463.90 1" ; HAL Generalist best visible rank 13: "13 HAL Generalist Agent Pareto optimal Claude Haiku 4.5 High (October 2025) ✓ 44.00% $65.31 1".

#### HAL USACO — 13 evaluations, 2 scaffolds, 12 models, 307 tasks
- Verbatim: "It consists of 307 problems" ; "13 Evaluations (2 scaffolds, 12 models)". Scaffolds: USACO Episodic + Semantic (12 rows), HAL Generalist Agent (1 row, GPT-4.1 25.41% $197.33). Top: "1 USACO Episodic + Semantic Pareto optimal GPT-5 Medium (August 2025) ✓ 69.06% $116.63 1".

#### HAL CORE-Bench Hard — 49 evaluations, 3 scaffolds, 27 models, 90 papers (45 public test)
- Verbatim: "90 Scientific Papers 45 Papers in Public Test Set 49 Evaluations (3 scaffolds, 27 models)"; update: "Running Opus 4.5 with an updated scaffold that uses Claude Code drastically outperforms the CORE-Agent scaffold we used" / "We have now declared CORE-Bench solved ."
- Scaffolds: Claude Code (submitted by Nicholas Carlini), CORE-Agent, HAL Generalist Agent. Top: "1 Claude Code Submitted by Nicholas Carlini ... Claude Opus 4.5 ✓ 77.78% (95.5% w/ manual validation) $87.16 1"; rank3 CORE-Agent Claude Opus 4.1 51.11% $412.42 — a same-family scaffold contrast (different model versions, not identical).
- Other HAL boards (homepage top-3s, not fully parsed): AssistantBench (Browser-Use scaffolds), GAIA (HAL Generalist Agent), Online Mind2Web (SeeAct, Browser-Use), SciCode (Scicode Tool Calling / Zero Shot), ScienceAgentBench (SAB Self-Debug), TAU-bench Airline (HAL Generalist / TAU-bench). Coding-relevant are SWE-bench Mini, USACO, CORE-Bench Hard, SciCode, ScienceAgentBench above.

### Scale SWE-Bench Pro
- URL: https://labs.scale.com/leaderboard/swe_bench_pro (scale.com/leaderboard/swe-bench-pro redirects there but 404s in curl text form; labs page 200)
- Publisher: Scale AI. Verbatim: "SWE-Bench Pro is a large-scale benchmark containing 1865 total tasks across 41 professional repositories." Subsets: "The Public Set: This set contains 731 instances"; "The Private Set: ... 276 instances sourced from 18 private, proprietary codebases"; "The Held-out Set: ... this private set contains 858 instances." Metric: "Primary Metric: Resolve Rate".
- SCOPE: scope unclear leaning OUT for harness comparison on public board — verbatim legend: "*Run with mini-swe-agent harness" and "We ran frontier models on Pro using the SWE-Agent scaffold". So public/private boards rank MODELS in one scaffold (mini-swe-agent / SWE-agent), not harnesses. Commercial vs public agents: no Claude Code/Codex CLI/OpenHands agent column found on page (counts: "Claude Code" 0 in raw HTML; "Codex" only as model name GPT 5.2 Codex). Include as known-negative/trace.
- Headline (public, verbatim extracted): "the best-performing models, OpenAI GPT-5 and Claude Opus 4.1, score only 23.3% and 23.1% respectively on SWE-Bench Pro." Current board top (newer runs, asterisk mini-swe-agent): "1 Muse Spark 1.1* NEW 61.50 ± 3.10", "2 gpt-5.4 (xHigh)* 59.10 ± 3.56", "4 claude-opus-4-6 (thinking)* 51.90 ± 3.61". Conflict: prose 23% era vs current board 61.5% — different run dates/configs; both quoted, not reconciled.
- Status: new. How read: curl raw HTML. Confidence: high (single-harness claim), medium (current top rows may update).

### CodeClash
- URL: https://codeclash.ai/ (www.codeclash.ai failed curl 000; apex 200)
- Publisher: SWE-bench team authors (Yang et al., arXiv 2511.00839 in page citation). Verbatim: "We evaluate 8 models on 6 arenas across 1680 tournaments at 15 rounds each (25,200 rounds total), generating 50k agent trajectories". Board: "1 Claude Sonnet 4.5 1385 ± 18", "2 GPT-5 1366 ± 17", "Full Leaderboard Updated Nov. 3, 2025".
- SCOPE: models-only in one scaffold (like SWE-Bench Pro). No harness/agent column on homepage board. Mark scope unclear/out — include because lane brief named it and swebench.com links it as "SWE-bench Family".
- Status: new. How read: curl raw HTML. Confidence: high.

### FrontierHarness Eval + FrontierHarness Arena (update check)
- URLs: https://frontierharness.org/ , https://frontierharness.org/leaderboard/ , https://arena.frontierharness.org/ ; data: /leaderboard/eval-data.json (v1.0), arena /data/lite.json + /data/submissions.json
- Publisher: Runta / FrontierHarness. Homepage verbatim: "It runs 21 harness configurations, including Claude Code, Codex CLI and OpenCode, on 5 models and 62 tasks in software engineering, science, data, systems, ML and security, and compares their pass rate, cost and speed. Every harness runs the same 62 pinned tasks with each model, 4 scored attempts per task."
- Status: update to known (v1.0/v1.1 + Arena-as-rescore already known; NEW: arena lite.json now carries 38 harnesses incl. community submissions and 2 extra models; v1.0 eval-data harness list below was not in known report's tables). How read: curl raw HTML + JSON APIs. Confidence: high for JSON fields quoted.
- v1.0 board file (eval-data.json, generated_at 2026-08-22, single model Kimi K3 implied by known report; JSON field "model" present): 12 harnesses — codex 66.67% (20/30, cost_per_success_normalized 1.778), dsh-creator 63.33% (19/30), claude-code 63.33% (19/30, 4.58), pi-responses 60.0% (18/30, 0.358), dsh-ptc 60.0%, dsh-standard 60.0%, oh-my-pi 56.67% (17/30, 0.818), kimi-code 56.67%, dsh-minimal 56.67%, exo 53.33% (0.252), opencode 50.0% (0.117), hermes 50.0%. Board.html v1.0 verbatim: "Quality Leader: Codex 66.7% pass rate · $3.47 per task", "Balanced Pick: Pi 60.0% pass rate · $2.43 per task", "Cost Leader: Exo Harness $1.05 per task · 53.3% pass rate". (Note: eval-data cost_per_success_normalized uses normalized pricing — do not mix with board.html USD.)
- Arena lite board (arena.frontierharness.org/data/lite.json, generated_at 2026-11-06): dataset "frontier-harness-eval-lite@v1.0.0", settings tasks=25 attempts=4. Scoring code (src/lite.js): `export const PASS = 0, FAIL = 1, TIMEOUT = 2, INFRA = 3;` and "a pass flagged as reward hacking scores as a failure". 38 harnesses: mini-SWE-agent, Codex CLI, Claude Code, Pi, Oh My Pi, Hermes Agent, OpenCode v1, DSH Minimal/Standard/Code/Creator, KimiCode, ZCode, Antigravity CLI, Grok Build, Cline CLI, MiniMax Code, Maka, Alma, GitHub Copilot CLI, Exo, OpenCode v2, angelX*, Nomos*, Andorra Code*, Sweet*, DeepAI Health Expert Work*, Droid*, Flywheel*, Talos*, hya*, MindsHub Anton*, Suzent*, Flywork*, Tunc CLI*, pi-prime*, Arcus*, DwoAgent* (* = community submissions with per-model PR/job links in JSON). 7 models: GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Muse Spark Open, Kimi-K3 (pooled v1.1 five) + DeepSeek-V4.1-Flash-1214 (own board only) + SWE-2.1 (Devin model, 1 attempt, own board only).
- Arena pooled pass rates (MY arithmetic from lite.json scored trials, PASS=0, flag>0 passes→fail, INFRA excluded, pooled 5 models only): Tunc CLI 93.8% (561/598), Arcus 91.4%, angelX 89.6%, hya 89.3%, Andorra Code 88.8%, Suzent 87.9%, pi-prime 87.5% (2 models only — excluded from pooled board by site rule), ZCode 82.4%, Alma 82.4%, Hermes/Cline 81.2%, mini-SWE-agent 81.0%, Codex CLI 79.6%, OpenCode v2 79.6%, GitHub Copilot CLI 79.4%, Claude Code 78.4%, Pi 78.2%, Oh My Pi 76.4%, DSH Minimal 75.2%, Antigravity 72.2%, DSH Creator 72.0%, Exo 70.0%. WARNING: these lite pass rates (~70–94%) are far above v1.1 full-set rates (~57%) because lite is a 25-task subset rescored from full trials — do not compare across subsets. Site rule verbatim: "A pooled board compares harnesses over the same models, so a harness missing any of them sits it out."
- Newer-round check: no v1.2 found on frontierharness.org homepage at read time; arena submissions.json shows Dec 15/17/18 runs for DeepSeek-V4.1-Flash-1214 (note verbatim: "The December 15 and 17 jobs used the DeepSeek API alias deepseek-flash. The December 18 job used the OpenCode alias deepseek-v4.1-flash.") and SWE-2.1 via Droid. Unranked submissions listed (e.g. Tianshu-Lyra closed "without evidence that deepseek-flash used version 1017").

### Multi-SWE-bench (ByteDance Seed)
- URL: https://github.com/multi-swe-bench/multi-swe-bench ; site https://multi-swe-bench.github.io (curl 200, 992 bytes — JS shell, no table in raw HTML)
- Publisher: ByteDance Seed team. Verbatim README: "our framework spans 7 languages (i.e., Java, TypeScript, JavaScript, Go, Rust, C, and C++) with 1,632 high-quality instances"; "Multi-SWE-bench flash ! ... features 300 carefully selected multilingual evaluation instances"; "Multi-SWE-bench mini ! ... 400 instances in total, covering 8 languages".
- Agent column? YES (paper evaluation): verbatim "Evaluating nine powerful models (GPT-4o, OpenAI-o1, OpenAI-o3-mini-high, Claude-3.5-Sonnet, Claude-3.7-Sonnet, DeepSeek-V3, DeepSeek-R1, Qwen2.5-72B-Instruct, and Doubao-1.5-Pro) across three agent frameworks (Agentless, SWE-agent, OpenHands)". Standing leaderboard table itself NOT readable via curl (JS shell) — record as lead with exact state; do not infer rows.
- Status: new (agent frameworks named; no Pi/OMP). How read: gh + curl GitHub README raw. Confidence: medium (leaderboard rows unread).

### SWE-PolyBench (Amazon Science)
- URL: https://github.com/amazon-science/SWE-PolyBench ; site https://amazon-science.github.io/SWE-PolyBench/
- Publisher: Amazon Science. Verbatim: "It contains 2110 curated issues in four languages (Java, JavaScript, TypeScript, and Python). In addition, it contains a stratified subset of 500 issues (SWE-PolyBench500) and a Verified subset of 382 issues".
- Agent column? YES — submissions are (agent × model): Full board rows include "Aider-PB (Sonnet 3.5) 14.08", "Agentless-PB (Sonnet 3.5) 7.82", "Aider-PB (Llama3.3 70B) 6.02", "SWE-agent-PB (Sonnet 3.5) 10.19", "Amazon Q Developer Agent (v20250402) 22.61" (overall resolve %), plus "iSWE-Agent" 2026-02-06 with Java 33.33 (partial). PB500 board: Aider-PB (Sonnet 3.5) 16.4 top among shown. Metric lines in site text are unlabeled columns in curl text extraction — quote overall only where header order is clear ("Model Overall Java Python JavaScript TypeScript" then row values); per-language values follow same order in extraction.
- Same-model? Partially: Sonnet 3.5 appears under Aider, Agentless, SWE-agent (same-model harness contrast available from rows above).
- Status: new. How read: curl raw HTML + gh README. Confidence: high for agent×model rows/dates; medium for column mapping.

### SWE-rebench v2 (final update)
- URL: https://swe-rebench.com/
- Publisher: SWE-rebench team. Verbatim: "This is the final SWE-rebench leaderboard update" / "As 2026 comes to a close, we are publishing what we expect to be the final SWE-rebench leaderboard update". News: "[2026-12-15]: Added 100 tasks from July-October 2026 and new models to the leaderboard: Gemini 4 Neon, GPT-6.3 Astra, GPT-6.2 Astra, GPT-6.2 Sol, Fable 5.2, Opus 5.5, DeepSeek-V4.1 Flash, GLM-5.4, Kimi K3.1 Pro and Qwen4-35B-A3B. Each model was run 3 times."
- Task set: "All 100 problems from 91 repositories selected within the current time window." (time window 01/07/2026–01/11/2026 in page). Metric: Resolved Rate (%) / Pass@3 / Cost per Problem / Tokens per Problem.
- Agent column? Mostly MODELS in one reference harness; two agent rows present with N/A in current window: "11 Anthropic Claude Code Agent" and "21 OpenAI Codex Agent", "22 Cursor Cursor Agent", "87 Junie Junie Agent" — all show "N/A" resolved rates in current window (verbatim). Historical notes: "[2026-04-19]: Re-run the Junie with Claude Opus 4.6 as the primary model."; "[2026-03-09]: Added reference evaluation for Junie CLI (highlighted in orange)."; "Added reference evaluation for Claude Code (highlighted in orange)." (2025-12-17 note truncated in extraction).
- Top current: "1 Gemini Gemini 4 Neon [high] Model 82.7% ± 0.33% 87.0% $3.93 10,893,491 94.9% cached"; "2 OpenAI GPT-6.3 Astra [high] Model 79.3% ± 0.88% 83.0% $1.87".
- Status: update to known (known report listed SWE-rebench as no-Pi/OMP board; final-update status + current top rows + agent-row N/A state are new). How read: curl raw HTML. Confidence: high.

### SWE-Lancer (+ community leaderboard)
- URL (primary): https://openai.com/index/swe-lancer/ (Feb 18, 2025); code https://github.com/openai/SWELancer-Benchmark (archived per gh); community board https://swelancer.github.io/leaderboard/ ; data https://raw.githubusercontent.com/swelancer/leaderboard/main/data/results.csv
- Publisher: OpenAI (paper); community leaderboard repo swelancer/leaderboard. Verbatim: "We introduce SWE-Lancer, a benchmark of over 1,400 freelance software engineering tasks from Upwork, valued at $1 million USD total in real-world payouts."
- Agent column? NO — rows are models (patch submissions). Community board verbatim: "Rank Model Earned Accuracy Submitter Date 1 o1 $45,625 28.4% OpenAI 2025-07-17 2 4o $11,500 8.1% OpenAI 2025-07-17" and "the leaderboard only contains tasks from the 198 diamond offline subset." CSV verbatim rows: "o1,45625,0.28426,OpenAI,2025-07-17", "4o,11500,0.08081,OpenAI,2025-07-17".
- Status: new (models-only trace; include because brief named it). How read: curl raw HTML/CSV + gh. Confidence: high.

### LiveSWEBench / SWE-bench-Live
- URLs tried: https://live-swe-bench.github.io/ (404), https://www.liveswebench.com/ (curl 000 fail). gh found repos LiveBench/liveswebench and LiveBench/liveswebench-site — site path https://livebench.github.io/liveswebench/ returned GitHub Pages 404 in curl.
- Status: lead/unread (agent column unknown). Exact errors recorded in Leads section. Confidence: low.

### Vals Harness Benchmark (update check)
- URL: https://www.vals.ai/benchmarks/harness-benchmark (redirects www.vals.ai)
- Publisher: Vals AI. Page header: "Harness Benchmark Updated 12/9/2026" / "How do harnesses compare when run using fixed models on coding tasks?"
- Status: update to known (known §6 numbers confirmed verbatim on page; NEW: full task breakdown, harness versions, Gemini board, steps/subagent data). How read: curl raw HTML. Confidence: high.
- Tasks verbatim: "The benchmark includes a total of 155 tasks, taken from five coding benchmarks: Code Migration : 25 tasks ProgramBench : 30 tasks SWE-bench Multimodal : 40 tasks Terminal-Bench 4 : 35 tasks Vibe Code Bench : 25 tasks" (25+30+40+35+25=155). Models × harnesses: Claude Opus 5.5 in Claude Code/Pi/OpenCode; GPT-6.2 Sol in Codex/Pi/OpenCode; Gemini 4 Neon in Antigravity/Pi/OpenCode. Versions verbatim table: "Claude Code 2.1.332", "Codex 0.163.0", "Antigravity 1.4.2", "Pi 1.5.0", "OpenCode 1.18.29". Effort: "We run each model at medium reasoning effort".
- Boards verbatim: Gemini: "1 Gemini 4 Neon (Medium) Antigravity 54.87% $7.12 42m57s", "2 Gemini 4 Neon (Medium) OpenCode 53.64% $4.73 22m06s", "3 Gemini 4 Neon (Medium) Pi 53.01% $5.08 37m03s". Opus: "1 Claude Opus 5.5 (Medium) Pi 63.60% $19.95 1h03m", "3 Claude Opus 5.5 (Medium) Claude Code 58.63% $26.29 50m34s". Sol: "1 GPT-6.2 Sol (Medium) OpenCode 60.62% $3.18 25m49s", "2 GPT-6.2 Sol (Medium) Codex 59.28% $1.61 17m51s", "3 GPT-6.2 Sol (Medium) Pi 58.29% $1.33 17m37s". Takeaway verbatim: "For each model, the overall scores in its three harnesses fall within 6 percentage points of each other, around the size of the error bars."
- Regrade note: "This benchmark was updated on 12/17/26 to grade every Vibe Code Bench application with the Vibe Code Bench v1.1.1 grader... overall scores dropped by 1 to 3 percentage points."

### OpenBench (Harness Bench)
- URL: https://openbench.run/openbench/
- Publisher: OpenBench. Verbatim: "Compares coding-agent harnesses while holding the model and task fixed. Each board is one result-sealed bundle." Header stats: "8 harnesses 4 models 5 result-sealed bundles 771 valid result rows 699 matched result rows updated 2026-07-21". Harnesses: aider, claude, codex, cursor, devin, grokbuild, opencode, pi. Models: deepseek-v4-flash, glm-5.2, gpt-5.6-sol, grok-4.5.
- Status: update to known (known §6 had only two Pi rows; full board list below is new). How read: curl raw HTML. Confidence: high. Same-model? YES by design (per-bundle).
- Board "OpenBench: gpt-5.6 across 7 harnesses" (2026-07-21, matched 294 rows, 42 task/trials): verbatim rows "cursor 85.7% 72.2%–93.3% 36/42 42.9s", "devin 81.0% ... 34/42", "grokbuild 81.0% ... 34/42", "opencode 81.0% ... 34/42", "claude 76.2% 61.5%–86.5% 32/42 58.8s", "pi 76.2% 61.5%–86.5% 32/42 39.7s", "codex 73.8% 58.9%–84.7% 31/42 94.6s". Board "deepseek across 5 harnesses" (2026-07-20, matched 185 rows, 37 task/trials): "claude 81.1% 65.8%–90.5% 30/37 47.6s", "pi 75.7% 59.9%–86.6% 28/37 24.5s", "opencode 70.3% 54.2%–82.5% 26/37 40.3s". Caveat verbatim: "Scores are not comparable across bundles: task sets, trial counts, and timeout caps differ."

### Artificial Analysis Coding Agents (update check) + BenchLM mirror
- URL: https://artificialanalysis.ai/agents/coding-agents ; BenchLM mirror https://benchlm.ai/ (capture q01/q02: "AA Coding Agents is separate from BenchLM model-only rankings. Its rows combine an agent harness, a host model, execution settings, and provider routing" — built-in browser capture)
- Publisher: Artificial Analysis. Verbatim: "We measure real-world performance of coding agents on software engineering tasks, including cost, token usage, and execution time." Index v2.1 components verbatim: "FrontierCode-AA 2.0 Software engineering tasks, 132 tasks By Cognition, implemented by Artificial Analysis Terminal-Bench 4.1 Agentic terminal use, 66 tasks By Laude Institute SWE-Atlas-QnA-AA Technical Q&A, 124 tasks By Scale AI, grading adjusted by Artificial Analysis" and "Each benchmark score is the mean score over three attempts per task."
- Harness Comparisons section exists on page (verbatim headings "Harness Comparisons Performance Performance across the Artificial Analysis Coding Agent Index") but per-harness numbers are JS-rendered and not in curl text — known §6 derived Pi/Claude/Codex points stand; do not quote new numbers from capture summary alone.
- Status: update to known. How read: curl raw HTML (headings/components) + built-in browser captures q01/q02 for BenchLM description. Confidence: medium for harness table (JS), high for index composition.

### SkillsBench Agent Leaderboard
- URL: https://skillsbench.ai/leaderboard
- Publisher: SkillsBench. Verbatim: "Resolution rates for 27 model–harness configurations ( 24 paired with and without Skills , plus 3 with-Skills-only results ) on the 87 -task SkillsBench suite ( 3 trials per task; paired runs use max reasoning effort)." and "OpenHands is the default baseline harness; configs run under another harness are labelled with it."
- Harnesses in board: OpenHands (default), Codex, Claude Code, Gemini CLI, Kilo Code. Top rows verbatim: "1 Ling Ling 3.1 Flash 1019 Kilo Code ... — 73.0 %", "2 Hunyuan HY4 Claude Code ... — 70.5 %", "3 OpenAI GPT-5.5 OpenHands ... 51.5% 67.3 % + 15.8", "4 OpenAI GPT-5.5 Codex ... 46.8% 66.5 % + 19.7", "5 Claude Opus 4.7 Claude Code ... 43.0% 61.2 % + 18.2", "6 Gemini Gemini 3.1 Pro Gemini CLI ... 36.0% 60.8 % + 24.8". Same-model harness contrast present (GPT-5.5 OpenHands vs Codex; Gemini 3.1 Pro Gemini CLI vs OpenHands row 14).
- Status: new. How read: curl raw HTML. Confidence: high.

### CoderCup (TestSprite)
- URLs: https://codercup.ai/ ; repo https://github.com/TestSprite/CoderCup
- Publisher: TestSprite (referee). Verbatim repo: "CoderCup — the continuous public benchmark for AI coding agents, refereed by TestSprite" and "Frontier coding agents (Claude Code, Codex, Anti-Gravity, Kimi, …) ship the same multi-phase web app under identical conditions". Standings verbatim: "1 Claude Code Anthropic 0.852 2 Kimi Moonshot 0.835 3 Codex OpenAI 0.829 4 Anti-Gravity Google 0.793" (World Cup Code Battle 2026 phase 10). Site verbatim: "Composite = 0.7 ·correctness + 0.15 ·wall-clock + 0.15 ·cost".
- Conflict: live site text also says "No agents have shipped yet. Drivers warming up." and "0 of 0 agents" for current cohort while repo lists final standings — record both; repo standings are the completed event, site cohort display appears reset. Task: 10-phase web app, 158 tests ("Test suite world-cup-2026-v3 · 158 tests"), 45–75 min/phase.
- Status: new. How read: curl raw HTML (site + GitHub repo page). Confidence: medium (conflict above).

### Red Hat Coding Agent Leaderboard (HF Space)
- URL: https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard ; data files via https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard/raw/main/results.csv (123 rows)
- Publisher: Red Hat emerging technologies. Card verbatim: "Compare coding agent models + harnesses" / short_description. Benchmarks in CSV: SWE-Bench Pro -- Ansible (36 rows, 96 tasks), SWE-Bench Verified (30, 500), RH SWE-Bench (26, 357), ITBench AA (13, 40), Shellbench (7, 115), Terminal Bench 2.1 (6, 89), SREGym Lite (3, 17), Terminal Bench 2.0 (2, 89). Harnesses: Claude Code 44, OpenCode 34, Pi 32, OpenClaw 9, Codex 2, Qwen Code 2.
- Same-model contrasts (verbatim CSV scores): ITBench AA DeepSeek-V4.1-Flash — OpenCode 0.492, Pi 0.408, Claude Code 0.338 (40 tasks); Terminal Bench 2.1 DeepSeek-V4.1-Flash — OpenCode 0.8539325842696629, Claude Code 0.8202247191011236, Pi 0.7752808988764045; RH SWE-Bench DeepSeek-V4.1-Flash — Pi 0.967, OpenCode 0.947, Claude Code 0.941. Quote fractions as in CSV; percentages are my arithmetic if converted.
- Status: new. How read: HF API + curl raw CSV/README. Confidence: high for CSV fields.

### Qwen3.6 Harness Leaderboard (HF Space, small)
- URL: https://huggingface.co/spaces/kuepker/qwen36-harness-leaderboard (static index.html via raw)
- Verbatim: "Seven coding-agent harnesses drive the same Qwen3.6-35B-A3B on one DGX Spark. Each fixes ten hard Python bugs three times" and "Ten tasks is a small set: intervals are about ±20 points, and most harnesses are statistically tied on pass rate." Limitation verbatim: "pi, omp and hermes ran before the thinking pin existed; see each row's settings." Full 7-harness ranking table is JS-rendered in static page — rows not extracted in curl text; harness count + protocol quoted, ranking rows = lead.
- Status: new (small personal test, size marked). How read: HF API + curl raw HTML. Confidence: medium.

### Harness Bench Leaderboard (HF Space mirror, Atlas-Pay)
- URL: https://huggingface.co/spaces/benchmarkKalmantic/harness-bench-leaderboard (static index.html via raw)
- Verbatim: "119 tasks · Seed 42 · Atlas-Pay v2 · Run 2026-03-26" and "Results from actual benchmark runs with Claude Sonnet 4.6 across 4 architectures." Rows: "1 Claude Sonnet 4.6 Anthropic SingleShot 1-CALL 10/119 PARTIAL 80% ... $0.09", "3 Claude Sonnet 4.6 Anthropic ReAct LOOP 119/119 63% 80% 70% 66% 40% $0.71". Architectures: SingleShot, ReAct, RalphLoop, OrchestratorWorkers — all same model (Claude Sonnet 4.6), bash-only adapters. This is the harness-bench.ai family (see below); HF space is a mirror/submission board.
- Status: new. How read: HF API + curl raw HTML. Confidence: high.

### SWE-Agent-Arena / SE Arena (HF Space)
- URL: https://huggingface.co/spaces/SWE-Arena/SWE-Agent-Arena ; code https://github.com/Software-Engineering-Arena/SWE-Agent-Arena (per README)
- Publisher: SE Arena authors (Zhao 2025, FORGE). Verbatim: "An open-source platform for evaluating CLI coding agents on real software engineering tasks. Two anonymous agents tackle the same task in isolated environments — you compare their output and git diffs, then vote." and "Blind pairwise comparison with live-streaming output and side-by-side git diffs". Leaderboard metrics claimed: "Elo, Bradley-Terry MLE, PageRank, CEI (conversation efficiency), MCS (consistency), and Newman modularity".
- Agent roster / live Elo values NOT in README/raw (app requires interaction) — record as arena platform lead with exact unread state; do not invent roster.
- Status: new. How read: HF API + curl raw README. Confidence: medium (platform), low (current standings).

### TestDino Harness Overhead Benchmark
- URL: https://testdino.com/blog/harness-overhead-benchmark (built-in browser capture q01 also describes it)
- Publisher: TestDino. Verbatim: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens." Method: "we ran on 11 coding agents in one clean Playwright repo on 8 October 2026" ; "Each agent ran 3 times and the table reports the median." Agents verbatim list: "Claude Code, Codex CLI, Cursor, Copilot CLI , Kiro , Cline , Gemini CLI , Qwen Code, OpenCode, Pi, and Aider are all harnesses."
- Numbers verbatim: "Pi sends 1,894 tokens" ; "31,722 of its 31,798 tokens are tool definitions" (Kiro) ; "Claude Code's clean-profile figure of 31,480" ; "Cursor's CLI came in at 13,174" ; "Cline's 5,382 is notable because it runs a frontier model, GPT-6 Astra, with a prefix one sixth the size of Claude Code's." Also cites prior studies table (Liu and Han; PointFive; HarnessTax; Vats and Golev; Fan et al.) — those are secondary summaries, primary papers are other lanes' scope; note only.
- Metric: first-call input tokens (harness overhead), NOT task success. Same-model? No — each agent ran its default model/config as measured; overhead is harness property.
- Status: new. How read: curl raw HTML + built-in browser capture q01. Confidence: high.

### Exgentic Open Agent Leaderboard
- URL: https://www.exgentic.ai/ (exgentic.github.io redirects there; www.exgentic.com is a parked/atom page — curl 403 "Just a moment...")
- Publisher: Exgentic. Verbatim: "How good are general purpose AI agents? We test them across diverse domains. No hand-tuning. No shortcuts. Fairly Ranked." Benchmarks listed incl. "Software Engineering SWE-Bench"; "we report results on 100 sampled tasks per benchmark." Finding verbatim: "Model choice drives 28% of task variance, but agent choice still swings results by up to 11 percentage points."
- Harnesses compared: general-agent frameworks (exact roster is JS-rendered on leaderboard page; homepage text does not list agent names in curl text). SWE-Bench is 1 of 5 domains (AppWorld, tau2-bench Airline/Retail, tau2-bench Telecom, BrowseComp+, SWE-Bench), so this is a general-agent board with a coding slice, not a coding-only board.
- Status: new. How read: curl raw HTML. Confidence: medium (roster JS).

### Harness Leaderboard (HF, update) — roster/v0.1.19-20 facts
- URL: https://huggingface.co/spaces/harness-hub/harness-leaderboard
- Status: update to known (scores known; roster + new-harness results below are new). How read: HF API + curl raw README/CHANGELOG. Confidence: high.
- Roster verbatim: "Claude Code, Codex, Pi, OpenCode, Hermes Agent, mini-swe-agent, Kimi Code, Qwen Code, OpenClaw, DeepSeek Harness, Grok Build, fx, oh-my-pi, Antigravity CLI, Mistral Vibe, ZCode, Reasonix, Copilot CLI, Cline, OpenHands SDK, Oppi, Bionic, goose, MiniMax Code and Crush" (25 harnesses). Models verbatim: "GLM-5.3-Flash and DeepSeek-V4.1-Flash (low and high reasoning effort), Flint (default effort), Inkling 2 Mini (max effort) and Qwen4 35B-A3B (high effort)" + deprecated Ripple-65B-Preview. Benchmarks: "Terminal-Bench 2.1 and DeepSWE v1.1".
- v0.1.19 (2026-12-18) verbatim: "You can now compare 25 harnesses on five models." New-harness averages verbatim: "Bionic scored 52.4% at $0.096 per trial, goose 51.6% at $0.080, Crush 47.4% at $0.088 and MiniMax Code 44.8% at $0.122." v0.1.20 (2026-12-20) is current per README thumbnail "v0.1.20-033ecd7131cd".

### Arena Agent Leaderboard / LMArena Code Arena / Copilot Arena (capture-based)
- URLs: https://arena.ai/leaderboard/agent , https://arena.ai/leaderboard/code (curl: 403 Cloudflare "Just a moment... Enable JavaScript and cookies to continue" — exact text in Leads)
- Built-in browser capture q05 verbatim snippets: "Agent Arena Leaderboard: AI Agent Rankings & Benchmarks | Arena AI ... See which AI agents perform best on real coding, chat, and work tasks. Explore rankings, performance, and reliability based on 1.5M+ ..." and code board "1 Claude Fable 5.2 (Max) · 2 GPT-6.3 Astra (Max) · 3 Claude Opus 5.5 (Max)" (capture). These rows are MODEL+effort entries (agent variants), not a clean harness×model matrix in capture text — scope unclear: agent/harness track exists ("Agent Arena") but capture does not separate harness from model/router.
- Status: new (as standing arena). How read: built-in browser capture q05 + curl blocked. Confidence: low-medium. No Copilot Arena-specific board found in this lane's searches (capture q05/q06 mention Copilot only as TB harness row).

### PR Arena (merged-PR leaderboard)
- URL: https://prarena.ai/
- Publisher: PR Arena. Verbatim: "#1 GitHub Copilot coding agent 1,665,451 ready / 2,213,153 all PRs 95.8% Success Rate", "#2 OpenAI Codex 10,036,883 ready / 10,473,906 all PRs 91.2% Success Rate", "#3 Cursor Agents 1,895,910 ready / 2,453,625 all PRs 94.1% Success Rate", "#4 Devin 403,819 ready / 411,468 all PRs 68.2% Success Rate", "#6 Google Labs Jules 235,999 ready / 322,653 all PRs 83.4% Success Rate". Definitions verbatim: "Ready PRs: Non-draft pull requests that are ready for review and merging" / "Merged PRs: Pull requests that were successfully merged". Updated "December 22, 2026 06:30 UTC".
- CONFLICT with capture: built-in browser capture q05 snippet says "#1 OpenAI Codex 9,992,845 ready / 10,426,521 all PRs 91.2% Success Rate ready #2 Cursor Agents" — different counts/order from live curl page above (live page updated Dec 22). Record both; live curl is newer.
- Metric: observational PR outcomes (not a controlled task run). Same-model? No.
- Status: new. How read: curl raw HTML + built-in browser capture q05. Confidence: high for live page counts.

### Kilo Leaderboard / KiloBench
- URL: https://kilo.ai/leaderboard
- Publisher: Kilo Code. Verbatim: "Compare live model rankings from real Kilo Code usage." and "Official Kilo eval results on Terminal Bench 2.0 . Cost and token usage are averaged per complete benchmark attempt." KiloBench top verbatim: "1 GPT-6 Astra 79.3% $107.29", "2 GPT-5.6 Sol 76.2% $87.41", "4 DeepSeek V4.1 Flash 75.3% $2.58" (completion %, cost per attempt).
- SCOPE: scope unclear — KiloBench ranks MODELS inside Kilo harness (single scaffold), so out-of-scope for harness-vs-harness except as Kilo's own TB 2.0 submissions elsewhere. Usage leaderboards (tokens by agent role) are product usage, not benchmark scores. Include with scope note.
- Status: new. How read: curl raw HTML. Confidence: high.

### Dabl Club Rankings (aggregator dashboard)
- URL: https://dablclub.com/rankings
- Verbatim: "Hold the agent harness constant, swap only the model underneath, and score the result. Aggregated across 9 public benchmarks — CodingAgentBench, SWE-bench, Terminal-Bench, Chatbot Arena, Arena Agent, ixio runs, Stratix Cup — into one composite" and "● Live 45 agents 328 models Updated Jun 26, 2026". Top verbatim: "1 Grok 4.3 xAI Unknown 100.0 Excellent Arena Agent · 17.72", "3 Claude Opus 4.8 Anthropic 98.2 Excellent SWE-bench Verified · 88.6", "4 GPT-5.5 OpenAI 96.4 Excellent Terminal-Bench 2.0 · 84.7".
- SCOPE: aggregator (re-ranks source boards; harness-constant model ranking) — include as dashboard discovery, not a primary run.
- Status: new. How read: curl raw HTML. Confidence: medium.

### Agent Arena (Gorilla, Berkeley) — historical arena platform
- URL: https://gorilla.cs.berkeley.edu/blogs/14_agent_arena
- Verbatim: "Agent Arena allows users to choose from a combinations of tasks, LLM providers, frameworks, tools, etc and also vote on their performance." Frameworks named: "LangChain, LlamaIndex, CrewAI, Composio, and assistants provided by OpenAI and Anthropic". Tasks in blog examples are general (trip planning, finance), not coding-only. Treat as ancestor/platform, not current coding leaderboard.
- Status: new (historical). How read: curl raw HTML. Confidence: high.

### OpenHands Index (index.openhands.dev)
- URL: https://index.openhands.dev/home (linked from https://www.openhands.dev/ nav "Benchmarks" -> index.openhands.dev/home; /benchmarks on openhands.dev 404s)
- Curl raw HTML is a JS SPA shell (1.4MB, assets/index-*.js); leaderboard rows not readable via curl text. Existence + link verified; rows = lead.
- Status: new (lead). How read: curl raw HTML. Confidence: low.

### Vendor bench searches (Cline/Kilo/Roo/Goose/OpenCode own boards) — negative results
- No standalone "Cline Bench / Kilo Bench (harness-vs-harness) / Roo evals / Goose bench / OpenCode bench" leaderboard page found in this lane: vendor pages checked (cline.bot/docs roots, kilo.ai leaderboard above is models-in-Kilo, Roo Code GitHub repo page, goose-docs.ai, opencode.ai/docs) contain no multi-harness ranking table in curl text. GH searches for those phrases returned only unrelated/small repos (see Queries). K Prize: only CloudFront 403 at kprize.org ("ERROR: The request could not be satisfied. Request blocked."), no gh repo found — lead. Gosu: no coding-agent eval board found (gh hits unrelated); gosuslugi ≠ Gosu — lead. METR: metr.org homepage lists model-evaluation work ("Task-Completion Time Horizons...", "Measuring AI Ability to Complete Long Software Tasks") but no scaffold-comparison board URL found; /task-standard/ 404 — scope unclear/out for standing board.
- These are absence-of-findings within curl/gh reach, not proof of nonexistence.

### Tiny reproducible board (ttxs69 coding-agent-eval)
- URL: https://ttxs69.github.io/coding-agent-eval/ (redirects to blog.huisa.win/coding-agent-eval/ in curl)
- Verbatim rows: "claude-code glm-5.1 75% (CI 30–95%) 4 0 $0.59 186s 38287 2026-06-08T05:23:02Z", "codex MiniMax-M3 67% (CI 21–94%) 3 2 $0.38 84s 332113 (47% cached) 2026-06-20T09:36:16Z", "aider anthropic/claude-opus-4-7 33% (CI 6–79%) 3 0 $0.27 76s 13877 2026-06-20T14:04:13Z". Size: 3–4 tasks per row (tiny). Repo: ttxs69/coding-agent-eval (gh: "Public, reproducible benchmark of CLI coding agents (Claude Code, Codex, Aider) on SWE-bench Verified. Live leaderboard: https://ttxs69.github.io/coding-agent-eval/").
- Status: new (small). How read: curl raw HTML + gh. Confidence: high for quoted rows.


### TerminalFeed harness-gap dashboard (aggregator)
- URL: https://terminalfeed.io/harnesses
- Verbatim: "Every row is an upstream Terminal-Bench row with its 95% confidence interval. We do not re-run benchmarks" and "Note that the two revisions are not comparable: 4.0 is the current and much harder board, 2.1 is the older and largely saturated one." Harnesses listed: Claude Code, Codex, Terminus 2, Cursor CLI, Gemini CLI, Grok Build, mini-SWE-agent. Aggregator over TB (see TB entry for primary rows) — not a primary run.
- Status: new. How read: curl raw HTML + built-in browser capture q02 (capture describes page as "AI Coding Harness Leaderboards ... same-model ... gap column"). Confidence: medium.

### Factory "what is the best harness" test + Bito same-Opus test (capture leads)
- URLs (from built-in browser captures): https://factory.com/Articles (capture q06 snippet: "With Claude Opus 5.5, Droid scored 3.0 to 7.6 points higher than Cursor, OpenCode, Devin, and Claude Code. These are Factory-reported results") and https://bito.ai/blog/claude-code-vs-cursor-vs-codex-... (capture q09 snippet: "Claude Code (85.0% overall) and the Cursor/Grok Build CLI (83.7%) led. The Cursor/Grok Build IDE scored 79.3%").
- Vendor/self-run tests; primary pages not opened via curl in this lane — numbers above are capture snippets only, marked low confidence, for other lanes to verify at primary source.
- Status: new (leads). How read: built-in browser capture q06/q09 only. Confidence: low.

### Laude Institute boards (check)
- https://www.laude.org/ fetched (HTTP 200); Laude appears as TB co-host ("Hosted by Stanford / Harbor / Laude Institute") and TB 4.1 component credit in Artificial Analysis index ("Terminal-Bench 4.1 ... By Laude Institute"). No separate Laude leaderboard URL found beyond tbench.ai/Harbor Hub in this lane.
- Status: update to known (via TB entry). How read: curl raw HTML. Confidence: medium.

## (a) Leads found but could not open (exact errors)
- https://arena.ai/leaderboard/code and https://www.lmarena.ai/leaderboard/code — curl 403, body text "Just a moment... Enable JavaScript and cookies to continue" (Cloudflare). Arena rows above come from built-in browser capture q05 only.
- https://www.exgentic.com/ — curl 403 redirect to https://www.atom.com/name/Exgentic ("Just a moment..."); canonical board is https://www.exgentic.ai/ (entry above).
- https://harness-bench.com/ and https://harness-bench.ai/ — curl 000 (no response). Harness-Bench content instead via HF Space benchmarkKalmantic/harness-bench-leaderboard + capture q01 snippet ("Harness Bench: Measuring Harness Effects in Realistic Agent Workflows — A benchmark for measuring model-harness configuration effects across 300 sandboxed agent tasks" — built-in browser capture).
- https://www.liveswebench.com/ — curl 000 FAIL. https://live-swe-bench.github.io/ — HTTP 404. https://livebench.github.io/liveswebench/ — GitHub Pages "Page not found · GitHub Pages 404". LiveSWEBench agent column unknown.
- https://multi-swe-bench.github.io — HTTP 200 but 992-byte JS shell; leaderboard rows unread via curl (README agent frameworks quoted instead).
- https://index.openhands.dev/home — HTTP 200 JS SPA (1,439,531 bytes); rows unread via curl. /benchmarks on openhands.dev returns 404 page ("404 Page Not Found The page you are looking for doesn't exist or has been moved").
- https://kprize.org/ — HTTP 403 CloudFront: "ERROR: The request could not be satisfied. Request blocked. We can't connect to the server for this app or website at this time." No gh repo found for K Prize.
- https://metr.org/task-standard/ — HTTP 404 "404 Page not found". No METR scaffold board URL found via homepage/gh.
- https://scale.com/leaderboard/swe-bench-pro — redirects to labs.scale.com/...404 in text form; working URL is https://labs.scale.com/leaderboard/swe_bench_pro (entry above).
- https://www.codeclash.ai/ — curl 000 FAIL; apex https://codeclash.ai/ works (entry above).
- SWE-Agent-Arena live standings, Qwen3.6 HF ranking rows, Artificial Analysis per-harness table, BenchLM AA rows — JS-rendered; curl text contains headings/components only. See entries.
- Gosu evals — no coding-agent board found (gh "gosu benchmark" hits unrelated, e.g. gosuslugi_benchmark). Recorded as not found, not as nonexistent.

## (b) Search queries / APIs used (do not repeat)
- curl raw HTML/APIs: tbench.ai (?version=*, /benchmarks, JS chunk 3-tghtogtxwk2.js, Supabase leaderboard-read POST), swebench.com (homepage embedded leaderboard-data JSON + /verified|lite|multilingual|multimodal|original.html + js/mainResults.js), hal.cs.princeton.edu (/, /swebench_verified_mini, /usaco, /corebench_hard), labs.scale.com/leaderboard/swe_bench_pro, codeclash.ai, frontierharness.org (/leaderboard/eval-data.json, /leaderboard/board.html, arena.frontierharness.org/data/lite.json + submissions.json + src/lite.js + src/app.js), swe-rebench.com, vals.ai/benchmarks/harness-benchmark, openbench.run/openbench/, artificialanalysis.ai/agents/coding-agents, benchlm.ai, skillsbench.ai/leaderboard, codercup.ai, prarena.ai, kilo.ai/leaderboard, dablclub.com/rankings, exgentic.ai (via exgentic.github.io), testdino.com/blog/harness-overhead-benchmark, amazon-science.github.io/SWE-PolyBench/, github.com/multi-swe-bench README raw, openai.com/index/swe-lancer/, swelancer.github.io/leaderboard/ + raw results.csv, gorilla.cs.berkeley.edu/blogs/14_agent_arena.
- Hugging Face Spaces API: https://huggingface.co/api/spaces?search=<term>&limit=100 for terms leaderboard, harness, "coding agent", "agent arena", swe, terminal (swe/terminal mostly noise); per-Space /tree/main?recursive=true + /raw/main/<file> for red-hat-emerging-technologies/coding-agent-leaderboard (results.csv, README), kuepker/qwen36-harness-leaderboard (index.html), benchmarkKalmantic/harness-bench-leaderboard (index.html), SWE-Arena/SWE-Agent-Arena (README), harness-hub/harness-leaderboard (README, CHANGELOG).
- gh: `gh search repos --topic leaderboard coding-agent`, `--topic leaderboard harness`, "coding agent leaderboard", "harness benchmark", "agent arena coding", "SWE-PolyBench", "SWE-Lancer", "LiveSWEBench", "Exgentic", "harness-bench", "openhands index leaderboard", "lmarena code arena leaderboard", plus targeted "cline benchmark leaderboard" / "kilo code benchmark" / "goose benchmark agent" / "K Prize coding agent" / "Gosu eval coding agent" / "METR task standard scaffold".
- Built-in browser captures read: captures/q01.txt (coding agent harness benchmark), q02 (harness leaderboard coding agents), q03 (claude code vs codex vs gemini cli benchmark), q04 ("same model" different harness), q05 (coding agent arena leaderboard), q06 (terminal-bench agents comparison), q07 (opencode vs claude code benchmark), q08 (aider vs claude code benchmark), q09 (cursor vs claude code vs codex benchmark results), q10 (agent scaffold comparison swe-bench), q11 ("coding agents" compared tested tasks pass rate 2026), q12 (coding agent benchmark cost per task harness). Captures/INDEX.txt re-checked at end (q01–q12, no walls).
- Known-list source: ../omp-benchmarks/report-final.md §§2,6,7 read in full at start.

