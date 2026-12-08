# Which software-engineering benchmarks could ValueRank add without losing ranked model-efforts? (Rigorous pass)

Snapshot: 2026-12-04, with a scope follow-up on 2026-12-08 (game-building and data-analysis boards added at the owner's decision, Amendment 8). Mode: rigorous, discovery first (the owner's brief: a quick pass to find benchmarks, a standard pass to find more, then the most rigorous pass to find the ones still missing). Run folder: `research/2026-12-04-benchmark-candidates`. Earlier passes: `report-quick.md`, `report-standard.md`.
Checklist: `checklist.json` (156 items in 5 groups: A admission, B coverage of the 31 cohort configurations, C method and reuse, D ValueRank leaf rules, E suite stability).
Scope: public, dated boards that score LLM configurations on software-engineering work, judged against ValueRank's full-coverage rule (O36, O52, E255: a configuration is ranked only with every leaf at its exact reasoning effort). "Substantially reduce" is read, as preregistered, as losing more than 2 ranked rows in a ranking.

Every decimal figure outside the marked spans comes from `results/latest/numbers.json`. Ranked-row counts are whole numbers from `analysis/coverage_rigorous_all.json` (built by `analysis/compile_coverage.py`) against the v3.10.0 rankings (merged as PR #22): ValueRank 29 rows, Frontier Leaders 8, AI Coding Daily 15. Marked spans hold names, version numbers, row counts and percentages taken from the files they cite.

<!-- nocheck: names, version numbers, row counts and percentages from the cited files -->
**Verdict: the Rigorous search screened 22 more in-category boards, and the owner's 2026-12-08 scope decision added four game-building and data-analysis boards, but none loses fewer ranked rows than VulcanBench. VulcanBench is still the only board that passes the "at most 2 rows lost" test in all three rankings (it loses only Gemini 4 Carbon), and it now carries two new risks: its owner plans to archive the v4 board when Frontier v5 launches, and the v4 tasks are saturated at the top. The best addition from the wider scope is Argo-Bench, which passes the test for AI Coding Daily.**

- **VulcanBench (Frontier v4, board updated 2026-11-24)** keeps 28 of 29 ValueRank rows, 7 of 8 Frontier Leaders rows and all 15 AI Coding Daily rows. One rater per cell and two verifiers on separate evidence paths agree on all 31 coverage cells, and the audit sample changed nothing. Its owner's public decision log (DECISIONS.md, rule R9) says the v4 board is archived on the day the v5 board launches, after which v4 runs only on request; the log records v5 launch sweeps from 2026-11-29, but the public site still shows only v4, so the trigger may be close or may already have fired. Frontier v5 is a different benchmark (worklist environments, a 30-minute budget, top effort only at launch). The v4 functional tests are also at ceiling: Fable 5.2, GPT-6.2 Sol and GPT-6.2 Astra pass all 23 tasks at every effort, so the top rows are separated only by the LLM-judged code-quality third and the lint and security parts.
- **Per ranking (O52 lets each ranking pick its own leaves):**
  - ValueRank: only VulcanBench passes. The next best, Cognition's FrontierCode 2.0 board, loses 3.
  - Frontier Leaders: VulcanBench, Cognition's board and SWE-Atlas-QnA-AA (both lose none), and SWE-Marathon, OWE-Bench, Scale SWE Atlas and Terminal-Bench 4.1's own board (each loses 1) pass. Two caveats: Cognition's board is a second source for the FrontierCode leaf ValueRank already takes from Artificial Analysis, and Terminal-Bench is already a leaf. The new finds SWE-Marathon and OWE-Bench (only 8 of its 26 tasks are software) are the genuinely new options. sudo L7 (loses 2) and the Arena index (loses 1) also pass on rows, but the owner has excluded sudo L7 and Arena fails the relative-rating must rule.
  - AI Coding Daily: VulcanBench and, since the scope was widened, Argo-Bench (loses only Gemini 4 Neon at xhigh) pass. Cognition's board and MacroscopeBench each lose 3.
- **MacroscopeBench (code review, Macroscope)** is the strongest new software-engineering find on rows (Argo-Bench, below, keeps more but measures data analysis): 18 of 29 ValueRank rows, 3 of 8 Frontier Leaders and 12 of 15 AI Coding Daily, so it fails the test in all three rankings. It runs GPT-6.2 Astra and Sol, GPT-6.1 Terra and Gemini 4 Neon only at low to high, Fable 5.2 up to xhigh, and has no Gemini 4 Carbon, Haiku 5.5 or Muse Ember rows. Its method side is thin (score 53.3 below).
- **Argo-Bench (TextQL, agentic data science)** keeps 23 of 29 ValueRank rows, 2 of 8 Frontier Leaders and 14 of 15 AI Coding Daily, more ValueRank rows than any other new find. Its board runs every model at low to extra high only (no max rows, which is what costs it the Frontier Leaders rows) and runs Gemini 4 Neon only up to high. The work is business data analysis over a simulated company warehouse, graded on the answers rather than on code (A6 partial). The triage had counted 8 exact rows from the board's one-setting-per-model view; the same board's "All settings" view lists every effort.
- **The game-building boards keep fewer rows than the triage suggested.** DuelLab GameBench 2 keeps 16, 3 and 10; its 0-100 score is derived from a Bradley-Terry rating against a fixed reference field and is recomputed every release (A3 partial). GameFeel keeps only 7, 4 and 3, because most of its cohort rows carry only the reverse-evaluation sub-test and its overall ranking uses only models with all seven parts (17, 5 and 10 if that sub-test alone were the leaf); it also names no harness, so it fails a must rule (A4).
- **Hex DataBench (data analysis)** keeps 12, 2 and 7: it has no GPT-6.2, Gemini 4 or Fable 5.2 rows.
- **Pairs do not help ValueRank.** VulcanBench plus any other board keeps at most 25 ValueRank rows (with Cognition's board). For AI Coding Daily, VulcanBench plus Argo-Bench keeps 14 of 15.
- **Nothing qualifies on the letter of the maturity gate.** Both finalists are under a year old and rated Early, below the Maintained tier the gate asks for.
<!-- /nocheck -->

## Ranked rows kept per ranking, every screened board

If adopted as a mandatory leaf, at the exact reasoning effort only. "Grade" says how much checking each count has had; "coverage screen only" counts come from one triage agent's exact rows; "Pi coverage check" means the lead screened the board and a Pi agent on the owner's Mac re-read every coverage cell blind from the board's data file (Amendment 8). 26 boards are new in this pass, four of them added after the owner widened the scope on 2026-12-08. "Status" gives must-rule failures and owner decisions from the Standard report and `AGENTS.md`.

<!-- nocheck: names, version numbers and row counts from analysis/coverage_rigorous_all.json -->
| Board | ValueRank (of 29) | Frontier Leaders (of 8) | AI Coding Daily (of 15) | Grade | Status |
|---|---|---|---|---|---|
| VulcanBench Frontier v4 | 28 | 7 | 15 | Rigorous | v4 to be archived at v5 launch |
| FrontierCode 2.0 owner leaderboard (Cognition) | 26 | 8 | 12 | Standard (verified) | second source for an existing leaf |
| Argo-Bench (TextQL), new, added 2026-12-08 | 23 | 2 | 14 | Screening + Pi coverage check | data analysis (A6 partial); low to xhigh only |
| MacroscopeBench (Macroscope), new | 18 | 3 | 12 | Rigorous | |
| DuelLab GameBench 2, new, added 2026-12-08 | 16 | 3 | 10 | Screening + Pi coverage check | game-playing programs; score relative to a reference field (A3 partial) |
| SWE-Atlas-QnA-AA (Artificial Analysis run) | 16 | 8 | 6 | Standard (verified) | already an AA cost-basket component |
| Hex DataBench, new, added 2026-12-08 | 12 | 2 | 7 | Screening + Pi coverage check | data analysis (A6 partial); harness stated once in a blog post |
| Arena Coding Index (Agent / Code) | 11 | 7 | 3 | Standard (verified) | fails must rule (relative rating) |
| CursorBench 4.x | 11 | 5 | 4 | Standard (verified) | excluded by the owner; names no harness |
| CWE-Bench-AA (Artificial Analysis), new | 10 | 3 | 5 | Screening + coverage verifier (same path for 8 rows) | |
| DeepsecBench-AA (Artificial Analysis), new | 10 | 3 | 5 | Screening + coverage verifier | O63 refusals on GPT-6.2 Astra |
| Vercel DeepsecBench | 9 | 2 | 4 | Standard (verified) | |
| o11y-bench (Grafana Labs), new | 9 | 1 | 4 | Coverage screen only | latest row 2026-10-28 |
| Vals Terminal-Bench 4.0, new | 8 | 4 | 2 | Coverage screen only | same benchmark as a leaf; effort chart on a task subset |
| fast-agent Terminal-Bench 2.1 board, new | 8 | 0 | 5 | Coverage screen only | older version of a leaf benchmark |
| OWE-Bench (Mercor), new | 7 | 7 | 1 | Screening + coverage verifier | 8 of 26 tasks are software |
| SWE Atlas (Scale Labs) | 7 | 7 | 1 | Standard (verified) | |
| SWE-Marathon (Abundant AI), new | 7 | 7 | 1 | Screening + coverage verifier | |
| Terminal-Bench 4.1 official leaderboard | 7 | 7 | 1 | Standard (verified) | same benchmark as a leaf |
| sudo L7 (Surge AI), new to this run | 7 | 6 | 1 | Screening + coverage verifier | excluded by the owner |
| Vals Code Migration v1.1, new | 7 | 3 | 2 | Coverage screen only | dropped by the owner (O221) |
| GameFeel benchmark, new, added 2026-12-08 | 7 | 4 | 3 | Screening + Pi coverage check (11 cells ruled) | fails must rule (no harness named); 17, 5, 10 on its reverse-evaluation sub-test |
| Ramp SWE-Bench v2 | 7 | 1 | 5 | Standard (verified) | |
| Personal Coding Evals (Ibragim Badertdinov), new | 7 | 0 | 4 | Coverage screen only | 16 configurations tie at 100%; dated 2026-10-17 |
| AgenticRL-Bench (Eigent AI), new | 6 | 5 | 1 | Coverage screen only | triage files disagree (3 or 6 exact); read via a mirror |
| Plato Web Clone Bench v1 | 6 | 4 | 0 | Standard (verified) | |
| LEB, LLM Engineering Benchmark, new | 6 | 2 | 1 | Coverage screen only | |
| CWE-bench v2 (Collinear AI), new | 6 | 1 | 4 | Coverage screen only | |
| fast-agent Terminal-Bench 4 subset board, new | 6 | 1 | 4 | Coverage screen only | subset of a leaf benchmark |
| MoL-Bench pilot, new | 6 | 1 | 6 | Coverage screen only | pilot; composites not on one task set |
| Bench the Weights, new | 5 | 5 | 0 | Coverage screen only | ML-training debugging |
| 1C development bench v2 (vibecoding1c.ru), new | 5 | 5 | 0 | Coverage screen only | no effort per row; exactness from an article |
| Android Bench 2.0 (Google), new | 5 | 4 | 1 | Coverage screen only | Google runs its own Gemini rows |
| 致知 LLM Benchmark, agentic coding (llm2014), new | 5 | 4 | 1 | Coverage screen only | graded A-F, no aggregate score |
| VulnHunter, new | 5 | 3 | 1 | Coverage screen only | |
| KernelBench CUDA (kernelbench.com), new | 5 | 2 | 2 | Coverage screen only | GPU kernels |
| GitBench (GitKraken) | 5 | 1 | 3 | Standard (verified) | |
| Kotlin Benchmark (JetBrains) | 2 | 0 | 2 | Quick (carried, not re-read) | |
| SlopCodeBench v1.0 | 1 | 0 | 0 | Quick (carried, not re-read) | |
| GBENCH (GertLabs) | 0 | 0 | 0 | Standard (verified) | fails must rule (relative rating) |
| Vibe Code Bench 1-100 (Vals AI) | 0 | 0 | 0 | Quick (carried, not re-read) | dropped by the owner (O225) |

SWE-Atlas-QnA-AA's 16 ValueRank rows come from its verified cells: AA's coding-agent page has a value for each of its own 68 rows, but runs several cohort models at max only, so the exact lower-effort rows are missing.

**Excluded boards that keep many rows** (coverage screen only; the ledger disposition is the lead's):

| Board | ValueRank | Frontier Leaders | AI Coding Daily | Why excluded |
|---|---|---|---|---|
| CyberGym-E2E-AA | 10 | 3 | 5 | exact rows are 98.5 to 100 percent safety refusals (O63) |
| AA Cyber Index | 10 | 3 | 5 | duplicate of the AA cyber boards above |
| FrontierRSI (Abundant) | 7 | 7 | 1 | out of category: AI research engineering |
| OpenCompass board | 7 | 7 | 1 | service terms bar showing results elsewhere |
| ALE-Bench (Sakana AI) | 7 | 4 | 2 | out of category: heuristic contests |

The owner ruled on 2026-12-08 that game-building and data-analysis boards count, so those four moved to the main table. The line is still uneven for AI research engineering: FrontierRSI is out while KernelBench CUDA, AgenticRL-Bench and Bench the Weights are in.
<!-- /nocheck -->

## Scores of the two finalists

Weighted checklist scores over all 156 items (must 3, should 2, nice 1; native 3, partial 2, none 0). "Band" is how far the total moved between the raters' reading and the final reading.

| Board | Total | A Admission | B Coverage | C Method and reuse | D Leaf rules | E Suite stability | Band |
|---|---|---|---|---|---|---|---|
| VulcanBench | 88.3 | 97.1 | 90.3 | 81.9 | 94.4 | 93.9 | 0.3 |
| MacroscopeBench | 53.3 | 95.7 | 73.1 | 31.2 | 80.6 | 18.2 | 0.6 |

No must item is rated none. MacroscopeBench's A2 (public dated board) is partial: the board and its data file carry no date, only the release notes do. Licence class: VulcanBench O, MacroscopeBench P, both on reading A (see the owner flags). Maturity: both Early. Because no finalist reaches the Maintained tier, the compiler lists both as screen-only and ranks neither.

<!-- nocheck: names, version numbers, counts and percentages from the cited files -->
## Where the finalists are strong or weak

- **VulcanBench.** Strong: every row names model, lab, harness and effort; 100 model-effort columns; per-row cost, tokens and minutes; a dated entry for every board model; a judge calibration exam; a frozen, versioned task set with a within-version warning; tasks and grading code under Apache 2.0. Weak: 23 synthetic Python-only tasks whose reference fixes have been public since August; one attempt per task; functional results at ceiling for the top models; a third of the score from LLM-judged code quality, with judge panels that differ by column (the board marks the Fable 5.2 column "not strictly comparable"); one maintainer; runs on consumer subscriptions in vendor CLIs; runs that exist in its repository but not on its board (Devin SWE-2, Muse Spark 1.3). Its methodology page still says ten hours where every report uses three, and the Opus 5.5 High row shows 22 runs where its report counts 23. The board CSV is the only machine-readable copy of the results.
- **MacroscopeBench.** Strong: 67 rows with model, effort and harness version on each; cost and duration beside the score; a data file from which the headline score can be recomputed (it equals the harmonic mean of the published recall and precision). Weak: no public code or task set (the board scores a 195-commit subset; the 12,000-bug set is on request), no named judge, no version label, no per-score uncertainty, no stated reuse terms, a six-week gap with no dated board update, 9 rows with no dated release note, cost defined two ways (published prices in the method post, billed pipeline cost in the data), every cell resting on Macroscope's own pages, and an owner that sells code review and resells inference for most of the models it ranks. No due-diligence file was written for it.
<!-- /nocheck -->

## Owner flags

<!-- nocheck: names, version numbers, counts and percentages from the cited files -->
- **VulcanBench v4 retirement.** Decision R9 archives the v4 board the day the v5 board launches. Adopting v4 would need a plan for that day (freeze the leaf at its last capture, or move to v5 once v5 runs every effort). This decides whether VulcanBench is worth adopting at all.
- **VulcanBench judge panels.** Rows carry different judge panels under their own protocol versions; the Fable 5.2 column (three ranked rows) is marked "not strictly comparable". ValueRank transfers nothing across versions, so the owner should decide whether one board with mixed panels is one leaf.
- **Category scope (decided 2026-12-08).** Game building and data analysis are in scope. AI research engineering (FrontierRSI, 7 ValueRank rows) is still out on the lead's ruling.
- **Argo-Bench as a leaf.** It would keep all AI Coding Daily rows but Gemini 4 Neon at xhigh, because it runs Gemini 4 Neon only up to high; whether a board's top Gemini setting may stand in for xhigh is a level-rule question the owner has not been asked. Its score measures business decisions from data, not code, and its official scores come only from TextQL.
- **GameFeel sub-test rows.** Most of its cohort rows have only the reverse-evaluation sub-test, which rates other models' game designs. Counting those would need the owner to accept a sub-test as the leaf; the lead did not (Pi, reading blind, did).
- **Republishing terms (C24, not legal advice).** VulcanBench's only grant is schema.org Dataset markup on the leaderboard page that names the Apache 2.0 licence and the board CSV; it is invisible to readers, dated 2026-09-19 and stale, and the site repository says UNLICENSED. Reading A (class O) admits it; reading B fails it. MacroscopeBench states no reuse terms: its method post calls the benchmark proprietary and the only terms are a customer agreement that reserves all rights and bars customers from publishing benchmark tests. Its class P on reading A rests on the absence of a bar on non-customers, not on any grant; reading B (proprietary, no public grant) fails it, and its C24 cell is none. OpenCompass was excluded on stated terms that bar reuse; MacroscopeBench has no such statement, which is the only difference.
- **Refusal fallback (O63).** VulcanBench ran Claude Code with its refusal fallback on: Opus 4.8 wrote 47.8 percent of Opus 5.5's max replies (20.9 at high, 32.4 at xhigh). The row is labelled Opus 5.5 max, the same convention as Artificial Analysis's "(Max, Default Fallback)" rows ValueRank already uses (E214), so it is rated exact; an exact match would have to include the harness and its fallback setting, and a footnote may be warranted. MacroscopeBench says nothing about fallback. DeepsecBench-AA's GPT-6.2 Astra rows carry 24, 30 and 36 percent refusals at xhigh, high and max (3 at medium); CWE-Bench-AA's refusals run from 0.8 to 14.2 percent.
- **MacroscopeBench harness versions.** Its data file carries 7 harness versions (41 rows on one, 19 November rows on another, 7 rows on five others, including the three GPT-6.1 Terra rows). The undated rows include ranked cohort rows (GPT-6.1 Terra medium and high, Gemini 4 Neon high, which the release note does not list). ValueRank transfers nothing across harnesses, so rows in different groups may not be comparable.
- **OWE-Bench category.** Only 8 of its 26 tasks are software; its Software subset has its own published scores (owner site filter, a separate page, the paper's Table 9), so it could be a software leaf if the owner accepts a subset score. Its GPT-6.2 Sol max row rests on the owner site only.
<!-- /nocheck -->

## Candidates found but not rated

718 ledger rows: 41 screened, 667 excluded, 10 merged into another row (the Standard pass had 176). Discovery ran nine new angles: a second missed-candidate probe, aggregators' upstream sources, papers and conferences, code hosts and datasets, effort sweeps and vendor evaluations, a second regional pass, domain software engineering, the Fireworks hub and benchmark directories (the last two were added by the lead during the pass, not preregistered). The largest exclusion groups are the Standard ones (no effort on any row, preference ratings, not software engineering, no standing board, aggregators) plus many paper benchmarks with no live board. 87 exclusions carry only the reason recorded at discovery and about 40 say the board was not fetched; these rest on a lead source, not the board. The full list is in `ledger.json`.

## How it was done

1. Amendments 4 and 5 (discovery first; checklist grown from 66 to 156 items and frozen) were recorded before screening. Amendment 6 (finalists) was recorded after the coverage screen, and Amendment 7 (two-verifier file layout, audit rate, an edit to Amendment 6) after verification. Amendments 5 to 7 were approved by the lead within the owner's three-pass plan.
2. Discovery first: nine new angles by separate agents, triage of every row, a coverage screen of every in-category board with a public dated board.
3. Coverage verification of the six new boards that keep most Frontier Leaders rows or at least 10 ValueRank rows, by a second agent on a different evidence path where one existed (for CWE-Bench-AA, 8 of its 10 exact rows could only be re-read from the same rendered chart).
4. Finalists: VulcanBench and MacroscopeBench, each rated by two raters splitting the checklist by id range, after blind calibration on VulcanBench (G4 passed); verified by two agents, one from data files and repositories, one from rendered pages; 20 disputed cells adjudicated; a consistency pass on 8 cross-board questions (no changes); a seeded 10 percent audit of confirmed cells (29 cells, no changes).
5. Licence and maturity records and inventories for the finalists and the two Standard boards that keep all Frontier Leaders rows; due diligence for VulcanBench, Cognition's board and SWE-Atlas-QnA-AA.
6. Quote check: every positive cell's quote was found in the saved text of its own URL (offline), after the lead appended later agents' captures of the same URL to the base file (Amendment 7).
7. An adversarial review of this report's draft (a Fable subagent at medium effort, `review-rigorous.md`) found no Critical, five High, fourteen Medium and eleven Low points; all were folded in or answered here.
8. Scope follow-up (2026-12-08, Amendment 8): after the owner ruled game building and data analysis in scope, the lead screened DuelLab GameBench 2, GameFeel and Argo-Bench (Hex DataBench was already screened), and one Pi coding agent per board on the owner's Mac re-read all 31 coverage cells blind from each board's data file. Pi and the lead agreed on DuelLab, Hex and Argo cell for cell; the 11 GameFeel disagreements are all sub-test-only rows, ruled in `analysis/scope-1-rulings.out.json`.

## Confidence

- High for both finalists' coverage counts: one rater and both verifiers agree on every B cell, and the audit changed nothing. MacroscopeBench rests on one source (its own board and data file) and VulcanBench's rows on one machine-readable file (its board CSV), cross-read against the rendered board.
- Medium for the Standard boards (one reader and one verifier) and the coverage-verified new boards (B cells checked twice, other items once). The four boards added on 2026-12-08 are in this group; the adversarial review predates them.
- Low for the "coverage screen only" rows: one triage agent each, exact rows only; Amendment 4 asked for an A and B screening of boards that keep as many rows as the Standard screened ones, and only the eight with the most rows got one.
- Low to medium for "nothing else fits": six of the nine new angles stopped before saturation when the shared web-search budget ran out, and named leads were not read (Kaggle Benchmarks pages, SWE-Clar, Align CyberBench, Snorkel Agentic Coding v2.0, ReviewBench, GSO rows, Endor's hidden rows; listed in `log.md`).

## Limits

- Reading, not testing: nothing was installed or run.
- What "none" means: no row for that model version on the board as read on 2026-12-04.
- Maturity tiers use repository rules that fit hosted boards poorly; both finalists show the other reading in `maturity/`. VulcanBench would still fail adoption (103 stars) as well as age and bus factor.
- Licence findings are research readings, not legal advice.
- The rankings are those of v3.10.0.
- 44 adjudication rulings sit on cells the path-D verifier confirmed; each is listed in `results/latest/warnings.json` and comes from the other verifier's dispute, the audit sample or the consistency pass.
- Several agents shared one browser; two tab mix-ups were found and every affected capture was re-read (`log.md`). One earlier capture of an OWE-Bench page was overwritten and is lost.

## Files

`preregistration.md`, `run-config.json`, `checklist.json`, `ledger.json`, `discovery/`, `assess/` (finalists; `screening-rigorous/`, `screening-archive/`, `archive-standard/`), `verify/` (`second/`, `coverage/`, `coverage-pi/`, `archive-standard/`), `adjudicate/` (`rigorous-1`, `rigorous-2`, `audit-1`, `consistency-all`), `analysis/scope-1-rulings.*.json`, `briefs/pi/`, `pages/`, `licence/`, `maturity/`, `inventory/`, `landscape/`, `results/latest/`, `analysis/coverage_rigorous_all.json`, `review-rigorous.md`, `security-notes.md`, `log.md`, `report-quick.md`, `report-standard.md`.
