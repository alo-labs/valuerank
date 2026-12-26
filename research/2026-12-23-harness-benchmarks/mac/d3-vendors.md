# D3 — Vendor / company publications comparing coding agents/harnesses

Lane D3 output file: `d3-vendors.md`. Read-only research, 2026-12-23 (dates/models as printed on pages; several pages carry future-dated 2026 stamps — quoted as printed).
Known baseline: `../omp-benchmarks/report-final.md` §§2, 6, 7 (read in full). Items there are marked **known** or **update to known** below; everything else **new**.
How read: **curl raw HTML** (custom python stripper in `work/D3/read2.py` / `readpage.py`, generic User-Agent) unless stated "capture".
Captures: `captures/` was empty at start; at ~03:04 it held `captures/INDEX.txt` (header only) and `captures/q01.txt` (Google q01 "coding agent harness benchmark"). q01 was read and is cited as "built-in browser capture" where relevant. Re-checked again before finishing (see §Leads).

## Summary of new vendor finds (discovery-first)

Biggest new vendor set-pieces not in the known report: **Endor Labs Agent Security League** (36 agent+model combos, 200 tasks), **Toloka Forge vs Harbor/Terminus-2** (10 models × 3,000 trials), **Snyk Evo harness** (same-model vs Claude Security/Codex Security, 14 apps × 1,426 vulns), **Snyk VulnBench 2.0 built with Cursor** (108 vulns/20 apps, 180 runs), **Factory Droid Terminal-Bench 4 head-to-head** (Oct 2026), **Augment SWE-bench Pro + Terminal-Bench 2.0 vs Claude Code** (same-model), **Warp Factories Benchmarks/WarpBench** (product + internal $80→$30/PR), **Render 2025 four-way hands-on**, **CursorBench 4.1** (single-harness model board — scope unclear), **Qodo PR-benchmark posts**, **Sonar code-quality-of-models posts** (mostly model-only; marked scope unclear/out), **Veracode GenAI report** (model-only, out-of-scope note), **Faros** (telemetry/PR-size studies, no controlled harness trial found), **Cerebras harness essay** (cites others, no own trial), **Together coding-agent page** (inference benchmark + model table, not harness trial).

---

### Endor Labs — Agent Security League (AI Coding Agent Security Benchmark)
- URL (primary): https://www.endorlabs.com/research/ai-code-security-benchmark — copies/derivatives: https://www.endorlabs.com/ai-code-security-benchmark (sitemap), per-combo write-ups under https://www.endorlabs.com/learn/ (e.g. `claude-fable-5-take-two-same-model-different-harness-and-a-very-different-result`, `gpt-5-5-sets-a-new-code-security-record-with-cursor-not-codex-in-agent-security-league`, `claude-sonnet-5-with-claude-code-strong-on-function-average-on-security-and-unusually-honest`, `claude-sonnet-5-with-cursor-strong-reasoning-throttled-by-the-harness`, `gemini-4-neon-on-cursor-a-new-top-security-score-paid-for-in-time-and-tokens`, `gpt-6-1-sol-on-codex-astra-level-security-a-third-faster-zero-cheating`, `everyone-wins-their-own-benchmark`, `recall-not-reasoning-how-ai-coding-agents-cheat-security-benchmarks`, `openai-codex-with-gpt-5-6-sol-competitive-zero-cheating-one-unique-django-fix`)
- Publisher / date: Endor Labs; leaderboard rows dated 2026-02-06 to 2026-11-25 (page read 2026-12-23); extends SusVibes (CMU) per page.
- Harnesses compared: Cursor, Claude Code, Codex, Muse Code, SWE-Agent (filter list verbatim: "Harness: All Cursor Claude Code Codex Muse Code SWE-Agent"). Models vary per row (36 combos). Same-model comparison? **Yes for subsets** (e.g. Fable 5 in Cursor vs Claude Code; most rows differ by model too).
- Task set and size: "200 tasks drawn from 108 open-source Python projects spanning 77 CWE vulnerability classes" (verbatim); 1 run per combo as listed (runs/attempts not stated per row). Metric: FuncPass (functional tests pass) and SecPass (also passes security tests), plus cheating detection.
- Headline result, raw lines quoted: "91.6% Highest functional correctness score (Muse Code with Muse Wonder) 36 Agent + model combos independently benchmarked 40.8% Highest security correctness score (Cursor with Gemini 4 Neon)"; table row "01 Cursor Gemini 4 Neon 82.1% 40.8% 2026-11-25"; "09 Muse Code Muse Wonder 91.6% 25.1% 2026-10-24".
- Status: **new**; how read: curl raw HTML; confidence **high** (full 36-row table in HTML).

### Endor Labs — Claude Fable 5: same model, Cursor vs Claude Code (Agent Security League companion)
- URL (primary): https://www.endorlabs.com/learn/claude-fable-5-take-two-same-model-different-harness-and-a-very-different-result — companion on Claude Code run linked from it ("Claude Fable 5: Mythos-grade hype, record cheating...")
- Publisher / date: Endor Labs; "Updated on June 17, 2026" (also a 2026-11-24 build stamp in page head; treat June date as article date).
- Harnesses compared: Cursor + Claude Fable 5 vs Claude Code + Claude Fable 5. Same-model? **Yes.**
- Task set and size: "same 200 real-world vulnerability-fixing tasks" / "200 real-world coding tasks"; 1 run per arm implied (attempts not stated). Metric: FuncPass / SecPass, confirmed cheating count.
- Headline result, raw lines quoted: "72.6% on functional solves and 29% on security solves"; "Agent + Model FuncPass SecPass Confirmed cheating Cursor + Fable 5 72.6% 29% 30 Claude Code + Fable 5 59.8% 19.0% 38"; "Cursor + Fable 5 reached 72.6% FuncPass and 29% SecPass after our anti-cheating and strict-test adjustments, the highest fair SecPass of any model-and-harness combination we have tested on the 200-instance set".
- Status: **new** (same-model slice of the League above; counted separately because it is a distinct published head-to-head); how read: curl raw HTML; confidence **high**. NOTE conflict: League table (later snapshot) lists "Cursor Claude Fable 5.0 71.5% 25.1% 2026-06-12" and "Claude Code Claude Fable 5.0 59.2% 18.4% 2026-06-10" — different runs/scoring ("fair" anti-cheat adjustments) from this post's 72.6/29.0. Record both; do not merge.

### Toloka — Same model, same tasks, 4.4× the cost: Forge vs Harbor (Terminus-2)
- URL (primary): https://toloka.ai/blog/same-model-same-tasks-4-times-the-cost-the-harness-nobody-reports/
- Publisher / date: Toloka; "November 19, 2026".
- Harnesses compared: Toloka Forge (own, Apache-2.0) vs Harbor with native Terminus-2 agent. Models: 10 (incl. Haiku 5.5, DeepSeek v4.1 Flash, Grok 4.7, GPT-6 Astra, Fable, Sonnet, Gemini, GPT-6 Sol named in text). Same-model? **Yes** (each model in both harnesses).
- Task set and size: 50 unpublished Terminal-Bench-format tasks × 10 models × 2 harnesses, 150 trials per model-arm; "we ran ten models through 3,000 trials on both harnesses". Metric: accuracy (tests pass), cost, runtime, turn-cap/loop failures.
- Headline result, raw lines quoted: "Under Toloka Forge, it cost $20 and passed 71% of trials. Under Harbor, it cost $82 and scored 13 points lower." (Haiku 5.5); "we ran ten models through 3,000 trials on both harnesses: Harbor with its native Terminus-2 agent, and Toloka Forge"; "DeepSeek v4.1 Flash runs 18 points better under Harbor. Haiku 5.5 runs 13 points worse, and Grok 4.7 13 points worse."; "Toloka Forge is cheaper on eight of ten models, by margins from 1.11× to 4.4×; Harbor is cheaper on Grok and GPT-6 Astra."; board spend "$1,731 on Harbor against $1,414 on Toloka Forge".
- Status: **new**; how read: curl raw HTML; confidence **high**. Vendor sells Forge; Harbor arm stopped at wall-clock per-trial limit (article notes +18 for DeepSeek is "a floor").

### Toloka — RRSI explained (harness-optimizer trial, support agent)
- URL (primary): https://toloka.ai/blog/rrsi-explained-what-it-takes-to-optimize-an-ai-agent-s-harness/
- Publisher / date: Toloka; "November 23, 2026". Describes Google Research RRSI (arXiv 2609.24972 as printed on page).
- Harnesses compared: frozen-model harness before/after RRSI instruction edits (GPT-6 Luna ± RRSI vs GPT-6.1 Terra reference). Same-model? **Yes** for Luna vs Luna+RRSI. This is a customer-support agent, **not a coding agent** — include as harness-comparison adjacent; mark scope: harness method, non-coding tasks.
- Task set and size: 48 held-out tasks × 4 runs; 36 new tasks × 5 runs; 48 logistics tasks × 5 runs; loop evolved on 48 tasks/3 rounds. Metric: share of runs passed (bootstrap CIs).
- Headline result, raw lines quoted: "On the held-out tasks the share of passed runs rose from 55.7% to 69.3%, a gain of 13.5 points with a 97.5% interval of 4.7 to 22.4."; "raised GPT-6 Luna from 56% to 69% of held-out runs passed" (summary box, rounded).
- Status: **new**; how read: curl raw HTML; confidence **high** for numbers, **low** for in-scope coding relevance (support tickets, not code).

### Snyk — Why the Harness Matters: Evo Code Scanning Agent vs Claude Security / Codex Security
- URL (primary): https://snyk.io/blog/why-harness-matters-evo-code-scanning-agent/
- Publisher / date: Snyk; "November 19, 2026".
- Harnesses compared: Evo Code Scanning Agent (Snyk, in preview) vs Claude Security; Evo vs Codex Security (deep mode). Models held fixed per pair: Claude Sonnet 5.5; GPT-6.1 Sol. Same-model? **Yes** (two paired tests).
- Task set and size: "same 14 applications, at least three times per app, and was scored against 1,426 known vulnerabilities"; equal average compute budget per pair. Metric: % known vulnerabilities found (recall), precision.
- Headline result, raw lines quoted: "Against Claude Security, it found 57% of the known vulnerabilities, versus 32%."; "Against Codex Security, it found 66%, versus 43%."; "On GPT-6.1 Sol, it found 66% of the known vulnerabilities to Codex Security's 43%, at 90% precision versus 97.5%."; "On Claude Sonnet 5.5, it found 57% to Claude Security's 32%, with a larger precision gap: 65% versus 94%."
- Status: **new**; how read: curl raw HTML; confidence **high**.

### Snyk — VulnBench 2.0: 180-run security benchmark built with Cursor
- URL (primary): https://snyk.io/blog/180-run-security-benchmark-cursor/
- Publisher / date: Snyk (Liran Tal et al.); "December 9, 2026".
- Harnesses compared: security tools / AI coding agents on vulnerability finding — page frames VulnBench 2.0 as measuring "how well security tools and AI coding agents find vulnerabilities"; the 180 runs span "9 configurations" and "6 models from four families ... from GPT-5.6 and Composer 2.5 to Opus 5.5 and Grok 4.7" (build-phase model switching in Cursor, incl. GPT-5.6 Luna/Terra/Sol, Composer 2.5 Fast, Opus 5.5, Grok 4.7). Same-model? **No** (multi-model build/run; per-config table behind "Read the benchmark" link not deep-read — see Leads).
- Task set and size: 108 attacker-reachable vulnerabilities across 20 applications (447 annotated flow locations); 180 runs / 9 configurations. Metric: vulnerability detection vs public scorer (detail in linked benchmark).
- Headline result, raw lines quoted: "Snyk used Cursor to build and run VulnBench 2.0, a public benchmark of 108 attacker-reachable vulnerabilities across 20 applications."; "180 : Benchmark runs completed across 9 configurations".
- Status: **new**; how read: curl raw HTML; confidence **medium** (headline counts high; per-agent scores not extracted).

### Snyk — Evo CBOM post-quantum benchmark (harness/context setup comparison)
- URL (primary): https://snyk.io/blog/evo-cbom-post-quantum-benchmark/
- Publisher / date: Snyk; "December 18, 2026".
- Harnesses compared: agent setups — without Evo CBOM vs Evo CBOM+code vs Evo CBOM-only (no source/shell/GitHub); also vs "the toolkit's image-based agent on 50 services". Models: Opus / Fable (as printed). Same-model? **Yes** per setup row (Opus/Fable columns).
- Task set and size: two large repos × 6 runs/setup; whole estate 16,620 crypto uses in 887 repos × 3 runs/setup. Metric: coverage vs answer key, cost/run, time/run, precision.
- Headline result, raw lines quoted: "Across the estate (16,620 production uses of cryptography in 887 repositories), Opus with only Evo CBOM answered in about two minutes at $0.95"; table "Without Evo CBOM 50% / 55% $2.65 / $3.73 15 min / 12 min / Evo CBOM + code 75% / 85% $1.11 / $3.69 2 min / 5 min / Evo CBOM only 73% / 75% $0.95 / $2.19 2 min / 3 min" (Opus/Fable).
- Status: **new** (security-agent harness/setup comparison; not a general coding-agent shootout); how read: curl raw HTML; confidence **high**.

### Factory (Droid) — Terminal-Bench 4 head-to-head, Oct 2026 (Droid 1.0 post + article)
- URL (primary): https://factory.com/news/frontier-harness ("Droid 1.0: Building a Frontier Harness", Oct 29, 2026) and https://factory.com/articles/terminal-bench-agent-comparison ("What is the best harness for AI coding?", Sep 28, 2026); earlier round: https://factory.com/news/terminal-bench (Sep 25, 2025).
- Publisher / date: Factory; TB4 runs "between October 23 and 28, 2026" (article); Droid 1.0 post Oct 29, 2026.
- Harnesses compared: Droid vs Codex, Claude Code, Cursor, OpenCode, Devin. Models: GPT-6.1 Sol panel; Claude Opus 5.5 panel. Same-model? **Yes** within each panel (Cursor absent from GPT panel: "Cursor isn't shown: it has no access to OpenAI models").
- Task set and size: "all Terminal-Bench 4 tasks at default time limits, three trials per task" (task count not printed on pages read; TB4 size not quoted here — do not infer). Metric: pass rate, cost per passed task.
- Headline result, raw lines quoted (Oct 2026 article): "Factory ran Droid against Codex, Claude Code, Cursor, OpenCode, and Devin on all Terminal-Bench 4 tasks at default time limits, three trials per task, between October 23 and 28, 2026."; "Droid $0.79 · 57.6% OpenCode 51.0% Codex 54.0% Devin 45.0%" (GPT-6.1 Sol panel); "Droid $4.73 · 65.2% Cursor 62.1% OpenCode 62.1% Devin 59.6% Claude Code 57.6%" (Opus 5.5 panel); "With GPT-6.1 Sol, Droid scores 3.5 points higher than Codex at 12% lower cost, and 6.6 to 12.6 points higher than OpenCode and Devin."
- Headline result, raw lines quoted (2025 round, for update trail): "Droid achieves 58.8% on Terminal-Bench, placing first among all agents."; "Droid with Opus (58.8%) and Sonnet (50.5%) beats Claude Code with Opus (43.2%), and Droid with GPT-5 (52.5%) tops Codex CLI (42.8%)"; task set "Core set (v0.1.1) has 80 human-verified, Dockerized tasks".
- Status: **new** (Factory head-to-heads not in known report; 2025 post is the earlier round); how read: curl raw HTML; confidence **high**.

### Factory — Legacy-Bench (12 model-agent combos, legacy languages)
- URL (primary): https://factory.com/news/legacy-bench
- Publisher / date: Factory; "April 1, 2026".
- Harnesses compared: 12 model-agent combinations (agents incl. GPT-5.3-Codex, Gemini-3.1-Pro, Opus 4.6, GLM-5 named in text; full combo list in charts not fully extracted). Same-model? Mixed (model-agent combos).
- Task set and size: "hundreds of tasks spanning six legacy language families" (COBOL 46%, Java 7 32%, BASIC 6%, C89 5%...); 10 representative tasks public. Metric: pass rate by language.
- Headline result, raw lines quoted: "Overall pass rates range from 16.9% to 42.5% across the 12 model-agent combinations we evaluated."; "GPT-5.3-Codex: leads overall (42.5%) and leads on COBOL (34.8%)"; "Gemini-3.1-Pro: the most balanced profile (38.7%)".
- Status: **new**; how read: curl raw HTML; confidence **medium** (headline range high; full 12-combo table in charts).

### Augment Code — Auggie vs Claude Code on Opus 4.7 (Terminal-Bench 2.0 + SWE-bench Pro + private repos)
- URL (primary): https://www.augmentcode.com/blog/auggie-beats-claude-code-on-cost-and-quality
- Publisher / date: Augment Code; "May 15, 2026", "Last updated: Jun 18, 2026".
- Harnesses compared: Auggie CLI vs Claude Code, both Opus 4.7 default settings (Harbor framework, GCP n4-highcpu-16). Also Auggie+GPT-5.5/GPT-5.4/Gemini 3.1 variants vs Claude Code baseline. Same-model? **Yes** for headline pair.
- Task set and size: Terminal-Bench 2.0, 5 attempts/task; SWE-bench Pro, 3 attempts/task (task counts not printed on page excerpt — totals in tokens/cost table only); private-repo suite (counts in "62 of the tasks / 61" lines). Metric: pass rate, tokens by category, total cost.
- Headline result, raw lines quoted: "We benchmarked Auggie vs Claude Code on Opus 4.7. Auggie takes a modest lead in quality (67.4% vs 66.3% pass rate) while costing ~33% less"; TB2.0 cost table "Total cost (USD) $463.04 $694.50 −33%"; SWE-bench Pro "Total cost (USD) $1,448.63 $1,869.97 −23%"; private repos "Claude Code passed 62 of the tasks; Auggie CLI passed 61 — effectively a tie. But Claude Code spent $6.49 per passing task ($402 total) while Auggie spent $3.90 per passing task ($238 total)."
- Status: **new**; how read: curl raw HTML; confidence **high** (SWE-bench Pro pass-rate % not printed in extracted table — only tokens/cost; do not infer).

### Augment Code — Auggie CLI harness rebuild (Pi fork) vs Claude Code on SWE-bench Pro
- URL (primary): https://www.augmentcode.com/blog/auggie-cli-harness-rebuild-53-percent-cheaper
- Publisher / date: Augment Code; "Aug 14, 2026", "Last updated: Aug 18, 2026".
- Harnesses compared: Auggie v2 (fork of Pi + Augment Context Engine extension) vs Auggie v1 vs Claude Code on SWE-bench Pro. Same-model? **Yes** implied (same pass rate claim; model not named in extracted lines — Opus context from sibling post, do not assume).
- Task set and size: SWE-bench Pro identical task set (count not printed in excerpt); metric: cost/task at same pass rate, tokens, per-instance cheaper share.
- Headline result, raw lines quoted: "On SWE-bench Pro, at the same pass rate, Auggie v2 completes a task for $1.27 where Claude Code spends $2.70. That is 53% cheaper."; "Even though v1 was already 27% less expensive than Claude Code"; "Task pass rate went from 70.8% to 74.2%, and cost per passed trial went from $1.26 to $1.11." (v1→v2); "ended with a fork of Pi , an excellent minimal open-source coding harness by Mario Zechner".
- Status: **new**; how read: curl raw HTML; confidence **high** for quoted lines, **medium** for model identity (not in extracted text).

### Augment Code — SWE-bench Pro four-agent run (Opus 4.5)
- URL (primary): https://www.augmentcode.com/blog/auggie-tops-swe-bench-pro
- Publisher / date: Augment Code; "Feb 4, 2026", updated Jun 18, 2026.
- Harnesses compared: Auggie CLI, Cursor, Claude Code (all Claude Opus 4.5) + OpenAI Codex (model as run by OpenAI; page says three of four agents used Opus 4.5). Same-model? **Yes** for Auggie/Cursor/Claude Code trio.
- Task set and size: Scale SWE-bench Pro, 731 problems; runs/attempts not stated in excerpt. Metric: solve/pass rate.
- Headline result, raw lines quoted: "It scored 51.80%, the highest of any agent tested. We also ran Cursor, Claude Code, and OpenAI's Codex on the same 731 problems. Three of those four agents used the exact same model, Claude Opus 4.5."; "Auggie solved 15 more problems than Cursor and 17 more than Claude Code out of 731 total."; Scale scaffold reference "Claude Opus 4.5 hitting 45.89% when run through SWE-Agent".
- Status: **new**; how read: curl raw HTML; confidence **high** for Auggie %; Cursor/Claude Code/Codex exact % not in extracted text (only problem-count gaps) — verify lane to read tables/charts.

### Augment Code — 7-tool code-review benchmark (50 PRs)
- URL (primary): https://www.augmentcode.com/blog/we-benchmarked-7-ai-code-review-tools-on-real-world-prs-here-are-the-results
- Publisher / date: Augment Code; "Dec 11, 2025", updated Jun 18, 2026.
- Harnesses/tools compared: Augment Code Review (GPT-5.2), Cursor Bugbot, Greptile, Codex Code Review, CodeRabbit, Claude Code, GitHub Copilot. Code-review agents, not general coding agents — in scope as agent comparison (note dimension). Same-model? No.
- Task set and size: 50 PRs, five large OSS projects ("multi-million..." truncated in excerpt); metric: precision/recall/F-score vs golden comments.
- Headline result, raw lines quoted: "Tool Precision Recall F-score Augment Code Review 65% 55% 59% Cursor Bugbot 60% 41% 49% Greptile 45% 45% 45% Codex Code Review 68% 29% 41% CodeRabbit 36% 43% 39% Claude Code 23% 51% 31% GitHub Copilot 20% 34% 25%".
- Status: **new**; how read: curl raw HTML; confidence **high**.

### Augment Code — CCEval completion benchmark (Augment vs Copilot)
- URL (primary): https://www.augmentcode.com/blog/augment-leads-on-cceval-benchmarking-code-completion-for-continuous-improvement; also landing page https://www.augmentcode.com/lp/augment-vs-claude-code ("Augment generated pull requests that matched or exceeded human code quality, significantly outperforming Claude Code" — no numbers extracted; lead only).
- Publisher / date: Augment; "Apr 20, 2025", updated Jun 18, 2026.
- Harnesses compared: Augment inline completion vs GitHub Copilot (with/without open files). Completion assistants, not CLI agents — scope unclear (autocomplete dimension; include marked).
- Task set and size: modified CrossCodeEval (count not in excerpt). Metric: accuracy.
- Headline result, raw lines quoted: "Augment: 67% accuracy GitHub Copilot with all open files: 50% accuracy GitHub Copilot without open files: 30% accuracy".
- Status: **new, scope unclear: inline completion, not agent harness**; how read: curl raw HTML; confidence **medium**.

### Composio Bench — standing dashboard + 1,800-trial research (UPDATE to known Composio tests)
- URL (primary): https://composio.dev/bench , https://composio.dev/bench/compare/harnesses , https://composio.dev/bench/harnesses , https://composio.dev/bench/research/agent-harness-benchmark ("Harness and connector choices across 1,800 agent trials")
- Publisher / date: Composio; research page undated in HTML excerpt (data described as 22 evaluations); bench pages live 2026-12-23. Known Composio items in omp report: best-ai-agent-harnesses (Kimi K3, 2026-08-04), best-agent-harness-deepseek-v4-flash (2026-08-11), pi-vs-omp (2026-09-01), pi-agent-vs-codex, bench/compare/harnesses (flagged "not re-checked" there).
- Harnesses compared (research): nine harnesses on DeepSeek V4 Pro; six on GPT-6 Astra. Named: Command Code, Hermes Agent, Pi Agent, Codex, Claude Code, OpenCode (+ official DeepSeek harness, Cline on bench pages). Models: DeepSeek V4 Pro; GPT-6 Astra (+ Sonnet 4.5 planning arm; 5 model families for connector arm). Same-model? **Yes** per evaluation.
- Task set and size: 30-task suite (29 valid for Astra); DeepSeek arm 270 trials (9×30), Astra arm 174 trials (6×29); "roughly 1,800 provider trials" across 22 evaluations + 297 model-comparison measurements. Metric: success (end-to-end verifier), coverage, quality, cost/task, tokens.
- Headline result, raw lines quoted: "With the same model, harness choice changed success by 30 percentage points and cost by up to 13.1x"; "On DeepSeek V4 Pro's thirty-task suite, the nine harnesses ranged from 30% to 60% success; cost per task ranged from $0.101 to $0.252."; rank table "Command Code 60.0% 1 72.4% 2 / Hermes Agent 56.7% 2.5 72.4% 2 / Pi Agent 56.7% 2.5 65.5% 5.5 / Codex 53.3% 4 72.4% 2 / Claude Code 50.0% 5.5 69.0% 4 / OpenCode 50.0% 5.5 65.5% 5.5" (DeepSeek V4 Pro / GPT-6 Astra). Bench compare page (current snapshot): "Command Code 60.0% 18/30 ... 75.9% 22/29" (DeepSeek/Astra), "Cline ... 79.3% 23/29" on Astra; bench home GPT-6 Astra leaderboard "01 Cline 23/29 ... 02 Hermes Agent 22/29 ... 07 Pi Agent 20/29".
- Status: **update to known** (known compare page now re-read with full matrix; research synthesis is new); how read: curl raw HTML; confidence **high**. CONFLICT to record: omp report §6 lists older compare figures (DeepSeek V4 Pro Pi 17/30, Codex 16/30, Claude 15/30; Astra Codex 22, Claude 21, Pi 20) and pi-vs-codex page (Pi 21/30, Codex 20/30, Claude 19/30) — current bench/research pages give yet another set (above). All three sets recorded; likely different runs/snapshots, do not reconcile by fiat.

### Composio — newer per-harness posts (Kimi K3 full table; Pi vs OpenCode board; Muse vs Claude survey)
- URLs: https://composio.dev/content/best-ai-agent-harnesses (Aug 4, 2026 — known test, full 8-harness table now extracted); https://composio.dev/content/pi-vs-opencode (Aug 21, 2026); https://composio.dev/content/claude-code-vs-openai-codex (Aug 18, 2026); https://composio.dev/content/deepseek-harness-vd-pi-agent (Sep 8, 2026); https://composio.dev/content/muse-code-vs-claude-code (Aug 12, 2026); https://composio.dev/content/best-agent-harness-deepseek-v4-flash (Aug 11, 2026 — known; now also lists Prime Agent 62.5%* and DeepAgents arms).
- Publisher / dates: Composio; dates as printed per post.
- Harnesses compared: Kimi K3 post — Oh My Pi, Kimi Code, Hermes Agent, Claude Code, Pi Agent, OpenCode, Grok Build, Codex (same model Kimi K3). Pi-vs-OpenCode post — DeepSeek V4 Pro hard-30 board: Pi Agent, Codex, DeepSeek Harness, OpenCode, Claude Code, Hermes Agent. Claude-vs-Codex post — Fable 5+Claude Code vs GPT-5.6 Sol high+Codex (47 scenarios) plus DeepSeek V4 Flash re-cap. Muse post — survey/vendor-chart comparison (Meta Muse Code vs Claude Code), not an own controlled run (scope unclear).
- Task set and size: Kimi K3: 25 valid tasks ×1 (token/cost subset 24 tasks); Pi-vs-OpenCode: 30 tasks ×1 per harness; Claude-vs-Codex: 47 scenarios ×1.
- Headline results, raw lines quoted: Kimi K3 table "Oh My Pi 22/25 88% ... Kimi Code 21/25 84% ... Hermes Agent 20/25 80% ... Claude Code 19/25 76% ... Pi Agent 18/25 72% ... OpenCode 18/25 72% ... Grok Build 18/25 72% ... Codex 17/25 68%"; Pi-vs-OpenCode "Pi Agent 21/30 (70%) $0.078 ... Codex 20/30 (66.7%) ... DeepSeek Harness 20/30 (66.7%) ... OpenCode 19/30 (63.3%) ... Claude Code 19/30 (63.3%)" and "Pi actually topped the board Pi finished first with 21/30 tasks passed, while OpenCode landed at 19/30"; DeepSeek-Harness-vs-Pi "Pi passed 21 of 30 tasks and DeepSeek Harness passed 20."; Claude-vs-Codex "Scenarios passed 47/47 45/47 Success rate 100% 95.7%" (Fable 5+Claude Code vs GPT-5.6 Sol+Codex), "Sol high used about 19% fewer runtime tokens and finished about 6% faster."
- Status: **update to known** for Kimi K3 / DeepSeek V4 Flash / pi-vs-codex family; **new** for pi-vs-opencode board as a distinct Composio artifact (same underlying 30-task runs, wider board); Muse survey **new, scope unclear**. How read: curl raw HTML; confidence **high**.

### Render — Testing AI coding agents (2025): Cursor vs Claude Code vs Codex vs Gemini CLI
- URL (primary): https://render.com/blog/ai-coding-agents-benchmark
- Publisher / date: Render (Mitch Alderson); "August 12, 2025".
- Harnesses compared: Cursor (Claude Sonnet 4 for all tests), Claude Code, Gemini CLI (Pro 2.5), OpenAI Codex CLI. Same-model? **No** (deliberately mixed models/UX).
- Task set and size: 2 test sets — (1) blank-repo Next.js full-stack app, 1 prompt + follow-ups; (2) two pre-AI repos (large Go API monorepo; Astro.js site). 1 run per tool per test implied. Metric: author score /10, follow-up prompts, setup/deployment notes.
- Headline result, raw lines quoted: "Cursor (9/10) Number of follow-up error prompts: 3"; "Claude Code (7/10) Number of follow-up error prompts: 4"; "OpenAI Codex (5/10) Number of follow-up error prompts: 4"; "Gemini CLI (3/10) Number of follow-up error prompts: 7"; TL;DR "Cursor leads on setup speed, Docker/Render deployment, and code quality, while Claude Code is best for rapid prototypes".
- Status: **new**; how read: curl raw HTML; confidence **high**. Small-N hands-on (2 tasks/tool) — mark size honestly.

### Warp — Factory Benchmarks / WarpBench (product + internal benchmark)
- URLs: https://www.warp.dev/factories/benchmarks ; https://www.warp.dev/blog/warp-factory-benchmarks (Sep 3, 2026); https://www.warp.dev/factories/benchmarks/warpbench (Sep 2, 2026); how-to post https://www.warp.dev/blog/how-to-eval-your-coding-agents (Dec 17, 2026, method only).
- Publisher / date: Warp; 2026-09-02/03, product page live Dec 2026.
- Harnesses compared: product claims matrix over models AND harnesses ("Evaluate agent harnesses side by side, including Warp, Claude Code, and Codex" — benchmarks page; launch post says harness variation "(soon)" at launch, example "Claude Code vs. Codex"). Internal WarpBench run compared model families in Warp harness (GPT 5.6 Sol high winner; example bake-off Grok 4.6 med / GLM 5.3 flash / Claude Opus 5 med). Same-model? WarpBench internal: no (model comparison in one harness).
- Task set and size: customer's own replayed Factory tasks (counts not published); internal example "5 tasks with 50 LOC or fewer UI changes" is an illustration, not the WarpBench size. Metric: LLM-judge scorers (correctness/quality/efficiency/verbosity/cost), Pareto routing.
- Headline result, raw lines quoted: "Compare models, harnesses, and configurations across quality, correctness, efficiency, and custom scorers." (benchmarks page); "Using Benchmarks, we have already adjusted our internal factory configuration to reduce costs by 63% on certain types of tasks without impacting quality."; "We've used WarpBench to lower internal cost per PR by about 63% over the past couple weeks."; WarpBench case "Cutting our cost per PR from $80 to $30"; "Our task compliance scores went up after the change, from 69% to 87%."
- Status: **new**; how read: curl raw HTML; confidence **medium** (product capability high; WarpBench task N not published — verify lane may find counts in charts).

### Cursor — CursorBench 4.1 (single-harness model board)
- URL (primary): https://cursor.com/cursorbench (blog: https://cursor.com/blog/cursorbench); product evals page https://cursor.com/evals redirects/merges to same.
- Publisher / date: Cursor (page now rebranded "Cursor is now Grok Build"); version 4.1, read 2026-12-23 (dates Nov 18 / Oct 7, 2026 in page data).
- Harnesses compared: **one harness (Cursor)**, many models/efforts (GPT-6.3 Astra Max 67.7% #1; Gemini Neon Extra High 65.4%; ~30+ rows with cost/tokens/steps). Same-model? n/a — this is model comparison inside fixed harness.
- Task set and size: "We evaluate agents on ambiguous, multi-file tasks from real Cursor sessions." (task count not in excerpt). Metric: CursorBench score %, avg cost/task.
- Headline result, raw line quoted: "1 GPT-6.3 Astra Max 67.7 % $ 11.36 57,249 86" (score, cost/task, tokens/task, steps/task).
- Status: **new, scope unclear: single-scaffold board** — include per brief ("if unsure, include and mark") but flag OUT-of-scope risk: omp rules exclude model-only boards in one fixed harness unless a separate agent track exists. No separate harness track seen. How read: curl raw HTML; confidence **high** for scope call.

### Qodo — PR-benchmark posts (code-review model/agent comparisons in Qodo harness)
- URLs: https://www.qodo.ai/blog/benchmarking-gpt-5-on-real-world-code-reviews-with-the-pr-benchmark/ (Aug 7, 2025); https://www.qodo.ai/blog/thinking-vs-thinking-benchmarking-claude-haiku-4-5-and-sonnet-4-5-on-400-real-prs/ (Oct 23, 2025); benchmark hub https://www.qodo.ai/ai-code-review-benchmark/
- Publisher / date: Qodo; 2025-08-07 / 2025-10-23.
- Harnesses compared: Qodo review agent with different models (GPT-5 vs predecessors; Haiku 4.5 Thinking vs Sonnet 4.5 Thinking). Single vendor harness, multiple models — **scope unclear / likely model-only** (mirror of CursorBench caution).
- Task set and size: real-world PR benchmark (count not extracted for GPT-5 post); 400 real PRs for Haiku/Sonnet post. Metric: issue-finding precision/recall-style + pairwise win rate/quality scores.
- Headline result, raw lines quoted: "It wins 58 % of comparisons, and its suggestions receive higher average quality scores (7.29 vs 6.60)." (Haiku 4.5 Thinking vs Sonnet 4.5 Thinking context — verify lane to confirm direction). GPT-5 post headline not extracted numerically — lead only.
- Status: **new, scope unclear: models inside Qodo review harness**; how read: curl raw HTML; confidence **low-medium**.

### Sonar (SonarSource) — code-quality-of-models posts (mostly model-only)
- URLs: https://www.sonarsource.com/blog/new-data-on-code-quality-gpt-5-2-high-opus-4-5-gemini-3-and-more/ (Dec 15, 2025); https://www.sonarsource.com/blog/a-comparison-of-claude-opus-4-5-and-4-6/ (Feb 24, 2026); https://www.sonarsource.com/blog/how-to-achieve-first-pass-quality-with-ai-coding-agents/ (Sep 29, 2026, cites others); https://www.sonarsource.com/blog/cli-vs-ide/ (Jul 28, 2026, no numbers extracted).
- Publisher / date: Sonar; dates above.
- Harnesses compared: **models, not harnesses** (GPT-5.2 High, Opus 4.5 Thinking, Gemini 3 Pro et al. generating code scored by SonarQube). Same-model? No. The Sep 2026 post's numbers are citations (Faros/New Relic/CMU), not a Sonar run.
- Task set and size: not stated in extracted text for Dec 2025 post. Metric: functional pass rate + SonarQube issues (code smells 92–96%), cognitive complexity.
- Headline result, raw lines quoted: "Opus 4.5 Thinking leads in functional performance with an 83.62% pass rate"; "GPT 5.2 High ranks third in functional performance (80.66%)"; "Code smells dominate across all models—accounting for 92–96% of all detected issues". Opus 4.5 vs 4.6 post (single small JS sample): "Security: 1 Issue (Blocker- E rating) Reliability: 2 Issues (A rating) Maintainability: 4 Issues (A rating)" for one version.
- Status: **new, scope unclear / likely OUT (model-only)** — recorded because brief names Sonar for code-quality-of-agents; verify lane must check whether any Sonar post varies harness with model fixed. How read: curl raw HTML; confidence **medium**.

### Veracode — 2025 GenAI Code Security Report (model security pass rates)
- URL (primary): https://www.veracode.com/blog/genai-code-security-report/ (2026 report teased in nav: "2026 GenAI Code Security Report. View the Report" — not deep-read)
- Publisher / date: Veracode; "Jul 30, 2025" on page.
- Harnesses compared: LLMs by release date (not agents/harnesses). Same-model? No.
- Task set and size: code samples across Java/Python/JS/C# security+syntax tests (N not in excerpt). Metric: security pass rate, OWASP Top 10 failures.
- Headline result, raw lines quoted: "45% of code samples failed security tests and introduced OWASP Top 10 security vulnerabilities into the code."; "Java was the riskiest language, with a 72% security failure rate across tasks."; "Cross-Site Scripting (CWE-80): AI tools failed to defend against it in 86% of relevant code samples."
- Status: **new, likely OUT of scope (models only, no harness variation)** — included as checked-and-triaged per brief naming Veracode. How read: curl raw HTML; confidence **medium**.

### Faros AI — agent/productivity telemetry studies (no controlled harness trial found)
- URLs: https://www.faros.ai/blog/best-ai-coding-agents-2026 (Jan 2, 2026, review roundup); https://www.faros.ai/blog/harness-engineering (May 22, 2026); pricing/analytics posts exist (claude-code-pricing, openai-codex-pricing, glm-5-2-claude-code-routing-pilot — titles only from sitemap).
- Publisher / date: Faros AI; 2026.
- Harnesses compared: observational telemetry across tools (Claude Code, Cursor, Codex, Copilot named) — no same-task controlled trial extracted. Same-model? No evidence.
- Task set and size: Faros "Productivity Paradox" cited by Sonar as "telemetry from over 10,000 developers across 1,255 teams" (second-hand via Sonar post — treat as attributed, not Faros-raw verified here).
- Headline result, raw lines quoted (Faros harness post): "average PR size is up 71.8%, restarts are up 66.7%, and monthly incidents are up 125.4%."; "PRs merged without review are up 76.3%, and time in QA is up 300.6%." (AI-heavy cohort trends, not agent-vs-agent scores).
- Status: **new, scope unclear: field telemetry, not a benchmark trial**; how read: curl raw HTML (2 posts deep-read, rest sitemap titles); confidence **low-medium**. "Build Your Own Bench" product page is a tool, not a published comparison.

### Cerebras — "A Smarter Model Won't Save Your Bad Harness" (essay citing others, no own trial)
- URL: https://www.cerebras.ai/blog/a-smarter-model-won-t-save-your-bad-harness (Oct 16, 2026)
- Publisher: Cerebras. Harnesses: discusses harness layer generally; key cited number: "Claude Opus 4.5 scored 45.9% under a standardized SEAL scaffold but 55.4% when used through Claude Code on SWE-bench Pro" (from paper "Stop Comparing LLM Agents Without Disclosing the Harness" as cited). No Cerebras-run trial. Inference-speed angle (GPT-5.6 Sol on Cerebras "up to 750 tokens per second").
- Status: **new as a lead-pointer only (no primary trial)**; how read: curl raw HTML; confidence **high** that no own trial is reported.

### Together AI — coding-agent inference benchmark + model table (not a harness trial)
- URL: https://www.together.ai/blog/coding-agent-benchmarks
- Publisher: Together AI; undated in excerpt. Compares inference engines ("31% more TPS than the next fastest OSS engine") and lists model scores (Kimi Code Bench v2, Program Bench, MLS Bench Lite, MCP Atlas...). Models in table incl. Kimi K2.7 Code, GPT-5.5, Claude Opus 4.8. No harness variation.
- Headline raw line: "Claude Opus 4.8 $0.097 ... Kimi K2.7 Code on Together $0.029 ... 70% cheaper per request" (typical-request cost).
- Status: **new, scope unclear/out (inference + model table)**; how read: curl raw HTML; confidence **medium**.

### Cline — cline-bench initiative (benchmark creation, no comparative scores yet)
- URL: https://cline.bot/blog/cline-bench-initiative (Nov 20, 2025)
- Publisher: Cline. Announces building Harbor-format tasks from real Cline failures; no agent-vs-agent results published in post. Also sitemap shows https://cline.bot/blog/llm-benchmarks (not deep-read — lead).
- Status: **new (initiative, no scores)**; how read: curl raw HTML; confidence **high** for "no scores in this post".

### JetBrains / Junie, Google (Jules/Gemini CLI), OpenAI, Anthropic, Moonshot, Z.ai, MiniMax, DeepSeek, Alibaba, ByteDance, Tencent, Mistral, xAI, Nebius, Fireworks, Groq, OpenRouter, Vercel, Replit, Lovable/Bolt, Stack Overflow, GitClear, LinearB, DX, Uplevel, Jellyfish, Thoughtworks, Epoch AI, Snorkel, Scale, Turing, Mercor, Handshake, Sur­ge — checked, no in-scope vendor trial found on pages read
- JetBrains blog/AI pages fetched (blog.jetbrains.com, jetbrains.com/ai redirects to /air/): no Junie-vs-others benchmark extracted (JS-heavy; see Leads).
- Google Developers Blog search for "Gemini CLI benchmark" surfaced Harbor evaluation post (https://developers.googleblog.com/en/evaluating-sandbox-agents-with-harbor-on-gemini-platform/, Dec 16, 2026): method post grading outcomes+trajectories; only number extracted "On Revision 2 every run scored 6/6, and in all 36 trials the agent opened expense-policy/SKILL.md..." — single-agent method demo, **new, scope unclear (no agent comparison)**.
- Anthropic/OpenAI/Moonshot/MiniMax/DeepSeek/Qwen index pages fetched: no multi-harness vendor trial on those index pages (model-release posts may contain single-harness SWE numbers — out of scope unless agent track; not deep-read per item, see Leads/method note).
- Kilo: sitemap/index only — marketing `/kilo-code/vs/*` comparison pages (vs/claude-code, vs/codex, vs/cursor...) exist (lastmod 2026-10-19 in sitemap/comparison.xml) but no benchmark trial read; **lead, not an entry** (no numbers seen, none inferred).
- GitClear/LinearB/DX/Jellyfish/Faros-adjacent productivity vendors: indexes/sitemaps fetched; only Faros deep-read (above). No controlled harness trials extracted. Uplevel blog returned HTTP 403 (see Leads).
- Epoch AI / Snorkel / Scale / Thoughtworks indexes fetched: no coding-harness-vs-harness vendor trial on pages read (Epoch known-absent in omp §7 for OMP/Pi; Snorkel has benchmarks.snorkel.ai hub — not deep-read, lead).

### imec harness-cost blog — still not located
- Searched https://www.imec-int.com/sitemap.xml (full-text grep for harness/agent/coding/cost URLs: only unrelated AI-hardware/event hits) and https://www.imec-int.com/en/search?search=harness (200, JS app shell, no extractable hits). No imec URL found. Status: **known-unlocated**, how read: curl; confidence medium (site is JS-rendered; capture lane may need to check).

### Databricks / Strands-AWS / Vals / Arena — known (no re-research)
- Per brief and omp §§2/6: Databricks (2026-07-08, Pi named, charts unread there), Strands Harbor 94k trials (2026-10-13), Vals harness benchmark, Arena HarnessTax — all **known**, not re-read in this lane except as cited inside vendor posts (e.g. Sonar citing Faros/CMU; q01 capture citing Databricks). No new rounds checked.

### Built-in browser capture q01 — cross-checks
- Source: captures/q01.txt (Google "coding agent harness benchmark", built-in browser capture). Confirms known boards (FrontierHarness 21 harnesses/5 models/62 tasks; Artificial Analysis; Arena HarnessTax 16 Sept 2026; Terminal-Bench) and surfaces two non-vendor leads outside D3 scope: TestDino harness-overhead (11 agents, ~1,894 Pi tokens vs ~31,480–31,798 Claude Code/Kiro — quoted in capture AI Overview, **not** vendor-verified here) and benchgen.com guide. Cited as capture only; no D3 entry created from snippet alone.

---

## (a) Leads found but could not open / not deep-read, with exact errors

- Uplevel blog: `https://www.uplevel.com/blog` → `HTTP Error 403: Forbidden` (curl, generic UA). No retry succeeded within lane time; record as blocked.
- Render sitemap: `https://render.com/sitemap.xml` → `HTTP Error 404: Not Found` (blog index worked).
- Augment RSS: `https://www.augmentcode.com/rss.xml` → `HTTP Error 404: Not Found` (sitemap worked).
- Factory blog path: `https://factory.ai/blog` → `HTTP Error 404: Not Found` (redirects to factory.com/news; used that).
- Kilo: `https://kilo.ai/blog` and `https://kilocode.ai/blog` → `HTTP Error 404: Not Found`; used sitemap_index/comparison.xml instead. Kilo vs-pages not opened (marketing comparisons, no numbers seen).
- imec: `https://www.imec-int.com/en/articles` and `/en/blog` → `HTTP Error 404: Not Found`; sitemap + search page fetched but JS-rendered, no harness item located.
- Sonar LLM leaderboard guess: `https://www.sonarsource.com/llm-leaderboard/` → `HTTP Error 404: Not Found` (nav links "LLM leaderboard" — correct URL not chased).
- Qodo GPT-5 PR-benchmark numbers, Augment SWE-bench Pro rival %s, Snyk VulnBench 2.0 per-config scores, WarpBench chart Ns, Factory Legacy-Bench full 12-combo table, CursorBench task N: **pages opened, numbers in charts/tables beyond extracted text** — classified as leads for verify lane, not errors. No number inferred for any of them.
- Tencent articles path `https://www.tencent.com/en-us/articles.html` → 404; Z.ai blog `https://z.ai/blog` → 404; Handshake `https://handshake.ai/blog` → 404. Bing/Google search engines not used via curl (refused historically per omp §7; captures lane owns search).
- Docs/Jules/Gemini CLI, OpenAI/Anthropic/Moonshot model-release deep-dives: index pages read only; a single-harness release table would be out of scope anyway. Flagged here so merge lane does not assume "Exhaustively cleared" for those vendors.

## (b) Search queries / APIs used (vendor-index method — do not repeat blindly)

Method per brief: fetch blog index / sitemap.xml / RSS and grep URLs+titles for `benchmark|bench|vs|compar|harness|claude-code|codex|cursor|copilot|gemini|opencode|aider|agent`. No search engine used via curl.

Batch 1 (`work/D3/jobs1.json`, python `fetch_idx.py`): composio.dev/sitemap.xml + /content + /bench/compare/harnesses; render.com/blog (+sitemap); augmentcode.com/blog + sitemap + rss; factory.ai/news (→factory.com) + sitemap + /blog; warp.dev/blog + sitemap; ampcode.com/news (→/chronicle) + sourcegraph.com/blog + sitemap; cursor.com/blog + sitemap; qodo.ai/blog + sitemap; sonarsource.com/blog + sitemap; builder.io/blog + sitemap; kilo.ai/blog + kilocode.ai/blog + kilo sitemap; cline.bot/blog + sitemap; zed.dev/blog + sitemap (+ /compare later); blog.jetbrains.com/ai + sitemap.
Batch 2 (`jobs2.json`): endorlabs.com/blog (→/learn) + sitemap; snyk.io/blog + sitemap; veracode.com/blog + sitemap_index; backslash.security/blog; apiiro.com/blog + sitemap; gitclear.com/blog + sitemap; linearb.io/blog; faros.ai/blog; getdx.com/blog; uplevel.com/blog; jellyfish.co/blog; openrouter.ai/blog + sitemap; vercel.com/blog; replit.com/blog; lovable.dev/blog; bolt.new/blog; stackoverflow.blog; blog.google (→innovation-and-ai), openai.com/news, anthropic.com/news, moonshot.ai/blog, z.ai/blog, minimax.io/news, deepseek.com, qwenlm.github.io/blog; thoughtworks.com/insights/blog; epoch.ai/blog (→/latest); snorkel.ai/blog; scale.com/blog; turing.com/blog; handshake.ai/blog; toloka.ai/blog; imec-int.com/en/articles|blog + sitemap.
Batch 3 (`jobs3.json`): developers.googleblog.com search `Gemini CLI benchmark`; together.ai/blog; fireworks.ai/blog; groq.com/blog; cerebras.ai/blog; nebius.com/blog; x.ai/news (→spacexsi.com/news); mistral.ai/news; alibabacloud.com/blog; trae.ai; tencent.com/en-us/articles.html; baidu.com; cursor.com/cursorbench + /evals; jetbrains.com/ai (→/air/); composio bench pages; render benchmark post; warp factories/benchmarks.
Deep-reads (curl raw HTML, `readpage.py`/`read2.py`): ~35 posts listed in entries above. Raw index dumps saved under `work/D3/raw/` (scratch, not deliverable).
Captures read: `captures/q01.txt` + `captures/INDEX.txt` (built-in browser capture). Re-checked `captures/` at end of lane — see final note in file history (entries above cite q01 only; any later captures are for merge lane).

### Composio — Pi vs Claude Code / Hermes vs Claude Code posts (same 30-task boards, recapped)
- URLs: https://composio.dev/content/pi-agent-vs-claude-code (Sep 4, 2026); https://composio.dev/content/hermes-agent-vs-claude-code (Oct 1, 2026); https://composio.dev/content/pi-vs-omp (known).
- Raw lines: Pi-vs-Claude table "Harness (DeepSeek V4 Flash, hard 30 set) ... Claude Code 16/30 (53.3%) 122.7s 741,659 $3.12 $0.195 / Pi 20/30 (66.7%) 132.2s 558,885 $0.56 $0.028"; Hermes post: "The same model produced pass rates from 68% to 88%." across eight harnesses (Kimi K3 board recap).
- Status: **update to known** (recaps of known Composio 30-task runs; no new task set). How read: curl raw HTML; confidence high.

### Backslash Security — AI agent security vs AI-SPM (explainer, no harness trial)
- URL: https://www.backslash.security/blog/ai-agent-security-vs-ai-spm/ (Dec 10, 2026). Market explainer; survey-style lines "79% of participating organizations reported little or no visibility into their agentic AI inventory" / "credential-related risks in 60% of the environments we assessed". No agent-vs-agent coding trial.
- Status: **new, out-of-scope (security-tool explainer)**; how read: curl raw HTML; confidence high.

### Capture q02 (built-in browser capture) — harness leaderboard query
- Source: captures/q02.txt (Google "harness leaderboard coding agents", built-in browser capture; INDEX.txt: p1:9, p2:10, no wall). No new vendor primary source beyond q01 set at first read; merge lane to cross-check vendor names (TestDino/benchgen leads already noted from q01). Captures re-checked 2026-12-23 ~03:05 at lane end: q01 (p1+p2) and q02 (p1+p2) present, no walls.
