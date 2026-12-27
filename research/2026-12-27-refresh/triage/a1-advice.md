**Verdict:** the plan is workable, but four things should change before execution: use a new leaf key, make the a15 re-freeze unconditional, stop numbering Orchestrator calls as owner decisions, and fix the cutoff ordering. Nothing was run or edited; all findings come from reading the code, ledger and the 2026-12-26 captures.

## (a) O237: FrontierPhysics leaf key

1. **Introduce a new key (`frontierPhysics`); do not re-source `critpt`.**
   - **Precedent is split by benchmark identity.** O136 kept the key where the benchmark stayed in its family (`hle`, `critpt`) and used a new key where it changed (`tbScience` for SciCode) (`valuerank/quality.py:59-63`, `valuerank/value_v3.py:58-65`). FrontierPhysics is a different benchmark, so it is the `tbScience` case.
   - **CritPt v2 is still on the pages.** 34 of 36 live pages carry `critptAgenticHard` next to `frontierphysics` (e.g. Opus 5.6 max: 0.705 vs 0.344); only Muse Ember 1.1 high/xhigh lack it. A `critpt` key with an "old-field fallback" could silently read CritPt into the FrontierPhysics leaf, which is a cross-benchmark transfer. O239's new-then-old fallback must not be applied to this leaf.
   - **Name collision.** AA's page field `critpt` is CritPt v1 (Fable 5.2 max: 0.354).
   - **Published data changes meaning.** `site/data/rankings-*.json` exposes the key with its source URL (`site/data/rankings-aicd.json:259-266`). The cohort mean would move from about 0.60 to about 0.18 under the same key.
   - **History is not an obstacle.** `data/ranking_history_v1.5.json` stores ranks only, and the frozen anchor files contain no leaf keys.
   - **Cost is small.** About 22 references in 9 modules and 21 test references in 6 files (e.g. `valuerank/basket.py:37,44`, `valuerank/build_scores.py:274,1061`, `valuerank/cost_diagnostics.py:36,61,72`, `valuerank/value_v3.py:64,79,2164`, `valuerank/site/viewmodel.py:99`). Keep `critptV2Hard` in `aa_metrics` as raw and unscored, as O220 did for GDPval-AA (`valuerank/quality.py:51-54`).

2. **O237 is a real fork, so mark it for owner ratification.** At O136 the owner kept leaves AA still published standalone (`research/2026-10-19-methodology-codesign/ledger.md:2074`). The "no owner choice needed" precedent covered a same-task version bump (ledger:2933). FrontierPhysics is still the better default: it covers all 36 live pages, whereas keeping CritPt would unrank Ember 1.1 high/xhigh under O36. With a separate key, a CritPt-kept comparison run is cheap to publish for the owner.

3. **Do not put FrontierPhysics in `SOLVED_FRACTION_LEAVES` without checking.** Its values are not k/162 (0.0647 × 162 = 10.48), so it looks like partial credit (`valuerank/cost_diagnostics.py:72`). Label n=54 in `SAMPLING_TASKS` as an approximation. Add a zero-score test: GPT-6 Luna (low) scores exactly 0, and the reader's `is not None` check handles it (`valuerank/value_v3.py:242-244`).

## (b) O240: GPT-6.2 Astra ×4 and GPT-6.1 Sol

4. **Retaining them once is right; dropping them would amend an owner decision.** O145 retains any configuration that leaves the frontier and near gap (ledger:2116). E282 is the direct precedent: a retained row whose page had no new-version value was kept with logged O36 searches (ledger:2139). Three things to tighten:
   - **Carry no 2026-12-17 value into any score, even an indicative one.** Those pages are 9.7 days older than the chart, beyond the 7-day one-state rule (`valuerank/value_v3.py:1175-1178`). With no v5.1.1 cost they get no value score. Replace "where they lack" in the plan with "all AA leaves and cost missing".
   - **Fix the cohort-diff column.** `cohort-diff.md:45-49` shows 2026-12-17 figures for these five rows under "current chart"; they are not on the chart (`aa/chart-capture.json:22`).
   - **They cannot remain anchor references.** All five are in a14's API reference list, and `gpt-6.1-sol@chatgpt-pro-500` is a Plan reference (`data/v3_frozen_common.json`).

## (c) O241: Claude Opus 5.6 / Sonnet 5.6 plan routes

5. **The direction is right, with four conditions.** O235 says every other Claude model takes the Wokey medians as the O40/O217 labelled transfer (`AGENTS.md:28`).
   - **Create separate assumption routes.** Do not add the 5.6 ids to `claude-*-wokey-o235`, whose `modelIds` are Opus 5.5 only (`data/plan_cost_routes.json`); that would give them the "reports" grade.
   - **A four-stage search is mandatory, not optional.** A new cohort model opens its cells (O164/O222, `AGENTS.md:37`), and the build stops on an uncovered model × plan cell (`valuerank/value_v3.py:856-892`). WBS 4 says "three-stage only where a change opens cells"; correct that.
   - **Check for a limit change at the 5.6 launch.** Wokey's weeks (11-30 to 12-14) predate it; a limit or price announcement would split the partition (O77/O83). Also confirm Pro availability before a Pro route (Fable 5.2 has none, O217).
   - **Low rank impact.** VulcanBench v4 has no Opus/Sonnet 5.6 row (`third-party/new-rows.md`), so all nine rows are listed, not ranked. Risk line 65 should say "will", not "may".

6. **Missing decision: Muse Ember 1.1 high/xhigh Plan routes.** These rows have a VulcanBench v4 score and are likely ranked, but the O234 route's `modelIds` is `["muse-ember-1-1"]` only. Extending it is consistent with O87, but O126 needs a per-plan meter record (`AGENTS.md:23`).

## (d) AutomationBench v1.5 (O238)

7. **Adoption itself can be an Orchestrator call; flag three consequences to the owner.** AA publishes only v1.5, so there is no alternative that avoids mixing versions (ledger:2933 precedent).
   - **Noise.** The leaf holds 13⅓% of quality (O220, `valuerank/quality.py:56`) and drops from 657 to 100 tasks. Sampling SD rises about 2.6×, which widens noise bands and may remove labels (`valuerank/value_v3.py:77`).
   - **Score movement.** Across the 24 continuing rows, scores moved between −0.104 and +0.099 (mean about 0), up to ±1.4 quality points.
   - **Verify the score's n.** Confirm on AA's evaluation page that the score, not just the cost, is over 100 tasks; the code couples the two.

8. **The a15 re-freeze is mandatory; delete "only if the clip gate holds".**
   - O65 says a moved cutoff re-freezes the anchors (`AGENTS.md:15`).
   - Every reference cost is stale because AutomationBench cost is now 100 tasks, not 657.
   - Reference rows leave or lose cost (Haiku 5.5, Opus 5.5, GPT-6.1 Sol medium, the five stubs).
   - The frozen quality bars sit on pre-change leaf scores.
   - Every earlier leaf or population change was re-frozen (`valuerank/value_v3.py:1780`).
   
   Add an O12 dual-run item to the WBS.

## (e) WBS, tiers and other gaps

9. **Decision numbering.** O-numbers are owner decisions; editor ones are E. Record O238, O239, O242 and O243 as E367+, or mark each O-number "Orchestrator under the 2026-12-26 delegation, pending ratification". WBS 6 says O237–O244 but the table ends at O243.

10. **Cutoff ordering (O243).** The last AA capture is 23:05:13Z, and the AI Coding Daily read is 23:22:18Z with the board dated December 26, the cutoff's day. That breaks O60 as written, even though the code passes it when the build runs a day later (`valuerank/value_v3.py:966-981`). Either do a final AA re-capture after the non-AA reads, or disclose it under O69. Use UTC throughout: the "2026-12-27" directory is local time and the cutoff day is 2026-12-26. The inventory gate is 7 days (`valuerank/aa_reconciliation.py:33`), so ship by 2027-01-02 or re-capture.

11. **Missing WBS items.**
    - **AI Coding Daily parser.** Columns were reordered and every row re-scored; "Bug Finding" now reads "Bug Fixing" (`third-party/README.md:110-129`). Needs a red test and a check that O236's exclusion still fits.
    - **LiveBench pin.** Stay on 20261106 (O211, `AGENTS.md:29`) unless the owner moves it; the third-party README lists it as open.
    - **`data/previous_ranking_coverage.json`.** It still holds v3.12.0 and must hold v3.13.0 (O166, `valuerank/value_v3.py:2822`).
    - **`METHODOLOGY_VERSION`.** Make an explicit call on bumping it for the leaf change (`valuerank/value_v3.py:50`), and run the O209-style review of changed methodology text (`AGENTS.md`, Publishing).
    - **Owner escalation.** VulcanBench v4 is archived, so none of the Opus 5.6, Sonnet 5.6 or GPT-6.3 Astra frontier rows can rank and the O166 coverage drop fires. VulcanBench's v5 page now returns 404 (`third-party/README.md:90`).

12. **Tiers.**
    - **1.3 → high.** It is the methodology-visible change across 9 modules and the site.
    - **2 → high.** It is where cross-version contamination from carried pages can occur.
    - **1.4 "Tencent bare = high" → medium, with evidence.** It is an effort assignment under O135/O66 and needs a research record and a decision id.
    - **4 → split.** The four-stage search is the long pole and should be its own item.
    - **O242 → drop or restate as disclosure.** O17 applies only to admitted components (`valuerank/basket.py:281-296`); ITBench-AA is unadmitted and the FrontierCode chart retired with O137 (`valuerank/basket.py:71-72`).

<!-- tool calls: {"bash": 31} -->
