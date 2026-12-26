# Lane D1b — Additional standing boards/arenas/dashboards (continuation of D1)
Read date: 2026-12-22/23. Additions only; d1-boards.md not rewritten. Same entry format/tiers as prompts/common.md.
Captures read: q01-q12 re-checked, q13-q28 read, and and-01..and-06 (all built-in browser captures). D1 already covered q01-q12 leads (TestDino, PR Arena, TerminalFeed, Factory/Bito as capture-only leads).

### Voratiq Coding Agent Leaderboard
- URL (primary): https://voratiq.com/
- Publisher / who ran it; date: Voratiq. Verbatim: "Coding Agent Leaderboard Nov 13, 2025 – Jul 31, 2026 · 665 runs · 26 agents" and "This leaderboard ranks agents on real engineering work. Agents compete head-to-head in production codebases. Ratings come from whose code gets merged."
- Harnesses compared and models used; same-model? no (confounded pairs, with a harness rule). Verbatim FAQ: "Closed agents run in their own native CLIs: Claude Code, Codex, and Gemini CLI. Open models run using the pi harness." Agent labels are model+effort variants in those harnesses, e.g. `glm-5-2-max-pi`, `deepseek-v4-pro-high-pi`, `kimi-k2-7-code-pi`, `deepseek-v4-flash-high-pi`; others are plain model labels (`gpt-5-6-sol-xhigh`, `claude-fable-5-xhigh`).
- Task set and size; metric: 665 runs (date range above); rating (Elo-like, with interval), duration, cost. Verbatim top: "1 gpt-5-6-sol-xhigh 2413 2328 - 2580 31.0m $11.20", "2 claude-fable-5-xhigh 2292 2155 - 2504 28.9m $23.73", "9 glm-5-2-max-pi 1821 1649 - 1942 16.8m $1.62", "26 claude-haiku-4-5-20251001 1177 1070 - 1260 3.4m $0.64".
- Tier: B agent+model pairs, confounded (except pi rows share one harness across open models).
- Publisher sells a contestant: no (Voratiq is evaluator; its own agent not in top table as named).
- Status: new (ADVISOR lead, not in d1-boards.md). How read: curl raw HTML. Confidence: high.

### Sigmabench (real-world codebase benchmark/leaderboard)
- URL (primary): https://sigmabench.com/ ; methodology https://sigmabench.com/methodology/
- Publisher: Sigmabench. Methodology v1 frozen Dec 2025 (verbatim: "This page documents the Sigmabench methodology v1 , frozen as of December 2025"). Homepage verbatim: "On production codebases, Sigmabench shows agent performance varies 30-60%, meaning there is no universal \"best agent\", only the best for your codebase."
- Harnesses/models: full agent+model pairings as delivered. Homepage insights verbatim: "OpenCode + Kimi K2.5", "OpenCode vs Codex CLI (5.1 Codex Mini + 5.2 Codex)", "OpenCode vs Gemini CLI on Gemini 3 (Flash + Pro)", "Codex CLI (GPT-5.2 Codex) is the most accurate we've tested, ranks #3 on Sigmabench". Same-model? Partially (OpenCode vs Codex/Gemini posts), board overall is pairs — Tier B (with some Tier-A slices).
- Task set/size/metric: verbatim methodology: dataset "comprising 60 repositories", "yielding a uniform distribution across commit sizes for a total of 900 commits", languages Python/Java/Go/JavaScript/TypeScript, sizes Small 10-50k / Medium 50-250k / Large >250k LOC. Metrics: accuracy, consistency ("degree to which an agent remains useful when it fails"), speed. Public leaderboard rows are gated behind "View Sample Report"/"Book Benchmark Call" in curl text — exact current top row not retrieved.
- Tier: B. Publisher sells a contestant: no (sells benchmarking service).
- Status: new (ADVISOR lead). How read: curl raw HTML homepage+methodology. Confidence: medium (method/size high; live ranking low).

### Agents in the Wild (LogicStar insights dashboard)
- URL (primary): https://insights.logicstar.ai/
- Publisher: LogicStar AI (Christian Mürtz, Mark Niklas Müller; DOI 10.5281/zenodo.15846865). Verbatim: "We track and analyze the activity and performance of autonomous code agents in the wild (on GitHub)." and "We have been tracking all pull requests created since 2025-05-15."
- Harnesses/agents tracked (verbatim table): Human, Bot, OpenAI Codex, Claude Code, GitHub Copilot, Google Jules, Cursor Agent, Devin, OpenHands, Codegen, Cosine, Tembo. Headline verbatim: "Claude Code 8535599 8279940 8017026 96.82 %", "OpenAI Codex 9066261 8536991 7947281 93.09 %", "GitHub Copilot 2380712 2078596 1714030 82.46 %". Merge Rate defined verbatim: "We calculate Merge Rate = Merged / Closed."
- Task set: all GitHub PRs since 2025-05-15, hourly update; observational, not controlled tasks. Metric: PR counts/merge rate by agent, repo popularity, complexity, language.
- Tier: C observational. Publisher sells a contestant: no (LogicStar sells agents elsewhere, but this dashboard is measurement; note LogicStar appears as contestant on SWT-Bench below).
- Status: new (ADVISOR lead). How read: curl raw HTML. Confidence: high. Caveat verbatim on page: merge rates "shouldn't be interpreted as a direct measure of agent quality".

### Next.js Agent Evals (nextjs.org/evals)
- URL (primary): https://nextjs.org/evals ; AGENTS.md evals https://nextjs.org/evals/agents-md
- Publisher: Vercel/Next.js. Verbatim: "Last updated: December 22, 2026" and "These results guide Next.js development rather than rank models."
- Harnesses/models verbatim table (Model | Harness): Claude Fable 5.2 | Claude Code 44%; Claude Opus 5.6 | Claude Code 42%; Claude Sonnet 5.6 | Claude Code 27%; GPT 6.3 Astra | Codex 19%; Gemini 4 Neon | Pi 15%; GPT 6.2 Sol | Codex 15%; DeepSeek V4.1 Flash | Pi 4%; GPT 6 Luna | Codex 4%; Claude Haiku 5.5 | Claude Code 0%. Same-model? no.
- Task set/metric: verbatim "Full-application tasks across ecommerce, content, dashboard, and agentic apps"; pass@1 "across repeated independent trials from a clean sandbox with one attempt and no retries"; tokens/cost/time per-trial means with 95% Wilson CIs. Task count not stated in fetched text.
- Tier: B agent+model pairs (harness column explicit). Publisher sells a contestant: no (Vercel is not listed as harness; Pi/Codex/Claude Code are).
- Status: new (ADVISOR lead). How read: curl raw HTML (markdown-ish page). Confidence: high.

### SWT-Bench leaderboards (Lite + Verified, Script + Unit Test modes)
- URL (primary): https://swtbench.com/
- Publisher: SWT-Bench team. Task verbatim: "The task of SWT-Bench is to reproduce a reported issue by adding an appropriate test case to the projects' test suite. The test should fail on the original code base and pass after the issue is resolved."
- Harnesses/agents: many systems incl. OpenHands, SWE-Agent(+), Aider, Amazon Q Developer Agent, Claude Code, DPIAgent, LogicStar L*Agent, etc. Metric verbatim: "We report the percentage of issues reproduced by the generated tests (S) and their mean line coverage of the resolving patch (ΔC)." Sizes verbatim in news: "We release SWT-Bench Verified , a set of 433 human-verified solvable issues".
- Headline verbatim (Verified, Unit Test): "Bugstack Claude Sonnet 5.5 + Opus 5.5 91.5% 72.2% 2026-11-02", "Claude Code Claude Opus 5.5 87.8% 70.0% 2026-11-03", "OpenHands GPT-5 79.8% 66.3% 2025-08-22". Lite Script top: "DevstralTestGen Devstral 2 89.1% 57.6% 2026-03-13".
- Tier: B (systems, different models; some same-model slices e.g. OpenHands vanilla vs CI setup). Publisher sells a contestant: no (board; LogicStar/Microsoft etc are submitters).
- Status: new (ADVISOR lead). How read: curl raw HTML. Confidence: high.

### Stet coding-agent leaderboard (stet.sh)
- URL (primary): https://www.stet.sh/leaderboard ; how-it-works https://www.stet.sh/
- Publisher: Stet. Verbatim: "Stet turns your merged PRs into a living benchmark for coding agents. Compare models, cost and code quality before rollout." and "Compare models, reasoning settings and harnesses on the same tasks."
- Harnesses (setups = harness·model·effort), verbatim examples: "SWE-2 max devin · max reasoning", "Opus 5 medium claude-code · medium reasoning", "Muse Wonder Full low muse · low reasoning", "GPT 6.1 Sol medium codex · medium reasoning". Same-model across harnesses? Board is setups; some model families repeat across efforts, not a clean same-model matrix.
- Task set/size/metric: verbatim "A directional read from 24 merged changes in Stet's own repo", "24 tasks" (10 fixes 14 features on how-it-works page). Metric: "Stet score is a setup's average chance, out of 100, of beating another setup on the same task"; solved = tests passed or fix matched merged change; plus cost/time per task. Headline verbatim: "1 directional SWE-2 max devin · max reasoning Best buy Rank 1. Stet score 61.9 ... Solved 16 of 24 ... $2.76 a task", "2 directional Opus 5 medium claude-code · medium reasoning ... Stet score 60.6 ... Solved 15 of 24".
- Tier: B (with Tier-C flavour: tasks are own merged PRs, but runs are controlled replays). Publisher sells a contestant: no (Stet is the benchmark tool; SWE-2/Devin is a contestant).
- Status: new (ADVISOR lead, harness comparison now confirmed). How read: curl raw HTML. Confidence: high.

### DPAI Arena — Developer Productivity AI Arena (JetBrains) [scoreboard in JS bundle]
- URL (primary): https://dpaia.dev/ (JS SPA; scoreboard array embedded in /assets/index-D5WeY4iM.js)
- Publisher: JetBrains DPAI (TeamCity links dpaia.teamcity.com/buildConfiguration/DpaiaBenchmark_dpaia_standard_Slice_All/...). Verbatim page meta: "Measure AI-driven developer productivity gains. Open, collaborative platform for evaluating how AI coding tools impact real-world developer productivity."
- Harnesses/models (verbatim JS rows): rank1 Claude Code 2.1.119 / Claude Opus 1M (max ultrathink) score 66, rank2 Claude Code 2.1.118 / Claude Opus 4.7 (max ultrathink) 64.9, rank3 Codex CLI 0.124.0 / GPT-5.4 (xHigh) 64.7, rank4 Codex CLI 0.125.0 / GPT-5.5 (xHigh) 64.1, rank5 Junie CLI* 1512.1 / Gemini 3.1 Pro Preview 63.7, rank7 Gemini CLI 0.39.0 / Gemini 3.1 Pro 62.6, rank8 Junie CLI* / Claude Opus 4.6 (max)... Dataset label verbatim: "Spring".
- Task set/size: not stated in fetched JS snippets (standard Slice_All TeamCity builds); do not infer. Metric: score (0-100 scale as shown), duration.
- Tier: B agent+model pairs. Publisher sells a contestant: yes (JetBrains Junie CLI is a contestant; JetBrains runs DPAI).
- Status: new (ADVISOR lead; D1 only had it as JS-shell lead). How read: curl raw HTML + curl JS bundle, parsed embedded array. Confidence: medium-high for rows quoted; low for task size.

### LiveSWEBench (liveswebench.ai) [data embedded in JS bundle]
- URL (primary): https://liveswebench.ai/ ; repo https://github.com/livebench/liveswebench (linked in JS)
- Publisher: LiveBench team. Verbatim JS: "Aside from Amazon Q, all tools were evaluated using Claude 3.7 Sonnet as the LLM." and "Github Copilot was evaluated using the pre-release in VSCode Insiders to enable the agent mode."
- Tools compared (verbatim CSV strings in JS): Agent mode: "Github Copilot,0.4339622641509434 SWE-Agent,0.4339622641509434 Windsurf,0.4339622641509434 OpenHands,0.41509433962264153 Cursor,0.39622641509433965 Claude Code,0.37735849056603776 Aider,0.2830188679245283 Amazon Q,0.24528301886792453"; Edit mode: "OpenHands,0.5227... SWE-Agent,0.5227... Cursor,0.5 Windsurf,0.4772... Claude Code,0.4090... Github Copilot,0.4090... Aider,0.3863... Amazon Q,0.25"; Autocomplete: "Github Copilot,0.4482... Amazon Q,0.4137... Cursor,0.4137... Windsurf,0.3793...".
- Same-model? Yes (except Amazon Q): Tier A for agent/edit modes. Task set: live SWE-bench style GitHub issues (exact N not in snippets fetched); modes agent/edit/autocomplete.
- Publisher sells a contestant: no.
- Status: new (update to D1 lead: D1 tried liveswebench.com/live-swe-bench.github.io 404/000; working domain is liveswebench.ai). How read: curl raw HTML + JS bundle /assets/index-YIuWjCzP.js. Confidence: medium (CSV rows high; task N low).


### Gosu Evals (gosuevals.com)
- URL (primary): https://gosuevals.com/ ; rankings https://gosuevals.com/agents.html (data in agents.js) ; top3 https://gosuevals.com/top3.html
- Publisher: Gosu Evals (solo evaluator). Verbatim: "Each model-agent combination undergoes 5 runs. Results falling outside one standard deviation are discarded" ; "I created 20+ different tasks with varying complexity" ; "On average, each evaluation includes 8 unit tests and 30 non-deterministic checks".
- Harnesses/models: June 2025 data verbatim top: `{ model: "Claude 3.7 Sonnet", agent: "Void", finalScore: "72.80%" }`, Roo Code 71.80%, Claude Code (Claude 4 Sonnet ultrathink) 71.70%. October 2025 data verbatim top: Sonnet 4.5 / Zed "27,034", Sonnet 4.5 / Warp.dev "27,024", Sonnet 4.5 / ClaudeCode "26,930", Sonnet 4.5 / RooCode "26,874", GPT 5 Codex High / CodexCLI "26,734". Agent roster distinct in agents.js includes Void, Roo Code, Claude Code, Trae, Windsurf, Zed, Cursor, Cline, Github Copilot, Augment Code, opencode, Warp.dev, Kilo Code, Crush, FactoryCLI, CodexCLI, QwenCode, AmpCode etc. Same-model slices exist (e.g. Sonnet 4.5 across Zed/Warp/ClaudeCode/RooCode/Cursor/Copilot/opencode/Crush in Oct 2025).
- Task set/metric: 20+ tasks, multi-file (20+ files), LLM judge (Claude 4 Sonnet Thinking) + unit tests + deterministic checks; scores are % (June) then raw points (July-Oct, scoring system changed — do not merge months).
- Tier: A/B mixed — board is agent+model pairs (B), with same-model slices (A) within a month. Publisher sells a contestant: no.
- Status: new (ADVISOR lead "harness comparison not confirmed" — now confirmed). How read: curl raw HTML + agents.js. Confidence: high for quoted rows; medium for cross-month comparability.

### AIMultiple A-CODE-CLI / AI Coding Benchmark (agentic CLI + editors)
- URLs (primary): https://aimultiple.com/agentic-cli (CLI board) ; https://aimultiple.com/ai-coding-benchmark (combined CLI+editors board, updated Aug 21, 2026 per page)
- Publisher: AIMultiple. Verbatim: "We benchmarked the leading tools across 10 real-world web development scenarios, performing ~600 atomic validation checks per agent and more than ~5,000 total automated test executions" (CLI page). Combined page verbatim: "more than 9,600 total automated test executions" (different count — record both; combined page includes editors).
- Harnesses, same-model rule verbatim: "This benchmark tests both agents on the same foundation model: Claude Sonnet 4.6. Any difference in score is therefore a difference in orchestration" and "All nine cleanly-running agents use the same Sonnet 4.6, yet backend ranges from Opencode's 77.3% down to Goose's 55.4%." CLI roster/scores verbatim: "opencode Overall 0.8163", "grok-build Overall 0.8029", "claude-code Overall 0.789", "junie Overall 0.7471", "kiro-cli Overall 0.7341", "gemini-cli Overall 0.7232", "forge Overall 0.7181", "codex Overall 0.6646", "cline Overall 0.6437", "goose Overall 0.625", "aider Overall 0.4317". Editors run native Claude Opus 4.6 (verbatim: "CLI tools run a common Claude Sonnet 4.6 to isolate orchestration; the AI code editors run their native Claude Opus 4.6") — cross-category is Tier B, within-CLI is Tier A.
- Metric: combined = 0.7 backend + 0.3 frontend/UI; plus time/tokens/cost per task. Headline verbatim: "Opencode wins on all three at once: top combined score (81.6%), the lowest cost of any capable agent ($1.03 per task)".
- Tier: A (CLI-vs-CLI, same Sonnet 4.6) / B cross-category. Publisher sells a contestant: no.
- Status: new (from built-in browser captures q08/q17 AIMultiple snippets, now opened at primary). How read: curl raw HTML. Confidence: high.

### Factory "best harness" same-model Terminal-Bench 4 test (primary opened; upgrades D1 capture lead)
- URL (primary): https://factory.com/articles/terminal-bench-agent-comparison (28 Sept 2026) reporting Factory Droid 1.0 research post (Oct 2026); earlier https://factory.com/news/terminal-bench (25 Sept 2025)
- Publisher: Factory (sells Droid). Verbatim method: "Factory ran Droid against Codex, Claude Code, Cursor, OpenCode, and Devin on all Terminal-Bench 4 tasks at default time limits, three trials per task, between October 23 and 28, 2026. The models were Claude Opus 5.5 and GPT-6.1 Sol, both at high reasoning"
- Headline verbatim: "With Claude Opus 5.5, Droid scored 3.0 to 7.6 points higher than Cursor, OpenCode, Devin, and Claude Code, at up to 24% lower cost." Chart values verbatim: Opus panel "Droid $4.73 · 65.2% Cursor 62.1% OpenCode 62.1% Devin 59.6% Claude Code 57.6%"; GPT-6.1 Sol panel "Droid $0.79 · 57.6% OpenCode 51.0% Codex 54.0% Devin 45.0%". Earlier 2025 run verbatim: "Droid with Opus (58.8%) and Sonnet (50.5%) beats Claude Code with Opus (43.2%), and Droid with GPT-5 (52.5%) tops Codex CLI (42.8%)" on "Core set (v0.1.1) has 80 human-verified, Dockerized tasks".
- Tier: A same-model, different harnesses (two models separately). Publisher sells a contestant: yes (Droid).
- Status: update to known-in-D1 (D1 had this only as capture snippet from factory.com/Articles, which now 404s; working URL above). How read: curl raw HTML. Confidence: high.

### Bito same-Opus six-agent test (primary opened; upgrades D1 capture lead)
- URL (primary): https://bito.ai/blog/claude-code-vs-cursor-vs-codex-copilot-pi-opus-5-5/ (Published November 30, 2026)
- Publisher: Bito. Verbatim: "We gave Claude Opus 5.5 at medium effort the same long coding sessions in six coding agents: Claude Code, the Cursor/Grok Build CLI, the Cursor/Grok Build IDE, OpenAI's Codex CLI, Pi and GitHub Copilot CLI."
- Headline verbatim: "Claude Code (85.0% overall) and the Cursor/Grok Build CLI (83.7%) led. The Cursor/Grok Build IDE scored 79.3%, almost 6 points under Claude Code, and cost $7.89 a session, 46% more than Claude Code's $5.40." Table verbatim: "Every agent ran Claude Opus 5.5 at medium effort." Rows: Claude Code 85.0% $5.40; Cursor/Grok Build CLI 83.7% $5.20; Codex CLI 81.7% $6.26; Cursor/Grok Build IDE 79.3% $7.89; Pi 79.3% $4.52; GitHub Copilot CLI 76.4% $5.78.
- Task set: hard 5-turn build sessions on real production services + one-shot codebase questions (exact N not in fetched excerpt — do not infer).
- Tier: A same-model, different harnesses. Publisher sells a contestant: no (Bito's own agent not among the six).
- Status: update to known-in-D1 (capture URL was truncated; exact slug above found via bito sitemap). How read: curl raw HTML + sitemap. Confidence: high.

### Harness Arena (Ondemand-OSS) — blind pairwise arena platform + live site
- URL (primary): https://github.com/Ondemand-OSS/harness-arena ; live https://www.harness-arena.ai/
- Publisher: Ondemand-OSS. gh description verbatim: "Blind, LMSYS-style arena for comparing AI coding agent harnesses (Claude Code, Codex CLI, OpenClaw, Hermes, OnDemand) instead of models. Same task, same model, isolated runs , humans judge blind, results roll up into an Elo leaderboard."
- README verbatim: "Agentic Harness Arena runs the same task through multiple agent harnesses — Claude Code, Codex CLI, and more — holding the model constant" ; supported table: Claude Code, Codex CLI, OpenClaw, Hermes, opencode, OnDemand (hosted). Status verbatim: "Early / v0. Claude Code, Codex CLI, and OnDemand run real, live comparisons today; the rest of the built-in roster is under active development."
- Task set/metric: imported .xlsx tasks (prompt/rubric/deliverables), blind human scoring, Elo recomputed from full history. No published standings retrieved (live site is a JS shell: curl text only "Harness Arena — Blind AI Harness Battles").
- Tier: A by design (same model), but results unpublished in this reading — list as platform with live comparisons claimed, standings unverified. Publisher sells a contestant: yes (OnDemand harness is a contestant; OnDemand-OSS is publisher).
- Status: new (ADVISOR lead). How read: gh repo README + curl live site. Confidence: high (design/roster), low (standings).

### Buffon (Pi-in-Go/buffon) — harness-overhead benchmark, no published results yet
- URL (primary): https://github.com/Pi-in-Go/buffon
- Publisher: Pi-in-Go community. Verbatim: "Buffon runs Pi and the agents built on or around it, such as PiG and Pi-Bolt, through the same scripted tasks. Every harness talks to the same scripted model, so a number is the cost of the harness itself" ; install line: "installs five harnesses (Pi, PiG, Pi-Bolt, OpenCode 2 and Codex)".
- Verbatim status: "Status: v0 under review, private. No result has been published." and "No result is published yet, so this page shows no number."
- Tier: E tool with no published results (overhead-only design, Tier D when results exist). Publisher sells a contestant: no (authors build PiG, disclosed: "Buffon's authors also build PiG, and PiG is one of the arms").
- Status: new (found via gh search "harness-arena", not in D1). How read: gh README. Confidence: high.

### SWE-Agent-Arena / SE Arena (HF Space) — live Elo rows retrieved via API
- URL (primary): https://swe-arena-swe-agent-arena.hf.space/ ; leaderboard API https://swe-arena-swe-agent-arena.hf.space/api/leaderboard ; config /api/config returned `{"agentTimeoutMin":10,"agentCount":4,...}`
- Publisher: SE Arena authors (Zhao 2025, FORGE). Verbatim page: "SWE-Agent-Arena pits coding agents pairwise in blind agentic coding battles. Two anonymous agents tackle the same task in identical sandboxed environments. Community votes determine the rankings." and "Blind pairwise agentic coding battles — same scaffold, different CLI agent".
- Live rows verbatim (API JSON): Rank1 Claude Code (Anthropic) Elo 1034.53 Win Rate 0.67; Rank2 Gemini CLI 1018.07 Win Rate 1; Rank3 Qwen Code 1016 Win Rate 1; Rank4 Cursor 1015.26 Win Rate 1; Rank5 OpenAI Codex 1009.15 Win Rate 0.6; Rank6 Grok CLI 969.47; Rank7 MiniMax CLI 968.79; Rank8 Kimi Code 968.74. Note win rates of 1 with mid Elo indicate very few battles — do not treat as mature standings.
- Tier: A by design (same scaffold/env, different CLI agent; models are each CLI's own — confounded in practice, mark A/B scope unclear). Publisher sells a contestant: no.
- Status: update to known-in-D1 (D1 had platform description but "live standings JS-rendered"; API rows above are new). How read: curl raw HTML + /api/leaderboard JSON + app.js from HF Space repo. Confidence: medium (rows verbatim; battle counts not in API response).

### Harbor Framework Terminal-Bench 2.0 submissions dataset — agent roster update
- URL (primary): https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard (submitted jobs under submissions/terminal-bench/2.0/<agent>__<model>/)
- Publisher: Harbor Framework. Verbatim README head: "SUBMISSIONS CLOSED - All PRs opened before May 14th have been reviewed and merged if valid." Dataset lastModified 2026-05-15 per HF API.
- Roster (HF tree API, non-recursive listing of submissions/terminal-bench/2.0/): 76 entries inc. .gitkeep; agent prefixes include 0error-Ledger, Ante, BashAgent, Capy, ClaudeCode, CodeBrain-1/1.5, Codelia, Crux, Deep-Agents, Dirac, Droid, Forge, Gemini_CLI, IndusAGICodingAgent, JJAgent, Judy, Junie_CLI, LemonCode, MAYA, Meta-Harness, Mux, NexAU-AHE, OpenCode, OpenSage, Polaris, Simplai-Agent, Simple-Codex, Terminus-KIRA, Terminus2, WOZCODE, Wecode/WozCode, copilot-cli, dakou, grok-cli, harness-agent, hookele, just-another-coding-agent, little-coder, logos/logos-latest/logos-ts, pilot-real, spoox-o-m, terminus-2, vix, cchuter, clnkr. This is the raw submission pool behind the curated TB 2.0 board in d1-boards.md (43 labels there); folder names here use underscores/case variants — record as source pool, not a separate ranking.
- Tier: B (agent+model submission folders). Publisher sells a contestant: no.
- Status: update to known (D1 TB entry; ADVISOR lead dataset now listed). How read: HF API (/api/datasets/... + /tree/main/...?recursive=false) + raw README. Confidence: high for listing; note HF siblings list truncated at 100k files, tree listing used instead.

### ProgramBench (programbench.com) — single-harness board, include as known-negative
- URL (primary): https://programbench.com/
- Publisher: Meta Superintelligence Labs / Stanford / Harvard. Verbatim: "200 tasks · Updated Oct. 22, 2026" ; "Given only a compiled binary and its documentation, agents must architect and implement a complete codebase".
- Board verbatim: every visible row agent = mini-SWE-agent, e.g. "1 Claude Opus 5.5 (xhigh) mini-SWE-agent 18.5 % 70.5 % $36.36". No second harness in fetched board — models inside one harness.
- Tier: out of scope for harness-vs-harness (single scaffold), listed to close ADVISOR lead. Scope unclear only if an agent track exists elsewhere (none found). Publisher sells a contestant: no (Meta model Muse Wonder is a contestant; Meta co-publishes — note).
- Status: new (as negative). How read: curl raw HTML. Confidence: medium-high.

### CodeClash (codeclash.ai) — models-only confirmation
- URL (primary): https://codeclash.ai/
- Verbatim: "We evaluate 8 models on 6 arenas across 1680 tournaments at 15 rounds each (25,200 rounds total), generating 50k agent trajectories" ; leaderboard rows verbatim "1 Claude Sonnet 4.5 1385 ± 18", "2 GPT-5 1366 ± 17", "3 o3 1343 ± 17" (Updated Nov. 3, 2025). No harness column in fetched text.
- Tier: F/scope unclear leaning out (single scaffold, models ranked). Publisher sells a contestant: no.
- Status: already in d1-boards.md (CodeClash entry); this confirms no agent column on apex page 2026-12-22 reading. How read: curl raw HTML. Confidence: medium.

### HoMM3 Arena (homm3arena.com) — coding-agent league, adjacent game task
- URL (primary): https://homm3arena.com/ ; report https://homm3arena.com/report
- Publisher: HoMM3 Arena (Ivan Parfenchuk). Verbatim: "Season 9 · Updated 22 Dec 2026 · 16,240 league games" ; "Each agent uses its native coding CLI to write a Python bot in an isolated session."
- Harnesses/models verbatim: "Both GPT-6.3 Astra sessions used all 300 practice games on Codex CLI 0.177.1 at xhigh"; "Gemini 4 Neon and Gemini Helium used Antigravity CLI 1.5.23 at xhigh"; "DeepSeek-V4.1-Flash-1214 used DeepSeek Harness 0.3.0-rc.4 at native max". Headline verbatim: "GPT-6.3 Astra B won 28 of 28 series and ranked first with a median margin of +1.0989."
- Task set: Heroes III bot-writing (not repo SWE tasks); 16 models, 29 bots, 406 pairings, 16,240 games. Tier: B (model+CLI pairs; CLI is tied to model family here). Scope unclear: coding-agent comparison but game-programming task, not software-engineering ticket — include with that note per "if unsure, include".
- Publisher sells a contestant: no. Status: new (ADVISOR lead). How read: curl raw HTML home+report. Confidence: high.

### FrontierHarness Arena — newer-round facts from built-in browser capture and-01
- URL (primary): https://arena.frontierharness.org/ (capture and-01.txt, full leaderboard text, no wall)
- New facts vs d1-boards.md FrontierHarness entry: capture methodology verbatim: "dataset frontier-harness-eval-lite@v1.0.0 · 25 tasks", "effort max · every harness, all 5 models", "trials 14,925 · 5 models", "scored attempts 14,908". Pass-rate top verbatim: "Tunc CLI (community) 93.2%", "Arcus (community) 91.4%", "angelX (community) 89.4%"; named harnesses: "Hermes Agent 81.2%", "mini-SWE-agent 81.0%", "Codex CLI 79.6%", "Claude Code 78.4%", "Pi 78.2%", "Oh My Pi 76.4%". Tested-harness versions verbatim incl. "Pi v1.4.0", "Oh My Pi v18.12.6", "Claude Code v2.1.308", "Codex CLI v0.164.0".
- Tier: A (same 5 models, max effort, every harness). Publisher sells a contestant: no (FrontierHarness/Runta is evaluator; community harnesses listed separately).
- Status: update to known. How read: built-in browser capture and-01 (coordinating session). Confidence: high for capture text; lite-set pass rates not comparable to full Eval (flag carried from D1).

### Agent Versus / codingagentcomparison.com (small personal test, capture q26 lead)
- URL (primary): https://codingagentcomparison.com/ (http redirected to https in curl)
- Publisher: Tom Granot / Syntax GTM (verbatim: "Agent Versus is a product by Tom Granot"). Verbatim method: "Agent Versus compares coding agents by running the same five tasks in each and grading the results with hidden tests" and "Five small tasks in Python and Node.js, each run twice per agent in a fresh repo and graded by hidden tests."
- Harnesses: Codex CLI vs Claude Code (first comparison, checked 2026-12-05). Models are each tool's default (not same-model stated). Capability grid verbatim counts: "Claude Code 11 1 3 / Codex CLI 10 2 3" for On by default / Opt-in / Not documented across 15 capabilities. Task-score rows are on linked test-run pages not fetched here — do not cite a pass score from this reading.
- Tier: B (default pairings) / D for capability-grid overhead-features. Small: 5 tasks x 2 runs. Publisher sells a contestant: no ("No vendor pays for listing" verbatim).
- Status: new (from built-in browser capture q26). How read: curl raw HTML. Confidence: medium (method/size high; scores not retrieved).

### AICharts agents explorer (Terminal-Bench 4.1 aggregator dashboard)
- URL (primary): https://aicharts.io/agents
- Publisher: AICharts. Verbatim: "Terminal-Bench 4.1 · Three labs using their own coding agents", "Last check Dec 20, 2026". Verbatim answer: "The leading runs scored 68.2% for Codex with GPT-6.3 Astra ($5.01 per attempt) and 65.8% for Claude Code with Claude Opus 5.5 ($14.30 per attempt). Antigravity CLI peaks at 64.5%, with Gemini 4 Carbon for $4.12."
- Harnesses: Codex (4 models), Claude Code (4 models), Antigravity CLI (5 models), one TB 4.1 run each per model. Aggregator over TB rows (primary in d1-boards.md TB entry) plus Epoch MirrorCode model-alone rows — not a primary run.
- Tier: B aggregator. Publisher sells a contestant: no. Status: new (from built-in browser capture q26). How read: curl raw HTML. Confidence: high for quoted lines.

### OpenHands Index (index.openhands.dev) — data files located, rows still JS/Gradio
- URL (primary): https://index.openhands.dev/home ; HF Space https://huggingface.co/spaces/OpenHands/openhands-index
- Update vs D1 lead: HF Space tree API shows data/1.0.0-dev1/ and mock_results/1.0.0-dev1/results/<date>_<model>/ folders (e.g. 20251124_claude_3_5_sonnet_20241022, 20251124_gpt_4o_2024_11_20) — suggesting model runs in OpenHands harness rather than multi-harness ranking in those mock paths. Live index JS (/assets/index-Bc2fMxAf.js, 300,311 bytes) contains no readable leaderboard rows in grep (only Gradio fetcher endpoints). Keep as lead: existence confirmed, harness-vs-harness rows not retrieved.
- Tier: scope unclear. Publisher sells a contestant: yes (OpenHands). Status: already in d1-boards.md as lead; this is the retry/update. How read: curl raw HTML + JS bundle + HF Space tree API. Confidence: low.

### DesignArena / Intelligence.ai agent arena (?arena=agents) — capture-only
- URL (primary): https://intelligence.ai/code/overall-agentic (designarena.ai redirects there per ADVISOR)
- Curl retry: 403 with body "Forbidden Forbidden syd1::..." for /, /?arena=agents, /code/overall-agentic and designarena.ai (exact token varies per request). Built-in browser capture q05 verbatim snippet: "DesignArena (Agentic) Leaderboard - Intelligence.AI ... #1. Claude Opus 5.5 (high). 1463 ; #2. GPT-6 Astra (max). 1402 ; #3. GPT-6.3 Astra (max). 1397" — rows are model+effort entries; capture does not separate harness.
- Tier: B/scope unclear (agent arena track exists by title, harness column not seen). Publisher sells a contestant: no. Status: new (ADVISOR lead, capture-based). How read: curl blocked + built-in browser capture q05. Confidence: low.

### Red Hat Coding Agent Leaderboard — harness comparison confirmed (update to D1 entry)
- URL (primary): https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard
- Update: HF Space API siblings list per-model result files for three harnesses, e.g. "results/itbench-aa-deepseek-v4-1-flash-claude-code.json", "results/itbench-aa-deepseek-v4-1-flash-opencode.json", "results/itbench-aa-deepseek-v4-1-flash-pi.json", "results/rh-swe-bench-deepseek-v4-1-flash-claude-code.json" / "-opencode.json" / "-pi.json" — same-model harness slices exist in the underlying results even where the Space UI presents model+harness jointly. Space lastModified 2026-12-14 per API.
- Tier: A slices exist within B board. Publisher sells a contestant: no (Red Hat models are contestants; board is Red Hat's).
- Status: update to known (D1 entry). How read: HF API siblings. Confidence: medium (filenames verbatim; scores are in D1 results.csv reading).

### Late captures and-02 to and-06 (Andorra Code provenance, no new board)
- Built-in browser captures and-02..and-06 trace the FrontierHarness Arena "Andorra Code (community)" entry: arena GitHub PRs #29/#30/#32/#34/#37 (merged, by mchang-andorra), task list expanded inline on arena page, and vendor pages (andorracode.com / code.andorralabs.com). No separate Andorra benchmark board found; Andorra Code is a contestant harness in the FrontierHarness Arena entry above. GitHub code search hit a sign-in wall per capture and-02 — not pursued.


### YouTube capture leads q27-q28 (video tests, no primary board traced)
- Built-in browser captures q27/q28 (YouTube search results) list video comparisons, e.g. "I gave Codex and Tirion the same 5 tasks", "Claude Code vs Codex vs OpenCode | Task: Build PowerPoint ... same AI model (GLM 5.3 Flash)", "Pi Coding Agent vs Claude Code vs OpenCode — I Tested All 3". These are video demonstrations without a published results table traced in this lane; recorded as leads for the video/social lane, not counted as boards here. Google/YouTube snippet text is not treated as a source for numbers.


## (a) Leads found but could not open (exact errors, D1b retries included)
- Retries of D1 leads (one retry each on 2026-12-22/23): https://arena.ai/leaderboard/code — curl 403, "Just a moment... Enable JavaScript and cookies to continue" (Cloudflare) — unchanged. https://harness-bench.ai/ and https://harness-bench.com/ — curl 000 (no response, 0 bytes) — unchanged. https://www.liveswebench.com/ — curl 000 — unchanged, but working domain liveswebench.ai opened (entry above). https://kprize.org/ — curl 403 CloudFront "ERROR: The request could not be satisfied. Request blocked." redirecting to docsend.com — unchanged.
- https://intelligence.ai/ , https://intelligence.ai/?arena=agents , https://intelligence.ai/code/overall-agentic , https://designarena.ai/ — curl 403 "Forbidden Forbidden syd1::<token>" (token differs per request).
- https://factory.com/Articles — HTTP 404 "Page not found | Factory ... Error These are not the droids you are looking for..." (D1 capture URL dead; working article URL in Factory entry above).
- https://bito.ai/blog/claude-code-vs-cursor-vs-codex-same-opus (guessed slug) — HTTP 404 "Page not found - Bito"; correct slug found via sitemap (entry above).
- https://gosuevals.com/agents — HTTP 404 S3 "NoSuchKey" (correct path agents.html).
- https://www.mindstudio.ai/blog/harness-arena-agent-comparison and /blog/harness-arena — HTTP 404 "Page Not Found" (capture q01 MindStudio Harness Arena post URL not reachable; Ondemand platform covered via GitHub instead).
- https://www.context.dev/blog/codex-vs-claude-code-opencode-cursor — HTTP 404 (capture q06 lead; not pursued further).
- https://simonshine.dk/ (capture q07 Simon Shine AutoAgents post host) — curl 000, 0 bytes.
- https://swe-arena-swe-agent-arena.hf.space/leaderboard — HTTP 404 "Error Cannot GET /leaderboard" (SPA route; data via /api/leaderboard instead — entry above).
- https://index.openhands.dev/home — HTTP 200, 1,439,531-byte JS SPA shell; bundle grep found no leaderboard rows (entry above).
- https://dpaia.dev/ — HTTP 200 JS SPA shell (3,378 bytes HTML); rows recovered from JS bundle (entry above) — task-set size still not retrieved.
- Captures q23-q26 (zh/ja/ko/ru search pages) are mostly vendor/editorial comparison posts (Baidu cloud articles, etc.) with no primary benchmark board naming 2+ agents and a results table in capture text; routed to D6/non-English lane, not counted here. Capture q23 snippet with numbers "Opus 4.7 以61 分小幅领跑" is a secondary score, no primary board traced in this lane.

## (b) Search queries / APIs used in D1b (do not repeat)
- Advisor leads opened directly: sigmabench.com (+/methodology/, /blog/codex-cli-.../, /latest/), voratiq.com, insights.logicstar.ai, nextjs.org/evals, swtbench.com, dpaia.dev (+/assets/index-D5WeY4iM.js), liveswebench.ai (+/assets/index-YIuWjCzP.js), gosuevals.com (+agents.html, top3.html, agents.js), stet.sh (+/leaderboard), programbench.com, codeclash.ai, homm3arena.com (+/report), intelligence.ai/designarena.ai (403), swe-arena-swe-agent-arena.hf.space (+/api/leaderboard, /api/config, app.js via HF Space raw).
- Hugging Face APIs: /api/datasets/harborframework/terminal-bench-2-leaderboard, /tree/main/submissions/terminal-bench/2.0?recursive=false (76 entries), raw README; /api/spaces/OpenHands/openhands-index/tree/main?recursive=true; /api/spaces/red-hat-emerging-technologies/coding-agent-leaderboard (already in D1, re-checked siblings only).
- gh: gh search repos "harness-arena" (found Ondemand-OSS/harness-arena, Pi-in-Go/buffon, frontier-harness-eval/arena, danaug23/harness-arena etc.); gh api repos/Ondemand-OSS/harness-arena/readme; gh api repos/Pi-in-Go/buffon/readme.
- Capture-driven primaries: factory.com/articles/terminal-bench-agent-comparison + /news/terminal-bench + sitemap.xml (q06/q13), bito.ai sitemap_index.xml -> blog-sitemap.xml -> /blog/claude-code-vs-cursor-vs-codex-copilot-pi-opus-5-5/ (q09), aimultiple.com/agentic-cli + /ai-coding-benchmark (q08/q17), codingagentcomparison.com (q26), aicharts.io/agents (q26).
- Retries: arena.ai/leaderboard/code, harness-bench.ai/.com, liveswebench.com, kprize.org, index.openhands.dev/home (see (a)).
- Captures read: q01-q26 all (q13 factory/droid, q14 amp, q15 kimi, q16 qwen/gemini, q17 goose, q18 harness tax, q19-q20 reddit, q21 x (1 result), q22 lobste.rs (0 results), q23 zh, q24 ja, q25 ko, q26 ru) plus and-01 (FrontierHarness Arena full text), and-02 (Andorra Code arena entry + PRs #29/#30/#32/#34/#37), and and-03..and-06 (Andorra Code vendor searches) which arrived during this run, and q27-q28 (YouTube search results). INDEX.txt re-checked at end.
