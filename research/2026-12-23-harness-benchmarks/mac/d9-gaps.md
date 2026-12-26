# D9 gaps lane — opening MERGE gaps.md leads + uncited captures
Read date start: 2026-12-23 (curl/gh/capture). Format per prompts/common.md / lane prompt.
Status: in progress — entries appended as opened.

### HarnessRouter — Care Prep benchmark (Codex / Claude Code / Hermes, 8 configurations)
- URL (primary): https://harnessrouter.ai/benchmarks (title "Agent Harness Benchmark: Codex vs Claude Code vs Hermes | HarnessRouter"); linked from RyanAlberts/best-of-Agent-Harnesses README (gaps G83). No copy traced.
- Publisher / date: HarnessRouter; "Published 2026-08-10" (page text). Read 2026-12-23 via curl raw HTML.
- Harnesses compared: Codex, Claude Code, Hermes across four models (gpt-5.2, gpt-5.5, claude-sonnet-4.6, claude-opus-4.8); 8 configurations in table (Hermes·claude-sonnet-4.6 "no completed runs", not plotted). Same-model comparison? yes (slices: gpt-5.2 Hermes 0.47 vs Codex 0.72 credits; gpt-5.5 Hermes 40.7 vs Codex 59.7; claude-sonnet-4.6 Hermes 39.6 vs Claude Code 83.5; claude-opus-4.8 Hermes 150 vs Claude Code 223).
- Task set and size: one controlled "Care Prep" task; "Quality against cost, 5 runs each". Metric: credits (cost), latency, strict grounding pass rate (schema compliance, exact supplied facts, evidence-reference validity, required human-review flag).
- Headline result, raw lines quoted: "≈ 475× cost range. One controlled task on Codex, Claude Code, and Hermes across four models. Cost ran from 0.47 to 223 credits; strict grounding from 0% to 67%." / "1.5× to 2.1× The harness alone. With the model held constant, switching only the harness moved cost by 1.5× to 2.1× and latency by up to 1.95×."
- Tier: A (same-model harness slices reported; overall table is B-shaped, slices are A — entered A with note, 1-task size marked)
- Publisher sells a contestant: yes (HarnessRouter unified interface for agent harnesses; Hermes is a contestant — sold/routed by publisher)
- Status: new (gaps G83, never opened before); how read: curl raw HTML; confidence: high for table/quotes, medium for grounding-by-cell (per-cell grounding % is in chart, not text table — not inferred)

### TLE Labs cross-review — AI code review benchmark: Codex vs Claude Code vs Antigravity
- URL (primary): https://cross-review.tlelabs.com/benchmark (redirect /benchmark/); via built-in browser capture q48 p2#8. GitHub link on page (v11.1.0).
- Publisher / date: TLE Labs (Thorn Le); "Pre-registered October 26, 2026", "Runs from October 20 to 26, 2026". Read 2026-12-23 via curl raw HTML.
- Harnesses compared: OpenAI Codex (GPT-6 Astra), Claude Code (Claude Opus 5.5), Google Antigravity (Gemini 4 Argon); effort high. Same-model? no.
- Task set and size: "the same 168 pull requests" (144 planted, 24 real bugs) × 3 runs each = 1,512 review runs; plus 320 fix loops. Metric: severity-weighted F1/recall/precision, false-alarm rate on correct PRs, median run time; blind grading by panel of 3 models + Claude Code auditor.
- Headline result, raw lines quoted: "We gave the same 168 pull requests to OpenAI Codex (GPT-6 Astra), Claude Code (Claude Opus 5.5) and Google Antigravity (Gemini 4 Argon), three times each, and graded every finding blind." / "Antigravity beats Codex (p = 0.022). Antigravity and Claude Code tie (p = 0.098), and so do Claude Code and Codex (p = 0.213)." Table: "Antigravity Gemini 4 Argon 0.780 … 0.707 … 0.871 … 5.2% 325 s Claude Code Claude Opus 5.5 0.732 … 0.892 … 0.620 … 20.7% 141 s Codex GPT-6 Astra 0.707 … 0.916 … 0.576 … 47.8% 179 s" (F1 / Recall / Precision / False alarms / Median).
- Tier: B (agent+model pairs, confounded; code-review task, not code-generation)
- Publisher sells a contestant: no (cross-review is the benchmark tool; none of Codex/Claude Code/Antigravity is TLE's product per page text — mark no)
- Status: new (from uncited capture q48; not in inventory — grep cross-review/tlelabs = 0); how read: curl raw HTML + built-in browser capture q48; confidence: high


### Anton Shubin — Claude Code vs Antigravity vs Codex on 10 real GitHub issues (tasks per $200 plan)
- URL (primary): https://antonshubin.com/blog/claude-code-vs-antigravity-vs-codex (title "Claude Code vs Antigravity vs Codex: tasks per $200"); companion capacity post https://antonshubin.com/blog/claude-codex-antigravity-200-plans ("Claude vs Codex vs Antigravity: what a $200 plan buys", 22 Dec 2026). Via built-in browser capture q48 p2#10.
- Publisher / date: Anton Shubin; 15 December 2026 (10-issue test). Read 2026-12-23 via curl raw HTML.
- Harnesses compared: Claude Code, Antigravity, Codex; six models total (Opus 5.5, Neon, Hydrogen, Carbon on the first two; Astra on Codex). Same-model? no.
- Task set and size: "ten open issues from six of my public repositories" × 6 configurations, 1 run each ("All 60 runs passed all three gates within three rounds"); gates = checks + test-revert + two blind AI reviewers (Gemini 4 Carbon High, Claude Fable 5.2 High, anonymised, score 1-10). Metric: cost per finished task at API list price, blind reviewer score, projected tasks per $200 weekly plan.
- Headline result, raw lines quoted: "Six models, ten real GitHub issues, two AI reviewers. How many finished tasks each $200 plan buys on Claude Code, Antigravity and Codex, with raw data." / "Neon got the best blind score, 7.22 out of 10, averaged over both reviewers. Against Opus it won five tasks and lost five" / "A $200 plan buys about the same amount of finished work on Claude Code with Opus 5.5 (medium) as on Antigravity with Neon (medium): 8,340 and a projected 7,416 tasks a month" / "$1.28 with Opus 5.5, $1.25 with Gemini 4 Neon and $2.51 with GPT-6.3 Astra, its own subagents included" (per finished task).
- Tier: B (agent+model pairs, confounded; tiny 10-task personal test — size marked)
- Publisher sells a contestant: no
- Status: new (from uncited capture q48; grep antonshubin in inventory = 0); how read: curl raw HTML + capture q48; confidence: high

### Agentastic.dev — "How to Actually Compare AI Coding Agents" (negative / no own run)
- URL: https://www.agentastic.dev/blog/comparing-coding-agents (17 Jun 2026 per capture q46; blog index lists "How to Compare AI Coding Agents", Jun 17, 2026). Via built-in browser capture q46 p1#1.
- Publisher / date: Agentastic.dev (Adel Ahmadyan); Jun 2026. Read 2026-12-23 via curl raw HTML (HTTP 200, 111,381 B).
- Harnesses compared: none scored — qualitative archetype table (Claude Code, Codex, Poolside, Gemini, Antigravity, OpenCode, Aider, Cline, Kiro, Rovo Dev, Qoder CLI, Warp, Junie, etc.). No task set, no runs, no metric.
- Headline result: no results line naming ≥2 agents with numbers; verbatim thesis: "They measure the model, not the harness." and "The standard way to compare agents is a leaderboard — SWE-bench, a terminal benchmark, a number next to each name. It's the wrong tool for this decision"
- Tier: X (opinion/guide, not a test — recorded as negative so D9 does not re-open; scope unclear note not counted)
- Publisher sells a contestant: yes (Agentastic multi-agent IDE supports 55 agent definitions, incl. contestants) — but no trial run, so not counted
- Status: new as negative; how read: curl raw HTML + capture q46; confidence: high


### SWE-RPG / Unified Issue Resolution — arXiv:2608.09072 (Claude Code / Codex / OpenCode × 6 backends)
- URL (primary): https://arxiv.org/abs/2608.09072 ; also https://arxiv.org/abs/2608.09072v1. Gaps G44: snippet-only in d2b, no results line verified.
- Publisher / date: Zhou et al. (14 authors); submitted 10 Aug 2026 (v1). Read 2026-12-23 via curl arXiv abs (HTTP 200).
- Harnesses compared: "We evaluate 3 coding agents, including Claude Code, Codex, and OpenCode, with 6 large language model backends, including Claude-Sonnet-5 and GPT-5.6-Terra." Same-model? no (matrix, backends varied — confounded pairs plus possible same-model slices in full text, not in abstract).
- Task set and size: SWE-RPG "comprises 163 tasks from 31 Python and Java repositories, including 113 bug fixes and 50 feature additions" × agents×backends (runs/task not in abstract). Metric: executable patch evaluation + requirement-clarification / implementation-planning ground-truth diagnosis; resolved rate.
- Headline result, raw lines quoted: "Results show that the evaluated popular coding agents still struggle to implement user requests in existing repositories, achieving an average resolved rate of only 31.5% on SWE-RPG." / "Intermediate-GT diagnosis further identifies implicit requirement recovery as the main bottleneck, accounting for 24.5%--46.0% of agent runs."
- Tier: B (agent+model pairs; abstract gives no per-agent table — per-agent numbers NOT inferred)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence: high for abstract numbers, low for per-agent split (full text not read — abstract only, marked)

### Vision2Web — arXiv:2603.26648 (correct ID; gaps G43 printed 2603.26648 in lane, 2603.26672 is unrelated maths paper)
- URL (primary): https://arxiv.org/abs/2603.26648 (v3, last revised 20 Jul 2026). https://arxiv.org/abs/2603.26672 resolves to "sup x inf Inequality on manifolds of dimension 5" — wrong-ID trap recorded.
- Publisher / date: He et al. (7 authors); submitted 27 Mar 2026, v3 20 Jul 2026. Read 2026-12-23 via curl arXiv abs.
- Harnesses compared: "multiple visual language models instantiated under different coding-agent frameworks" — frameworks/models not named in abstract. Same-model? unknown from abstract.
- Task set and size: "comprises a total of 193 tasks across 16 categories, with 918 prototype images and 1,255 test cases"; levels static UI-to-code → interactive multi-page → long-horizon full-stack. Metric: GUI-agent verifier + VLM judge.
- Headline result, raw line quoted: "We evaluate multiple visual language models instantiated under different coding-agent frameworks, revealing substantial performance gaps at all task levels, with state-of-the-art models still struggling on full-stack development." (No numeric per-framework line in abstract — none inferred.)
- Tier: B-scope unclear (framework comparison claimed, names/scores only in full text — entered scope-unclear, do not count as verified ≥2 named agents from abstract alone)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence: medium (abstract names no framework)

### Evidence-Retention Benchmark / Testing Context Compression — arXiv:2612.22551
- URL (primary): https://arxiv.org/abs/2612.22551. Gaps G95 lead only.
- Publisher / date: Sokolov (single author); submitted 14 Dec 2026. Read 2026-12-23 via curl arXiv abs.
- Harnesses compared: compressors (marker-based filters, record-aware preservation, positional truncation, "no method kept more than about two thirds") used by "agent command-line tools" answering in one turn; CLI agent names not in abstract. Same-model? unknown from abstract.
- Task set and size: cases "from short documents to long public records of a coding agent at work", each with gold evidence set; second batch under two model tiers. Runs/task not in abstract. Metric: share of evidence kept at matched savings, lexical + blind LM judges + human sample.
- Headline result, raw lines quoted: "At the same savings the share of evidence kept ran from none to all of it, and which method kept most depended on where the evidence sat" / "no method kept more than about two thirds of the facts spread through prose"
- Tier: F (component ablation — compression methods inside agent CLIs; scope unclear, entered as F lead)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence: medium

### How Do AI Agents Waste Your Money? — arXiv:2611.07238
- URL (primary): https://arxiv.org/abs/2611.07238. Gaps G40: no named harness pair in abstract.
- Publisher / date: Zeng et al. (11 authors); submitted 4 Nov 2026. Read 2026-12-23 via curl arXiv abs.
- Harnesses compared: "heterogeneous agent systems" / "different harnesses can introduce distinct sources of inefficiency even under the same model and task" — harness names not in abstract. Same-model claim in abstract sentence quoted below.
- Task set and size: "two distinct agent benchmarks" (unnamed in abstract); online pruning removes spans and resumes. Metric: removable-token share, task performance preserved.
- Headline result, raw lines quoted: "In online pruning experiments, we remove 41-46% of the model's reasoning while largely preserving task performance across two distinct agent benchmarks." / "different harnesses can introduce distinct sources of inefficiency even under the same model and task."
- Tier: D/F boundary — entered D (token-waste overhead) with note: no ≥2 named harness results line in abstract, so not counted as verified harness comparison from abstract alone.
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence: medium (abstract-level)

### GenericAgent — arXiv:2604.17091 (full-text check requested in G39)
- URL (primary): https://arxiv.org/abs/2604.17091 (V1.0, submitted 18 Apr 2026). Read 2026-12-23 via curl arXiv abs.
- Harnesses compared: GenericAgent vs unnamed "leading agent systems" in abstract. Same-model? unknown.
- Headline result, raw line quoted: "Across task completion, tool use efficiency, memory effectiveness, self-evolution, and web browsing, GA consistently outperforms leading agent systems while using significantly fewer tokens and interactions" (no numbers, no named rivals in abstract).
- Tier: E-adjacent / not counted (single-system paper, abstract names no compared system — recorded as checked-negative at abstract level; full-text tables would be needed to upgrade)
- Publisher sells a contestant: yes (authors' own GenericAgent) — noted, no entry counted
- Status: new as checked lead; how read: curl arXiv abs; confidence: high that abstract alone does not qualify

### EvoHarnessBench — arXiv:2609.04280
- URL (primary): https://arxiv.org/abs/2609.04280 (v3, revised 26 Sep 2026). Gaps G41.
- Publisher / date: Ke et al. (12 authors); submitted 3 Sep 2026. Read 2026-12-23 via curl arXiv abs.
- Harnesses compared: harness evolution axes (tools/skills/agents), not named product harnesses in abstract; "62 agents" are harness-supplied specialist agents inside streams. Same-model? n/a from abstract.
- Task set and size: "17 multi-stage harness streams … comprising 802 tasks, 520 tools, 42 skills, and 62 agents". Metric: deployment retention + self-evolving adaptation under harness expansion.
- Headline result, raw lines quoted: "harness expansion alone can degrade performance on previously solved tasks, producing harness-induced fo[rgetting…]" (abstract truncated in capture at that phrase — no number inferred).
- Tier: F (harness-evolution ablation, scope unclear; no ≥2 named product harnesses in abstract — lead only)
- Publisher sells a contestant: no
- Status: new as lead; how read: curl arXiv abs; confidence: medium

### Agentic Harness for Real-World Compilers (llvm-harness / llvm-bench) — arXiv:2603.20075
- URL (primary): https://arxiv.org/abs/2603.20075 (v2, revised 31 Jul 2026). Gaps G42.
- Publisher / date: Zheng et al. (5 authors); submitted 20 Mar 2026. Read 2026-12-23 via curl arXiv abs.
- Harnesses compared: "state-of-the-art agent" (unnamed in abstract) vs llvm-harness-enhanced vs llvm-autofix-mini; five frontier models evaluated. Same-model slices claimed.
- Task set and size: "a benchmark llvm-bench of 334 reproducible LLVM middle-end bugs". Metric: bug-fix rate.
- Headline result, raw lines quoted: "With llvm-harness' enhancement, their performance improves by 62%." / "Our specialized mini agent llvm-autofix-mini further outperforms the llvm-harness-enhanced state-of-the-art by 22%."
- Tier: F (component/specialised-harness ablation inside compiler domain; scope unclear — baseline agent unnamed in abstract)
- Publisher sells a contestant: yes (authors' llvm-harness / llvm-autofix-mini)
- Status: new as lead; how read: curl arXiv abs; confidence: medium

### Correct but Unsafe (CUDA kernels) — arXiv:2612.06798 and PQCImplement-Bench — arXiv:2612.03088 (G95 pair, abstract-checked)
- URLs: https://arxiv.org/abs/2612.06798 ; https://arxiv.org/abs/2612.03088. Read 2026-12-23 via curl arXiv abs.
- CUDA: "eight frontier and open-weight models, two public benchmarks, a production agentic framework, and agentic optimization loops"; headline: "about one in seventeen test-passing kernels reads out of bounds, reads uninitialized memory, or has a data race" / "checking safety in every round … cuts GPT-6 Sol's unsafe final kernels from 17 to 2 of 157, at a 14% speed cost". Harnesses unnamed in abstract → Tier F/scope-unclear lead, models-in-framework.
- PQC: "15 tasks derived from 14 pull requests across nine repositories and seven programming languages"; all in OpenHands: "We evaluate three models, GPT-6.1-Sol, Kimi K3.1 Pro, and GLM-5.3-FlashX in OpenHands." Headline: "GPT-6.1-Sol reaches a mean pass rate of 29.0% on the validation vectors and 18.9% on repository tests. With the interface specification added, the pass rate for GPT-6.1-Sol rises to 100%, while Kimi K3.1 Pro reaches 55.8% and GLM-5.3-FlashX 6.7%." Single harness (OpenHands) → out of scope as harness comparison (model board inside one harness); recorded as checked-negative for harness counting.
- Publishers sell contestant: no (CUDA/PQC authors; frameworks are subjects)
- Status: new as leads/negative; confidence: high for PQC single-harness exclusion, medium for CUDA (abstract-level)

### OpenReview trio — ClawBenchPro (sYCTp3rsDS) / Harness² (MUAJguyvAD) / Same Skill, Different Harness (IAB215bk9YPA) — could not open
- URLs: https://openreview.net/forum?id=sYCTp3rsDS ; https://openreview.net/forum?id=MUAJguyvAD ; https://openreview.net/forum?id=IAB215bk9YPA
- Exact errors (2026-12-23): forum pages redirect to https://openreview.net/challenge?redirect=%2Fforum%3Fid%3D… "Verifying your browser" (HTTP 200, 4,787 B, no paper text); API https://api2.openreview.net/notes?forum=… → HTTP 403 `{"name":"ChallengeRequiredError","message":"Challenge verification required (2026-12-22-9819542)","status":403,…}` (reqIds 9819542 / 9819559 / 9819591 per note). Not bypassed per rules. No title/abstract beyond gaps.md titles; no entry counted. → leads section.

### Prompt-Induced Waste (2608.01347) + Edit-Dependency (2611.29242) — update to known F entries
- URLs: https://arxiv.org/abs/2608.01347 (v6, revised 10 Sep 2026); https://arxiv.org/abs/2611.29242 (v2, revised 18 Dec 2026). Both already in inventory (6 hits each) as F leads with no abstract numbers — D9 abstract read CONFIRMS inventory note.
- Prompt-Induced Waste abstract quoted: "Controlled experiments show that prompt wording can change reasoning and verification behavior without changing the task" — no numeric harness pair in abstract. Edit-Dependency: "deepseek-v4-flash runs on DeepSWE and SWE-bench Verified, supplemented by Qwen3.8-Flash cases on FeatureBench" — single-model trajectory study, prompt intervention only.
- Status: update to known (abstract-checked 2026-12-23 via curl; full-text numbers still unread — do not upgrade tier from abstract)


### Toolport — BENCHMARK.md (MCP token overhead: Claude Code / Codex / OpenCode 1.x vs 2.x)
- URL (primary): https://github.com/btsouth/toolport/blob/main/BENCHMARK.md (repo btsouth/toolport). Via built-in browser capture q53 p1#5.
- Publisher / date: Toolport (btsouth); sections dated 2026-11-24 (result shaping) and 2026-10-18 (REA). Read 2026-12-23 via gh raw contents API.
- Harnesses compared: Claude Code 2.1.331 (Sonnet) / 2.1.286 (Sonnet 5.5), Codex 0.172.0 (gpt-6.2-sol, low) / GPT-5.5 harness, OpenCode 1.19.3 and 2.0.32 (DeepSeek V4.1 Flash), Cursor named for Auto-mode behaviour. Treatments: Direct MCP vs Toolport search/shaping/code-mode. Same-model? no across clients (each client its own model); within-client tool on/off is the controlled slice.
- Task set and size: (1) two mock-tracker tasks, 3 runs/cell, "36 of 36 solved"; (2) REA: two x86-64 crackmes ×5 runs/setup, graded by running binary. Metric: mean total input tokens incl. cache, startup tokens, cost/task, median time.
- Headline result, raw lines quoted: "Two deterministic mock-tracker tasks, 3 runs per cell, 36 of 36 solved." / "| Task 1: 145 KB result | Claude Code | 51,312 | 208,157 | 34,404 | -33% |" / "| Task 2: 8-way fan-out | Claude Code | 79,405 | 53,609 | 32,348 | -59% |" / "In OpenCode 1.19.3, Toolport used 6.1x fewer input tokens, cost 4.4x less and finished 3.2x faster, with every task solved both ways."
- Tier: D (overhead only — tokens/cost/time at solved-or-equal accuracy; within-client slices are tool ablations, cross-client rows confounded)
- Publisher sells a contestant: yes (Toolport MCP gateway is the treatment; clients are third-party)
- Status: new (from uncited capture q53; grep toolport in inventory = 0); how read: gh raw BENCHMARK.md + capture q53; confidence: high

### CDeZT/agent-benchmark-lab — evidence-backed coding-agent benchmark lab (Tier E)
- URL (primary): https://github.com/CDeZT/agent-benchmark-lab (description "Evidence-backed benchmark lab for coding-agent harness and model combinations", 0 stars, pushed 2026-07-13). Via built-in browser capture q53 p1#10.
- Publisher / date: CDeZT; pushed_at 2026-07-13T11:24:59Z (gh API). Read 2026-12-23 via gh API + raw README.
- Harnesses compared (tool supports): "Which of Claude Code, opencode, Codex, Aider, Antigravity CLI, MimoCode, Grok, or another CLI works best with the model each tool is currently configured to use?" — current-config (confounded) mode; explicit --model override documented as advanced.
- Task set: "11 local comparative tasks spanning expert to easy" + separate official SWE-bench / Terminal-Bench tracks; "balanced-v1 decision index: 55% local verified-normalized score + 45% official SWE resolution rate".
- Headline result: NO published cross-harness results table found in README (tool + method only; numbers would be in local dashboard/suite artifacts). Verbatim scope line quoted above; no score inferred.
- Tier: E (tool with no published results — list, do not count)
- Publisher sells a contestant: no
- Status: new (Tier E); how read: gh API/raw README + capture q53; confidence: high for E classification

### LangChain — Improving Deep Agents with harness engineering (single-harness F, opened G93)
- URL (primary): https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering (17 Feb 2026). Via built-in browser capture q29 p2#2 (snippet "Top 30 to Top 5 on Terminal [Bench]").
- Publisher / date: LangChain (Vivek Trivedy byline in page text); Feb 17, 2026. Read 2026-12-23 via curl raw HTML (HTTP 200).
- Harnesses compared: one harness (Deep Agents / LangChain agent) iterated; model GPT-5.2-Codex. Other harnesses appear only as leaderboard context. Same-model? yes within own harness iterations.
- Task set and size: Terminal-Bench 2.0 (board tasks; runs not stated in fetched text excerpt). Metric: Terminal-Bench score %.
- Headline result, raw lines quoted: "Our coding agent went from Top 30 to Top 5 on Terminal Bench 2.0 . We only changed the harness." / "We start with a default prompt and standard tools+middleware. This scores 52.8% with GPT-5.2-Codex." / "Running only at xhigh scored poorly at 53.9% due to agent timeouts compared to 63.6% at high" / "pushed the score to 66.5%"
- Tier: F (component ablation inside one harness; scope unclear as ≥2-harness comparison — entered F, not counted as cross-harness)
- Publisher sells a contestant: yes (Deep Agents is LangChain's product)
- Status: new (G93 resolved: post opened, classified F); how read: curl raw HTML + capture q29; confidence: high

### FrontierSWE (Proximal Labs) — single-scaffold(?) model board, v1 17 tasks → current 34 tasks (G91 resolved as board, not harness comparison)
- URL (primary): https://www.frontierswe.com (leaderboard; v1 at /v1); repo https://github.com/Proximal-Labs/frontier-swe ("FrontierSWE is an ultra long-horizon coding agent benchmark…"). Via built-in browser capture q27 p1#2 ("frontierSWE has just released and it is proximal's ultra-long-horizon coding benchmark with 17 tasks with a 20-hour-per-task").
- Publisher / date: Proximal (Proximal Labs); blog April 2026 (v1, 17 tasks); current board undated in fetched text. Read 2026-12-23 via curl raw HTML + gh repo search (gh search repos "frontierSWE" → Proximal-Labs/frontier-swe first hit).
- Harnesses compared: all rows carry scaffold "proximus" — models vary (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Neon, Muse Wonder, GLM-5.3, Grok 4.7, Kimi K3…), harness does not. Same-model? no — same-harness model board.
- Task set and size: current "Scores across all 34 tasks. Each model runs 5 trials per task with a 20-hour budget." (v1 was 17 tasks per capture/blog). Metric: normalised score % ± , avg cost, time.
- Headline result, raw lines quoted: "1 Claude Fable 5.2 proximus 69.9 % ± 8.6 $168.78 16.4h 2 GPT-6 Astra proximus 65.5 % ± 8.9 $1029.65 12.1h 3 Gemini 4 Neon proximus 62.4 % ± 8.4 $96.13 12.6h"
- Tier: OUT-OF-SCOPE as harness comparison (models inside one fixed scaffold "proximus", like Aider polyglot board) — recorded as checked-negative; if a separate agent track exists it was not in fetched homepage text. Scope note preserved so synthesis can reclassify if track found.
- Publisher sells a contestant: yes (Proximal's proximus is the sole scaffold)
- Status: new as negative/opened lead (G91); how read: curl raw HTML + gh + capture q27; confidence: high for homepage rows

### Pillar Security — Best AI Coding Agent Security Tools for the Enterprise (2026) (buyer comparison, no scored trial)
- URL (primary): https://pillar.security/blog/best-ai-coding-agent-security-tools-for-the-enterprise-2026 (guessed no-year slug 404; correct -2026 slug found on /blog index). Via built-in browser capture q31 p1#2 (13 tools snippet).
- Publisher / date: Pillar Security; Oct 2, 2026 (capture date; page is buyer's guide). Read 2026-12-23 via curl raw HTML (HTTP 200, 39,659 chars text).
- Harnesses compared: security tools for Claude Code/Cursor/Codex/Gemini CLI/OpenCode (tools compared: Pillar, Palo Alto Networks Koi, Noma, CrowdStrike Falcon, Microsoft Defender, + others in 13-tool list). No controlled task trial, no scores. Metric: none (posture/pre-action feature comparison).
- Headline result, raw line quoted: "It parses the configuration of Claude Code, Cursor, Gemini CLI, Codex CLI and OpenCode, enforces pre-action controls on Claude Code, Codex CLI and Cursor" (product capability, Pillar's own). No ≥2-agent results line with numbers.
- Tier: X (buyer feature comparison, not a benchmark — G94 resolved as opened-negative)
- Publisher sells a contestant: yes (Pillar is a listed tool)
- Status: new as negative; how read: curl raw HTML + capture q31; confidence: high

### DX (getdx) — Measuring AI code assistants and agents (gated whitepaper, G53 recheck)
- URL: https://getdx.com/research/measuring-ai-code-assistants-and-agents/ — HTTP 200 landing (13,818 chars text). Only customer anecdotes on open page: "within several months, achieved a 16% increase in throughput" (unnamed deployment, not a harness trial). Whitepaper gated ("Read whitepaper →", sign-in/demo). No ≥2-harness table opened. Tier X/E lead remains: whitepaper numbers unopened (exact: landing page text only, no table). Status: update to known gaps G53 (re-fetched 2026-12-23, still gated). Confidence high that open page has no trial.

### Simon Shine — Benchmarking Claude Code vs OpenCode on AutoAgents (update to known, primary now read)
- URL (primary): https://simonshine.dk/articles/autoagents-claude-vs-opencode/ (Feb 22, 2026). Gaps G11: homepage was curl 000 in d1b; D9 homepage now HTTP 200 (23,693 B) and article opened (HTTP 200, 32,240 B). Inventory already has Shine entry via D4 article route — this is update-to-known with primary quotes.
- Publisher / date: Simon Shine; Feb 22, 2026, 10 min read. Read 2026-12-23 via curl raw HTML.
- Harnesses compared: Claude Code vs OpenCode implementing AutoAgents support (Z.ai backend mentioned). Same-model? not stated in fetched excerpts — do not assume.
- Task set and size: single implementation task (extend AutoAgents), qualitative diff review. No numeric pass-rate table in fetched text.
- Headline result, raw lines quoted: "Claude was quite a lot faster, both in terms of planning, linear execution, and splitting the task into parallel subtasks." / "the OpenCode version has a cleaner builder integration (passes through more builder fields like base_url and top_p )" (no % headline; qualitative).
- Tier: B (agent+model, 1-task qualitative — size marked; if inventory tier differs, this primary quote stands)
- Publisher sells a contestant: no
- Status: update to known; how read: curl raw HTML; confidence: high for quotes, low for model sameness (unstated)


### Builder.io — OpenCode vs Claude Code (G7 primary now quoted directly; update to known)
- URL (primary): https://www.builder.io/blog/opencode-vs-claude-code (12 Jan 2026, Alice Moore byline in page text). Inventory Builder entry already cites this URL + Nimbalyst copies; D9 re-fetched primary via curl --compressed (HTTP 200, 73,555 B; first python fetch without decompression returned binary garbage — decoder issue, not a wall).
- Harnesses: Claude Code vs OpenCode, same-model gauntlet per inventory; D9 text confirms tasks/eval: "Evaluation : Task completion, time, permission prompts, diff quality, and failure recovery".
- Task set: 4 tasks — cross-file rename, bug fix, refactor, test writing (prompts quoted in work/D9/builder2.txt). 1 run each.
- Headline result, raw lines quoted: "Cross-file rename Code renamed, comments preserved (3m 6s) Everything renamed (3m 13s) Depends Bug fix Correct fix (41s) Correct fix (40s) Tie Refactor Clean refactor (2m 10s) Refactor + fixed unrelated type error (3m 16s) Tie Test writing 73 tests (3m 12s) 94 tests (9m 11s) OpenCode Total time 9m 9s 16m 20s Claude Code" / "Here's the takeaway: Claude Code is built for speed. OpenCode is built for thoroughness."
- Status: update to known (primary quoted; Nimbalyst attribution in inventory can now trace to this primary — Shine post independently links "builder.io's OpenCode vs. Claude Code" with same takeaway, corroboration). Tier per inventory (A). Confidence high.

### Synsun (dev.to) — Copilot vs Cursor vs Windsurf, two weeks on one Next.js codebase (q45 lead resolved, weak)
- URL (primary): https://dev.to/synsun/github-copilot-vs-cursor-vs-windsurf-which-ai-coding-assistant-actually-makes-you-faster-in-2026-4db3 (canonical blog.rebalai.com/en/2026/03/09/…). Found via dev.to API articles?username=synsun (capture q45 truncated slug "i-benchmarked-ai-coding-assis…" / guessed slugs 404). Published 2026-03-09T20:45:52Z.
- Harnesses: GitHub Copilot, Cursor, Windsurf (+ Claude Code discussed qualitatively: "Claude Code behaved differently because it's CLI-first" per capture q45). Same-model? no (vendor defaults).
- Task set: "Two weeks. Three tools. One Next.js codebase I actually ship to users." + "roughly 85k lines of real production code. Three-person team. I switched tools every few days across actual tasks: building a new billing dashboard, refactoring our OAuth flow, and adding test coverage" — observational, no controlled runs/metric table. Verdict line: "The winner here is basically a tie between Cursor and Windsurf, with Copilot slightly behind in complex type-heavy situations."
- Tier: C (observational diary, no scored trial) — entered as weak new C with size marked; Junie itself never appears (q45 Junie query produced no Junie-vs primary).
- Publisher sells contestant: no. Status: new (from uncited capture q45). How read: curl --compressed + dev.to API + capture q45. Confidence: high for diary nature.

### ClockedCode — Claude Code vs GitHub Copilot (2026) (q47 lead, pricing/workflow only)
- URL (primary): https://clockedcode.com/blog/claude-code-vs-github-copilot (found in site blog index links; capture q47 p1#1 "Copilot Pro is $10/month against Claude Pro's $17/month (annual) or $20/month (monthly)"). Read 2026-12-23 via curl (HTTP 200).
- Content: pricing tiers + workflow-fit comparison, no task trial/scores. Verbatim: "Copilot Pro's own pricing page already lists Claude Code as a third-party agent you can run through it" / setup pitch "$39 once. Get ClockedCode".
- Tier: X (no measured ≥2-agent results line — opened-negative for q47 pricing snippet).
- Publisher sells contestant: no (sells Claude Code tuning setup; Copilot/Claude Code are third-party). Status: new as negative. Confidence: high.

### Baeseokjae / RockB — AI Code Review Tools 2026 (q43, secondary recycling techsy.io numbers)
- URL (primary): https://baeseokjae.github.io/posts/ai-code-review-tools-2026/ (1 May 2026 per capture q43 p1#8). Read 2026-12-23 via curl (HTTP 200).
- Tools table verbatim: "Greptile 82% High 45–90s $20/dev/month Qodo 60.1% F1 Medium 30–60s $30/user/month CodeRabbit ~44% Low 20–45s $24/dev/month Augment Code ~55% Low-Medium 30–60s Contact sales GitHub Copilot PR ~40% Low 15–30s $19/user/month" (Bug Catch Rate / False Positive / Avg Review Time / Price).
- Attribution verbatim: "These numbers come from the techsy.io independent benchmark (2026), which tested tools against a dataset of known bugs in open-source Python, TypeScript, and Go repositories" — techsy.io homepage fetched (HTTP 200) is an agency site with no benchmark table in fetched text; underlying dataset/page not located. Numbers therefore SECONDARY, not entered as primary benchmark (do-not-count trace; Greptile/Qodo/CodeRabbit primaries already in inventory via d7b).
- Tier: B-secondary (trace only). Publisher sells contestant: no. Status: new as trace-note. Confidence: medium (attribution quoted, techsy primary unlocated).

### Tech Bytes harness post (q49 p2#9) — already known via HarnessMark, not re-entered
- URL: https://techbytes.app/posts/whats-the-best-coding-agent-harness-i-built-a-benchmark/ — inventory already traces it to HarnessMark (4 harnesses × 6 models, 10 DeepSWE v1.1 tasks, 560 trials) with consistency check; D9 grep confirms 2 inventory hits. Status: known (capture q49 now cited here; no new numbers).


### SWE-Agent-Arena (swe-arena-swe-agent-arena.hf.space) — API standings now fully read (update to known, VERIFY priority 1 in gaps)
- URL (primary): https://swe-arena-swe-agent-arena.hf.space/api/leaderboard (SPA route /leaderboard itself 404 "Cannot GET /leaderboard" per gaps G28 — API is the data source). Inventory entry exists (tier B, "Standings very thin (win rate 1 at mid Elo) — VERIFY").
- Publisher / date: HF Space swe-arena-swe-agent-arena; read 2026-12-23 via curl API (HTTP 200, 2,586 B JSON, 8 rows).
- Harnesses/agents (verbatim JSON rows): Rank 1 Claude Code Elo 1034.53 Win Rate 0.67; 2 Gemini CLI 1018.07 / 1; 3 Qwen Code 1016 / 1; 4 Cursor 1015.26 / 1; 5 OpenAI Codex 1009.15 / 0.6; 6 Grok CLI 969.47 / 0; 7 MiniMax CLI 968.79 / 0.4; 8 Kimi Code 968.74 / 0. Fields per row also include Conversation Efficiency/Consistency Index, Bradley-Terry Coefficient, Eigenvector Centrality, Newman Modularity, PageRank (full JSON saved work/D9/swearena_api.json in this lane).
- Headline result, raw lines quoted: `{"Agent":"Claude Code",…,"Elo Score":1034.53,"Win Rate":0.67,…,"Rank":1}` and `{"Agent":"Gemini CLI",…,"Elo Score":1018.07,"Win Rate":1,…,"Rank":2}` (win-rate-1 rows at Ranks 2-4 confirm inventory "very thin" warning — Elo gaps ≤26 points across top 5; do not over-read).
- Status: update to known (standings now retrieved in full; thinness conflict preserved, not resolved). How read: curl API JSON. Confidence: high for rows as served 2026-12-23.

### HarnessRouter rankings page (follow-link from benchmarks page; usage ranking, not scored trial)
- URL: https://harnessrouter.ai/rankings — "Harness rankings Loading the latest snapshot…" JS shell; text states "Reviewed agent harnesses, ordered by attributed token usage over the last 30 days. Updated Dec 14, 2026, 7:28 PM UTC" / "Source OpenRouter public app attribution". No scored task table in fetched text (rows JS-rendered, unread). Recorded as follow-link result: rankings = usage observational (Tier C-shaped) but numbers unread via curl; benchmark entry above stands on its own. Status: update to HarnessRouter entry. Confidence: high for method line, low for rows (not seen).

### Blink.new "7 Best AI Coding Agents … We tested and ranked" (q50) — feed checked, post not located
- Capture q50 p1#1/p2#1 blink.new snippets (26 May / 7 May 2026). D9: https://blink.new/blog/feed.xml HTTP 200 (69,980 B) grep coding-agent titles returned none in head check; guessed slug /blog/best-ai-coding-agents HTTP 404 (154,273 B "Page not found"). Post unlocated → lead (a) with exact errors; no numbers entered. (Inventory grep blink = 0.)

### Remaining gaps rechecks (2026-12-23, curl --compressed unless noted)
Rechecks performed this lane (exact results recorded in leads section (a) below for failures; successes noted here):
- G8 AWS Tokenomics https://aws.amazon.com/blogs/tokenomics-for-coding-agents-benchmark-cost-and-quality/ → still HTTP 404 (307,115 B error page). Capture q12 snippet only. Unopened.
- G9 context.dev https://www.context.dev/blog/codex-vs-claude-code-opencode-cursor → still HTTP 404 (73,722 B). Unopened.
- G2 dorukardahan/benchmark-gap → gh api repos/dorukardahan/benchmark-gap still `Not Found (HTTP 404)`. Unopened (repo absent).
- G1 promptdriven/pdd research folder → gh contents research still `404 Not Found`; recursive tree grep for omlx/research paths returned no matching path in this lane's head check. Still dead path (HN claim unverified) — see leads.
- G3 Morph https://www.morphllm.com/comparisons/aider-vs-claude-code → still HTTP 429 Vercel Security Checkpoint (21,249 B python fetch; 10,768 B curl). Capture snippets only (inventory P10 low-conf stands).
- G30 K Prize https://kprize.org/ → redirects to docsend.com/view/s/f4qvaj5nbkyinch4 (HTTP 200, 4,070 B shell, no board text). Still unread.
- G31 METR https://metr.org/task-standard/ → still HTTP 404 (46,803 B). No scaffold board found.
- G49 Uplevel https://www.uplevel.com/blog → HTTP 200 now (40,420 B) but resolves to unrelated Italian hospitality school ("Scuola di Management | Up Level") — domain-content mismatch; no AI blog, no trial. Negative update.
- G51 Kilo https://kilo.ai/kilo-code/vs/claude-code → HTTP 200 (102,534 B, 23,536 chars text) with NO %/SWE-bench/pass hit in extracted text — marketing vs-page, no trial numbers found. Negative update (consistent with d3b spot-check).
- G52 Mercor https://mercor.com → HTTP 403 (2,159 B). JS-shell/no-rows status unchanged.
- G53 DX → see DX entry above (landing only, gated).
- G88 Greplica https://autoloops.ai/greplica/blog/benchmarking-greplica/ → redirects to /login?next=… (369 chars login shell). Still unread (login wall not attempted).
- G89 Shuffle https://shuffle.dev/ai-design → HTTP 200 (638,866 B) "AI Design Arena" — sign-in wall per d7 (title/fetched shell only in D9 head check; not attempted).
- G92 opentrain.ai papers slug → HTTP 404 "Paper Not Found | OpenTrain AI" (140,791 B); homepage is AI-training-data marketplace, no harness paper text. Related arXiv papers already inventoried via d2 — page itself recorded unopened-at-primary (404).
- G93 LangChain → opened, see entry. G94 Pillar → opened, see entry. G91 frontierSWE → opened, see entry. G83 HarnessRouter → opened, see entry.
- G11 Shine homepage → now HTTP 200 (was 000) — see Shine update entry.
- Uncited captures disposition: q43 → codercops post unlocated (sitemap 404, search 200 no slug extracted) + Baeseokjae secondary entry; q45 → Synsun new C + Junie negative; q46 → Agentastic negative (Factory TB already known); q47 → ClockedCode negative; q48 → TLE Labs new B + Anton Shubin new B; q49 → Tech Bytes known-trace + Reddit wall (G57 unchanged); q50 → Blink unlocated lead; q53 → Toolport new D + CDeZT new E + fmflurry/settings-opencode is "Custom OpenCode settings" (gh description — harness-manifesto, not a benchmark; no entry); q54 → Substack leads are opinion/course posts in capture text (Chacko D PM guide "Agents are good at making tests pass…" snippet has no ≥2-agent scored line; elvis snippet "ran eight models in Claude Code, Codex, and Pi on SWE-bench Lite and Terminal-Bench. no statistically detectable difference" is a second-hand Substack-note summary — primary not traced in this lane, recorded as lead in (a), numbers NOT entered).


## (a) Leads found but could not open — exact errors (rechecked 2026-12-23 unless noted)
See per-item lines in entries above; consolidated list:
- OpenReview ClawBenchPro sYCTp3rsDS / Harness² MUAJguyvAD / Same-Skill IAB215bk9YPA: forum → challenge redirect "Verifying your browser" (HTTP 200, 4,787 B); api2.openreview.net/notes?forum=… → HTTP 403 `{"name":"ChallengeRequiredError","message":"Challenge verification required (2026-12-22-9819542)","status":403}` (reqIds 9819542/9819559/9819591). Not bypassed.
- AWS Tokenomics https://aws.amazon.com/blogs/tokenomics-for-coding-agents-benchmark-cost-and-quality/ → HTTP 404 (307,115 B).
- context.dev https://www.context.dev/blog/codex-vs-claude-code-opencode-cursor → HTTP 404 (73,722 B).
- dorukardahan/benchmark-gap → gh `Not Found (HTTP 404)` (api.github.com/repos/dorukardahan/benchmark-gap).
- promptdriven/pdd research README https://github.com/promptdriven/pdd/blob/main/research/omlx-qwen38-pi-deepseek-harness-2026-08-23/README.md → gh contents `404 {"message":"Not Found"}`; tree grep no research/omlx path found.
- Morph https://www.morphllm.com/comparisons/aider-vs-claude-code → HTTP 429 Vercel Security Checkpoint ("We're verifying your browser"), 21,249 B (python) / 10,768 B (curl --compressed).
- K Prize https://kprize.org/ → redirect docsend.com/view/s/f4qvaj5nbkyinch4 HTTP 200 4,070 B shell, no board.
- METR https://metr.org/task-standard/ → HTTP 404 (46,803 B).
- Mercor https://mercor.com → HTTP 403 (2,159 B).
- Greplica https://autoloops.ai/greplica/blog/benchmarking-greplica/ → redirect to /login?next=%2Fgreplica%2Fblog%2Fbenchmarking-greplica (369 chars). Login not attempted.
- Shuffle https://shuffle.dev/ai-design → HTTP 200 638,866 B shell/sign-in (not attempted).
- opentrain.ai https://www.opentrain.ai/papers/an-empirical-study-of-harness-design-for-coding-agents → HTTP 404 "Paper Not Found | OpenTrain AI" (140,791 B).
- Pillar guessed slug https://pillar.security/blog/best-ai-coding-agent-security-tools-for-the-enterprise → HTTP 404 (32,293 B) [correct -2026 slug opened].
- NeuralNoise https://neuralnoise.com/harness-bench-wip → HTTP 404 (18,810 B) [q29 p2#1 "[WIP] Benchmarking Local LLMs…" — slug dead; site nav mentions "blog post comparing model-harness pairs?" in fetched 404 text].
- Blink https://blink.new/blog/best-ai-coding-agents → HTTP 404 (154,273 B "Page not found"); feed.xml HTTP 200 no coding-agent title matched.
- codercops https://blog.codercops.com/sitemap.xml → HTTP 404 (30,777 B); guessed article slug HTTP 404; HN Algolia query=codercops returned unrelated hits. Capture q43 post (21 Aug 2026) unlocated.
- Synsun guessed slugs dev.to/synsun/i-benchmarked-ai-coding-assistants-against-real-work-for-3-months → HTTP 404 (5,069 B) [correct slug found via dev.to API — see entry].
- Agentastic https://www.agentastic.dev/blog/comparing-coding-agents-same-task → HTTP 404 (34,616 B) [linked in blog index hrefs but dead; opened /comparing-coding-agents instead].
- PanDev https://pandev-metrics.com/blog → HTTP 404 (121,223 B shell) [q45 p1#6 "10 Tools Tested" post unlocated].
- Intellibotz guessed slug → HTTP 404 (3,782 B "Page not found — Intellibotz") [blog index opened HTTP 200; article slug not extracted].
- Substack via capture q54: elvis note "ran eight models in Claude Code, Codex, and Pi on SWE-bench Lite and Terminal-Bench. no statistically detectable difference in success." — Substack-note snippet only in capture; primary URL not in capture text, not traced via curl in this lane (Substack search not queried). Numbers NOT entered.
- Gaps G4-G7, G10, G12-G24, G26-G29, G33-G48, G50, G54-G87, G90, G95(full texts), G96-G98: not re-litigated where inventory/D-lanes already record exact errors and primaries were entered via other routes (SnowPR capture adv-08, Martian repo copy, etc.); D9 focused on §C no-coverage queue + §D uncited captures + follow-links. Prior exact errors stand in gaps.md §B.
- Full texts not read (abstract-only, marked in entries): arXiv 2604.17091, 2611.07238, 2609.04280, 2603.20075, 2603.26648, 2608.09072, 2612.22551, 2612.06798, 2612.03088, 2608.01347, 2611.29242 (abs pages HTTP 200 via curl; PDFs not fetched).

## (b) Search queries / APIs used in D9 (do not repeat)
- Local: read gaps.md (§B/§C/§D), captures/INDEX.txt, all uncited captures q43,q45,q46,q47,q48,q49,q50,q53,q54 in full; grep inventory.md per candidate (harnessrouter/techbytes/agentastic/tlelabs/antonshubin/codercops/blink/pillar/langchain/frontierSWE/toolport/CDeZT/clockedcode/tokenforge/opentrain = 0 unless noted).
- curl (generic UA, --compressed): harnessrouter.ai/benchmarks + /rankings + homepage; cross-review.tlelabs.com/benchmark; antonshubin.com/blog + 2 article slugs; agentastic.dev/blog + /blog/comparing-coding-agents (+same-task 404); langchain.com/blog/improving-deep-agents-with-harness-engineering; opentrain.ai + /papers/… (404); pillar.security/blog + guessed slug (404) + correct -2026 slug; frontierswe.com + /blog; simonshine.dk homepage + /articles/autoagents-claude-vs-opencode/; builder.io/blog/opencode-vs-claude-code; clockedcode.com/blog + /blog/claude-code-vs-github-copilot; baeseokjae.github.io/posts/ai-code-review-tools-2026/; techsy.io homepage; blink.new/blog + feed.xml + guessed slug; kilo.ai/kilo-code/vs/claude-code; morphllm.com/comparisons/aider-vs-claude-code; aws.amazon.com/blogs/tokenomics…; context.dev/blog/…; kprize.org; metr.org/task-standard/; uplevel.com/blog; mercor.com; autoloops.ai/greplica/…; shuffle.dev/ai-design; neuralnoise.com/harness-bench-wip; codercops sitemap/search; dev.to/synsun + dev.to guessed slugs.
- arXiv abs (curl): 2604.17091, 2611.07238, 2609.04280, 2603.20075, 2603.26672 (wrong-ID maths), 2603.26648 (correct Vision2Web), 2608.09072, 2612.22551, 2612.06798, 2612.03088, 2608.01347, 2611.29242.
- OpenReview: openreview.net/forum?id=sYCTp3rsDS|MUAJguyvAD|IAB215bk9YPA + api2.openreview.net/notes?forum=… (all challenge/403).
- gh (read-only): api repos/dorukardahan/benchmark-gap (404); repos/promptdriven/pdd + contents/research (404) + tree grep; repos/CDeZT/agent-benchmark-lab (+readme raw); repos/btsouth/toolport (+BENCHMARK.md raw); repos/fmflurry/settings-opencode; search repos "frontierSWE" (→ Proximal-Labs/frontier-swe) + "proximal frontier" (0); repos/Proximal-Labs/frontier-swe/readme raw.
- APIs: dev.to/api/articles?username=synsun (found correct slug); swe-arena-swe-agent-arena.hf.space/api/leaderboard (8-row JSON); HN Algolia hn.algolia.com/api/v1/search?query=codercops (no relevant hit).
- Not used (already recorded failures in gaps.md, not repeated): Reddit JSON/PullPush/Arctic Shift, Bluesky public host, Zhihu/Juejin/CSDN/linux.do, Habr/GeekNews/TabNews/Velog APIs, Google/Bing curl search (captures used instead).

Read date for all D9 curl/gh reads: 2026-12-23. Captures rechecked near end (ls captures/): no new files beyond INDEX list (q57 last).
