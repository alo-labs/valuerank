# Verifier report — WBS 2.4 (AA cost-chart capture port)

## Verdict: **FAIL**

One Critical defect: the ported in-page function cannot run in a real browser at all, despite 100% coverage and 370/370 JS tests passing. All other checks pass with the reservations below. No live capture was run; no repository file was edited (scratch work under `/private/tmp` only).

Plan item 2.4 verbatim (`research/2026-12-27-refresh/PLAN.md:208-210`):

> `2.4 scripts/capture-aa-cost-charts.js: port the Select-all legend step and the cookie decline from aa/capture_cost_charts_all.js:17-32, and record the legend and notes verbatim (replacing hardcoded DECLINED_NOTE), red test first; test:js (package.json:26) holds 100% line, branch and function coverage on scripts/**, so the new branches are covered before 7.5. (medium)`

---

## Objections

### C1 — Critical: `page.evaluate(modelSelectorIndex)` throws `ReferenceError` in a real page; the Select-all step can never execute live

Playwright serializes a `page.evaluate` function via `fn.toString()` and evaluates it in the page, where Node-module scope does not exist. The substitute (`capture_cost_charts_all.js:21-26`) is a single self-contained anonymous function using the literal suffix. The port split it into helpers referencing three free variables:

- `modelSelectorIndex()` calls `smallestChartTitle()` (scripts/capture-aa-cost-charts.js:138-143)
- `smallestChartTitle()` references `TITLE_SUFFIX` and `isShorter` (:145-157)

Evidence — isolated-context simulation (only `document`+`Node` present, as in a browser), script at `/private/tmp/w24-serialize-check.cjs`:

```
modelSelectorIndex -> THROWS: ReferenceError: smallestChartTitle is not defined
smallestChartTitle -> THROWS: ReferenceError: TITLE_SUFFIX is not defined
substitute-style inline -> result: 0
```

Consequence: every live attempt throws inside `selectAllModels`, is retried 4× by `captureEvaluation`, fails, and nothing is written. The 2.4 objective (canonical script captures all models) is unmet in reality. The notes' claim "they are, by construction (the only free names are `document` and `Node`)" (wbs2.4-notes.md:28-30) is false — the Node tests pass only because the test harness supplies those names (see H1).

**Exact fix:** make the evaluated function self-contained, copied from the substitute: inline the smallest-title search inside `modelSelectorIndex` with the literal `': Total Cost to Run'` and an inline length comparator; no calls to `smallestChartTitle`/`isShorter`, no `TITLE_SUFFIX`. Delete the helpers (or leave them solely as Node-side units, uncalled by the evaluated path — deletion is cleaner). Add a serialization test (vm context, `document`/`Node` only, asserting the index for a title+box fixture, and the `-1` cases) in the owned test file, correct the false notes claim, re-run targeted + `test:js` to 100%.

### H1 — High: the fake `page.evaluate` masks exactly this class of bug; the "fake-browser DOM" test gives false assurance

`tests/js/helpers/fake-playwright.cjs:35-41` executes `pageFunction(arg)` in-process under `withGlobals`, so free variables resolve against Node scope. The new test "the in-page functions return their empty results under the fake-browser DOM" routes through it and therefore cannot detect C1. This is the mechanism by which a non-functional port reached 100% coverage.

**Exact fix:** the vm-serialization test in C1's fix, kept in the owned test file (the helper itself is not executor-owned; fixing the helper to serialize would be a separate assignment). At minimum, any function passed to `page.evaluate` in this script must have a serialization test.

### M1 — Medium: `declinedTasksMeaning` semantics are invented (plan says only "record the legend verbatim"), with a silent-loss edge

`declinedTasksMeaning` (scripts:129-132) returns the first note common to every chart, else `null`. Verified by probe: both-charts-same → the verbatim string (correct for the 2026-12-26 data); divergent note sets → `null`; `[{notes:['']}]` → `''` (codified by test). Consequences, verified against consumers:

- Canonical Python (`valuerank/value_v3.py`) never reads `declinedTasksMarker.meaning` (only `capturedAt` :1202, `evaluations[].rows` :1116, `notes` lists :1464), so `null` is safe there.
- Research `build_inputs.py:229` does `add(mean­ing, "cost-chart-legend")` with an `if text:` guard, so `null`/`''` silently drop the legend surface; per-chart `notes` still carry each text (executor's open question 1, accurately flagged).
- `declinedTasksMeaning([{slug:'x'}])` throws `Cannot read properties of undefined (reading 'find')` — HEAD's `buildCaptureDocument` tolerated evaluations without `notes` (its old test fixture had none; the fixture was changed to add `notes:[NOTE]`). Only in-repo caller (`run` via `captureEvaluation`) always supplies `notes`, so impact is latent.

**Exact fix:** record the divergent-charts rule as a ratified decision (plan amendment or Orchestrator-recorded acceptance of the executor's open question 1); guard the missing-key case (`evaluation.notes ?? []`) with a red-first test; replace the `''` expectation with `null` (`found || null`) since `printedNotes` (15+ chars, capital-led) can never produce `''` from a real page.

### L1 — Low: notes/report misdescribe the substitute's cookie swallow (code is actually faithful)

Notes claim the substitute "swallowed the whole cookie-decline (`count()` included)" and the port narrowed it. Substitute line 19 is `if (await cookies.count()) await cookies.first().click().catch(() => {});` — `.catch` binds to the click only, identical to the port (scripts:166-169). There is no behavioural deviation; the recorded deviation is spurious. **Fix:** correct wbs2.4-notes.md deviation paragraph (documentation only).

### L2 — Low: retrospective labels exist only in the notes, not in the test file

The three retrospective tests (`isShorter` direct, lazy-`loadChromium`, fake-DOM empty-results) are labelled retrospective only in `wbs2.4-notes.md:88-94`, with no marker at the test sites. Timing label is honest (see check 3), but a future reader of the test file cannot tell. **Fix:** add a `// retrospective coverage (added green-phase): …` comment above each of the three tests.

---

## Checks performed (all other acceptance points pass)

**(1) Behaviour vs plan — implemented, modulo C1.** Cookie decline (`getByRole('button', /Decline optional/i)`, click-only-if-present, click failure swallowed), selector via first `button[role=combobox]` matching `/of \d+ models/` after the smallest `: Total Cost to Run` title, `before` read, Select-all click (`option` role → text fallback), Escape, `after` read, waits 1500/3000/4000 verbatim — all match `capture_cost_charts_all.js:17-36`, placed after the tab click and before the chart read inside the retry loop. `selection {before, after}` recorded between `chartTitle` and `notes`, matching the substitute and the published capture's key order. Nothing else added beyond the disclosed `loadChromium()` extraction (behaviour-identical; lazy-require semantics verified — the new lazy test passes against HEAD too) and the C1 helper split.

**(2) Targeted tests — pass.** `NODE_PATH=/Users/shafqat/projects/valuerank/node_modules node --test tests/js/capture-aa-cost-charts.test.mjs` → `tests 29, pass 29, fail 0`. Full gate `npm run test:js` → `370 pass, 0 fail`, `capture-aa-cost-charts.js | 100.00 | 100.00 | 100.00`, `all files 100.00`. Coverage thresholds in `package.json` untouched (not in `git status`).

**(3) Red — reproduced, honest.** HEAD script + final test file copied to `/private/tmp/w24-red` → `29 tests, 19 pass, 10 fail`, every failure behavioural (`… is not a function` ×8, missing `selection` key, `selection` undefined). The executor's reported 8 = the original red set (26 tests then); the extra 2 failures are the retrospective `isShorter`/fake-DOM tests added in the green phase, and the third retrospective (lazy `loadChromium`) passes on HEAD because HEAD's inline `?? require('playwright')` was equivalent — arithmetic consistent (26+3=29; 8+2=10), and the retrospective *timing* label is honest. No pre-existing assertion was weakened (test diff inspected; the only fixture change is adding `notes:[NOTE]`, required by M1's new dependency).

**(4) `DECLINED_NOTE` replacement & JSON shape — correct.** Plan line quoted above. `DECLINED_NOTE` deleted (zero occurrences in script/test; only historical plan copies remain). `meaning` now derives verbatim from captured `printedNotes`; on 2026-12-26 data it reproduces the exact former literal `'The model or provider declined some tasks on safety grounds'`. Top-level keys unchanged; `marker:'*'` kept; rows unchanged. New `selection` key: Python ignores it safely (verified by simulation against `value_v3.py:1116` chart-row indexing and `:1464` `NOTE_SURFACES` — no strict schema rejects unknown keys); it also already exists in the published `data/aa/cost_charts_capture.json`, which this lane did not modify.

**(5) Writes nothing on failure; guards kept.** `run()` is unchanged from HEAD (write occurs only after all evaluations capture; `finally` closes the browser). Guards retained: missing tab, missing chart, empty rows, retry budget/last-error, plus the new `index < 0` guard inside the retry. (With C1, live failure is now guaranteed — safe, but useless; fixing C1 restores the intended guard behaviour.)

**Attribution:** owned-file diffs only (`scripts/capture-aa-cost-charts.js` +81/−9 per report, verified hunk-by-hunk; test file; new notes file). Other worktree modifications are concurrent lanes and were not touched or relied upon.

**Required for PASS:** fix C1 (+ its serialization test), fix or explicitly ratify M1, correct L1/L2.

<!-- tool calls: {"ctx_ls": 1, "ctx_read": 8, "ctx_grep": 1, "bash": 21} -->
