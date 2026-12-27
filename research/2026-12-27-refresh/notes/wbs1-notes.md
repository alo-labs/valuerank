# WBS 1.1 / 1.2 / 1.2a / 1.3 notes (2026-12-27)

Lane: pipeline adaptation to AA Intelligence Index v5.1.1 (PLAN.md rev 50, WBS 1).
Owned files only were edited; `valuerank/build_scores.py` was not touched (see
wbs1-build-scores-pending.md). No data regeneration was run; `data/aa_metrics.json`
and `data/provider_claims.json` are unchanged on disk.

## 1.1 Precondition: AutomationBench-AA v1.5 covers 100 tasks (score and cost)

- Note: `research/2026-12-27-refresh/aa/automationbench-v1.5.md`
- Saved page: `research/2026-12-27-refresh/aa/automationbench-eval-2026-12-27.html`
  (611,954 bytes), headers in `automationbench-eval-headers-2026-12-27.txt`,
  SHA-256 `73c8de55c2665510a2737048eaa9933037e7e78d3d8d5e52ec2305189d65116c`.
- Fetch instant (UTC): 2026-12-27T07:29:34Z, plain HTTPS (`curl`).
- URL correction: the plan's example `https://artificialanalysis.ai/evaluations/automationbench`
  returned HTTP/2 404 (x-matched-path /404). AA's sitemap lists
  `https://artificialanalysis.ai/evaluations/automationbench-aa`, which returned HTTP/2 200;
  that is the archived page. Recorded in the note.
- Quotes (verbatim in the note):
  - "AutomationBench-AA v1.5 runs a private set of 100 tasks across six business domains
    (Finance, HR, Marketing, Operations, Sales, and Support)..." with the preceding sentence
    "AutomationBench-AA v1.5 scores each task as the share of its objectives the model completes,
    or zero if the model triggers any guardrail violation, and reports the mean across tasks."
  - "AutomationBench-AA v1.5: now runs 100 private tasks three times each, instead of 657 tasks
    once, and no longer reports Tasks Completed."
  The page's cost material is "AutomationBench-AA v1.5 score vs. average cost per task (USD)" /
  "Average cost per task in the evaluation" over the same run, so score AND cost cover 100 tasks.
  Precondition satisfied; the 657 -> 100 change was applied.

### basket.py (1.1)

- `INDEX_SDLC_TASKS["automationbench-aa"]` 657 -> 100.
- `INDEX_RESIDUAL_TASKS`: `critpt-v2-hard: 40` -> `frontierphysics: 54`.
- `INDEX_EVALUATION_WEIGHTS`: `critpt-v2-hard: 0.10` -> `frontierphysics: 0.10`.
- Header comment above `INDEX_EVALUATION_WEIGHTS` rewritten from the 2026-12-26 pages:
  all 36 current pages reproduce within O175's 1e-3 band; 24 of 36 exactly; the 12 Claude
  pages (Opus 5.6 x5, Sonnet 5.6 x4, Fable 5.2 x3) within 8.75e-4; no sign claimed for the
  residuals. The old "relative error below 1e-6 except Opus 5.5/Fable 5.2, 0.02-0.07%" claim
  (made from the 2026-10-30/2026-11-26 pages) is gone.
- Module docstring and the task-count header now say Index v5.1.1.

Red: `tests/test_basket.py::test_index_v511_task_counts_and_frontierphysics_successor`
(failed on the old counts/keys) -> green in the full file run below.

## 1.2 Field readers (grep, not line numbers)

New field names taken from `research/2026-12-27-refresh/aa/aa-pages.json`
(36 current pages): `frontiercode20` (36, all non-null), bare `frontiercode` (36 present,
only 9 non-null), `automationbenchPartialScore` (36, all non-null),
`frontierphysics` (36, all non-null), `critptAgenticHard` (36 present, 34 non-null);
cost slug `frontierphysics` (36). The old spellings `frontierCode20` /
`automationBenchPartialScore` do not appear on the 2026-12-27 pages.

| Module / symbol | Change |
|---|---|
| `build_aa_metrics.py` `PRIMARY_EVALUATIONS` | `automationBenchAA` aaKey -> `automationbenchPartialScore`; `frontierCode20` aaKey -> `frontiercode20`; CritPt entry replaced by `frontierPhysics` (aaKey `frontierphysics`, weightPct 10) |
| `build_aa_metrics.py` `main()` metrics | `automationBenchAA` reads the new field only; `frontierCode20` reads `frontiercode20` first, `frontierCode20` fallback, bare `frontiercode` never read; new `frontierPhysics` metric from `frontierphysics`; `critptV2Hard` kept in the metrics dict as raw, unscored (not in `PRIMARY_EVALUATIONS`, so it leaves the coverage `fields` primary group) |
| `build_aa_metrics.py` `SUPPLEMENTAL_FIELDS` | `automationBenchPartialScore` -> `automationbenchPartialScore` (supplemental mirrors the page field name) |
| `value_v3.py` `FRACTION_LEAVES` + `leaf_evidence()` | `frontierCode` -> `frontiercode20` (with `FRONTIERCODE20_FALLBACK_FIELD`/`aa_fraction_leaves()` fallback to `frontierCode20`; bare `frontiercode` not read); `automationBench` -> `automationbenchPartialScore` (new only); `critpt`/`critptAgenticHard` removed; `frontierPhysics` -> `frontierphysics` added |
| `value_v3.py` `BASKET_SCOPE_EXCLUDED` | `critpt` -> `frontierPhysics` (the residual leaf it priced) |
| `value_v3.py` `SAMPLING_TASKS` | `critpt` entry replaced by `frontierPhysics` = residual tasks (54, labelled an approximation: partial-credit leaf read as a binomial share); `automationBench` follows basket (100) automatically |
| `cost_diagnostics.py` `LEAF_FAMILIES` / `MATCHED_FAMILIES` | `critpt`/`critpt-v2-hard` -> `frontierPhysics`/`frontierphysics` (54) |
| `cost_diagnostics.py` `SOLVED_FRACTION_LEAVES` | `critpt` removed, `frontierPhysics` NOT added (partial-credit leaf: no cost per solved task) |
| `quality.py` `COMMON_LEAVES` / `LEAF_DOMAINS` | `critpt` leaf -> `frontierPhysics` ("FrontierPhysics", knowledge, 10/3, aa) in every track via `COMMON_LEAVES` (aicd track takes `COMMON_LEAVES[2:]`, so it follows automatically); domain (`fraction`, 0, 1) carried over |
| `emit_docs.py` `LEAF_TRANSFORMS` / `sampling_counts_text()` labels | `critpt` -> `frontierPhysics` (transform `z = 100 x score` unchanged in substance; sampling sentence now names FrontierPhysics with `SAMPLING_TASKS` = 54) |
| `site/viewmodel.py` `LEAF_INFO` | `critpt` entry -> `frontierPhysics` (`BENCHMARK_URLS["FrontierPhysics"]`) |
| `publication.py` `BENCHMARK_URLS` | added `"FrontierPhysics": https://artificialanalysis.ai/evaluations/frontierphysics` (live 200, in AA's sitemap). `"CritPt v2"`/`"CritPt"` URLs kept (raw references still resolve) |

Red test (1.2): `tests/test_value_v3.py::test_leaf_evidence_reads_v511_fields_and_never_critpt_or_bare_frontiercode`
— old-only AutomationBench page misses the leaf; old-spelling FrontierCode fills via fallback;
bare-`frontiercode`-only page misses `frontierCode`; plus the 1.3 reds below. Also
`tests/test_build_aa_metrics.py::test_main_automationbench_reads_new_field_only` and
`::test_main_frontiercode_fallback_old_spelling_and_bare_never_read`.
All failed before the change (old readers) and pass after.

## 1.2a AA version strings -> v5.1.1

Changed (each was "Artificial Analysis Intelligence Index v5.0" or "v5.0.2"):

- `build_aa_metrics.py`: output `benchmarkVersion` -> v5.1.1; provider-claim exact-version
  gate (`exact_version`) now compares against v5.1.1 (a claim citing v5.0 is no longer
  exact-version); coverage-output note now ends "...into v5.1.1 components."; header
  comments (docstring, `PRIMARY_EVALUATIONS`, `SUPPLEMENTAL_FIELDS`) updated.
- `capture_aa.py`: docstring, derived-cost comment, and output `benchmarkVersion` -> v5.1.1.
- `site/viewmodel.py`: `AA_SOURCE` -> "Artificial Analysis model page (Intelligence
  Index v5.1.1)".
- Test literals updated consistently: `tests/test_build_aa_metrics.py` (`VERSION` const,
  and the rejected-claim fixture now cites v5.0 instead of v4.3.2 so it exercises exactly
  the stale-version rejection; the eligible `claim()` helper uses `VERSION` = v5.1.1),
  `tests/test_capture_aa.py` (document `benchmarkVersion` assertion; docstring),
  `tests/test_site_viewmodel_units.py` (new `AA_SOURCE` assertion),
  `tests/test_basket.py` (docstring only).

`aa_reconciliation.py` needs no code change: its inventory-vs-metrics check is an equality
check (`doc["benchmarkVersion"] != metrics["benchmarkVersion"]`), and the research inventory
(`aa_reconciliation_inventory.json`, observed 2026-12-26) already carries v5.1.1. Once a
later lane regenerates `data/aa_metrics.json` with the new builder (which now emits v5.1.1),
the check passes; against the committed v5.0 `aa_metrics.json` it still fires, as expected
before regeneration (verified by reading the check and comparing strings; the committed
inventory in `data/` is v5.0 and matches the committed metrics today).

### provider_claims.json re-check (every entry, against the v5.1.1 gate)

Gate: `eligibleForRanking is True` AND `benchmarkVersion == "Artificial Analysis Intelligence
Index v5.1.1"` AND `providerVariant == selected AA variant` AND numeric value AND leaf
missing (build_aa_metrics.py `main()`).

| claimId | benchmarkVersion on file | Gate result | Disposition |
|---|---|---|---|
| deepseek-v41-flash-terminal-bench-40-20260910 | "4.0" | not exact-version (and component `resolutionRate` is not a metrics key) | **no change** — already ineligible under both v5.0 and v5.1.1 gates; retained for audit |
| google-gemini-37-flash-gdp-pdf-20260813 | "not stated by provider" | not exact-version; `eligibleForRanking: false` | **no change** |
| google-gemini-37-flash-automationbench-20260813 | "Provider private set; AA version not stated" | not exact-version; `eligibleForRanking: false` | **no change** |
| xiaomi-mimo-v26-pro-deepswe-20260922 | "not established as AA DeepSWE v1.1" | not exact-version; `eligibleForRanking: false` | **no change** |
| xiaomi-mimo-v26-flash-deepswe-20260922 | "not established as AA DeepSWE v1.1" | not exact-version; `eligibleForRanking: false` | **no change** |

`data/provider_claims.json` is therefore unchanged (no entry was or becomes eligible, so no
entry is updated with source+date). `git diff data/provider_claims.json` is empty.

### `grep -rn "v5.0" valuerank` survivors (intentional)

- `valuerank/basket.py` (comment): "Since Index v5.0.2 (read 2026-11-26) a model page no
  longer lists each evaluation's cost per task..." — dated history of when the weighted-cost
  format began; still true, and the v5.1.1 sentence now sits beside it.
- `valuerank/value_v3.py` (comment in `leaf_evidence`): "Index v5.0.2 runs 4.1 ... where
  v5.0 ran 4.0, so the leaf takes the successor at its weight." — dated rationale for the
  Terminal-Bench leaf; not a current-version label.
- `valuerank/draft_figures.py:526`: "Intelligence Index v5.0.2" in `known_names()` — a
  name-matching list for the changelog "today"-sentence lint; naming the old version there
  is how older drafts are recognised. Not owned by this lane (not in the owned list);
  recorded here for the Orchestrator. (The same list already carries v4.3.2 and Coding Agent
  Index v2.0/v2.1 as historical names.)
- `valuerank/build_scores.py` (two cohort comments, lines ~123/~241 and the CANDIDATES
  comment): "2026-11-26 cohort (AA Intelligence Index v5.0.2)" — belongs to the other lane;
  see wbs1-build-scores-pending.md. These are dated cohort history, not current labels.

No other `v5.0`/`v5.0.2` label remains in owned files.

## 1.3 FrontierPhysics leaf (new key `frontierPhysics`)

Surfaces changed: build_aa_metrics (primary evaluation + metric + raw CritPt kept),
value_v3 (FRACTION_LEAVES mapping, SAMPLING_TASKS n=54 approximation, BASKET_SCOPE_EXCLUDED
residual), basket (residual slug/tasks/weight), quality (label/source/weight/domain),
emit_docs (transform + sampling label), publication/viewmodel URLs, cost_diagnostics
(LEAF_FAMILIES, MATCHED_FAMILIES; excluded from SOLVED_FRACTION_LEAVES).
`critptAgenticHard` stays in `aa_metrics` output as raw `critptV2Hard`, unscored, and is
never read by any leaf reader.

Red tests (all failed before, pass after):
- CritPt-only page leaves the leaf missing:
  `test_value_v3.py::test_leaf_evidence_reads_v511_fields_and_never_critpt_or_bare_frontiercode`
  (page with `critptAgenticHard: 0.2`, `frontierphysics: None` -> no `frontierPhysics` observation).
- GPT-6 Luna low scores exactly 0: same test, page `frontierphysics: 0` ->
  `observations["frontierPhysics"].z == 0.0` (and the leaf is present, not missing).
- `test_cost_diagnostics.py::test_frontierphysics_is_a_matched_family_but_not_a_solved_fraction_leaf`
  (passCostUsd 54.0 at cost/task 1.0; costPerSolvedTaskUsd None).
- `test_quality.py::test_frontierphysics_succeeds_critpt_at_the_same_weight` (10/3 in all three tracks).

Fixture-page updates (tests/fixtures behaviour, in the test `page()` helpers):
`tests/test_value_v3.py` `page()` now carries the new field spellings plus
`frontierphysics: 0.21` (CritPt v2 hard was 0.2; the +1/30 displayed-quality shift on
complete rows moves two baked-in bar levels in `test_freeze_anchors_and_bar_reference`
(48.55 -> 48.5833) and `test_scenario_labels_never_go_to_or_past_an_unsafe_blocker`
(level 48.55 -> 48.5833, inside a's new bounds 48.5758-48.5908; d falls short at 48.2833).
Both levels were re-derived from the fixture arithmetic (+0.01 x 10/3 / 100... per complete
row: frontierPhysics z 21 vs critpt z 20 at 10/3% weight = +1/30 quality), not fitted blindly.

## Test runs (targeted only)

Red run (before implementation, 10 tests): basket v511 test, quality frontierphysics +
composite, value_v3 leaf-evidence test, cost_diagnostics matched-family test,
build_aa_metrics frontiercode-fallback + automationbench-new-only tests, publication URL
test, viewmodel leaf-info test, emit_docs transform test — all FAILED for the intended
behavioural reasons (old counts/keys/fields/absent entries), recorded in the lane report.

Green runs (`.venv/bin/python -m pytest ... -q` from the worktree root):

| Command | Result |
|---|---|
| `tests/test_basket.py tests/test_quality.py tests/test_value_v3.py tests/test_cost_diagnostics.py tests/test_build_aa_metrics.py tests/test_capture_aa.py tests/test_publication.py tests/test_site_viewmodel_units.py tests/test_emit_docs_units.py` | all passed |
| `tests/test_scenarios.py` | all passed |
| `tests/test_aa_reconciliation.py tests/test_aa_reconciliation_paths.py` | all passed |

Known failures outside this lane's scope (expected until regeneration / other lanes):
`tests/test_site_viewmodel_golden.py`, `tests/test_site_viewmodel_pages.py` (worked-example
and entries tests read the committed v3.13.0 scores bundle, whose rows still carry `critpt`
and the old displayed qualities; they pass once scores are regenerated under the new leaf),
and `tests/test_emit_docs_main.py` / golden / isolation / inclusion tests (fixtures error on
`frontierPhysics` KeyError against the committed bundle). These are data-regeneration
follow-ons owned by later WBS items, not code defects in the owned modules; the pure-helper
tests for the same modules (units) pass.

Note: `tests/test_emit_docs_main.py` and `tests/test_site_viewmodel_golden.py` also carry
literal `v5.0.2`/`v5.0` assertions read from the committed scores bundle
(`frontierSelection.indexVersion` = 5.0.2, observedAt 2026-12-17). Those literals describe
the committed bundle and were deliberately left unchanged; they flip with regeneration.

## Deviations / open questions

- The plan's example evaluation URL 404s; used the sitemap URL
  (`/evaluations/automationbench-aa`). Reported in the note.
- `draft_figures.py:526` still lists "Intelligence Index v5.0.2" — intentional historical
  name in a lint list, and not an owned file. Orchestrator may want a v5.1.1 name added by
  its owner lane.
- `build_aa_metrics.py` keeps `critptV2Hard` in the metrics output (raw). Its coverage
  entry therefore leaves the primary group; `published_total`-style consumers in
  `build_scores.py` still read it (pending edits file).
- The `supplemental["automationbenchPartialScore"]` key follows the new page field name;
  consumers of supplemental data should note the rename.
