# Follow-up: stale VulcanBench leaf note (E364) — Luna (xhigh) → current sub-23 row

Branch `claude/project-thread-tepg88`, worktree only, nothing committed. Owned files:
`valuerank/site/viewmodel.py`, `tests/test_site_viewmodel_units.py`, regenerated outputs, this note.

## Root cause

`LEAF_NOTES["vulcanBench"]` hardcoded the partial-task clause for `gpt-6-luna-xhigh`
(“judged on 21 of 23 … (71.94)”). In this refresh that configuration left the cohort and
`data/swe_tracks.json` no longer carries its vulcanBench record, so the published note was
false and the old test died with `StopIteration`. Verified from the data (25 vulcanBench
records): the sub-23 records in the published roster (`data/scores.json` models) are

- `muse-ember-1-1` — tasks 22, `combinedTimeoutsZero` 84.5848 (the only sub-23 record with
  a timeouts-as-zero figure), and
- `gemini-4-neon` — tasks 22, no `combinedTimeoutsZero` published (board footnote: judge
  probe failure, not a timeout), so it carries no such figure to state.

The old clause's reason (“because two runs hit the 3-hour bound”) is Luna-specific and
does not transfer: Muse Ember's missing task was a Grok intent-probe failure
(`third-party/vulcan/leaderboard.html` footnote). The derived clause therefore states
only what the record carries: name, tasks, figure.

## Red

Rewrote `test_the_vulcanbench_note_states_the_recorded_timeouts_as_zero_figure` to state the
E364 rule against the data: for every vulcanBench record with tasks < 23, modelId in the
published roster and a recorded `combinedTimeoutsZero`, the published note (read through
`_load`/`_benchmarks`, the path that publishes it) names the configuration's display name,
`judged on <tasks> of 23` and the figure to 2 decimals; `GPT-6 Luna (xhigh)` is absent and
no non-partial roster name appears; with no partials the clause is absent.

Command:
`PATH=…/.venv/bin:$PATH PYTHONPATH=. .venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider tests/test_site_viewmodel_units.py::test_the_vulcanbench_note_states_the_recorded_timeouts_as_zero_figure`

Observed before the fix: `1 failed` — `AssertionError: assert 'Muse Ember 1.1 (max)' in "…GPT-6 Luna (xhigh) is judged on 21 of 23…(71.94)…"`. Behavioural failure (note still names Luna), not import/syntax.

## Green

`valuerank/site/viewmodel.py`: `_load` now also reads `swe_tracks.json`; new
`_vulcan_partial_sentence(inputs)` derives the clause from records with tasks < 23 in the
roster that record `combinedTimeoutsZero` (`; `-joined when several, empty when none);
`_benchmarks` splices it into the vulcanBench note. The static note text is otherwise
byte-identical (the Luna clause is removed from the literal, leaving
“…over the tasks a row was judged on.” + clause + “Its published standard error …”).

Published note now reads: “…over the tasks a row was judged on: Muse Ember 1.1 (max) is
judged on 22 of 23, and the board's figure counting the unjudged tasks as 0 (84.58) is
recorded beside it (E364). Its published standard error is the sampling noise.”

Targeted: same command → `1 passed`. View-model files:
`tests/test_site_viewmodel_units.py tests/test_site_viewmodel_golden.py tests/test_site_viewmodel_pages.py tests/test_site_viewmodel_edges.py tests/test_terminal_bench_plan_pricing.py` → 102 passed.

## Rebuild

Read `release/README.md` + `regen.sh`: `regen.sh` is the full pinned regeneration
starting from dual runs/`build_scores` — not run (it would rewrite scored outputs, and
the brief forbids refreezing). The admitted site/docs step it contains is
`build:docs` (`emit_docs && site.build && draft_figures manifest`) plus
`draft_figures render` + `check`; run pinned to the stamped instant
(`VALUERANK_NOW=2026-12-28T00:10:50Z` from `data/ranking_summary.json`, exported by the
shell command only, never set persistently; the imported regen.sh itself was not run):

- `VALUERANK_NOW=$(observedAt) npm run build:docs` → emit_docs v3.14.0, site build 53 pages / 161 files, figures manifest 229.
- `VALUERANK_NOW=$(observedAt) python3 -m valuerank.draft_figures render` → rendered `draft-r249.md`; `check` → `CHECK_OK`.
- `generate:og` not run: the OG cards do not render leaf notes (benchmarks card uses
  source counts only), so no card can carry this sentence.

Diff discipline: `git status --porcelain` over site/data/docs before the rebuild (201
paths, the refresh's own uncommitted changes) is byte-identical after it, and a second
rebuild is idempotent (269-file sha256 listing unchanged). `grep` shows the only files
carrying the note sentence are `site/data/benchmarks.json` and
`site/benchmarks/index.html`; both now contain “Muse Ember 1.1 (max) is judged on 22 of 23
… (84.58)” and zero occurrences of `71.94` remain anywhere under site/docs/README/
methodology/scores/raw-data. The `git diff` hunk for `benchmarks.json` is the single
`notes` line. (Other `84.58…` hits are Muse Ember's pre-existing leaf value 84.5848.)

## Full suites

- Python (no `-x`): `PATH=…/.venv/bin:$PATH PYTHONPATH=. .venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider tests/` → **2373 passed, 0 failed** (2 unrelated runpy RuntimeWarnings).
- JS: `NODE_PATH=/Users/shafqat/projects/valuerank/node_modules npm run test:js` → **372 tests, 372 pass, 0 fail**, 100% coverage.
