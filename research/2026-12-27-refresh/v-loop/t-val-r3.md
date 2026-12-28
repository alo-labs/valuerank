# Triage: Val-loop round 3 (val-r3.md, HEAD f86cdca2)

Triager: Opus 5.5, Medium effort. Independent of the Validator and of any fixer. Read-only: this file is the only edit.

## Verdicts

| # | Finding | Rating | Decision | On origin/main? / in scope? | Checked against |
|---|---|---|---|---|---|
| 1 (+ Orchestrator objection) | The five E370 stubs carry a Coding Agent Index–only API/Plan cost in the Frontier Leaders ranking, shown under "per basket run" and marked `costAvailable: true` | **Medium** (the Validator said Low) | **ACCEPT. Direction: null the stub costs in every ranking** | New in v3.14.0: on main these ids were full-basket rows on workload 2774…, not stubs. The cost has been in scores.md since adfcc9d0, and f86cdca2 added `costAvailable: true`. In scope. | `data/scores.json` `v3Tracks.max.listedIndicative`: gpt-6.1-sol has workload `f3102c4ac64a6a36`, api 485.12, plan 45.04, costScore null. The other four stubs are the same ($387.12 to $1,647.65). `v3` and `aicd` have workload None and cost None. scores.md:156-160 prints them under "API cost (USD per basket run)" next to full-basket rows. `max.workloads` has only 2774… (7 components), so f3102… is the CAI component alone. `site/data/rankings-max.json` has `coverage.costAvailable: true` from viewmodel.py:319. Ledger.md:3301 says "listed with no AA-sourced leaf or cost". Changelog.py:53 says "with no AA leaves". PLAN WBS 2.1 (:196) says a carried id publishes "no AA-sourced leaf, no cost". |
| 2 | The round-2 fix record (`v-fixes-r2.md`) and one `subagent-model-scores.csv` row are uncommitted | Low | ACCEPT (record) | New. In scope (housekeeping). | `git status --porcelain` shows `M subagent-model-scores.csv` and `?? research/2026-12-27-refresh/v-loop/v-fixes-r2.md`. It is not in `git ls-files`. |
| OQ1 | Should objection 1 go into this candidate, given it moves the head and the cloud verify? | — (follows #1, Medium) | ACCEPT: yes, fix it now | — | Nothing merges, tags or releases until the owner answers E380. A new head therefore costs only a re-render and a re-verify, not a release slip. Publishing a known false E370 statement does. |
| OQ2 | Should the E370 ledger wording describe the per-ranking behaviour? | Low | REJECT | — | With the accepted null direction, E370 is true as written in every ranking. Ledger.md:3301 needs no change, and the owner ratifies exactly what is published. |
| E380 marker (brief) | Should the published text mark E380 pending? | — | No finding | — | t-val-r1 #3 already rejected a published "pending" marker (binding), and there is no new evidence. The ledger carries "(pending owner ratification)" and the decision list carries the item. |

## Why #1 is Medium, not Low

- **The figure is wrong for its label.** The heading says "USD per basket run", but the five figures are one component out of seven. A reader comparing GPT-6.2 Astra (medium) at $387.12 with GPT-6.2 Sol (medium) at $435.17 in the same table will conclude the wrong thing about relative cost.
- **The published decision text is false for one ranking.** E370 as put to the owner, the changelog and the PLAN contract (WBS 2.1) all say the stubs have no cost.
- **What limits the harm:** no rank, anchor, label, cost score or value moves. f3102… has no frozen anchors, so costScore and value are null. So it is not High.

## Fix for #1 (direction: null the costs, at the source)

Why this direction:
- It matches PLAN WBS 2.1 and E370 as the owner will ratify them.
- It matches what the common and AI Coding Daily rankings already publish.
- It changes no owner decision.
- The other direction (reword E370 and the changelog, and label subset-workload costs) would change the wording of an owner-pending decision and depart from the PLAN contract. **Flag: that direction would change an owner-pending decision text.** I do not accept it.

The steps:
1. **Red test first.** In `tests/test_carried_stubs.py`, add `test_carried_stub_takes_no_coding_agent_index_cost`:
   - When the assembly in `valuerank/value_v3.py` is given a carried stub (snapshot page `carried: true`) together with an exact Coding Agent Index record, the row's components must be `{}` and `cost.costUsd` must be None.
   - Equivalently, a data-level assertion: for each of the five E370 ids, every track's `listedIndicative` entry has `workload is None`, and `api.costUsd` and `plan.costUsd` are None.
   - It must fail on f86cdca2: the max track currently gives 485.12 for gpt-6.1-sol.
2. **Change.** In `valuerank/value_v3.py`, in the per-configuration loop, the `row_components(...)` call at about :1234-1237 currently passes `agent_records.get(agent_labels[model_id])`. Pass `None` instead when `model_id in carried_ids` (`carried_ids` is already computed at :1222). Add the comment "E370: a carried stub takes no AA-sourced cost, the Coding Agent Index included."
   - Leave the manifest's exact registration alone (the O64 closed world stays intact).
   - A narrower fallback is acceptable if the guard at the source breaks a check: null `entry[basis]["costUsd"]` for carried ids in `listed_indicative` (:2949).
3. **Re-render** (pinned rebuild: build_scores, emit_docs, site.build, draft_figures). Expected effects:
   - scores.md:156-160 cost cells become "—".
   - `rankings-max.json` `costAvailable` becomes false for the five stubs.
   - Any `diagnostics` mention of the stubs updates.
   - Ranks, anchors and labels are unchanged; confirm with a diff of `rankedModelIds`, the ranks and `anchors` before and after.
   - Update any golden test pinned to the old cells, then re-run the cloud verify on the new head.

## Fix for #2

Commit `research/2026-12-27-refresh/v-loop/v-fixes-r2.md` and the `subagent-model-scores.csv` row with the next head. Commit this round's untracked `val-r3.md` and `vl-r3.md` with them. No code change, no test.

## Assessor: was the Validator's run adequate?

Yes:
- It did a pinned rebuild in a clean `git archive` copy, with byte-for-byte reproduction and `draft_figures check` returning 0.
- It ran 12 targeted test files.
- It diffed data, site and code from adfcc9d0 to HEAD.
- It checked each round-2 fix against the artefacts.
- It found the one real new inconsistency, with arithmetic I re-derived from the data.

It under-rated objection 1 (Low rather than Medium), but its evidence was complete and correct.

Round clean: NO
Validator run adequate: YES
