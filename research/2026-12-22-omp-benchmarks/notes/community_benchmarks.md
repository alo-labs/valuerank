# Oh My Pi (OMP) and Pi coding agent: community and independent benchmarks

Research date: 22 Dec 2026. Scope: third-party benchmarks, evals, bake-offs and measured comparisons that include Pi (badlogic/pi-mono; npm @mariozechner/pi-coding-agent) and/or Oh My Pi (can1357/oh-my-pi), and Pi or OMP against other coding agents.

Method and limits. Tools: WebSearch (11 queries), WebFetch (14 calls; 12 pages read, one site failed, one redirect followed), and the GitHub repository search API via curl. Reddit (www.reddit.com) and Hacker News (hn.algolia.com) returned HTTP 403 from the agent proxy, so no Reddit or HN page was read; only search-engine snippets and secondary write-ups surfaced. WebFetch returns a small model's answer to my prompt rather than the raw page; I checked figures within each answer and flag ambiguous or chart-only figures. "Measured" means the author reports runs with pass/fail, timing, token or cost data. "Anecdotal" means a single-user impression with no counts. "(my arithmetic)" marks figures I derived. Name checks: github.com/seandavi/pi-freehand was not searched for, and nothing about it surfaced. oh-my-opencode appears in one test only as the codebase under test, not as a harness. The first search returned Raspberry Pi results, which I discarded.

## Key Question 1: Which third-party tests include OMP and/or Pi, and with what details?

### Takeaway
Only one measured test compares OMP as an agent against other agents: Composio's "Pi vs OMP" post (1 Sep 2026; DeepSeek V4 Flash; 30 tasks; one run per task). Composio sells agent tooling, so this is a vendor test, not an independent one. About eight other third-party items include Pi but not OMP; several are secondary relays and most have small samples. The one OMP-related benchmark by OMP's publisher (Stencil, Feb 2026) compares edit formats, not agents.

### Cited Findings

**T1. Composio, "Pi vs OMP (Oh My Pi Agent): Everything You Need to Know"**, [composio.dev/blog/pi-vs-omp](https://composio.dev/blog/pi-vs-omp). Dated 1 Sep 2026; author "Shrijal" per the fetched text.
- Agents: Pi, OMP, Claude Code, Codex, DeepAgents, Hermes, OpenCode. The page says "eight" harnesses but names seven; the eighth is never named. [Composio](https://composio.dev/blog/pi-vs-omp)
- Model: DeepSeek V4 Flash for all. The page says "Same model, same tasks, same tools, same verifier checks," but also says "Pi ran on high reasoning instead of max" and "24 of its 30 trials went through the official DeepSeek API instead of OpenRouter." OMP's reasoning setting and API route are not stated. [Composio](https://composio.dev/blog/pi-vs-omp)
- Tasks: 30 "hard agentic tool use tasks against real apps through our hosted MCP router," each capped at 900 s. One run per task (Pi logged 30 trials). No variance reported. [Composio](https://composio.dev/blog/pi-vs-omp)
- Results: Pi 20/30 (66.7%), median 132.2 s, 558,885 average tokens per task, $0.56 total, $0.028 per pass. OMP 17/30 (56.7%), median 272.4 s ("slowest of all eight harnesses"), 742,283 average tokens per task, $1.75 total, $0.103 per pass (per-pass figures match total divided by passes, my arithmetic). Claude Code 16, Codex 16, DeepAgents 16, Hermes 15, OpenCode 14 (bare pass counts; the text gives no time, token or cost figures for these). [Composio](https://composio.dev/blog/pi-vs-omp)
- Overlap: Pi and OMP passed the same 16 tasks and failed the same 9. Pi alone passed 4 tasks (Slack action items; Sheets approval update; Errand intake; Reimbursement audit). OMP alone passed 1 (GCal free/busy batch). [Composio](https://composio.dev/blog/pi-vs-omp)
- Author's caveats: "The cost numbers especially should be read with those two catches in mind"; "this one is genuinely not a crazy win either way." The cost method is not described. The full method is in a linked article, "Finding the best harness for DeepSeek v4 Flash," which I did not read. [Composio](https://composio.dev/blog/pi-vs-omp)
- Affiliation: Composio publishes the post, sells MCP and agent-integration products, and ran the tools through its own hosted MCP router. No sponsorship disclosure for Pi or OMP was found. [Composio](https://composio.dev/blog/pi-vs-omp)
- Repeated by [AgentConn, 2 Sep 2026](https://agentconn.com/blog/eval-harness-benchmark-cost-2026/): "Across 240 runs" (eight harnesses times 30 tasks, my arithmetic); medians from 122.7 s (Claude Code) to 272.4 s (Oh My Pi); "only 6 of 30 workflows were completed successfully by every harness." AgentConn's paraphrase names four harnesses (Claude Code, Codex, OpenCode, Oh My Pi) from a Composio sentence whose source I did not locate. This is a repeat, not a second test.

**T2. Arena, "HarnessTax: How Much Does the Harness Matter for Coding Agents?"**, [arena.ai/blog/coding-agents-harness-tax](https://arena.ai/blog/coding-agents-harness-tax). Published 16 Sep 2026, revised 18 Sep 2026. Byline "Arena Team"; the citation block lists six researchers (Pan, Yang, Arabzadeh, Chiang, Stoica, Zaharia).
- Agents: Claude Code, Codex CLI, Pi. OMP not mentioned. [Arena](https://arena.ai/blog/coding-agents-harness-tax)
- Models: 21 model-harness pairs over seven models. Named: Claude Fable 5, Sonnet 4.6, Opus (no version), GPT-5.6 Luna, GPT-5.6 Sol, Kimi K3. The seventh is not named in the fetched text.
- Tasks: SWE-bench Lite and Terminal-Bench 2.0, 30 random tasks each; three attempts per task (90 attempts per pair per benchmark); "high" effort; 100-turn cap per attempt.
- Pi quote: "Pi reaches the Pareto frontier on both benchmarks by providing just four tools: read, write, edit, and bash."
- Results (success per attempt): SWE-bench Lite, Fable 5: 97.8% Claude Code, 96.7% Codex, 96.7% Pi (benchmark inferred from context; the fetched line does not name it). SWE-bench Lite, Sonnet 4.6: 68.9% Codex vs 66.7% Claude Code "at a similar cost" (no Pi on this line). Terminal-Bench 2.0, GPT-5.6 Sol: 83.3% Pi vs 78.9% Codex. (my arithmetic: these are 88, 87, 87, 62, 60, 75 and 71 attempts out of 90, so every gap is 0 to 4 attempts.)
- Cost (computed from a fixed direct-API price list dated 1 Sep 2026, not billed spend): Fable 5, Claude Code $1.33 vs Pi $0.67 (benchmark not named on that line). Geometric-mean ratios: Claude Code about 2.0x Pi and 1.6x Codex on SWE-bench Lite; Claude Code about 1.5x Pi on Terminal-Bench 2.0. GPT-5.6 Sol on Terminal-Bench 2.0: Pi $0.42 vs Codex $0.76. [Arena](https://arena.ai/blog/coding-agents-harness-tax)
- Turns and context: Pi 15.4 and Claude Code 15.3 average turns per attempt (Fable 5, SWE-bench Lite). Claude Code's mean initial context is "over 10x Pi's" across all seven models. [Arena](https://arena.ai/blog/coding-agents-harness-tax)
- Aggregate: average harness effect "within ±2% on SWE-bench Lite and within about ±5% on Terminal-Bench 2.0"; "an alternative harness achieves the highest observed success rate in nine of twelve comparisons" (the page does not say which harness). [Arena](https://arena.ai/blog/coding-agents-harness-tax)
- Caveats on the page: network and web-tool blocks apply to SWE-bench Lite only; turn definitions vary by harness; cost does not explain the full cost gap; Pi also used "subscription keys," which the page does not reconcile with list-price costing. 95% bootstrap confidence intervals are described, but their values are not in the fetched text. [Arena](https://arena.ai/blog/coding-agents-harness-tax)
- Disclosures on the page: Arena Intelligence sponsored API access; Laude provided Anthropic API credits; AWS compute credits via the Amazon AI Fellowship; lab gifts from 12 companies. The publisher also runs leaderboards, which the page does not address. [Arena](https://arena.ai/blog/coding-agents-harness-tax)
- The page's Pi reference links to an "earendil-works/pi" coding-agent package (per the fetched text). That is not badlogic/pi-mono; check whether the project moved before treating them as one project.

**T3. d1-m4ss, harness-benchmark (GitHub, MIT; handle d1-m4ss, no personal name given)**, [github.com/d1-m4ss/harness-benchmark](https://github.com/d1-m4ss/harness-benchmark). No run dates on the page (footer "© 2026"); the stored copy was retrieved 2026-10-09.
- Agents: Codex, Pi, Claude Code, OpenCode (stable and beta). OMP not included. "OpenCodex" is the author's proxy for the Codex and Claude Code routes, not a separate harness.
- Models: GPT-5.6 Luna (GPT series); Muse Spark 1.2 Contributor (Muse series). An early Claude Code pass quietly fell back to "Sonnet 5"; those rows were archived and excluded.
- Tasks: GPT series, 2 tasks (read-only repo navigation; coding fix with tests). Muse series, 4 tasks (web research; repo navigation; scope restraint; controlled regression). The codebase under test is oh-my-opencode-slim at a pinned commit; it is not a harness.
- Runs: planned 3 per task. The cost table counts 24 runs for the GPT series and 37 of 44 planned for Muse. [d1-m4ss](https://github.com/d1-m4ss/harness-benchmark)
- Muse Task 4 (controlled regression, 2 runs per harness; mean wall time / mean total input / correctness): Pi 104.0 s / 267k / 2/2; Codex via OpenCodex 110.4 s / 446k / 2/2; Claude Code via OpenCodex 112.5 s / 444k / 2/2; OpenCode beta 0/2 ("tested setup failed"). The author says Pi used about 40% less cumulative input than Codex and Claude here. [d1-m4ss](https://github.com/d1-m4ss/harness-benchmark)
- GPT coding task (median of 3 runs; wall time / total input / correctness): Codex 107.7 s / 505k / 3/3; Pi 141.0 s / 525k / 3/3; OpenCode stable 274.4 s / 1.80M / 3/3; OpenCode beta 402.8 s / at least 1.02M / 3/3. [d1-m4ss](https://github.com/d1-m4ss/harness-benchmark)
- Token-equivalent cost estimates (lower bounds, not invoices; per model, not per harness): GPT-5.6 Luna $4.17; Muse Spark 1.2 Contributor $0.27. [d1-m4ss](https://github.com/d1-m4ss/harness-benchmark)
- Author's caveats: small sample; Task 4 is an injected regression, "likely simpler than real bugs"; setups are "lean and tuned, not stock"; OpenCode child-session usage may be missing, so its totals are lower bounds; an early parser missed test runs (since corrected); "Don't merge GPT and Muse rows into one ranking." Raw session logs are not published, and the linked RESULTS.md is not on the page. [d1-m4ss](https://github.com/d1-m4ss/harness-benchmark)

**T4. Benchgen, "Best Coding Agent Harness 2026: Same Model, 14 Harnesses, Up to 11 Points Apart"**, [benchgen.com/blog/coding-agent-harness-benchmark-2026](https://benchgen.com/blog/coding-agent-harness-benchmark-2026). Published 10 Dec 2026; no author; publisher Benchgen.
- Source status: the post says "Artificial Analysis ran the experiment" and "every number below comes from the Artificial Analysis Coding Agent Index harness comparison." This is an AA result relayed by Benchgen, not an independent test. I did not read AA's own methodology page.
- Agents: 14 harnesses, including Pi, Codex, Claude Code and OpenCode. OMP not included. The page never says which project "Pi" is. [Benchgen](https://benchgen.com/blog/coding-agent-harness-benchmark-2026)
- Models: GLM-5.3-Flash and GPT-6 Luna, both at maximum reasoning effort with default harness settings. Claude Fable 5.2 and GPT-6.2 Astra were "tested in their own harness only." [Benchgen](https://benchgen.com/blog/coding-agent-harness-benchmark-2026)
- Index (AA Coding Agent Index v2.1): FrontierCode-AA 2.0 (132 tasks), Terminal-Bench 4.1 (66), SWE-Atlas-QnA-AA (124); each task runs three times (my arithmetic: 966 runs per harness per model). [Benchgen](https://benchgen.com/blog/coding-agent-harness-benchmark-2026)
- Index scores (0-100): GLM-5.3-Flash: Claude Code 38.9 (#1), Pi 29.8 (#12), Codex 27.8 (#13, last). GPT-6 Luna: Codex 25.9 (#1), Claude Code 22.2 (#6), Pi 21.2 (#9). [Benchgen](https://benchgen.com/blog/coding-agent-harness-benchmark-2026)
- GLM sub-scores (FrontierCode-AA 2.0 / SWE-Atlas-QnA-AA / Terminal-Bench 4.1): Claude Code 18.8 / 55.6 / 42.4; OpenCode 19.3 / 55.4 / 40.9; Pi 15.5 / 47.3 / 26.8; Codex 15.1 / 46.5 / 21.7. [Benchgen](https://benchgen.com/blog/coding-agent-harness-benchmark-2026)
- Caveats: two models; default settings; no error bars for this comparison (the ±3 figure comes from a separate Terminal-Bench board); the post's own rule is "Treat differences under 2 points as a tie"; costs are API token costs from AA's runs, not subscription prices; raw data is cited as a local file path, not a public URL. [Benchgen](https://benchgen.com/blog/coding-agent-harness-benchmark-2026)

**T5. AgentConn, "Same Model, 17x the Cost: How Your Harness Decides Who Wins"**, [agentconn.com/blog/eval-harness-benchmark-cost-2026](https://agentconn.com/blog/eval-harness-benchmark-cost-2026/). 2 Sep 2026; "AgentConn Team." It summarizes other studies:
- FrontierHarness (a Show HN project by Runta, which the page says "sells agent runtimes"): Kimi K3 only, held constant; "the same 30 coding tasks"; "360 trials across 12 configurations of 9 harnesses." Harnesses: Codex, Claude Code, DSH Creator, Pi, DSH Standard, Kimi Code, Exo Harness, OpenCode, Hermes. Pass rates: Codex 66.7%; Claude Code 63.3% (median cost per task $18.34; $0.288 per success); DSH Creator 63.3%; Pi 60.0% (median $2.43 per task; cost per success "Low"); DSH Standard 60.0%; Kimi Code 56.7%; Exo Harness 53.3% ($1.05 median); OpenCode 50.0% ($0.062 per success); Hermes 50.0%. One task is 3.3 points at n=30 (my arithmetic). The intro calls $1.05 to $18.34 the "cost per successful pass," but the table files those figures as median cost per task; the fetched text flags this and the undefined metric. [AgentConn](https://agentconn.com/blog/eval-harness-benchmark-cost-2026/)
- Databricks: "Opus 4.8 via Pi cost approximately $0.74/task versus $1.94/task through the native harness," on "their own multi-million-line codebase"; no task or trial counts; the native harness is not named. [AgentConn](https://agentconn.com/blog/eval-harness-benchmark-cost-2026/)
- Harness-Bench: GPT-5.3-Codex and Claude Opus 4.6; "5,194 execution trajectories across 106 sandboxed tasks." The summary names no harnesses, so OMP and Pi status is unknown; I did not locate the primary source. [AgentConn](https://agentconn.com/blog/eval-harness-benchmark-cost-2026/)

**T6. Stencil (Can Bölük), "We improved 15 LLMs at coding in one afternoon. Only the harness changed." (12 Feb 2026)**, [stencil.so/blog/the-harness-problem](https://stencil.so/blog/the-harness-problem). The URL blog.can.ac/2026/02/12/the-harness-problem/ redirects here.
- Not an agent test. It compares three edit formats (patch, replace/str_replace, hashline) in one setup. The page never names the agent that ran the tasks, and Pi and OMP are not benchmarked. The benchmark code is linked under the OMP repository (packages/react-edit-benchmark, per the fetched text). [Stencil](https://stencil.so/blog/the-harness-problem)
- Affiliation: the post is on Stencil's blog and the footer names Stencil Labs, Inc. The OMP repository describes itself as "Built by Stencil Labs" (GitHub API, 22 Dec 2026; [github.com/can1357/oh-my-pi](https://github.com/can1357/oh-my-pi)). The page links its code and per-run reports to github.com/can1357/omp. The author's name matches the can.ac domain, which suggests can1357 is the same person, but I did not confirm this on any page. Either way, the benchmark comes from the company that publishes OMP, and the page does not discuss that.
- Models (16): Grok Code Fast 1, MiniMax M2.1, Devstral Medium, GLM-4.5 Air, GLM-4.7, GPT-5.1 Codex Mini, Grok-4.1 Fast, Grok 4 Fast, Qwen Turbo, Claude Sonnet 4.5, Claude Haiku 4.5, Gemini 2.5 Flash Lite, Kimi K2.5, Gemini 3 Flash, GPT-5.2 Codex, DeepSeek V3.2. [Stencil](https://stencil.so/blog/the-harness-problem)
- Tasks: 180 tasks times 3 runs, fresh session each. Each task is a React file with one injected mutation (swapped operators, flipped booleans, off-by-one, deleted optional chaining, renamed variables) that the agent must undo. [Stencil](https://stencil.so/blog/the-harness-problem)
- Results (printed deltas; the page does not define the Δ or its baseline): Grok Code Fast 1 "from 6.7% to 68.3%, a tenfold improvement" (text); table Δ vs patch +64.6. GPT-5.1 Codex Mini 60.0% to 77.5% (largest gain in the caption). Caption: "hashline beats patch in 14/16 models; the v2 revision improves further in 12/16." Callout: "+15 pts avg over patch, 16 models"; output tokens "−61%" in the best case. [Stencil](https://stencil.so/blog/the-harness-problem)
- My arithmetic on those numbers: the mean of the 16 printed Δ-vs-patch values is about +20.4, not +15; 6.7% to 68.3% implies +61.6, while the table prints +64.6 vs patch; the title says 15 models and the body says 16. No variance, confidence intervals or significance tests are given.
- The author's own caveats: "we don't expect 100% success rate here"; valid alternative fixes may not match the original file; untested speculation that GPT Codex token selection is "almost certainly biased to fit this structure." Cost: "~$300 spent benchmarking." [Stencil](https://stencil.so/blog/the-harness-problem)

**T7. Kimchi, "Same model, different harness: Terminal-Bench 2.1" (7 Sep 2026; Michal Ján Sallem)**, [kimchi.dev/blog/same-model-different-harness-terminal-bench](https://kimchi.dev/blog/same-model-different-harness-terminal-bench). Context only: no Pi or OMP.
- GLM-5.2 only; Terminal-Bench 2.1, 89 tasks, each run five times and averaged. Kimchi 72.6%, Cursor 69.0%, Claude Code 65.4%, Opencode 59.8%. The page reports a 13.0-point spread; top minus bottom is 12.8 (my arithmetic). [Kimchi](https://kimchi.dev/blog/same-model-different-harness-terminal-bench)
- Vendor-run: Kimchi is one of the four harnesses and ranks first. The author calls the Opencode result "directional, not a controlled comparison" and says those runs came from "different time periods." No variance reported. [Kimchi](https://kimchi.dev/blog/same-model-different-harness-terminal-bench)

**T8. arXiv 2608.26218, "Same Model, Different Harness: Different Coding-Agent Results" (Sydney Lewis; submitted 26 Aug 2026)**, [arxiv.org/abs/2608.26218](https://arxiv.org/abs/2608.26218). Context only; abstract-level read. One harness in two configurations (control vs. a treatment that shortens older tool results); Pi and OMP not mentioned. On a tight-window SWE-bench Verified subset (169 tasks), mean per-task F2PF goes "from 28 percent to 49 percent" and complete solutions "from 43 to 72" (no unit given). Models: Qwen3.6 plus three unnamed models. No run counts or variance in the abstract. [arXiv](https://arxiv.org/abs/2608.26218)

**T9. Gojira blog, "Pi vs Claude Code: A Same-Day, Same-Project Bake-Off" (19 Apr 2026; footer name Keiji Kanazawa)**, [gojira-blog.pages.dev/blog/pi-vs-claude-code](https://gojira-blog.pages.dev/blog/pi-vs-claude-code/). Anecdote.
- Pi vs Claude Code only. One MVP per tool, built from shared markdown specs. Stated model: "Claude Opus 4.7, high thinking budget." The author also writes "I assumed it was Sonnet by default" about Pi and never checks it. The built apps used different runtimes ("Claude Agent SDK" vs "Pi itself"), which the author lists but does not flag. [Gojira](https://gojira-blog.pages.dev/blog/pi-vs-claude-code/)
- No run counts or token or cost figures. Informal only: the Pi build took "a couple of hours"; Claude Code was "meaningfully faster," with "fewer bugs to start." [Gojira](https://gojira-blog.pages.dev/blog/pi-vs-claude-code/)

**T10. 0dev daily-news summary of a Reddit post by /u/xquarx (r/LocalLLaMA), 26 Jul 2026**, [0dev.duckdns.org/en/posts/benchmark-compares-claude-code-opencode-and-pi-agent-harnesses](https://0dev.duckdns.org/en/posts/benchmark-compares-claude-code-opencode-and-pi-agent-harnesses). The underlying Reddit post was not accessible.
- Agents: Claude Code, OpenCode, Pi. OMP not mentioned.
- Model: DeepSeek V4 Flash via vLLM at about 180 tokens/s, presented as isolating "the scaffolding as the sole variable."
- Result: Claude Code took "nearly four times longer" than the quickest harness (not named; no absolute times). No task set, run count, pass rate or cost in the summary. [0dev](https://0dev.duckdns.org/en/posts/benchmark-compares-claude-code-opencode-and-pi-agent-harnesses)

**T11. YuGiMob, pi-edit-benchmark (GitHub, MIT)**, [github.com/YuGiMob/pi-edit-benchmark](https://github.com/YuGiMob/pi-edit-benchmark). Tests edit tools for Pi. It is not OMP, and not full Pi: the harness uses a simulated ExtensionAPI and a system prompt that mirror Pi's. The page says "Full Pi agent: not run as such."
- Contenders: Pi built-in exact-text edit (builtin-edit); tolerant text-replace tools (@cortexkit/aft-pi, @xynogen/pix-edit, pi-semantic-edit); hash-anchored editors (pi-hashline-edit-pro, pi-hashline-readmap, @agimon-ai/doompi-edit); a repairing override (pi-edit-guard); a shell-only baseline (builtin-bash). [YuGiMob](https://github.com/YuGiMob/pi-edit-benchmark)
- Models (10): cloud via opencode-go: DeepSeek V4.1 Flash, MiMo 2.6 Flash, Qwen3.8-Flash, MiMo-V2.6-Pro, GLM 5.3 Flash, Muse Spark 1.3 Contributor; local via llama.cpp: Qwen3.8-27B, Gemma 4 26B A4B, K2 Horizon 7B, K2 Horizon 3.7B.
- Scope: 34 scenarios (23 core; 11 staleness/concurrency); 3,060 runs, one per cell (my arithmetic from the 306-per-model denominator).
- Pass totals (of 340 per tool): pi-hashline-edit-pro 338 (99%); builtin-bash 316 (93%); @xynogen/pix-edit 312 (92%); builtin-edit 307 (90%); pi-semantic-edit 299 (88%); @cortexkit/aft-pi 298 (88%); @agimon-ai/doompi-edit 297 (87%); pi-hashline-readmap 296 (87%); pi-edit-guard 295 (87%). [YuGiMob](https://github.com/YuGiMob/pi-edit-benchmark)
- Cost: $3.22 for cloud runs; local runs listed at $0. Average tokens per run about 6,000 to 13,000. [YuGiMob](https://github.com/YuGiMob/pi-edit-benchmark)
- Caveats: results rescored offline from saved traces with an updated evaluator; newer aft-pi and doompi releases came out after the run and were not tested; four of 3,060 runs aborted early; local models ran in separate sessions. No run date; the newest dated item is a 24 Sep 2026 popularity snapshot.

**T12. badlogic/pi-terminal-bench (GitHub, MIT)**, [github.com/badlogic/pi-terminal-bench](https://github.com/badlogic/pi-terminal-bench). A Harbor agent adapter for pi on Terminal-Bench 2.0. The page holds installation and run instructions and leaderboard-submission commands, but no Pi results or run counts. It could produce official Pi entries; I did not check the leaderboard.

**Other OMP repositories (GitHub search, 22 Dec 2026; not benchmarks).** [can1357/oh-my-pi](https://github.com/can1357/oh-my-pi): 41,764 stars; created 2025-12-31; last push 2026-12-22; description "Coding agent with the IDE wired in. Built by Stencil Labs." Add-ons such as [omp-boundless-swarm](https://github.com/lutr0/omp-boundless-swarm), [omp-kit-companion](https://github.com/JYeswak/omp-kit-companion) and [omp-config](https://github.com/Erdemina/omp-config) have 0 to 6 stars and descriptions that do not describe benchmarks.

### Inferences
- Only one measured test puts OMP in the same table as Pi and other agents (T1). Everything about OMP against other agents rests on one vendor-run experiment with 30 tasks and one run each.
- Pi appears in about eight other third-party items; OMP appears only in the Composio test and its AgentConn repeat. Pi's evidence is broader, but its two best-sampled tests (T2, T4) do not include OMP.
- The OMP-published hashline benchmark (T6) supports only the narrow claim that hash-anchored edits beat patch and replace in that setup. It does not test OMP as an agent.
- T11 shows hash-anchored editors for Pi scoring highest in a simulated Pi harness. That is evidence about a Pi extension, not about OMP.

### Gaps
- Reddit and Hacker News: the agent proxy returned 403 for hn.algolia.com and www.reddit.com, and WebSearch surfaced no reddit.com or news.ycombinator.com page. Threads on r/ClaudeAI, r/codex, r/ChatGPTCoding and r/opencodeCLI were not read.
- The Terminal-Bench leaderboard (tbench.ai) was not checked for official Pi entries.
- "Pi" is named without a project identity in Benchgen and in AgentConn's FrontierHarness summary. The Arena page's "earendil-works/pi" link is not badlogic/pi-mono.
- Harness-Bench and the Databricks post (both via T5) have no primary source or harness list in my reads.
- Not searched: pi-freehand; "shittycodingagent"; YouTube; Discord; Zhihu, Bilibili, V2EX, CSDN; Zenn, Qiita, note.com; Korean; Habr; German; Portuguese. The Chinese query returned tutorials only; the Japanese query returned English pages.

## Key Question 2: Do any tests compare OMP vs plain Pi on the same model, and what did they find?

### Takeaway
One test does: Composio (1 Sep 2026), DeepSeek V4 Flash, 30 tasks, one run each. Pi passed 20/30 to OMP's 17/30, ran faster (median 132 s vs 272 s) and cost less ($0.56 vs $1.75 total). The pass-rate gap rests on five discordant tasks (sign-test p of about 0.38, my arithmetic), so the ordering is not established; the speed and cost gaps are larger but still come from single runs.

### Cited Findings
- Pi 20/30, median 132.2 s, 558,885 average tokens per task, $0.56 total, $0.028 per pass; OMP 17/30, median 272.4 s, 742,283 average tokens per task, $1.75 total, $0.103 per pass. [Composio](https://composio.dev/blog/pi-vs-omp)
- Same model (DeepSeek V4 Flash); Pi at "high" reasoning instead of "max"; 24 of Pi's 30 trials via the official DeepSeek API; OMP's settings not stated. [Composio](https://composio.dev/blog/pi-vs-omp)
- Pi alone passed 4 tasks and OMP alone passed 1; both passed 16 and both failed 9. [Composio](https://composio.dev/blog/pi-vs-omp)
- AgentConn repeats the same OMP median (272.4 s, the slowest figure in its summary); this is a repeat, not an independent result. [AgentConn](https://agentconn.com/blog/eval-harness-benchmark-cost-2026/)

### Inferences
- The speed and cost gaps are about 2x and 3x (my arithmetic). They are the more consistent part of the result, but they still come from one run per task.
- The 20-vs-17 pass gap rests on five tasks. A two-sided sign test on the five discordant tasks gives p of about 0.38 (my arithmetic), so the pass ordering is not established.
- OMP's reasoning level and API route are unreported, so a configuration effect cannot be ruled out in either direction.

### Gaps
- No repeated runs or variance; no other same-model OMP vs Pi test was found, on any model.
- OMP's reasoning level and API route are not given; the cost method is not described.
- The full methodology article ("Finding the best harness for DeepSeek v4 Flash") was not read. The eighth harness in the test is never named.

## Key Question 3: Do any tests compare Pi or OMP vs Claude Code or Codex with the same model?

### Takeaway
Yes for Pi, in several tests, with mixed results. Arena (Sep 2026) has Pi within 0 to 4 attempts (of 90) of Claude Code or Codex on success, at about half Claude Code's cost on Fable 5. The AA index (relayed by Benchgen, Dec 2026) has Pi below Claude Code on both models, above Codex on GLM-5.3-Flash (29.8 vs 27.8) and below Codex on GPT-6 Luna (21.2 vs 25.9). FrontierHarness (Sep 2026) has Pi at 60.0%, Claude Code 63.3% and Codex 66.7% over 30 tasks. For OMP, the only comparison with Claude Code or Codex is Composio: OMP 17/30 vs 16/30 for each, with OMP the slowest of the eight harnesses.

### Cited Findings
- Arena, SWE-bench Lite (Fable 5): 97.8% Claude Code, 96.7% Codex, 96.7% Pi. Terminal-Bench 2.0 (GPT-5.6 Sol): 83.3% Pi vs 78.9% Codex. Fable 5 cost: $1.33 Claude Code vs $0.67 Pi (list-price computation). [Arena](https://arena.ai/blog/coding-agents-harness-tax)
- Arena, SWE-bench Lite (Sonnet 4.6): 68.9% Codex vs 66.7% Claude Code, "at a similar cost." [Arena](https://arena.ai/blog/coding-agents-harness-tax)
- d1-m4ss, Muse Task 4: Pi 104.0 s, Codex via OpenCodex 110.4 s, Claude Code via OpenCodex 112.5 s, all 2/2 correct. GPT coding task: Codex 107.7 s vs Pi 141.0 s median, both 3/3. [d1-m4ss](https://github.com/d1-m4ss/harness-benchmark)
- AA index via Benchgen: GLM-5.3-Flash: Claude Code 38.9, Pi 29.8, Codex 27.8. GPT-6 Luna: Codex 25.9, Claude Code 22.2, Pi 21.2. [Benchgen](https://benchgen.com/blog/coding-agent-harness-benchmark-2026)
- FrontierHarness via AgentConn (Kimi K3, 30 tasks): Codex 66.7%, Claude Code 63.3% (median $18.34 per task), Pi 60.0% (median $2.43 per task). [AgentConn](https://agentconn.com/blog/eval-harness-benchmark-cost-2026/)
- Composio, DeepSeek V4 Flash: OMP 17/30, Claude Code 16/30, Codex 16/30. [Composio](https://composio.dev/blog/pi-vs-omp)
- Databricks via AgentConn: Opus 4.8 via Pi about $0.74 per task vs $1.94 through an unnamed native harness; no counts. [AgentConn](https://agentconn.com/blog/eval-harness-benchmark-cost-2026/)
- Gojira: one MVP each, Pi vs Claude Code; Claude Code "meaningfully faster" (informal, no counts). [Gojira](https://gojira-blog.pages.dev/blog/pi-vs-claude-code/)
- 0dev summary of a Reddit post: Claude Code "nearly four times longer" than the quickest of three harnesses on the same DeepSeek V4 Flash model (no absolute numbers). [0dev](https://0dev.duckdns.org/en/posts/benchmark-compares-claude-code-opencode-and-pi-agent-harnesses)

### Inferences
- On the best-sampled test (Arena), Pi's success is statistically indistinguishable from Claude Code and Codex. Claude Code leads Pi on Fable 5 SWE-bench Lite by one attempt; Pi leads Codex on Terminal-Bench 2.0 by four.
- The ranking changes with model and benchmark. On the AA index Pi is below Claude Code on both models, but above Codex on GLM-5.3-Flash and below it on GPT-6 Luna. On Terminal-Bench 4.1 for GLM, Pi (26.8) is well below Claude Code (42.4) and above Codex (21.7). No consistent order emerges.
- Pi is cheaper than Claude Code in the price-list figures from Arena, FrontierHarness and Databricks, and cheaper than Codex in Arena's Terminal-Bench 2.0 figure. The cost definitions differ across these, and d1-m4ss shows Pi using slightly more input than Codex on the GPT coding task (525k vs 505k).
- No test gives statistically clear OMP vs Claude Code or Codex results.

### Gaps
- Arena does not report Codex cost on Fable 5. Pi's "subscription keys" are not reconciled with list-price costing.
- The AA primary page and its per-pair comparison pages (artificialanalysis.ai/agents/coding-agents/comparisons/...) were not read; they fall to the AA researcher.
- No test compares wall-clock time for Pi, Claude Code and Codex beyond the 2 to 4 tasks in d1-m4ss.

## Key Question 4: How rigorous is each test, and which claims are measured vs opinion?

### Takeaway
The largest samples (Arena: 90 attempts per pair per benchmark; the AA index: about 966 runs per harness per model, per Benchgen's arithmetic) do not include OMP. A single pass rate from 30 tasks carries roughly ±18 points of 95% uncertainty (my arithmetic at p of about 0.5), so the Composio and FrontierHarness results can detect only large differences. The other tests are small (2 to 4 tasks), vendor-run or anecdotal.

### Cited Findings
- Arena: measured; 90 attempts per pair per benchmark; confidence intervals described but not reported in the fetched text; costs computed from list prices; sponsorship disclosed; the publisher runs leaderboards (not addressed). Roughly ±3 to ±10 points of uncertainty on a single rate (my arithmetic). [Arena](https://arena.ai/blog/coding-agents-harness-tax)
- Composio: measured; 30 tasks, one run each; vendor-run through its own MCP router; asymmetric Pi settings; cost method not described. [Composio](https://composio.dev/blog/pi-vs-omp)
- d1-m4ss: measured but tiny (2 to 4 tasks, 1 to 3 runs); code and reproduction instructions public under MIT; raw logs unpublished; many limits disclosed by the author. [d1-m4ss](https://github.com/d1-m4ss/harness-benchmark)
- AA index via Benchgen: measured by AA (about 966 runs per harness per model); no error bars for this comparison; relayed without independent review; raw data is a local path, not public. [Benchgen](https://benchgen.com/blog/coding-agent-harness-benchmark-2026)
- FrontierHarness via AgentConn: measured, 30 tasks; vendor (Runta, which "sells agent runtimes"); cost metric undefined; intro and table disagree; commenters note "with just 30 samples" and that harness code was not published. [AgentConn](https://agentconn.com/blog/eval-harness-benchmark-cost-2026/)
- Stencil hashline benchmark: measured, 180 tasks times 3 runs, synthetic injected bugs; published by the company behind OMP; arithmetic inconsistencies noted in T6. [Stencil](https://stencil.so/blog/the-harness-problem)
- YuGiMob: measured, 3,060 runs (one per cell), per-run traces and code public; simulated Pi harness rather than the real agent. [YuGiMob](https://github.com/YuGiMob/pi-edit-benchmark)
- Kimchi: measured (89 tasks times 5 trials); vendor self-test; no variance; no Pi or OMP. [Kimchi](https://kimchi.dev/blog/same-model-different-harness-terminal-bench)
- Gojira and 0dev: anecdotal; no counts. [Gojira](https://gojira-blog.pages.dev/blog/pi-vs-claude-code/); [0dev](https://0dev.duckdns.org/en/posts/benchmark-compares-claude-code-opencode-and-pi-agent-harnesses)

### Inferences
- Only Arena and the AA index have sample sizes large enough to separate Pi from Claude Code or Codex by a few points, and neither includes OMP. Weight the other items as supporting evidence.
- Explicit sponsorship disclosure appears only in Arena. Composio, Runta, Kimchi and Stencil each have a commercial or project stake in the tools they test, and none of their pages discusses that stake as a conflict.

### Gaps
- Arena's confidence intervals and AA's primary methodology were not visible in the fetched text.
- No test reports wall time and token counts with variance across 10 or more tasks.

## Key Question 5: What other leads exist, and what could not be verified?

### Takeaway
About 30 further URLs surfaced in search results or GitHub search. I did not open most of them, and their titles suggest mostly tutorials and opinion pieces. Worth a follow-up read: the Composio single-agent posts, the multi-harness Medium post, the openclawdatabase summary of an earlier "Composio 30-task" test, the Juejin experience post, and the nwyin.com hashline page.

### Cited Findings (not verified; titles or descriptions from search results only)
- Composio, "Pi Agent vs Claude Code in 2026: What I Learned After 100 Hours With Both": [composio.dev/blog/pi-agent-vs-claude-code](https://composio.dev/blog/pi-agent-vs-claude-code)
- Composio, "Pi Agent vs OpenAI Codex: Which Coding Agent Should You Use in 2026?": [composio.dev/blog/pi-agent-vs-codex](https://composio.dev/blog/pi-agent-vs-codex)
- devtoolpicks, "Pi vs Claude Code: An 8x Smaller Prompt and a Third of the Cost on One Bug Fix" (title suggests one task): [devtoolpicks.com/blog/pi-vs-claude-code](https://devtoolpicks.com/blog/pi-vs-claude-code)
- Towards AI, "Pi vs Claude Code: 4 tools, lower cost, no sandbox": [pub.towardsai.net/pi-vs-claude-code-4-tools-lower-cost-no-sandbox-4a34c8a5c9eb](https://pub.towardsai.net/pi-vs-claude-code-4-tools-lower-cost-no-sandbox-4a34c8a5c9eb)
- Medium/tech-stackups, "Coding Agent Harness Comparison 2026: Claude Code, Codex, Amp, OpenCode, Gemini CLI, Pi" (multi-harness; not read): [medium.com/tech-stackups/coding-agent-harness-comparison-2026-claude-code-codex-amp-opencode-gemini-cli-pi-command-ba441d499bc3](https://medium.com/tech-stackups/coding-agent-harness-comparison-2026-claude-code-codex-amp-opencode-gemini-cli-pi-command-ba441d499bc3)
- openclawdatabase.com, "A Pi-Based Harness Beat Claude Code on DeepSeek — Composio's 30-Task Test" (9 Aug 2026; may describe an earlier version of the Composio test): [openclawdatabase.com/news/videos/2026-08-09-pi-harness-deepseek-benchmark/](https://openclawdatabase.com/news/videos/2026-08-09-pi-harness-deepseek-benchmark/)
- akitaonrails.com, "First Impressions Using Oh-My-Pi and OpenCode" (25 May 2026; likely anecdotal): [akitaonrails.com/en/2026/05/25/first-impressions-using-oh-my-pi-and-opencode/](https://akitaonrails.com/en/2026/05/25/first-impressions-using-oh-my-pi-and-opencode/)
- Juejin, "oh-my-pi工程级AI编码工具使用体验" (Chinese experience post): [juejin.cn/post/7669204808297250826](https://juejin.cn/post/7669204808297250826)
- Hashline and edit-format pages: [nwyin.com, "Hashline vs Replace: Does the Edit Format Matter?"](https://nwyin.com/blogs/hashline-vs-replace-edit-bench.html) (fetch failed with a client error at the site, so unread; may be an independent edit-format benchmark); [inventivehq](https://inventivehq.com/blog/oh-my-pi-hash-anchored-editing); [vstorm](https://oss.vstorm.co/blog/hashline-file-editing/); [whyops](https://whyops.com/blog/oh-my-pi-hype-hashline)
- Harness-comparison pages that may include Pi: [FutureAGI](https://futureagi.com/blog/coding-agent-harness-benchmark/); [aq.dev](https://aq.dev/guides/benchmarking-the-model-or-the-harness/); [MindStudio](https://www.mindstudio.ai/blog/agent-harnesses-beat-model-upgrades-5-benchmarks)
- Other Pi or OMP comparison pages (probably opinion): [betterclaw.io](https://www.betterclaw.io/blog/oh-my-pi-vs-pi); [docs.bswen.com](https://docs.bswen.com/blog/2026-04-20-oh-my-pi-vs-claude-code/); [growwstacks](https://growwstacks.com/blog/oh-my-pi-vs-claude-code-cli/); [standardcompute](https://standardcompute.com/best-ai-agent/claude-code-vs-oh-my-pi); [glukhov.org](https://glukhov.org/ai-devtools/pi/pi-coding-agent-review/); [DEV](https://dev.to/johanschuijt/pi-is-a-really-nice-agent-2b14); [flaviocopes](https://flaviocopes.com/pi/); [deepakness](https://deepakness.com/raw/pi-is-just-better/)
- Artificial Analysis comparison pages (outside this scope; for the AA researcher): [codex-vs-pi](https://artificialanalysis.ai/agents/coding-agents/comparisons/codex-vs-pi), [claude-code-vs-pi](https://artificialanalysis.ai/agents/coding-agents/comparisons/claude-code-vs-pi), [opencode-vs-pi](https://artificialanalysis.ai/agents/coding-agents/comparisons/opencode-vs-pi), [mini-swe-agent-vs-pi](https://artificialanalysis.ai/agents/coding-agents/comparisons/mini-swe-agent-vs-pi), [pi-vs-zcode](https://artificialanalysis.ai/agents/coding-agents/comparisons/pi-vs-zcode), [pi-vs-qwen-code](https://artificialanalysis.ai/agents/coding-agents/comparisons/pi-vs-qwen-code), [devin-fusion-cli-vs-pi](https://artificialanalysis.ai/agents/coding-agents/comparisons/devin-fusion-cli-vs-pi); hub: [artificialanalysis.ai/agents/coding-agents](https://artificialanalysis.ai/agents/coding-agents)
- GitHub repos with harness-evaluation themes (descriptions only; whether they include Pi or OMP is unknown): [ipangkang/coding-agent-harness](https://github.com/ipangkang/coding-agent-harness) (token-efficiency benchmark; created 22 Dec 2026); [zyf0717/agent-evals](https://github.com/zyf0717/agent-evals) (self-hosted-model benchmarks); [gloutchov/LocalAIBenchmark](https://github.com/gloutchov/LocalAIBenchmark); [bernardolsp/rx-9070-xt-local-ai](https://github.com/bernardolsp/rx-9070-xt-local-ai) ("four-way Openbot feature evaluation").
- Terminal-Bench original paper: [arxiv.org/abs/2601.11868](https://arxiv.org/abs/2601.11868) (Pi coverage not checked).
- Digg thread "Does a Claude model really need Claude Code?" (search snippet only): [digg.com/ai/qs5zynao](https://digg.com/ai/qs5zynao).
- Two SEO-style pages titled "stop using claude code cli use this instead oh my pi" (irc.pcper.com; sales.communityimpact.com) look low quality and were not read.

### Inferences
- Pi and OMP content is dominated by tutorials and opinion. Measured items are a small minority.
- The OMP ecosystem has many add-on repositories, but none of the ones surfaced is a benchmark.

### Gaps
- Reddit and Hacker News are not accessible through the proxy; the r/LocalLLaMA post behind T10 is unread.
- No Chinese benchmark found; Zhihu, Bilibili, V2EX and CSDN benchmark-specific searches were not run. No Japanese (Zenn, Qiita, note.com), Korean, Habr, German or Portuguese benchmark sources found.
- No YouTube or Discord search; no pi-freehand or "shittycodingagent" search.
- Terminal-Bench leaderboard not checked.
- The nwyin.com page could not be fetched.
