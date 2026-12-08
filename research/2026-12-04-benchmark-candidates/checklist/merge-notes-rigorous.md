# Checklist merge notes, Rigorous pass (stage 05, 2026-12-04)

## What was merged
- Before the merge, the Standard checklist and mapping were copied to `checklist/archive-standard/checklist.json` (66 items, hash 52b8c8981c108f358fd4e0683b26f4d15d3c2341a1a6fb467c15e0ff04e62c56) and `checklist/archive-standard/mapping.json` (109 placements).
- New sources: `valuerank-leaf-rules` (19 capabilities, ValueRank's own leaf rules from AGENTS.md and the handoff), `vulcanbench` (185, 87 unusual) and `cognition-frontiercode-2-0` (84, 37 unusual). 288 capabilities in all.
- Items A1 to A9, B1 to B31 and C1 to C26 are unchanged: same id, group, weight and wording, in the same order. Calibration items (A1, A2, A4, A5, A7, B1, B12, B26, C3, C9, C24) are untouched.
- New items carry `"added": "rigorous"`. The `checklist/mapping.json` file now holds all 397 placements (109 old ones, then 288 new ones). `checklist/mapping-rigorous.json` holds only the 288 new ones.

## Counts
Total: 156 items (66 existing, 90 new).

| Group | must | should | nice | Total |
|---|---|---|---|---|
| A Admission | 6 | 2 | 1 | 9 |
| B Coverage | 0 | 31 | 0 | 31 |
| C Method and reuse | 0 | 1 | 91 | 92 (C1-C26 old, C27-C92 new) |
| D Leaf rules (new) | 0 | 12 | 0 | 12 (D1-D12) |
| E Suite stability (new) | 0 | 10 | 2 | 12 (E1-E12) |
| All | 6 | 56 | 94 | 156 |

Placement of the 288 new capabilities:

| Source | Placed in a new item | Absorbed into an existing item | Dropped | Total |
|---|---|---|---|---|
| valuerank-leaf-rules | 12 | 6 | 1 | 19 |
| vulcanbench | 110 | 69 | 6 | 185 |
| cognition-frontiercode-2-0 | 49 | 33 | 2 | 84 |
| All | 171 | 108 | 9 | 288 |

## Balance check (stage step 5)
New items fed by each source (an item counts for every source that has a capability placed in it):

| Source | New items fed (any) | New items fed by that source alone |
|---|---|---|
| vulcanbench | 65 | 49 |
| cognition-frontiercode-2-0 | 31 | 17 |
| valuerank-leaf-rules | 12 | 8 |

16 new items are fed by more than one source (C27, C28, C33, C42, C44, C45, C64, C77, C78, C87, D3, D6, D8, D12, E3, E7).

VulcanBench supplied most items: its documentation is the longest and covers judging, run protocol and evidence in detail. So the other two sources were checked before rating:
- Cognition's 37 unusual capabilities: 26 have their own new items (e.g. maintainer-written tasks C29, maintainer-set criteria C30, inferred-requirement grading C28, reverse checks on agent-written tests C47, false-negative checks C48, hack reports C49, rubric calibration C50, scope criteria C46, internet-use policy C69, criterion breakdowns C77, all-efforts view D6, rescoring after a scanner change E8, history of superseded models E11). 10 are absorbed into existing items that already test the same thing (cheating scanner, model judge, flag rate and flagged-run replay into C12; 40-hour task building into C1; multi-PR chains into C20; repricing into C19; promotional pricing into C15; open intake into C25). 1 is dropped (vulnerability reports to upstream, see below).
- Leaf rules: the file flags none as unusual. All 19 are covered: 12 have items in group D, 6 are already tested by A1, A2, A3, A9, C2 and C24, and 1 is dropped.
- VulcanBench's 87 unusual capabilities: 53 placed in new items, 31 absorbed, 3 dropped (paid service and packaging details).

## Absorbed (108)
Into existing items, because the item already tests the capability: A1 3, A2 3, A3 1, A4 2, A9 1, C1 2, C2 2, C3 2, C5 6, C6 2, C7 8, C8 7, C9 4, C10 2, C11 5, C12 13, C15 16, C16 2, C17 1, C18 1, C19 1, C20 12, C21 1, C22 1, C23 3, C24 5, C25 2. Main choices:
- C12 (reward hacking or tampering checks, violations scored or reported) takes all run-integrity audits from both boards: solution-lookup scanners, filesystem and web audits, flag rates, incident write-ups, scope blockers on protected files and anti-delegation tests. Its Standard sources already included "retrieving the answer from outside the environment" and a reward-hacking rate, so a separate audit item would have duplicated it.
- C15 (cost per task with the pricing method stated) takes the pricing-method details (list rates, cache, promotional prices, subscription accounting, missing list prices, judging cost excluded) and the cost-quality charts, since CursorBench's cost chart was already placed there.
- C20 (several kinds of work or several quality dimensions) takes the code-quality scoring capabilities (readability, maintainability, lint and complexity, intent recovery) and the task-format descriptions.
- C24 (terms let a public, non-commercial site republish with attribution) takes both boards' terms: Apache 2.0, a no-training condition, and Cognition's personal-use-only terms. The licence gate (G3) records the class; a separate "open licence" item would have duplicated it.
- C5 (dated changelog) takes the per-version write-ups and rename history, because C5's Standard sources already cover versioned history and method-change notes.

## Dropped (9)
- valuerank-leaf-rules-019: the full-coverage rule itself. It is not a board property; the B items measure its effect per configuration.
- cognition-frontiercode-2-0-042: reporting vulnerabilities to upstream maintainers is good practice by the task builders, with no bearing on a leaf.
- cognition-frontiercode-2-0-067: sortable table columns, a page convenience.
- vulcanbench-006: the operating systems the task binaries ship for, a packaging detail.
- vulcanbench-049: per-model advice on which effort to use, guidance for readers rather than a property of the scores.
- vulcanbench-161: a spend estimate in the harness, useful to people who run the suite, not to a public leaf.
- vulcanbench-177, -181, -182: the paid private-evaluation service, its deliverables and its price. A public leaf can use only published results. How published paid results are handled is tested by C89 (labelled) and C90 (no paid placement).

## Weighting reasons
Weights follow preregistration section 4 and Amendments 2 and 3. They were assigned by the merge agent for the lead.
- D Leaf rules: all 12 are should. The rule was must only where AGENTS.md states a hard requirement for any leaf and A1 to A6 do not already cover it. None qualified. The hard rules (exact model and effort, public dated capture, 0-100 scale, independence) are already A1 to A6. The other rules are either process duties ValueRank carries out at its end (re-reading, capture timing, footnote registration, logged search for a missing configuration), or rules quoted for named sources only (attribution and a direct link "on every Artificial Analysis and LiveBench value"), or weighting rules (uncontaminated-leaf weight). D6 (every effort published as its own row) is should because the B coverage items already score its consequence. Making it must would count the same gap twice.
- C27 to C92: nice, the Amendment 2 rule for method-quality items. No new C item is about stated terms for republishing or reusing scores, because all such capabilities were absorbed into C24, which stays should. So no new C item is should.
- E Suite stability: should for the 10 items that decide whether a leaf could be orphaned or stop being comparable: versioning on change (E1), old results kept (E3), saturation or retirement policy (E4), lifecycle status (E5), new models still added after a freeze (E6), rescoring within a version (E8), judge-panel comparability flags (E9), logged row replacements (E10), superseded rows kept (E11), and staying free (E12). nice for the 2 supporting items: mechanical enforcement of a freeze (E2), because E1 is the policy that matters, and a bridge across versions (E7), because ValueRank never transfers scores across versions.

## Wording decisions
- Items are written as a maintainer's job and avoid board product names (no "hack report" tool names, CLI names or suite names, except in "e.g." lists).
- "e.g." marks every example list. Exhaustive parentheticals (D9, C75, E3) are clarifications, not examples.
- Split for "and": Cognition's "maintainers write tasks and define mergeable" became C29 (tasks written by maintainers) and C30 (maintainers set the grading criteria). Phrases joined by "and" in the remaining items are meant to be required together (D5 attribution and link; C35 tests and reference validated in one gate; C58 gate and exclusion).
- Reworded to avoid a double negative read as "or": C53 is "can never override a failed functional test". The original said "cannot turn a fail into a pass or change the code".
- Threshold made explicit: C32 (more than ten repositories, native needs the count stated).
- One-line clarifications on items that overlap existing ones: D4 (vs A7), D12 (vs C3), C58 (vs C8), C64 (vs D6), C69 (vs C3), C89 (vs A5), E5 (vs C6).
- The coverage rule's effect is not repeated in group D. D6 and D7 test board properties (all efforts published, all configurations listed), and group B tests coverage.

## For the lead
- C55 (cost and speed are kept out of the quality score) is nice under the C rule. It bears on ValueRank's own 0.25 cost and 0.75 quality split: a quality score with cost blended in would count cost twice. You may want it raised to should, or moved to group D by amendment.
- The safety-refusal flag (O63) and version pins named in Amendment 3 are not in the leaf-rules source file. They are tested by existing C18 (refusal rate per row), C6 (version shown) and new C71 (harness version per row), not by new D items.

## Hash
G2 (`sr.py checklist check`) passed: 156 items, every one of the 397 capabilities placed exactly once.
New checklist hash: a0b8b5beca79aaa02288c5e32100bee00bbfc5f981110822c1588feb2f37a71e
- After the merge the lead raised C55 to should (Amendment 5). Final hash: f7a0a0a39de56b46a330da678453899743933cf17a41fd0c9b7e1ebc46b8e54f.
