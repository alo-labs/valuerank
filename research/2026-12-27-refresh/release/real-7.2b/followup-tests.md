# WBS 7.2b follow-up — test guard revert + test_build_scores repair — record

Lane: Executor, tier medium, ember-xhigh. Real tree
`/Users/shafqat/projects/valuerank-refresh`, branch `claude/project-thread-tepg88`.
No commit/push/branch-switch/stash/reset/index change performed by this lane (the
27 build deletions were already staged with `git rm --cached` by the Orchestrator).
Environment: `export PATH=/Users/shafqat/projects/valuerank-refresh/.venv/bin:$PATH`,
`PYTHONPATH=.`; tests run as `.venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider`.
`VALUERANK_NOW` was never set by hand (only via `pinned_clock`).

No code under `valuerank/` or `scripts/` was edited. No assertion was weakened,
skipped, xfail-ed or deleted; no test was deleted. These are literal/fixture
re-pins of release data to the committed v3.14.0 / 2026-12-28 publication, not new
behaviour: **TDD red is the pre-existing failure** recorded per item below.

## Item 1 — `repo_copy` skip-missing guard reverted (tests/conftest.py)

Removed the 7.2b-lane guard in `repo_copy` (skip tracked files missing on disk);
`pinned_clock` re-pin to `2026-12-28T00:10:50Z` kept. Net diff vs HEAD is now the
single `pinned_clock` line.

Proof the guard is no longer needed: the 27 deleted pages are out of the index
(`git ls-files --cached -- site/data/models/claude-haiku-5-5.json …` → empty), so
`tracked_files` (`git ls-files --cached --others`) no longer lists them.

- Command: `.venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider tests/test_e4c_release.py tests/test_site_viewmodel_golden.py tests/test_draft_r249.py tests/test_clip_gate_valuation_outside.py tests/test_wbs72_refreeze_guard.py tests/test_draft_figures.py tests/test_emit_docs_golden.py tests/test_build_inputs_manifest_reason.py`
  (the 8-file command from `record.md` / `tests-green.log`).
- Red: not applicable (removing a robustness guard; the "red" would be the old
  `FileNotFoundError` on a committed-index tree, which no longer occurs — see proof).
- Green: exit 0, **226 passed** (`followup-targeted8-green.log`).

## Item 2 — tests/test_build_scores.py (19 failures → green)

### Red (pre-existing failure, before any edit)

- Command: `.venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider tests/test_build_scores.py`
- Observed: **19 failed, 142 passed** (161 collected) — identical set to
  `tests-buildscores.log`. Full log: `followup-buildscores-red.log`.

### RCA by failure group (diagnosed before fixing; no code defect found)

The v3.14.0 cohort is 41 ids (`data/aa_metrics.json`). Departed ids still named by
this file's fixtures: `claude-haiku-5-5{,-low,-medium}`, `gpt-6.1-sol-medium`,
`muse-ember{,-xhigh}`. Structural drifts (same properties, new subjects):

| # | Group (tests) | Root cause |
|---|---|---|
| A | `add_off_cohort` KeyError `claude-haiku-5-5` (10 tests: ranked_order, unverified×2, missing_owner, every_model_row, cohort_is_every_plotted, a_retained + via GPT-5.5 source see B) | Default copy source `claude-haiku-5-5` left the roster. Its sibling/snapshot/Bug Hunt/LiveBench rows are gone from every copied input. |
| B | `add_off_cohort(..., source_id="gpt-6.1-sol-medium")` KeyError (near_family×2) | `gpt-6.1-sol-medium` left the cohort with the refresh. |
| C | AA identity ×3 (slug/family/effort on `gpt-6.2-sol`) | `gpt-6.2-sol` is no longer a frontier family primary: GPT-6.2 Sol's required id is now `gpt-6.2-sol-xhigh` (frontier rows medium/high/xhigh; max/low are near rows). The frontier-identity checks (`build_scores.py` ~910–923) never inspect `gpt-6.2-sol`, so the slug mutation fell through to `value_v3.incomplete_configurations` (`pages[aaSlug]` KeyError `other-slug`), the family mutation was masked by the checker's own unmutated E206 bug-hunt failure, and the effort mutation was masked by an O64 agent-manifest mismatch raised later. |
| D | Reasoning-only pair (`_as_reasoning_only` on SOL_URL) | Same move: `gpt-6-2-sol` is near-only now; the reasoning-only check lives in the frontier loop keyed by required id. Mutating the near row no longer selects an effort, so nothing raised. Companion test (aaVariant=None accepted) passed vacuously for the wrong reason. |
| E | Fallback identity (FABLE_URL = claude-fable-5-2) | Fable 5.2 (max) moved from frontier to near-only (retained siblings high/xhigh). The fallback check lives only in the frontier loop, so mutating Fable's capture/inventory/catalog labels never reaches it. |
| F | `test_single_missing_cost…` on `gpt-6.1-sol` | `gpt-6.1-sol` now has `aaEvalCost=None` in the committed data (retained/left-cohort, excluded_incomplete): nulling its cost changes nothing, and `qualityScore` is already None, so `qualityScore is not None` failed. |
| G | `test_provider_claim…` on `muse-ember` | `muse-ember` departed; row lookup StopIteration. |
| H | Literal KeyErrors: `claude-haiku-5-5-low` (unknown display name), `gpt-6.1-sol-medium` pops (cohort-roster, display-name uniqueness) | Departed ids (A/B). |
| I | Post-source-fix residuals in `test_the_cohort_is_every_plotted…` | Cohort size literal 38→41; `gpt-6.2-astra-high` is now excluded_incomplete on all rankings (was aicd+common ranked); `gpt-6.1-sol` rankings now all-False (was max+common ranked); `muse-ember-xhigh` departed (replaced by `claude-opus-5-6`, same property: frontier primary, excluded_incomplete). |
| J | `log_searches` dates + GPT-5.5 O71 entry (near_family_without_overlap, second stage) | `log_searches` stamped `2026-12-17`, now 11 days before the 2026-12-28 pinned cutoff (> 7-day O36 window, `LEAF_SEARCH_MAX_AGE_DAYS`). The 2026-12-17 routes entry it appends to is current staged data (the 2026-12-26 entry is an unstaged freshness check with no `models` key), so that entry was kept and only the search-log date moved to the capture day `2026-12-27`. |

No failure was a real code defect: on the corresponding current-cohort subject
each check raises exactly its expected message (verified by the green run, which
asserts the same messages). The product build is `CHECK_OK` (7.2b record).

### Fix (fixture/literal re-pins only; assertion shapes and messages unchanged)

- `add_off_cohort` default `source_id`: `claude-haiku-5-5` → `muse-ember-1-1-xhigh`
  (in cohort, Bug Hunt + LiveBench + snapshot page present; docstring updated).
  GPT-5.5 fixtures: `source_id="gpt-6.1-sol-medium"` → `"gpt-6.2-sol-medium"` (×2).
- AA identity cases + reasoning-only pair + companion: subject `gpt-6.2-sol` →
  `gpt-6.2-sol-xhigh`; `SOL_URL` → `…/gpt-6-2-sol-xhigh` (the family's frontier
  primary; its inventory/capture rows carry the same effort vocabulary).
- Fallback test: `FABLE_URL` → `…/claude-sonnet-5-6-high`; catalog mutation
  re-pointed to `claude-sonnet-5-6-high` with fallback-free labels
  (`Claude Sonnet 5.6 (High)` / `Sonnet 5.6 (high)`), stripping the committed
  `(High, Default Fallback)` aaName — same property as the old Fable mutation.
- `test_single_missing_cost…`: subject `gpt-6.1-sol` → `gpt-6.2-sol-low`
  (ranked, quality 37.4, real cost; every assertion kept verbatim, id swapped).
- `test_provider_claim…`: `muse-ember` → `muse-ember-1-1` (no tb4 cohortRow, so a
  provider claim is recorded; evaluatedModel/alias/model strings follow the id).
- `test_unknown_display_name…`: `claude-haiku-5-5-low` → `gpt-6-luna-low`.
- `test_every_model_row…`: retained-sibling probe `claude-haiku-5-5-low` →
  `gpt-6-luna-high` (retained/left-cohort sibling of the Luna frontier family;
  same startswith + frontierSelection-is-None + family assertions). Comment
  re-dated (nine → thirteen retained rows at the 2026-12-27 re-capture).
- `test_the_cohort_is_every_plotted…`: `38` → `41`; rankings probes re-pointed
  with identical tuple shapes — `gpt-6.2-astra-high` (now all-False) →
  `gemini-4-neon-medium` (`{max:False, aicd:True, common:True}`, retained tier);
  `gpt-6.1-sol` (now all-False) → `gpt-6-luna-low`
  (`{max:False, aicd:False, common:True}`, the O226 common-only property the
  next line also asserts); `muse-ember-xhigh` → `claude-opus-5-6`.
- `log_searches`: `2026-12-17` → `2026-12-27` (search + openWeb), within the
  7-day O36 window of the pinned 2026-12-28 cutoff.

Diff vs HEAD for this file also includes the 7.2b lane's stamp literal
(`2026-12-17T08:32:22Z` → `2026-12-28T00:10:50Z` at the manifest assertion),
which is correct and unchanged here. Total: 83 lines touched (43+/42−), all
subject/literal swaps; no `assert` logic, message, or test count changed
(161 tests before and after).

### Green

- Command: `.venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider tests/test_build_scores.py`
- Observed: exit 0, **161 passed** (`followup-buildscores-green.log`).

## Item 3 — Full Python + JS suites (light confirmation run)

- Python: `.venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider`
  → **45 failed, 2328 passed, 2 warnings** (2373 collected; 191 s).
  Log: `followup-full-py.log`. None of the 45 is in `tests/test_build_scores.py`
  or `tests/conftest.py`. Per-failure one-line classification:

  - `test_aa_reconciliation.py` ×2, `test_aa_reconciliation_paths.py` ×1 —
    fixture/data drift: reconciliation now reports `blocked` (exit 1) against the
    v3.14.0 inventory instead of `reconciled`.
  - `test_bug_hunt_plan_pricing.py::test_ember_1_1_priced_at_cost_over_lower_bound` —
    data drift: Ember 1.1 pricing expectation names `muse-ember-1-1-xhigh` now.
  - `test_e366_banded_valuation.py` ×5 — data drift: Luna-low banded-record
    literals/page changed at the refresh (incl. `KeyError: 'gpt-6-luna-xhigh'`,
    departed id in that file's fixtures).
  - `test_emit_docs_main.py` ×12 — data drift: README/scores/methodology golden
    literals pinned to v3.13.0 cohort (29 ranked, Opus 5.5 anchors, `v5.0.2`,
    panel sizes) vs the v3.14.0 publication (20 ranked).
  - `test_o209_r248_confirm_fixes.py::test_previous_coverage_counts_are_v312_published` —
    literal drift: previous-release counts now `v3.13.0`.
  - `test_o223_review.py` ×4 — data drift: cutoff-setter search dates/counts
    moved with the 2026-12-26/27 search log (latest staged now 2026-12-17).
  - `test_o235_claude_wokey_routes.py` ×1 — data drift: Anthropic transfer route
    count 86 vs expected 59.
  - `test_owner_measurement_route.py` ×1 — fixture drift: departed
    `claude-haiku-5-5-medium` named in that file.
  - `test_plan_costs.py` ×1 — same departed-id drift (`claude-haiku-5-5-medium`).
  - `test_plan_view.py` ×2 — data drift: departed-row KeyError
    (`GPT-6.1 Sol (max)` route) / StopIteration probes.
  - `test_site_build_main.py` ×4 — data drift: catalogue/page counts 53 vs 50,
    cohort 41 vs 38 literals.
  - `test_site_viewmodel_edges.py` ×3 — data drift: viewmodel probes hit
    missing routes/rows in the new publication (incl. one DID-NOT-RAISE).
  - `test_site_viewmodel_pages.py` ×1 — data drift: models index 41 vs literal.
  - `test_site_viewmodel_units.py` ×1 — literal drift: VulcanBench note text.
  - `test_terminal_bench_plan_pricing.py` ×4 — data drift: TB4 rows 63 vs 60,
    cohort-row multiples/frontier literals.

  All 45 classify as release-data/fixture drift in files outside this lane's
  ownership (the brief scopes fixes to `test_build_scores.py` plus any file a
  remaining failure *requires*; these need their own re-pin lane like 7.2b step 5,
  not behaviour changes). No failure was traced to `valuerank/` code; the
  unmutated golden build inside `test_build_scores.py` (byte-identical outputs)
  passes, which is the direct check that the build reproduces the committed data.

- JS: `NODE_PATH=/Users/shafqat/projects/valuerank/node_modules npm run test:js`
  → exit 0, **372 pass / 0 fail** (21 suites, 100% coverage as reported).
  Log: `followup-js.log`.

## Files changed by this lane

- `tests/conftest.py` — guard removed (net vs HEAD: pinned_clock line only).
- `tests/test_build_scores.py` — re-pins above (83 lines vs HEAD incl. the 7.2b
  stamp literal; this lane's edits are the subject/literal swaps listed).
- `research/2026-12-27-refresh/release/real-7.2b/followup-tests.md` (this note)
  plus evidence logs `followup-targeted8-green.log`, `followup-buildscores-red.log`,
  `followup-buildscores-green.log`, `followup-full-py.log`, `followup-js.log`.

No other `tests/*.py` file was edited: none of the 45 remaining failures is in
scope to fix here (brief: fix `test_build_scores.py`; report the rest).

## Deviations and open questions

- Deviation: none from the brief. In `test_the_cohort_is_every_plotted…` the
  `gpt-6-luna-low` rankings line now duplicates the property asserted on the next
  line (both common-only); kept because the brief requires identical tuple shapes
  with same-property subjects and names no other all-False→`{max,common}` subject
  pair — flagging for the Orchestrator in case a distinct subject is preferred.
  (In the v3.14.0 data no configuration has exactly `{max:True, common:True,
  aicd:False}` except `claude-fable-5-2`/`gemini-4-neon`/`gpt-6.2-sol`, all
  near-tier primaries; those would also satisfy the shape.)
- Open: the 45 full-suite failures above need a re-pin lane (they are the same
  class as 7.2b step 5, in 13 other test files). Recommend scheduling before 7.5.
- Open: `test_e366_banded_valuation.py` includes a `KeyError: 'gpt-6-luna-xhigh'`
  — same departed-id pattern; included in the re-pin lane above.
