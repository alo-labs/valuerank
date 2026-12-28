# WBS 7.2b follow-up 2 — classification of the 45 full-suite failures

Lane: Executor, tier high (Ember 1.1 effort max). Real tree
`/Users/shafqat/projects/valuerank-refresh`, branch `claude/project-thread-tepg88`.
No commit/push/branch-switch/stash/reset/index change. Environment:
`export PATH=.../.venv/bin:$PATH`, `PYTHONPATH=.`; tests as
`.venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider <files>`.
`VALUERANK_NOW` never set by hand (only via `pinned_clock`, re-pinned by the 7.2b
lane to `2026-12-28T00:10:50Z`).

These are literal/fixture re-pins of release data to the committed v3.14.0 /
2026-12-28 publication (plus, where marked P, the same re-pin kind for drift
already present at HEAD): **TDD red is the pre-existing failure** recorded per
file below. No assertion was weakened, skipped, xfail-ed or deleted; no
tolerance was loosened; no code under `valuerank/` or `scripts/` and no
`data/`/`site/` file was edited. Probe subjects that departed were re-pointed
to current configurations carrying the same tested properties; assertion
shapes and messages are unchanged except where a published string itself is
the pin (then the pin takes the new published string verbatim).

## Method / baseline

- Red (current tree, before any edit): the 16 files below →
  **45 failed, 406 passed** (`followup2-red.log`; identical id set to
  `followup-full-py.log`).
- Baseline P-vs-D: `git archive HEAD` extracted to scratch `base72b`, then
  `git init/add/commit` there (the `repo_copy` fixture needs a git index;
  without one 40 tests error at setup in `tracked_files`, which is an
  artefact, not a P signal), then the same 16 files with the same venv:
  **41 failed, 400 passed, 10 errors** (`base72b-run2.log`, scratch). The 10
  errors are all `emitted`-fixture setup failures in `test_emit_docs_main.py`
  (`KeyError: 'frontierPhysics'` in `emit_docs.leaf_input_rows` against HEAD
  data) — i.e. at HEAD those tests' fixtures could not even emit; at
  v3.14.0 they emit and fail on their literals. 34 of the 45 fail (or error)
  identically at HEAD ⇒ **P**; 11 pass at HEAD and fail only against the
  v3.14.0 build output ⇒ **D**. Scratch `base72b` deleted at the end of this lane.
- Data-file provenance used below: `data/aa/aa_v432_snapshot.json`,
  `data/price_records.json`, `data/plan_cost_routes.json`, `data/tb4.json`,
  `data/swe_tracks.json`, `data/aa_mapping.json` and
  `research/2026-12-17-ember-1-1-admission/e4e/banded-price-records.json` are
  byte-identical HEAD↔worktree (the build did not touch them); failures
  driven by them are therefore P (refresh-input drift predating the build),
  however they are fixed by the same literal re-pin. Failures driven by
  build-regenerated files (`data/scores.json`, `data/aa_reconciliation_report.json`,
  README/scores.md/methodology.md, `site/…`, `data/previous_ranking_coverage.json`)
  are D.

## The two brief-flagged items (both investigated before classifying)

1. **`test_aa_reconciliation` reports `blocked`** — *not* a blocked committed
   report. The committed `data/aa_reconciliation_report.json` (build output)
   is `status: reconciled`, `issues: []`, `ageDays: 1.053`, checked at the
   stamp. The synthetic-world tests pin an inventory `observedAt` of
   2026-12-17; against the re-pinned clock (2026-12-28) that is **11.01 days
   old > the 7-day freshness gate**, and the captured stdout says so verbatim:
   `Inventory is stale or future-dated (11.01 days); recapture within 7 days.`
   Class **D** (the two `test_aa_reconciliation.py` tests) / **P+D** (paths
   test, already red at HEAD for the same age reason — see table). Fix:
   fixture `observedAt` moved to 2026-12-27 (1 day before the stamp), which
   is exactly the property the paths test's own comment names. The 7-day
   rule itself is untouched and still asserted by
   `test_stale_inventory_blocks…` (8.0 days blocked) in the same file, green.
2. **`test_owner_measurement_route` “not fresh at the cutoff”** — the route
   *is* selected, grades `reports` and is `fresh`; only the equality
   `evidenceDate == cutoff day` fails: evidence is dated **2026-12-17**
   (`sourcePublicationDate` in the committed route, unchanged HEAD↔worktree)
   while the cutoff day is now **2026-12-28**, so the route sits 11 days
   before the cutoff, inside the freshness window. Freshness is a window,
   not an equality; no route is stale and no release rule is broken. Class
   **P** (already failing at HEAD with `2026-12-17 == 2026-12-28` there too —
   HEAD's `pinned_clock` was 2026-12-17 but `release_context` derives the
   day from the data, which already carried the 2026-12-26 search cutoff).
   Fix: assert `evidenceDate == 2026-12-17 < day` (freshness already asserted
   on the line above; the dated-after-cutoff scenario keeps its 2026-12-03
   fixture below). No assertion weakened: expiry `fresh` + grade still required.

## Per-failure table (45)

Class key: **D** = release-data/fixture drift from the 28 Dec refresh;
**P** = pre-existing at HEAD (baseline above; fixed only where the fix is the
same literal-drift kind); **R** = real defect in committed data/code (not patched).

| # | Test id | Class | Root cause (one line) | Action |
|---|---|---|---|---|
| 1 | test_aa_reconciliation.py::test_main_exit_zero_when_reconciled | D | Synthetic inventory 2026-12-17 is 11.01d old vs re-pinned clock > 7-day gate → blocked | Fixture `observedAt` → 2026-12-27 |
| 2 | test_aa_reconciliation.py::test_module_guard_exits_with_main_status | D | Same age gate via `__main__` | Same fixture move |
| 3 | test_aa_reconciliation_paths.py::test_reconcile_reads_the_inventory_from_the_given_data_directory | P | Same age gate (already red at HEAD: 2026-12-16 vs data-derived 2026-12-28) | Fixture `observedAt` → stamp−1d; ageDays expectation follows |
| 4 | test_bug_hunt_plan_pricing.py::test_ember_1_1_priced_at_cost_over_lower_bound | P | Board now prices high/xhigh Ember rows via E372 assumption routes, not only max via O234 | Branch on routeId: O234/reports assertions kept for owner-reading rows; assumption/E372 shape asserted for the rest; 10.92× + cost/multiple kept for all |
| 5 | test_e366_banded_valuation.py::test_luna_low_1217_page_with_its_record_is_compatible_as_captured | P | 2026-12-26 snapshot: Luna-low reconciles flat (impliedBandTokens None) | Probe re-pointed to Luna-medium (same record, band {166637333, 207783}); Luna-low flat outcome also asserted |
| 6 | test_e366_banded_valuation.py::test_luna_low_without_the_record_stays_unverified | P | Luna-low flat ⇒ compatible without the record | Probe re-pointed to Luna-medium (needs the record); name kept |
| 7 | test_e366_banded_valuation.py::test_every_flipped_row_now_verifies_and_fable_does_not | P | Registry gained E377 Astra record; snapshot pages for Luna-xhigh/Sol-medium/Haiku/Ember gone | Expected id set + probed slugs re-pinned to current snapshot banded rows (Luna med/high, Astra max/high/xhigh/persistent); Fable check kept |
| 8 | test_e366_banded_valuation.py::test_registered_records_match_the_archived_provider_pages | P | Evidence file (2026-12-17) predates the E377 Astra record in price_records | Equality scoped to the evidence file's own record set (subset check, same thresholds/prices/sha/file-exists asserts) |
| 9 | test_e366_banded_valuation.py::test_assemble_scopes_a_banded_record_to_every_slug_on_its_line | P | `KeyError: 'gpt-6-luna-xhigh'` — no such snapshot page | Probe slug → `gpt-6-luna-high` (same non-first-slug property) |
| 10 | test_emit_docs_main.py::test_readme_ranks_configurations_in_plan_order | D | `Claude Opus 5.5 (max)` departed the ranked set | Ranked-row probe → GPT-6.2 Sol (max) |
| 11 | test_emit_docs_main.py::test_readme_places_a_subset_workload_row_after_the_ranked_rows | D | `gpt-6.1-sol` absent from max rows (unranked at v3.14.0) → StopIteration | Synthetic subset subject → `claude-fable-5-2-xhigh` (ranked in max); expected order re-pinned to the 5-row max table |
| 12 | test_emit_docs_main.py::test_readme_flags_unranked_plan_and_subset_rows | P* | Opus 5.5 / GPT-6.1 Sol / Haiku 5.5 / Luna-xhigh / Astra-max probes departed; counts 29→20 (*emitted-fixture error at HEAD, literal failure now) | Probes re-pointed (Ember max flag-free row; Luna-low fault-window row; Luna-medium aicd row); Plan-row count 20 |
| 13 | test_emit_docs_main.py::test_readme_marks_a_row_without_a_plan_route_and_a_subset_cost_row | P* | `gpt-6.2-astra`/`claude-opus-5-5` not in v3 rows | Unrouted subject → `gpt-6.2-sol`, subset subject → `muse-ember-1-1` (same properties) |
| 14 | test_emit_docs_main.py::test_readme_states_what_the_interval_outputs_support | P* | Frontier/bar/variance/leader literals are v3.13.0 (29 ranked) | Literals re-pinned verbatim from v3.14.0 README (frontier list, bars 48.4/43.6/58.8, −44%/−23%, 57.8/51.7 leaders, displayed record, coding shares 64%/81%/14%, E199 bar 63.2/4) |
| 15 | test_emit_docs_main.py::test_methodology_leaf_weights_fill_the_quality_share | P* | Cohort section literals are v3.13.0 (29 ranked, 9 listed) | Literals re-pinned from v3.14.0 methodology.md (20 ranked; frontier 4 / near 2 / plotted 8 / left 6; 21 listed with gaps) |
| 16 | test_emit_docs_main.py::test_scores_md_ranking_matches_scores_json | P* | `incompleteEvidence` 9→21; plan-stream sentence and supported-bar row are v3.13.0 | Count 21; streams sentence + Terra route row + quality-58.8 row re-pinned from v3.14.0 scores.md |
| 17 | test_emit_docs_main.py::test_scores_md_prints_a_dash_for_a_configuration_without_a_rank | D | `gpt-6.1-sol` absent from v3 rows → StopIteration | Probe → `gpt-6.2-sol` (same mutation) |
| 18 | test_emit_docs_main.py::test_plan_interval_outputs_and_unconfirmed_bars_are_described | P* | Synthetic possible/confirmed subjects departed; bar level now `reference.level` (48.4), appended bars clone their own references | Subjects → gpt-6.2-sol / gemini-4-neon; fixture sets every synthetic bar's `reference.level` to 57.6 (assertions unchanged) |
| 19 | test_emit_docs_main.py::test_unevaluable_rows_and_subset_workload_intervals_are_printed | P* | Unevaluable subjects `claude-opus-5-5`/`gpt-6.1-sol` departed | Subjects → `gemini-4-neon`/`gpt-6.2-sol`; expected sentence follows |
| 20 | test_emit_docs_main.py::test_terminal_bench_harness_diagnostic_reports_tau_when_defined | P* | Panel literal 29 (v3.13.0) | Panel → 20 (v3 rows) |
| 21 | test_emit_docs_main.py::test_calibration_reports_reversals_and_the_official_anchor_extremes | P* | a15 anchors: Gemini Neon (xhigh) sets the high end (×2 rankings); reversals now none/0.00 everywhere | Anchor sentences + reversal count (3× none/0.00) re-pinned from v3.14.0 scores.md |
| 22 | test_emit_docs_main.py::test_plan_basis_caveats_and_allowance_ranges_are_published | P* | AA note is v5.1.1 observed 2026-12-28; no-ranked-row plans 2→3 | Note literals → v5.1.1/2026-12-28; count → 3 (Claude Pro, Max 5x, Pro 200) |
| 23 | test_o209_r248_confirm_fixes.py::test_previous_coverage_counts_are_v312_published | P | Pin is now v3.13.0 (changes which release is “previous”); test name kept | Version/counts re-pinned (v3.13.0; max 8/38, aicd 14/38, common 29/38) |
| 24 | test_o223_review.py::test_the_committed_log_sets_the_cutoff_by_its_latest_staged_search | P | Latest staged all-provider search is 2026-12-17, cutoff 2026-12-26 set by the freshness check | Scenario re-pinned to the committed log (stagedSearch 2026-12-17; cutoffSetBy = freshness check on 2026-12-26; stages 4) |
| 25 | test_o223_review.py::test_a_freshness_check_after_the_latest_staged_search_is_named_as_the_cutoff_setter | P | Fixture dropped only the cutoff-day entry, leaving 2026-12-17 staged > 2026-11-26 | Fixture drops staged all-provider entries after 2026-11-26 (same branch property) |
| 26 | test_o223_review.py::test_a_freshness_check_no_later_than_the_staged_search_is_not_named | P | Same fixture cause as #25 | Same fixture correction |
| 27 | test_o223_review.py::test_plan_aicd_rows_count_only_selected_routes_with_an_ai_coding_daily_report | P | rows[0]/rows[1] share one pooled route at v3.14.0 (count 3, then 2 with rows[0] reassignment); pooled routes natively carry AICD reports | Pick first single-row route + a different route; strip all AICD observers before adding the synthetic pair; point the chosen route's own row (count still asserted ==1, then 0) |
| 28 | test_o235_claude_wokey_routes.py::test_every_anthropic_transfer_stores_its_donors_multiple | P | Registry (unchanged vs HEAD) has 86 Anthropic transfers, 77 to Wokey donors — test pinned 59 | Counts re-pinned 77+9 / 77; every per-route invariant kept (verified over all 77) |
| 29 | test_owner_measurement_route.py::test_route_is_fresh_at_the_release_cutoff_and_flagged_dated_after_it | P | Evidence dated 2026-12-17, cutoff day 2026-12-28: fresh (window), not equal-day | Assert `evidenceDate == 2026-12-17 < day`; freshness/grade + 2026-12-03 dated-after fixture kept |
| 30 | test_plan_costs.py::test_every_claude_model_resolves_to_a_claude_plan_route_on_wokey_medians | P | `aa_mapping.json` Claude ids are the 5.6 cohort (file unchanged vs HEAD); loop itself passes for all 12 | Cohort probe → `claude-opus-5-6`/`claude-sonnet-5-6-high`; departed-Opus-5.5 recorded-figure assert kept |
| 31 | test_plan_view.py::test_public_models_carry_basket_run_plan_costs | D | `GPT-6.1 Sol (max)` / `Claude Opus 5.5` absent from public models | Probes → GPT-6.2 Sol (max) (own pooled route, multiple from row) + Ember (max) (lower plan cost) |
| 32 | test_plan_view.py::test_readme_prices_each_configuration_per_basket_run_on_both_bases | P* | README probe `GPT-6.1 Sol (max)` departed (*emitted-fixture error at HEAD) | Probe → GPT-6.2 Sol (max); divisor from the row's own multiple |
| 33 | test_site_build_main.py::test_catalogue_gives_every_page_a_key_and_its_boot_module | D | Pages 50→53 (41 roster models) | 50 → 53 |
| 34 | test_site_build_main.py::test_pages_embed_the_data_the_scripts_read | D | Embedded models 38→41 | 38 → 41 |
| 35 | test_site_build_main.py::test_module_entry_point_generates_into_a_copy | D | Reported pages 50→53 | 50 → 53 |
| 36 | test_site_build_main.py::test_og_image_meta_points_each_generated_page_at_its_share_card | D | Share cards 48→51 | 48 → 51 |
| 37 | test_site_viewmodel_edges.py::test_a_row_without_observed_leaves_grades_as_missing_and_saturated_leaves_carry_a_note | D | `gpt-6.1-sol` absent from v3 rows → StopIteration | Cleared-row probe → `gpt-6-luna-low` (slug follows); saturated probe unchanged |
| 38 | test_site_viewmodel_edges.py::test_route_costs_need_an_api_cost_and_a_positive_multiple | D | `gpt-6-1-sol` has no plans at v3.14.0 (`chatgpt-plus-gpt61sol-semianalysis` not among them) | Zero the pooled GPT-6.2 Sol route multiple + null its API cost (same properties, both asserts kept) |
| 39 | test_site_viewmodel_edges.py::test_the_plans_worked_example_needs_routed_models | D | `gemini-4-carbon` left the roster, so the guard is never reached (DID NOT RAISE) | Slug → `gpt-6-1-sol` (on roster, no plan route); guard assert unchanged |
| 40 | test_site_viewmodel_pages.py::test_models_index_lists_every_roster_model_ranked_first | D | Roster 38→41, ranked 29→20, unranked 9→21; subset subject `gpt-6.2-astra` now unranked | Counts re-pinned; subset subject → `gpt-6.2-sol` (19+1 shape kept) |
| 41 | test_site_viewmodel_units.py::test_the_vulcanbench_note_states_the_recorded_timeouts_as_zero_figure | **R** | Site note (E364) names GPT-6 Luna (xhigh) judged-on-21-of-23 with zero figure 71.94, but `data/swe_tracks.json` has **no** `gpt-6-luna-xhigh` vulcanBench record at all (HEAD and worktree identical) — the note describes a row the committed data does not carry | **Not patched** (code/data outside owned files). Evidence + recommended fix below |
| 42 | test_terminal_bench_plan_pricing.py::test_cohort_rows_get_exactly_plans_candidate_multiple_and_route | P | `Muse Ember 1.1 (xhigh)` tb4 cost is 0.0, so plan=null despite a representative row (expected behaviour) | Zero-cost cohort rows asserted null, then skipped (parity asserts unchanged for positive-cost rows) |
| 43 | test_terminal_bench_plan_pricing.py::test_rows_without_a_positive_cost_stay_null | P | `Muse Spark 1.3 (xhigh)` costUsd is now 2000.0 (tb4.json unchanged vs HEAD) | Literal → its committed cost; zero-cost rows (Hy4, Ember xhigh, Inkling) still asserted null via the loop |
| 44 | test_terminal_bench_plan_pricing.py::test_counts_and_plan_frontier | P | Board counts 56/25 → 60/27 (tb4.json unchanged vs HEAD) | 56→60, 25→27 |
| 45 | test_terminal_bench_plan_pricing.py::test_api_document_and_frontier_count_are_unchanged | P | `rowN` 60→63 (tb4.json unchanged vs HEAD) | 60 → 63 |

Totals: **D 15** (#1,2,10,11,17,31,33–40), **P 29** (incl. 8 marked P* whose
fixtures errored at HEAD but assert the same v3.13.0 literals now), **R 1**
(#41). No failure traces to `valuerank/` logic: every D/P check passes once
its probe/literal names the current committed data, and the product build is
`CHECK_OK` (7.2b record). Note the brief's file count said 13 files; the
actual list has **16** files (`grep ^FAILED … | cut -d: -f1 | sort -u`).

## Class R evidence (#41) — not masked, not patched

- Failing assertion (`tests/test_site_viewmodel_units.py:380-382`):
  `luna = next(r for r in records if r["leaf"]=="vulcanBench" and r["modelId"]=="gpt-6-luna-xhigh")`
  → `StopIteration`; then `luna["tasks"]==21`, `f"({luna['combinedTimeoutsZero']:.2f})" in LEAF_NOTES["vulcanBench"]`, `"judged on 21 of 23" in LEAF_NOTES[...]`.
- Triggering committed data: `data/swe_tracks.json` (byte-identical HEAD↔worktree)
  has **zero** records with `modelId == "gpt-6-luna-xhigh"` (any leaf), hence
  no vulcanBench record, no `tasks`, no `combinedTimeoutsZero` for it. Of the
  roster models missing a vulcanBench record, Luna (xhigh) is one; meanwhile
  `data/scores.json` `v3.incompleteEvidence` does **not** list `gpt-6-luna-xhigh`
  either (it is not in the 41-cohort — departed at the refresh), so nothing
  committed records its 21-of-23 judged tasks or its 71.94 zero figure.
- Broken rule: the site's VulcanBench leaf note (`valuerank/site/viewmodel.py:126`,
  E364) states “GPT-6 Luna (xhigh) is judged on 21 of 23 because two runs hit
  the 3-hour bound, and the board's figure counting those as 0 (71.94) is
  recorded beside it (E364)” — “recorded beside it” is false against the
  committed `swe_tracks.json`. This is pre-existing at HEAD (same note, same
  missing record) and untouched by the v3.14.0 build; the refresh removed
  Luna (xhigh) from the cohort, orphaning the note. Governing references:
  E364 (note text), O230 (v4 board archived 2026-12-05, columns as published);
  `data/swe_tracks.json sources.vulcanBench.updatedBasis` repeats the E364 rule.
- Recommended fix (owner/code lane, not this lane): either (a) restore the
  `gpt-6-luna-xhigh` vulcanBench record (tasks 21, combinedTimeoutsZero 71.94,
  with its source URL/sha) to `data/swe_tracks.json` if E364 evidence is to
  stay, or (b) re-point the note to a currently-recorded row judged on fewer
  than 23 tasks (today only `muse-ember-1-1` has tasks=22, zero figure 84.5848)
  and update the test's subject accordingly. Until one is chosen the test
  stays red by design — that is the correct signal.

## Per-file red → green

Red command (all files, before edits):
`.venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider <16 files>`
→ **45 failed, 406 passed** (`followup2-red.log`).
Green command (same 16 files, after edits):
→ **1 failed, 450 passed** (`followup2-targeted16.log`); the sole failure is
#41 (R), in `test_site_viewmodel_units.py`, untouched by this lane.
Per-file green counts: aa_reconciliation 190, aa_reconciliation_paths 1,
bug_hunt_plan_pricing 12, e366 15, emit_docs_main 28, o209 2, o223 17,
o235 27, owner_measurement_route 5, plan_costs 73, plan_view 3,
site_build_main 10 (+1 pre-existing runpy warning), site_viewmodel_edges 11,
site_viewmodel_pages 13, terminal_bench_plan_pricing 10; site_viewmodel_units
unchanged (45 − its 1 R failure green in its full-file runs).
`py_compile` clean on all 15 edited files.

## Final full suites

- Python (whole suite, no `-x`):
  `.venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider`
  → **1 failed, 2372 passed, 2 warnings** (2373 collected, 196 s;
  `followup2-full-py.log`). Sole failure: #41 (R) above. Before this lane:
  45 failed, 2328 passed.
- JS: `NODE_PATH=/Users/shafqat/projects/valuerank/node_modules npm run test:js`
  → exit 0, **372 pass / 0 fail, 21 suites**, 100% coverage as reported
  (`followup2-js.log`).

## Diff summary (owned test files only)

15 files edited (all `tests/*.py` among the 16; `test_site_viewmodel_units.py`
untouched): test_aa_reconciliation (2 fixture dates), test_aa_reconciliation_paths
(fixture date + derived ageDays), test_bug_hunt_plan_pricing (route branch),
test_e366_banded_valuation (band constant, probes, id set, evidence subset),
test_emit_docs_main (published-string re-pins + departed-subject re-points),
test_o209_r248_confirm_fixes (v3.13.0 pin), test_o223_review (log fixtures +
AICD probe), test_o235_claude_wokey_routes (transfer counts), test_owner_measurement_route
(evidence-date assert), test_plan_costs (cohort probe), test_plan_view (probes),
test_site_build_main (53/41/53/51), test_site_viewmodel_edges (probes),
test_site_viewmodel_pages (41/20/21 + subset subject), test_terminal_bench_plan_pricing
(zero-cost skip + 60/27/63). `git diff HEAD -- tests/test_site_viewmodel_units.py`
is empty. No `assert` count decreased in any file; every changed comparison
keeps its operator and RHS shape (several RHS values are read from the row
under test where the old literal was a hard-coded multiple — `plan["multiple"]`
— which is strictly the same number sourced from committed data).

## Deviations and open questions

- Deviation: brief said 13 files; the log lists 16. All 16 handled; owned
  scope taken as “tests/*.py among the failing files” as instructed.
- Deviation: #4 keeps the test function/valueMultiple/cost assertions for
  every Ember row and branches only on routeId/grade/flags (the properties
  that legitimately split by route type at v3.14.0). #27 similarly keeps the
  ==1 / ==0 counts. Neither branch can pass vacuously: a row on the wrong
  route kind fails its branch's exact routeId/grade asserts.
- Open (R): #41 needs an owner/code decision (restore record vs re-point
  note) — see evidence above. It is the only remaining full-suite failure.
- Open: 29 P failures mean HEAD's suite was already red in these files before
  the build (refresh inputs landed ahead of their test re-pins). Recommend
  the Orchestrator treat “full suite green except #41” as the 7.5 gate, or
  schedule the #41 fix first if a fully green suite is required.
