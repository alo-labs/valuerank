**Advisor finding ADVISOR-STUBCOST-2026-12-28: the text is wrong.** I recommend option A, plus one disclosure step that can wait for the next release.

## Your diagnosis holds

I checked each step read-only:
- **Admission.** In the max track, `admission.components["coding-agent-index"]` is admitted with 5/5 covered. The main workload `2774ca1a24867d8c` has 7 components, and the first is `coding-agent-index`. The common main workload `9c122a3ecb672aae` has 6 components and does not include it.
- **Manifest and capture.** The manifest registers exact rows for all five stubs (for example `5146f276…` "Codex - GPT-6.1 Sol (Max)" → `gpt-6.1-sol`). The capture `capturedAt` is `2026-12-26T23:05:13Z`. 485.12 equals `meanCostPerTaskUsd` 1.50659 × 322 tasks, which is `basket.coding_agent_component` at basket.py:208-226. So the cost comes only from the Coding Agent Index.
- **Plan cost.** It is the same cost divided by the stub's ChatGPT route multiple (485.12 / 45.04 ≈ 10.77).
- **Subset workload.** `f3102c4ac64a6a36` appears only in the five max `listedIndicative[].workload` fields. It is not in `v3Tracks.max.workloads`. It has no anchors, so value_v3.py:2960-2963 gives `costScore` and `value` null.
- **Stub pages.** The stubs' own pages still give no cost: the test at tests/test_carried_stubs.py:153-163 asserts `row_components` returns `{}` for a stub with no agent record. Every non-null figure comes from the agent record passed in at value_v3.py:1234-1237.

## Why A

1. **E370's own reason does not cover this cost.** PLAN:99 grounds the exclusion in the one-state rule: "no 2026-12-17 value enters any score or indicative value (pages 9.7 days older than the chart…)". The Coding Agent Index cost comes from the 2026-12-26 capture, the current AA state. "No AA-sourced leaf or cost" was written assuming the stub page was the stubs' only AA source. In the review history (a2-advice.md:17-18, a3-advice.md:7) only the leaf wording was debated; the Coding Agent Index path was never considered. So the text over-generalises its own rationale.
2. **The standing owner rules favour keeping the cost.**
   - AGENTS.md:17: every Coding Agent Index row is registered as the exact record of a configuration (O64), and a row missing admitted components is costed on its own subset (O17).
   - AGENTS.md:10: "Preserve configuration-specific evidence".
   - AGENTS.md:11 (O41): a listed family shows an indicative value on what it has.
   - Suppressing an exact, current, registered AA record to match an executor-level wording (E370 is an E-decision, not an owner decision) would cut against those rules.
3. **It is an established mechanism, not a new one.** In v3.13.0, max `listedIndicative` already published subset costs with `costScore` null: `gpt-6.3-astra-persistent` at $11,270, Luna, Terra and Haiku rows, all on `9c122a3ecb672aae` with no Coding Agent Index. The current file does the same for gpt-6.3-astra-persistent, tencent-hy4-flash, Terra, Luna, Ember high/xhigh and gemini-4-neon-medium. So the other rows you asked about (option C) are not defects; they are the same O17 path. The stubs are just its extreme case: 1 of 7 components.
4. **B costs more and fixes less.** It needs a code special case for carried ids in `listed_indicative` or `row_components`, a full rebuild and a new cloud verify. All of that removes an indicative figure that has no cost score, no value and no rank.

## The real weakness: comparability (the option C point)

In scores.md the Frontier Leaders listed table (lines 156-160) shows "$485.12" for GPT-6.1 Sol and "$1,647.65" for GPT-6.2 Astra (max) under the header "API cost (USD per basket run)". Next to them, GPT-6.3 Astra (max) shows $6,112.83 on the 7-component basket.
- For comparison, GPT-6.2 Sol costs $1,006 on the full basket and $615 without the Coding Agent Index, so that index is about 39% of its basket.
- A one-component cost therefore understates a basket run roughly 2.5×, and the table does not name the workload.
- Rows missing only the Coding Agent Index have the milder version of the same problem, and it predates v3.14.0.

The site itself is unaffected. `costAvailable` is not read by any JS (I grepped `valuerank/site/assets/js` and `site/**/*.js` and found nothing). Listed rows in rankings-max.json carry `cost.apiUsd` null. The model page shows only the common ranking, where cost is null. So the only places a person sees these numbers are scores.md and the raw JSON.

- **Now:** fix the text so it says the cost exists and is not comparable.
- **Next release (Low):** have `listed_indicative_text` (emit_docs.py:1832-1843) mark any row whose workload is not the main workload, for example "subset workload: Coding Agent Index only; no cost score". Also note that `listed_coverage` (viewmodel.py:319) defines `costAvailable` as `costUsd` present, while ranked rows (viewmodel.py:366) define it as `costScore` present. Tests pin the current listed rule (test_site_viewmodel_pages.py:325, test_site_viewmodel_golden.py:167), so leave it alone this release and record the inconsistency.

## Exact text changes

- **Changelog** (valuerank/site/changelog.py:53, v3.14.0). Replace "E370: the GPT-6.2 Astra and GPT-6.1 Sol stub pages are listed with no AA-sourced leaf or cost, taking only Cognition's FrontierCode 2.0 supplement." with:
  > "E370: the GPT-6.2 Astra and GPT-6.1 Sol stub pages are listed with no AA-sourced leaf, taking only Cognition's FrontierCode 2.0 supplement, and with no cost in the ValueRank and AI Coding Daily rankings; in Frontier Leaders, which admits the Coding Agent Index, they show an indicative cost on that component alone (AA's 2026-12-26 capture, O17), not comparable with a full basket run and with no cost score or value."

  The later phrase "listed stubs with no AA leaves" stays true, so tests/test_wbs6_docs_2026_12_27.py:78/121 still pass.
- **PLAN.md:99 (E370).** Change "listed with **no AA-sourced leaf or cost**" to:
  > "listed with **no AA-sourced leaf and no cost from the stub pages**; where a ranking admits the Coding Agent Index (Frontier Leaders), each stub's exact registered row of the 2026-12-26 capture gives an O17 subset cost, indicative, with no cost score or value (no frozen anchors)"
- **PLAN.md:196 (WBS 2.1).** Change "publishes no AA-sourced leaf, no cost and no indicative value from any AA leaf" to "…no AA-sourced leaf, no cost from the stub page…". Record the deviation and its reason in the WBS 6 decision list, since the plan's acceptance text said "no cost".
- **No data change.**

## Tests (red first)

1. **Changelog wording.** Assert the v3.14.0 entry no longer contains "no AA-sourced leaf or cost", and that it contains "Coding Agent Index" and "no cost score". This is red against HEAD.
2. **Data pin.** For each of the five carried ids:
   - in `v3.listedIndicative` and `v3Tracks.aicd.listedIndicative`, `api.costUsd` and `plan.costUsd` are None;
   - in `v3Tracks.max.listedIndicative`, `api.costUsd` equals the manifest-exact record's `meanCostPerTaskUsd` × `sum(CODING_AGENT_TASKS.values())`, `costScore` and `value` are None, and `workload` is not in `v3Tracks.max.workloads`.

   This one passes on today's data. It is a guard rather than a red test, and it keeps the behaviour from drifting silently in either direction.

## Published figures

No figure moves. The only published change is changelog prose, so site/changelog/index.html (and any page that embeds the note) needs regenerating. No ranked figure, anchor, label or scores.md number changes.

## Severity: Low

A published release note makes a false claim about one ranking. But no score, value, rank or label depends on it, and the figure involved has no cost score and appears only in the scores.md listed table. The table's comparability gap is also Low, and it predates this release.

<!-- tool calls: {"bash": 40} -->
