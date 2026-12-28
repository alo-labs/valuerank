# O209 confirmation round 4: r249 / v3.14.0 (HEAD 7ab77707)

Advisor (Fable 5.2, Medium), read-only. All seven accepted round-3 items are fixed. No new High or Medium. I found seven new Lows, all in sentences round 3 did not re-read; six are on main since r247 or r248. E380 is still marked as a pending editor proposal with its declined outcome, and its rule text is unchanged.

"draft:N" names the same line in `draft-r249.src.md` and `draft-r249.md` (the two files align line for line). Checked against `data/scores.json`, `data/figures.json`, `data/plan_cost_routes.json`, `data/swe_tracks.json`, tags v3.12.0 and v3.13.0, origin/main (88771952, `draft-r248.md`), cfad58e2 and f440a974.

## Per-item verdicts (round 3)

| # | Verdict | Check |
|---|---|---|
| M1 | FIXED | draft:58 is labelled "Announced change, in force since 2026-12-14 (reviewer 78)" and reads "OpenAI's release notes of 2026-12-14 put it in force, still without per-plan sizes, so it is recorded as a metering change, which splits and flags nothing (O77, O99), and is re-typed at a later release if sizes are published". `partitionSplits` holds the OpenAI record dated 2026-12-14, type "metering", for Plus and Pro 100/200/500. It agrees with draft:55 ("OpenAI at 2026-12-14" among the metering announcements). "not yet in force" and "takes effect after this release" are gone. |
| L1 | FIXED | draft:55 reads "until it left the cohort at the 2026-12-26 capture (it had left every ranking at O230, and became a retained row at the 2026-12-17 re-capture, kept one release under O145))". `gemini-4-carbon` is tier "near" at v3.12.0, "left cohort" at v3.13.0 and absent at HEAD; no Carbon route exists at either tag or at HEAD. The wording now follows the convention of draft:98 and draft:117. |
| L2 | FIXED | draft:34 reads "AI Coding Daily's 80-point columns (Laravel, React-TS, Python, Improve-Speed and Edge-case at the board's maxima, O236)", as `sources.aiCodingDaily.metric` has it. |
| L3 | FIXED | draft:98 reads "the 80-point binomial reading" (`AICD_NARROW_TASKS = 80`; draft:108 "n = 80"). The one remaining "90-point" (draft:91) is the dated O228 heading, which itself says "80 points since O236". |
| L4 | FIXED | draft:79 reads "Claude Code, Codex CLI, OpenCode, Antigravity or Muse Code", the registry's harness list. The 24 records use Codex CLI 13, Claude Code 6, Antigravity 3 and OpenCode 2. |
| L5 | FIXED | draft:100 reads "(none in the max-effort or AI Coding Daily ranking; FrontierCode, 20.83%, in the ValueRank ranking)". FrontierCode is 15.31, 17.5 and 20.83 in the three rankings, and no other leaf reaches 20. The figure is a placeholder in the source. |
| L6 | FIXED | draft:55 reads "not marked `singleProvider` or `targetedCells`". The four 2026-12-27 entries carry `targetedCells`, so the definition now gives 2026-12-26, as `evidence.searchCutoff` does. Wording note: L7 below. |

## Changed sentences (f440a974 to 7ab77707)

The source diff touches draft:34, 55 (two spans), 58, 63, 79, 98, 100 and 117 (two spans). Each changed sentence matches the data and the triaged fix text, and I found no grammar or punctuation fault that changes meaning.
- **draft:63.** The only change is the "today" sentence: reworded as N2 and moved to after "…by any step of ours." 17,359.50 / 7,660.55 = 2.266 and 31,599.79 / 12,081.54 = 2.616, both `exceedsFactorLimit` true; ranks 10 against 14.
- **draft:117.** "withheld, O187. At the 2026-12-26 capture the panel fell from 8 to 5…" and "(O187: withheld from the O223 re-capture to O227; …; withheld again from this re-capture)" read correctly.

## High

None.

## Medium

None.

## Low

L1 to L5 are one class: VulcanBench (O230) and Argo-Bench (O231) were added to the leaf table at r247 but not to five enumerations elsewhere in the draft. No score, label or gate depends on any of them.

- **L1. draft:114 (also draft:89 and draft:108) says S1T reads no source-supported uncertainty; it reads VulcanBench's published standard error.**
  - Text, draft:114: "since O225 S1T reads no source-supported uncertainty (Vals' published standard error for Vibe Code Bench was the one, E236); the leaves use task-count approximations".
  - Data: `swe_tracks.json` `sources.vulcanBench.sampling` is `{"kind": "publishedStandardError", "tasks": 23}` and every VulcanBench record carries `stderr` (for example 0.4601 for Gemini 4 Neon (high)). `value_v3.py:4097` returns that value as the leaf's SD. The `rankSeparability.assumptions` text says "VulcanBench's published standard error is read as it stands".
  - The draft contradicts itself: draft:80 says "its published per-row standard error is the leaf's sampling noise".
  - draft:89 (the O225 bullet) says the max-effort ranking has "no source-supported standard error". That was true from O225 to O230 only.
  - draft:108's S1T task-count list names neither VulcanBench nor Argo-Bench (210 tasks, read as a binomial share).
  - On main: yes, since r247 (O230).
  - Fix, src:114: replace "and since O225 S1T reads no source-supported uncertainty (Vals' published standard error for Vibe Code Bench was the one, E236); the leaves use task-count approximations" with "and S1T reads one source-supported uncertainty, VulcanBench's published per-row standard error (O230; Vals' for Vibe Code Bench was the other until O225, E236); the other leaves use task-count approximations".
  - Fix, src:89: replace "and no source-supported standard error" with "and had no source-supported standard error until O230 added VulcanBench".
  - Fix, src:108: before "and AI Coding Daily with n = 8", insert "VulcanBench from a normal with its published per-row standard error (O230), Argo-Bench with n = 210, its tasks read as a binomial share (an assumption, O231),".
- **L2. draft:148 says the E19 harness band is applied to AI Coding Daily; the engine applies it to Bug Hunt and a Terminal-Bench gap fill only.**
  - Text: "to every agent-run leaf (Bug Hunt, AI Coding Daily and a Terminal-Bench gap fill)", and later "that a terminal-benchmark spread transfers to Bug Hunt and AI Coding Daily".
  - Data: `agent_run_leaves` (`value_v3.py:4490`) returns only `bugHunt` and a tbench.ai `terminalBench`. The branch's own rule in `scenarios.namedBranches` reads "each agent-run leaf (Bug Hunt, and Terminal-Bench when it is a tbench.ai gap fill…)". The branch is unevaluable today, so no output differs.
  - The same line's premise ("Bug Hunt runs on vendor CLIs, AI Coding Daily on a harness chosen per model") and draft:179 ("Bug Hunt, AI Coding Daily and a tbench.ai gap fill measure model+harness stacks") omit VulcanBench, which draft:80 says runs "each model in its vendor's own agent CLI".
  - On main: yes.
  - Fix, src:148: "to every agent-run leaf the branch registers (Bug Hunt and a Terminal-Bench gap fill; AI Coding Daily and VulcanBench, also run in agents, are not stressed)", and "transfers to Bug Hunt". Fix, src:179: "Bug Hunt, AI Coding Daily, VulcanBench and a tbench.ai gap fill measure model+harness stacks". Whether the band should cover the other two leaves is a rule question, not raised here.
- **L3. draft:162, E62 matched panel names two independent leaves per ranking; the data has three and four.**
  - Text: "(Bug Hunt with LiveBench 2.0 Overall, or Bug Hunt with AI Coding Daily; …)".
  - Data: `disjointEvidenceAgreement.retainedLeaves.independent` is Bug Hunt, LiveBench 2.0 Overall and VulcanBench in the max-effort ranking, and Bug Hunt, AI Coding Daily, VulcanBench and Argo-Bench in the AI Coding Daily ranking.
  - On main: yes.
  - Fix, src:162: "(Bug Hunt, VulcanBench and LiveBench 2.0 Overall, or Bug Hunt, VulcanBench, AI Coding Daily and Argo-Bench; …)".
- **L4. draft:162, the O59 source-clock list omits two of the seven clocked sources.**
  - Text: "every non-AA quality source (LiveBench 2.0, AI Coding Daily, the Bug Hunt scoreboard, tbench.ai and Cognition's FrontierCode 2.0 board, O153)".
  - Data: `sourceClocks` has seven entries; VulcanBench and Argo-Bench are the other two.
  - On main: yes.
  - Fix, src:162: add "VulcanBench, Argo-Bench," after "AI Coding Daily,".
- **L5. draft:116, the single-leaf-source list omits VulcanBench and Argo-Bench.**
  - Text: "a single-leaf source (Bug Hunt Bench; LiveBench 2.0 Overall in the max-effort ranking; AI Coding Daily in its ranking) coincides with its leaf's branch".
  - Data: `deletionSensitivity` has `leave-out:vulcanBench` in both rankings and `leave-out:argoBench` in the AI Coding Daily ranking, and only one leave-source-out branch (Artificial Analysis).
  - On main: yes.
  - Fix, src:116: "(Bug Hunt Bench and VulcanBench; LiveBench 2.0 Overall in the max-effort ranking; AI Coding Daily and Argo-Bench in theirs)".
- **L6. draft:80 and draft:83 give board dates older than the captured boards' own.**
  - draft:80: "with every column as published (last update 2026-11-24)". `sources.vulcanBench.updated` is 2026-12-15; at v3.13.0 its basis reads "Amazon Ergo and Muse Ember 1.1 added on request 2026-12-09/15". The Muse Ember 1.1 rows that rank it come from those additions, so the board changed after the archive.
  - draft:83: "the board (data of 2026-11-20)". `sources.argoBench.updated` is 2026-12-22 (2026-12-14 at v3.13.0), and the 2026-12-26 capture adds ten cohort records.
  - draft:92 repeats both dates, but as the dated O230 and O231 record, which is correct there.
  - On main: yes.
  - Fix, src:80: "(last update before the archive 2026-11-24; rows were added on request until the board's own date of 2026-12-15)". Fix, src:83: "the board (v1.4.3; data of 2026-12-22 at this capture)", both dates as source-clock placeholders (`{{fig:source.vulcanBench.updated}}`, `{{fig:source.argoBench.updated}}`).
- **L7. draft:55, "the mark" after two marks.** New with the L6 fix; not on main. The sentence now names two marks, then says "a narrower search … is logged with the mark" and defines only `singleProvider`. A reader can still recover the meaning. Fix, src:55: "is logged with one of the two marks", and after "so the 2026-10-31 search of two providers carries it" add "; `targetedCells` marks a search of named model and plan cells".

## E380 (owner-pending)

- **Marked** at draft:63 and draft:184: "editor proposal, pending owner ratification at v3.14.0; if the owner declines, these rows return to G and this release holds".
- **Rule text.** Against cfad58e2, the passage from the E380 heading to the O58 heading differs only in the pending mark, "(above, below or inside)", "could not be cleared by any step of ours", the "today" sentence and the two "E380 proposes to limit that remedy to anchor-eligible rows" clauses. Between f440a974 and 7ab77707 only the "today" sentence changed. The rule is not deleted, accepted or reworded.
- **Absent:** "as amended by E380".
- **Gate data.** `releaseHold.hold` is false. The three Fable 5.2 rows are the only `valuationOutsideGate` rows; none is in the AI Coding Daily ranking.
- **For the owner, no fix proposed.** N5 of round 2 stands: the clip-gate sentence just before the heading ("the valuation-outside rows E380 sets outside the gate … E380, 2026-12-27") still states E380 as operative. I found no new evidence on it.

## Checked and correct

- **Lines 101–111.** S1T task counts match the engine: FrontierCode 132, Terminal-Bench 66, GDP.pdf 100, AutomationBench-AA 100, Terminal-Bench-Science 70, HLE-Diamond 1,000, FrontierPhysics 54, Omniscience 3,000, Bug Hunt 105, the seven LiveBench category counts, and AI Coding Daily n = 8 with p = points ÷ 80. The narrow reading matches `aicdNarrow`: 3.72 to 2.87 API and 2.83 Plan, 2 of 9 on each basis. `sourceIntervals` lists only Terminal-Bench's.
- **Lines 113–116.** Independent weight is 33% and 33%. The basket-scope branch retains 83.3%. No publisher has two independently run leaves. Deletion branches are as registered, apart from L5.
- **Line 117.** τ_b 0.38 on 10 with the warning; like-for-like 0.96; the max-effort check is undefined on 5 against a floor of 8, and `labelGate` withholds its labels under O187.
- **Lines 118–158.** Bar currency is 4, 3, 2 of 5 and 8, 6, 4 of 10. Noise margins are 3.9 and 4.9. Label reach is 1 against 1 and 5 against 6, with GPT-6.2 Sol (low) the setter. The costed ladders equal the frozen ones. The other paragraphs are rules and fixtures with no current-release figure.
- **Line 162.**
  - Capture: 2026-12-26T22:54:29Z, the first under Index v5.1.1 (v3.12.0 and v3.13.0 were under v5.0.2), 112 selected, 108 plotted, and the vertex entrants and exits as `aa.vertexChanges`.
  - Banded split: GPT-6 Luna at medium and high through the banded record, Luna (low) and Muse Ember 1.1 flat, and the three Fable 5.2 rows at outcome (4).
  - "Today none" for post-cutoff captures and cutoff-day rows.
- **Lifecycle table and lines 164–174.** Rules only; consistent with draft:55 and draft:162.
- **Line 179.**
  - Plan rows: 0 of 5 and 0 of 10 without a Plan row; 2 of 5 and 10 of 10 flagged; 0 and 5 in a fault window.
  - Coverage: Coding Agent Index 4 of 10; 5 and 10 ranked of 41, 26 in neither, 21 in no ranking; 8 of 38 at v3.13.0, "dropped"; ranking agreement on a panel of 0.
  - The reset list equals `evidence.meterResets`.
- **Line 184.** The ledger line is main's r248 line byte for byte, plus the r249 entry (65,631 against 64,680 characters; the first difference is at the start of "r249"). The r249 entry agrees with the body: FrontierPhysics key and field, 54 tasks, AutomationBench-AA v1.5 at 100, `frontiercode20`, a14 against a15, and the E380 pending mark.
- **Lines 1–100, re-read.** Every "today" figure I checked matches `figures.json` and `scores.json`:
  - Cohort: 28 = 17 + 11 plotted, 13 retained, 41 in all, in 9 and 12 families.
  - Ranked and listed: 20, 5 and 10 ranked; 36 and 31 listed.
  - Bars: 63.2 / 65.5 / 68.2 and 42.6 / 47.4 / 57.3; family bars 68.2 and 22.6.
  - Separability: 3 of 4 and 2 of 9.
  - Cost allocations: 179%, 201%, −64% and −82%.
  - Exchange rates: 2.97, 3.54, 3.00 and 4.95.
  - Admission: 7 and 6 components, thresholds 4 and 7, 127 and 63 alternatives.
  - FrontierCode cross-source: 0.78 on 28.
  - Leaf weights in the table.
  - Search: staged search 2026-12-17, cutoff 2026-12-26.
- **Renders and tests.** `draft-r249.md` and `perplexity/draft-r249.md` are byte-identical. `perplexity/changes-r249.md` carries each of the seven new wordings once. `tests/test_draft_r249.py`: 36 passed. The worktree is clean.
- **Rejected items.** L11, L12c, L13 and N5 are untouched, and nothing above re-raises a logged objection.

## Not checked

- Lines 118–158 and 164–174 against the engine's code. I read them in full for current-release claims and internal consistency, and checked `agent_run_leaves` and the S1T SD path only.
- The pre-r249 part of the ledger line against git history, beyond its identity with main's r248 line.
- draft:179 "its coding share is far lower than the max-effort ranking's" (the basket coding share is not in the files I read).
- Whether OpenAI's shared allowance was in fact live on 2026-12-14. I checked the registry record and the 2026-12-17 research README, not the archived release notes.
- `methodology.md`, README and changelog wording, including twins of L1 to L6.
- The `draft_figures check` lint and `tests/test_draft_figures.py` (not in this round's allowed commands).

New High/Medium findings: 0
