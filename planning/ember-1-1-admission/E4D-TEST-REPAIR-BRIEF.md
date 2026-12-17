# E4d brief: repair the full-suite failures after the v3.13.0 build

Role: Executor. Ladder: Claude medium, rung 1 = Ember 1.1 Max (Pi --freehand, omniroute/ember-1.1-free, effort max
pinned). Work limit: 2.5 hours. Branch claude/project-thread-kdy18n (head 1bf5153a or later); fresh clone.
Owned files: tests/**, the data/research files a failing test proves stale or incomplete, and valuerank/** only where a
test exposes a real defect. Not in scope: the E20 clip-gate hold (releaseHold on ValueRank and AI Coding Daily) and
anything in valuerank/anchors.py or value_v3.valuation_gate; leave releaseHold as the build produced it.

Hard rules: never skip, xfail, delete or loosen a test to get green; never edit gate state; no AA, board or web reads
(the cutoff 2026-12-17T08:32:22Z must not move); any regeneration runs pinned to it (VALUERANK_NOW, as
research/2026-12-17-ember-1-1-admission/e4c/regen.sh or its equivalent does). For each failure decide, with evidence,
whether it is (a) a stale literal from the new cutoff/cohort (update the literal to the value the committed data
proves, and say how you checked it), or (b) a real defect or missing record (fix the cause; TDD: the failing test is
already the red test). Mac runs are light only: run just the failing tests and the modules you touch. The Orchestrator
runs the full suites in the cloud afterwards.

## Failing in the cloud full run (Python 3.12 venv, `python3 -m pytest --cov`)
- FAILED tests/test_aa_reconciliation_paths.py::test_reconcile_reads_the_inventory_from_the_given_data_directory
- FAILED tests/test_bug_hunt_plan_pricing.py::test_cohort_configs_get_exactly_plans_candidate_multiple_and_route
- FAILED tests/test_bug_hunt_plan_pricing.py::test_rows_without_a_route_are_null_and_no_sibling_transfer
- FAILED tests/test_build_scores.py::test_golden_outputs_match_committed
- FAILED tests/test_build_scores.py::test_module_entry_point_runs_main_and_exits_zero
- FAILED tests/test_o223_review.py::test_a_freshness_check_after_the_latest_staged_search_is_named_as_the_cutoff_setter
- FAILED tests/test_o223_review.py::test_without_a_freshness_check_the_staged_search_sets_the_cutoff
- FAILED tests/test_o223_review.py::test_a_freshness_check_no_later_than_the_staged_search_is_not_named
- FAILED tests/test_o235_claude_wokey_routes.py::test_route_grades_as_reports_and_is_fresh_though_dated_after_the_cutoff
- FAILED tests/test_o235_claude_wokey_routes.py::test_plan_cost_flags_the_post_cutoff_owner_admission
- FAILED tests/test_owner_measurement_route.py::test_route_is_fresh_at_the_release_cutoff_and_flagged_dated_after_it
- FAILED tests/test_plan_reports_provenance.py::test_row_is_in_the_record[aicodingdaily-plus-gpt63astra-wk]
- FAILED tests/test_plan_reports_provenance.py::test_row_is_in_the_record[individualplus2011-plus-gpt63astra-table]
- FAILED tests/test_plan_reports_provenance.py::test_row_is_in_the_record[slopsubs-a1-ember11-everyday-wk]
- FAILED tests/test_plan_reports_provenance.py::test_row_is_in_the_record[slopsubs-a2-ember10-everyday-5h]
- FAILED tests/test_plan_reports_provenance.py::test_row_is_in_the_record[owner-ember11-power-wk]
- FAILED tests/test_plan_reports_provenance.py::test_row_is_in_the_record[apprehensive-ultra-fable52-wk]
- FAILED tests/test_plan_reports_provenance.py::test_row_is_in_the_record[orwamahmoud-ultra-fable52-wk]
- FAILED tests/test_plan_reports_provenance.py::test_row_is_in_the_record[apprehensive-ultra-opus55-wk-2026-12-02]
- FAILED tests/test_publication_reproducible.py::test_offline_stages_regenerate_the_committed_publication
- FAILED tests/test_terminal_bench_plan_pricing.py::test_cohort_rows_get_exactly_plans_candidate_multiple_and_route
- FAILED tests/test_terminal_bench_plan_pricing.py::test_counts_and_plan_frontier
- FAILED tests/test_terminal_bench_plan_pricing.py::test_api_document_and_frontier_count_are_unchanged


Notes from the Orchestrator's first read:
- test_aa_reconciliation_paths: the test sets observedAt 2026-12-03, now > 7 days before the pinned clock -> literal.
- test_bug_hunt_plan_pricing / test_terminal_bench_plan_pricing: GPT-6.3 Astra now has O45 common-GPT routes and the
  4.1 board has 60 rows (55 before), plan frontier 56 vs 52: check each expected value against the data, then update.
- test_o223_review / test_o235_claude_wokey_routes / test_owner_measurement_route: date literals built around the old
  cutoffs (2026-11-26, 2026-12-03); several now compare '2026-12-17' < '2026-12-17'. Decide what each test means under
  the new cutoff (e.g. "dated after the cutoff" fixtures may need their own fixture date, not the committed data).
- test_plan_reports_provenance: 8 rows (aicodingdaily-plus-gpt63astra-wk, individualplus2011-plus-gpt63astra-table,
  slopsubs-a1-ember11-everyday-wk, slopsubs-a2-ember10-everyday-5h, owner-ember11-power-wk,
  apprehensive-ultra-fable52-wk, orwamahmoud-ultra-fable52-wk, apprehensive-ultra-opus55-wk-2026-12-02): their URLs /
  values are not found in the record text the test reads. Find which record file the test reads and whether the E3
  lane records (research/2026-12-17-ember-1-1-admission/plan/**) or the allowance thread's records hold them; register
  the real record, never paste text that the archived source does not contain.
- test_build_scores golden + test_publication_reproducible: regenerated data/scores.json differs from the committed one
  (first byte diff at offset 1462586, near "planAssumedRouteKinds"/"api" adjacentPairs). Find whether the committed file
  is stale (commit the pinned regen) or the build is nondeterministic (fix the cause).
- Coverage 99.94% < 100: valuerank/plan_routes.py line 1003 and valuerank/site/planpricing.py lines 105-108 uncovered.
  Add behavioural tests that reach them, or remove the code if it is dead (prove it).

## Failing e2e (tests/e2e/site.test.mjs), Chromium
- :101 answer page tabs/rows: expected 7, actual 8
- :201 rankings URL state: expected 31, actual 38
- :337 models index lists all 31 models: actual 38 (also fix the test title)
- :359 legacy Terminal-Bench page table: expected 55, actual 60
Verify each new count against site/ and data/ before changing it.

Acceptance: every listed test passes on the Mac targeted run; no test weakened; `git diff --stat` and a short report
per failure (cause class, evidence, change) in research/2026-12-17-ember-1-1-admission/e4d/REPORT.md; signed commit by
name on the branch; git pull --rebase; push.
