## Report — WBS 1.2a/1.3 `build_scores.py` part (E367) + `draft_figures` lint name

Branch `claude/project-thread-tepg88`, worktree `/Users/shafqat/projects/valuerank-refresh`. No commit/push/branch operations. WBS 1.4's additive alias entries in `build_scores.py` (Opus/Sonnet 5.6, Muse Ember 1.1 high/xhigh/max, GPT-6.3 Astra low in `DEVELOPER`/`SHORT`) preserved untouched (verified in diff).

### 1. `tests/test_build_scores.py` — FrontierPhysics tests (red first)

Added three tests at end of file, using existing `world`/`edit`/`model_rows`/`outputs` fixtures:

- `test_frontierphysics_dimension_replaces_critpt` — `CANDIDATES` keys contain `frontierPhysics` (label `"FrontierPhysics"`) and not `critpt`.
- `test_frontierphysics_row_reads_new_field_and_never_critpt(world)` — sets every model's `aa_metrics` to `frontierPhysics: 0.5, critptV2Hard: 0.29`, `gpt-6.1-sol` to `0.31`; asserts published row `frontierPhysics == 0.31`, no scored `critpt` in row/`dims`/legacy weights/coverage fields.
- `test_critpt_only_aa_metrics_leaves_frontierphysics_missing(world)` — `gpt-6.1-sol` loses `frontierPhysics`, keeps `critptV2Hard: 0.99`; asserts `frontierPhysics` in `missingFields`, name in coverage `missingModels`, `availableN`/`sourceAvailableN` each exclude it by one, no `critpt` field.

**Red** — `.venv/bin/python -m pytest tests/test_build_scores.py::test_frontierphysics_dimension_replaces_critpt … -q`:
- Dimension test: `AssertionError: 'frontierPhysics' in ['costComposite', …]` — intended reason. ✅
- Row tests: failed at `run_main` with `ValueError: Cognition: FrontierCode leaderboard: captured 2026-12-27 after the release cutoff … (O60)` (`value_v3.py:999`) — **not** the intended reason; pre-existing stale-data blocker (below). A fixture-only reset of the copied `cognitionCapture.capturedOn` to `2026-12-17` was added to isolate the legacy row read; the build then stops at the next pre-existing blocker.

### 2. `valuerank/build_scores.py` — Edits 1 & 2 (exact, by symbol)

- `CANDIDATES`: `("critpt", "CritPt v2 (hard subset)", True, 3)` → `("frontierPhysics", "FrontierPhysics", True, 3)`, with E367 comment under the retained O136 history line.
- Row dict in `main()`: `"critpt": aa_metrics.get("critptV2Hard")` → `"frontierPhysics": aa_metrics.get("frontierPhysics")`.

**Green**: `.venv/bin/python -m pytest tests/test_build_scores.py::test_frontierphysics_dimension_replaces_critpt tests/test_draft_figures.py::test_known_names_allowlist_includes_intelligence_index_v5_1_1 -q` → `.. [100%]`. The two row tests remain blocked pre-assertion (see §5), through no fault of these edits.

### 3. Edit 3 — comment labels (comment-only, no test)

Both `# 2026-11-26 cohort (AA Intelligence Index v5.0.2)` comments (`DEVELOPER`, `SHORT`) → `# 2026-11-26 cohort (captured at AA Intelligence Index v5.0.2; read at v5.1.1 since the 2026-12-27 refresh)…`.

### 4. `valuerank/draft_figures.py` — lint allow-list

`known_names()` (~line 526): added `"Intelligence Index v5.1.1"` beside retained `"Intelligence Index v5.0.2"`. Existing `tests/test_draft_figures.py` used.

**Red**: new `test_known_names_allowlist_includes_intelligence_index_v5_1_1` failed `AssertionError: 'Intelligence Index v5.1.1' in […known_names…]`. **Green** after edit (same command as §2).

**Deviation (structural, verified empirically):** `lint()` alone cannot be red for this string — `_NOT_A_FIGURE` already strips `v<digits>` tokens, so `lint("Today the Intelligence Index v5.1.1 rows lead.", names_without_v511, …) == []` even before the edit. The list is consumed via `check() → known_names(scores) → lint(...)`, so the test pins allow-list membership semantically (v5.1.1 present, v5.0.2 retained) **and** asserts `lint(...) == []`. No large fixture needed (`SCORES` already loaded at test-module top). Written red-first, not retrospective.

### 5. Full targeted run

`.venv/bin/python -m pytest tests/test_build_scores.py tests/test_draft_figures.py -q` → **185 collected (161+24), 26 FAILED + 6 ERROR, 153 passed**. Every failure is pre-existing stale-data breakage, confirmed identical on untouched tests (e.g. `test_single_missing_cost_leaves_that_row_unnormalized`):

- **Cause A — cognition clock (24 build_scores tests: 18 FAILED + 6 `built` ERRORs… i.e. all `world`/`built` builds except the 2 new row tests):** `ValueError: Cognition: FrontierCode leaderboard: captured 2026-12-27 after the release cutoff … (O60)` — copied `data/leaf_evidence.json` (WBS 3d lane's dirty file) has `capturedOn 2026-12-27` vs pinned cutoff `2026-12-17T08:32:22Z`.
- **Cause B — automationBench searches (the 2 new row tests, after in-fixture clock reset):** `ValueError: claude-fable-5-2-high: no exhaustive search for automationBench logged within 7 days of the cutoff (O36)` — v3 readers now take renamed v5.1.1 fields (`automationbenchPartialScore`, `frontiercode20`) absent from pre-refresh `data/aa_metrics.json`/snapshot (still `critptV2Hard` only, no `frontierPhysics` anywhere). Resolves at WBS 2.2 regeneration.
- **Cause C — stale figures manifest (3 draft_figures tests):** `data/figures.json is stale (run npm run build:docs)` — `named_figures` now emits `*.weight.frontierPhysics: 3.33` vs committed `*.weight.critpt: 3.33` in all three rankings; regenerated by the docs lane, not owned here.

Failing tests by name: `test_golden_outputs_match_committed`, `test_ranked_order_and_exclusions`, `test_manifest_and_outputs_list_expected_relative_paths`, `test_without_bug_hunt_every_configuration_needs_a_logged_search`, `test_unverified_reasoning_variant_reports_owner_default_scores`, `test_unverified_reasoning_variant_without_numeric_scores`, `test_missing_owner_result_has_plain_exclusion_reason`, `test_unavailable_cost_drops_the_cost_dimension`, `test_single_missing_cost_leaves_that_row_unnormalized`, `test_provider_claim_for_primary_model_is_recorded`, `test_official_terminal_bench_row_beats_provider_claim`, `test_every_model_row_reports_its_aa_frontier_tier`, `test_footnote_of_the_best_configuration_is_passed_through`, `test_frontier_selection_summarises_near_families`, `test_near_family_without_overlap_coverage_still_ranks`, `test_frontier_family_that_is_also_near_keeps_only_the_frontier_inclusion_reason`, `test_the_cohort_is_every_plotted_frontier_and_near_configuration`, `test_deferred_near_family_counts_but_adds_no_ranked_model`, `test_module_entry_point_runs_main_and_exits_zero`, `test_the_legacy_composite_takes_terminal_bench_only_at_the_configurations_effort`, `test_a_retained_configuration_is_a_left_cohort_row`, `test_frontierphysics_row_reads_new_field_and_never_critpt`, `test_critpt_only_aa_metrics_leaves_frontierphysics_missing` (build_scores); `test_the_published_draft_is_the_rendering_of_its_source`, `test_check_reports_a_stale_draft_a_stale_manifest_and_a_broken_placeholder`, `test_module_entry_point` (draft_figures); ERROR fixtures: `test_weights_reflect_priorities_and_sum_to_100`, `test_bug_hunt_emphasis_weight_matches_published_percentage`, `test_metric_coverage_percentage_and_renormalized_priority`, `test_pareto_frontier_excludes_dominated_rows`, `test_cost_is_api_cost_per_index_point_on_a_log_scale`, `test_score_coverage_matches_counts`.

### 6. Acceptance greps

- `grep -n "critpt" valuerank/build_scores.py` → **no matches**.
- `grep -n "CritPt" valuerank/build_scores.py` → only lines 299–300 history comments (retained O136 successors line; new E367 line “CritPt v2 stays raw, unscored”). **No scored CritPt entry survives**; survivors are comments only, by design. (Unversioned `# O132 (AA Intelligence Index v5 cohort)` comments at lines 48/167 also remain — they carry no `v5.0.2` label and were outside Edit 3.)

### 7. Notes file

`research/2026-12-27-refresh/notes/wbs1-build-scores-pending.md`: appended “Applied” section (edits, tests, red/green, blockers with causes).

### Open questions for Orchestrator

1. The two row-level tests cannot go green until WBS 2.2 regenerates `aa_metrics` (Cause B) and the cognition clock aligns with the pinned cutoff (Cause A); re-run them then. The in-fixture `capturedOn` reset should be inert by then but may be dropped if the verifier prefers.
2. `data/figures.json` regeneration (Cause C) belongs to the docs/build lane — confirm it is scheduled before the final gate (WBS 7 runbook `build:docs`).

<!-- tool calls: {"ctx_read": 6, "bash": 34, "ctx_search": 2, "read": 16, "edit": 8} -->
