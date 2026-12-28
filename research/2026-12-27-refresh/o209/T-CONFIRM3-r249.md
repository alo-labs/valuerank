# Triage: O209 confirmation round 4 of r249 (CONFIRM3, HEAD 7ab77707)

I am the Triager (Opus 5.5, Medium). I work independently of the Advisor and of every fixer, and I edit only this file. I read `o209/CONFIRM3-r249.md` against committed HEAD 7ab77707 (the worktree is clean apart from `subagent-model-scores.csv`, which is not part of the draft).

What I checked it against:
- `data/swe_tracks.json` `sources.vulcanBench`, `sources.argoBench` and `sources.aiCodingDaily`, at HEAD and at v3.13.0. VulcanBench records carry `stderr`.
- `valuerank/value_v3.py:4097-4098` (`sampling_sd` returns a source's `stderr`; its comment still says "Vals'") and `:4490` `agent_run_leaves` (Bug Hunt plus a tbench.ai Terminal-Bench only).
- `data/scores.json`:
  - `sourceClocks`: seven entries, VulcanBench and Argo-Bench among them.
  - `disjointEvidenceAgreement.retainedLeaves.independent`: ValueRank {bugHunt, vulcanBench}, max {bugHunt, livebench2Overall, vulcanBench}, aicd {bugHunt, aiCodingDaily, vulcanBench, argoBench}.
  - `deletionSensitivity`: leave-out:vulcanBench in max and aicd, leave-out:argoBench in aicd, and a single leave-source-out (Artificial Analysis).
  - the harness branch in `namedBranches`.
- origin/main (88771952) `draft-r248.src.md`. Each L1–L6 sentence is present there verbatim, and the L7 wording is not.
- `valuerank/draft_figures.py`: the lint, and the `source.<leaf>.updated` figures at :230.

Binding inputs:
- `T-REVIEW-r249.md`, `T-CONFIRM-r249.md`, `T-CONFIRM2-r249.md` and the ladder triage log.
- No L1–L7 repeats a logged objection. Round 1's Advisor listed draft:80's "last update 2026-11-24" under Not checked only, so no prior triage decided it.

## Round-3 items (M1, L1–L6)

I agree all seven are FIXED. HEAD's draft:58, 55, 34, 98, 79 and 100 carry the triaged wording. The E380 pending mark appears twice and "as amended by E380" is absent. Between f440a974 and 7ab77707 the only E380-passage change is the "today" sentence.

## Objections

| # | Rating | Verdict | On main? | In scope? | Check against the real files | Minimal fix (red test first in `tests/test_draft_r249.py`) |
|---|---|---|---|---|---|---|
| L1 | **Medium** (Advisor: Low) | ACCEPT | Yes (r247/O230) | Yes. Wording only, and no owner decision changes: O230's published-SE reading is already in the data and in draft:80 | `sources.vulcanBench.sampling` = publishedStandardError, every VulcanBench record has `stderr`, and `sampling_sd` returns it. VulcanBench is a 10-point leaf in all three rankings. draft:114 flatly states that S1T reads *no* source-supported uncertainty and that "the leaves use task-count approximations". draft:108, the stream's per-leaf specification, names neither VulcanBench nor Argo-Bench (210, binomial share). A reproducer following 108/114 would model VulcanBench as a 23-task binomial and get different noise bands and separability than published. That is a reproducibility fault in the spec, and draft:80 contradicts it. So it rates above polish | **src:114**: replace "and since O225 S1T reads no source-supported uncertainty (Vals' published standard error for Vibe Code Bench was the one, E236); the leaves use task-count approximations" with "and S1T reads one source-supported uncertainty, VulcanBench's published per-row standard error (O230; Vals' for Vibe Code Bench was the other until O225, E236); the other leaves use task-count approximations". **src:108**: immediately before "and AI Coding Daily with n = 8", insert "VulcanBench from a normal with its published per-row standard error (O230), Argo-Bench with n = 210, its mean task score read as a binomial share (an assumption, O231),". **src:89** (dated O225 bullet): "and no source-supported standard error" → "and had no source-supported standard error until O230 added VulcanBench". Red first: assert that "S1T reads one source-supported uncertainty, VulcanBench's published per-row standard error" and "Argo-Bench with n = 210" are in the body, and that "S1T reads no source-supported uncertainty" is absent. Then run the draft_figures check (no new literal counts: "n = 210" and "one" are not lint counts). |
| L2 | Low | ACCEPT | Yes | Yes, wording only. The branch is unevaluable, so no output differs | `agent_run_leaves` returns bugHunt and a tbench.ai terminalBench only. The registered rule says "Bug Hunt, and Terminal-Bench when it is a tbench.ai gap fill". draft:148 adds AI Coding Daily. draft:148's premise and draft:179 omit VulcanBench (vendor CLIs, per draft:80) | **src:148**: "to every agent-run leaf (Bug Hunt, AI Coding Daily and a Terminal-Bench gap fill)" → "to every agent-run leaf the branch registers (Bug Hunt and a Terminal-Bench gap fill; AI Coding Daily and VulcanBench, also run in agents, are not stressed)"; "transfers to Bug Hunt and AI Coding Daily" → "transfers to Bug Hunt". **src:179**: "Bug Hunt, AI Coding Daily and a tbench.ai gap fill measure" → "Bug Hunt, AI Coding Daily, VulcanBench and a tbench.ai gap fill measure". Red first: pin the new phrases and ban "(Bug Hunt, AI Coding Daily and a Terminal-Bench gap fill)". Flag: whether the band *should* cover AI Coding Daily and VulcanBench is a rule question (E19/E227, O37 context), not decided here. |
| L3 | Low | ACCEPT, amended | Yes | Yes | The rule clause ("every independently executed leaf of the ranking") is right. Its parenthetical examples are stale for max and aicd and omit the ValueRank ranking entirely ({bugHunt, vulcanBench}) | **src:162**: "(Bug Hunt with LiveBench 2.0 Overall, or Bug Hunt with AI Coding Daily;" → "(Bug Hunt and VulcanBench in the ValueRank ranking, with LiveBench 2.0 Overall in the max-effort ranking, and with AI Coding Daily and Argo-Bench in the AI Coding Daily ranking;". This is broader than the Advisor's text, which missed the ValueRank ranking. Red first: pin it and ban "Bug Hunt with LiveBench 2.0 Overall, or Bug Hunt with AI Coding Daily". |
| L4 | Low | ACCEPT | Yes | Yes. The build enforces clocks from `sourceClocks` (seven), so the fault is only in the text | Two of the seven clocked sources are missing from the list | **src:162**: "(LiveBench 2.0, AI Coding Daily, the Bug Hunt scoreboard" → "(LiveBench 2.0, AI Coding Daily, VulcanBench, Argo-Bench, the Bug Hunt scoreboard". Pin it. |
| L5 | Low | ACCEPT, amended | Yes | Yes | `deletionSensitivity` has leave-out:vulcanBench (every ranking) and leave-out:argoBench (aicd); neither is in the single-leaf-source list | **src:116**: "(Bug Hunt Bench; LiveBench 2.0 Overall in the max-effort ranking; AI Coding Daily in its ranking)" → "(Bug Hunt Bench and VulcanBench; LiveBench 2.0 Overall in the max-effort ranking; AI Coding Daily and Argo-Bench in the AI Coding Daily ranking)". Pin it. |
| L6 | Low | ACCEPT | Yes | Yes | `sources.vulcanBench.updated` is 2026-12-15, and v3.13.0's basis records Amazon Ergo and Muse Ember 1.1 "added on request 2026-12-09/15", after the archive. So "every column as published (last update 2026-11-24)" wrongly implies the leaf is frozen at 11-24. `sources.argoBench.updated` is 2026-12-22 (v1.4.3), not "data of 2026-11-20". draft:92's dated O230/O231 record is correct as history | **src:80**: "with every column as published (last update 2026-11-24)" → "with every column as published (last update before the archive 2026-11-24; rows were added on request until the board's own date of {{fig:source.vulcanBench.updated}})". **src:83**: "the board (data of 2026-11-20)" → "the board (v1.4.3; data of {{fig:source.argoBench.updated}} at this capture)". Both markers exist (`draft_figures.py:230`). Red first: pin both rendered strings ("until the board's own date of 2026-12-15", "data of 2026-12-22 at this capture") and ban "the board (data of 2026-11-20)". |
| L7 | Low | ACCEPT | No (new with round-3 L6) | Yes | draft:55 names two marks, then says "logged with the mark" and defines only `singleProvider` | **src:55**: "is logged with the mark and does not move the cutoff" → "is logged with one of the two marks and does not move the cutoff"; after "so the 2026-10-31 search of two providers carries it" insert "; `targetedCells` marks a search of named model and plan cells". Pin it. |

Twins: none of the L1–L6 phrases appear in `methodology.md`, `README.md` or `site/methodology/index.html` (grep). There is one side note that needs no release fix: the `value_v3.py:4098` comment "Vals' published standard error" is stale in the same way (code comment only).

After the fixes, re-render `draft-r249.md` and `perplexity/draft-r249.md`, regenerate `perplexity/changes-r249.md`, and run `tests/test_draft_r249.py` and the draft_figures check.

## E380 (owner-pending)
- There is no new finding. The pending mark sits at draft:63 and draft:184, the rule text is unchanged, and "as amended by E380" is absent.
- No accepted fix touches the E380 passage.
- N5 stays an owner flag; there is no new evidence.

## Owner-decision flags
- No accepted fix changes an owner decision.
  - L1 and L6 describe O230 and O231 as registered.
  - L2 describes the engine as is. Extending the harness band to AI Coding Daily or VulcanBench would be a rule change and is not proposed.
- O230 (VulcanBench v4) is untouched.

## Assessor
Advisor run adequate: YES. It verified all seven round-3 fixes, re-read lines 101–184 that round 3 skipped, and every L1–L7 claim reproduced against the engine and data. Its "Not checked" list is honest; I closed the twins item (none). Two flaws: it under-rated L1 (a false statement of the S1T noise model, which affects reproducibility), and its L3 and L5 fixes missed the ValueRank ranking's independent and single-leaf sets.

Round clean: NO
Advisor run adequate: YES
