# Triage: V-loop round 3 (vl-r3.md, Verifier Ember 1.1 Max, HEAD f86cdca2)

Triager: Opus 5.5, Medium effort. Independent of the Verifier and of any fixer. Read-only: this file is my only edit.
I checked against the files: `data/scores.json` (common `v3`, `v3Tracks.max`/`.aicd` `listedIndicative`, `workloads`, `admission`), `site/data/rankings-max.json`, `valuerank/site/viewmodel.py:314-321,524-529`, `valuerank/value_v3.py:357-368,1118,1222-1238,2949-2965`, `data/aa/coding_agents_manifest.json:217-252`, `data/aa/coding_agents_capture.json`, `valuerank/site/changelog.py:53`, PLAN.md:99,196,531-544, `release/decision-list-draft.md:14,98`, `tests/test_carried_stubs.py`. I also ran a revert trial in a throwaway clone at f86cdca2 (`/tmp`, since removed).

## Verdicts

| # | Finding | Rating | Verdict | Reason (checked) |
|---|---|---|---|---|
| OR1 | Orchestrator / Validator r3 Obj 1: the five E370 stubs carry API and Plan cost in the max `listedIndicative`, and `rankings-max.json` shows `costAvailable: true` | **Medium** | **ACCEPT. Direction: null the stub costs** | Confirmed. In `v3Tracks.max.listedIndicative` the stubs have workload `f3102c4ac64a6a36` and non-null `api.costUsd`/`plan.costUsd`: gpt-6.1-sol 485.12/45.04, gpt-6.2-astra 1647.65/152.96, -high 763.72/70.90, -medium 387.12/35.94, -xhigh 1029.73/95.59. Their `costScore` and `value` are null. Common and aicd give null on every cost field. The source is the exact CAI rows (manifest :217-252, capture 2026-12-26, e.g. `Codex - GPT-6.1 Sol (Max)` totalCostUsd 439.19). These enter through `row_components(page, agent_records.get(...))` at value_v3.py:1234, and only max admits coding-agent-index (5/5). `viewmodel.listed_coverage` (:319) then sets `costAvailable` from `api.costUsd`. This breaks the contract: PLAN.md:99 (E370 "listed with **no AA-sourced leaf or cost**"), PLAN.md:196 (WBS 2.1 red test "a carried id publishes no AA-sourced leaf, no cost"), decision-list-draft.md:14 (the E370 card shown to the owner) and changelog.py:53. It is published data that contradicts the published text, so it is an honesty defect. No ranked figure, anchor, label or hold changes, so it is Medium rather than High. |
| V-O1 | E380 revert record is stale at HEAD | Low | ACCEPT | Reproduced. At f86cdca2, `git revert 33441daa` alone leaves `UU valuerank/value_v3.py`. Reverting 7523d824, then cc3fb87b, then 33441daa in that order is clean. decision-list-draft.md:98 still says the three "revert cleanly", from the trial at adfcc9d0. |
| V-OQ1 | Uncommitted v-fixes-r2.md / CSV row before the final-head verify | Low | REJECT (covered) | Records only, no code or data. The binding round-1 O1 already requires the verify record at the final release head (`verify-cloud-<final-sha>.md`). OR1's fix adds commits anyway, so f86cdca2 cannot be the final head. |
| V-OQ2 | Who staffs the hand-resolved revert if the owner answers B on E380 | Low | REJECT | This waits on the owner's answer (decision-list :7, due 2027-01-02T22:54Z). The path is recorded at :98. Nothing is wrong now. |
| V-OQ3 | AGENTS.md:19 L12 edits await owner confirmation | Low | REJECT (repeat) | Already rejected in t-vl-r2.md OQ3, and the Verifier brings no new evidence. decision-list-draft.md:82 and :100 carry it for the owner. |
| Carried 1–4 | Criterion 5 pending; E380 set revert; CSV duplicates; "(owner-pending)" subjects | — | Not re-rated | Already decided (t-vl-r1 O1/O4/O5, t-vl-r2 C2). No new evidence apart from V-O1's wording. |

## Fixes

**OR1 (Medium): null the stub costs.**
- **Code:** `valuerank/value_v3.py`, the row loop near :1234. A carried id (`model_id in carried_ids`, the set built at :1222) gets no CAI record: pass `None` instead of `agent_records.get(agent_labels[model_id])` to `row_components`. Chart rows have no stub labels today; leave them as they are but cover them in the test. The result for carried rows: `cost.costUsd` and `plan.costUsd` are None in every track, and the workload becomes null, as in common and aicd.
- **Red first:** add a test to `tests/test_carried_stubs.py` that assembles the max track (or calls the row-building path) with a carried stub that has an exact CAI record. Assert that its `listedIndicative` entry has `api.costUsd is None` and `plan.costUsd is None`. This must fail at f86cdca2.
- **Site test:** in `tests/test_site_viewmodel_pages.py`, near :325, assert `coverage.costAvailable is False` for the five stubs in every track.
- **Regenerate:** run the pinned `release/regen.sh`. Expected diff: the five max `listedIndicative` entries, `site/data/rankings-max.json` (5 × `costAvailable`) and the matching model pages. Frozen a15 anchors, ranked rows and the 230 draft figures should not change; check this byte-for-byte outside those entries. If more changes, stop and report.
- **Verify:** after this, the final-head verify (round-1 O1) must run at the new head.
- **Why not the other direction:** narrowing the E370 text and changelog to allow "subset-workload costs" would change E370. That is an editor decision pending owner ratification, and the owner has been shown it as "no AA sourced leaf or cost" (decision-list :14). It would also publish a partial-basket (CAI-only) cost beside full-basket costs, under a label claiming that such costs are valid. **That direction changes an owner-facing decision. Nulling does not.** The Advisor's consult and the Orchestrator's choice of direction still stand. If narrowing is chosen anyway, it has to go to the owner as an amendment of E370.

**V-O1 (Low).** In `research/2026-12-27-refresh/release/decision-list-draft.md:98`, change "7523d824, cc3fb87b and 33441daa revert cleanly" to "at f86cdca2, 7523d824, cc3fb87b and 33441daa revert cleanly only in that reverse-chronological order (33441daa alone conflicts in valuerank/value_v3.py)". Keep the d5178b1b/8b54a533 conflict lists. This is a record change, so no test.

## Flags
- OR1: the accepted direction (nulling) changes no owner decision. The rejected direction (narrowing) would change E370 and needs the owner.
- Fact from the brief, not verified: the cloud verify report (at adfcc9d0 or f86cdca2) is not in the repo. `release/real-7.2b/` has no `verify-cloud-f86cdca2.md` or `verify-cloud-adfcc9d0.md`. So criterion 5 stays open under round-1 O1 until the record is committed at the final head.

## Assessor
The Verifier's run was adequate for its scope. It checked all 10 criteria against files and commands: a byte-clean pinned regen in a throwaway tree, `check_gate.py`, a revert trial and 288 targeted tests. Its one objection reproduces. It missed OR1, but OR1 is a WBS 2.1/E370 contract detail inside one track's listed-row payload, not one of the acceptance-criteria checks it was asked to run, so the miss does not make the run inadequate.

Round clean: NO
Verifier run adequate: YES
