# WBS 2.4 report — canonical cost-chart capture: Select-all, cookie decline, verbatim legend

## Files and symbols changed (owned files only)

**`scripts/capture-aa-cost-charts.js`** (+81/−9)
- Deleted `DECLINED_NOTE` (the hard-coded legend); added `SELECT_STEP_WAIT_MS`/`SELECT_RESULT_WAIT_MS`/`SELECT_SETTLE_WAIT_MS` (1500/3000/4000, the substitute's waits verbatim).
- New `declinedTasksMeaning(evaluations)` — the first printed note common to every chart, verbatim, else `null`. `buildCaptureDocument` now uses it for `declinedTasksMarker.meaning` (key order/schema unchanged; `marker: '*'` kept).
- New in-page `modelSelectorIndex()` + `smallestChartTitle()`/`isShorter()` — the substitute's inline evaluate logic, named for testability: index, among `button[role=combobox]` boxes matching `/of \d+ models/`, of the first following the smallest `: Total Cost to Run` title element; `-1` if none.
- New `selectAllModels(page)` — ported from `capture_cost_charts_all.js:17-36`: decline optional cookies (`/Decline optional/i`, only if present, click failure swallowed), locate the selector via the in-page index, read `before`, click **Select all** (option role → text fallback), Escape, read `after`; returns `{before, after}`.
- `captureEvaluation` calls it after the tab click, before the chart read (inside the retry), and records `selection` between `chartTitle` and `notes` — the key order of the 2026-12-26 research capture and the published `data/aa/cost_charts_capture.json`. Notes/rows recording unchanged (`printedNotes` verbatim per chart, rows `notes: []`).
- `loadChromium()` helper extracted from `main`'s lazy `require('playwright')` (behaviour unchanged; reason below).

**`tests/js/capture-aa-cost-charts.test.mjs`** (+251/−9): `scriptedPage` fake extended with `getByRole`/`getByText`/`locator`/`keyboard`/selector handle; `inPage` extended with combobox boxes + `Node` stub; new suites for `modelSelectorIndex`, `selectAllModels`, `declinedTasksMeaning`; `captureEvaluation`/`run` assertions extended (`selection` keys/values, exact Select-all call order, verbatim legend). Three tests labelled retrospective coverage in the notes (helper structure only).

**`research/2026-12-27-refresh/notes/wbs2.4-notes.md`** (new, 134 lines): full record.

No other file touched by me (other diffs in the worktree are concurrent lanes'); nothing committed; no live capture run; nothing installed (`NODE_PATH=/Users/shafqat/projects/valuerank/node_modules` used throughout).

## Red
Baseline first: `NODE_PATH=… node --test tests/js/capture-aa-cost-charts.test.mjs` → 20 pass.
Then, tests written first against the untouched script, same command:
→ **26 tests, 18 pass, 8 fail**, for the intended reasons only: `charts.modelSelectorIndex is not a function`, `charts.selectAllModels is not a function`, `charts.declinedTasksMeaning is not a function`, missing `selection` key (`['slug','url','finalUrl','chartTitle','notes','rows']`), `selection` undefined in `run` output. No import/syntax/environment failure.

## Green
Targeted: same command → **29 tests, 29 pass**.
Acceptance: `cd /Users/shafqat/projects/valuerank-refresh && NODE_PATH=/Users/shafqat/projects/valuerank/node_modules npm run test:js`
→ **370 pass, 0 fail**, coverage summary:
```
ℹ  capture-aa-cost-charts.js     | 100.00 |   100.00 |  100.00 |
ℹ all files                      | 100.00 |   100.00 |  100.00 |
```

## Deviations from the plan (with reasons)
1. **Cookie swallow narrowed**: the substitute swallowed `count()` too; the port swallows only the click (a failing `count()` fails the attempt and retries). Locators/waits otherwise verbatim.
2. **`loadChromium()` extraction**: Node's test-coverage reported the inline `chromium ?? require('playwright').chromium` branch uncovered even when the child-process CLI test exercised it (pre-existing `??` reported identically). Extracting a named helper plus a `require.cache`-injected test closes it without weakening any assertion. Same class of fix was needed inside `modelSelectorIndex` (a named top-level helper instead of an inline sort comparator) — the coverage runner does not credit arrow/comparator bodies in in-page functions executed in-process.
3. **Legend rule** (plan says only "record the legend verbatim"): `declinedTasksMarker.meaning` = first note printed on *every* chart, else `null` — reproduces the 2026-12-26 value ("The model or provider declined some tasks on safety grounds") on both charts. See open question 1.

## Open questions for the Orchestrator
1. **Legend semantics if charts diverge**: with different note sets per chart, `meaning` becomes `null` and `build_inputs.py:229` records no `cost-chart-legend` surface (per-chart `notes` still carry each text). Alternative: per-chart legend text. Owner's-return material.
2. **Bars < selected models in the 2026-12-26 capture**: 80 bars vs 83 selected (frontiercode), 43 vs 46 (itbench-aa). Pre-existing in the substitute's data; only a live run can say whether AA renders fewer bars or the tick parser misses rows. Also: the port's live DOM behaviour (accessible names, option role) is unverified by design — first real `capture:basket` is the check.
3. **Runbook §1** (`docs/refresh-and-release.md:30`) still calls this script's legend hard-coded and says the capture scripts "do not record notes yet" — not an owned file; PLAN already tasks dropping those sentences at WBS 8.

<!-- tool calls: {"ctx_read": 12, "ctx_grep": 1, "bash": 68, "edit": 36, "read": 1, "write": 1} -->
