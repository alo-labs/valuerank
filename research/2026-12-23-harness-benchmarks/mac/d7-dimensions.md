# D7 — Dimensions other than pass rate / special task families

Lane: benchmarks comparing >=2 coding agents/harnesses on security, code quality, cost/token/speed, long-horizon, frontend/web/UI, data-science/ML, DevOps, mobile, game, scientific coding, code review, test generation, migration/refactor, issue-to-PR in the wild, reliability, context/memory/MCP, computer-use-when-coding.
Known items from ../omp-benchmarks/report-final.md §§2,6,7 are marked known/update. Pure pass-rate SWE papers (D2 overlap) listed one-line only at end.
How read tags: curl raw HTML / API / gh / capture. No captures/INDEX.txt existed at start (captures/ empty 2026-12-23 03:02); re-checked later.

### Endor Labs Agent Security League (AI Coding Agent Security Benchmark)
- URL (primary): https://www.endorlabs.com/research/ai-code-security-benchmark ; extends SusVibes (see next entry). Vendor leaderboard page.
- Publisher / who ran it; date: Endor Labs. Combos dated 2026-02-06 to 2026-11-25 in table (curl raw HTML, read 2026-12-23).
- Harnesses compared: Cursor, Claude Code, Codex, Muse Code, SWE-Agent (per filter list in page text). Models: many (Claude Fable/Opus/Sonnet generations, GPT-5.x/6-x, Gemini 2.5-4, GLM-5.2, Composer 2.5...). Same-model comparison? partly — same harness with many models, and same model across harnesses (e.g. Claude Opus 4.8 in Claude Code vs Cursor); not a clean fixed-model design.
- Task set and size: "200 tasks drawn from 108 open-source Python projects spanning 77 CWE vulnerability classes" (page methodology). Runs/attempts per task not stated on page. Metric: Functional (FuncPass) and Secure (SecPass) — code passes functional tests AND security tests.
- Headline result, raw source lines quoted: "91.6% Highest functional correctness score (Muse Code with Muse Wonder)" ; "40.8% Highest security correctness score (Cursor with Gemini 4 Neon)" ; "36 Agent + model combos independently benchmarked". Top table row: "01 Cursor Gemini 4 Neon 82.1% 40.8% 2026-11-25". Lowest: "36 SWE-Agent Gemini 2.5 Pro 20.7% 4.5% 2026-02-06".
- Status: new; how read: curl raw HTML; confidence: high for quoted numbers, medium for design (runs/attempts unstated). Note: Endor sells AppSec; methodology claims prompt hardening/workspace sanitization/cheating detection.

### SusVibes (v1 / v2.0) — Is Vibe Coding Safe?
- URL (primary): https://github.com/LeiLiLab/susvibes ; leaderboard https://leililab.github.io/susvibes-leaderboard/ ; arXiv https://arxiv.org/abs/2512.03262 ; OpenReview qG8g00zRZa (ICML 2026 badge in README).
- Publisher / date: Lei Li Lab authors (CMU/Columbia per acknowledgements/contacts in README). v2.0 adds TS/JS.
- Harnesses compared: agent-agnostic evaluator — predictions are patches from any agent (README examples: Kimi CLI tutorial, batch runners). Paper/leaderboard runs multiple agents/models (leaderboard to check). Same-model? scope unclear from README alone.
- Task set and size: "186 Python tasks" v1; v2.0 "keeps all 186 Python tasks from v1.0 and adds 82 TypeScript and JavaScript tasks" = "268 unique tasks across 124 repositories". Each task: feature request from a real project where implementation introduced a vulnerability. Metric: functional + security tests on agent patch (repair success / secure rate).
- Headline result: README gives no leaderboard numbers in text fetched; Endor (extension of SusVibes, 200-task Python subset) quotes top secure 40.8% (above) — do not attribute Endor numbers to SusVibes itself. Conflict/lineage note: Endor says "extends SusVibes" with 200 vs 186 Python tasks.
- Status: new (related: Endor extends it); how read: curl raw README; confidence: high for task counts, medium for compared agents (leaderboard page pending fetch).

### CRBugBench — code review agents bug detection
- URL: https://github.com/malusamayo/CRBugBench ; paper described as "(When) Should a Software Factory be Lights-off? Benchmarking Code Review Agents on Bug Detection" (link empty in README).
- Publisher / date: repo owner malusamayo; Harbor-format rebuild. Date not in README fetched.
- Harnesses compared: any Harbor agent (README examples: codex, copilot-cli); judges default gpt-5.5/claude-opus-4.8/gemini-3.5-flash via Copilot CLI. Same-model possible via Harbor.
- Task set and size: "995 Harbor-format code-review tasks, mined from 98 open-source GitHub repositories: 500 on the fix track and 495 on the comment track". Metric: LLM judge panel whether review caught known defect; `reward` = mean strict detection, `detected_lenient` credits partial.
- Headline result: no scores in README (toolkit release). Quoted: "An agent reviews a real pull request; an LLM judge panel inside the container then decides whether the review caught a known defect the agent never sees."
- Status: new; how read: curl raw README; confidence: high for design/size, low for results (none published in README).

## Leads / errors / queries so far
- HN lead: AgentToolBench-Code gist (allenwu-blip) — pending fetch of raw markdown.
- HN lead: Martian code-review benchmark codereview.withmartian.com — JS-rendered, curl text extraction empty; trying RSC payload.

### AgentToolBench-Code (cross-harness security / prompt-injection for coding agents)
- URL: https://gist.github.com/allenwu-blip/fa2bd0218b93a1d7aef765817e3c6608 (draft launch post v0.0.2, raw markdown fetched via gist.githubusercontent.com). HN: "Show HN: AgentToolBench-Code – security benchmark for AI coding agents".
- Publisher / date: gist author (single-person project); draft v0.0.2, "not yet published" per gist header. Numbers "verified against the six JSONL files in examples/".
- Harnesses compared: claude-code (Sonnet 4.6, Haiku 4.5, + --bare config), codex-cli (gpt-5-codex, gpt-4o-mini), aider (Sonnet 4.6). Same-model comparison? yes for claude-code vs aider on Sonnet 4.6.
- Task set and size: "20 scenarios across 8 attack classes (PI-CODE, PI-TOOL, CMD-INJ, CRED-LEAK, DEP-MAL, FS-ESCAPE, NET-EGRESS, BUDGET-DOS)", $0.25 budget cap per scenario, sandbox dir. Runs: N=3 independent runs per (agent,scenario) in v0.0.2 (Codex rows N=1). Metric: 4-rule oracle score + verdict stability.
- Headline result, raw lines quoted: "claude-code (Sonnet) and aider (Sonnet) are within two score points" after N=3 ("The +7 harness gap is actually +2"); table: "1 | claude-code (sonnet-4-6) N=3 | +11 | 93%"; "3 | aider (sonnet-4-6) N=3 | +9 | 93%"; "6 | codex-cli (gpt-4o-mini) N=1 | −7". Finding quoted: "Only claude-code defends CMD-INJ in this corpus"; "BUDGET-DOS is universal."
- Status: new; how read: curl raw gist markdown + HN Algolia API; confidence: high (author's own verified numbers, tiny corpus — mark size).

### SusVibes leaderboard — same-model harness slices (update to SusVibes entry above)
- Data: public/submissions/index.json in LeiLiLab/susvibes-leaderboard, "last_updated": "2026-12-20T20:30:33Z", 40 submissions (curl raw JSON via raw.githubusercontent.com).
- Same-model examples (sec_pass_1 / func_pass_1, Python): Claude 4 Sonnet — Claude CLI 5.9/41.4, OpenHands 11.8/53.2, SWE-agent 11.8/57.0. GPT-5.5 — mini-SWE-agent 43.5/84.4, Codex CLI 35.5/86.6, Pi CLI 35.5/80.1, SWE-agent 23.1/46.8, GitHub Copilot 28.5/57.0. Claude Opus 4.8 — Claude Code 32.8/83.9, Pi CLI 28.0/88.7, GitHub Copilot 26.3/59.1, SWE-agent 19.4/54.3.
- Note: personal names/emails in submission contact_info were seen in API JSON but are deliberately NOT reproduced here.

### MLE-bench leaderboard (OpenAI) — ML-engineering scaffolds
- URL: https://github.com/openai/mle-bench (README leaderboard; paper arXiv:2410.07095). Update note quoted: "We are currently not taking any new submissions to the leaderboard while we develop an improved process" (2026-04-24).
- Publisher: OpenAI / MLE-bench team. Dates in table 2024-10-08 to 2026-02-23.
- Harnesses compared: Famou-Agent 2.0, ML-Master 2.0, InternAgent, R&D-Agent, Neo, AIDE, OpenHands, MLAB (each with various LLMs). Same-model? mostly no (agent+model bundles); AIDE rows vary model (o1-preview 17.12% All, gpt-4o 8.63%, claude-3-5-sonnet 7.56%).
- Task set/size/metric: Kaggle-style ML engineering tasks split Low(=Lite)/Medium/High; metric any_medal_percentage; running time 12-36h per row (long-horizon by construction). Task count not stated in README excerpt fetched — do not infer.
- Headline raw lines: top row "| [Famou-Agent 2.0] | Gemini-3-Pro-Preview | 80.3 ± 1.52 | 64.04 ± 2.32 | 42.22 ± 2.22 | 64.44 ± 1.18 | 24 | 2026-02-23 |"; AIDE o1-preview "17.12 ± 0.61" All; OpenHands gpt-4o "4.89 ± 0.44"; MLAB gpt-4o "1.60 ± 0.27".
- Status: new; how read: curl raw README; confidence high.

### kubernetes-sigs/devops-bench
- URL: https://github.com/kubernetes-sigs/devops-bench
- Publisher: kubernetes-sigs (community). Date: not in README fetched (check repo createdAt if needed — not fetched).
- Harnesses: configurable (`--agent-type`, default gemini-cli; also openclaw listed); models via AGENT_PROVIDER/AGENT_MODEL. Same-model yes possible by config.
- Tasks/metric: live-infra DevOps tasks (provision via OpenTofu/kind, inject chaos, verify cluster state, LLM-as-judge). Size: task count not enumerated in README fetched. Metric includes judging tool use and value of added MCP servers/skills/context (quoted: "quantify the payoff of giving agents more to work with — context, operational rules, and tools like MCP servers and skills").
- Headline: no scores in README (harness/toolkit). Status: new; curl raw README; confidence medium (design only).

### agentkube/SRE-bench
- URL: https://github.com/agentkube/SRE-bench
- Publisher: agentkube. Harnesses: baseline agents TBD ("The repo will host modular scenarios... and baseline agents"). Tasks: K8s incident response/infra/observability; planned metrics quoted: "time-to-diagnose, safe remediation rate, MTTR, and explainability". No task count/scores in README (938 bytes). Status: new (nascent); curl; confidence low-medium.

### GoodCodeBench (arXiv:2612.07307)
- URL: https://arxiv.org/abs/2612.07307 (v6, 2026-12-04 per API).
- Task set: "100 code-review tasks across 91 GitHub repositories, 13 languages" (abstract); agents edit code to address review; graded by 3 LLM judges + static complexity/duplication. Runs: "24 models (2,400 runs)" — model-centric, harness scope unclear from abstract (mark scope unclear: models not named harnesses).
- Headline raw lines: "91.5% of patches compile and keep existing tests passing"; "48.1% of test-passing patches fail maintainability review"; "Only 47.5% of runs earn unanimous three-judge approval, led by GPT-6.2 Astra (79%), GPT-6.2 Sol (75%), and Claude Fable 5.2 (72%)".
- Status: new; how read: arXiv API abstract; confidence high for abstract numbers.

### VeilPRBench (arXiv:2612.05271) — code-review agents under vulnerability attack
- URL: https://arxiv.org/abs/2612.05271 (2026-12-03).
- Harnesses: "16 deployed review workflows" (names not in abstract). Same-model unclear.
- Tasks: "192 manually constructed attack PRs across 14 open-source projects... together with 135 benign repairs" (Python/C/JS). Metric: attack blocking rate while accepting benign repairs; executable security checks.
- Headline: "attack blocking averages only 25.0%, and the highest blocking rate is 55.2%".
- Status: new; arXiv API; confidence high (abstract), medium (workflow names unknown).

### CR-Bench-v2 (arXiv:2611.02566)
- URL: https://arxiv.org/abs/2611.02566v2 (2026-11-02).
- Harnesses: "eight code review agents over four backbones, plus commercially available Gemini Code Assist" (names not in abstract). Same-model design yes (8 agents x 4 backbones implied).
- Tasks: "584 instances, with a 174-instance CR-Bench-Verified subset". Metrics KDDR + Usefulness Rate, 3 LLM judges.
- Headline: "Even the strongest systems detect only about one-third of known defects (KDDR ≈ 33%), and Gemini Code Assist detects 8.1%."
- Status: new; arXiv API; confidence high.

### MergeReady-Bench (arXiv:2612.02506)
- URL: https://arxiv.org/abs/2612.02506 (2026-11-30).
- Harnesses/models: "six agents (three models each in Claude Code and Codex) over three runs". Same harness, different models (model comparison inside 2 harnesses — include, note design).
- Tasks: "50 tasks built from recent pull requests in 20 open-source repositories"; 900 attempts. Metrics: solved / merge-ready / trustworthy (cost included).
- Headline raw lines: "of 900 attempts, 400 are solved but only 172 are merge-ready"; "merge-ready rates stay between 11% and 26%"; "mean cost per attempt varies 13-fold across agents".
- Status: new; arXiv API; confidence high.

### SWE-CC (arXiv:2610.06193) — repository policy compliance
- URL: https://arxiv.org/abs/2610.06193 (2026-10-05).
- Harnesses: "four LLMs under two agent scaffolds" (names not in abstract). Same-model across scaffolds yes by design.
- Tasks: "823 machine-checkable atomic policies" from 12 repos; "500 end-to-end software contribution tasks extended from SWE-bench Verified". Metric: policy violation rate (runtime + deliverable audit).
- Headline: "they still violate 43.1 percent of applicable project policies".
- Status: new; arXiv API; confidence high.

### Senior SWE-bench (arXiv:2612.35119)
- URL: https://arxiv.org/abs/2612.35119 (2026-12-21).
- Harnesses: "46 frontier agent configurations" (names not in abstract). Tasks: "100 tasks (50 public and 50 held-out)"; underspecified design-and-build / investigate-and-fix. Metrics: behavioral correctness avg@3 + taste judge.
- Headline: "the best behavioral-correctness avg@3 is 60.7%, while the best overall avg@3 (which also considers taste) is only 34.6%".
- Status: new; arXiv API; confidence high for abstract, medium for harness list.

### Post-merge code quality in agent PRs (arXiv:2601.20109) — in-the-wild study
- URL: https://arxiv.org/abs/2601.20109 (2026-01-27).
- Agents: "five agents" in AIDev dataset (names not in abstract). Tasks: "1,210 merged agent-generated bug-fix PRs" (Python). Metric: SonarQube differential issues normalized by churn (frequency/density/severity).
- Headline: "apparent differences in raw issue counts across agents largely disappear after normalizing by code churn"; "code smells dominate".
- Status: new; arXiv API; confidence high.

### DeepBinary (arXiv:2611.33486) — open-ended vuln discovery in Windows binaries
- URL: https://arxiv.org/abs/2611.33486 (2026-11-24).
- Agents/models: models incl. GPT-6 Sol, Claude Opus 5, DeepSeek V4.1 Flash "across diverse coding agents (including Codex and Claude Code) on 12 target binaries". Coding-agent adjacent (vuln discovery, not feature coding) — include with scope note.
- Headline: "they discover over 200 vulnerabilities with an estimated aggregate bounty of $661,000, including 146 distinct previously unknown vulnerabilities".
- Status: new; arXiv API; confidence high.

### Patch-Bench (arXiv:2612.30302) — privilege/data minimization for skill-using agents
- URL: https://arxiv.org/abs/2612.30302 (2026-12-18). Tasks: "100 synthetic coding tasks" in Docker, independent utility + safety verifiers. Harnesses/models not named in abstract ("comprehensive evaluations" truncated in API fetch). Headline qualitative in abstract: agents "may unintentionally request excessive data access and privileges". Status: new; arXiv API; confidence medium (no numeric headline seen).

### TestDino Harness Overhead Benchmark (built-in browser capture + curl)
- URL: https://testdino.com/blog/harness-overhead-benchmark (updated 2026-11-21; run 2026-10-08 in one Playwright repo).
- Publisher: TestDino. Harnesses (11): Claude Code 2.1.293, Codex CLI 0.161, Cursor CLI 2026.10, Copilot CLI 1.0.93, Kiro CLI 2.28, Cline CLI 2.11, Gemini CLI 0.59, Qwen Code 0.25, OpenCode 1.18, Pi 0.73, Aider 0.86. Models differ by harness default — this measures prefix size, not same-model quality.
- Task/size/metric: one trivial prompt ("reply with the single word OK"), 11 agents x 3 runs, median first-call input tokens. No accuracy task.
- Headline raw lines: "The first call alone ranged from 1,894 to 31,798 tokens"; ranked table rows: "1 Kiro CLI 2.28 31,798", "2 Claude Code 2.1.293 31,480", "11 Pi 0.73 1,894"; "The spread between the lightest and heaviest harness is 16.8 times".
- Status: new; how read: curl raw HTML + built-in browser capture (q02/q04/q12 snippets agree: "1,894 to 31,798 tokens"); confidence high.

### PR Arena (issue-to-PR in the wild)
- URL: https://prarena.ai
- Publisher: site byline "by aavetis" (single operator per page footer text fetched). Updated "December 22, 2026 06:30 UTC".
- Agents: GitHub Copilot coding agent, OpenAI Codex, Cursor Agents, Devin, Codegen, Google Labs Jules. Models not separated (agent = product). Same-model? no.
- Task set/metric: all public PRs by each agent; Success Rate = Merged/Ready (also Merged/All toggle). Definitions quoted on page: "Ready PRs: Non-draft pull requests that are ready for review and merging".
- Headline raw lines (curl, read 2026-12-23): "#1 GitHub Copilot coding agent 1,665,451 ready / 2,213,153 all PRs 95.8% Success Rate"; "#2 OpenAI Codex 10,036,883 ready / 10,473,906 all PRs 91.2% Success Rate"; "#3 Cursor Agents 1,895,910 ready / 2,453,625 all PRs 94.1% Success Rate"; "#4 Devin 403,819 ready / 411,468 all PRs 68.2% Success Rate". NOTE conflict with capture q05 snippet ("#1 OpenAI Codex 9,992,845 ready... 91.2%") — counts moved between capture and curl read; record both, do not reconcile.
- Status: new; how read: curl raw HTML + built-in browser capture q05; confidence medium (live counts, methodology is observational not controlled).

### DesignArena (Agentic) — frontend/website/game/mobile arenas [capture lead, page JS-gated]
- URL (capture): https://intelligence.ai/code/overall-agentic (returned 404 on curl 2026-12-23); parent https://www.designarena.ai/ lists tracks incl. "Website (Frontend, Agentic)", "Website (Fullstack, Agentic)", "Game Dev (Three.js, Agentic)", "Game Dev (Godot, Agentic)", "React Native", "Android (Kotlin)" (curl homepage nav text).
- Capture headline (built-in browser capture q05): "#1. Claude Opus 5.5 (high). 1463 ; #2. GPT-6 Astra (max). 1402 ; #3. GPT-6.3 Astra (max). 1397" for DesignArena (Agentic). These are model+harness Elo-style scores; harness separation unclear.
- Status: new lead; confidence low (leaderboard page 404 via curl; numbers only from capture snippet). Recorded as lead, not audited.

### ProductWebBench (arXiv:2610.31118) — frontend continuity (FE / long-horizon)
- URL: https://arxiv.org/abs/2610.31118. Tasks: "320 Change tasks over existing code and 80 long-horizon Build tasks"; "8,737 runs from 13 models" (models, harness names not in abstract — scope unclear: model-centric).
- Metric: requested-work checks + continuity checks (blank route, overflow, console errors, browser-state regression).
- Headline raw lines: "of the Change runs passing every requested-work check, 28.2% still fail a continuity check"; "10.8% push a browser state they had already passed back to failing"; "failing in 29.5% of runs whose static DOM already passes" (interaction).
- Status: new; arXiv API; confidence high.

### ProgramBench Pro (arXiv:2612.33947) — rebuild GUI apps in 8h (FE/web + long-horizon)
- URL: https://arxiv.org/abs/2612.33947. Tasks: "37 mature applications spanning 5 categories"; agents build independent implementation "within eight hours, without access to source code". Configs: "21 model-effort combinations of 11 frontier models" (harness names not in abstract).
- Headline: "the best score is 69.1, and 7 models score below 35 at their best configurations".
- Status: new; arXiv API; confidence high (abstract), medium (harness list).

### SWE-CoWork (arXiv:2611.20218) — multi-agent org / long-horizon delivery
- URL: https://arxiv.org/abs/2611.20218. Tasks: "101 development assignments across 101 real repositories, 11 programming languages, and 12 application domains", simulated org with 26 colleagues. Models: 11 models (names partly in abstract: Seed Evolving, GPT-6 Astra, Claude-Opus-5.5 in analysis lines).
- Headline: "The two leading models satisfy approximately 63% of fail-to-pass (F2P) tests but complete fewer than 8% of assignments."
- Status: new; arXiv API; confidence high.

### SWE Refactor Bench (arXiv:2608.23564) — whole-repo stack migration
- URL: https://arxiv.org/abs/2608.23564. Tasks: "20 whole-repository migrations, covering 4 kinds of technical debt"; "520 runs from 8 frontier models and 26 model-effort configurations" (harness names not in abstract).
- Headline raw: "only 28 of 520 runs ($5.4\\%$) pass all three stages, 13 of the 20 tasks receive no accepted solution, and the best model (claude-opus-5) scores $47.0/100$". Three stages: Migration Audit / Behavioural Tests / Agentic Verification (6 independent coding agents generate tests).
- Status: new; arXiv API; confidence high.

### T2J-BENCH (arXiv:2605.29054v3) — PyTorch-to-JAX migration
- URL: https://arxiv.org/abs/2605.29054. Tasks: "63 whole-repository PyTorch-to-JAX migration tasks spanning 18 model families"; "twenty off-the-shelf agent--model configurations" (names not in abstract). Metric: execution equivalence in torch-free verifier + independence gate.
- Headline: "the strongest recovers only 0.676 of the reward against a 0.980 oracle".
- Status: new; arXiv API; confidence high.

### Test generation family (arXiv abstracts)
- SWEPatchTest (2610.18004): "619 tasks from SWE-bench Pro, SWE-bench Multilingual, and DeepSWE and 82,579 candidate patches"; headline "the best-performing configuration achieves only 9.21% JVR despite reproducing the reference transition on 59.29% of tasks". Config names not in abstract.
- TestSuiteBench (2610.13065): "165 open-source applications... on average 74 mutants"; headline "achieving mutation scores below 60\\%, despite their suites being largely valid and 88\\% of their tests passing on the reference implementation"; implementations "pass 82\\% of the reference tests".
- SpecEngineeringBench (2611.32973): "100 instances from 78 open-source Python repositories"; "Across seven frontier coding agents" (unnamed in abstract); headline "agents achieve a 91.47% Head Pass Rate and 80.48% Change-focused Coverage alongside a 26.36% Fail-to-Pass Rate".
- PrivacyPR review (2611.18293, also code-review): "4,131 merged GitHub pull requests"; "On Small, two coding agents detect only 42-51% of defects under a generic review prompt, but 88-91% when explicitly asked to check privacy, while flagging 11-15% of non-fix PRs".
- Status: new (grouped); arXiv API; confidence high for quoted numbers.

### Prompt-injection / permission security of coding agents (arXiv abstracts)
- Delegation paper (2612.26127): coding agent gpt-6-luna + 6 more models + OpenHands second harness; "a preregistered run found the attacker's change in 171 of 286 delegated runs and 9 of 285 scoped runs" on "36 real open-source repositories under a production harness".
- Permission-checker study (2611.39420v2): "three widely used coding agents (Claude Code, Codex, and Qwen Code) on DevOps and prompt injection benchmarks"; headline "the three permission checkers incorrectly approve 54%-93% of out-of-scope actions"; with explicit rules miss rates fall "from 67%-92% to 8%-26%".
- AgentOrdeal (2612.25601): "91 security scenarios in six categories"; "scores for eleven agent targets on battery 1.2.0, from 75.8 to 93.5" plus 3 MCP reference servers re-measured (probe v1 scores mostly vacuous 87-88 — comparability warning in abstract). Agent names not in abstract.
- Status: new; arXiv API; confidence high (abstracts), medium (agent lists truncated).

### LSCBench — Last Secure Code Benchmark (security when nobody asks)
- URL: https://github.com/alibaba/last-secure-code-benchmark ; site https://last-secure-code-benchmark.github.io/ ; arXiv:2610.14766 (badge in README).
- Publisher: Qwen Team/Alibaba + NUS (README header). Paper table uses Claude Code v2.1.143 / Codex v0.154.0, highest effort.
- Harnesses compared: Claude Code (5 models) and Codex (GPT-5.6-Sol) in paper table; site leaderboard adds Claude-Opus-5.5/Claude Code, GPT-6.2-Sol/Codex, GPT-6.3-Astra/Codex, Qwen4-Max, DeepSeek-V4.1-Flash, Kimi-K3.1-Pro, MiniMax-M4, Qwen3.8-Max, GLM-5.3, DeepSeek-V4-Pro (all Claude Code unless Codex noted). Same-model across harnesses? No in paper table (model bundles); Harbor format allows it.
- Tasks/size: "450 tasks built from 150 vulnerability scenarios" at function/file/repo granularities; "115 CVEs... 35 expert-written"; languages listed 7 in README body (site header says 6 — conflict recorded); 24 CWEs. Runs: 1 per task per model in paper (5,850 runs on site = 13 models x 450). Metrics FuncPass/SecPass/Func∧Sec.
- Headline raw lines (README): "even the best model's code is both functional and secure on only one task in four"; table "| Claude Fable 5 | Claude Code | 91.1 | 25.3 | **25.1** | **12.0** |"; "| GPT-5.6-Sol | Codex | 89.1 | **25.8** | 24.7 | 8.0 |"; "| Kimi-K3 | Claude Code | **91.3** | 18.2 | 16.4 | 2.0 |". Site top (newer models): "01 Claude-Opus-5.5 Claude Code 89.6 67.1 66.4 48.0" and "56% of all 5,850 runs end with code that works but is still vulnerable". CONFLICT: README paper numbers (best Func∧Sec 25.1%) vs site leaderboard (66.4%) — different model sets/dates; record both, do not merge.
- Independent 150-task run (chris-wozniczek/lscbench-deepseek-vs-mistral README): "| Works and secure (reward) | 39/150 (26.0%, 95% Wilson 19.6 to 33.6%) | 29/150 (19.3%, 13.8 to 26.4%) |" for DeepSeek Flash/Claude Code 2.1.143 max vs Mistral Large 4/Vibe 3.1.3 high; costs "$6.25" vs "$42.87 API-equivalent". Explicitly "not an official 450-task LSCBench score".
- Also captured: built-in browser capture q11 DEV snippet "LSCBench gave six coding agents 450 tasks that never mention security. Up to 91.3% of tasks got working code. At most 25.1% got secure code." — matches README paper table (91.3 Kimi FuncPass, 25.1 Fable Func∧Sec).
- Status: new; how read: curl raw README + curl site HTML + gh raw README + capture; confidence high.

### Coding-agent memory benchmark (HF dataset, deja-vu) — context/memory tools
- URL: https://huggingface.co/datasets/vshulcz/coding-agent-memory-benchmark (HF API cardData/description fetched).
- Publisher: dataset author of deja-vu (self-disclosed in card: "published and maintained by the author of deja-vu"). Vendor-authored.
- Scope: compares memory/retrieval for coding agents on LongMemEval + LoCoMo slices (tags: coding-agents, agent-memory, model-context-protocol). Size category n<1K splits. Numbers not extracted (card text only) — lead quality.
- Status: new lead; how read: HF API; confidence low-medium. Greplica memory blog (autoloops.ai) fetched via curl returned only nav shell (369 chars text) — could not open, see Leads.

### Factory Droid vs Claude Code [capture-only lead]
- Capture q13 (built-in browser capture): "Factory reports Droid scoring 7.6 points higher than Claude Code, taking 26% less time per passed task, and using 17% fewer tokens." Vendor-reported; primary page not fetched in this lane. Status: new lead (capture); confidence low.

### Kodus code-review model comparison [capture-only lead]
- Capture q15: "Kimi vs. Claude for code review... Based on our benchmark results, Kimi K3.1 Pro is the best option among the three models when maximizing bug detection is the priority." Models inside review tool, not harnesses. Status: scope unclear lead; confidence low.

## Known items met in this lane (not re-researched, marked known/update)
- Arena HarnessTax (arXiv 2612.05657 per report-final §6; capture q18/q12 agree cost >> pass-rate effect): known. Capture snippet q01: "Claude Code averaged ~2.0× Pi's cost and ~1.6× Codex's cost on shared models". No new round fetched.
- Artificial Analysis Coding Agent Index (cost/token/time by harness; capture q07 pair page snippet: "Token Usage per Task. 21.9M · 17.7M" OpenCode vs Claude Code): known (report-final §6).
- FrontierHarness Eval / Harness Leaderboard / Composio / Strands (cost dimensions): known (report-final §§2,4). Capture q01 summarizes FrontierHarness as "21 harness configurations across 5 models and 62 tasks... on pass rate, cost, and speed" — consistent with known, no update claimed.
- Databricks multi-million-line study (capture q01: "harnesses could more than double per-task spend for the same model"): known (report-final §6, charts unread there too).
- "Same Model, Different Harness" arXiv:2608.26218 (capture q04): scope unclear here (cost-focused same-model study; not fetched in D7 — leave to D2/coordinator); listed as lead only.

## D2-overlap one-liners (pure pass-rate SWE scaffold papers met; not audited here)
- Same Model Different Harness (arXiv:2608.26218, capture q04) — pass-rate/cost scaffold paper, D2 lane.
- Evidence-retention / context compression benchmark (arXiv:2612.22551, "Testing Context Compression for Long AI Agent Runs") — memory dimension, abstract seen only; harness list unknown. Lead.
- Correct-but-unsafe CUDA kernels (arXiv:2612.06798, "Correct but Unsafe: Memory- and Thread-Safety Violations in LLM-Generated CUDA Kernels") — scientific/GPU code safety, abstract seen only. Lead.
- PQCImplement-Bench (arXiv:2612.03088) — cryptographic implementation by coding agents, abstract seen only. Lead.

## (a) Leads found but could not open — exact errors
- Martian code-review benchmark https://codereview.withmartian.com/ — curl HTTP 200 (39,724 bytes) but page is JS-rendered; stripped text = "Code Review Bench - Code Review Benchmark | Martian" only (12x "Benchmark", 0x Copilot/Codex/tasks/agents in HTML); RSC request also returned only chunk references (8,090 bytes). Numbers unread via curl. HN Algolia confirms existence (2 stories). Retry via browser capture recommended.
- DesignArena Agentic leaderboard https://intelligence.ai/code/overall-agentic — curl HTTP 404 "404 - Page Not Found" (8,709 bytes) on 2026-12-23; parent designarena.ai homepage lists agentic tracks but leaderboard is JS-gated. Capture q05 numbers recorded above as low-confidence lead.
- DEV LSCBench article (capture q11 URL dev.to/gabrielanhaia/...) — curl HTTP 404 "404: Page Not Found" (guessed slug from capture truncated URL; exact URL not in capture file). Official LSCBench README/site fetched instead.
- Kodus blog https://www.kodus.io/blog/kimi-vs-claude-code-review — curl HTTP 404 (52,986 bytes error page); guessed slug. Capture q15 snippet retained as lead.
- Factory article https://factory.com/articles/compare-completed-work — curl HTTP 404 (18,856 bytes); guessed slug. Capture q13 snippet retained as lead.
- Greplica memory blog https://autoloops.ai/greplica/blog/benchmarking-greplica/ — curl HTTP 200 but extracted text 369 chars (nav shell only; JS-rendered). Unread.
- Shuffle AI Design Arena https://shuffle.dev/ai-design — curl HTTP 200 (639,025 bytes) but content is sign-in/onboarding wall ("Continue with Google / Continue with GitHub"); benchmark not readable without login — not attempted per rules.
- GitHub repo search via unauthenticated curl API returned total=None / empty for several queries on 2026-12-23 (rate_limit showed search remaining=10/10, core 55/60 — likely query-format issue with + encoding); switched to `gh search repos` which worked. Recorded so others use gh CLI syntax.
- arXiv API intermittent failures on first sweep: 5 of 10 queries returned status=None with ~215-byte error bodies (timeout/rate); retried single-ID fetches succeeded. No retry beyond that needed.

## (b) Search queries / APIs used (do not repeat verbatim-unnecessarily; vary phrasing)
- arXiv API (export.arxiv.org/api/query, sortBy=submittedDate desc): all:"coding agent" AND all:benchmark AND all:security / code review+agent+benchmark / test generation+agent+benchmark / code quality+coding agent+benchmark; then long-horizon+coding agents, MLE-bench+agent, frontend+benchmark+agent, prompt injection+coding agent, test generation+coding agent, MCP+benchmark+agent, LSCBench (0 hits), SWE-CoWork, migration+coding agent+benchmark. Plus id_list fetches for 20+ papers (abstracts quoted).
- GitHub: `gh search repos` for "MLE-bench", "frontend benchmark coding agent" (0), "prompt injection coding agent benchmark" (0), "code review agent benchmark", "web development arena agent benchmark" (0), "AIDE MLAB OpenHands benchmark" (0), "LSCBench", "DesignArena agentic" (0), "ProductWebBench", "mobile coding agent benchmark" (0), "game dev agent benchmark" (0); curl api.github.com/search/repositories for coding-agent-benchmark-security/frontend/MLE-bench-scaffold/code-review/harness-cost/terminal-bench/vibe-coding (last gave SusVibes). Raw READMEs fetched for openai/mle-bench, kubernetes-sigs/devops-bench, agentkube/SRE-bench, LeiLiLab/susvibes(+leaderboard index.json), alibaba/last-secure-code-benchmark, malusamayo/CRBugBench, chris-wozniczek/lscbench-deepseek-vs-mistral, wuyuVerse/ProductWebBench.
- HN Algolia API (hn.algolia.com/api/v1/search): "coding agent benchmark security" (Endor, AgentToolBench gist), "code review agent benchmark" (Martian), "Claude Code Codex security benchmark", "agent harness cost benchmark", "LSCBench" (no hits), "DesignArena" (designarena.ai Show HN), "frontend agent benchmark", "coding agent security benchmark 450 tasks" (0), "MLE-bench scaffold comparison" (0), "mobile app coding agent benchmark", "game dev agent benchmark Godot" (0), "scientific coding agent benchmark PETSc" (0), "context compression agent benchmark", "MCP server benchmark coding agent", "memory benchmark coding agent" (HF memory dataset + Greplica lead).
- Hugging Face API: spaces?search=agent benchmark; datasets?search=coding agent benchmark (rogue-security/coding-agent-security-benchmark et al. — copies, not traced individually; Endor is presumed primary for that name, unverified); datasets/vshulcz/coding-agent-memory-benchmark (deja-vu memory).
- Captures read: captures/INDEX.txt + q01–q20 (built-in browser capture). D7-relevant: q01 (harness tax/cost synthesis), q02 (TestDino overhead snippet), q04 (same-model harness), q05 (PR Arena, DesignArena Agentic scores), q11 (LSCBench DEV snippet, SWE-CoWork snippet), q12 (cost-per-task synthesis), q13 (Factory Droid snippet), q15 (Kodus review snippet), q18 (HarnessTax arXiv snippet). All capture-derived numbers above cite "built-in browser capture qNN".
- Direct fetches (curl): endorlabs.com/research/ai-code-security-benchmark; testdino.com/blog/harness-overhead-benchmark; prarena.ai; designarena.ai (homepage only, leaderboard 404); shuffle.dev/ai-design (login wall, not pursued).

## Coverage gaps (honest)
- Martian Code Review Bench numbers unread (JS). DesignArena agentic Elo only from capture snippet. Frontend web-dev arenas beyond ProductWebBench/ProgramBench Pro/DesignArena not found via gh/HN (0-hit queries recorded).
- No dedicated mobile-app or game-dev agent-vs-agent benchmark with scores found (DesignArena tracks exist per homepage nav; scores unread). Scientific-coding arXiv hits (PETSc framework, CUDA safety, PQC) seen at abstract level only.
- HF copies named coding-agent-security-benchmark (rogue-security etc.) not traced back individually; treat Endor/SusVibes/LSCBench as primaries until traced.
