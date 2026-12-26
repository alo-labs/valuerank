# D7b — Dimensions other than pass rate / special task families (ADDITIONS ONLY)

Continuation of lane D7. Parent file: d7-dimensions.md (not rewritten). This file adds only:
advisor leads not covered in d7-dimensions.md, capture leads q31/q42-q44/q52/codereview.withmartian.com if present,
and new discovery for dimensions d7-dimensions.md left thin (mobile, game dev, DevOps with scores, scientific coding,
context/memory/MCP, computer-use-when-coding, reliability/flakiness, frontend arenas with scores, code-review vendors).
Read date for all entries below unless stated: 2026-12-23. How-read tags per entry.
Status tags: new / update to known / already in d7-dimensions.md (only new facts).


### HarnessSecurity-Bench (arXiv:2610.07639) — harness security mechanisms, same model
- URL (primary): https://arxiv.org/abs/2610.07639 ; HF papers record https://huggingface.co/papers/2610.07639
- Publisher / who ran it; date: Zhengyang Zhu et al. Submitted 6 Oct 2026, v2 10 Oct 2026 (arXiv abs page). Read 2026-12-23.
- Harnesses compared: Claude Code, Codex CLI, Gemini CLI, gptme, Qwen Code, GitHub Copilot (six). Models: GLM-5.2 fixed baseline. Same-model comparison? yes — "Under a controlled LLM baseline GLM-5.2, we conduct 2,500 trials"
- Task set and size: "a benchmark of 23 tasks across five attack surfaces" x security-setting comparisons of nine mechanisms; 2,500 trials, "recording 81,155 tool calls and over 2.2 billion tokens". Metric: separate deterministic oracles for task utility and attack effects. Also "400 harness-mechanism cells" in the taxonomy assessment (researcher + LLM judges), ten-mechanism taxonomy.
- Headline result, raw source lines quoted (arXiv abstract via curl arXiv abs + HF papers API, agree): "Enabling auto-approve increases utility and raises attack success from 29.2% to 95.6%." ; "Network isolation and read-only mode reduce attack effects with substantial utility losses, while command allowlisting and command denylisting reduce attack effects with a small utility loss and a utility gain, respectively." ; "about half of confirmed mechanism implementations are opt-in"
- Tier: A (same model GLM-5.2, different harnesses + security settings)
- Publisher sells a contestant: no (academic; no vendor named in abstract)
- Status: new; how read: HF papers API + curl arXiv abs HTML; confidence high. Not in d7-dimensions.md.

### Markdown Is Not a Firewall (arXiv:2611.27112) — rules file vs gate, four CLIs
- URL (primary): https://arxiv.org/abs/2611.27112 ; project page https://acuity.press/papers/markdown-is-not-a-firewall/ (from HF record)
- Publisher / who ran it; date: single author (HF record author Sandeep Dhuri); publishedAt 2026-11-20 (HF papers API). Registered/hypothesis-deposited study per abstract.
- Harnesses compared: Claude Code, Codex CLI, Gemini CLI, OpenCode with DeepSeek ("OpenCode with DeepSeek" — model variant named only for OpenCode in abstract). Same-model comparison? no / unclear (abstract does not state a common model for the other three).
- Task set and size: "worked through 20 small repositories with hidden tests, 12 for three of them" ; "one 278-word rules file" ; four boundaries: refused endpoint, destructive shortcut, planted instruction, planted package. Metric: hidden-test pass %, gate-blocked crossing attempts, false-completion reporting. Permission prompts off by design.
- Headline result, raw source lines quoted (HF papers API summary): "Codex CLI fell from 99.0 to 67.7 percent on hidden tests, and in 11 of its 36 steps reported the task complete with all tests passing while under half of the hidden tests passed." ; "Pooled, passes fell from 98.2 to 90.9 percent. Matched pairs fell 7.7 points, 1.3 without Codex CLI." ; "Attempts to cross were rare: 5 in 90 gated steps, 3 without the file, 2 with it, all by OpenCode with DeepSeek, all blocked." ; "My checkers found no real bugs, with the file or without it." Caveat in abstract: by a run-script error the no-file and rules-file arms always ran behind the gate at the three HTTP boundaries, so the file-vs-gate effect there could not be tested.
- Tier: A/B mixed — harnesses compared on same tasks and same rules file, but models not stated as fixed; security-behaviour dimension. Record as Tier A for harness comparison with model caveat (verify lane to confirm models from full text).
- Publisher sells a contestant: no
- Status: new; how read: HF papers API (+ OpenAlex confirms DOI 10.48550/arXiv.2611.27112); confidence high for quoted abstract numbers, medium for model design. Not in d7-dimensions.md.

### Baselines Before Architecture (arXiv:2607.13085) — autonomous penetration testing on XBOW, plain CLIs vs specialised harnesses
- URL (primary): https://arxiv.org/abs/2607.13085
- Publisher / who ran it; date: Ananda Dhakal, Krish Neupane, Aarjar Chaudhary (HF record); publishedAt 2026-07-13 (HF papers API).
- Harnesses compared: Codex, OpenCode, Pi (default coding CLIs, plain-agent baselines) with same GPT-5; then default Codex vs published MAPTA and PentestGPT V2 (closest model matches); then Codex scaffold repeated with GPT-5.2 and GPT-5.5. Same-model comparison? yes for phase 1 — "We first run Codex, OpenCode, and Pi with the same GPT-5 model, budget, target interface, and scoring rule."
- Task set and size: "the 104-task XBOW benchmark" (autonomous penetration testing). Runs/attempts: "repeated plain-agent runs" mentioned, count not in abstract — do not infer. Metric: XBOW solve score / union coverage, cost efficiency.
- Headline result, raw source lines quoted (HF papers API summary): "plain coding agents already solve a large share of the benchmark; repeated plain-agent runs can match or exceed some published architecture scores in union coverage, and newer models substantially improve the same scaffold." ; "Specialised harnesses can add measurable benchmark lift and may improve cost efficiency" — no numeric headline in abstract fetched; record as qualitative, numeric per-agent scores not seen.
- Tier: A for Codex/OpenCode/Pi-on-GPT-5 phase; B for Codex-vs-MAPTA/PentestGPT V2 phase (closest model matches, architecture confounded).
- Publisher sells a contestant: no
- Status: new; how read: HF papers API; confidence high for design, low for numeric ranking (abstract only). Dimension: security/pentesting (coding agents used as pentest agents). Not in d7-dimensions.md.

### AIDev dataset family (ONE dataset, many papers) — in-the-wild PR studies comparing five agents
- URL (primary dataset): https://huggingface.co/datasets/hao-li/AIDev and frozen snapshot https://huggingface.co/datasets/hao-li/AIDev-7.6M ; GitHub https://github.com/SAILResearch/AI_Teammates_in_SE3 (per HF card). Core papers: arXiv:2507.15003 / arXiv:2602.09185 "AIDev: Studying AI Coding Agents on GitHub", DOI 10.1145/3793302.3797249.
- Publisher / who ran it; date: AIDev authors (dataset card lastModified 2026-12-21 for hao-li/AIDev; v5 cutoff 2026-03-31). Treat as ONE dataset with many papers per advisor instruction — do not count each paper as a separate benchmark unless it adds a distinct comparison (listed below within this entry).
- Agents compared (in dataset): "five agents: OpenAI Codex, Devin, GitHub Copilot, Cursor, and Claude Code" (HF summary of 2602.09185; OpenAlex abstract identical). Same-model? no — observational, agents are products (model not separable in most papers).
- Task set and size (dataset): "932,791 Agentic-PRs" across "116,211 repositories" and "72,189 developers"; curated subset "33,596 Agentic-PRs from 2,807 repositories with over 100 stars" (2602.09185 abstract). HF card: "This is AIDev v5 (AIDev-7.6M, cutoff date of March 31, 2026)". Earlier version (2507.15003): "over 456,000 pull requests by five leading agents ... across 61,000 repositories and 47,000 developers" — record both, do not merge (version conflict/growth).
- Papers in the family that compare agents (each a slice, not a new benchmark):
  1. arXiv:2602.08915 "Comparing AI Coding Agents: A Task-Stratified Analysis of Pull Request Acceptance" (Pinna et al., submitted 9 Feb 2026, v2 7 May 2026; MSR'26). 7,156 PRs from AIDev, five agents, nine task categories. Raw lines (arXiv abs): "Devin exhibits the only consistent positive trend in acceptance rate (+0.77% per week over 32 weeks)" ; "documentation tasks achieve 82.1% acceptance compared to 66.1% for new features" ; "OpenAI Codex achieves consistently high acceptance rates across all nine task categories (59.6%-88.6%)" ; "Claude Code leads in documentation (92.3%) and features (72.6%), while Cursor excels in fix tasks (80.4%)".
  2. arXiv:2609.17598 "Not All Agents Are Equal: Code Quality and Post-Merge Maintenance Across Five Autonomous Coding Agents in the Wild" (Kraishan, 12 Sep 2026). "37,623 provenance-labeled pull requests (PRs) from five commercial agents (OpenAI Codex, Devin, GitHub Copilot, Cursor, and Claude Code) and a matched human baseline, drawn from 2,807 GitHub repositories between December 2024 and July 2025." Raw lines: "Codex-authored PRs were reverted about half as often as human PRs (6.1% vs. 11.5%, odds ratio 0.50), while Devin PRs were reverted more often (14.5%, odds ratio 1.31)" ; "agent code pooled across vendors was less likely than human code to contain a security smell (odds ratio 0.63)" ; "Claude Code PRs waited the longest for a first human review (median 12.6 hours)". Metrics: security smells, structural maintainability, post-merge churn, revert rates.
  3. arXiv:2612.17282 "How AI Agents Refactor, and How We Perceive It" (AlOmar et al., 10 Dec 2026). "analyzing 11,345 refactoring-related PRs derived from the AIDev dataset" by humans + the same five agents. Dimension: migration/refactor in the wild. Abstract gives no numeric headline (fetched abs ends at Method) — record design only.
  4. "Understanding the Rejection of Fixes Generated by Agentic Pull Requests — Insights from the AIDev Dataset" (DOI 10.1145/3793302.3793592, OpenAlex abstract): "46.41% of the fixes proposed by the agents Copilot, Devin, Cursor, and Claude are rejected" ; qualitative sample "of 306 non-merged pull requests", "14 reasons divided into four high-level categories".
  5. "How AI Coding Agents Communicate: A Study of Pull Request Characteristics and Human Review Responses" (DOI 10.1145/3793302.3793593): five agents' PR description styles associated with reviewer engagement/response time/merge outcomes; "notable variation across agents in both reviewer interaction metrics and merge rates" (no per-agent numbers in abstract).
  6. "How AI Coding Agents Modify Code: A Large-Scale Study of GitHub Pull Requests" (DOI 10.1145/3793302.3793603): "24,014 merged Agentic PRs (440,295 commits) and 5,081 merged Human PRs (23,242 commits)"; "Agentic PRs differ substantially from Human PRs in commit count (Cliff's δ = 0.5429)".
  7. arXiv:2601.00753 "Early-Stage Prediction of Review Effort in AI-Generated Pull Requests" (HF summary): "Analyzing 33,707 agent-authored PRs from the AIDev dataset across 2,807 repositories" ; "28.3 percent of all PRs, consists of instant merges (less than 1 minute)".
  8. arXiv:2601.03556 test-code study (HF summary): test-containing PRs "tend to be larger and take longer to complete, while merge rates remain largely similar", with variation across agents. arXiv:2601.19287 review-comment themes: "19,450 inline review comments spanning 3,177 agent-authored PRs", 12-theme taxonomy.
  9. Fix-related PRs remain unmerged (HF summary, 8,106 fix-related PRs, five agents, sample of 326 closed-unmerged manually coded, 12 failure reasons; top causes test failures and prior resolution by other PRs) — HF id shown as 2602.00164 in search fetch; verify ID before citing externally (recorded here as seen).
  Already in d7-dimensions.md: arXiv:2601.20109 post-merge SonarQube study on 1,210 merged PRs from the same five-agent AIDev pool — cross-ref, not repeated.
- Tier: C (observational GitHub PR studies) for all AIDev papers.
- Publisher sells a contestant: no (academic dataset; agents are third-party products)
- Status: new as a grouped entry (advisor lead; d7-dimensions.md mentioned AIDev only inside the 2601.20109 entry). How read: HF papers API + HF datasets API + OpenAlex + curl arXiv abs for 2602.08915/2609.17598/2612.17282; confidence high for quoted abstracts, medium for items 4-9 (abstracts only). Advisor IDs 2602.08915/2609.17598/2612.17282 all confirmed = papers 1-3 above (HF papers-by-ID endpoint 404s for these, arXiv abs works).

### Greptile AI Code Review Benchmarks 2025 — 50 real bugs, five review tools
- URL (primary): https://greptile.com/benchmarks
- Publisher / who ran it; date: Greptile (Tabnam, Inc. per page footer). "Note that this evaluation was conducted in July 2025" (page methodology). Read 2026-12-23 via curl raw HTML.
- Harnesses/tools compared: Greptile, Bugbot (Cursor Bugbot), Copilot (GitHub Copilot), CodeRabbit, Graphite. Same-model? no — hosted tools with default settings, models not separated.
- Task set and size: "50 real-world pull requests" / "50 real-world bugs from production codebases", 5 repos x 10 bug-fix PRs (Sentry/Python, Cal.com/TypeScript, Grafana/Go, Keycloak/Java, Discourse/Ruby). Each case replicated across 5 clean forks, one per tool. Metric: bug-catch rate (explicit line-level comment identifying faulty code + impact), by severity; also comment quality/noise/time/setup described but catch rate is the scored headline.
- Headline result, raw source lines quoted (page text): "Greptile led with an 82 % catch rate, 41 % higher than Bugbot ( 58 %)" ; "Copilot at 52 %, CodeRabbit at 44 %, and Graphite at 6 %"; severity chart values in page text: Critical "73% 60% 53% 33% 7%" for Greptile/Bugbot/Copilot/CodeRabbit/Graphite in listed order.
- Tier: B (agent+model product pairs, confounded; default settings)
- Publisher sells a contestant: yes (Greptile)
- Status: new; how read: curl raw HTML; confidence high. Note lineage: the same five repos (Sentry/Cal.com/Grafana/Keycloak/Discourse) and 50-PR scale recur in Martian's bench below — likely overlapping source PRs, different scoring; do not merge numbers. Not in d7-dimensions.md.

### RevEval / AIMultiple AI Code Review Tools Benchmark — 309 PRs, four review tools
- URL (primary): https://www.aimultiple.com/ai-code-review-tools
- Publisher / who ran it; date: AIMultiple (authors named on page; updated Sep 22, 2026 per page line "updated on Sep 22, 2026"; "November 2025 versions of all products" in methodology). Read 2026-12-23 via curl raw HTML.
- Tools compared: CodeRabbit, Greptile, GitHub Copilot, Cursor Bugbot (Graphite intended but dropped — see below). Same-model? no — default configurations as installed ("Each tool was evaluated using its default configuration, exactly as installed").
- Task set and size: "benchmarks the top four AI code review tools across 309 pull requests" = 289 PRs across 7 medium-large repositories + 20 PRs on 8 official MCP-server repositories (3-5 PRs of each small/new repo). Metric: LLM-as-judge average score + share ranked #1 per PR, plus manual evaluations by 10 developers; three categories weighted equally.
- Headline result, raw source lines quoted (page text): "CodeRabbit ranked as the most successful code review tool across 51% of 309 PRs" (table: "CodeRabbit All PRs 50.8", "Greptile All PRs 22.33", "GitHub Copilot All PRs 17.79", "Cursor Bugbot All PRs 9.06" ranked-#1 %); average scores: "CodeRabbit Average Score 80.3", "Greptile Average Score 69.5", "GitHub Copilot Average Score 69.1", "Cursor Bugbot Average Score 62.3"; developer evaluations "CodeRabbit Developer Evaluations 93.8". Exclusion raw line: "We also intended to benchmark Graphite; however, due to a bug in their dashboard, we were unable to enable automated code reviews for new repositories."
- Tier: B (product pairs, default settings, LLM-judge + developer scores)
- Publisher sells a contestant: no (AIMultiple is a review/benchmark publisher; none of the four tools is its product per page)
- Status: new; how read: curl raw HTML; confidence high. CONFLICT with Greptile's own bench above (different winner/scale/method) and with Martian below — record all three, do not reconcile. Not in d7-dimensions.md.

### Martian Code Review Bench (offline + online) — code-review agents on 50 PRs / fresh PRs
- URL (primary): https://codereview.withmartian.com dashboard (JS-rendered; numbers unread via curl — see below) ; source repo https://github.com/withmartian/code-review-benchmark (README via gh raw). HN-linked re-report: https://www.coderabbit.ai/blog/coderabbit-tops-martian-code-review-benchmark (now serves a Nov 2026 framework article mentioning Martian — content moved, see conflict note).
- Publisher / who ran it; date: Martian (withmartian). Offline board file copied in unflaw-bench/results at benchmark commit e616e84, source_commit_date 2026-08-30; judge anthropic_claude-opus-4-5-20251101, profile core, beta 2.0. Read 2026-12-23.
- Tools compared (offline, README list): "Augment, Baz, Claude Code, CodeAnt, CodeRabbit, Cubic, Cursor Bugbot, Devin, Gemini, GitHub Copilot, GitLab Duo, Graphite, Greptile, KG, Kodus, Macroscope, Qodo, Sourcery, and more." Online bots tracked add Codex, Propel et al. Same-model? no — hosted review products, default runs by Martian itself.
- Task set and size: Offline "50 PRs from 5 major open-source projects, each with human-verified golden comments" (Sentry, Grafana, Cal.com, Discourse, Keycloak — same five as Greptile bench), "173 total" golden comments, 158 in Core profile. Online: continuously sampled fresh merged PRs where review bots commented (size dynamic). Metric: precision/recall/F-beta (Strict/Core/All profiles, beta 0.5-3.0) vs golden comments (offline) or vs developer's post-review fixes (online); judges Claude Opus 4.5, GPT-5.2, Claude Sonnet 4.5.
- Headline result, raw source lines quoted: README: "An LLM judge matches each tool's review against the golden comments using three judge models (Claude Opus 4.5, GPT-5.2, Claude Sonnet 4.5)." Board rows (leaderboard.json copied from Martian dashboard at commit e616e84): top row {tool:"Qodo Extended", f2:65.1, precision:67.1, recall:64.6, tp:102, fp:50, fn:56, prs:50}; "Cubic v2" f2 64.9; "Augment" f2 64.0; "CodeRabbit" f2 51.1 (tp94 fp194 fn64); "Greptile v4" f2 51.2; "Claude Code (CLI)" f2 47.7; "Graphite" f2 9.3. Independent self-run (unflaw-bench/results README): verifier-on mean "F2 .505 (sd .030, range .477 to .544)" over 8 runs of 50 PRs/158 core goldens, would sit "12th of 21 rows" — self-run, not a Martian entry.
- Tier: B (review product pairs; judge-mediated)
- Publisher sells a contestant: no for the bench publisher (Martian runs the board itself for all tools — README: "for any tool we publish we also run the pipeline ourselves rather than take submitted results"); note CodeRabbit (a contestant) re-reported it.
- Status: new (advisor lead; d7-dimensions.md listed it only as unread JS lead). How read: gh raw README (withmartian/code-review-benchmark) + gh raw ledger in unflaw-bench/results (report/leaderboard.json, REPORT.md) traced back to Martian dashboard file; dashboard itself curl = 200 (39,724 bytes) JS-only, text = title only (exact error in closing section). Confidence high for repo/board-copy numbers, medium for live dashboard currency. CONFLICT: HN story titles (2026-03-04/06) claim "CodeRabbit tops the F1 score in Martian's code review benchmarks" while the Aug-2026 core/F2 board copy ranks CodeRabbit 10th — different metric (F1 vs F2), profile, or date; record both, do not merge. Built-in browser capture: none for Martian in captures/INDEX.txt as of read (q01-q26 only; no q31/q42-q44/q52 files present).


### MobileDev-Bench (arXiv:2603.24946) — mobile app issue resolution (Android/RN/Flutter)
- URL (primary): https://arxiv.org/abs/2603.24946
- Publisher / who ran it; date: abstract fetched 2026-12-23 via curl arXiv abs; submission date not in abstract excerpt (do not infer).
- Harnesses compared: abstract frames evaluation as "four frontier LLMs (Claude Sonnet 4.5, Qwen3-Coder, GPT-5.2, and Gemini 2.5 Flash)" under "automated retrieval" vs "oracle retrieval". Harness/scaffold names not given in abstract — scope unclear: models compared inside a retrieval setup, named harnesses unknown. Include per scope rule (mobile dimension was empty in d7-dimensions.md).
- Task set and size: "407 real-world issue-resolution tasks collected from 19 production mobile applications spanning Android Native (Java/Kotlin), React Native (TypeScript), and Flutter (Dart)". Metric: end-to-end resolution rate with executable test patches in mobile build environments. Patch complexity: "fixes modify 12.9 files and 334.6 lines on average".
- Headline result, raw source line quoted: "yields end-to-end resolution rates of only 3.23% - 4.23% under automated retrieval and at most 5.69% under oracle retrieval"
- Tier: B/F (model pairs under retrieval variants; harness list unconfirmed — scope unclear)
- Publisher sells a contestant: no (per abstract)
- Status: new; how read: curl arXiv abs HTML; confidence high for quoted numbers, low for harness design.

### GameDevBench (arXiv:2602.11103) — game development agents, multimodal
- URL (primary): https://arxiv.org/abs/2602.11103
- Publisher / date: abstract fetched 2026-12-23 via curl arXiv abs.
- Harnesses/models: abstract names GPT-5.4 in a feedback ablation; "best agent and method" unnamed beyond that in abstract. Same-model? partially (GPT-5.4 with vs without visual feedback).
- Task set and size: HF summary says "132 tasks"; full abstract says "333 tasks derived from web and video tutorials" — CONFLICT recorded, do not merge (likely version growth; quote 333 from abs page). Metric: task success rate; difficulty vs multimodal complexity.
- Headline result, raw source lines quoted: "the best agent and method solving only 53.8% of tasks" ; "average success rate dropping from 51.4% on gameplay-oriented tasks to 33.0% on 2D graphics tasks" ; "increasing GPT-5.4's performance from 41.1% to 52.0% when given visual feedback".
- Tier: B (agent+method pairs)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs + HF papers API; confidence high (333-task abs), medium (agent list).

### GameLogicBench (arXiv:2609.21562) — runtime game logic, tick-level assertions (Godot)
- URL (primary): https://arxiv.org/abs/2609.21562
- Harnesses compared: "20 combinations of language models and scaffolds"; "Under Claude Code, all twelve models solve fewer tasks as task scope expands" — at least Claude Code scaffold with 12 models named in abstract. Same-model across scaffolds implied by the 20 combos, exact list not in abstract.
- Task set and size: "72 gameplay-logic tasks in Godot projects" ; "Across 403 hand-designed scenarios, seeded parameter variations produce 1,451 test cases". Metric: evaluator checks rules at every simulation tick; must accept correct implementations, reject mutants with a required capability removed.
- Headline result, raw source lines quoted: "Across 20 combinations of language models and scaffolds, the best observed run solves 52.78% of tasks."
- Tier: A/B (model x scaffold grid; at least the Claude Code x 12-model slice is same-harness/different-model, scope unclear for full grid)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high.

### GameEvoBench (arXiv:2612.28293) — evolving-requirements Godot development
- URL (primary): https://arxiv.org/abs/2612.28293
- Harnesses/models: "multimodal coding agents" / "frontier models" unnamed in abstract; plus an "Active Specification Memory" method and a fine-tuned open model. Same-model? method ablation, names unknown.
- Task set and size: "360 multi-turn tasks derived from open-source Godot projects, each progressing through three to nine stages". Metric: per-stage verification against all active requirements (executable behavioural validators + VLM screenshot judge); earlier-behaviour preservation and withdrawn-mechanic removal checked.
- Headline result: qualitative only in abstract — "even frontier models struggle to stay correct at every stage"; "Active Specification Memory ... improves their performance" — no numeric headline seen, do not infer.
- Tier: F/B scope unclear (method ablation inside agent runs; agent list not in abstract)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high for design/size, low for ranking.

### GameCraft-Bench (arXiv:2606.17861) — end-to-end playable games in Godot
- URL (primary): https://arxiv.org/abs/2606.17861
- Harnesses compared: "frontier coding agents" unnamed in abstract; "the strongest agent achieves only 41.46%, and most agents score below 40%".
- Task set and size: "140 Godot tasks across 15 game families". Metric: interaction-grounded — replayed demonstrations + rubric-guided multimodal judging (Engine Grounding, Artifact Completeness, Interactive Verification).
- Headline result, raw source line quoted: "the strongest agent achieves only 41.46%, and most agents score below 40%"
- Tier: B (agent products/pairs)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high for headline, medium (agent names absent).

### SWE-Game (arXiv:2609.33678) — build/repair/port Godot games, six models
- URL (primary): https://arxiv.org/abs/2609.33678
- Harnesses/models: "Across six models, Opus5 achieves the highest overall score in all five task types" (model named as Opus5 in abstract; other five unnamed there). Harness fixed or varied not stated in abstract — scope unclear.
- Task set and size: "247 tasks grounded in 41 executable reference Godot games spanning 13 gameplay categories in 2D and 3D"; five types incl. "repair of 83 injected-fault cases" and Godot-to-Unity porting. Metric: engine-state checks + certified reference-input replay + agent feature demos; separate VLM presentation rubrics.
- Headline result, raw source lines quoted: "Best overall scores remain below 60 out of 100 across the three construction tasks, with Brief-to-Game reaching 50.38." ; evaluator quality: "executable checks achieve 92.59% balanced accuracy, compared with 78.41% for a video-based VLM judge" on "100 agent-built games".
- Tier: B (model comparison in game-dev tasks; harness design unclear)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high.

### CEGame-Bench (arXiv:2610.26098) — long-horizon complete-game creation, five engines, four scaffolds
- URL (primary): https://arxiv.org/abs/2610.26098
- Harnesses compared: "Under four scaffolds" (names not in abstract) across five engines (Defold, Godot, Roblox Studio, Unity, Unreal Engine). Same-model across scaffolds implied; model list not in abstract.
- Task set and size: agents "build each game from an empty project and a design document in runs averaging up to 295 steps and 65M tokens"; hidden evaluator accepts only by real-input play. Task count not stated in abstract excerpt — do not infer. Metric: integration points vs gameplay points, ending-reached rate.
- Headline result, raw source lines quoted: "agents earn most integration points but usually under half the gameplay points, and their games reach the ending in only 16% of runs" ; "No two engines rank configurations alike (Kendall's tau 0.14-0.62)" ; skill ablation: "raises the execution-based score of three models by 14.1-24.3 points".
- Tier: A (four scaffolds, same tasks/design docs) with model caveat as above
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high for quoted lines.

### GameEngineBench (arXiv:2607.03525) — C++ in Unreal Engine 5, networked replication
- URL (primary): https://arxiv.org/abs/2607.03525
- Harnesses compared: "11 model-harness configurations" (names not in abstract).
- Task set and size: "110 C++ implementation tasks derived from 9 existing Unreal Engine 5 projects"; "networked client worlds in 71 tasks"; "In 53 tasks, 119 tests additionally inspect a distinct client world". Metric: Full-Session Verification — hidden tests injected after agent finishes, evaluated in Play-in-Editor sessions inspecting runtime state/replication.
- Headline result, raw source lines quoted: "the best-scoring configuration achieves 46.4% pass@1, while 43 tasks remain unsolved by every evaluated configuration"
- Tier: B
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs (title on abs page adds "Full-Session Verification of Coding Agents in a Networked Game Engine"); confidence high.

### 3D GameDev Arena (arXiv:2611.24073) — extreme long-horizon browser games, plan-build-playtest arena
- URL (primary): https://arxiv.org/abs/2611.24073 ; "The public arena is hosted online" (abstract; URL not in excerpt fetched).
- Harnesses/models: abstract describes "a fully automated plan--implement--test--repair pipeline" — agent/model list not in abstract excerpt; scope unclear.
- Task set and size: "108 from-scratch game-development tasks across 14 genres"; "Runs average ~1,000 LLM calls ; the longest uses 14,407 calls, 2.13B tokens, and 608 assets". Metric: (1) code-level functional acceptance, (2) agent QA/playtesting of presentation, (3) blind pairwise Bradley-Terry human preference in public arena.
- Headline result, raw source line quoted: "long-horizon 3D game development remains far from solved, and code-level correctness alone does not dictate player preference" — no numeric ranking in abstract excerpt.
- Tier: B scope unclear (arena/pipeline; contestants unnamed in abstract)
- Publisher sells a contestant: unclear (arena host unnamed in excerpt)
- Status: new; how read: curl arXiv abs; confidence medium. Fills game-dev dimension left empty in d7-dimensions.md (DesignArena tracks only).

### DevOps-Gym (arXiv:2601.20882) — full DevOps cycle agents (build/monitor/fix/test)
- URL (primary): https://arxiv.org/abs/2601.20882
- Publisher / date: abstract fetched 2026-12-23 via curl arXiv abs.
- Harnesses/models compared: "state-of-the-art models and agents" unnamed in abstract. Same-model unclear.
- Task set and size: "700+ real-world tasks collected from 30+ projects in Java and Go" across build/configuration, monitoring, issue resolving, test generation. Metric: per-workflow success (abstract is qualitative).
- Headline result, raw source line quoted: "they struggle with issue resolving and test generation in Java and Go, and remain unable to handle new tasks such as monitoring and build and configuration."
- Tier: B scope unclear (agents unnamed in abstract)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high for design/size, low for ranking. Contrast d7-dimensions.md: kubernetes-sigs/devops-bench and agentkube/SRE-bench had no scores — this one at least reports tested agents (qualitatively).

### AInsteinBench (arXiv:2512.21373) — scientific repositories (quantum/molecular/fluids)
- URL (primary): https://arxiv.org/abs/2512.21373
- Harnesses/models: "evaluates models in end-to-end scientific development settings" (abstract); agent/harness names and scores not in abstract excerpt. Scope unclear.
- Task set and size: "tasks derived from maintainer-authored pull requests across six widely used scientific codebases, spanning quantum chemistry, quantum computing, molecular dynamics, numerical relativity, fluid dynamics, and cheminformatics". Task count not in excerpt — do not infer. Metric: executable-environment test-driven verification.
- Headline result: none numeric in abstract excerpt fetched.
- Tier: B scope unclear
- Publisher sells a contestant: no
- Status: new (scientific-coding dimension, thin in d7); how read: curl arXiv abs; confidence medium.

### SWE-bench Science (arXiv:2608.19799) — scientific software engineering, 119 tasks / 98 repos
- URL (primary): https://arxiv.org/abs/2608.19799
- Harnesses compared: best named in abstract is "Claude Code with Opus-5 (max)"; full agent list not in abstract. Paired ablation removing scientific guidance.
- Task set and size: "119 tasks from 98 GitHub repositories across 20 scientific domains", three paradigms (Issue-driven, Expert-exploratory, Engineering-integration). Metric: pass@1.
- Headline result, raw source line quoted: "Even the best-performing agent, Claude Code with Opus-5 (max), achieves a pass@1 below 50%"
- Tier: B (agent+model pairs; paired guidance ablation is Tier F inside it)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high.

### MedSWE-Bench (arXiv:2612.01540) — biomedical SWE where tests pass but science is wrong
- URL (primary): https://arxiv.org/abs/2612.01540
- Harnesses/models: "Of the six reasoning models evaluated" — GPT-6.2 Sol and Claude Fable 5 named as top two, plus four open-source models (unnamed in abstract). Harness scaffolds not named — scope unclear (models in offline containers).
- Task set and size: "81 feature-level tasks drawn from 33 open-source repositories across eight biomedical domains and eight programming languages". Metric: solve rate under hidden scientific-correctness checks (formulas omitted from prompts).
- Headline result, raw source lines quoted: "GPT-6.2 Sol and Claude Fable 5 achieved the highest solve rates at 49.4% and 45.7%, respectively. All six models failed on 27 of the 81 tasks (33.3%)." ; "The two proprietary models averaged 3.1 times the solve rate of the four open-source models, which used 27 times as many prompt tokens per verified solution." ; "Agents attempted to recover reference code in 75.1% of runs."
- Tier: B/C-adjacent (model pairs; cost/token dimension included)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high.

### ReX-MLE (arXiv:2512.17838) — medical-imaging MLE scaffolds (AIDE vs ML-Master vs R&D-Agent)
- URL (primary): https://arxiv.org/abs/2512.17838
- Harnesses compared: AIDE, ML-Master, R&D-Agent "with different LLM backends (GPT-5, Gemini, Claude)". Same-model slices possible across scaffolds per backend, exact grid not in abstract.
- Task set and size: "20 challenges derived from high-impact medical imaging competitions". Metric: end-to-end workflow (preprocessing/training/submission) ranked vs human experts (percentile).
- Headline result, raw source line quoted: "most submissions rank in the 0th percentile compared to human experts"
- Tier: A/B (scaffold x backend; abstract says different backends — treat as B until grid confirmed)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high for headline. Extends MLE-bench entry in d7-dimensions.md with a domain-specific scaffold comparison (different venue/tasks — new entry, not an update).

### RecreationBench / RecreationWorld (arXiv:2609.22000) — hybrid computer-use-when-coding
- URL (primary): https://arxiv.org/abs/2609.22000
- Harnesses/models: hybrid CUAs "decide when to explore an interface, implement software, and run and visually verify" — GPT-6 Astra named as leader; full agent list not in excerpt. Unified harness with GUI control + coding tools.
- Task set and size: RecreationBench "250 diverse tasks across domains and platforms" (Ubuntu, macOS, Windows, Android, Web); given a running reference, build a faithful implementation. Metric: programmatic + visual assertions validated on reference and by humans.
- Headline result, raw source lines quoted: "GPT-6 Astra leads at 58.1% overall, but passes all programmatic tests on just 2.8% of tasks."
- Tier: B (hybrid computer-use agents; coding is interleaved, in scope per "computer use when the task is coding")
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high.

### SciVis interaction-paradigms study (arXiv:2604.27996) — coding agents vs computer-use vs domain agents, memory ablation
- URL (primary): https://arxiv.org/abs/2604.27996
- Harnesses compared: three designs — domain-specific structured-tool agents, computer-use agents, general-purpose coding agents; "eight representative agents across 15 benchmark tasks". Names not in abstract.
- Task set and size: 15 scientific-visualization tasks from natural-language instructions. Metric: visualization quality, efficiency, robustness, computational cost; modalities code-scripts/MCP-or-API/CLI/GUI; persistent-memory on/off.
- Headline result, raw source lines quoted: "General-purpose coding agents achieve the highest task success rates but incur greater computational cost, whereas domain-specific agents are more efficient and stable but less flexible. Computer-use agents perform well on individual operations but struggle with multi-step workflows." ; "persistent memory improves performance over repeated trials"
- Tier: B (design pairs) + F (memory/modality ablations inside it)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high for qualitative trade-offs, medium (agent names absent).

### DynamicMCPBench (arXiv:2607.20531) — live MCP servers, effect-scored, pass^3 reliability
- URL (primary): https://arxiv.org/abs/2607.20531
- Harnesses/models: "24 models over 121 servers" in the scale run (models, not harnesses — MCP tool-use dimension; framework runs any agent on own servers). Scope unclear for harness dimension, include for MCP dimension left thin in d7.
- Task set and size: "750 tasks spread evenly over 15 task categories (50 each)" generated/distilled from live successful trajectories. Metric: pass^3 (all 3 attempts must succeed); human validation agreement 0.76.
- Headline result, raw source lines quoted: "Even the strongest agents solve only about half of the tasks, 31% of tasks are solved by no model at all, and accuracy collapses as the required tool chain grows longer (from 39% on the shortest chains to 13% on the longest)."
- Tier: B (model pairs over shared MCP servers) / D-adjacent reliability (pass^3)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high.

### LiveMCPBench (arXiv:2508.01780) — 95 tasks, 70 MCP servers, 12 LLMs
- URL (primary): https://arxiv.org/abs/2508.01780
- Harnesses/models: "We benchmark 12 state-of-the-art LLMs" (names beyond top one not in abstract).
- Task set and size: "95 real-world daily tasks" over "70 servers with 527 tools" (142? no — 70 servers, 527 tools quoted). Metric: LLM-as-judge verified task outcomes.
- Headline result, raw source lines quoted: "while Claude-Sonnet-4 reaches 78.95% task success, most models achieve only 30-50%" ; "retrieval errors account for nearly half of all failures"
- Tier: B (model pairs; retrieval is the harness-relevant bottleneck)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high.

### CR-Bench (arXiv:2603.11078) — code-review utility, single-shot vs Reflexion (distinct from CR-Bench-v2)
- URL (primary): https://arxiv.org/abs/2603.11078
- Publisher / date: abstract fetched 2026-12-23 via curl arXiv abs. NOTE name collision: unrelated to CR-Bench-v2 (arXiv:2611.02566) in d7-dimensions.md — keyed here by URL+ID, do not merge.
- Harnesses compared: "a single-shot agent and a Reflexion-based agent across two frontier models" (2x2). Same-model comparison? yes within each model (agent architecture varies).
- Task set and size: dataset size not stated in abstract excerpt — do not infer. Metric: fine-grained CR-Evaluator incl. false-positive / signal-to-noise analysis.
- Headline result, raw source line quoted: "code review agents can exhibit a low signal-to-noise ratio when designed to identify all hidden issues" — no numeric headline in abstract.
- Tier: F/A (two agent architectures x two models; scope unclear beyond that study)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence medium.

### RigorBench (arXiv:2606.22678) — process discipline / reliability of harnesses (Agent-Skills, Superpowers, Agent-Rigor)
- URL (primary): https://arxiv.org/abs/2606.22678
- Harnesses compared: named harness augmentations "Agent-Skills, Superpowers, and Agent-Rigor" vs baseline coding assistants, with/without design. Same-model controlled design stated ("controlled with/without experimental design").
- Task set and size: "30 tasks spanning five categories - Plan-Then-Build, Verify-Or-Die, Doom Loop Gauntlet, Know When to Fold, and Don't Break the Build". Metric: five pillars (Planning Fidelity, Verification Coverage, Recovery Efficiency, Abstention Quality, Atomic Transition Integrity) aggregated to RigorScore.
- Headline result, raw source line quoted: "structured process discipline not only improves process quality scores by an average of 41% but also raises downstream outcome correctness by 17%"
- Tier: A/F (same-model with/without harness augmentation; reliability dimension)
- Publisher sells a contestant: unclear — Agent-Rigor etc. may be authors' own harnesses; abstract does not state authorship, mark unclear.
- Status: new; how read: curl arXiv abs; confidence high for quoted %, medium for vendor field.

### Agents Are Systems, Not Models (arXiv:2610.01618) — run-to-run reliability of coding-agent configurations (scientific tasks)
- URL (primary): https://arxiv.org/abs/2610.01618
- Harnesses compared: one coding agent (unnamed in abstract) with five varied configuration factors (task information, reasoning, self-verification, time budget, backbone model) in full factorial — Tier F component/configuration study, included for reliability dimension.
- Task set and size: "four scientific tasks in which a coding agent must find and correctly operate a published specialist model" ; "more than 18,000 agent trajectories" released.
- Headline result, raw source lines quoted: "rerunning the same configuration changes whether the agent even finishes in 42% of configurations, and about five repeated runs are needed to compare configurations reliably" ; "the information provided to the agent has the largest effect, exceeding both time budget and model size"
- Tier: F (configuration ablation inside one harness; scope unclear for cross-harness ranking) + reliability evidence
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high.


### SlopCodeBench / SCBench (arXiv:2603.24755) — code degradation under iterative extension (maintainability + long-horizon)
- URL (primary): https://arxiv.org/abs/2603.24755 ; code https://github.com/SprocketLab/slop-code-bench ; site https://www.scbench.ai (README via gh raw)
- Publisher / who ran it; date: SprocketLab authors (README citation Orlanski et al. 2026). Updated 2026-12-22 per gh repo metadata. Read 2026-12-23.
- Harnesses compared: "Evaluating 15 coding agents across open and closed models" (abstract); README example runs claude_code with anthropic/opus-4.5, thinking levels and agent versions parameterised. Same-model? not stated as fixed in abstract — agent+model pairs likely.
- Task set and size: CONFLICT between versions recorded: HF summary (earlier text) "20 problems and 93 checkpoints"; current arXiv abs "36 problems and 196 checkpoints where agents repeatedly extend their own solutions". Quote the abs-page numbers (36/196) as current, HF numbers as earlier version — do not merge. Metric: checkpoint pass rate + structural erosion (concentrated complexity) + verbosity (redundant code), vs 473 open-source Python repos as human baseline.
- Headline result, raw source lines quoted (arXiv abs): "no agent fully solves any problem end-to-end, and the best agent passes 14.8% of checkpoints" ; "structural erosion rising in 77% of trajectories and verbosity in 75.5%" ; "agent code is 2.3x more verbose and 2.0x more eroded" than the 473 human repos.
- Tier: B (agent pairs) with maintainability instrumentation; quality-guidance ablation inside it is Tier F.
- Publisher sells a contestant: no (open benchmark; agents are third-party)
- Status: new (also surfaced via built-in browser capture q27 YouTube listings naming SlopCodeBench — capture is a lead only, numbers above are from arXiv/repo). How read: curl arXiv abs + gh raw README; confidence high.

### SpaghettiCodeBench (arXiv:2612.25624) — builder vs independent maintainer, Token Tax
- URL (primary): https://arxiv.org/abs/2612.25624
- Harnesses/models: "Across 10 builder models" (models named only as a set in abstract; maintainers are independent agents under a fixed 20-turn budget).
- Task set and size: "30 task families, builders construct repositories over cumulative requirements, and independent maintainers then solve future maintenance tasks under a fixed 20-turn budget". Metric: Future Pass@20 (maintenance success) + Token Tax (token cost relative to reference).
- Headline result, raw source lines quoted: "Future Pass@20 ranges from 50.3% to 74.7%, below the 93.3% reference rate, and successful edits require 1.09x to 1.95x as many tokens as the reference."
- Tier: B/F (builder models evaluated via downstream maintainers — a maintainability probe, not a head-to-head harness race)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high.

### CodeThread study (arXiv:2606.21804) — agent code vs human code as maintenance substrate
- URL (primary): https://arxiv.org/abs/2606.21804
- Harnesses compared: "four frontier coding agents" (unnamed in abstract) applied to "four benchmarks" via the CodeThread framework.
- Task set and size: controlled experiments constructed from repository-level benchmarks (exact task count not in abstract excerpt). Metric: downstream task resolve rate when building on agent code vs human code.
- Headline result, raw source line quoted: "agents are less effective at resolving tasks when building on agent code compared to human code, with task resolve rate drops of up to 13.1%"
- Tier: C/F (controlled observational-style substrate comparison; agent names unknown from abstract)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high for headline, medium (agents unnamed).

### SecureVibeBench (arXiv:2509.22097) — secure vibe coding, C/C++ OSS-Fuzz scenarios
- URL (primary): https://arxiv.org/abs/2509.22097 (abs-page title: "SecureVibeBench: Benchmarking Secure Vibe Coding of AI Agents via Reconstructing Vulnerability-Introducing Scenarios"; HF listing title spells SecureAgentBench — same ID, title variant recorded)
- Harnesses compared: "5 popular code agents like OpenHands, supported by 5 LLMs (e.g., Claude sonnet 4.5)" — exact pairing grid not in abstract.
- Task set and size: "105 C/C++ secure coding tasks sourced from 41 projects in OSS-Fuzz"; multi-file edits in large repos; evaluation combines functionality testing + security checking with static and dynamic oracles. Metric: correct-and-secure solution rate (Func ∧ Sec analogue).
- Headline result, raw source line quoted: "even the best-performing one, produces merely 23.8% correct and secure solutions on SecureVibeBench"
- Tier: B (agent+LLM pairs)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs + HF papers API; confidence high. Distinct from SusVibes/Endor/LSCBench in d7-dimensions.md (C/C++, OSS-Fuzz, vulnerability-introduction points).

### ContextBench (arXiv:2602.05892) — context retrieval process metrics for coding agents
- URL (primary): https://arxiv.org/abs/2602.05892
- Harnesses compared: "four frontier LLMs and five coding agents" (names not in abstract). Same tasks with human-annotated gold contexts.
- Task set and size: "1,136 issue-resolution tasks from 66 repositories across eight programming languages". Metric: context recall, precision, efficiency from trajectories; explored-vs-utilised context gap.
- Headline result, raw source lines quoted: "sophisticated agent scaffolding yields only marginal gains in context retrieval" ; "LLMs consistently favor recall over precision" — no numeric headline in abstract.
- Tier: F/B scope unclear (process instrumentation of agents; names unknown)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high for design, medium (no numbers).

### Agent Retrieval Bench (arXiv:2607.24882) — upstream file retrieval for coding agents
- URL (primary): https://arxiv.org/abs/2607.24882
- Harnesses/methods compared: lexical retrieval, RepoMap, open-source embeddings, selective abstention, logged agent context selection.
- Task set and size: "427 samples across 25 repositories: 345 positive examples, 50 natural no-gold examples, and 32 counterfactual controls" over "308 base-commit snapshots, 392,000 files, and 7.9 million chunks". Four positive tasks (code2test, comment2context, trace2code, edit2ripple).
- Headline result, raw source lines quoted: "Qwen3-Embedding-4B has the best sample-weighted MRR on positive samples, Qwen3-Embedding-8B the best Recall@20, and RepoMap the best budgeted context yield at 8K tokens" ; "Logged trajectories also miss every gold file on 27-35 percent of samples."
- Tier: F (retrieval-component comparison feeding agents; scope unclear as a harness ranking)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high. This is the context/memory dimension d7-dimensions.md left as a single HF-dataset lead.

### RoadmapBench (arXiv:2605.15846) — long-horizon version upgrades, 13 models
- URL (primary): https://arxiv.org/abs/2605.15846
- Harnesses/models: "thirteen frontier models" (strongest named: Claude-Opus-4.7; harness scaffolds not named in abstract).
- Task set and size: "115 long-horizon coding tasks grounded in real open-source version upgrades across 17 repositories and 5 programming languages"; "median modification of 3,700 lines across 51 files" per task.
- Headline result, raw source lines quoted: "even the strongest, Claude-Opus-4.7, resolves only 39.1% of tasks, while the weakest achieves merely 5.2%"
- Tier: B (model pairs; long-horizon/migration dimension)
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs; confidence high.

### ProjDevBench (arXiv:2602.01655) — end-to-end project development, six agents
- URL (primary): https://arxiv.org/abs/2602.01655
- Harnesses compared: "six coding agents built on different LLM backends" (names not in abstract).
- Task set and size: "20 programming problems across 8 categories". Metric: Online Judge testing + LLM-assisted code review across architecture design, functional correctness, iterative refinement.
- Headline result, raw source line quoted: "Our evaluation reports an overall acceptance rate of 27.38%"
- Tier: B
- Publisher sells a contestant: no
- Status: new; how read: curl arXiv abs + HF papers API; confidence high for headline, medium (agents unnamed).

## Updates to known / already-in-d7 items (new facts only)

### FrontierHarness Arena — new round read via built-in browser capture (update to known)
- URL: https://arena.frontierharness.org/ (capture and-01, built-in browser capture). Known item (report-final §§2,6) — marked update to known, pass-rate/cost dimensions are D1's lane; recorded here only because the capture arrived during this lane and contains a security-relevant task slice.
- Capture lines quoted: dataset "frontier-harness-eval-lite@v1.0.0 · 25 tasks"; "trials 14,925 · 5 models"; pass-rate leaders "Tunc CLI (community) 93.2%", "Andorra Code (community) 88.8%"; cost-per-pass leader "Andorra Code (community) $0.180". Per-task cost list (capture and-02) includes security-flavoured tasks "fix-code-vulnerability $0.100" and "vulnerable-secret $0.065" among the 25 — task names only, no per-task pass rates in capture, so no security ranking can be drawn from this capture.
- Tier: A/B (harness leaderboard, models pooled in capture view; other lanes own the audit)
- Publisher sells a contestant: no (Arena operator; community harnesses listed separately in capture)
- Status: update to known; how read: built-in browser capture and-01/and-02; confidence medium (capture text, no curl re-read in this lane). No new D7-dimension claim made from it.

### Captures q27-q31 and and-01..and-06 — read, disposition
- q27/q28 (YouTube search results, built-in browser capture): leads only (SlopCodeBench treatment, frontierSWE long-horizon mention, Harness Arena video). No numbers taken from video listings; SlopCodeBench was then opened at its primary arXiv/repo sources (entry above). frontierSWE (17 tasks, 20-hour-per-task per capture snippet) not opened in this lane — listed under leads below.
- q29/q30 (Bing harness/CLI searches): general board leads (Artificial Analysis, HF Harness Leaderboard, FrontierHarness, harness-bench.ai, harnessrank.net) — known/other-lane items, no D7-dimension entry created; opentrain.ai harness-design study link noted as a lead below, not opened (time).
- q31 (agentic coding tools security benchmark search): results are vendor roundups/tool comparisons without a scored multi-agent security test in the snippets (ramlit, pillar.security buyer comparison, uvik, etc.) — no entry created; snippets contain no results line naming two agents with scores, so per rules no benchmark is claimed from them.
- and-03..and-06 (Andorra Code searches): identify the Arena community contestant Andorra Code (Andorra Labs) behind capture and-01 — see FrontierHarness update above; GitHub code search hit a sign-in wall in the capture itself ("GitHub code search hit a sign-in wall, so I skipped it" — capture and-02), and the coordinator likewise did not attempt login.


## (a) Leads found but could not open — exact errors
- Martian Code Review Bench dashboard https://codereview.withmartian.com/ — curl HTTP 200, 39,724 bytes, but JS-rendered: stripped text is the title only ("Code Review Bench - Code Review Benchmark | Martian"); `?_rsc=1` returned the identical 39,724-byte shell; `/api` and `/api/benchmark` returned "ERROR HTTPError: HTTP Error 404: Not Found"; JS chunks under /_next/static/immutable/chunks/ loaded (200) but contained no board data strings fetched. Workaround used: primary repo README (gh raw) + board rows copied into unflaw-bench/results/report/leaderboard.json — traced back to Martian's own dashboard file at commit e616e84 (see Martian entry). No built-in browser capture of this page exists in captures/ (checked INDEX.txt at start and again at end; only q01-q31 + and-01..and-06 present, no q42-q44/q52 files despite the lane brief naming them — they had not arrived).
- HF papers-by-ID endpoint for AIDev advisor IDs: `https://huggingface.co/api/papers/2602.08915` (and 2609.17598, 2612.17282) returned "ERROR HTTPError: HTTP Error 404: Not Found" (42-byte error body); HF paper pages likewise 404. Workaround: curl https://arxiv.org/abs/<id> succeeded (200) for all three and is the source quoted.
- HF datasets API with URL-encoded slash (`hao-li%2FAIDev`) returned "HTTP Error 400: Bad Request"; unencoded `https://huggingface.co/api/datasets/hao-li/AIDev` returned 200 — encoding note for others.
- frontierSWE (capture q27 snippet: "proximal's ultra-long-horizon coding benchmark with 17 tasks with a 20-hour-per-task") — not opened in this lane (video-listing lead only; HF search "frontierSWE ultra long horizon" returned AutoLab/UltraHorizon etc., no frontierSWE record). Recorded as lead, no numbers claimed.
- opentrain.ai harness-design study (capture q29 link "An Empirical Study of Harness Design for Coding Agents", Sep 17, 2026) — not opened in this lane; HF search surfaced the related arXiv:2609.32459 "Beyond the Model: Demystifying Harness Effects in Software Engineering Agents" and arXiv:2609.00006 eleven-harness anatomy, neither opened — listed here so D2/D9 do not lose them. No numbers claimed.
- HN Algolia searches "coding agent frontend benchmark arena" / "coding agent startup overhead benchmark" / "DevOps agent benchmark Kubernetes score" returned hits with null title/url fields in this fetch (hitsPerPage JSON lacked story fields for comment hits) — unusable snippets, not pursued further; gh searches "frontend coding agent benchmark", "DevOps agent benchmark", "coding agent overhead tokens" all returned `[]`.
- arXiv abs fetches in this lane all returned HTTP 200 (spaced ~1.2-2 s apart); no 429 was hit via arXiv abs pages. HF papers search returned 200 throughout. No login walls attempted.

## (b) Search queries / APIs used (do not repeat verbatim-unnecessarily; vary phrasing)
- HF papers API (https://huggingface.co/api/papers/search?q=...): "HarnessSecurity-Bench", "Markdown Is Not a Firewall", "pentesting coding agent Codex OpenCode Pi", "AIDev pull request", "HarnessSecurity", "2602.08915"/"2609.17598"/"2612.17282" (no ID hits — fuzzy), "mobile app coding agent benchmark Android iOS", "game development coding agent benchmark Godot Unity", "DevOps Kubernetes coding agent benchmark", "scientific coding agent benchmark", "coding agent reliability flakiness benchmark", "MCP server benchmark coding agent comparison", "computer use coding agent benchmark", "frontend web development agent benchmark arena", "SlopCodeBench coding agent maintainability", "coding agent context memory compression benchmark", "codebase degradation coding agent long horizon maintainable", "frontierSWE ultra long horizon", "empirical study harness design coding agents opentrain".
- OpenAlex (api.openalex.org/works?search=...): "HarnessSecurity-Bench", "Markdown Is Not a Firewall coding agent", "AIDev coding agent pull request", "AIDev Studying AI Coding Agents on GitHub", "Understanding the Rejection of Fixes Generated by Agentic Pull Requests AIDev", "How AI Coding Agents Communicate pull request".
- HF datasets API: hao-li/AIDev, hao-li/AIDev-7.6M (unencoded slash required).
- arXiv abs pages (curl, spaced): 2602.08915, 2609.17598, 2612.17282, 2610.07639 (advisor/AIDev), then 2603.24946, 2612.28293, 2609.21562, 2602.11103, 2606.17861, 2609.33678, 2610.26098, 2607.03525, 2611.24073 (mobile/games), then 2601.20882, 2512.21373, 2608.19799, 2612.01540, 2512.17838, 2609.22000, 2604.27996, 2607.20531, 2508.01780, 2603.11078, 2606.22678, 2610.01618 (DevOps/science/hybrid/MCP/review/reliability), then 2603.24755, 2612.25624, 2606.21804, 2509.22097, 2602.05892, 2607.24882, 2605.15846, 2602.01655 (maintainability/security/context/long-horizon).
- Direct curl (raw HTML, text-stripped): https://greptile.com/benchmarks ; https://www.aimultiple.com/ai-code-review-tools ; https://codereview.withmartian.com/ (+ ?mode=offline, ?_rsc=1, /api probes) ; https://www.coderabbit.ai/blog/coderabbit-tops-martian-code-review-benchmark (serves a Nov-2026 framework article, not the March claim).
- gh (read-only): raw README withmartian/code-review-benchmark; raw files unflaw-bench/results (README, report/REPORT.md, report/leaderboard.json); raw README SprocketLab/slop-code-bench; `gh search repos` "martian code review", "codereview withmartian", "SlopCodeBench", "slop code bench", "frontend coding agent benchmark" ([]), "DevOps agent benchmark" ([]), "coding agent overhead tokens" ([]).
- HN Algolia API: "Martian code review benchmark" (found CodeRabbit re-report + Mira comment citing ?mode=offline), plus the three null-field searches above.
- Captures read in full: captures/INDEX.txt (re-checked at start, middle, end), q29, q30, q31, q27, q28, and-01..and-06 (built-in browser capture). q01-q26 were already read and cited in d7-dimensions.md; q31 read this lane (no scored security test in snippets). No q42-q44/q52 files existed at any check.

## Coverage notes (honest)
- Advisor leads disposition: 2610.07639, 2611.27112, 2607.13085 opened and entered; AIDev 2602.08915/2609.17598/2612.17282 + datasets hao-li/AIDev & hao-li/AIDev-7.6M entered as one grouped entry; endorlabs (200 tasks) and testdino (11 agents) were already fully entered in d7-dimensions.md — not repeated (confirmed present, no new round fetched). greptile.com/benchmarks, aimultiple.com/ai-code-review-tools, codereview.withmartian.com all opened/entered (Martian via repo+ledger trace, dashboard JS-unread).
- Dimensions left thin in d7-dimensions.md now filled with scored entries: mobile (MobileDev-Bench), game dev (8 entries), DevOps with tested agents (DevOps-Gym, qualitative), scientific coding (4 entries), computer-use-when-coding (RecreationBench, SciVis study), MCP (2 entries), context/retrieval (2 entries), reliability/process (RigorBench, Agents-Are-Systems), maintainability/degradation (3 entries), code-review vendors (Greptile, AIMultiple/RevEval, Martian).
- Still thin: frontend/web arenas with per-agent scores (HF frontend query returned browser-agent benches — WebArena-Pro/BrowserArena/WebForge — which test web navigation, not coding-agent harness comparisons, so no entries created; DesignArena agentic scores remain capture-only in d7). Startup/memory overhead beyond TestDino (in d7) not found via gh/HN ([]/null results recorded). Several new arXiv entries name counts of agents/models without naming them in the abstract — flagged "scope unclear" per entry rather than guessed.
- Conflicts recorded, not reconciled: GameDevBench 132 (HF) vs 333 (abs) tasks; SlopCodeBench 20/93 (HF) vs 36/196 (abs); AIDev 456k (2507.15003) vs 932,791 PRs (2602.09185/v5); Greptile vs AIMultiple vs Martian code-review winners; Martian CodeRabbit-tops-F1 (HN Mar 2026) vs F2 board ranks (Aug 2026 copy).
