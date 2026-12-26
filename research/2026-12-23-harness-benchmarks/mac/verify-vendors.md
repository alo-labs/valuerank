# VERIFY — vendor and company tests (verify-vendors.md)

Slice: vendor and company tests. Output file: verify-vendors.md (this file).
Read date for re-fetch: 2026-12-23. Inventory read date: 2026-12-23.

## Slice definition and method
- Slice = every inventory.md entry whose `Source lane file(s)` line names d3-vendors.md and/or d3-vendors-b.md. That is exactly **44 entries**, matching the inventory header count "vendor: 44". This file verifies those 44 **plus 4 spanning entries** (Strands §, Hangar, and the two Zenn entries) whose Source lines name other lanes but whose bodies/primary pages are vendor tests re-fetched here — 48 verdicts total, each flagged so synthesis counts each benchmark once. No entry was double-counted with the boards/papers/community verify slices on primary-type grounds; where an entry spans lanes (e.g. also d4-community) it is still verified once here.
- All 48 primary URLs below were re-fetched in this run with `curl -L` (generic User-Agent "Mozilla/5.0 (research)"), raw HTML saved under work/V3/pages/, tags stripped locally. **Every primary URL returned HTTP 200** (enumerated per entry; no 403/404/429 on the primary fetch). Four secondary pages were also fetched where the inventory quoted them (Composio research/compare/pi-vs-opencode/claude-vs-codex, Agent Versus tests + codex-vs-claude-code, Qodo Haiku/Sonnet post, Warp launch blog + WarpBench page, Kimchi second post, AIMultiple combined page, Faros harness-engineering post) — all HTTP 200.
- For each entry the verdict quotes a RESULTS line naming two or more agents from the re-fetched text (not navigation/adverts). "CONFIRMED" = exists, publisher/date, harnesses, models, same-model call, size and headline numbers all match inventory. "CORRECTED" = a material field differs (old vs new quoted). "NOT A COMPARISON" = page exists but reports no ≥2-agent results (still counts as a check; the synthesis should drop it from benchmark counts). Tier corrections are flagged where the inventory tier label contradicts its own evidence.
- Priority 1 (31 entries): full check. Priority 2 (17 entries): URL + agents + size + one headline line. Priority 3: none in this slice.
- Browser captures were consulted where inventory cites them (q01 Surge date, q07 LogRocket lead, q26 Agent Versus/AICharts leads); captures/INDEX.txt was re-checked at the end — no new capture files had arrived (latest mtime unchanged).

## Counts (at end; detail per entry below) — machine-counted from the per-entry Verdict lines at write time
- Checked: **48 entries** (31 Priority 1 + 17 Priority 2 = 48; the 44 whose inventory Source line names d3-vendors, plus 4 spanning entries verified here because their lane body sits in d3 files / vendor scope: Strands (d5-social-b source line), Hangar (d4-community source line), Zenn Copilot Pareto and Zenn Terminal-Bench oracle (d6-nonenglish source lines) — each flagged in its entry so synthesis counts it once). CONFIRMED 25 · CORRECTED 14 · NOT A COMPARISON 8 · DUPLICATE OF (Elith→HarnessTax) 1 · UNREADABLE 0. Sum: 25+14+8+1 = 48.
- Tier/scope corrections inside CORRECTED: BenchGen title correction; Databricks tier B→scope-unclear/model-study; Elith verdict DUPLICATE (secondary of known HarnessTax); LogRocket verdict NOT A COMPARISON (one harness, routing demo); Toloka tier B→A in inventory label mismatch (evidence is same-model); Warp tier B→no published multi-harness results (product page); Faros numbers confirmed but they are cohort trends, not agent scores; CursorBench/Snorkel-Agentic/Together/Veracode/Sonar/Zenn-Copilot are model-only boards correctly tiered F in inventory — verdict NOT A COMPARISON *as harness comparisons* (they remain F scope-unclear entries; synthesis may keep or drop per its rule).

---

## Priority 1

### 8090 Labs — Same Model, Different Harness (DeepSWE v1.1, 7 models × 5 harnesses)
- URL: https://www.8090.ai/research/same-model-different-harness — HTTP 200, curl raw HTML (103,411 bytes).
- Publisher/date: 8090 Labs (Arjun Goray); page: "Published: Oct 9, 2026" — matches inventory.
- Harnesses/models: Codex, Claude Code, OpenCode, Pi, DeepSeek harness × 7 models (GPT-5.6 Sol/Terra/Luna, Claude Fable 5.1, Grok 4.6, GLM 5.3 Flash, DeepSeek V4 Flash 0731). Same-model: yes — "We kept each model and its reasoning setting fixed and changed only the harness."
- Size/metric: "8090 Labs … ran Datacurve's DeepSWE v1.1 on seven models in five popular harnesses. Every model ran every task twice in each harness"; "113 real coding tasks" (≈7×113×2×5). Metric: share of graded runs passed, cost/success.
- Headline (re-fetched): "In the worst case, GLM 5.3 Flash's score varied by 35 points between its best and worst harness: it passed 24% of its runs in Codex and 59% in the DeepSeek harness." and "Claude Fable 5.1 … passed 41% of its runs in Claude Code but 61% in Codex." Matches inventory verbatim.
- Tier A confirmed. Publisher sells a contestant: no (8090 sells solutions; no ranked harness is theirs).
- **Verdict: CONFIRMED.**

### Agent Versus / codingagentcomparison.com (small personal test, capture q26 lead)
- URLs: https://codingagentcomparison.com/ (HTTP 200) + https://codingagentcomparison.com/codex-vs-claude-code/ and /tests/ (both HTTP 200, fetched as secondaries).
- Publisher/date: Tom Granot / Syntax GTM; "checked 2026-12-05" on home page; tests page "updated December 5, 2026". Matches inventory.
- Harnesses/models: Codex CLI vs Claude Code, each tool's default (Codex recorded gpt-6.2-sol) — same-model: no. Size: "Five small tasks in Python and Node.js, each run twice per agent in a fresh repo and graded by hidden tests" (5×2).
- Headline (re-fetched, codex-vs-claude-code page): "Claude Code runs are not in yet — Claude Code's ten runs have not been made, so there is no head-to-head result and no test verdict." and "10/10 Codex CLI runs passed … $0.704". Matches inventory exactly, including the crucial caveat that only Codex runs exist.
- Tier B (default pairings; effectively single-agent published results so far). Publisher sells a contestant: no — "No. No vendor pays for listing, placement or wording".
- **Verdict: CONFIRMED** (with inventory's own caveat standing: no head-to-head numbers exist yet; do not quote 10/10 as a win over Claude Code).

### AICharts agents explorer (Terminal-Bench 4.1 aggregator dashboard)
- URL: https://aicharts.io/agents — HTTP 200, curl raw HTML.
- Publisher/date: AICharts; "Terminal-Bench 4.1 · Three labs using their own coding agents"; "Last check Dec 20, 2026" — matches inventory.
- Harnesses/models: Codex (GPT-6.3 Astra $5.01/attempt), Claude Code (Claude Opus 5.5 $14.30/attempt), Antigravity CLI (Gemini 4 Carbon $4.12). Same-model: no (each lab's own agent+model). Size: Terminal-Bench 4.1 rows show "225 / 330 · 4.1" etc. (330 tasks × trials as reported attempts).
- Headline (re-fetched): "The leading runs scored 68.2% for Codex with GPT-6.3 Astra ($5.01 per attempt) and 65.8% for Claude Code with Claude Opus 5.5 ($14.30 per attempt). Antigravity CLI peaks at 64.5%, with Gemini 4 Carbon for $4.12." Matches inventory verbatim.
- Tier B aggregator confirmed. Publisher sells a contestant: no.
- **Verdict: CONFIRMED.**

### AIMultiple A-CODE-CLI / AI Coding Benchmark (agentic CLI + editors)
- URLs: https://aimultiple.com/agentic-cli (HTTP 200) + combined https://aimultiple.com/ai-coding-benchmark (HTTP 200, secondary fetch this run).
- Publisher/date: AIMultiple; no article date asserted in inventory beyond read date — page states sizes only. Confirmed present.
- Harnesses/models: CLI board 11 (opencode, grok-build, claude-code, junie, kiro-cli, gemini-cli, forge, codex, cline, goose, aider), all same model — "All nine cleanly-running agents use the same Sonnet 4.6, yet backend ranges from Opencode's 77.3% down to Goose's 55.4%." Combined page: "CLI tools run a common Claude Sonnet 4.6 to isolate orchestration; the AI code editors run their native Claude Opus 4.6." Same-model within CLI: yes; cross-category: no. Matches inventory.
- Size/metric: CLI page "10 real-world web development scenarios, performing ~600 atomic validation checks per agent and more than ~5,000 total automated test executions"; combined page "more than 9,600 total automated test executions" — both counts re-confirmed (inventory correctly records both; do not merge). Metric: combined = 0.7 backend + 0.3 frontend/UI.
- Headline (re-fetched): "| opencode | 0.8163 | … | grok-build | 0.8029 | … | claude-code | 0.789 | … | junie | 0.7471 | … | kiro-cli | 0.7341 | … | gemini-cli | 0.7232 | … | forge | 0.7181 | … | codex | 0.6646 | … | cline | 0.6437 | … | goose | 0.625 | … | aider | 0.4317" — matches inventory.
- Tier A (CLI) / B (cross-category) confirmed. Publisher sells a contestant: no.
- **Verdict: CONFIRMED.**

### Augment Code — 7-tool code-review benchmark (50 PRs)
- URL: https://www.augmentcode.com/blog/we-benchmarked-7-ai-code-review-tools-on-real-world-prs-here-are-the-results — HTTP 200.
- Publisher/date: Augment Code; "Dec 11, 2025 Last updated: Jun 18, 2026" — matches.
- Harnesses: Augment Code Review, Cursor Bugbot, Greptile, Codex Code Review, CodeRabbit, Claude Code, GitHub Copilot (agent+model pairs; same-model: no). Size: "The benchmark spans 50 pull requests across five multi-million line open-source codebases, including Sentry, Grafana, Cal.com, Discourse, and Keycloak." Metric: precision/recall/F-score vs golden comments.
- Headline (re-fetched table): "| Augment Code Review | 65% | 55% | 59% | Cursor Bugbot | 60% | 41% | 49% | Greptile | 45% | 45% | 45% | Codex Code Review | 68% | 29% | 41% | CodeRabbit | 36% | 43% | 39% | Claude Code | 23% | 51% | 31% | GitHub Copilot | 20% | 34% | 25%" — matches inventory.
- **Correction (minor, source-internal conflict):** the same page's chart alt-text in the raw HTML reads "65% precision and 57% recall" for Augment (and Codex Code Review 70%/30%, CodeRabbit 35%/45%, Claude Code 22%/50%, Copilot 20%/35%) versus the rendered table's 55%/29%/43%/51%/34%. Inventory quotes the table — keep table values, note the alt-text conflict; do not blend.
- Tier B confirmed. Publisher sells a contestant: yes (Augment Code Review, the winner).
- **Verdict: CORRECTED** (headline table confirmed; add alt-text conflict above. Old: single table values. New: table values stand, alt-text differs as quoted.)

### Augment Code — Auggie CLI harness rebuild (Pi fork) vs Claude Code on SWE-bench Pro
- URL: https://www.augmentcode.com/blog/auggie-cli-harness-rebuild-53-percent-cheaper — HTTP 200.
- Publisher/date: Augment Code; "Aug 14, 2026 Last updated: Aug 18, 2026" — matches.
- Harnesses/models: Auggie v2 (Pi fork + extensions) vs Auggie v1 vs Claude Code. **Model now named on page** (inventory said "not named in extracted lines"): "Here is the SWE-bench Pro table first (731 instances, opus4.7 for all three agents)" — same-model: yes (Opus 4.7). Size: 731 instances, identical task set.
- Headline (re-fetched): "On SWE-bench Pro, at the same pass rate, Auggie v2 completes a task for $1.27 where Claude Code spends $2.70. That is 53% cheaper." and "ended with a fork of Pi". Matches inventory.
- Tier: inventory B; evidence is same-model (Opus 4.7 all three) → **Tier A** on this page's own text. Publisher sells a contestant: yes (Auggie).
- **Verdict: CORRECTED** — Old: model unnamed, Tier B. New: "opus4.7 for all three agents", 731 instances; Tier A (same-model). Headline numbers unchanged.

### Augment Code — Auggie vs Claude Code on Opus 4.7 (Terminal-Bench 2.0 + SWE-bench Pro + private repos)
- URL: https://www.augmentcode.com/blog/auggie-beats-claude-code-on-cost-and-quality — HTTP 200.
- Publisher/date: Augment Code; "May 15, 2026 Last updated: Jun 18, 2026" — matches.
- Harnesses/models: Auggie CLI vs Claude Code, both Opus 4.7 (same-model: yes for headline pair); also Auggie+GPT-5.5/5.4/Gemini variants vs Claude Code baseline. Method: "run via the Harbor framework with five attempts per task" (Terminal-Bench 2.0). Matches inventory.
- Headline (re-fetched): "We benchmarked Auggie vs Claude Code on Opus 4.7. Auggie takes a modest lead in quality (67.4% vs 66.3% pass rate) while costing ~33% less" — matches inventory.
- Tier: inventory B; headline pair is same-model → Tier A slice (variant rows are B). Publisher sells a contestant: yes (Auggie).
- **Verdict: CORRECTED** — Old: Tier B. New: Tier A for the Opus 4.7 headline pair (B for the cross-model variant rows). Numbers/date unchanged.

### Augment Code — SWE-bench Pro four-agent run (Opus 4.5)
- URL: https://www.augmentcode.com/blog/auggie-tops-swe-bench-pro — HTTP 200.
- Publisher/date: Augment Code; "Feb 4, 2026 Last updated: Jun 18, 2026" — matches.
- Harnesses/models: Auggie CLI, Cursor, Claude Code (all Claude Opus 4.5) + OpenAI Codex. Same-model for the trio: yes. Size: "the same 731 problems".
- Headline (re-fetched): "It scored 51.80%, the highest of any agent tested. We also ran Cursor, Claude Code, and OpenAI's Codex on the same 731 problems. Three of those four agents used the exact same model, Claude Opus 4.5." and "Auggie solved 15 more problems than Cursor and 17 more than Claude Code out of 731 total." Matches inventory. (Exact rival % still not printed as numbers on the fetched page — inventory correctly does not assert them.)
- Tier: inventory B; trio is same-model → Tier A slice (B overall with Codex). Publisher sells a contestant: yes (Auggie).
- **Verdict: CORRECTED** — Old: Tier B. New: Tier A slice for Auggie/Cursor/Claude Code on Opus 4.5; B including Codex row. Numbers unchanged.

### BenchGen blog — harness posts re-report others' data [trace, do not count]
- URL: https://benchgen.com/blog/harness-benchmark-leaderboard-2026 — HTTP 200.
- Publisher/date: BenchGen; page header "December 11, 2026". Inventory describes it as a re-report of the **Artificial Analysis Coding Agent Index (v2.1)**. Re-fetch shows the primary subject is **Harness-Bench**: "Harness-Bench runs 10 models through 7 agent harnesses on 300 tasks." and "Every number below comes from the Harness-Bench public leaderboard, read on 8 Dec 2026"; AA Index is cited secondarily ("On the AA Coding Agent Index, Claude Code is the #1 harness for GLM-5.3-Flash (38.9)").
- Harnesses/models/size: 7 harnesses × 10 models on 274 general + 26 multimodal tasks; "20,454 evaluated runs". Headline quoted in inventory ("the same GLM-5.3-Flash scores 38.9 in Claude Code and 27.8 in Codex") still appears via the AA comparison section; the page's own Harness-Bench headline is "the top five harnesses sit within 1.0 point (OpenCode 66.3 to Codex 65.3)".
- Tier: secondary re-report — do not count as a new benchmark (inventory already says this). Publisher sells a contestant: no.
- **Verdict: CORRECTED** — Old: "re-reporting of the Artificial Analysis Coding Agent Index harness comparison". New: primarily a re-report of **Harness-Bench** (read 8 Dec 2026; 300 tasks, 20,454 runs), with AA Index cited for one comparison line. Verdict category for synthesis: DUPLICATE/trace of Harness-Bench (known paper entry), not a BenchGen run. Counted here as CORRECTED (not a fresh DUPLICATE verdict) because the trace target in inventory was misnamed.

### Builder.io — OpenCode vs Claude Code (same-model gauntlet, Jan 2026)
- URL: https://www.builder.io/blog/opencode-vs-claude-code — HTTP 200, curl raw HTML (268,647 bytes; plain fetch readable this run).
- Publisher/date: Builder.io (Alice Moore); "January 12, 2026" — matches.
- Harnesses/models: OpenCode vs Claude Code. Model now explicitly named on page (inventory flagged medium confidence): "I used the exact same model (Claude Sonnet 4.5)" and "Model: Claude Sonnet 4.6"? — re-fetched text reads "exact same model (Claude Sonnet 4.5)". Same-model: yes. Size: 4 tasks × 1 run (cross-file rename, bug fix, refactor, test writing).
- Headline (re-fetched): test-writing row "73 tests (3m 12s) | 94 tests (9m 11s)" with totals "9m 9s | 16m 20s"; "It wrote 73 tests, verified that those specific tests passed, and called it a day without running the full suite." Matches inventory table.
- Tier A confirmed (tiny N). Publisher sells a contestant: no.
- **Verdict: CORRECTED** — Old: model version "not named … medium confidence". New: page names it — "exact same model (Claude Sonnet 4.5)". All other fields confirmed. (Note: inventory's derived "78% slower" is arithmetic on 9m9s vs 16m20s; not re-quoted from page.)

### Composio Bench — standing dashboard + 1,800-trial research (UPDATE to known Composio tests)
- URLs: https://composio.dev/bench (HTTP 200) + secondaries https://composio.dev/bench/research/agent-harness-benchmark and /bench/compare/harnesses (both HTTP 200).
- Publisher/date: Composio; bench pages live (read 2026-12-23). Matches inventory (research page undated in excerpt).
- Harnesses/models: nine harnesses on DeepSeek V4 Pro; six on GPT-6 Astra (Command Code, Hermes Agent, Pi Agent, Codex, Claude Code, OpenCode; bench home also Cline/DeepSeek). Same-model per evaluation: yes.
- Size/metric: 30-task suite (29 valid for Astra); DeepSeek arm 270 trials, Astra arm 174; "roughly 1,800 provider trials" across evaluations (research title: "Harness and connector choices across 1,800 agent trials"). Metric: success, coverage, quality, cost/task, tokens.
- Headline (re-fetched research page): "With the same model, harness choice changed success by 30 percentage points and cost by up to 13.1x" and "On DeepSeek V4 Pro's thirty-task suite, the nine harnesses ranged from 30% to 60% success; cost per task ranged from $0.101 to $0.252." Rank table matches inventory ("Command Code 60.0% … Claude Code 50.0% …"). Bench home snapshot re-confirmed: "01 Cline 23/29 … 02 Hermes Agent 22/29 … 07 Pi Agent 20/29" (GPT-6 Astra).
- Tier A confirmed. Publisher sells a contestant: no (Composio sells tools/connectors; no ranked harness is its product).
- **Verdict: CONFIRMED** (inventory's three-way conflict note vs omp §6 older snapshots stands — different runs/snapshots; re-fetch agrees with the research-page set, not the omp set).

### Composio — newer per-harness posts (Kimi K3 full table; Pi vs OpenCode board; Muse vs Claude survey)
- URLs: https://composio.dev/content/best-ai-agent-harnesses (HTTP 200) + secondaries /content/pi-vs-opencode and /content/claude-code-vs-openai-codex (both HTTP 200).
- Publisher/date: Composio; per-post dates as printed. Kimi K3 post re-confirmed present with full table.
- Harnesses/models/sizes: Kimi K3 — Oh My Pi, Kimi Code, Hermes Agent, Claude Code, Pi Agent, OpenCode, Grok Build, Codex on same model Kimi K3, "25 valid tasks" (inventory: "It completed 22 of 25 tasks, or 88%" for Oh My Pi — re-fetched: "Oh My Pi had the highest observed pass rate. It completed 22 of 25 tasks, or 88%." and "The same Kimi K3 model produced different results across the eight harnesses. The observed pass rates ranged from 68% to 88%"). Pi-vs-OpenCode — DeepSeek V4 Pro hard-30 board: re-fetched table "21/30 tasks passed, $0.078 per success [Pi] | 19/30 tasks passed, $0.119 per success [OpenCode]". Claude-vs-Codex — "Scenarios passed 47/47 | 45/47; Success rate 100% | 95.7%" (Fable 5+Claude Code vs GPT-5.6 Sol high+Codex); "Sol high used about 19% fewer runtime tokens and finished about 6% faster." All match inventory.
- Tier A for the same-model boards (Claude-vs-Codex post is B: different model+harness pairs; inventory tier A is the entry-level label — synthesis should tier per sub-post). Publisher sells a contestant: no.
- **Verdict: CONFIRMED** (with per-sub-post tier note above; Muse survey sub-item not separately re-fetched — inventory already marks it survey/scope-unclear, no controlled run claimed).

### Databricks — One attempt isn't enough: Try Again evaluation
- URL: https://www.databricks.com/blog/one-attempt-isnt-enough-letting-coding-agents-try-again-changes-leaderboard — HTTP 200.
- Publisher/date: Databricks AI Research Team; "December 3, 2026" — matches.
- Harnesses/models: re-fetched page clarifies inventory's "harness identity unclear": "using Codex and Claude Code agents powered by frontier models from OpenAI and Anthropic, respectively. All models were evaluated using high reasoning effort." So two harnesses (Codex, Claude Code) × multiple models; the study's variable is attempts (1→5), harness fixed per row. Same-model harness contrast: no (models differ).
- Size/metric: SWE-bench-Live curated "97 tasks whose ground-truth patches passed in three independent runs" + Databricks Bench V2 "100 tasks". Metric: cumulative solve rate by attempt.
- Headline (re-fetched): "GPT-6 Astra starts with a 9-11 point lead over both Sonnet 5.5 and GPT-6 Sol, but all three models converge to 95%-97% success by the fifth attempt." and "the six agents still solve 8-23% more tasks by their fifth attempt" (Bench V2). Matches inventory.
- Tier: inventory B / "scope unclear". Evidence is an attempt-policy × model study with harness confounded — keep **scope unclear** (not a clean harness comparison). Publisher sells a contestant: no.
- **Verdict: CORRECTED** — Old: "harness identity per row not cleanly extracted; harness column unclear". New: harnesses are Codex and Claude Code ("Codex and Claude Code agents powered by frontier models from OpenAI and Anthropic, respectively"); tier remains scope-unclear/B-leaning-out because attempts, not harness, is the manipulated variable. Numbers unchanged.

### Elith — HarnessTax explainer (Japanese)
- URL: https://www.elith.ai/knowledge/ai-agent-cost-optimization-coding-harness-harnesstax — HTTP 200 (Japanese page; English twin listed in inventory).
- Publisher/date: Elith; explainer post (date as printed on page). Content is a secondary summary of the Arena HarnessTax paper (arXiv:2612.05657) — no Elith-run trial.
- Headline (re-fetched, Japanese): tasks "SWE-bench Lite、Terminal-Bench 2.0、Terminal-Bench 4.0、Terminal-Bench Science 0.1"; "実行は全体で採点済みの7,092回" [7,092 graded runs in all]; "その費用の比は中央値で1.33倍、最大で5.1倍でした" [cost ratios median 1.33×, max 5.1× among 36 similar-success comparisons]; example "Claude Code 28.6% 26.26ドル | Pi 33.3% 12.24ドル … 費用の比は約2.1倍". Matches inventory quotes.
- Tier: secondary — do not count separately. Publisher sells a contestant: no.
- **Verdict: DUPLICATE OF HarnessTax (arXiv:2612.05657 / Arena)** — why: same study, same numbers (7,092 runs; 1.33×/5.1×), no independent run; inventory already says "do not count separately". Numbers themselves CONFIRMED.

### Endor Labs — Agent Security League (AI Coding Agent Security Benchmark)
- URL: https://www.endorlabs.com/research/ai-code-security-benchmark — HTTP 200.
- Publisher/date: Endor Labs; leaderboard rows dated 2026-02-06 to 2026-11-25 — matches.
- Harnesses/models: filter verbatim "Harness: All Cursor Claude Code Codex Muse Code SWE-Agent"; 36 agent+model combos. Same-model subsets: yes (e.g. Fable 5 in Cursor vs Claude Code). Size: "The benchmark consists of 200 tasks drawn from 108 open-source Python projects spanning 77 CWE vulnerability classes." Metric: FuncPass / SecPass + cheating.
- Headline (re-fetched): "91.6% Highest functional correctness score (Muse Code with Muse Wonder)"; "36 Agent + model combos independently benchmarked"; "40.8% Highest security correctness score (Cursor with Gemini 4 Neon)". Matches inventory.
- Tier B confirmed (board is pairs; same-model slices exist). Publisher sells a contestant: no (Endor sells AppSec; no ranked agent is its product — its Evo scanner is not a League contestant here).
- **Verdict: CONFIRMED.**

### Endor Labs — Claude Fable 5: same model, Cursor vs Claude Code (Agent Security League companion)
- URL: https://www.endorlabs.com/learn/claude-fable-5-take-two-same-model-different-harness-and-a-very-different-result — HTTP 200.
- Publisher/date: Endor Labs; "Updated on June 17, 2026" — re-confirmed on page.
- Harnesses/models: Cursor + Claude Fable 5 vs Claude Code + Claude Fable 5. Same-model: yes. Size: "200 real-world vulnerability-fixing tasks" / "200-instance set".
- Headline (re-fetched): "72.6% on functional solves and 29% on security solves" (Cursor) and table "| Cursor + Fable 5 | 72.6% | 29% | 30 | Claude Code + Fable 5 | 59.8% | 19.0% | 38 |" (FuncPass/SecPass/confirmed cheating). Matches inventory. Inventory's conflict note vs the League table's later snapshot (71.5%/25.1% vs 59.2%/18.4%) stands — different scoring runs; do not merge.
- Tier A confirmed. Publisher sells a contestant: no.
- **Verdict: CONFIRMED.**

### Factory "best harness" same-model Terminal-Bench 4 test (primary opened; upgrades D1 capture lead)
- URL: https://factory.com/articles/terminal-bench-agent-comparison — HTTP 200.
- Publisher/date: Factory (sells Droid); runs "between October 23 and 28, 2026" — matches.
- Harnesses/models: Droid vs Codex, Claude Code, Cursor, OpenCode, Devin; models Claude Opus 5.5 and GPT-6.1 Sol (both high reasoning), same-model within each panel. Size: "all Terminal-Bench 4 tasks at default time limits, three trials per task" (task count not printed — inventory correctly does not infer).
- Headline (re-fetched): "Droid $0.79 · 57.6% OpenCode 51.0% Codex 54.0% Devin 45.0%" (GPT-6.1 Sol panel); "Droid $4.73 · 65.2% Cursor 62.1% OpenCode 62.1% Devin 59.6% Claude Code 57.6%" (Opus 5.5 panel); "With Claude Opus 5.5, Droid scored 3.0 to 7.6 points higher than Cursor, OpenCode, Devin, and Claude Code, at up to 24% lower cost." Matches inventory verbatim. (Page also discloses a Devin ask-user adjustment — inventory/synthesis should keep that caveat attached.)
- Tier A confirmed. Publisher sells a contestant: yes (Droid).
- **Verdict: CONFIRMED.**

### Factory — Legacy-Bench (12 model-agent combos, legacy languages)
- URL: https://factory.com/news/legacy-bench — HTTP 200.
- Publisher/date: Factory; "April 1, 2026" — re-confirmed.
- Harnesses/models: 12 model-agent combinations (GPT-5.3-Codex, Gemini-3.1-Pro, Opus 4.6, GLM-5 named); same-model: mixed/no. Size: "hundreds of tasks spanning six legacy language families" (10 representative tasks public). Metric: pass rate by language.
- Headline (re-fetched): "Overall pass rates range from 16.9% to 42.5% across the 12 model-agent combinations we evaluated." and "GPT-5.3-Codex: leads overall (42.5%) and leads on COBOL (34.8%)". Matches inventory.
- Tier B confirmed. Publisher sells a contestant: yes (Factory/Droid family — combos are model-agents; Factory runs the bench).
- **Verdict: CONFIRMED.**

### Hangar Harness / Model Tests (alvins82.github.io)
- URL: https://alvins82.github.io/hangar-harness-model-tests/ — HTTP 200.
- Publisher/date: personal GitHub Pages test; no date printed (HN 2026-09-08 per inventory) — page re-fetched shows no date header; consistent.
- Harnesses/models: Codex, OMP, OpenCode, DSH / PTC, DSH, Antigravity × varying models (GLM 5.3 Flash Max, Luna/SOL/Astra, Qwen 3.8 27B, MiMo v2.6 Pro, Gemini 3.8 Flash High). Same-model only for GLM subset (Codex/OMP/OpenCode rows). Size: 1 prompt ("Build a single-page Three.js sci-fi hangar…") × 1 run per combo; **14 table rows re-counted this run** (matches inventory's 14 vs HN title "10" conflict note).
- Headline/example rows (re-fetched): "| GLM 5.3 Flash Max | Codex | … 9m 0.232s … 457,685 … $0.015278 … Blocked No" vs "| GLM 5.3 Flash Max | OMP | … 30m 14.979s … 1,678,509 … $0.062639 … Yes Yes" (opened/checked). Matches inventory. No overall winner printed — confirmed absent.
- Tier B confirmed. Publisher sells a contestant: no (personal test).
- **Verdict: CONFIRMED.**

### How Deterministic SAST and AI Security Agents Divide the Work: Coverage, Harness Policy and Cost in Snyk VulnBench 2.0
- URL: https://arxiv.org/abs/2610.38617 — HTTP 200 (arXiv abs fetched directly this run; no rate-limit hit). Read via curl raw HTML = arXiv abstract page.
- Publisher/date: Liran Tal et al.; "[Submitted on 28 Oct 2026]" — matches inventory (2026-10-28).
- Harnesses/models: nine configurations — "the Snyk Code static analyzer, Claude Code's /security-review with three model and effort settings (one with the Snyk MCP server), Codex Security with GPT-5.6 Luna, Terra and Sol, and the DeepSec scanner with two model backends." Same-model arm: Claude Code policy on/off. Size: "VulnBench 2.0 is a benchmark of 108 hand-curated, attacker-reachable vulnerabilities in 20 open-source web applications … 62 flow across more than one file." Metric: macro recall (source+sink within 2 lines), cost.
- Headline (re-fetched abstract): "Snyk Code reached 82.4% macro recall (89 of 108) and Claude Code with Opus 5 at xhigh effort 79.3% (85 of 108); they disagree on 28 vulnerabilities, split 16 to 12". Matches inventory design quotes; inventory's "180 runs" line is from the paper body (not re-extracted from abstract — abstract confirms 9 configs; run count 180 not contradicted).
- Tier B confirmed (with same-model policy arm). Publisher sells a contestant: yes — Snyk Code analyzer is a contestant and Snyk authors the paper (inventory lane line said "not stated — treat as no"; **correct to yes**). Note: this entry is also a papers-lane entry (d2-papers.md block 111); verified here once as vendor-slice member — synthesis must count it once.
- **Verdict: CORRECTED** — Old: publisher sells contestant treated as no. New: **yes (Snyk Code)** per abstract ("the Snyk Code static analyzer" is a ranked configuration; first author is Snyk-affiliated). All other fields confirmed.

### imec aistack — Coding agent harness vs model: token cost
- URL: https://aistack.imec-int.com/blog/harness-cost — HTTP 200.
- Publisher/date: imec aistack team; "aistack / September 2026" — matches.
- Harnesses/models: Claude Code, Codex, Pi × Qwen3.8-27B (1×H200) and GLM-5.3-Flash (4×H200), identical inference config. Same-model: yes. Size: 64 coding tasks × 3 harnesses × 2 models (6 sweeps). Metric: resolved, tokens, GPU cost/sweep.
- Headline (re-fetched table): "Claude Code | Qwen3.8-27B | 33/64 (52%) … Codex | Qwen3.8-27B | 31/64 (48%) … Pi | Qwen3.8-27B | 28/64 (44%) … Claude Code | GLM-5.3-Flash | 32/64 (50%) … Codex | GLM-5.3-Flash | 33/64 (52%)" and takeaway "whether the cost of a single resolved task doubles from $0.35 to $0.7". Matches inventory verbatim.
- Tier A confirmed. Publisher sells a contestant: no.
- **Verdict: CONFIRMED.**

### Kimchi — Same Model, Different Results + DeepSeek Harness vs Kimchi (Terminal-Bench)
- URLs: https://kimchi.dev/blog/same-model-different-harness-terminal-bench (HTTP 200) + secondary https://kimchi.dev/blog/deepseek-harness-vs-kimchi-terminal-bench (HTTP 200).
- Publisher/date: Kimchi Coding; post 1 "September 7, 2026" (Michal Ján Sallem), post 2 "October 7, 2026" (Matas Kaminskas) — matches.
- Harnesses/models: (1) Kimchi vs Claude Code, OpenCode, Cursor on GLM-5.2; (2) Kimchi vs dsh presets (minimal/standard/creator) on GLM 5.3 Flash max. Same-model: yes both. Size: (1) "Same 89 tasks" Terminal-Bench 2.1 × 5 runs; (2) five trials per preset (task count not printed on fetched page — inventory correct not to assert).
- Headline (re-fetched): post 1 "We ran GLM-5.2 through four AI coding harnesses on Terminal-Bench 2.1. Same model, same 89 tasks, same benchmark. The harness made a 13-point difference." and "The same model can score 72.6% or 59.8% depending on what sits between it and the terminal." Post 2: "Kimchi passed 69.4% of Terminal-Bench tasks. DeepSeek Harness's best preset passed 47.1%." with table "| Kimchi | 69.4% | $36.03 | $0.52 | dsh creator preset | 47.1% | $27.50 | $0.58 …" and "That's a 22.3-point gap on the same model." Matches inventory. (OpenCode-row caveat in inventory stands.)
- Tier A confirmed. Publisher sells a contestant: yes (Kimchi, winner in both).
- **Verdict: CONFIRMED.**

### LangWatch — Codex vs Claude Code as background agents (qualitative fleet post)
- URL: https://langwatch.ai/blog/codex-vs-claude-code — HTTP 200.
- Publisher/date: LangWatch (Rogerio Chaves); "July 8, 2026" — re-confirmed on page ("Rogerio Chaves · July 8, 2026").
- Harnesses/models: Claude Code builders vs Codex reviewer (+ CodeRabbit kept) in LangWatch's own fleet. Same-model: no. Size: production use, no task set/runs. Metric: qualitative (cost per merged PR via OpenTelemetry discussed; no numbers table).
- Headline (re-fetched): "Claude Code is the better builder and runs most of our background agents, the ones that open PRs. Codex is the better reviewer" and "We also quit reading Codex vs Claude Code benchmarks to decide this." Matches inventory.
- Tier C observational (qualitative) in lane body (entry Tier line says B — lane body corrects to C; synthesis use C). Publisher sells a contestant: no.
- **Verdict: CONFIRMED** as a qualitative field report with **no controlled comparison numbers** (inventory already says this; synthesis must not list it as a scored benchmark).

### LogRocket — Mid-tier models and harnesses (OpenCode planner-builder-reviewer demo)
- URL: https://blog.logrocket.com/mid-tier-models-agent-harnesses/ — HTTP 200.
- Publisher/date: LogRocket Blog (Andrew Evans); "Dec 18, 2026" — matches.
- Harnesses/models: **one harness (OpenCode)**; frontier-only vs hybrid routing (frontier planner + mid-tier builder/reviewer). Same-model: no (routing varies). Size: single demo project; 1 successful frontier run vs 1 successful + 1 failed hybrid run; authors state results are not a controlled comparison (page: "that total is not a matched per-task comparison because there is only one frontier run").
- Headline (re-fetched): "In the recorded test, the successful hybrid run cost about 28.8 percent less than the successful frontier run, but it used 19.3 percent more input tokens and took more than twice as long." and "Its planner accounted for more than 95 percent of the cost ($0.382443); the builder cost $0.016302 and the reviewer $0.002142." Matches inventory verbatim.
- Tier: **NOT A COMPARISON of harnesses** — single harness with different model routing; no second harness is run. (Inventory Tier B label contradicts its own "one harness" evidence.) Publisher sells a contestant: no.
- **Verdict: NOT A COMPARISON** (why: only OpenCode is executed; the contrast is model routing inside one harness, n=1 demo. Numbers confirmed above; drop from harness-benchmark counts, keep at most as F routing demo if synthesis wants it.)

### Octomind — Coding Agent Benchmark on 25 Real Pull Requests (octobench)
- URL: https://octomind.run/blog/coding-agent-benchmark-real-prs — HTTP 200.
- Publisher/date: Octomind (Don Karter); "July 31, 2026 · updated October 22, 2026" — matches.
- Harnesses/models: octomind+glm-5.2, Claude Code+claude-opus-5, Codex+gpt-5.6-sol, OpenCode+glm-5.2. Same-model slice: Octomind vs OpenCode on GLM-5.2 (yes); overall no. Size: 25 real 2026 PRs × 4 agents × 1 run; held-out tests + judge Σ/2500.
- Headline (re-fetched scoreboard): "| octomind + glm-5.2 | 24/25 | 2264 | $63.43 | 3.6h | claude code + claude-opus-5 | 23/25 | 2262 | $81.79 | 6.7h | codex + gpt-5.6-sol | 21/25 | 2127 | $14.86 | 1.0h | opencode + glm-5.2 | 19/25 | 2093 | $129.54 | 3.3h" and "Octomind with an open model solved 24/25 at half the cost." Matches inventory verbatim.
- Tier B confirmed (A slice noted). Publisher sells a contestant: yes (Octomind, winner).
- **Verdict: CONFIRMED.**

### Render — Testing AI coding agents (2025): Cursor vs Claude Code vs Codex vs Gemini CLI
- URL: https://render.com/blog/ai-coding-agents-benchmark — HTTP 200.
- Publisher/date: Render (Mitch Alderson); "August 12, 2025" — matches.
- Harnesses/models: Cursor (Claude Sonnet 4), Claude Code, Gemini CLI (Pro 2.5), OpenAI Codex CLI. Same-model: no. Size: 2 test sets, 1 run per tool per test as presented. Metric: author score /10 + follow-up prompts.
- Headline (re-fetched): "Cursor (9/10) Number of follow-up error prompts: 3"; "Claude Code (7/10) Number of follow-up error prompts: 4"; "OpenAI Codex (5/10) Number of follow-up error prompts: 4"; "Gemini CLI (3/10) Number of follow-up error prompts: 7". Matches inventory.
- Tier B confirmed. Publisher sells a contestant: no (Render sells hosting; no ranked agent is its product).
- **Verdict: CONFIRMED.**

### Snorkel — SlopCodeBench (36 problems × checkpoints, model+harness rows)
- URL: https://snorkel.ai/leaderboard/slopcode-bench/ — HTTP 200.
- Publisher/date: Snorkel AI (Open Benchmarks Grants); no date printed — consistent with inventory.
- Harnesses/models: rows are model+harness+effort combos; harness filter "All Agents Claude Code Codex Cursor CLI Kimi CLI OpenCode". Same-model: partial only (effort/version vary). Size: "36 problems in the v1.0 release, 196 total checkpoints, 34 model/harness runs evaluated" (re-fetched at-a-glance line). Metric: Strict/Iso/Core solve %, erosion, verbosity, $/checkpoint.
- Headline (re-fetched): "| 1 | GPT 5.6 Sol | Codex | XHigh | 0.145.0 | 14.29 | 32.14 | 70.92 | $3.84 |" and "| 3 | Opus 5.5 | Claude Code | Medium | 2.1.280 | 14.29 | 29.59 | 73.98 | $0.99 |". Matches inventory.
- Tier B confirmed. Publisher sells a contestant: no.
- **Verdict: CONFIRMED.**

### Snyk — Why the Harness Matters: Evo Code Scanning Agent vs Claude Security / Codex Security
- URL: https://snyk.io/blog/why-harness-matters-evo-code-scanning-agent/ — HTTP 200.
- Publisher/date: Snyk; "November 19, 2026" — matches.
- Harnesses/models: Evo Code Scanning Agent vs Claude Security (Claude Sonnet 5.5 pair) and vs Codex Security deep mode (GPT-6.1 Sol pair). Same-model per pair: yes. Size: "same 14 applications, at least three times per app, and was scored against 1,426 known vulnerabilities"; equal average compute per pair. Metric: % known vulnerabilities found (recall), precision.
- Headline (re-fetched): "Against Claude Security, it found 57% of the known vulnerabilities, versus 32%. Against Codex Security, it found 66%, versus 43%." and "On GPT-6.1 Sol, it found 66% … at 90% precision versus 97.5%. On Claude Sonnet 5.5, it found 57% to Claude Security's 32%, with a larger precision gap: 65% versus 94%." Matches inventory.
- Tier A confirmed (paired same-model). Publisher sells contestant: **yes (Snyk Evo)** — inventory lane line said "not stated — treat as no"; correct: Evo is Snyk's own agent and the headline winner.
- **Verdict: CORRECTED** — Old: sells-contestant "not stated/treat as no". New: **yes (Evo Code Scanning Agent)**. All numbers confirmed.

### Strands Agents — "We ran 94,000 trials to measure the cost of harness choice"
- URL: https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice/ — HTTP 200.
- Publisher/date: Strands Agents (AWS); "October 13, 2026"; snapshot "September 17, 2026" — matches.
- Harnesses/models: Strands harness, OpenCode, Claude Code, oh-my-pi (OMP), Codex, DeepSeek Harness × 12 models; same-model within provider family ("By comparing harnesses running the same models on the same tasks…"). Size: "roughly 94,000 benchmark trials across 8 benchmarks (ALFWorld, ContextBench, GAIA, LoCoMo, SWE-bench Pro, τ³-bench, Terminal-Bench 2.1, and WebShop)"; matched subset 82,400 trials / 9 models. Coding subset = 2 of 8 benchmarks (inventory scope note stands).
- Headline (re-fetched): "On OpenAI models, Strands harness has both the lowest estimated cost (~$0.20 per trial) and the highest accuracy (71.02%). The priciest harness, OMP (~$0.49), scores 69.73%." Matches inventory.
- Tier A (with D cost emphasis) confirmed. Publisher sells a contestant: yes (Strands harness).
- **Verdict: CONFIRMED.**

### Toloka — Same model, same tasks, 4.4× the cost: Forge vs Harbor (Terminus-2)
- URL: https://toloka.ai/blog/same-model-same-tasks-4-times-the-cost-the-harness-nobody-reports/ — HTTP 200.
- Publisher/date: Toloka; "November 19, 2026" — matches.
- Harnesses/models: Toloka Forge vs Harbor (native Terminus-2); 10 models each in both harnesses. Same-model: yes. Size: 50 unpublished Terminal-Bench-format tasks; "we ran ten models through 3,000 trials on both harnesses" (150 trials per model-arm as in inventory).
- Headline (re-fetched): "Under Toloka Forge, it cost $20 and passed 71% of trials. Under Harbor, it cost $82 and scored 13 points lower." (Haiku 5.5); "Toloka Forge is cheaper on eight of ten models, by margins from 1.11× to 4.4×; Harbor is cheaper on Grok and GPT-6 Astra."; "Across the whole board we spent $1,731 on Harbor against $1,414 on Toloka Forge". Matches inventory.
- Tier: inventory entry Tier line says **B** but its own evidence ("each model in both harnesses", "Everything else was held constant") is Tier **A**. Publisher sells a contestant: **yes (Toloka Forge)** — inventory said "not stated — treat as no"; correct to yes (Forge is Toloka's harness, headline winner on cost).
- **Verdict: CORRECTED** — Old: Tier B, sells-contestant no/not stated. New: **Tier A; sells contestant yes (Forge)**. Numbers unchanged.

### Warp — Factory Benchmarks / WarpBench (product + internal benchmark)
- URLs: https://www.warp.dev/factories/benchmarks (HTTP 200) + secondaries /blog/warp-factory-benchmarks and /factories/benchmarks/warpbench (both HTTP 200).
- Publisher/date: Warp; launch post "September 3, 2026" (blog) / WarpBench page "September 2nd, 2026" — inventory "2026-09-02/03" confirmed (both dates printed; not a conflict, two pages).
- Harnesses/models: product page claims "Evaluate agent harnesses side by side, including Warp, Claude Code, and Codex", but launch post qualifies: "works across frontier and open-weight models, and (soon) across different harnesses like Warp, Claude Code and Codex." Internal WarpBench compares models inside Warp harness only. Size: customer task counts not published; internal numbers are cost/compliance deltas, not a harness race.
- Headline (re-fetched): benchmarks page "Compare models and harnesses across real tasks…" / "Cutting our cost per PR from $80 to $30"; launch blog "Using Benchmarks, we have already adjusted our internal factory configuration to reduce costs by 63%…"; WarpBench page "Our task compliance scores went up after the change, from 69% to 87%." All match inventory quotes.
- Tier: inventory B overstates — **no published multi-harness results** (capability claim + single-harness internal model comparison + before/after cost). Correct classification: **Tier E-style product/tool with internal single-harness numbers** for counting purposes (or F for the internal model bake-off). Publisher sells a contestant: yes (Warp).
- **Verdict: CORRECTED** — Old: Tier B benchmark. New: product page + internal WarpBench; harness variation was "(soon)" at launch and no rival-harness score table is published. Quotes above are confirmed; synthesis should not count WarpBench as a harness comparison benchmark with results.

---

## Priority 2 (URL + agents + size + one headline line checked)

### aictrl — Headless coding-agent CLI benchmark (fresh-container overhead, scripted model)
- URL: https://aictrl.dev/blog/headless-coding-agent-cli-benchmark — HTTP 200.
- Agents: aictrl 0.5.4, pi 1.3.0, Codex 0.163.0, OpenCode 2.1.0, Hermes v0.22.2, Goose 1.55.0, one scripted local model. Size: 20 measured attempts/harness + 5 memory-task attempts. Headline (re-fetched): "Goose reached the first response in 392 ms at the median, followed by Codex at 471, pi at 522 and aictrl at 579." and "pi had the lowest median cgroup peak at 154 MiB, followed by aictrl at 207." Matches inventory. Tier D confirmed; sells contestant yes (disclosed: "Disclosure: I build aictrl").
- **Verdict: CONFIRMED.**

### Augment Code — CCEval completion benchmark (Augment vs Copilot)
- URL: https://www.augmentcode.com/blog/augment-leads-on-cceval-benchmarking-code-completion-for-continuous-improvement — HTTP 200.
- Agents: Augment inline completion vs GitHub Copilot (with/without open files) — completion assistants, not CLI harnesses. Headline (re-fetched): "Augment: 67% accuracy GitHub Copilot with all open files: 50% accuracy GitHub Copilot without open files: 30% accuracy". Matches inventory. Tier F/scope-unclear confirmed; sells contestant yes (Augment) — inventory said not stated; page is Augment's own product post, so **yes**.
- **Verdict: CORRECTED** — Old: sells-contestant not stated. New: **yes (Augment completion)**. Numbers confirmed.

### Cline — Open-sourcing evals for open-weight agents (Harbor/Terminal-Bench traces)
- URL: https://cline.bot/blog/open-sourcing-evals-for-open-weight-agents — HTTP 200.
- Agents: one harness (Cline) across models/providers; no rival-harness results table. Size: Terminal-Bench "which has 89 tasks". Headline (re-fetched): "our requests ran 20–30% heavier than the publicly advertised averages of the most efficient harnesses." Matches inventory. Tier F confirmed; sells contestant yes (Cline).
- **Verdict: CONFIRMED** (as F single-harness traces; correctly not a harness race).

### Cursor — CursorBench 4.1 (single-harness model board)
- URL: https://cursor.com/cursorbench — HTTP 200.
- Agents: one harness (Cursor), many models/efforts. Headline (re-fetched): "| 1 | GPT-6.3 Astra Max | 67.7 % | $ 11.36 | 57,249 | 86 |" (score, cost/task, tokens/task, steps/task). Matches inventory. No separate harness track seen — model-only board.
- **Verdict: NOT A COMPARISON** (as a harness comparison: single scaffold, model ranking only; keep only as Tier F scope-unclear if synthesis retains single-scaffold boards). Tier F label in inventory is honest; verdict records the synthesis consequence.

### Faros AI — agent/productivity telemetry studies (no controlled harness trial found)
- URLs: https://www.faros.ai/blog/best-ai-coding-agents-2026 (HTTP 200) + secondary https://www.faros.ai/blog/harness-engineering (HTTP 200, fetched this run to locate inventory quotes).
- Agents: observational telemetry across tools; no same-task trial. Headline (re-fetched on harness-engineering post): "analyzed 12 months of telemetry from 22,000 developers across 4,000 teams … average PR size is up 71.8%, restarts are up 66.7%, and monthly incidents are up 125.4%." and "PRs merged without review are up 76.3%, and time in QA is up 300.6%." Matches inventory quotes. **Correction to inventory's size line:** inventory attributes "over 10,000 developers across 1,255 teams" (via Sonar, second-hand) as the Faros Paradox size; the Faros harness post itself states "22,000 developers across 4,000 teams" for The Speed Trap telemetry. Record both; do not merge (different studies/cohorts as printed).
- Tier C scope-unclear confirmed (cohort trends, not agent-vs-agent scores). Sells contestant: no (Faros sells telemetry).
- **Verdict: CORRECTED** — Old: size "10,000 developers / 1,255 teams" (second-hand). New: Faros-raw line "22,000 developers across 4,000 teams" (12 months) on the harness-engineering post; headline % unchanged. Still NOT a controlled harness trial (Tier C stands).

### JetBrains — Junie Eco Mode internal benchmarks (architect/builder split)
- URL: https://blog.jetbrains.com/junie/2026/10/junie-eco-mode/ — HTTP 200.
- Agents: one harness (Junie), Eco on/off paired configs. Headline (re-fetched): "In two internal benchmarks, this approach reduced average model cost per task by 48% and 57%, while average resolve rates changed by less than one percentage point." and "On benchmark B, average model cost per task fell from $2.61 to $1.11 (57.3%), while the average resolve rate moved from 49.1% to 48.5%". Matches inventory. Tier F confirmed; sells contestant yes (Junie).
- **Verdict: CONFIRMED.**

### OpenRouter — AI Coding Agents Ranked by Real Usage and Cost (observational)
- URL: https://openrouter.ai/blog/insights/ai-coding-agents — HTTP 200.
- Agents: usage ranking (Claude Code, Kilo Code, pi, Codex, Cline, omp, OpenHands…) + session-cost cells (Claude Code/Codex/Hermes/Kilo) same-model. Headline (re-fetched): "Claude Code is the most used dedicated coding agent on OpenRouter, with 44.69 trillion tokens (22.3% of all CLI-agent tokens), up 74% on the previous 30 days." and "Across the 38 models Hermes Agent shares with Claude Code, its median session cost is 0.90 times Claude Code's. Codex comes in at 1.08 times across 11 shared models, and Kilo Code at 1.26 times across 19." Matches inventory. Tier C/D confirmed; sells contestant no (router).
- **Verdict: CONFIRMED.**

### Qodo — PR-benchmark posts (code-review model/agent comparisons in Qodo harness)
- URLs: https://www.qodo.ai/blog/benchmarking-gpt-5-on-real-world-code-reviews-with-the-pr-benchmark/ (HTTP 200) + secondary thinking-vs-thinking post (HTTP 200).
- Agents: Qodo review harness with different models (single vendor harness). Size: "400 real-world PRs from over 100 public repositories" (re-confirmed). Headline direction now resolved (inventory flagged "verify to confirm direction"): secondary post table "Haiku 4.5 Thinking vs Sonnet 4.5 Thinking | 58 % (Haiku) / 42 % (Sonnet) | 7.29 (Haiku) / 6.60 (Sonnet)" — i.e. Haiku wins 58%. Inventory quote direction was correct.
- Tier F scope-unclear confirmed (models inside one harness). Sells contestant: yes (Qodo review agent is the harness).
- **Verdict: CONFIRMED** (direction confirmed as Haiku 58% / 7.29 vs Sonnet 42% / 6.60).

### Snorkel AI — Agentic Coding 1.0 / 2.0 leaderboards (single-harness model boards)
- URL: https://snorkel.ai/leaderboard/agentic-coding/ — HTTP 200.
- Agents: one harness (Harbor evaluator), models only. Size: v1.0 "100 multi-step coding tasks"; v2.0 200 frontier tasks (per inventory; v1 line re-confirmed). Headline (re-fetched): v1.0 "| 1 | Claude Opus 4.6 | 65.2% | 2 | Claude Opus 4.5 | 58% | 3 | Claude Sonnet 4.5 | 57.6% … 11 | Mistral Large 3 | 13.8%"; v2.0 "1 GPT-6 Astra 47.6% 2 Muse Wonder 43.6% 3 GPT-6.1 Sol 42.8%". Matches inventory.
- **Verdict: NOT A COMPARISON** (as harness comparison: fixed evaluator, model ranking only; Tier F scope-unclear stands).

### Snyk — Evo CBOM post-quantum benchmark (harness/context setup comparison)
- URL: https://snyk.io/blog/evo-cbom-post-quantum-benchmark/ — HTTP 200.
- Agents/setups: without Evo CBOM vs Evo CBOM+code vs Evo CBOM-only; Opus/Fable columns (same model per setup: yes). Size: estate "16,620 production uses of cryptography in 887 repositories". Headline (re-fetched): "Across the estate (16,620 production uses of cryptography in 887 repositories), Opus with only Evo CBOM answered in about two minutes at $0.95 a run." with table "Evo CBOM only | 73% / 75% | $0.95 / $2.19 | 2 min / 3 min". Matches inventory. Tier F confirmed; sells contestant: yes (Evo CBOM is Snyk's product) — inventory said not stated; correct to yes.
- **Verdict: CORRECTED** — Old: sells-contestant not stated. New: **yes (Evo CBOM)**. Numbers confirmed.

### Sonar (SonarSource) — code-quality-of-models posts (mostly model-only)
- URL: https://www.sonarsource.com/blog/new-data-on-code-quality-gpt-5-2-high-opus-4-5-gemini-3-and-more/ — HTTP 200.
- Agents: models, not harnesses (GPT-5.2 High, Opus 4.5 Thinking, Gemini 3 Pro…). Headline (re-fetched): "Opus 4.5 Thinking leads in functional performance with an 83.62% pass rate" and "GPT 5.2 High ranks third in functional performance (80.66%)" and "Code smells dominate across all models—accounting for 92–96% of all detected issues". Matches inventory. No harness variation found on the fetched post.
- **Verdict: NOT A COMPARISON** (as harness comparison: model-only code-quality board; Tier F/likely-OUT stands).

### Surge AI — We Benchmarked Coding Agent Harnesses (sudo L7, Opus 5.5)
- URL: https://surgehq.ai/blog/benchmarking-coding-agent-harnesses — HTTP 200.
- Agents: Claude Code setups only (vanilla medium/xhigh, +Superpowers, +Compound Engineering, built-in /goal+/code-review); model Opus 5.5 fixed. Size: "100 real software engineering tasks". Headline (re-fetched): "We benchmarked 4 coding-agent harness setups on 100 real software engineering tasks. Simply letting Claude think harder beat all of them."; "Running vanilla Claude Code at xhigh effort improved its score by 11.3 points, compared with 2–3 points for the most effective harness additions."; "Superpowers improved performance by 2.4 points while increasing cost by just 10%." Matches inventory. Date conflict stands on page itself: header shows both "December 18, 2026" and "November 3, 2026" (built-in browser capture q01 also gives 3 Nov 2026) — record both, do not resolve.
- Tier F confirmed (one CLI, setup ablation). Sells contestant: no.
- **Verdict: CONFIRMED** (date conflict preserved as in inventory).

### TestDino Harness Overhead Benchmark
- URL: https://testdino.com/blog/harness-overhead-benchmark — HTTP 200.
- Agents (11, own default models): Claude Code, Codex CLI, Cursor CLI, Copilot CLI, Kiro CLI, Cline CLI, Gemini CLI, Qwen Code, OpenCode, Pi, Aider. Same-model: no. Size: one Playwright repo, prompt "Reply with the single word OK", 3 runs/agent, median. Headline (re-fetched): "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens." with table "| 1 | Kiro CLI 2.28 | 31,798 | … | 11 | Pi 0.73 | 1,894 |". Matches inventory (including Kiro 31,798 > Claude Code 31,480 ordering).
- Tier D confirmed; sells contestant: no.
- **Verdict: CONFIRMED.**

### Together AI — coding-agent inference benchmark + model table (not a harness trial)
- URL: https://www.together.ai/blog/coding-agent-benchmarks — HTTP 200.
- Agents: inference engines + model score table (Kimi K2.7 Code, GPT-5.5, Claude Opus 4.8…); no harness variation. Headline (re-fetched): "| Kimi K2.7 Code on Together | $0.029 | Claude Opus 4.8 | $0.097 | 70% cheaper per request." Matches inventory.
- **Verdict: NOT A COMPARISON** (as harness comparison: inference + model table; Tier F/likely-OUT stands). Sells contestant: yes in the weak sense (Together inference is the product being sold) — inventory said not stated; note for synthesis, does not affect verdict.

### Veracode — 2025 GenAI Code Security Report (model security pass rates)
- URL: https://www.veracode.com/blog/genai-code-security-report/ — HTTP 200.
- Agents: LLMs by release date, not agents/harnesses. Headline (re-fetched): "45% of code samples failed security tests and introduced OWASP Top 10 security vulnerabilities into the code."; "Java was the riskiest language, with a 72% security failure rate across tasks."; "Cross-Site Scripting (CWE-80): AI tools failed to defend against it in 86% of relevant code samples." Matches inventory.
- **Verdict: NOT A COMPARISON** (as harness comparison: model security pass rates, no harness variation; Tier F/likely-OUT stands).

### Zenn — Copilot CLI model×cost Pareto guide from vendor SWE-bench figures (single scaffold, model track — scope unclear)
- URL: https://zenn.dev/takyone/articles/copilot-cli-cost-2026-06 — HTTP 200.
- Agents: one scaffold (GitHub Copilot CLI), many models; no author run (vendor SWE-bench figures plotted vs blended cost). Headline/design (re-fetched, Japanese): title "Copilot CLI モデル別コスパ比較 (2026 年 6 月版) — SWE-bench × Pareto frontier"; "2026/06/08 に公開"; usage-based billing from 2026-06-01. Matches inventory scope call.
- **Verdict: NOT A COMPARISON** (as harness comparison: single scaffold, model track only; Tier F scope-unclear stands). Note: this entry's Source line in inventory is d6-nonenglish (not d3) — included here because the slice brief ("vendor SWE-bench figures" is a vendor-figure compilation) and the earlier grep both surfaced it; synthesis should count it once under whichever lane owns Zenn.

### Zenn — Terminal-Bench 2.1 offline-verifier audit with Harbor oracle agent (single harness, infrastructure test)
- URL: https://zenn.dev/takkuhiro/articles/terminal-bench-isolation-tradeoff — HTTP 200.
- Agents: single oracle agent (no LLM), Harbor network policy A (public) vs B (no-network). Size: Terminal-Bench 2.1, 89 tasks × 2 conditions. Headline (re-fetched, Japanese): "条件A（デフォルトの public） | 85 / 89" vs "条件B（no-network） | 0 / 89"; "82 of 89 tasks download uv from the internet at verification time". Matches inventory design/size.
- **Verdict: NOT A COMPARISON** (as agent-vs-agent comparison: infrastructure/policy measurement on one oracle; Tier F scope-unclear stands). Source line is d6-nonenglish in inventory (see note on previous entry); counted once.

---

## (a) Leads found but could not open (exact errors)
- None for primary URLs in this slice: all 44 primaries + 12 secondaries returned HTTP 200 on curl re-fetch this run. No 60 s retries were needed.
- Two inventory-noted historical failures could **not** be reproduced and should be retired as leads: Builder.io gzip/binary fetch (readable this run) and imec blog "still not located" (primary HTTP 200, content confirmed). The LogRocket capture-q07 slug failure noted in inventory (built-in browser capture only; guessed slug 404 in D4) was not retried — it is not this slice's entry (the Dec 18 mid-tier post above is a different post, HTTP 200).

## (b) Queries / APIs used (so others do not repeat them)
- No search-engine queries were issued in this verify lane. Method was purely: (1) parse inventory.md `Source lane file(s)` lines containing d3-vendors to define the 44-entry slice; (2) `curl -sS -L -A "Mozilla/5.0 (research)"` each primary URL once (HTTP status + byte count recorded per entry in work/V3/fetch-meta.json during the run); (3) strip script/style/svg locally and grep the stripped text for inventory's quoted headline strings; (4) fetch 12 named secondary URLs only where inventory quoted numbers that live off the primary page (listed per entry). Browser captures consulted: captures/q01.txt (Surge date), captures/q07.txt (LogRocket lead distinction), captures/INDEX.txt (re-checked; no new files).

## Verdict counts
- Checked: **48** (31 Priority 1 + 17 Priority 2; 0 Priority 3 in slice). Machine-counted from the 48 per-entry `**Verdict:**` lines in this file: **CONFIRMED 25 · CORRECTED 14 · NOT A COMPARISON 8 · DUPLICATE OF 1 · UNREADABLE 0** (25+14+8+1 = 48 ✓).
- CONFIRMED (25): 8090 Labs; Agent Versus; AICharts; AIMultiple; Composio Bench; Composio newer posts; Endor League; Endor Fable 5 take-two; Factory Terminal-Bench 4; Factory Legacy-Bench; Hangar; imec aistack; Kimchi; LangWatch (qualitative only, no numbers); Octomind; Render; Snorkel SlopCodeBench; Strands; aictrl; Cline; JetBrains Junie Eco; OpenRouter; Qodo; Surge; TestDino.
- CORRECTED (14): Augment 7-tool (source alt-text conflict); Augment rebuild (Opus 4.7 named, Tier A); Augment Opus 4.7 (Tier A slice); Augment SWE-bench Pro Opus 4.5 (Tier A slice); BenchGen (trace target is Harness-Bench, not AA Index); Builder.io (Sonnet 4.5 named); Databricks (harnesses are Codex + Claude Code); Snyk VulnBench paper (sells contestant: yes, Snyk Code); Snyk Evo harness post (sells: yes, Evo); Toloka (Tier A, sells: yes Forge); Warp (no published multi-harness results — not a Tier B benchmark); Augment CCEval (sells: yes); Snyk Evo CBOM (sells: yes); Faros (Faros-raw size 22,000 developers / 4,000 teams).
- NOT A COMPARISON (8): LogRocket mid-tier (one-harness routing demo); CursorBench (model-only); Snorkel Agentic Coding (model-only); Sonar (model-only); Together AI (inference/model table); Veracode (model pass rates); Zenn Copilot Pareto (single scaffold); Zenn Terminal-Bench oracle (infrastructure audit).
- DUPLICATE OF (1): Elith → HarnessTax (arXiv:2612.05657). BenchGen is CORRECTED above (trace to Harness-Bench; do not count as a new benchmark).
- UNREADABLE (0): every primary URL returned HTTP 200 on re-fetch.
