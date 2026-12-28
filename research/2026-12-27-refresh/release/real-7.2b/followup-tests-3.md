# WBS 7.2b follow-up 3 — repair of the Verifier's objections O1–O9 (`verify-72breal.md`)

Lane: Executor fixer, high tier, sonnet-high. Real tree `/Users/shafqat/projects/valuerank-refresh`, branch
`claude/project-thread-tepg88`, HEAD `614215eb`. No commit/push/branch-switch/stash/reset/index change. No
`refreeze.py`, `build_scores`, `regen.sh` or data-producing script was run. Only `npm run build:site` (item 9).
Test command base: `.venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider <file or id>`.
Perturbation harness (`/tmp/perturb.py`, scratch, not committed): replaces one expected literal in the file under
test, runs the named test, prints the failure, **always restores the file**. "Perturb" below = this procedure; each
perturbation was observed red and the file restored byte-identical (`git diff --stat` confirms only the intended hunks).

Files changed (all mine): `tests/test_site_viewmodel_golden.py`, `tests/test_bug_hunt_plan_pricing.py`,
`tests/test_e366_banded_valuation.py`, `tests/test_owner_measurement_route.py`, `tests/test_e4c_release.py`,
`tests/test_emit_docs_main.py`, `tests/test_o223_review.py`, `tests/test_terminal_bench_plan_pricing.py`,
`tests/test_tb4_20261227.py`, `tests/test_site_templates.py`, `tests/fixtures/site/templates/changelog.json`,
`valuerank/site/templates/changelog.html`, `valuerank/site/viewmodel.py` (`changelog_page`), regenerated
`site/changelog/index.html`, new `research/2026-12-27-refresh/prices/banded-price-records.json`.
`subagent-model-scores.csv` was already modified by another lane at start; untouched by me.

## O1 — `test_model_document_leaves_components_routes_and_scenarios` (golden)

Subject `claude-fable-5-2-high`. Absolute values read from committed data (not from the viewmodel):
`data/aa/aa_v432_snapshot.json pages[model.slug=claude-fable-5-2-high].model.frontiercode20 = 0.491275757575758`;
`data/bug_hunt.json models[claude-fable-5-2-high]`: `fixedOf105 43 + extras 16.5 = 59.5`, evaluatedModel
`Fable 5.2 (high effort) - mean of 2`.
- Replaced `approx(frontiercode["value"])` by `approx(0.4913, abs=1e-4)` (the original pin shape).
- Replaced self-referential `100*value/213.7` by `value == approx(59.5)` **and** `normalized == z == approx(100*59.5/213.7)`.
- Replaced `assert evaluatedVariant` by `"Fable 5.2 (high effort)" in evaluatedVariant`.
- Perturbation (each red, then restored): `0.4913→0.4063` → `0.491275… == 0.4063 ± 1.0e-04`; `59.5→109.6` →
  `59.5 == 109.6 ± 1.1e-04`; substring `→"GPT-6.1 Sol"` → `'GPT-6.1 Sol' in 'Fable 5.2 (high effort) - mean of 2 / Claude Code'`.
- Green: `…::test_model_document_leaves_components_routes_and_scenarios` 1 passed. TDD note: the starting state is a
  tautology that passes, so "red" is the perturbation of the new literals, as the brief prescribed.

## O2 — `test_ember_1_1_priced_at_cost_over_lower_bound` (bug-hunt plan pricing)

Restored `modelId`; removed every `or` escape hatch; added module table `EMBER_1_1_EXPECTED` keyed by effort with
exact `(modelId, routeId, grade, flags)` per row, read from `bug_hunt_view` over committed `data/plan_cost_routes.json`
(routes `…-owner-reading`, `…-high-assumption`, `…-xhigh-assumption`) and `scores.json v3.planRows`
(representative rows: `muse-ember-1-1` reports, `-high`/`-xhigh` assumption). Rows: xhigh (`muse-ember-1-1-xhigh`,
assumption), max / medium / low / minimal (`muse-ember-1-1`, owner-reading, reports; medium/low/minimal also carry the
effort-invariant flag), high (`muse-ember-1-1-high`, assumption). Also asserts the exact set of six efforts (a
row appearing/vanishing fails), `flags ==` exact list (old test only `any("O234")`), 10.92 multiple, cost = cost/10.92,
and planLabel text per grade. **Stronger than 0e3f9b56** (old: only max-shape for all rows, `any` on flags).
- Perturb: max grade `reports→assumption` → `'reports' == 'assumption'`; max modelId → `-high`; effort key `high→high2`
  → set mismatch; xhigh flags drop capacity → one-item diff; xhigh routeId → `…-xhigh-owner-reading` → mismatch.
- Green: file 12 passed.

## O3 — `test_plans_document` (workload-unmatched subject)

`claude-opus-5-5` has departed; the property (measuredOnly `"measured, target-workload unmatched"` + flag
`workload-unmatched`) still exists in committed data: 8 of 20 candidates. Now asserted **unconditionally** on
`gpt-6-2-sol` (routeId `chatgpt-plus-gpt-6.2-sol-user-reports`), plus an exact set pin of the 8 holders
(Gemini 4 Neon ×3, GPT-6.2 Sol ×5) with the flag on each; the `if any(...) else None` disjunction is gone. Also
`claude-opus-5-6` is asserted to have no candidate (data fact; was the old vacuous branch). Counts at v3.14.0:
8 unmatched / 11 "no measured route" / 1 identified.
- Perturb: status `→identified` fails (`measured, target-workload unmatched == … identified`); drop `gpt-6-2-sol-xhigh`
  from the set → extra item; routeId `…reportsX` fails.
- Green: `…::test_plans_document` 1 passed.

## O4 — `test_registered_records_match_the_archived_provider_pages`

Root cause (investigated): the evidence file read by the test is
`research/2026-12-17-ember-1-1-admission/e4e/banded-price-records.json` (E366 phase A, a closed release folder). The E377
Astra record (`openai-gpt-6-3-astra-banded-2026-12-27`) was added by WBS 3e to `data/price_records.json` and is evidenced by
the **archived** provider page `research/2026-12-27-refresh/prices/openai-pricing-data.BVUpgRIh.js` (sha256 `c2a61ab3…`,
verified equal to the record's `source.sha256`; README of that folder documents it). So archived evidence exists on disk;
it was only not registered in an evidence file the test reads. **I first appended the entry to the e4e file (the item-8
exception)** and the test went green, but `tests/test_build_inputs_manifest_reason.py::test_dec17_release_folder_has_no_diff_from_head`
(Verifier H: the closed Dec-17 folder has no diff vs HEAD) went red — so I **reverted the e4e file byte-for-byte to HEAD**
and instead created the companion evidence file `research/2026-12-27-refresh/prices/banded-price-records.json` (same
shape, one record = the registry record verbatim, with the sha-bound source). The test now builds
`evidence = e366(4 from e4e) + e377(1 from the new file)` and asserts **full equality** `{id: record} == registry records`,
`len == 5`, and for **every** evidence record that the sha256 of the source file on disk equals the recorded sha256
(new strength: the old test only checked file existence). **Stronger than 0e3f9b56.**
- Red: before registering, the full-equality assertion failed with `Right contains 1 more item: {'openai-gpt-6-3-astra-banded-2026-12-27': …}` (the registry had it, evidence did not).
- Perturb (on the new evidence file): `input 8.0→9.0` → differing-items; id `…12-27→…12-28` → "Left contains 1 more item"; sha → zeros → hash mismatch; drop the E377 file read (`e377 = []`) → `Right contains one more item`.
- Green: file 15 passed; `test_build_inputs_manifest_reason.py` + `test_price_records_2026_12_27.py` 28 passed.
- New untracked file `research/2026-12-27-refresh/prices/banded-price-records.json` must be committed with the rest.

## O5 — `test_owner_measurement_route.py` evidence date

Renamed `test_route_is_fresh_at_the_release_cutoff_and_flagged_dated_after_it` →
`test_route_evidence_dated_2026_12_17_is_fresh_in_the_window_unflagged_at_the_cutoff_and_flagged_at_an_earlier_one`
(no other file/test references the old name except research notes). Exact date pin kept
(`evidenceDate == date(2026,12,17)`). Rule check: O60 (`value_v3.check_source_clocks`) lets material dated after the
cutoff stand only if its last update is **strictly before the cutoff's day** (`date.fromisoformat(updated) < release_day`);
the plan-side owner-admitted flag fires when `evidenceDate > release_day` (`plan_routes.plan_cost`). So the correct
assertion is the strict one: `window.start <= evidence_date < day == window.end`, and no `"dated after"` flag at `day`
(checked: `plan_cost(1000, selected, day)` carries only valuation/capacity flags; at 2026-12-16 it carries "owner-admitted
evidence dated after the 2026-12-16 cutoff (O234)", also verified by hand). The 2026-12-03 dated-after fixture part is unchanged.
The old equality (route dated *on* the cutoff day) is false by data fact (cutoff 2026-12-28, route 2026-12-17); the stricter
O60 inequality plus window membership is what the rule requires.
- Perturb: date `17→16` fails; `evidence_date < date(2026,12,17)` (boundary) fails; passing the 12-16 day to `plan_cost` fails (`assert not True`: flag present).
- Green: file 5 passed.

## O6 — `test_banded_rows_are_anchor_references_and_fable_52_is_not`

Made unconditional: an explicit `expected` map per `(ranking, row)` read from `data/scores.json`:
common: luna-low `flat`, luna-medium `{166637333, 207783}`, luna-high `{683690117, 1024483}`; aicd: luna-medium and luna-high
(same tokens). Loop collects `seen[(track,row)]` = `"flat"` iff no `appliedRecord` else the `impliedBandTokens` dict, asserts
`gate.outcome == compatible as captured` for each, flat rows additionally assert no tokens, and ends with `assert seen == expected`
(missing/added row, unapplied row, or token change all fail; no `if` skip). Fable/anchor-reference checks unchanged.
Note: the old list also contained `muse-ember`/`muse-ember-xhigh` ids, which are not rows at v3.14.0 (departed; the
`or` in the old line was dead for them) — data-forced, argued.
- Perturb: luna-low `flat→luna_medium`; aicd luna-high `→flat`; output token `207783→207784`; drop an aicd entry — all red with dict diffs.
- Green: file 12 passed.

## O7 — three sub-items

1. `test_emit_docs_main.py::test_readme_flags_unranked_plan_and_subset_rows`: GPT-6.2 Astra (max) is **not a row any more**
   (README v3.14.0 has no such configuration; asserted explicitly as a data fact, `"GPT-6.2 Astra (max)" not in rows`).
   Equivalent cell, same route kind (ChatGPT Pro 500 common-GPT assumption, 10.772×), pinned with the committed README text
   on every present row of that kind: GPT-6.1 Terra (medium/high/xhigh)
   `"ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption)"` + flag `route possibly superseded, fault window`.
   Perturb: `10.772×→10.77×` → red on `medium`; effort `xhigh→max` → `KeyError: 'GPT-6.1 Terra (max)'`. Green: file 28 passed.
2. `test_o223_review.py`: renamed to
   `test_the_committed_log_names_the_cutoff_day_freshness_check_as_the_setter_and_the_2026_12_17_staged_search_as_the_source_of_the_stage_figures`.
   Added pins `cutoff == "2026-12-26"`, `staged < cutoff`, and kept the old staged-search property, still meaningful: with the
   freshness checks removed from the committed log, `stagedSearch == "2026-12-17"`, `cutoffSetBy == "that search"`, stage count equal
   (4). Perturb: staged date, no-check stagedSearch `→2026-12-26`, stage count `4→3` all red. Green: file 17 passed.
3. `test_terminal_bench_plan_pricing.py`: the zero-cost `continue` now records `zero_cost_cohort[model] = (cohortId, representative routeId,
   multiple)` and, after the loop, asserts it equals exactly
   `{"Muse Ember 1.1 (xhigh)": ("muse-ember-1-1-xhigh", "muse-code-power-muse-ember-1-1-xhigh-assumption", ≈10.92)}`
   (cohort parity restored: representative exists, route/multiple pinned, plan None). `test_rows_without_a_positive_cost_stay_null`
   also pins the full zero-cost set `{Muse Ember 1.1 (xhigh), Hy4 Flash (none), Inkling Small (none)}`.
   Perturb: multiple `10.92→11.92` red; drop `Inkling Small (none)` from set red; `zero_cost_cohort == {}` red. Green: file 10 passed.

## O9 — `tests/test_tb4_20261227.py` and gitignored `data/tb4-scrape.json`

Root cause: `.gitignore:47` (`data/tb4-scrape.json`, under "Refresh scratch and browser captures; canonical text/JSON evidence
remains tracked") originated as `.refresh/v1.4/tb4-scrape.json` in `ea1f0e0a` ("add livebench and terminal-bench 4 coverage"),
moved to `data/` by `2657bdb4` (repo reorganisation). It is the **default output of `npm run capture:tb4`** (`scripts/scrape-tb4.js`),
a local working copy by design, and `tests/test_conftest_fixtures.py` asserts "ignored local captures must not be copied". The
reason still holds, so I did **not** propose un-ignoring; the refresh already commits the canonical capture:
`research/2026-12-27-refresh/third-party/tbench/tbench-scrape-2026-12-26.json`, sha256 `edb7d18a…` = `data/tb4.json source.captureSha256`
(= the ignored file's sha, verified). The test now reads that tracked file and **additionally asserts its sha256 equals
`doc["source"]["captureSha256"]`** (stronger: previously the ignored file's identity was unchecked), keeps every other assertion
(63 rows, `capturePath == "data/tb4-scrape.json"` — the recorded build path, `capturedAt == scrapedAt`, cohortRows, 41, literal set).
It never skips.
- Red: in `git archive HEAD` extract (no ignored files): `FileNotFoundError` → `1 failed` (before my change).
- Perturb: row count `63→64` red; `captureSha256→"0"*64` red (sha diff).
- **Clean-checkout proof:** scratch `git archive HEAD` + my changed/new files overlaid (no ignored files; `data/tb4-scrape.json` confirmed absent):
  the 18-file group below, including this test → **333 passed**. Scratch deleted.

## O8 — changelog 404 links

Renderer: `valuerank/site/templates/changelog.html` (rank-change `<a href="/models/{{ c.slug }}/">`), page data from
`viewmodel.changelog_page`. Departed models appear in `rankChanges` of historic releases (data in the history), so the fix
is at render time, not by editing history.
- Red (written first, recorded in `/tmp/o8-red.txt`):
  `pytest tests/test_site_templates.py tests/test_site_viewmodel_golden.py -k "changelog or benchmark_pages"` →
  `FAILED test_site_templates.py::test_changelog_links_only_models_with_a_page_and_names_the_rest_as_plain_text`,
  `FAILED test_site_viewmodel_golden.py::test_rendered_changelog_links_only_existing_model_pages` (rendered golden: 404 slugs
  such as `claude-opus-5-5`, `gemini-4-carbon` linked), `FAILED …::test_benchmark_pages_wrap_their_documents` (view model has no
  `modelSlugs`) → 3 failed, 8 passed. Intended reason: links to slugs without a page.
- Fix: `changelog_page` returns `{"changelogJson", "modelSlugs": sorted(bundle.models)}`; template links only
  `c.slug in page.modelSlugs`, else renders the (autoescaped) name as text. Fixture `changelog.json` gained a departed
  `departed-two` change and `modelSlugs: ["alpha-one"]`.
- Green: `test_site_templates.py test_site_viewmodel_golden.py test_site_viewmodel_pages.py test_site_build_main.py` 167 passed.
- Regeneration: `VALUERANK_NOW=2026-12-28T00:10:50Z` (read from `data/ranking_summary.json observedAt`, shell-local) `npm run build:site`
  → `v3.14.0`, 53 pages. `git diff --stat -- site` → **only `site/changelog/index.html`** (14+/14−); no site JSON changed.
  After the build, all 23 `/models/<slug>/` hrefs in the changelog point to existing `site/models/<slug>/index.html`.
  The old pre-existing pattern (16+ historical departed slugs) is also fixed, not only the 7 the Verifier named.

## Green summary

Command (files I touched + site/changelog tests + neighbours that read the same data):
`.venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider tests/test_tb4_20261227.py tests/test_bug_hunt_plan_pricing.py tests/test_e366_banded_valuation.py tests/test_e4c_release.py tests/test_emit_docs_main.py tests/test_o223_review.py tests/test_owner_measurement_route.py tests/test_site_viewmodel_golden.py tests/test_terminal_bench_plan_pricing.py tests/test_site_templates.py tests/test_site_viewmodel_pages.py tests/test_site_build_main.py tests/test_site_viewmodel_units.py tests/test_site_viewmodel_edges.py tests/test_build_inputs_manifest_reason.py tests/test_price_records_2026_12_27.py tests/test_o209_r248_confirm_fixes.py tests/test_wbs6_docs_2026_12_27.py`
→ **333 passed, 1 warning** in the real tree and in the clean `git archive HEAD` overlay. Per file (real tree): tb4 1,
bug_hunt_plan_pricing 12, e366 15, e4c 12, emit_docs_main 28, o223 17, owner_measurement 5, golden 35, tb_plan_pricing 10,
templates 109, viewmodel_pages 13, site_build_main 10, units 34, edges 11. No full suite, no coverage, no JS run.

## Strength ledger vs 0e3f9b56 (where the data forces a change)

- O1/O2/O4/O6/O9: stronger than the original (absolute pins, exact tables, sha checks).
- O3: the old subject left the roster; the property is pinned on a present subject and its exact holder set — different subject, stronger scope.
- O5: equality-to-cutoff-day is false by data (route 2026-12-17, cutoff 2026-12-28); replaced by exact date + strict O60 inequality + window + no-flag check.
- O7: Astra (max) no longer a row (asserted); equivalent route-kind cell pinned on 3 present rows.
- O6 note: `muse-ember`, `muse-ember-xhigh` ids dropped from the list because they are not v3.14.0 rows (they were never matched either).

## Open questions for the Orchestrator

1. The new evidence file `research/2026-12-27-refresh/prices/banded-price-records.json` and the regenerated `site/changelog/index.html`
   are uncommitted changes in the worktree; they must be in the 7.2b commit (untracked file would otherwise fail O4 on clean checkout).
2. `subagent-model-scores.csv` shows as modified in the worktree from before this lane (another lane); not touched.
3. The Verifier's other objections (O10 uncommitted `regen.log`) are outside this brief and untouched.
