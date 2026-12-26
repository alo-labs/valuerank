# Lane D2b — papers (ADDITIONS ONLY to d2-papers.md)

Read date: 2026-12-23. All arXiv ids are YYMM.NNNNN as printed on arXiv/HF/OpenAlex records (future-dated benchmark-world ids, taken as-is from the APIs). First read d2-papers.md, ADVISOR.md, prompts/D2.md, prompts/common.md. Method for this lane: Hugging Face papers API `https://huggingface.co/api/papers/{id}` and `/api/papers/search?q=` first, then OpenAlex (`api.openalex.org/works`), then arXiv abs pages (curl) with pauses; Semantic Scholar `/citations` and `/references` slowly for citation neighbours; `gh repo view` read-only for FreeHand/LoopsBench/Claw-SWE-Bench. Captures read: q04, q10, q18, q40–q57 + INDEX, and late-arriving adv-01..08 (dpaia.dev, liveswebench.ai, index.openhands.dev, sigmabench.com, intelligence.ai, codereview.withmartian.com, Snowflake SnowPR) — all cited below as "built-in browser capture" where used. Numbers are quoted from abstracts/records seen; nothing inferred. Tier key: A same model different harness / B agent+model pairs confounded / C observational / D overhead only / E tool no results / F component ablation in one harness (scope unclear).

## Advisor leads not in d2-papers.md (opened)

### What Does a Harness Buy? Tokens, Mostly (arXiv:2610.04433)
- URL (primary source): https://arxiv.org/abs/2610.04433
- Publisher / who ran it; date: Yangze Liu, Zhongyi Han; submitted 3 Oct 2026, v3 revised 21 Dec 2026 (arXiv abs page). HF record publishedAt 2026-10-03 states five models/447 tasks — superseded by v3 abstract (seven models); conflict recorded, v3 used as primary.
- Harnesses compared (list) and models used; same-model comparison? Claude Code, mini-SWE-agent, OpenCode (3 production harnesses); seven models (v3 abstract); yes, model held fixed, plus unchanged reruns
- Task set and size (tasks x runs/attempts); metric: SWE-bench Verified + two other benchmarks (v3 abstract names only SWE-bench Verified explicitly; HF v1: 447 tasks full pool + 45-task hard subset); metric pass rate + cost/task; rerun-calibrated
- Headline result, with the raw source line quoted: "We run seven models through three production harnesses, Claude Code, mini-SWE-agent, and OpenCode, on SWE-bench Verified and two benchmarks of other kinds, and rerun them unchanged." — [arXiv:2610.04433 abstract v3] and "OpenCode trails by 8 to 9 points on one model and leads by 14 on another."
- Tier: A same-model crossed (with model-specific reversals); cost component D-like but scored with pass rate
- Publisher sells a contestant: no (academic authors; no harness sold in abstract)
- Status: new; how read: HF papers API + arXiv abs curl; confidence high. Update note: HF summary (v1) says 'five models' / '447 tasks' / 'OpenCode trails by up to 9 points on the large pool' and 'cost per task differs by up to 3x' — v3 abstract here is the later version; do not merge the two.

### Freehand: The Bitter Lesson Comes to Agent Harnesses (arXiv:2612.02442; microsoft/FreeHand)
- URL (primary source): https://arxiv.org/abs/2612.02442 ; code https://github.com/microsoft/FreeHand (gh: microsoft/FreeHand, updated 2026-12-22)
- Publisher / who ran it; date: Zezi Zeng et al.; submitted 1 Dec 2026, v2 revised 9 Dec 2026; repo microsoft/FreeHand
- Harnesses compared (list) and models used; same-model comparison? Freehand vs first-party Codex, Claude Code, Gemini CLI; also OpenCode, Pi, DeepSeek Harness, and a bash-only harness; three frontier model families + lower-tier models; yes within model family (same model, different harness)
- Task set and size (tasks x runs/attempts); metric: Five domains; 11 settings (each model with its first-party harness); metric score + cost + time; controlled side-by-side rerun for timing
- Headline result, with the raw source line quoted: "It outscores the first-party harness of every model (Codex, Claude Code, and Gemini CLI) in all 11 settings, by 5.1 points on average at 45% lower cost, and runs fastest on average: in a controlled side-by-side rerun, each of the other harnesses takes 17-62% longer." — [arXiv:2612.02442 abstract v2]. Note HF/v1 abstract states 49% lower cost; v2 states 45% — conflict across versions, quoted v2 here.
- Tier: A same-model different harness (vendor-authored entrant race)
- Publisher sells a contestant: yes (publisher is Microsoft; Freehand is Microsoft's harness — listed first and sells/runs the contestant)
- Status: new; how read: HF papers API + arXiv abs curl + gh repo view; confidence high

### The Scaffolding Matters More Than the Interface: MCP vs CLI (arXiv:2608.08654; mcp-vs-cli-bench Zenodo 21851991)
- URL (primary source): https://arxiv.org/abs/2608.08654 ; dataset/copy traced: https://doi.org/10.5281/zenodo.21851991 (OpenAlex W7223776529 'mcp-vs-cli-bench')
- Publisher / who ran it; date: Marc Alier Forment et al.; 9 Aug 2026 (OpenAlex publication_date 2026-08-09; arXiv abs)
- Harnesses compared (list) and models used; same-model comparison? Seven agent scaffoldings (Zenodo record names: Claude Code, OpenAI Codex, qwen-code, Hermes, opencode, pi, and Tau) x five language models, two arms (official GitHub MCP server vs shell-only CLI); yes crossed
- Task set and size (tasks x runs/attempts); metric: One fixed software task — six operations against a private online git repository — repeated; metric verified completion (repository state read back, not self-report) + cost; locally served configs repeated 3x (Zenodo)
- Headline result, with the raw source line quoted: "they were 5.0x to 28x cheaper than the five scaffoldings that do support MCP, comparing CLI runs alone with no MCP server attached anywhere" and "whose cost varied 139x across scaffoldings" and "thirteen strictly paired MCP-to-CLI ratios span 0.43x to 29x" — [arXiv:2608.08654 abstract]; failure-cost split: "12.9 per cent of the money spent on MCP runs bought no completed work against 2.2 per cent on CLI runs"
- Tier: A same-model different harness for cost; task size 1 workflow (mark small-n) — tier A/D boundary, counted A with size flag
- Publisher sells a contestant: no
- Status: new; how read: OpenAlex works/W7202211081 + Zenodo W7223776529 + arXiv abs curl (HF papers/2608.08654 returned 404); confidence high

### Claw-SWE-Bench: Evaluating OpenClaw-style Agent Harnesses on Coding Tasks (arXiv:2606.12344)
- URL (primary source): https://arxiv.org/abs/2606.12344 ; data https://github.com/opensquilla/claw-swe-bench (gh resolves to TokenRhythm/claw-swe-bench) + https://huggingface.co/datasets/TokenRhythm/Claw-SWE-Bench (HF abstract URL line)
- Publisher / who ran it; date: Mengyu Zheng et al.; submitted 10 Jun 2026, v2 revised 28 Sep 2026
- Harnesses compared (list) and models used; same-model comparison? OpenClaw-style 'claws' (general-purpose harnesses) with adapters; OpenClaw x nine-model sweep + five-claw x two-model sweep (HF abstract); yes, GLM 5.1 backbone held fixed for adapter comparison
- Task set and size (tasks x runs/attempts); metric: 350 GitHub issue-resolution instances, 8 languages, 43 repositories (from SWE-bench-Multilingual + SWE-bench-Verified-Mini, future-commit cleanup); Lite = 80-instance subset; metric Pass@1 + API cost
- Headline result, with the raw source line quoted: "OpenClaw with a minimal direct-diff adapter scores only 19.1% Pass@1, whereas the full adapter reaches 73.4% with the same GLM 5.1 backbone" and "model choice changes Pass@1 by 29.4 pp and harness choice by 27.4 pp under fixed models" — [HF papers API summary, arXiv:2606.12344]. v2 arXiv abstract is vaguer (’vary substantially even when the underlying model is held fixed’) — numbers above are from the HF/v1 abstract record, not v2; recorded as version conflict.
- Tier: A same-model different harness/adapter (adapter is part of harness here)
- Publisher sells a contestant: no (benchmark authors; TokenRhythm dataset — no contestant product claimed)
- Status: new; how read: HF papers API + arXiv abs curl + gh repo view; confidence high for v1 numbers, medium for mapping them to v2 paper

### MergeReady-Bench: Evaluating and Improving Coding Agents Beyond Test Passing (arXiv:2612.02506)
- URL (primary source): https://arxiv.org/abs/2612.02506
- Publisher / who ran it; date: Priyatham Kattakinda, Wenxiao Wang, Soheil Feizi; 30 Nov 2026
- Harnesses compared (list) and models used; same-model comparison? Six agents = three models each in Claude Code and Codex; confounded pairs (model+harness together), plus a Claude Code (Claude Opus 5.5) setup-revision arm; no
- Task set and size (tasks x runs/attempts); metric: 50 tasks from recent PRs in 20 open-source repos; 6 agents x 50 tasks x 3 runs = 900 attempts; metric solved / merge-ready / trustworthy rates + cost
- Headline result, with the raw source line quoted: "of 900 attempts, 400 are solved but only 172 are merge-ready" and "mean cost per attempt varies 13-fold across agents, while merge-ready rates stay between 11% and 26%" — [arXiv:2612.02506 abstract]; improvement arm: "raised the merge-ready rate from 23% to 49% and the trustworthy rate from 77% to 96%" on seven Vue tasks
- Tier: B agent+model pairs confounded (harness varies only between the two vendors, models nested)
- Publisher sells a contestant: no (agent-eval-loop plugin released by authors is a tool, not a contestant agent in the main race)
- Status: new; how read: HF papers API + arXiv abs curl; confidence high

### JoyFrontBench: Front-End Coding Agents through Goal-Oriented Acceptance Contracts (arXiv:2611.14952)
- URL (primary source): https://arxiv.org/abs/2611.14952
- Publisher / who ran it; date: Xiaoyi Qiao et al.; submitted 11 Nov 2026, v2 revised 13 Dec 2026 (arXiv abs)
- Harnesses compared (list) and models used; same-model comparison? OpenHands and OpenCode (2 harnesses) x five coding models; yes crossed
- Task set and size (tasks x runs/attempts); metric: 100 front-end problems, 764 tasks, 2,596 atomic criteria; evaluation on 70-problem test set (30 public validation); metric Average Task Score (ATS) + Application Success Rate (ASR)
- Headline result, with the raw source line quoted: "Under OpenHands, the mean Average Task Score (ATS) across models is 87.69%, while the mean Application Success Rate (ASR) is 51.52%." — [arXiv:2611.14952 abstract] and "changes in model rankings across harnesses"
- Tier: A same-model different harness
- Publisher sells a contestant: no
- Status: new; how read: OpenAlex W7226028469 + arXiv abs curl (HF papers/2611.14952 = 404); confidence high

### Spec2Repo: Coding Agents from Behavioral Specifications (arXiv:2612.13254)
- URL (primary source): https://arxiv.org/abs/2612.13254
- Publisher / who ran it; date: Chuan Xiao et al.; submitted 8 Dec 2026, v2 revised 9 Dec 2026
- Harnesses compared (list) and models used; same-model comparison? Six frontier language models each under two agent scaffolds (scaffold names not in abstract); yes within model
- Task set and size (tasks x runs/attempts); metric: 150 tasks, 5 programming languages, empty workspace; 16,597 test cases grouped into 1,962 capabilities; metric functional completion rate (FCR) + problems fully resolved
- Headline result, with the raw source line quoted: "A large-scale evaluation of six frontier language models on Spec2Repo tests each model under two agent scaffolds. The best-performing model is able to solve 73.2% of the capabilities in the dataset and resolves only 8.7% of the problems." — [arXiv:2612.13254 abstract v2]
- Tier: A same-model different harness, but headline numbers are best-model aggregates — scaffold names/ranks not in abstract; verify from full text before ranking
- Publisher sells a contestant: no
- Status: new; how read: HF papers API + arXiv abs curl; confidence high for benchmark size/headline, low for per-scaffold split (not in abstract)

### Accelerate Bench: Agents for Application-Level Program Optimization (arXiv:2611.20882)
- URL (primary source): https://arxiv.org/abs/2611.20882
- Publisher / who ran it; date: Bowen Liu et al.; 16 Nov 2026; benchmark version 1.1
- Harnesses compared (list) and models used; same-model comparison? 16 coding agents, each pairing a model with a harness (names not listed in abstract); no same-model isolation stated
- Task set and size (tasks x runs/attempts); metric: 32 CPU optimization tasks (scientific apps / supercomputing competitions); metric Score@1 + speedup vs 1x, correctness
- Headline result, with the raw source line quoted: "On benchmark version 1.1, we evaluate 16 coding agents, each pairing a model with a harness. Their Score@1 ranges from 25.5% to 67.4%." and "the two leading agents are at least 2x faster on 22 or more of the 32 tasks, while the other fourteen reach 2x on 8 to 17" — [arXiv:2611.20882 abstract]
- Tier: B agent+model pairs confounded
- Publisher sells a contestant: no
- Status: new; how read: HF papers API + arXiv abs curl; confidence high

### Tencent WorkBuddy Bench (arXiv:2607.20911) — seen-only lead opened
- URL (primary source): https://arxiv.org/abs/2607.20911
- Publisher / who ran it; date: Tencent WorkBuddy Bench Team et al.; 23 Jul 2026
- Harnesses compared (list) and models used; same-model comparison? Two agent harnesses (CodeBuddy Code and Claude Code) x several model families (cross-model leaderboard); yes for harness pair, models crossed per abstract
- Task set and size (tasks x runs/attempts); metric: Four domains Code/Web/Office/Security; task counts per subset NOT in abstract; metric per-subset scores, explicitly 'scores are not comparable across subsets and the suite reports no suite-wide average'
- Headline result, with the raw source line quoted: "All are packaged in a uniform task-directory format and run, under a uniform and reproducible protocol, on two agent harnesses (CodeBuddy Code and Claude Code)" — [arXiv:2607.20911 abstract]. No numeric headline in abstract — do not infer a winner.
- Tier: A/B boundary: same two harnesses crossed with models (A structure) but abstract gives no per-harness score line; count as A-structure, unverified outcome
- Publisher sells a contestant: yes (Tencent publishes/run its own CodeBuddy Code harness, a contestant; publisher = Tencent team)
- Status: new (was 'seen only' in ADVISOR.md/D2); how read: HF papers API + arXiv abs curl; confidence medium (no results line in abstract)

### LoopsBench: From Harness Engineering to Loop Engineering (arXiv:2608.00267)
- URL (primary source): https://arxiv.org/abs/2608.00267 ; code https://github.com/microsoft/Loopsbench (gh, updated 2026-11-21)
- Publisher / who ran it; date: Han Li et al.; submitted 31 Jul 2026, v2 revised 10 Aug 2026
- Harnesses compared (list) and models used; same-model comparison? Frontier coding agents paired with 'widely used loop implementations' (names/profiles not in abstract beyond the winner); strongest config named; no clean same-model claim in abstract
- Task set and size (tasks x runs/attempts); metric: 112 tasks, 8 languages, 9 domains, >5,300 development units as dependency DAGs; metric % tasks resolved
- Headline result, with the raw source line quoted: "The strongest configuration, Opus-4.7 with Claude Code and outer continuation, resolves 25.00% of tasks." — [arXiv:2608.00267 abstract v2]
- Tier: B agent+model+loop triples confounded as reported; loop component is F-like inside Claude Code — mark scope unclear: loop-vs-harness attribution from abstract alone
- Publisher sells a contestant: yes if winner's stack is the publisher's product (Microsoft authors; Claude Code is not Microsoft's — publisher does not sell the winning contestant, but sells Azure-adjacent agent tooling generally; record as no for the named winner)
- Status: new (was 'seen only'); how read: HF papers API + arXiv abs curl + gh repo view (microsoft/Loopsbench); confidence medium

### Diluted, Not Removed: How System Limits Slow Down AI Coding Agents (arXiv:2612.33685) — seen-only lead opened
- URL (primary source): https://arxiv.org/abs/2612.33685
- Publisher / who ran it; date: Yuvraj Sehgal, Sneh Patel, Mahsa Panahandeh, Naser Ezzati-Jivan; submitted 20 Dec 2026
- Harnesses compared (list) and models used; same-model comparison? Primarily Claude Code (2,199 runs); check with two other agents OpenHands and Codex ('same mechanism, but the best prediction depends on the agent'); overhead study, not a harness race
- Task set and size (tasks x runs/attempts); metric: 11 real SWE-bench tasks x ten kinds of system limits at platform container sizes, 4 cloud VMs (2/4/8 vCPUs); metric wall-clock slowdown, machine-time vs user-wait, crash/kill rates
- Headline result, with the raw source line quoted: "We ran Claude Code 2,199 times on four cloud VMs with 2, 4 and 8 vCPUs" and "At a quarter of a core, the agent\’s work on the machine takes 3.9 to 4.8 times longer, but the user waits only 1.8 to 2.6 times longer." — [arXiv:2612.33685 abstract]
- Tier: D overhead only (system limits), with a 2-agent mechanism check — include as overhead evidence, not a harness ranking
- Publisher sells a contestant: no
- Status: new (was 'seen only' as bare id 2612.33685); how read: arXiv abs curl (HF papers/2612.33685 = 404, OpenAlex search count 0 — id resolves only on arXiv); confidence high

## Advisor leads already in d2-papers.md — additions/updates only

### The Scaffold Effect in Coding Agents (arXiv:2607.22585) — update to known-in-D2
- URL (primary source): https://arxiv.org/abs/2607.22585
- Publisher / who ran it; date: Naman Vats, Oleg Golev; 8 Jun 2026 (HF publishedAt 2026-06-08)
- Harnesses compared (list) and models used; same-model comparison? Goose, OpenCode, OpenHands-SDK x Qwen 3.6 Plus, MiniMax M2.5 — as already entered in d2-papers.md
- Task set and size (tasks x runs/attempts); metric: Stratified 50-task subset of Terminal-Bench Pro — as already entered
- Headline result, with the raw source line quoted: Already quoted in d2-papers.md: "Harness choice induces up to a 40x difference in tokens per solved task, while paired within-model pass-rate differences remain 0-8 percentage points (95% paired-task bootstrap CIs include zero except for the largest gap)." New fact from HF abstract record: failure fingerprints named per harness — "(REASON for Goose, VERIFY/MAX_TURNS for OpenHands-SDK, idle-loop/TIME for OpenCode)" and release of 'anonymized configs, raw trial logs, aggregated snapshots, and analysis scripts'.
- Tier: A (already tiered in D2)
- Publisher sells a contestant: no
- Status: update to known (already in d2-papers.md); how read: HF papers API id fetch; confidence high

### Model or Scaffold? (arXiv:2611.41619) and Coding Agents Have Converged (arXiv:2609.17394) — updates
- URL (primary source): https://arxiv.org/abs/2611.41619 ; https://arxiv.org/abs/2609.17394
- Publisher / who ran it; date: arXiv authors; 30 Nov 2026 and 15 Sep 2026 respectively (d2-papers.md entries)
- Harnesses compared (list) and models used; same-model comparison? As in d2-papers.md (leaderboard-run variance decomposition / 254-submission audit)
- Task set and size (tasks x runs/attempts); metric: As in d2-papers.md
- Headline result, with the raw source line quoted: New verbatim lines from OpenAlex abstracts reinforcing D2 entries: Model-or-Scaffold — "the model carries 81% to 91% of the ability variance, the scaffold 5% to 14% and the pair 4% to 5%" and "Adaptive testing recovers full-benchmark ability from 25 tasks with a correlation of .98." Converged — "observed within-model scaffold ranges reach 29.8 percentage points, compared with the 8.8-point spread of the top thirty" and "Exact paired McNemar tests separate none of the 29 adjacent Verified top-thirty pairs at alpha=0.05". HF papers API returns 404 for both ids (not on HF) — OpenAlex is the corroborating copy.
- Tier: As tiered in D2 (observational/audit)
- Publisher sells a contestant: no
- Status: update to known (already in d2-papers.md); how read: OpenAlex W7242007881 / W7213403503; confidence high

### Harness-Bench paper (arXiv:2605.27922) — update to known-in-D2
- URL (primary source): https://arxiv.org/abs/2605.27922
- Publisher / who ran it; date: Yilun Yao et al.; submitted 27 May 2026, updated 15 Oct 2026 (d2-papers.md)
- Harnesses compared (list) and models used; same-model comparison? Representative harness configurations across multiple model backends (names not in abstract) — as in D2
- Task set and size (tasks x runs/attempts); metric: 106 tasks, 5,194 trajectories — as in D2
- Headline result, with the raw source line quoted: New fact: HF record retitles it 'Harness-Bench: Measuring Harness Effects across Models in Realistic Agent Workflows' (arXiv title in D2: 'Evaluating Agent Harnesses across Models and Realistic Workflows') — same arXiv id, title drift between HF and arXiv; abstract otherwise matches D2 quote. Key every citation on arXiv:2605.27922, not title.
- Tier: As in D2
- Publisher sells a contestant: no
- Status: update to known; how read: HF papers API; confidence high

### Tier-F pair (arXiv:2608.26218 Same Model Different Harness; arXiv:2609.20804 Empirical Study of Harness Design) — already in D2, no new numbers
- URL (primary source): https://arxiv.org/abs/2608.26218 ; https://arxiv.org/abs/2609.20804
- Publisher / who ran it; date: Sydney Lewis (26 Aug 2026); Run-Ze Fan et al. (17 Sep 2026)
- Harnesses compared (list) and models used; same-model comparison? 2608.26218: two configurations of one harness; 2609.20804: one lightweight harness, planning/action-space/context varied — as entered in d2-papers.md
- Task set and size (tasks x runs/attempts); metric: As in D2
- Headline result, with the raw source line quoted: HF abstracts match D2 quotes and add for 2608.26218: 'treatment raises mean per-task F2PF from 28 percent to 49 percent and complete solutions from 43 to 72' on the 169-task tight-window Verified cohort — already effectively in D2 entry; no correction needed.
- Tier: F component ablation inside one harness (scope unclear) — as in D2
- Publisher sells a contestant: no
- Status: already in d2-papers.md (add only new facts: none beyond confirmation); how read: HF papers API; confidence high

## New finds from HF/OpenAlex searches + Semantic Scholar citation chains

Queries/API routes are listed in (b) at the end. Every entry below names >=2 agents/harnesses in a results line, or is flagged scope-unclear. All were absent from d2-papers.md (checked by arXiv id string-match).

### When Does Restricting a Coding Agent to execute_code Help? (arXiv:2607.10569)
- URL (primary source): https://arxiv.org/abs/2607.10569
- Publisher / who ran it; date: Hong Yang, Qi Yu, Travis Desell; 12 Jul 2026
- Harnesses compared (list) and models used; same-model comparison? Claude Code and Codex CLI (two agents) x three tool surfaces (baseline / bash_only / code_only MCP execute_code); model+harness+prompts held fixed within cell; yes
- Task set and size (tasks x runs/attempts); metric: Synthetic computation tasks + SWE-bench Mini modification tasks; 2 regimes x 2 agents = 4 cells; metric pass rate + cache-adjusted cost
- Headline result, with the raw source line quoted: "restricting the agent to a single execute_code MCP tool is cheaper than -- or statistically tied with -- its cheapest tool-rich rival in three cells (significantly on Artifact/Claude and SWE-bench/Codex; directionally on Artifact/Codex), with pass rates statistically tied within each cell" and exception "SWE-bench/Claude, where code_only is directionally costlier (+14.4%, not significant)" — [arXiv:2607.10569 abstract]
- Tier: A/F boundary: tool-surface ablation crossed with two real harnesses — tier A for the cross-agent cost claim, F for the surface ablation; counted A with flag
- Publisher sells a contestant: no
- Status: new; how read: HF search 'coding agent harness comparison' + arXiv abs curl; confidence high. Also in HarnessTax references per Semantic Scholar (update to known chain).

### Matched Interface Comparison (MICA) / Matched Capabilities, Different Behaviors (arXiv:2610.34298)
- URL (primary source): https://arxiv.org/abs/2610.34298
- Publisher / who ran it; date: Zhenning Shi, Liang Pang, Yongqi Li; 25 Oct 2026
- Harnesses compared (list) and models used; same-model comparison? Same runtime, MCP vs CLI renderings of one semantic action contract (interface, not named CLI harnesses); six models, three interactive environments; yes within model
- Task set and size (tasks x runs/attempts); metric: 2,004 paired natural-trajectory episodes; metric task performance + interaction/token cost; DART repair arm
- Headline result, with the raw source line quoted: "Paired natural trajectories reveal structured divergence in 94.3% of 2,004 episodes" and "DART improves benchmark score in all six evaluated settings by up to 9.0 points and reduces MCP token cost in all three environments by up to 27.1k tokens per task" — [arXiv:2610.34298 abstract]
- Tier: F component ablation (interface realization) inside a fixed runtime — scope unclear for harness ranking; adjacent MCP-vs-CLI evidence for arXiv:2608.08654 (cites it per Semantic Scholar)
- Publisher sells a contestant: no
- Status: new; how read: OpenAlex W7223803826 + arXiv abs curl + Semantic Scholar citations of 2608.08654; confidence high

### Beyond the Model: Demystifying Harness Effects in SE Agents / NanoHarness (arXiv:2609.32459)
- URL (primary source): https://arxiv.org/abs/2609.32459
- Publisher / who ran it; date: arXiv authors (HF record); 26 Sep 2026
- Harnesses compared (list) and models used; same-model comparison? mini-SWE-agent and OpenCode x ten models (Qwen + DeepSeek families); then NanoHarness (modular build on mini-SWE-agent) ablating tool registry, context compression, explicit planning, subagents, lazy skills; yes crossed for the pair race
- Task set and size (tasks x runs/attempts); metric: Three benchmarks: SWE-bench Pro, ProgramBench, GitTaskBench; metric accuracy; component analysis on ProgramBench
- Headline result, with the raw source line quoted: "When combined, NanoHarness improves over mini-SWE-agent by 7.37 and 6.21 percentage points on Qwen3.7-Max and DeepSeek-V4-Pro, respectively, recovering most of the gains of product-level harnesses." — [HF papers API summary, arXiv:2609.32459]
- Tier: A same-model different harness (first study) + F ablation (NanoHarness components) — counted A, components flagged
- Publisher sells a contestant: no (NanoHarness is the authors' research harness — a contestant in the ablation arm; publisher sells a contestant: yes for NanoHarness arm, no for the mini-SWE-agent-vs-OpenCode race)
- Status: new; how read: HF papers API + Semantic Scholar references of Freehand (2612.02442); confidence high. Also a Claw-SWE-Bench citer (Semantic Scholar).

### When Agents Fail: Model or Harness — Who's to Blame? (arXiv:2610.32483)
- URL (primary source): https://arxiv.org/abs/2610.32483
- Publisher / who ran it; date: arXiv authors (HF record); 23 Oct 2026
- Harnesses compared (list) and models used; same-model comparison? OpenCode, Codex CLI, Pi CLI, DeepAgents x four core models + two fixed native systems; yes crossed (4x4) + natives
- Task set and size (tasks x runs/attempts); metric: Six benchmarks (context, tool use, long-context planning, multimodal, artifact handoff); 111 settings, 52,168 trajectories; metrics VCR, Model-Harness Fit, Cross-Model Fit, residuals, token load
- Headline result, with the raw source line quoted: "OpenCode ranks first in cross-model performance, while DeepSeek V4 Flash Preview maintains consistently high Mean VCR across harnesses on the shared four-benchmark panel." — [HF papers API summary, arXiv:2610.32483]
- Tier: A same-model different harness
- Publisher sells a contestant: no
- Status: new; how read: HF papers API + Semantic Scholar citations of Claw-SWE-Bench; confidence high

### Rethinking Verification in Agent Harnesses (arXiv:2610.34577) — F
- URL (primary source): https://arxiv.org/abs/2610.34577
- Publisher / who ran it; date: arXiv authors (HF record); date in HF record (2026)
- Harnesses compared (list) and models used; same-model comparison? 17 verification designs across seven frontier coding models; harness fixed, verification layer varied (instructions / reminders / completion gates / independent review); within-model yes
- Task set and size (tasks x runs/attempts); metric: Terminal-Bench + SWE-bench Verified + new VisualBench; metric accuracy at baseline multiples of cost
- Headline result, with the raw source line quoted: "Independent review by a critic offers a more favorable accuracy-cost tradeoff, improving average accuracy by 5.9-9.5 percentage points on TB and 3.9-6.6 on SWE at 1.13-1.25 and 1.00-1.04 times baseline cost, respectively." — [HF papers API summary]
- Tier: F component ablation inside harnesses (scope unclear as harness ranking)
- Publisher sells a contestant: no
- Status: new; how read: HF papers API via Semantic Scholar references of Freehand; confidence high

### Doc2Harness: Benchmarking Long-Horizon Harness Engineering (arXiv:2610.20344) — F/method
- URL (primary source): https://arxiv.org/abs/2610.20344
- Publisher / who ran it; date: arXiv authors (HF record); 2026
- Harnesses compared (list) and models used; same-model comparison? 19 frontier models as harness-builders inside a fixed builder harness; Stage-2 candidate harnesses driven by scripted mock model — models compared, harnesses are outputs; no product-harness race
- Task set and size (tasks x runs/attempts); metric: 328 test cases x 3 builds per model = 19x3x328 runs implied; metric pass rate over requests/files/exit/output channels
- Headline result, with the raw source line quoted: "Across nineteen frontier models, each evaluated with three independent builds on 328 test cases, GPT-6 Astra achieves the highest pass rate at 53.05%, while the weakest model reaches 27.44%" — [HF papers API summary]
- Tier: F/scope unclear: evaluates harness-engineering ability, not deployed harnesses against each other — include per include-if-unsure, do not count as A/B ranking
- Publisher sells a contestant: no
- Status: new; how read: HF papers API + Semantic Scholar citations of Claw-SWE-Bench; confidence high

### EvoCode-Bench: Multi-Turn Iterative Coding Agents (arXiv:2605.24110)
- URL (primary source): https://arxiv.org/abs/2605.24110
- Publisher / who ran it; date: Haiyang Shen et al.; 22 May 2026
- Harnesses compared (list) and models used; same-model comparison? 13 coding agents (names not in abstract); agent+model pairs as published; no
- Task set and size (tasks x runs/attempts); metric: 26 stateful tasks, 227 evaluated rounds, 5-15 rounds/task; metrics MT@4 (4-attempt fail-stop) + SR single-round
- Headline result, with the raw source line quoted: "the highest-SR agent (78.9) ranks only third in persistent execution (44.0 MT@4)" and "For most agents, SR exceeds MT@4 by 22-40 points." — [arXiv:2605.24110 abstract]
- Tier: B agent+model pairs confounded (ranking-reversal benchmark)
- Publisher sells a contestant: no
- Status: new; how read: HF search 'Coding Agents Have Converged' (surfaced in results) + arXiv abs curl; confidence high

### AsynCodeBench: Asynchronous Multi-Agent Collaboration (arXiv:2609.32662) — scope unclear
- URL (primary source): https://arxiv.org/abs/2609.32662
- Publisher / who ran it; date: Kaituo Zhang et al.; 26 Sep 2026
- Harnesses compared (list) and models used; same-model comparison? Multi-agent systems across 'model families, scales, and generations' (system names not in abstract); compares dependency-level vs task-level outcomes; scope unclear: multi-agent collaboration, not harness-vs-harness
- Task set and size (tasks x runs/attempts); metric: 19 tasks, 52 directed dependencies; metrics ADPR + Dependency Resolution Step
- Headline result, with the raw source line quoted: "Experiments across model families, scales, and generations reveal a clear gap between coding and collaboration capability: improvements in coding performance do not necessarily translate into stronger collaboration" — [arXiv:2609.32662 abstract]
- Tier: F/scope unclear (include-if-unsure; collaboration benchmark, no named harness pair in abstract)
- Publisher sells a contestant: no
- Status: new; how read: HF search results + arXiv abs curl; confidence medium

### Position: Coding Benchmarks Are Misaligned with Agentic SE (arXiv:2606.17799) — no race
- URL (primary source): https://arxiv.org/abs/2606.17799
- Publisher / who ran it; date: Maria I. Gorinova et al.; submitted 16 Jun 2026, v2 18 Jul 2026
- Harnesses compared (list) and models used; same-model comparison? No new runs; argues scores conflate model+harness+environment (no results line naming two agents)
- Task set and size (tasks x runs/attempts); metric: — (position paper, three symptoms)
- Headline result, with the raw source line quoted: "any one of which can move the benchmark score by margins comparable to those between adjacent model generations" — [arXiv:2606.17799 abstract]. No numeric harness-vs-harness result in abstract — cited here only as a lead-source, not counted as a benchmark.
- Tier: E-adjacent (no published comparison) — listed, do not count
- Publisher sells a contestant: no
- Status: new lead-source; how read: HF search + arXiv abs curl; confidence high that abstract contains no race

### Inside the Scaffold: Source-Code Taxonomy of 13 Coding Agent Scaffolds (arXiv:2604.03515) — census, no race
- URL (primary source): https://arxiv.org/abs/2604.03515
- Publisher / who ran it; date: Benjamin Rombaut; submitted 3 Apr 2026, revised 10 Apr 2026
- Harnesses compared (list) and models used; same-model comparison? 13 open-source scaffolds dissected at pinned commits (names in paper, not abstract); descriptive, no benchmark race
- Task set and size (tasks x runs/attempts); metric: 12 dimensions x 13 systems; tool counts 0-37
- Headline result, with the raw source line quoted: "tool counts range from 0 to 37, and context compaction spans seven distinct strategies" and "11 of 13 agents compose multiple primitives" — [arXiv:2604.03515 abstract]
- Tier: E-adjacent census (no scores) — list, do not count; useful roster for other lanes
- Publisher sells a contestant: no
- Status: new; how read: HF search 'Model or Scaffold' results + arXiv abs curl; confidence high

### DCAS: Decoupling CLI Agent Scaffolding (arXiv:2608.06113)
- URL (primary source): https://arxiv.org/abs/2608.06113
- Publisher / who ran it; date: Kishanthan Thangarajah, Boyuan Chen, Ahmed E. Hassan; 6 Aug 2026
- Harnesses compared (list) and models used; same-model comparison? Any CLI scaffold x any backend via interception layer; OpenHands-trained models tested under non-training scaffolds; yes cross-scaffold
- Task set and size (tasks x runs/attempts); metric: Plan-source intervention + fine-tune transfer eval (task counts not in abstract); metric score drop/gain across scaffolds
- Headline result, with the raw source line quoted: "Models fine-tuned on this data score well under OpenHands but degrade substantially when deployed under any non-training scaffold." and "a controlled plan-source intervention confirms planning quality is a high-leverage component, with gains exceeding the cross-scaffold drops we observe" — [arXiv:2608.06113 abstract]. No numeric drop in abstract.
- Tier: A/F: cross-scaffold transfer race (A) with a planning-component intervention (F)
- Publisher sells a contestant: no
- Status: new; how read: HF search results + arXiv abs curl; confidence medium (no numbers in abstract)

### Agentic Much? Adoption of Coding Agents on GitHub (arXiv:2601.18341) — C
- URL (primary source): https://arxiv.org/abs/2601.18341
- Publisher / who ran it; date: Romain Robbes et al.; submitted 26 Jan 2026, v2 8 Apr 2026
- Harnesses compared (list) and models used; same-model comparison? Cursor, Claude Code, Codex traced via co-authoring/PR traces vs human-only commits (observational, no fixed-model race); no
- Task set and size (tasks x runs/attempts); metric: 128,018 projects; adoption estimated 22.20%-28.66%; commit-level size/type comparisons
- Headline result, with the raw source line quoted: "finding an estimated adoption rate of 22.20%--28.66%" and "commits assisted by coding agents are larger than commits only authored by human developers" — [arXiv:2601.18341 abstract]
- Tier: C observational (GitHub trace study)
- Publisher sells a contestant: no
- Status: new; how read: HF search results + arXiv abs curl; confidence high. Borderline: compares agent-assisted vs human commits more than agent-vs-agent — verify tier in synthesis.

### ShellBench: Models or Harness for Everyday Tasks (arXiv:2611.32946) — adjacent general agents
- URL (primary source): https://arxiv.org/abs/2611.32946
- Publisher / who ran it; date: arXiv authors (HF record); 24 Nov 2026
- Harnesses compared (list) and models used; same-model comparison? 12 models x 5 agent harnesses x 3 reasoning levels; yes crossed; harnesses include Claude Code and OpenClaw (range quoted)
- Task set and size (tasks x runs/attempts); metric: 100 day-to-day tasks from >10M user requests; 53,100 rollouts (20% public-release tasks); metric pass@1 correctness+safety
- Headline result, with the raw source line quoted: "GPT-6.1 Sol passed 61.4% of attempts at about one-sixth of GPT-6 Astra\’s estimated token cost per attempt, while GPT-6 Astra led at 62.5%." and "all harnesses scoring between 42.9 (Claude Code) and 45.2 (OpenClaw) for pass@1" — [HF papers API summary]
- Tier: A same-model different harness on everyday (not purely coding) tasks — flagged adjacent-general; coding-adjacent per OpenClaw rule in common.md scope note
- Publisher sells a contestant: no
- Status: new; how read: HF search 'harness benchmark agents' + HF id fetch; confidence high

### OctoBench: Scaffold-Aware Instruction Following (arXiv:2601.10343)
- URL (primary source): https://arxiv.org/abs/2601.10343
- Publisher / who ran it; date: arXiv authors (HF record); 15 Jan 2026
- Harnesses compared (list) and models used; same-model comparison? Three scaffold types x eight representative models; yes within scaffold-type design (scaffold names not in abstract)
- Task set and size (tasks x runs/attempts); metric: 34 environments, 217 tasks, 7,098 checklist items; metric task-solving vs scaffold-compliance gap
- Headline result, with the raw source line quoted: "OctoBench includes 34 environments and 217 tasks instantiated under three scaffold types, and is paired with 7,098 objective checklist items." and "Experiments on eight representative models reveal a systematic gap between task-solving and scaffold-aware compliance" — [HF papers API summary]
- Tier: A/F boundary: scaffold-type comparison (A structure) scored on instruction-following (F-like compliance metric)
- Publisher sells a contestant: no
- Status: new; how read: HF search 'coding agent scaffold benchmark' + HF id fetch; confidence medium (scaffold names/rankings not in abstract)

### ISO-Bench: Coding Agents Optimize Inference Workloads (arXiv:2602.19594)
- URL (primary source): https://arxiv.org/abs/2602.19594
- Publisher / who ran it; date: arXiv authors (HF record); 23 Feb 2026
- Harnesses compared (list) and models used; same-model comparison? Closed and open-source coding agents (names not in abstract); 'agents with identical underlying models differ substantially' — same-model claim in abstract; yes for that subset
- Task set and size (tasks x runs/attempts); metric: 54 tasks from vLLM/SGLang merged PRs; hard (execution) + soft (LLM-judge) metrics vs expert human solutions
- Headline result, with the raw source line quoted: "While evaluating both closed and open-source coding agents, we find no single agent dominates across codebases." and "agents with identical underlying models differ substantially, suggesting scaffolding is as important as the model." — [HF papers API summary]
- Tier: A/B mixed (same-model subset A, full board B)
- Publisher sells a contestant: no
- Status: new; how read: HF search + HF id fetch; confidence high for claims, medium for agent list

### SWE-Together: Interactive User Sessions (arXiv:2606.29957)
- URL (primary source): https://arxiv.org/abs/2606.29957
- Publisher / who ran it; date: arXiv authors (HF record); 29 Jun 2026
- Harnesses compared (list) and models used; same-model comparison? Frontier coding agents replayed with LLM user simulator (names not in abstract); pairs as published; no
- Task set and size (tasks x runs/attempts); metric: 109 tasks curated from 11,260 recorded sessions; metric final correctness + corrective turns required
- Headline result, with the raw source line quoted: "Experiments with frontier coding agents show that stronger agents generally achieve higher final success rates while requiring fewer interventions" — [HF papers API summary]. No numeric headline in abstract.
- Tier: B (interactive replay; confounded pairs)
- Publisher sells a contestant: no
- Status: new; how read: HF search + HF id fetch; confidence medium

### ProjDevBench: End-to-End Project Development (arXiv:2602.01655)
- URL (primary source): https://arxiv.org/abs/2602.01655
- Publisher / who ran it; date: arXiv authors (HF record); 9 Feb 2026; code https://github.com/zsworld6/projdevbench (HF abstract)
- Harnesses compared (list) and models used; same-model comparison? Six coding agents built on different LLM backends; no
- Task set and size (tasks x runs/attempts); metric: 20 problems, 8 categories; Online Judge + LLM review; metric overall acceptance rate
- Headline result, with the raw source line quoted: "We curate 20 programming problems across 8 categories, covering both concept-oriented tasks and real-world application scenarios, and evaluate six coding agents built on different LLM backends. Our evaluation reports an overall acceptance rate of 27.38%" — [HF papers API summary]
- Tier: B agent+model pairs confounded (small-n: 20 tasks)
- Publisher sells a contestant: no
- Status: new; how read: HF search + HF id fetch; confidence high

### PERFOPT-Bench: Performance Optimization Loop (arXiv:2607.07744)
- URL (primary source): https://arxiv.org/abs/2607.07744
- Publisher / who ran it; date: arXiv authors (HF record); 8 Jul 2026; data https://anonymous.4open.science/r/Dataset-D3CC (HF abstract)
- Harnesses compared (list) and models used; same-model comparison? 7 agent stacks (different LLMs and frameworks); 'changing the agent framework can materially change the same LLM's per-task speedup profile' — same-LLM subset; mixed
- Task set and size (tasks x runs/attempts); metric: 7 long-horizon optimization tasks (small-n); metric verified speedup with hidden correctness + trajectory audit
- Headline result, with the raw source line quoted: "We evaluate 7 agent stacks with different LLMs and agent frameworks on 7 long-horizon optimization tasks." and "no single stack dominates" — [HF papers API summary]
- Tier: B confounded overall, A claim for framework-change subset; small-n flag
- Publisher sells a contestant: no
- Status: new; how read: HF search + HF id fetch; confidence high

### ProgramBench Pro: Rebuild Real-World GUI Applications (arXiv:2612.33947)
- URL (primary source): https://arxiv.org/abs/2612.33947
- Publisher / who ran it; date: arXiv authors (HF record); 21 Dec 2026
- Harnesses compared (list) and models used; same-model comparison? 21 model-effort combinations of 11 frontier models; harness fixed/varied via multi-agent orchestration ablation (names not in abstract); mostly model comparison — scope unclear as harness benchmark
- Task set and size (tasks x runs/attempts); metric: 37 applications, 5 categories; 8-hour black-box rebuild; metric episode score (all checkpoints pass)
- Headline result, with the raw source line quoted: "Across 21 model-effort combinations of 11 frontier models, the best score is 69.1, and 7 models score below 35 at their best configurations" — [HF papers API summary]
- Tier: B/scope unclear: model board with orchestration ablation (F component) — include-if-unsure, do not count as harness race
- Publisher sells a contestant: no
- Status: new; how read: HF search 'frontend coding agents benchmark' + HF id fetch; confidence medium

### StaminaBench: 100-Turn Coding Sessions (arXiv:2606.19613)
- URL (primary source): https://arxiv.org/abs/2606.19613
- Publisher / who ran it; date: arXiv authors (HF record); 17 Jun 2026; code github.com/amazon-science/StaminaBench (HF abstract)
- Harnesses compared (list) and models used; same-model comparison? Six agent harnesses x seven open-source LLMs; yes crossed; 'stronger models exhibit up to a 6x gap between their best and worst harness'
- Task set and size (tasks x runs/attempts); metric: 20 scenarios x 100 turns, REST API built/modified turn-by-turn; metric consecutive passed turns before failure
- Headline result, with the raw source line quoted: "(3) a good harness is required for strong performance: stronger models exhibit up to a 6x gap between their best and worst harness, while weaker models fail with any harness." and "(1) all the tested models fail within 5-6 turns" — [HF papers API summary]
- Tier: A same-model different harness (crossed)
- Publisher sells a contestant: no (Amazon Science benchmark code — no Amazon agent in race stated)
- Status: new; how read: HF search 'coding agent multi-turn benchmark' + HF id fetch; confidence high

### LoCoBench-Agent: Long-Context Interactive Agent Eval (arXiv:2511.13998) — scope unclear
- URL (primary source): https://arxiv.org/abs/2511.13998
- Publisher / who ran it; date: arXiv authors (HF record); 17 Nov 2025
- Harnesses compared (list) and models used; same-model comparison? Models evaluated in one fixed 8-tool agent framework (scaffold fixed) — model board, not harness race; scope unclear
- Task set and size (tasks x runs/attempts); metric: Extends LoCoBench 8,000 scenarios to interactive multi-turn; 10K-1M context; 9 metrics
- Headline result, with the raw source line quoted: "Our framework provides agents with 8 specialized tools (file operations, search, code analysis) and evaluates them across context lengths ranging from 10K to 1M tokens" — [HF papers API summary]. No two-harness results line in abstract.
- Tier: E/F-adjacent (single fixed harness, models compared) — list as scope unclear, do not count as A/B
- Publisher sells a contestant: no
- Status: new; how read: HF searches + HF id fetch; confidence medium

### SWE-Interact: User-Driven Long-Horizon Sessions (arXiv:2606.30573)
- URL (primary source): https://arxiv.org/abs/2606.30573
- Publisher / who ran it; date: arXiv authors (HF record); 29 Jun 2026
- Harnesses compared (list) and models used; same-model comparison? Frontier + open-weight models under user simulator (names in findings: Opus 4.8, GPT 5.5 as strongest); single-turn baseline vs interactive arm; mostly model board — harness names not in abstract
- Task set and size (tasks x runs/attempts); metric: Multi-turn vague-to-full spec tasks (counts not in abstract); metric solve rate single-turn vs SWE-Interact
- Headline result, with the raw source line quoted: "the best-performing models solve roughly 50% of single-turn baseline tasks but only 25% of the corresponding SWE-Interact tasks" — [HF papers API summary]
- Tier: B/scope unclear (interaction-condition comparison, not named-harness race in abstract)
- Publisher sells a contestant: no
- Status: new; how read: HF search + HF id fetch; confidence medium

### MTAC-IFBench: Instruction-Following in Multi-Turn Agentic Coding (arXiv:2609.14992)
- URL (primary source): https://arxiv.org/abs/2609.14992
- Publisher / who ran it; date: arXiv authors (HF record); 14 Sep 2026
- Harnesses compared (list) and models used; same-model comparison? Existing code agents (names/count not in abstract) on process-instruction following; pairs as published; no
- Task set and size (tasks x runs/attempts); metric: Multi-turn progressive tasks, avg 7.04 turns, 91.33 constraints/instance, 6+18 categories; metric checklist pass (verification scripts + judge)
- Headline result, with the raw source line quoted: "MTAC-IFBench identifies significant deficiencies in existing code agents in multi-turn instruction-following, with their performance degrading rapidly as the interaction session grows longer." — [HF papers API summary]. No numeric headline in abstract.
- Tier: B (agent board on compliance metric)
- Publisher sells a contestant: no
- Status: new; how read: HF searches + HF id fetch; confidence medium

### SWE-Bench ProMax: Multilingual Refactoring (arXiv:2608.09802)
- URL (primary source): https://arxiv.org/abs/2608.09802
- Publisher / who ran it; date: arXiv authors (HF record); 10 Aug 2026; data https://huggingface.co/datasets/swe-bench-promax/SWE-Bench-ProMax (HF abstract)
- Harnesses compared (list) and models used; same-model comparison? Frontier models under two agent scaffolds (names not in abstract); yes within model for the two-scaffold arm
- Task set and size (tasks x runs/attempts); metric: 170 instances, 7 languages, avg 11.4 files / 261.6 LOC per instance; metric resolve rate
- Headline result, with the raw source line quoted: "Experiments with frontier models under two agent scaffolds show that the best model achieves only 41.2% resolve rate" — [HF papers API summary]
- Tier: A structure (two scaffolds) but scaffold split not in abstract — verify from full text; counted A-structure, outcome unverified per scaffold
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch; confidence medium

### SLUMP / Emergent Specification (arXiv:2603.17104)
- URL (primary source): https://arxiv.org/abs/2603.17104
- Publisher / who ran it; date: arXiv authors (HF record); 17 Mar 2026
- Harnesses compared (list) and models used; same-model comparison? Claude Code and Codex (2 platforms) x emergent-spec vs single-shot control; plus ProjectGuard layer on Claude Code; yes within platform
- Task set and size (tasks x runs/attempts); metric: 20 ML papers (10 ICML 2025 + 10 NeurIPS 2025), 371 components, ~60 progressive requests/task; metric component faithfulness (5-level rubric)
- Headline result, with the raw source line quoted: "the single-shot specification control achieves higher overall implementation fidelity on 16/20 and 14/20 papers, respectively" [Claude Code, Codex] and "On Claude Code, ProjectGuard recovers 90% of the faithfulness gap, increases fully faithful components from 118 to 181, and reduces severe failures from 72 to 49." — [HF papers API summary]
- Tier: A/F: two-harness condition comparison (A) with mitigation ablation (F)
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch; confidence high

### FormulaCode: Agentic Optimization on Large Codebases (arXiv:2603.16011) — scope unclear
- URL (primary source): https://arxiv.org/abs/2603.16011
- Publisher / who ran it; date: arXiv authors (HF record); 16 Mar 2026; site https://formula-code.github.io (HF abstract)
- Harnesses compared (list) and models used; same-model comparison? Frontier LLM agents (names/count not in abstract); performance-optimization board; harness split not in abstract — scope unclear
- Task set and size (tasks x runs/attempts); metric: 957 bottlenecks from scientific Python repos, avg 264.6 workloads/task; multi-objective correctness+performance
- Headline result, with the raw source line quoted: "FormulaCode comprises 957 performance bottlenecks mined from scientific Python repositories on GitHub" — [HF papers API summary]. No harness-vs-harness line in abstract.
- Tier: B/scope unclear — include-if-unsure, verify harness column from site/paper before counting
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch; confidence low-medium

### Search-Engine Bench (arXiv:2612.16984, inside 'Can Coding Agents Build Search Engines?')
- URL (primary source): https://arxiv.org/abs/2612.16984
- Publisher / who ran it; date: arXiv authors (HF record); 10 Dec 2026
- Harnesses compared (list) and models used; same-model comparison? Proprietary + open-weight LLMs paired with widely used coding-agent harnesses (names not in abstract); pairs; no
- Task set and size (tasks x runs/attempts); metric: 47 tasks across search stack; public-validation vs private held-out queries; metric quality/latency/resource balance
- Headline result, with the raw source line quoted: "Each task separates interactive development on public validation data from isolated evaluation on private held-out queries. We further evaluate representative proprietary and open-weight LLMs paired with widely used coding-agent harnesses." — [HF papers API summary]. No numeric headline in abstract excerpt seen.
- Tier: B pairs confounded
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch; confidence medium

### AgentSWE: Building Agents as Commissions (arXiv:2610.13361)
- URL (primary source): https://arxiv.org/abs/2610.13361
- Publisher / who ran it; date: arXiv authors (HF record); 9 Oct 2026
- Harnesses compared (list) and models used; same-model comparison? Range of coding agents across models and harnesses (names not in abstract); pairs; no
- Task set and size (tasks x runs/attempts); metric: 25 tasks, 3 lifecycle stages (Creation/Editing/Optimization); metric held-out acceptance under requirement rubrics / hard gates
- Headline result, with the raw source line quoted: "Evaluating a range of coding agents across models and harnesses, we find that none comes close to delivering what a requirement asks for" — [HF papers API summary]. No numeric headline in abstract.
- Tier: B pairs
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch; confidence medium

### CooperBench: Collaborative Coding / Curse of Coordination (arXiv:2601.13295)
- URL (primary source): https://arxiv.org/abs/2601.13295
- Publisher / who ran it; date: arXiv authors (HF record); 19 Jan 2026
- Harnesses compared (list) and models used; same-model comparison? State-of-the-art coding agents in pairs vs solo (system names not in abstract); collaboration condition, not harness race — scope unclear
- Task set and size (tasks x runs/attempts); metric: >600 tasks, 12 libraries, 4 languages, expert tests; metric joint success solo vs paired
- Headline result, with the raw source line quoted: "agents achieve on average 30% lower success rates when working together compared to performing both tasks individually" — [HF papers API summary]
- Tier: C-like observational condition comparison / scope unclear for harness ranking — include-if-unsure
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch; confidence medium

### FeatureBench: Complex Feature Development (arXiv:2602.10975)
- URL (primary source): https://arxiv.org/abs/2602.10975
- Publisher / who ran it; date: arXiv authors (HF record); 11 Feb 2026
- Harnesses compared (list) and models used; same-model comparison? Agentic systems incl. Claude 4.5 Opus (74.4% SWE-bench reference point); pairs as published; no
- Task set and size (tasks x runs/attempts); metric: 200 tasks, 3,825 environments, 24 repos (v1); metric resolve rate
- Headline result, with the raw source line quoted: "the state-of-the-art agentic model, such as Claude 4.5 Opus, which achieves a 74.4% resolved rate on SWE-bench, succeeds on only 11.0% of tasks" — [HF papers API summary]
- Tier: B board (single-model headline; other agents in paper not named in abstract)
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch; confidence medium

### MT-Web2Code: Multi-Turn Regional Reconstruction (arXiv:2608.03474)
- URL (primary source): https://arxiv.org/abs/2608.03474
- Publisher / who ran it; date: arXiv authors (HF record); 4 Aug 2026
- Harnesses compared (list) and models used; same-model comparison? 13 frontier coding agents (names not in abstract); pairs; no
- Task set and size (tasks x runs/attempts); metric: 102 tasks, 16 domains; dual-axis metric (regional fidelity VLM rubric + pixel-grounded preservation)
- Headline result, with the raw source line quoted: "Experiments on 13 frontier coding agents reveal that current agents struggle to faithfully reconstruct target regions while preserving unaffected content" — [HF papers API summary]. No numeric headline in abstract.
- Tier: B agents board
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch; confidence medium

### Continual Harness Evolution / Forgetting (arXiv:2611.03219) — F
- URL (primary source): https://arxiv.org/abs/2611.03219
- Publisher / who ran it; date: arXiv authors (HF record); 2026; code https://github.com/THU-Agent/continual-harness-evolution (HF abstract)
- Harnesses compared (list) and models used; same-model comparison? Two harness-evolution methods x DeepSeek-V4-Flash-0731 example; evolution-direction comparison inside methods; within-model yes
- Task set and size (tasks x runs/attempts); metric: 3 SE datasets -> 6 evolution directions; metric retained accuracy after sequential evolution
- Headline result, with the raw source line quoted: "with DeepSeek-V4-Flash-0731, Meta-Harness improves its performance on SWE-Bench to 94.0% after evolution. However, after further evolution on FeatureBench, its performance on SWE-Bench drops to 32.0% by the fifth round, corresponding to a 66% relative decrease." — [HF papers API summary]
- Tier: F harness-evolution ablation (scope unclear as product ranking); cites/is cited with Meta-Harness line
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch via Semantic Scholar references of Freehand; confidence high

### Mid-Harness: Action Verification at the Model-Harness Boundary (arXiv:2609.39982) — F
- URL (primary source): https://arxiv.org/abs/2609.39982
- Publisher / who ran it; date: arXiv authors (HF record); 2026
- Harnesses compared (list) and models used; same-model comparison? TMAX-9B generator with/without Mid-Harness sampling+verification (GPT-5.6 Sol verifier; TMAX-9B verifier); 'across additional models, benchmarks, and harnesses' (names not in abstract); within-generator yes
- Task set and size (tasks x runs/attempts); metric: TerminalBench-Lite headline; metric Pass@1 + token cost
- Headline result, with the raw source line quoted: "On TerminalBench-Lite, a GPT-5.6 Sol verifier raises Pass@1 from 50.00% for the base agent to 68.03% with 8 sampled actions." — [HF papers API summary]
- Tier: F component (action-scaling layer) inside unchanged harness — scope unclear
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch via Semantic Scholar references of Freehand; confidence high

### StateM: Terminal-Bench 2.1 via Harness Scaling (arXiv:2608.15089)
- URL (primary source): https://arxiv.org/abs/2608.15089
- Publisher / who ran it; date: arXiv authors (HF record); 2026; code github.com/henryqin1997/statem (HF abstract)
- Harnesses compared (list) and models used; same-model comparison? StateM runtime vs reference harness on GPT-5.5/GPT-5.6 Sol/DeepSeek-V4 Flash; same-model arms quoted; yes
- Task set and size (tasks x runs/attempts); metric: Terminal-Bench 2.1 (89 tasks implied by 'all 89 tasks'; 445 trials for headline arm) + BusinessBench transfer; metric accuracy + API spend
- Headline result, with the raw source line quoted: "With GPT-5.6 Sol xhigh, StateM reaches 95.3% raw accuracy across 445 trials and succeeds on all 89 tasks at least once." and "StateM raises GPT-5.5 xhigh to 92.1%, versus 83.1% reference" — [HF papers API summary]
- Tier: F/A boundary: one new runtime vs reference on same models (A structure, single entrant) — publisher-sells-contestant applies
- Publisher sells a contestant: yes (StateM is authors' runtime)
- Status: new; how read: HF id fetch via Semantic Scholar references of HarnessTax; confidence high

### Evo-Harness: Online Harness Learning (arXiv:2608.15071) — F
- URL (primary source): https://arxiv.org/abs/2608.15071
- Publisher / who ran it; date: arXiv authors (HF record); 2026; code https://github.com/A-EVO-Lab/a-evolve/tree/release/evo-harness (HF abstract)
- Harnesses compared (list) and models used; same-model comparison? Frozen agent + Evo-Harness skill compilation vs baselines (names not in abstract excerpt); within-agent yes
- Task set and size (tasks x runs/attempts); metric: Five benchmarks listed (TerminalBench2, SWE-bench, CL-Bench, '-bench' [truncated in record], WebArena-Infinity); metric sequential-task gain
- Headline result, with the raw source line quoted: "we evaluate across five realistic benchmarks (TerminalBench2, SWE-bench, CL-Bench, -bench, WebArena-Infinity)" — [HF papers API summary]. (Record truncates one benchmark name; quoted as-is, do not guess it.)
- Tier: F self-evolving harness component — scope unclear
- Publisher sells a contestant: yes (authors' Evo-Harness is the entrant)
- Status: new; how read: HF id fetch via Semantic Scholar references of HarnessTax; confidence medium

### DeepSWE: Original Long-Horizon Tasks (arXiv:2607.07946)
- URL (primary source): https://arxiv.org/abs/2607.07946
- Publisher / who ran it; date: arXiv authors (HF record); 2026
- Harnesses compared (list) and models used; same-model comparison? Frontier coding agents (names/count not in abstract); pairs; no same-model claim in abstract
- Task set and size (tasks x runs/attempts); metric: 113 tasks, 91 repos, 5 languages, hand-written verifiers; metric solve rate + verifier-vs-judge disagreement
- Headline result, with the raw source line quoted: "When an independent LLM judge re-reviews graded runs, it disagrees with DeepSWE\’s verifier about an order of magnitude less often than with SWE-Bench Pro\’s inherited tests (1.4% versus 32.4%)." — [HF papers API summary]
- Tier: B board (benchmark paper; harness column needs full-text/site check)
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch via Semantic Scholar references of Claw-SWE-Bench; confidence medium. Also DeltaSelect's resampling source (arXiv:2609.19607) — see below.

### WildClawBench: Native-Runtime Long-Horizon Agents (arXiv:2605.10912)
- URL (primary source): https://arxiv.org/abs/2605.10912
- Publisher / who ran it; date: arXiv authors (HF record); 2026
- Harnesses compared (list) and models used; same-model comparison? 19 frontier models inside OpenClaw, Claude Code, Codex, Hermes Agent (actual CLI harnesses, real tools); yes crossed model x harness (subset quoted)
- Task set and size (tasks x runs/attempts); metric: 60 human-authored bilingual multimodal tasks, ~8 min + >20 tool calls each, Docker native runtime; metric overall score (rule + state-audit + judge)
- Headline result, with the raw source line quoted: "the best, Claude Opus 4.7, reaches only 62.2% overall under OpenClaw, while every other model stays below 60%, and switching harness alone shifts a single model by up to 18 points." — [HF papers API summary]
- Tier: A same-model different harness (native-runtime arm)
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch via Semantic Scholar references of Claw-SWE-Bench; confidence high

### Claw-Eval: Trajectory-Aware Agent Evaluation (arXiv:2604.06132) — adjacent general
- URL (primary source): https://arxiv.org/abs/2604.06132
- Publisher / who ran it; date: arXiv authors (HF record); 2026
- Harnesses compared (list) and models used; same-model comparison? 14 frontier models (harness fixed per abstract); model board — scope unclear as harness comparison
- Task set and size (tasks x runs/attempts); metric: 300 tasks, 9 categories, 2,159 rubric items, 3 trials; metrics Completion/Safety/Robustness, Pass@k/Pass^k
- Headline result, with the raw source line quoted: "Experiments on 14 frontier models reveal that: (1) trajectory-opaque evaluation is systematically unreliable, missing 44% of safety violations and 13% of robustness failures" — [HF papers API summary]
- Tier: B/scope unclear (models in one eval suite; general-agent tasks, coding-adjacent only)
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch via Semantic Scholar references of Claw-SWE-Bench; confidence medium

### Meta-Harness: End-to-End Optimization of Harnesses (arXiv:2603.28052) — F
- URL (primary source): https://arxiv.org/abs/2603.28052
- Publisher / who ran it; date: arXiv authors (HF record); 2026
- Harnesses compared (list) and models used; same-model comparison? Discovered harnesses vs hand-engineered baselines; agentic-coding arm on TerminalBench-2 (baseline names not in abstract); within-task yes
- Task set and size (tasks x runs/attempts); metric: Text classification + IMO math (200 problems, 5 held-out models) + TerminalBench-2; metrics accuracy/tokens
- Headline result, with the raw source line quoted: "On agentic coding, discovered harnesses surpass the best hand-engineered baselines on TerminalBench-2." and classification "+7.7 points while using 4x fewer context tokens" — [HF papers API summary]
- Tier: F automatic harness search (scope unclear as product ranking)
- Publisher sells a contestant: yes (Meta-Harness system is authors' entrant)
- Status: new; how read: HF id fetch via Semantic Scholar references of Claw-SWE-Bench; confidence high

### CodeClash: Goal-Oriented Software Engineering Tournaments (arXiv:2511.00839)
- URL (primary source): https://arxiv.org/abs/2511.00839
- Publisher / who ran it; date: arXiv authors (HF record); 2025
- Harnesses compared (list) and models used; same-model comparison? 8 LMs in multi-round tournaments vs each other and expert humans (harness fixed per LM as published); models board — scope unclear
- Task set and size (tasks x runs/attempts); metric: 1,680 tournaments, 25,200 rounds, 6 arenas; metric head-to-head wins / objective attainment
- Headline result, with the raw source line quoted: "We run 1680 tournaments (25,200 rounds total) to evaluate 8 LMs across 6 arenas." and "top models lose every round against expert human programmers" — [HF papers API summary]
- Tier: B/scope unclear (LM tournament in one arena harness; include-if-unsure)
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch via Semantic Scholar references of Claw-SWE-Bench; confidence medium

### DeltaSelect: Affordable A/B Testing for Coding Agents (arXiv:2609.19607) — method, F-adjacent
- URL (primary source): https://arxiv.org/abs/2609.19607
- Publisher / who ran it; date: arXiv authors (HF record); 17 Sep 2026
- Harnesses compared (list) and models used; same-model comparison? Baseline-vs-candidate within one agent (gpt-5.6-luna case study revising skills/instructions); not a cross-harness board
- Task set and size (tasks x runs/attempts); metric: Resampling of DeepSWE published trials (113 tasks); case study 13 evaluations, USD 27.86 recorded cost
- Headline result, with the raw source line quoted: "only 19.5% of tasks (22 of 113) had a fifth-percentile Pearson correlation of at least 0.50 with full-benchmark performance" and "The adopted version cost 58.1% less than the initial version (USD 1.75 versus USD 4.18; p=0.008), while the calibrated score was higher (42.36% versus 36.46%; published-analog variance p=0.326)." — [HF papers API summary]
- Tier: F method for within-agent A/B (scope unclear; tool/method, count separately)
- Publisher sells a contestant: no
- Status: new; how read: HF search + HF id fetch; confidence high

### Agents' Last Exam / ALE (arXiv:2606.05405) — adjacent general, B
- URL (primary source): https://arxiv.org/abs/2606.05405
- Publisher / who ran it; date: arXiv authors (HF record); 2026; 250+ industry experts
- Harnesses compared (list) and models used; same-model comparison? 'Mainstream harness and backbone configurations' (names not in abstract); pairs; no
- Task set and size (tasks x runs/attempts); metric: 1K+ tasks, 55 subfields / 13 industry clusters (O*NET-based); metric full pass rate by tier
- Headline result, with the raw source line quoted: "across mainstream harness and backbone configurations, the average full pass rate is 2.6%" on the hardest tier — [HF papers API summary]
- Tier: B adjacent-general (economically valuable workflows, not coding-specific); include per general-agent coding rule only where tasks are coding — flag
- Publisher sells a contestant: no
- Status: new; how read: HF id fetch via Semantic Scholar references of Freehand; confidence medium

### LongHarness Bench (arXiv:2609.38137) — adjacent long-context, A-structure
- URL (primary source): https://arxiv.org/abs/2609.38137
- Publisher / who ran it; date: arXiv authors (HF record); 2026
- Harnesses compared (list) and models used; same-model comparison? Frontier LM families x four long-context harnesses; yes (‘same underlying model can exhibit markedly different efficiency under different harnesses’)
- Task set and size (tasks x runs/attempts); metric: Four evaluation suites; metric macro-average accuracy + cost/efficiency
- Headline result, with the raw source line quoted: "the best reaches 68% macro-average accuracy across four evaluation suites" — [HF papers API summary]
- Tier: A structure but long-context reasoning tasks, not coding — adjacent; do not count in coding-harness totals without synthesis decision
- Publisher sells a contestant: no
- Status: new; how read: HF search 'same model different harness' + HF id fetch; confidence medium

### SnowPR / Snowflake Cortex Code benchmark (built-in browser capture only, no arXiv id) — update/lead
- URL (primary source): https://www.snowflake.com/en/blog/engineering/Benchmarking-coding-agents/ (built-in browser capture captures/adv-08.txt)
- Publisher / who ran it; date: Snowflake engineering blog; capture read 2026-12-23 (adv-08)
- Harnesses compared (list) and models used; same-model comparison? Cortex Code code-mode + REM mode vs Cursor, Codex, Claude Code; 'opus-5 in four harnesses and haiku-5.5 in three'; yes same-model arms quoted
- Task set and size (tasks x runs/attempts); metric: 65 tasks (62 from their monorepo) x 3 trials; metrics pass@1 / pass@3 + cost per trial
- Headline result, with the raw source line quoted: "With opus-5, all four harnesses pass 84.1% to 85.1% of trials, a spread too small for 65 tasks to detect (Figure 1). They differ in cost instead: Per trial, REM mode cost $6.34, Claude Code $6.51, Cursor $6.93 and code mode $8.19." — [built-in browser capture adv-08.txt]. Also: "It also solved the most tasks at least once, 62 of 65."
- Tier: A same-model different harness (vendor-run, own harness included)
- Publisher sells a contestant: yes (Snowflake sells Cortex Code, a contestant; REM is its internal harness mode)
- Status: new for D2 lane (blog, not paper — flagged for D3/Snowflake owner to avoid double-count); how read: built-in browser capture; confidence high for quoted lines

## Seen in searches but NOT entered as benchmarks (no two-agent results line in abstract, or out of scope)

- GenericAgent (arXiv:2604.17091): single-system paper claiming it 'consistently outperforms leading agent systems' with fewer tokens, but abstract names no compared systems or numbers — not counted; verify from full text if synthesis wants it. How read: HF id fetch via Claw-SWE-Bench references.
- How Do AI Agents Waste Your Money? (arXiv:2611.07238): token-waste framework, 'different harnesses can introduce distinct sources of inefficiency even under the same model and task' and 'remove 41-46% of the model's reasoning while largely preserving task performance across two distinct agent benchmarks' — no named harness pair/scores in abstract; D-adjacent lead, not entered. How read: HF id fetch.
- EVOHARNESSBENCH (arXiv:2609.04280): 802 tasks / 520 tools / 42 skills / 62 agents, harness-expansion forgetting — abstract names no agent systems or scores; harness-evolution testbed, not a harness ranking. Lead only. How read: HF id fetch.
- llvm-harness / llvm-bench (arXiv:2603.20075): 'performance improves by 62%' with harness, mini-agent '+22%' over enhanced SOTA on 334 LLVM bugs, five frontier models — single-domain specialist harness, no named product-harness pair in abstract; specialist lead. How read: HF id fetch.
- Vision2Web (arXiv:2603.26648), RoadmapBench (arXiv:2605.15846), Unified Issue Resolution (arXiv:2608.09072): abstracts seen via HF search snippets only (no id fetch in this lane) — no results line verified; listed as leads, not entries.
- Captures adv-01 (dpaia.dev JetBrains arena: Claude Code 66.0 / Codex CLI 64.7 / Junie CLI rows), adv-02 (liveswebench.ai: SWE-Agent 47.83 / OpenHands 46.89 / Claude Code 39.32 'Aside from Amazon Q, all tools were evaluated using Claude 3.7 Sonnet'), adv-03 (index.openhands.dev: single OpenHands SDK, models compared — out of harness scope), adv-04 (sigmabench.com agent+model board), adv-06 (codereview.withmartian.com) — all web boards owned by D1/D3 lanes; read here only to check for papers, not entered in D2b to avoid double-counting. adv-05 (intelligence.ai) capture contains no arena table. q40–q57 Google captures contain no new arXiv results lines beyond q04/q10/q18 already used in d2-papers.md.

## (a) Leads found but could not open — exact errors

- HF papers API 404 (recorded, then recovered via OpenAlex/arXiv): `HTTP Error 404: Not Found` for arXiv:2608.08654, 2611.41619, 2609.17394, 2611.14952, 2612.33685, and citation neighbours 2609.40303, 2612.25155, 2610.29823, 2609.30725, 2609.11987, 2608.01347, 2611.29242, 2612.10269 (these eight neighbours were NOT otherwise opened in this lane — titles only from Semantic Scholar reference lists; do not treat as empty).
- Semantic Scholar: `ERR HTTP Error 429:` on citations/references for arXiv:2610.04433 (both), arXiv:2607.22585 citations, arXiv:2612.02442 citations — not retried beyond slow spacing used elsewhere; successful neighbours used instead. Full successful sets: references of 2607.22585 (13), 2612.02442 (20), 2608.08654 (2) + citations (3), 2606.12344 references (20) + citations (partial, 12 shown), 2612.05657 (HarnessTax) references (20) + citations (3).
- OpenAlex full-text search for `2612.33685` returned count 0 (id exists only on arXiv abs, fetched by curl HTTP 200) — recorded as index lag, not absence.
- HF search `?q=JoyFrontBench` and `?q=2611.14952` returned no HF paper record (empty) — resolved via OpenAlex W7226028469 + arXiv abs.
- arXiv abs curls succeeded (HTTP 200) for every advisor id tried, with 2-3 s pauses; no 429 encountered in this lane's abs fetches (contrast d2-papers.md 429s on export.arxiv.org API).

## (b) Search queries / APIs used (do not repeat)

HF papers API (`https://huggingface.co/api/papers/{id}` for all 17 advisor ids + ~60 candidate/neighbour ids; `/api/papers/search?q=`): 'coding agent harness comparison' (120 hits), 'same model different harness' (96), 'coding agent scaffold benchmark' (120), 'harness benchmark agents' (120), 'Claude Code OpenCode comparison benchmark' (120), 'frontend coding agents benchmark' (120), 'multi-agent coding benchmark collaboration' (120), 'coding agent multi-turn benchmark' (120), plus title/id searches 'MCP vs CLI coding agent', 'JoyFrontBench', 'Model or Scaffold Decomposing', 'Coding Agents Have Converged', '2612.33685'.
OpenAlex (`api.openalex.org/works?search=` + `/works/{W-id}` + DOI lookup `10.48550/arXiv.{id}`): 'MCP vs CLI scaffoldings coding agent' (297, found W7202211081 + Zenodo W7223776529 + MICA W7223803826), 'JoyFrontBench' (1, W7226028469), 'Model or Scaffold?…' (W7242007881), 'Coding Agents Have Converged…' (W7213403503), '2612.33685' (0).
arXiv abs curl (`https://arxiv.org/abs/{id}`): 2607.10569, 2605.24110, 2609.32662, 2601.18341, 2606.17799, 2604.03515, 2608.06113, 2610.34298, 2608.08654, 2611.14952, 2610.04433, 2612.02442, 2606.12344, 2612.02506, 2612.13254, 2611.20882, 2607.20911, 2608.00267, 2612.33685.
Semantic Scholar Graph (`api.semanticscholar.org/graph/v1/paper/{arXiv:id}/{citations|references}?fields=title,externalIds,year&limit=20`, 2-3 s spacing): seeds 2610.04433, 2607.22585, 2612.02442, 2608.08654, 2606.12344, 2612.05657 (HarnessTax). New ids harvested: 2609.32459, 2610.32483, 2610.20344, 2610.34577, 2609.39982, 2611.03219, 2608.15089, 2608.15071, 2607.07946, 2605.10912, 2604.17091, 2604.06132, 2603.28052, 2511.00839, 2610.34298, 2612.25155 (unopened), 2610.29823 MemoryTax (unopened, HarnessTax citer), 2609.11987 Harness-or-Model private suite (unopened, HarnessTax reference), 2608.01347 Prompt-Induced Waste (unopened), 2609.30725 Cost-Inefficient Behaviors (unopened), 2612.11844 Coding2Anything (title only), 2612.10269 Relay-Router (unopened), 2611.29242 Edit-Dependency Mismatch (unopened).
gh read-only: `gh repo view microsoft/FreeHand`, `microsoft/Loopsbench`, `opensquilla/claw-swe-bench` (resolves TokenRhythm/claw-swe-bench).
Captures re-read: captures/INDEX.txt + adv-01..08.txt, q04.txt, q10.txt, q18.txt, q40.txt–q57.txt (grep for arxiv ids and paper titles; only q04/q10/q18 carried paper results lines).

Scratch: work/D2b/hf_ids.json, oa_missing.json, arxiv_abs.json, hf_search.json, cands.json, cite_neighbours.json.

## Addendum (second pass, same lane): previously unopened citation neighbours now opened via arXiv abs

### Harness or Model? Isolating the Harness Effect with a Private Suite (arXiv:2609.11987)
- URL (primary source): https://arxiv.org/abs/2609.11987
- Publisher / who ran it; date: arXiv authors; submitted 8 Sep 2026 (arXiv abs). Revision corrects an August 2026 manuscript (self-reported telemetry defect) — version matters, cite this revision.
- Harnesses compared (list) and models used; same-model comparison? claude-agent-sdk vs deepagents on claude-opus-4-8, and openai-codex SDK vs deepagents on gpt-5.5 (paired same-model contrasts); side cells gemini-3.5-flash, deepseek-v3.2; yes
- Task set and size (tasks x runs/attempts); metric: private contamination-controlled suite, 256 repository + post-cutoff contest tasks (same 80 tasks in the two paired contrasts); 792 of 800 planned runs graded; metric resolve rate + re-priced cost/solved task (observed usage)
- Headline result, with the raw source line quoted: "Neither contrast resolves an average advantage for either harness: -1.25 pp for Opus 4.8 (48.8% vs 50.0%, task-bootstrap 95% CI [-10.0, +7.5]) and +1.25 pp for GPT-5.5 (55.6% vs 54.4%, CI [-4.4, +6.9])." and "the neutral harness cost 1.3 to 1.6 times as much per solved task on Opus 4.8 and 1.2 times on GPT-5.5" — [arXiv:2609.11987 abstract]. Caveat in abstract: "On the Anthropic account 58 runs left no usage record, and allocating that spend to either cell would move the Opus ratio between 0.7 and 2.3, so the billed ordering is unresolved."
- Tier: A same-model different harness (private suite — reproducibility limited to released orchestrator/oracle/code, tasks stay private)
- Publisher sells a contestant: no
- Status: new; how read: arXiv abs curl (HF 404, Semantic Scholar HarnessTax reference); confidence high. Harvested via HarnessTax (arXiv:2612.05657) references.

### How Much of a Harness Does a Strong Agent Need for MLE? (arXiv:2609.40303) — F
- URL (primary source): https://arxiv.org/abs/2609.40303
- Publisher / who ran it; date: arXiv authors; submitted 30 Sep 2026
- Harnesses compared (list) and models used; same-model comparison? Open-source SOTA MLE harnesses vs minimal-harness baseline (single session, read/write/bash primitives), same frontier LLM backbone, equal time budget; yes. Harness names not in abstract.
- Task set and size (tasks x runs/attempts); metric: current MLE benchmarks (counts not in abstract); metric leaderboard score under equal time
- Headline result, with the raw source line quoted: "under an equal time budget and the same frontier LLM backbone, open-source state-of-the-art harnesses provide no advantages over a single session of a minimal-harness coding agent baseline, pointing to the backbone as the primary driver for performance" — [arXiv:2609.40303 abstract]
- Tier: F/A boundary: minimal-vs-elaborate harness ablation on MLE tasks (coding-adjacent ML engineering) — scope unclear for pure-coding totals
- Publisher sells a contestant: no
- Status: new; how read: arXiv abs curl (HF 404; Semantic Scholar Freehand reference); confidence medium (no numbers/names in abstract)

### MemoryTax: The Bitter Lesson of Agent Memory (arXiv:2610.29823) — D/F, tiny-n
- URL (primary source): https://arxiv.org/abs/2610.29823
- Publisher / who ran it; date: arXiv authors; submitted 21 Oct 2026
- Harnesses compared (list) and models used; same-model comparison? Three coding agents (Pi, Codex, Claude Code) each with GPT-4o-mini, GPT-6 Luna, Claude Opus 5.5; four memory methods (full context, BM25, Mem0, Zep); yes crossed
- Task set and size (tasks x runs/attempts); metric: one LoCoMo conversation (419 turns, 152 questions), one run per cell (authors: "short empirical study"); metric accuracy + rollout cost
- Headline result, with the raw source line quoted: "With Claude Opus 5.5, Pi tops the cost-accuracy frontier, scoring 99% for less than half the cost of full context; its one miss is a wrong answer key." and "Mem0 beats full context only with GPT-4o-mini, and its build alone costs more than a whole full-context rollout." — [arXiv:2610.29823 abstract]
- Tier: D overhead/cost-accuracy (memory component F) — tiny-n flag (1 conversation); harvested as HarnessTax citer
- Publisher sells a contestant: no
- Status: new; how read: arXiv abs curl; confidence high for quoted lines, low generalizability by design

### Analyzing Cost-Inefficient Behaviors in Coding Agents (arXiv:2609.30725)
- URL (primary source): https://arxiv.org/abs/2609.30725
- Publisher / who ran it; date: arXiv authors; submitted 25 Sep 2026, v4 revised 17 Dec 2026
- Harnesses compared (list) and models used; same-model comparison? Claude Code and Mini-SWE-Agent trajectories (1,200 across four configurations, SWE-bench Verified); three mitigation strategies (structure-aware retrieval, agent-synthesized skills, developer-designed skills) over 13k trajectories (held-out Verified + Pro); models incl. Sonnet 4.6, Qwen3.5-Plus in mitigation arms; mixed
- Task set and size (tasks x runs/attempts); metric: SWE-bench Verified/Pro; metric cost share of three waste behaviors + mitigation cost change
- Headline result, with the raw source line quoted: "The three behaviors affect 68.67%--98.00% of coding tasks and account for up to 22.77% of task cost." and "developer-designed skills are the most consistent, robustly reducing cost by up to 41.11% in five of eight settings" — [arXiv:2609.30725 abstract]
- Tier: D overhead/cost with F mitigations (two-harness trajectory study; cost is the outcome)
- Publisher sells a contestant: no
- Status: new; how read: arXiv abs curl (Semantic Scholar HarnessTax reference); confidence high

### CLI-First in One Product (arXiv:2612.25155) — F, single-harness interface study
- URL (primary source): https://arxiv.org/abs/2612.25155
- Publisher / who ran it; date: single-author industrial experience report (personal-finance app, solo developer with coding agents); submitted 11 Oct 2026, v2 revised 18 Dec 2026
- Harnesses compared (list) and models used; same-model comparison? One agent harness (unnamed) x two models from one provider; protocol (CLI vs curated MCP server) x instruction (help-only vs one-page command sheet) x composition; yes within harness — not a cross-harness race
- Task set and size (tasks x runs/attempts); metric: six tasks on one private product; metric cost of CLI vs MCP arms; no person reviewed runs (abstract caveat)
- Headline result, with the raw source line quoted: "Agents that learned the CLI from its help cost 1.6 to 2 times as much as agents given the curated MCP server. With a one-page command sheet, the CLI cost about as much as the server on chains of dependent steps for the stronger model, and composed scripts cost 36-39% less on two tasks that repeat an operation." — [arXiv:2612.25155 abstract]
- Tier: F interface/instruction ablation inside one harness (scope unclear); cites MCP-vs-CLI (arXiv:2608.08654) per Semantic Scholar
- Publisher sells a contestant: no (authors' own product is the testbed, agents are not theirs)
- Status: new; how read: arXiv abs curl; confidence high

### Prompt-Induced Waste in Coding Agents (arXiv:2608.01347) — no numbers in abstract
- URL (primary source): https://arxiv.org/abs/2608.01347
- Publisher / who ran it; date: arXiv authors; submitted 2 Aug 2026, v6 revised 10 Sep 2026
- Harnesses compared (list) and models used; same-model comparison? Prompt wording x inference effort x harness policy as interacting factors (harness/model names and counts not in abstract); design not extractable from abstract
- Task set and size (tasks x runs/attempts); metric: metric defined as cost per successful task from trajectory; sizes not in abstract
- Headline result, with the raw source line quoted: "Controlled experiments show that prompt wording can change reasoning and verification behavior without changing the task, that additional inference effort can help on difficult tasks but can also add cost without benefit, and that the value of an efficiency intervention can change when the harness changes." — [arXiv:2608.01347 abstract]. No numeric harness-vs-harness result in abstract — lead only, do not count without full text.
- Tier: F/D-adjacent (interaction study) — listed, not counted
- Publisher sells a contestant: no
- Status: new lead; how read: arXiv abs curl; confidence high that abstract has no numbers

### Edit-Induced Dependency Mismatch (arXiv:2611.29242) — process study, not a ranking
- URL (primary source): https://arxiv.org/abs/2611.29242
- Publisher / who ran it; date: arXiv authors; submitted 22 Nov 2026, v2 revised 18 Dec 2026
- Harnesses compared (list) and models used; same-model comparison? deepseek-v4-flash on DeepSWE + SWE-bench Verified, Qwen3.8-Flash on FeatureBench (trajectory corpora); explicit dependency-review prompt intervention; no cross-harness race
- Task set and size (tasks x runs/attempts); metric: benchmark tasks (counts in paper, not abstract); metric terminal omissions, blinded human audit of DeepSWE runs
- Headline result, with the raw source line quoted: "An explicit dependency-review prompt reduces terminal omissions under the tested conditions" — [arXiv:2611.29242 abstract]. No numeric effect size in abstract.
- Tier: F prompt-intervention process study (Claw-SWE-Bench citer) — lead, not counted as benchmark ranking
- Publisher sells a contestant: no
- Status: new lead; how read: arXiv abs curl; confidence medium

### Relay-Router / TwinRouterBench (arXiv:2612.10269) — adjacent routing, not harness comparison
- URL (primary source): https://arxiv.org/abs/2612.10269
- Publisher / who ran it; date: arXiv authors; submitted 7 Dec 2026
- Harnesses compared (list) and models used; same-model comparison? Model pairs (strong/weak) with router vs 8 mainstream routing baselines; 'cross-harness multi-agent evaluations' mentioned but harness names not in abstract; no
- Task set and size (tasks x runs/attempts); metric: TwinRouterBench* (simulator-grounded; size in paper not abstract); metric pass rate at actual cost
- Headline result, with the raw source line quoted: "Across three model pairs in single-turn, multi-turn, and cross-harness multi-agent evaluations on TwinRouterBench*, Relay-Router matches strong-model pass rates (-0.5% on average, -2.1% at worst) while cutting mean actual cost by about 42% (up to 62%)." — [arXiv:2612.10269 abstract]
- Tier: scope unclear (model-routing system, not coding-harness ranking) — lead only
- Publisher sells a contestant: yes (Relay-Router is authors' system) for the routing contest, no for harness ranking
- Status: new lead; how read: arXiv abs curl (Claw-SWE-Bench citer); confidence medium

### Coding2Anything (arXiv:2612.11844) — survey, no new race
- URL (primary source): https://arxiv.org/abs/2612.11844
- Publisher / who ran it; date: arXiv authors; submitted 6 Dec 2026, v2 revised 10 Dec 2026
- Harnesses compared (list) and models used; same-model comparison? Review across seven domains (media, interactive worlds, physical control) — no new head-to-head runs in abstract
- Task set and size (tasks x runs/attempts); metric: —
- Headline result, with the raw source line quoted: "We review representative systems, methods, and benchmarks across seven domains, examining what generated code controls, how it is executed, and how its outcomes are evaluated." — [arXiv:2612.11844 abstract]
- Tier: E-adjacent survey (HarnessTax citer) — lead-source only, do not count
- Publisher sells a contestant: no
- Status: new lead; how read: arXiv abs curl; confidence high

Correction to (a) above: the eight neighbours listed as "NOT otherwise opened" (2609.40303, 2612.25155, 2610.29823, 2609.30725, 2609.11987, 2608.01347, 2611.29242, 2612.10269) plus 2612.11844 have now been opened via arXiv abs in this addendum; the 404s were HF-only. Remaining unopened from that harvest: none. Semantic Scholar 429s for seeds 2610.04433/2607.22585-citations/2612.02442-citations remain as recorded.
