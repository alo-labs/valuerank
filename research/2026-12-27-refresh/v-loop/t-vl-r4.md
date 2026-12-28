# Triage: V-loop round 4 (vl-r4.md, Verifier Ember 1.1 Max, HEAD 1b6d1b80)

Triager: Opus 5.5 at Medium effort. I am independent of the Verifier and of any fixer. This is read-only work, and this file is my only edit.

What I checked against the files:
- `git show --stat 1b6d1b80` and `git status` and `git diff subagent-model-scores.csv` in the working tree.
- `release/real-7.2b/cloud-verify-1b6d1b80-report.md` (uncommitted) and `ls release/real-7.2b/verify-cloud-*`.
- `release/decision-list-draft.md:98`.
- `valuerank/value_v3.py:1119-1236` (`chart_rows`, `carried_ids`, the E370 guard) and `valuerank/basket.py:124-126` (`CHART_COMPONENTS = ("itbench-aa",)`).
- The rows for the five stubs in `data/v3_configuration_map.json`.
- The `listedIndicative` cost fields in `data/scores.json`, across all three tracks.
- `AGENTS.md:19`, and the prior verdicts in `t-vl-r1..r3.md`.
- Test run: `tests/test_carried_stubs.py` gave 14 passed.

## Verdicts

| # | Finding | Rating | Verdict | Reason (checked) |
|---|---|---|---|---|
| N0 | New objections: none | n/a | n/a | My own checks found nothing new at 1b6d1b80. In all three tracks, the five stubs have `workload`, `api.costUsd` and `plan.costUsd` set to None. Ranked rows with costs are unaffected. |
| C1 / OQ1 | Criterion 5 is not proven at the final head, and it is unclear whether the cloud verify at 1b6d1b80 will land before merge | Low | REJECT (already decided: round-1 O1, round-2 C1) | The fact checks out. `cloud-verify-1b6d1b80-report.md` exists, uncommitted, and gives test:py 2460 passed with no coverage (PyPI blocked), test:js 372 passed at 100%, test:e2e 37 passed, verify:docs clean, `draft_figures check` passed, and a clean tree. The 2460 is 2458 plus the 2 tests added by x-stubnull, so the count is consistent. The committed `verify-cloud-*.md` record is still only `7523d824`. The binding O1 fix (record it as `verify-cloud-<final-sha>.md` at the final head, with Python coverage measured by GitHub CI on the draft PR) already covers this, so there is no new defect. A later commit that touches only records (`research/`, the CSV) does not change code or published outputs. Any commit that touches code or data needs a new cloud run. |
| C2 | The five E380 commits do not revert cleanly as a set | Low | REJECT (repeat; t-vl-r2 C2, t-vl-r3 V-O1) | The Verifier's trial at 1b6d1b80 gives the same result as the recorded one: the revert stops at d5178b1b. The order note at `decision-list-draft.md:98` is accurate. |
| C3 | CSV has duplicated runs (3 pairs) | Low | REJECT (repeat; t-vl-r1 O4) | No new evidence. No key that existed before has a higher count. |
| C4 | "(owner-pending)" is missing from 3 E380 commit subjects | Low | REJECT (repeat; t-vl-r1 O5) | No new evidence. |
| C5 = L2 | The 03:55Z bullet keeps its original unqualified "revert cleanly" clause | Low | ACCEPT (optional editorial; fold into the next records commit) | `decision-list-draft.md:98` still reads "7523d824, cc3fb87b and 33441daa revert cleanly", and the appended "Re-checked at f86cdca2 …" sentence corrects it. The bullet as a whole is true: two trials, the Verifier's and v-stubnull's, reproduce the order. Someone reading only the first clause could try `git revert 33441daa` on its own, but they would hit a conflict, not a wrong result. |
| OQ2 | If the owner answers B on E380, who staffs the hand-resolved revert, re-plan, re-render and verify | Low | REJECT (repeat; t-vl-r3 V-OQ2) | This depends on the owner's answer, due 2027-01-02T22:54Z (`decision-list-draft.md:7`). The path is recorded at :98. Nothing is wrong now. |
| OQ3 | The AGENTS.md:19 L12 edits await owner confirmation | Low | REJECT (repeat; t-vl-r2 OQ3, t-vl-r3 V-OQ3) | No new evidence. The edits go to the owner with the E367/E368 ratification ask. **Owner-decision flag:** AGENTS.md is the owner's file. |
| L1 | Commit the CSV and v-loop records deliberately | Low | ACCEPT, already done | `1b6d1b80` commits the 8 round-3 v-loop records, the CSV (+8) and the decision-list line, separately from the code fix `0864cba6`. Since then the working tree has CSV +2 rows plus the untracked `vl-r4.md`, `val-r4.md`, the cloud report and this file. These are new round-4 records, so it is the same hygiene item again, not a defect. Commit them in one deliberate records commit, with the cloud report as `verify-cloud-<final-sha>.md` under O1. |
| L3 | The E370 guard nulls only the agent record, so a chart label on a carried id could reintroduce a subset cost | Low | ACCEPT as a deferred follow-up (not needed for v3.14.0) | Checked: `basket.CHART_COMPONENTS` is only `("itbench-aa",)`, and all five stubs have `itbench-aa: None` in `v3_configuration_map.json`. gpt-6.1-sol's `frontiercode` label is not a chart component since O137. Today's output is correct, and the only risk is from a future edit to the map. |

## Fixes (all Low, none blocking)

- **L2 / C5 (records only, no test):** in `research/2026-12-27-refresh/release/decision-list-draft.md:98`, change "Verified by a revert trial at adfcc9d0 … 7523d824, cc3fb87b and 33441daa revert cleanly;" to "… 7523d824, cc3fb87b and 33441daa revert cleanly only in that reverse-chronological order (33441daa alone conflicts in valuerank/value_v3.py);". Keep the rest of the bullet.
- **L3 (deferred, post-release or the next code commit):** add a test-only invariant to `tests/test_carried_stubs.py`: for every id in the committed snapshot with `carried: true`, `data/v3_configuration_map.json` rows[id][slug] is None for every slug in `basket.CHART_COMPONENTS`. Today's data already satisfies it, so this guards against regression and has no red-first step. The alternative is to extend the guard in `value_v3.assemble()`: pass `{slug: None …}` chart labels for `carried_ids`. Red first, a synthetic carried stub given an `itbench-aa` chart label must produce `components == {}`. Only the alternative changes code. After it, regen must show no data change, and the final-head verify must be rerun.
- **L1:** no fix needed. Commit the round-4 records and the verify record deliberately (see L1 above).

## Flags

- No finding here changes an owner decision. OQ3 (AGENTS.md L12) and OQ2 (E380 B path) already sit with the owner. E380 is still owner-pending and held from merge.
- If the L3 alternative (extending the guard in code) is chosen, it moves the head after 1b6d1b80, and the cloud verify must be repeated at the new head. The test-only option does the same, because it adds a test. Deferring both keeps 1b6d1b80 as the candidate code head.

## Assessor

The Verifier's run was adequate for its scope. It checked all 10 criteria and the extra checks against files and commands: a byte-clean pinned regen in a throwaway tree, `check_gate.py`, a fresh revert trial at 1b6d1b80, test-weakening counts over `88771952..HEAD`, and 256 targeted tests. It also confirmed the round-3 fix in all three tracks. My own checks found nothing it missed.

Round clean: YES
Verifier run adequate: YES
