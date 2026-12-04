# Which software-engineering benchmarks could ValueRank add without losing ranked model-efforts?

Snapshot: 2026-12-04. Mode: quick (screening grade, not verified). Run folder: `research/2026-12-04-benchmark-candidates`.
Checklist: `checklist.json` (40 items, 2 groups: 6 must, 33 should, 1 nice).
Scope: public, dated boards that score LLM configurations on software-engineering work, judged against ValueRank's full-coverage rule (O36, O52, E255: a configuration is ranked only with every leaf at its exact reasoning effort).

Every decimal figure below comes from `results/latest/numbers.json`. Spans that hold model and benchmark version numbers (not figures) are marked nocheck. The ranked-row counts are whole numbers from `analysis/coverage_by_ranking.json` (computed from `results/latest/cells.json`).

<!-- nocheck: model and benchmark version numbers in names, not figures -->
**Verdict (screening grade): no candidate can join the ValueRank ranking without large losses, but two can join the Frontier Leaders ranking at zero or one lost row.**
- **Frontier Leaders, zero loss:** SWE-Atlas-QnA-AA, the third component of AA's Coding Agent Index v2.1, has an exact-effort row for all 7 Frontier Leaders configurations (and for Claude Fable 5.2 (max), which O227 will add). ValueRank already captures it with every release (`data/aa/coding_agents_capture.json`). Its catch: it is an AA evaluation already priced in the cost basket, so it adds no source independence.
- **Frontier Leaders, one lost row:** Scale's SWE Atlas (Overall: QnA, test writing, refactoring) has exact rows for 6 of 7; it runs Claude Fable 5.2 at max only, so Fable 5.2 (xhigh) would leave the ranking and Fable 5.2 (max) would take its place once O227 lands. It is not run by AA, which makes it the only independent near-zero-loss candidate found.
- **ValueRank ranking (29 rows):** the best candidate, SWE-Atlas-QnA-AA, would leave 13 rows unranked. No board runs the GPT-6.1 Terra, GPT-6 Luna or Claude Haiku 5.5 efforts the cohort plots, except boards that run a single effort per model.
- **AI Coding Daily ranking (16 rows):** every candidate loses at least 10 rows.
- What this does not show: verified readings. One reader screened each board once, and no second agent checked it. The Standard pass verifies the finalists.
<!-- /nocheck -->

## Ranked rows kept and lost per ranking

If adopted as a mandatory leaf, at the exact reasoning effort only. Ranked today: ValueRank 29, Frontier Leaders 7 (8 after O227), AI Coding Daily 16.

| Candidate | Exact cohort rows (of 31) | ValueRank kept / lost | Frontier Leaders kept / lost | after O227 kept / lost | AI Coding Daily kept / lost |
|---|---|---|---|---|---|
| aa-swe-atlas-qna | 17 | 16 / 13 | 7 / 0 | 8 / 0 | 6 / 10 |
| scale-swe-atlas | 8 | 7 / 22 | 6 / 1 | 7 / 1 | 1 / 15 |
| cursorbench | 11 | 11 / 18 | 4 / 3 | 5 / 3 | 4 / 12 |
| kotlin-benchmark | 2 | 2 / 27 | 0 / 7 | 0 / 8 | 2 / 14 |
| slopcode-bench | 1 | 1 / 28 | 0 / 7 | 0 / 8 | 1 / 15 |
| vals-vcb-1-100 | 0 | 0 / 29 | 0 / 7 | 0 / 8 | 0 / 16 |

## Screening scores

Screening grade, not verified. Admission is the must and should rules; coverage counts an exact-effort row as full credit and another effort of the same model version as partial credit. No beat claims are made in Quick mode.

| Candidate | Total | Admission group | Coverage group |
|---|---|---|---|
| aa-swe-atlas-qna | 87.8 | 95.7 | 84.9 |
| scale-swe-atlas | 76.1 | 78.3 | 75.3 |
| cursorbench | 51.8 | 95.7 | 35.5 |
| kotlin-benchmark | 49.0 | 100.0 | 30.1 |
| vals-vcb-1-100 | 45.5 | 87.0 | 30.1 |
| slopcode-bench | 27.8 | 82.6 | 7.5 |

<!-- nocheck: model and benchmark version numbers in names, not figures -->
## Where each candidate is strong or weak

- **SWE-Atlas-QnA-AA.** AA runs it in each vendor's own agent and names the effort on every row: Gemini 4 Neon (xhigh), Carbon (high), Fable 5.2 (max, xhigh, high), Opus 5.5 (max), GPT-6.2 Astra (max, xhigh, high, medium), GPT-6.2 Sol (all five efforts), GPT-6.1 Sol (max) and Muse Ember (max). AA runs GPT-6.1 Terra, GPT-6 Luna and Haiku 5.5 at max only, which the cohort does not plot. Fails the nice item: it is AA's, like FrontierCode and Terminal-Bench, and its cost is already in the basket (so adding it would also retire the "SWE-Atlas QnA has no quality leaf" caveat). Claude rows carry AA's "Default Fallback" label, which O63 already flags.
- **Scale SWE Atlas (Overall).** One effort per model, mostly max, harness named per row, 0 to 100 with intervals, wide spread. Gaps: the page prints no update date and does not say who ran each row; its QnA part shares its task source with AA's SWE-Atlas-QnA-AA.
- **CursorBench 4.1.** The richest effort coverage (several efforts per model, dated changelog, updated 2026-11-18), but no GPT-6.x or Muse Ember rows at all, so it cannot join any ranking that includes OpenAI models. It changed version twice since September, so a leaf would churn.
- **JetBrains Kotlin Benchmark.** Clean, dated, independent, but it runs almost everything at high, and only GPT-6.1 Terra (high) and GPT-6 Luna (high) match cohort efforts.
- **SlopCode Bench.** Measures code-quality erosion, a gap in today's leaves, but only GPT-6.1 Sol (medium) matches a cohort configuration.
- **Vals Vibe Code Bench 1-100.** No effort on any row, the same gap that removed the Vals boards under O221 and O225.

## What no one covers

No screened board has an exact row for GPT-6.1 Terra (xhigh, medium), GPT-6 Luna (xhigh, medium, low) or Muse Ember (xhigh). GPT-6.1 Terra (high) and GPT-6 Luna (high) appear only on the Kotlin board.

## Candidates found but not rated

108 ledger rows: 6 screened, 56 excluded with evidence, 42 deferred, 4 merged. Notable exclusions: Code Arena WebDev and similar preference boards (ratings, not task success); Vals Vibe Code Bench and Code Migration (owner drops O225, O221); Terminal-Bench-Science and ITBench-AA (already in ValueRank); DeepSWE (rated flawed by Epoch, withdrawn by AA); METR time horizons, Aider polyglot and CodeClash (no longer updated); SWE-Lancer and the Surge coding-quality listing (no owner board). The full list with evidence is in `ledger.json`.

## Discovery coverage

Two angles (leaderboards and aggregators; new benchmarks from papers, code hosts and launch posts), about 100 queries and fetches in all. Neither angle reached saturation in its time box. The cloud network blocked direct downloads from arxiv.org, epoch.ai, snorkel.ai, vals.ai, swebench.com, huggingface.co and others; pages were read through a web-fetch tool or the built-in browser instead. arena.ai answered the built-in browser with a bot check, which was not bypassed.

## How it was done

1. Rules frozen before screening (`preregistration.md`, `run-config.json`; approval recorded as an assumption, see Limits).
2. Discovery: 2 angles, 108 ledger rows.
3. Checklist: 9 admission items from ValueRank's own rules, 31 coverage items, one per cohort configuration.
4. Screening: 6 boards, one pass each by the lead. Board text was saved from the built-in browser (5 boards) or from ValueRank's own AA capture (SWE-Atlas-QnA-AA).
5. Quote check: every positive cell's quote was found in its saved page text (offline check).
6. Coverage per ranking computed from the screened cells and the v3.9.0 rankings.

## Confidence

- Medium for the coverage counts of the six screened boards: each row was read from saved board text, but nobody checked the reading.
- Low for "nothing else fits": 42 rows are deferred, both angles stopped before saturation, and preference boards could not be re-read.

## Limits

- Reading, not testing: nothing was installed or run.
- What "none" means: no row for that model version on the board as read on 2026-12-04.
- Deferred candidates (not screened in Quick, carried to Standard; 42 rows): app-building-evals, arena-agent-coding-index, benchlm-misc-coding, compilebench, epoch-swe-bench-verified, evaligo-swe-pair, exploitbench, frontierswe, gertlabs-gbench, gitbench, hal, kernelbench, kernelbench-hard, librarydesignbench, livecodebench, livecodebench-pro, mcp-atlas, mirrorcode, multi-swe-bench, nl2repo, otelbench, programbench, ramp-swe-bench-v2, reviewbench, scale-swe-bench-pro-v2, sec-bench-pro, security-coding-evals, senior-swe-bench, snorkel-agentic-coding-2, sonar-llm-leaderboard, sre-bench, swe-bench-cli, swe-bench-live, swe-bench-multilingual, swe-bench-pro, swe-bench-verified, swe-marathon, swe-rebench, swt-bench, vals-skillsbench, vals-swebench-multimodal, vals-terminal-bench-4. arena-agent-coding-index was deferred because arena.ai answered with a bot check.
- Saved page text was re-flowed into one row per line before saving, so quotes match whitespace-normalised text.
- The rules were drafted by the lead from the owner's brief and the handoff and frozen without a separate approval of their text.
- Rankings and the cohort are those of v3.9.0, which is not yet on main.
- Board data licences were not checked (Quick). ValueRank's open licensing check (AGENTS.md) would extend to any new source. Not legal advice.
- Version drift: CursorBench changed version on 2026-09-10 and 2026-11-18; SWE Atlas shows no date.
<!-- /nocheck -->

## Files

`preregistration.md`, `run-config.json`, `checklist.json`, `ledger.json`, `discovery/raw/`, `assess/`, `pages/`, `results/latest/` (`numbers.json`, `cells.json`), `analysis/coverage_by_ranking.json`, `security-notes.md`, `log.md`.
