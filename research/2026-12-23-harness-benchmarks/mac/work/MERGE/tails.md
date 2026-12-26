
## Conflicts

Every place two lane files (or a lane file and the known report) disagree on a number, date, task count or harness list. Both quotes copied exactly from lane files; MERGE does not reconcile. Entries' verbatim bodies above carry the same quotes in context.

#### Terminal-Bench 4.1 date and row count
- [d1-boards.md] "Note conflict: /benchmarks says 4.1 dated "Mon Nov 09 2026" but rank-1 row metadata `"date": "2026-11-17"` and `"display_date": "Nov 17, 2026"`. Recorded as conflict, not resolved."
- [../omp-benchmarks/report-final.md §7] "Terminal-Bench 4.1 (74 rows)" vs [d1-boards.md] "Terminal-Bench 4.1 — 75 rows, 8 agent labels (7 distinct + case-variant duplicate)" and ""title":"Terminal-Bench 4.1", 75 rows". Versions 4.0 (57), 3.0 (12), 2.1 (22), 2.0 (142) agree between the two sources.

#### HAL rollout counts (board page vs paper)
- [d1-boards.md] homepage stats "26 597 Rollouts 9 Benchmarks"
- [d2-papers.md, HAL paper] "We validate the harness by conducting 21,730 agent rollouts across 9 models and 9 benchmarks in coding, web navigation, science, and customer service with a total cost of about $40,000."

#### Scale SWE-Bench Pro headline era vs current board
- [d1-boards.md] "the best-performing models, OpenAI GPT-5 and Claude Opus 4.1, score only 23.3% and 23.1% respectively on SWE-Bench Pro." vs "1 Muse Spark 1.1* NEW 61.50 ± 3.10", "2 gpt-5.4 (xHigh)* 59.10 ± 3.56" — "Conflict: prose 23% era vs current board 61.5% — different run dates/configs; both quoted, not reconciled."

#### FrontierHarness Arena pooled rates: lane arithmetic vs live-board/capture text
- [d1-boards.md] "Tunc CLI 93.8% (561/598), Arcus 91.4%, angelX 89.6%, hya 89.3%, Andorra Code 88.8%"
- [d1-boards-b.md / d5-social.md 391 / d7-dimensions-b.md 536] "Tunc CLI (community) 93.2%", "Arcus 91.4%", "angelX 89.4%", "hya 89.4%", "Andorra Code 88.8%" with "trials 14,925 · 5 models", "scored attempts 14,908". MERGE records both; the d1 arithmetic is marked in-lane as its own derivation over lite.json.

#### Andorra maker homepage claim vs live Arena board
- [andorra.md C1] maker chart "92% at $0.026, highest/lowest of 23" vs andorra.md note: "23 harnesses / 92% / $0.026/task match **no board in the current lite.json** (pooled: 30 ranked harnesses, Andorra 88.8% at $0.159/task; single-model boards: Andorra's best is GLM-5.3-Flash at 92.0% but $0.046/pass)" vs [andorra.md (A)] "**Andorra Code (community) 0.1.23** | **444/500 = 88.8%** | **$0.159** | **$0.180 (#1 of 30)**".

#### PR Arena counts/order (live curl vs capture q05)
- [d1-boards.md] "#1 GitHub Copilot coding agent 1,665,451 ready / 2,213,153 all PRs 95.8% Success Rate", "#2 OpenAI Codex 10,036,883 ready / 10,473,906 all PRs 91.2% Success Rate" (Updated "December 22, 2026 06:30 UTC")
- [d1-boards.md conflict note] built-in browser capture q05 snippet "#1 OpenAI Codex 9,992,845 ready / 10,426,521 all PRs 91.2% Success Rate ready #2 Cursor Agents" — "different counts/order from live curl page above (live page updated Dec 22). Record both; live curl is newer."

#### AIMultiple test-execution counts (two pages, one run)
- [d1-boards-b.md] "more than ~5,000 total automated test executions" (CLI page) vs "more than 9,600 total automated test executions" (combined page) — "different count — record both; combined page includes editors". Same pair in [d3-vendors-b.md].

#### Freehand cost saving: paper v2 vs v1/social
- [d2-papers-b.md] "by 5.1 points on average at 45% lower cost" (arXiv v2) with note "HF/v1 abstract states 49% lower cost; v2 states 45% — conflict across versions, quoted v2 here."
- [d5-social.md] Bluesky copy "Freehand beats Codex, Claude Code, and Gemini CLI by 5.1 points average at 49% lower cost across 11 frontier-model settings" with status confidence "**medium** for the "49% lower cost" social figure (conflicts with the pape[r])"; [d6-nonenglish-b.md 456] 「1タスクあたり平均で約49%低い」[~49% lower cost/task].

#### What Does a Harness Buy? model/task counts (HF v1 vs arXiv v3)
- [d2-papers-b.md] "HF record publishedAt 2026-10-03 states five models/447 tasks — superseded by v3 abstract (seven models); conflict recorded, v3 used as primary." and "We run seven models through three production harnesses, Claude Code, mini-SWE-agent, and OpenCode, on SWE-bench Verified and two benchmarks of other kinds, and rerun them unchanged."

#### Claw-SWE-Bench numbers are HF/v1, not v2 abstract
- [d2-papers-b.md] "OpenClaw with a minimal direct-diff adapter scores only 19.1% Pass@1, whereas the full adapter reaches 73.4% with the same GLM 5.1 backbone" — "v2 arXiv abstract is vaguer (’vary substantially even when the underlying model is held fixed’) — numbers above are from the HF/v1 abstract record, not v2; recorded as version conflict."

#### HarnessTax model count
- [d2-papers.md] "Claude Code, Codex, Pi; 8 models; yes (fixed model across harnesses)"
- [../omp-benchmarks/report-final.md §6] "7 models in Claude Code, Codex CLI and Pi on SWE-bench Lite and Terminal-Bench 2.0, 30 tasks each, 3 runs each." MERGE records both counts as printed; task-set line in d2 notes the Arena-version sizes are the §6 figures.

#### Composio DeepSeek V4 Pro figures (three incompatible sets)
- [../omp-benchmarks/report-final.md §6] compare page "Pi 17/30, Codex 16/30, Claude Code 15/30; GPT-6 Astra (29 tasks): Codex 22, Claude Code 21, Pi 20" and Pi-against-Codex page "Pi 21/30, Codex 20/30, Claude Code 19/30" with "These are two sets of figures that could not be reconciled, and both are recorded."
- [d3-vendors.md 231] "CONFLICT to record: omp report §6 lists older compare figures (DeepSeek V4 Pro Pi 17/30, Codex 16/30, Claude 15/30; Astra Codex 22, Claude 21, Pi 20) and pi-vs-codex page (Pi 21/30, Codex 20/30, Claude 19/30) — current bench/research pages give yet another set"

#### Surge publication date (two dates on one page)
- [d3-vendors-b.md / d4-community.md / d5-social.md] "page shows both "December 18, 2026" and "November 3, 2026" — conflict recorded, not resolved (built-in browser capture q01 dates it 3 Nov 2026)".

#### Endor Fable 5: companion post vs League table snapshot
- [d3-vendors.md 218 / d3-vendors-b.md 274] "72.6% on functional solves and 29% on security solves" (Cursor) / "Cursor + Fable 5 72.6% 29% 30 Claude Code + Fable 5 59.8% 19.0% 38"
- [d3-vendors.md NOTE] League table lists "Cursor Claude Fable 5.0 71.5% 25.1% 2026-06-12" and "Claude Code Claude Fable 5.0 59.2% 18.4% 2026-06-10" — "different runs/scoring ("fair" anti-cheat adjustments) from this post's 72.6/29.0. Recor[ded]".

#### SusVibes vs its Endor extension
- [d7-dimensions.md] "Conflict/lineage note: Endor says "extends SusVibes" with 200 vs 186 Python tasks." SusVibes v1 "186 Python tasks"; v2.0 "268 unique tasks across 124 repositories" (186 + 82).

#### TestDino top figure attribution
- [d4-community.md] "Pi sent 1,894 tokens on its first call, followed by Aider at about 2,500 and Cline at 5,382. Kiro CLI and Claude Code sent the most at 31,798 and 31,480." with "**Conflict recorded**: some secondary summaries (and the page's own earlier framing) give the top figure to Claude Code"
- [d7-dimensions.md] ranked rows "1 Kiro CLI 2.28 31,798", "2 Claude Code 2.1.293 31,480", "11 Pi 0.73 1,894".

#### CoderCup site vs repo standings
- [d1-boards.md] standings "1 Claude Code Anthropic 0.852 2 Kimi Moonshot 0.835 3 Codex OpenAI 0.829 4 Anti-Gravity Google 0.793" vs live site "No agents have shipped yet. Drivers warming up." and "0 of 0 agents" — "record both; repo standings are the completed event, site cohort display appears reset."

#### Stet board size: 24-task board vs 56-task Reddit run
- [d1-boards-b.md 41] "A directional read from 24 merged changes in Stet's own repo", "24 tasks" (10 fixes 14 features)
- [d5-social.md 374] "56 real coding tasks (27 from Zod, 29 from graphql-go-tools)" for GPT-5.5 / GPT-5.4 vs Opus 4.7 — distinct runs, both recorded under the Stet entry; do not merge into one ranking.

#### Benzi/Variant SWE-bench Verified claim: Reddit vs current primary
- [d5-social.md 370] Reddit (2026-10-04): "Scores 78.2% (391/500) on SWE-bench Verified using DeepSeek V4 flash @ < 10 cents a fix." flagged "**conflict/update recorded**" against the current primary page/GitHub read 2026-12-23 (full bodies under Benzi/Variant entry).

#### Kimchi first-post date/run window
- [d4-community-b.md 328] "September 7, 2026" vs [d5-social.md 366] "the page itself gives no publication date in the extracted text (an August run is referenced in the follow-up post below: "We ran a similar comparison in August")" vs [d3-vendors-b.md 259] "(Sep 7, 2026)". All three lane statements preserved under Kimchi entry.

#### YouTube harness-count conflicts
- Otis Fair Retest: [d4-community.md] "8 coding harnesses (title); description adds: "NEW: I gave 14 AI coding harnesses the same Q…" (truncated in meta — **8 vs 14 conflict in title/description as fetched**)" vs original test [d4-community-b.md] "4 coding harnesses (names not in meta)" with "8 harnesses, temperature 0, seed 42, three runs each" referring to the linked retest — "conflict 4 vs 8 recorded, not resolved".
- Milan/Codex-vs-Tirion: [d4-community-b.md] watch-page title "I Tested a New Coding Agent Against Codex" — "title conflict with capture listing "Should You Be Using Multiple Coding Agents?" recorded".

#### Hangar combination count
- [d4-community.md] "page table as fetched has 14 rows — **conflict with HN title's "10 combinations" recorded; table count is what was seen**".

#### usamadar repo date
- [d4-community.md] "pushed 2026-03-07 per API `pushed_at` in search listing dated 2026-09-24 — **date conflict between search-index updatedAt and repo pushed_at as displayed; pushed_at preferred**" vs [d8-github.md] "Date: run example 2026-03-07 (results/ in README)".

#### zeredy catalog entry count (Advisor brief vs lane fetch)
- [ADVISOR.md] "115 entries, 11 in category `direct`" vs [d8-github.md 542] "117 entries: direct 11, coding 12, tools 15, browser 11, general 11, infrastructure 12, long-horizon ..." (as_of 2026-09-13). Heading in d8 records "(117 entries; task said 115)".

#### AIDev version growth and survival-study measurement conflict
- [d7-dimensions-b.md 502] dataset "932,791 Agentic-PRs" / "116,211 repositories" / "72,189 developers"; curated "33,596 Agentic-PRs from 2,807 repositories" vs earlier (2507.15003) "over 456,000 pull requests by five leading agents ... across 61,000 repositories and 47,000 developers" — "record both, do not merge (version conflict/growth)".
- [d2-papers.md 140] "2601.16809: 2,794 PRs flagged vs 2611.21784 revisit: 2,802 PRs, 854,139 vs 648,959 lines) — recorded as a measurement-choice conflict, which is 2611.21784's subject" (109: "2,794 merged PRs, 648,959 lines, 215 repos" vs 110: "2,802 merged PRs, 854,139 lines, 215 repos").

#### Code-review winners disagree across benches (recorded, not reconciled)
- [d7-dimensions-b.md 540] "Greptile vs AIMultiple vs Martian code-review winners; Martian CodeRabbit-tops-F1 (HN Mar 2026) vs F2 board ranks (Aug 2026 copy)" and [d7-dimensions-b.md 504] "CONFLICT with Greptile's own bench above (different winner/scale/method) and with Martian below — record all three, do not reconcile."

#### GameDevBench task count (HF summary vs abstract)
- [d7-dimensions-b.md] "HF summary says "132 tasks"; full abstract says "333 tasks derived from web and video tutorials" — CONFLICT recorded, do not merge (likely version growth; quote 333 from abs page)".

#### SlopCodeBench problem/checkpoint counts (HF vs arXiv abs; Snorkel page)
- [d7-dimensions-b.md] "HF summary (earlier text) "20 problems and 93 checkpoints"; current arXiv abs "36 problems and 196 checkpoints where agents repeatedly extend their own solutions"" vs [d3-vendors-b.md Snorkel] "36 problems in the v1.0 release 196 total checkpoints 34 model/harness runs evaluated".

#### Fireworks Execution Tax task count (adjacent entry)
- [d3-vendors-b.md] "WebVoyager 60 tasks / 15 websites in config table, but results text says "90 tasks per model" ("Measured on instrumented runs (90 tasks per model)", "Each model ran every task 3 times (180 runs per model, 720 total)") — **conflict recorded, do not reconcile**".

#### LSCBench language count
- [d7-dimensions.md] "languages listed 7 in README body (site header says 6 — conflict recorded)".

#### Terminal-Bench 2.1 re-statement figures (copies, both trace to known board)
- [d6-nonenglish-b.md 461] "Naver mombo Terminal-Bench 2.1 re-statement (83.4%/78.9% — conflicts with POLPROG 83.8/83.1 copy; both trace to known board)" (Codex CLI GPT-5.5 83.4% / Claude Code Opus 4.8 78.9% vs 83.8/83.1).

#### Artificial Analysis Perplexity figures (social echoes, two pairings)
- [d5-social.md 396] "Perplexity's coding agent matches GitHub Copilot Fusion's 60 score on the Artificial Analysis index but averages $10.92 per task, 2.6 times the rival's $4.13 cost." vs "Its CLI hit 60.2 on the Artificial Analysis index with Gemini 4 Carbon and Claude Opus 5.5. That 0.1-point edge over GitHub Copilot Fusion relies on pairing two frontier models." Recorded as printed; lane marks confidence medium/low for PAIR figures (JS-rendered index page).

#### Harness Index tier split (same entry, two tiers)
- [d4-community-b.md] "Tier: A for the 7 same-model stacks; Claude Code row is B-confounded (different model) — record both". MERGE tiers the entry A (majority same-model stacks) and records the B row here.

#### imec location (D3 miss vs D4/D3b hit)
- [d3-vendors.md 244] imec harness-cost blog "still not located" (sitemap/search JS shell) vs [d3-vendors-b.md 278] "[update: D3 "not located" now located]" at https://aistack.imec-int.com/blog/harness-cost. Merged under imec aistack entry; D3's miss is preserved in its verbatim body.

## Known items with no lane coverage (known-only list — NOT in the 408 counts above; listed here once so the known set is complete)

These appear in ../omp-benchmarks/report-final.md §§2,6,7 (or its boards.md absence table) but in NO lane file body (grep-verified by MERGE 2026-12-23). They are listed here so the known set is complete; they carry no new lane numbers and VERIFY PRIORITY 3. Where a lane body does exist under a merged entry above (e.g. Vals, OpenBench), the merged entry stands and this list does not double-count it.

- Firment record — https://github.com/MoRiv447/Firment/blob/main/BENCHMARK.md — known (report-final §2: DeepSeek V4 Flash thinking max, 19 cases 1-shot, Firment 4.95 / Codex 4.88 / OMP 4.30 weighted; publisher sells contestant yes). No lane file.
- AI Tech Insights Notebook — https://aitechinsights.net/posts/benchmarking-agentic-coding-harnesses-a-comparative-analysis/ — known (report-final §2/§7 conflict: "Failed 1 test in 3 attempts" vs "96% for Pi and 97% for Codex" / "29/29 tests"; GPT-6 Luna High, 4 projects). No lane file.
- AWS sample fork (aarora79) — https://github.com/aarora79/agentic-coding-harness-benchmarks — known (report-final §2: 21 tasks, Opus 5 OMP 82.83 vs Pi 77.62 etc.; upstream placeholder-model caveat). Traced in d8-github.md Tier-E note as known fork — full figures are report-final's, not re-quoted here.
- Product Compass Bug Hunt — https://productcompass.pm/p/deepseek-harness-vs-claude-code — known (report-final §6: DeepSeek V4.1 Flash max, Pi 42.2 (5 runs) vs Claude Code 39.1 (7 runs), 105 bugs). No lane file.
- Composio Pi-against-Codex page + Bench compare page as standalone known figures — https://composio.dev/content/pi-agent-vs-codex and https://composio.dev/bench/compare/harnesses — known (report-final §6: DeepSeek V4 Pro Pi 21/30, Codex 20/30, Claude Code 19/30; compare page differs 17/16/15 — conflict recorded there). Subsumed under merged Composio entries above; listed here for the §6 conflict.
- YuGiMob pi-edit-benchmark — https://github.com/YuGiMob/pi-edit-benchmark — known (report-final §6: Pi edit tools only, 3,060 runs, no OMP row; tier F-like). No lane file.
- Stencil Harness Problem (OMP edit formats) + nwyin/edit-bench — https://stencil.so/blog/the-harness-problem and https://github.com/nwyin/edit-bench — known, not agent comparisons (report-final §5: hashline vs patch/replace on 180 tasks; opposite answers across the two edit benchmarks). No lane file; tier F-adjacent note only.
- HF harness-adapters post (OMP ± adapter) — https://huggingface.co/blog/harness-adapters-for-all — known, not counted as test in report-final ("59% versus 41% on Terminal-Bench 2.1, and 48% versus 5% on SWE-bench Pro", Qwen4-35B-A3B). No lane file.
- VulcanBench — https://vulcanbench.com/leaderboard.html — known-negative for Pi/OMP (report-final §7; boards.md: harness counter Codex 54 / Claude Code 25 / Muse Code 10 etc., "23 models, 106 model×effort columns, 2,399 runs"). No lane file in this run.
- Codesota — https://www.codesota.com/benchmarks/eval-cards/terminal-bench-4-0 (and -2-1, swe-bench-verified, swe-bench-verified-agentic) — known (report-final §7: model-score registry, no harness dimension; boards.md warning "Agent scores depend on the harness, tools and budget."). Lane capture lead only (see Morph/Codesota entry P11 and gaps.md).
- llm-stats — https://llm-stats.com/leaderboards/llm-leaderboard — known-negative (report-final §7: model boards, no harness field). No lane file.
- BenchLM — https://benchlm.ai/ — known (report-final §7; lane d1-boards.md notes AA mirror description only). BCBenchLM model-only rankings separate from AA rows.
- Epoch AI benchmarks hub — https://epoch.ai/benchmarks — known-negative for Pi/OMP (report-final §7; boards.md scaffold quotes). Lane mentions are sitemap-only (d3-vendors sweep); no harness table read.
- Argo-Bench — https://github.com/TextQLLabs/Argo-Bench — known-negative (report-final §7: Inspect reference agent, model rungs only). No lane file.
- imec blog as originally sought in report-final §7 ("not located") — now located as imec aistack entry above (update to known, merged there).

