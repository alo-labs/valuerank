# Which software-engineering benchmarks could ValueRank add without losing ranked model-efforts?

Snapshot: 2026-12-04. Mode: standard (every cell read by one agent, checked by a second, disagreements adjudicated by a third). Run folder: `research/2026-12-04-benchmark-candidates`. The Quick pass report is kept as `report-quick.md`.
Checklist: `checklist.json` (66 items in 3 groups: 6 must, 33 should, 27 nice).
Scope: public, dated boards that score LLM configurations on software-engineering work, judged against ValueRank's full-coverage rule (O36, O52, E255: a configuration is ranked only with every leaf at its exact reasoning effort).

Every decimal figure below comes from `results/latest/numbers.json`. Spans that hold model and benchmark version numbers (not figures) are marked nocheck. Ranked-row counts are whole numbers from `analysis/coverage_by_ranking.json`, computed from the verified cells in `results/latest/cells.json` against the v3.10.0 rankings (ValueRank 29 rows, Frontier Leaders 8, AI Coding Daily 15).

<!-- nocheck: model and benchmark version numbers in names, not figures -->
**Verdict: one board, VulcanBench, could join all three rankings at a cost of one ranked row (Gemini 4 Carbon), and AI Coding Daily would lose none.**

- **VulcanBench (v4 suite, updated 2026-11-24)** has an exact-effort row for 28 of the 31 cohort configurations: 28 of 29 in the ValueRank ranking, 7 of 8 in Frontier Leaders and all 15 in AI Coding Daily. It is independent (no provider affiliation stated), names model, harness and effort on every row, publishes a free CSV with cost, tokens and minutes, and releases its tasks and grading code under Apache 2.0. Its weaknesses: 23 tasks run once each per configuration, one maintainer, a third of the score from LLM-judged code quality, and the top rows (Fable 5.2 max at about 94) are close to the ceiling. The only missing cohort rows are Gemini 4 Carbon and the two Muse Ember efforts, which no ranking uses today.
- **SWE-Atlas-QnA-AA** keeps all 8 Frontier Leaders rows but loses 13 ValueRank rows and 9 AI Coding Daily rows. It is AA's own evaluation, already in the cost basket, so it adds no independent source.
- **Cognition's FrontierCode 2.0 board** has 26 exact rows (every ranking keeps all rows except the three GPT-6.1 Terra efforts), but it is the owner's board for a leaf ValueRank already takes from AA. Its use would be as a second source for FrontierCode gaps, which O136 ended, not as a new leaf.
- **Scale SWE Atlas** and **Terminal-Bench 4.1's own board** each keep 7 of 8 Frontier Leaders rows (both run Fable 5.2 at max only) but keep only 7 of 29 ValueRank rows and 1 of 15 AI Coding Daily rows. Terminal-Bench is already a leaf through AA.
- Everything else loses at least 18 ValueRank rows, or fails a must rule (Arena's index and GertLabs score on relative ratings; CursorBench names no harness and has no OpenAI rows; Vals Vibe Code Bench names no effort).
<!-- /nocheck -->

## Ranked rows kept and lost per ranking

If adopted as a mandatory leaf, at the exact reasoning effort only. Ranked in v3.10.0: ValueRank 29, Frontier Leaders 8, AI Coding Daily 15.

| Candidate | Exact cohort rows (of 31) | ValueRank kept / lost | Frontier Leaders kept / lost | AI Coding Daily kept / lost | Must rules met |
|---|---|---|---|---|---|
| vulcanbench | 28 | 28 / 1 | 7 / 1 | 15 / 0 | all 6 |
| cognition-frontiercode-2-0 | 26 | 26 / 3 | 8 / 0 | 12 / 3 | 5 (runner partly vendor) |
| aa-swe-atlas-qna | 17 | 16 / 13 | 8 / 0 | 6 / 9 | 4 (effort partly unstated; board partly capturable) |
| arena-agent-coding-index | 12 | 11 / 18 | 7 / 1 | 3 / 12 | 3 (relative rating) |
| cursorbench | 11 | 11 / 18 | 5 / 3 | 4 / 11 | 4 (no harness) |
| vercel-deepsecbench | 9 | 9 / 20 | 2 / 6 | 4 / 11 | 4 (effort partly unstated) |
| scale-swe-atlas | 8 | 7 / 22 | 7 / 1 | 1 / 14 | 5 |
| tbench-terminal-bench-4-1 | 8 | 7 / 22 | 7 / 1 | 1 / 14 | 5 |
| ramp-swe-bench-v2 | 7 | 7 / 22 | 1 / 7 | 5 / 10 | all 6 |
| plato-web-clone-bench | 6 | 6 / 23 | 4 / 4 | 0 / 15 | 5 |
| gitbench | 5 | 5 / 24 | 1 / 7 | 3 / 12 | all 6 |
| kotlin-benchmark | 2 | 2 / 27 | 0 / 8 | 2 / 13 | all 6 |
| slopcode-bench | 1 | 1 / 28 | 0 / 8 | 0 / 15 | 4 (Quick reading) |
| gertlabs-gbench | 0 | 0 / 29 | 0 / 8 | 0 / 15 | 2 (relative rating) |
| vals-vcb-1-100 | 0 | 0 / 29 | 0 / 8 | 0 / 15 | 5 (no effort) |

"Must rules met" counts A1 to A6 at native; a partial counts as not met. Kotlin, SlopCode and Vals were carried from the Quick pass without a second reading (see Limits).

## Scores

Weighted checklist scores (must 3, should 2, nice 1; native 3, partial 2, none 0). Coverage counts an exact-effort row as full credit and another effort of the same model version as partial credit. "Swing" is how far the total moved between the first reading and the verified reading, a measure of how contested the board's cells were.

| Candidate | Total | Admission | Coverage | Method and reuse | Swing |
|---|---|---|---|---|---|
| vulcanbench | 87.5 | 97.1 | 90.3 | 72.8 | 0.3 |
| aa-swe-atlas-qna | 80.1 | 87.0 | 84.9 | 63.0 | 0.9 |
| cognition-frontiercode-2-0 | 77.1 | 91.3 | 83.9 | 49.4 | 33.9 |
| scale-swe-atlas | 76.5 | 94.2 | 75.3 | 64.2 | 2.4 |
| tbench-terminal-bench-4-1 | 75.3 | 91.3 | 75.3 | 61.7 | 1.8 |
| ramp-swe-bench-v2 | 74.7 | 100.0 | 74.2 | 54.3 | 71.1 |
| arena-agent-coding-index | 71.1 | 78.3 | 79.6 | 45.7 | 0.9 |
| gertlabs-gbench | 59.2 | 62.3 | 66.7 | 39.5 | 58.3 |
| vercel-deepsecbench | 55.1 | 91.3 | 46.2 | 44.4 | 1.5 |
| cursorbench | 48.2 | 82.6 | 35.5 | 48.1 | 1.8 |
| gitbench | 40.2 | 82.6 | 16.1 | 59.3 | 0.3 |
| kotlin-benchmark | 37.2 | 100.0 | 30.1 | 0.0 | n/a |
| plato-web-clone-bench | 36.3 | 87.0 | 19.4 | 32.1 | 1.8 |
| vals-vcb-1-100 | 34.5 | 87.0 | 30.1 | 0.0 | n/a |
| slopcode-bench | 21.1 | 82.6 | 7.5 | 0.0 | n/a |

The totals rank boards on the whole checklist; the kept-row table above is what answers the brief. Ramp's and Cognition's large swings come from the first reader counting a row at another effort as exact; the verifier and adjudicator corrected those to partial.

<!-- nocheck: model and benchmark version numbers in names, not figures -->
## Where the leading candidates are strong or weak

- **VulcanBench.** Strong: every row names model, lab, harness and effort; 100 model-effort columns over 2267 runs; per-row cost, tokens and minutes; a dated changelog; contamination controls (original task authorship with recorded provenance); a judge calibration exam; versioned suites with a within-version warning; Apache 2.0 tasks and grading code. Weak: 23 tasks, one run per task (no repeat-run mean), a third of the score from LLM-judged code quality, no refusal rate, no restated costs on price changes, and one maintainer. Adding it would also need a check of how its "best_effort" column relates to the effort rows, and a licence reading of the board data (the Apache 2.0 grant covers the repository; the board CSV's terms were scored partial).
- **SWE-Atlas-QnA-AA.** Already captured with each AA release. Claude rows carry AA's "Default Fallback" effort label (O63), and the cohort's GPT-6.1 Terra, GPT-6 Luna and Haiku 5.5 efforts are run at max only.
- **Cognition FrontierCode 2.0.** The board shows each model's best-scoring effort by default but lists other efforts; Gemini 4 Carbon rows moved from Devin CLI to Google's Antigravity CLI, so some rows depend on vendor harnesses.
- **Scale SWE Atlas.** One effort per model, mostly max; the page prints no update date.
- **Ramp SWE-Bench v2.** Runs every model in two harnesses and passes every must rule, but runs one effort per model, so it keeps only 7 ValueRank rows.

## What no one covers

Every cohort configuration has an exact row on at least one board, but three are thin: GPT-6.1 Terra (xhigh) appears only on VulcanBench, GPT-6.1 Terra (medium) only on VulcanBench and Arena's index, and Muse Ember (xhigh) only on Terminal-Bench 4.1's own board.
<!-- /nocheck -->

## Candidates found but not rated

176 ledger rows: 15 assessed, 152 excluded with evidence, 9 merged into another row. The Standard pass screened the 42 rows the Quick pass deferred and added regional and non-English discovery. The largest exclusion groups: no effort on any row (Vals boards, Requesty, Snorkel SWE-bench CLI, Endor, AIMultiple, Real SWE), preference ratings rather than task success (Arena WebDev and its reprints), not software engineering (security operations, CAD, ML research, competitive programming), no standing board (one-off blog tests, internal benchmarks), and aggregators that do not run models. The full list with evidence is in `ledger.json`.

## How it was done

1. Rules frozen before screening (`preregistration.md`, `run-config.json`), carried from the Quick pass with the C group added.
2. Discovery: three angles (leaderboards and aggregators; new benchmarks from papers, code hosts and launch posts; regional and non-English sources).
3. Assessment: 12 boards read in full against all 66 items by one agent each; the Quick readings of the other 3 were kept.
4. Verification: a second agent re-read every cell of the 12 boards from the saved page text.
5. Adjudication: a third agent ruled on each disagreement (171 cells over three batches); the lead added consistency rulings (`adjudicate/consistency-1.out.json`) for one level change and evidence corrections where a quote was paraphrased.
6. Quote check: every positive cell's quote was found verbatim in the saved text of its own URL (offline check).
7. Coverage per ranking recomputed from the verified cells and the v3.10.0 rankings.

## Confidence

- High for VulcanBench's coverage count: 64 of its 66 cells matched between reader and verifier (swing 0.3), and its rows come from the board's own CSV.
- Medium for Ramp, Cognition and GertLabs, whose first readings were corrected heavily.
- Medium for "nothing else fits": three discovery angles, but none reached saturation, and arena.ai and some JavaScript-only boards could not be read in full.

## Limits

- Reading, not testing: nothing was installed or run.
- What "none" means: no row for that model version on the board as read on 2026-12-04.
- Kotlin, SlopCode and Vals Vibe Code Bench keep their Quick (unverified) readings and have no C-group scores; none of them was close.
- Maturity tiers use repository rules that fit hosted boards poorly; four boards with no readable creation date were recorded as Dormant by the lead. Maturity is not a gate in this run.
- Board data licences were checked only as C24 (republishing terms), not as a legal review. Not legal advice.
- The rankings are those of v3.10.0, which is not yet on main.
- One adjudication overrode a cell both readers agreed on (Scale C6, ruled native); it is listed in `results/latest/warnings.json`.
- Excluded ledger rows whose reason says "not fetched" rest on a lead source, not the board itself.

## Files

`preregistration.md`, `run-config.json`, `checklist.json`, `ledger.json`, `discovery/raw/`, `assess/`, `verify/`, `adjudicate/`, `pages/`, `maturity/`, `results/latest/` (`numbers.json`, `cells.json`, `scores.json`, `quotes.json`), `analysis/coverage_by_ranking.json`, `security-notes.md`, `log.md`, `report-quick.md`.
