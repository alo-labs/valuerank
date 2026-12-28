# WBS 2.4 — canonical cost-chart capture records Select all, cookies and the legend verbatim

Date: 2026-12-27. Files touched: `scripts/capture-aa-cost-charts.js`,
`tests/js/capture-aa-cost-charts.test.mjs` (this note is the third owned file).
No live capture was run; the site was never contacted. No `data/` file was
written.

## What changed and why

The research substitute `research/2026-12-27-refresh/aa/capture_cost_charts_all.js`
captured all models (its `selectAll` step, lines 17–36) and recorded each chart's
notes verbatim, but the canonical `scripts/capture-aa-cost-charts.js` still read
the chart's default subset (27 of 83 / 27 of 46) and hard-coded the `*` legend as
`DECLINED_NOTE`. WBS 2.4 ports the substitute's behaviour into the canonical
script so the substitute can be retired:

- `selectAllModels(page)` — ported from the substitute's `selectAll`, run after
  the Total Cost to Run tab click and before the chart read, retried like the
  rest of the attempt: decline the optional cookies
  (`getByRole('button', { name: /Decline optional/i })`, clicked only when one
  exists, its click failure swallowed), find the cost chart's model selector,
  read its label before, click **Select all** (option role, falling back to
  text), Escape, wait, read the label after, and return `{ before, after }`.
- `modelSelectorIndex()` (in-page) — the substitute's inline `page.evaluate`
  logic, named so it can be unit-tested: the index, among the
  `button[role=combobox]` boxes whose text matches `/of \d+ models/`, of the
  first following the smallest element whose text ends with `: Total Cost to
  Run`; `-1` when there is no such title or none follows. Playwright serializes
  the named function via `fn.toString()` and evaluates it in the page, where
  Node module scope does not exist, so the function is self-contained: the
  smallest-title search is inlined in its body with the literal
  `': Total Cost to Run'` and an inline length comparison, and its only free
  names are the page globals `document` and `Node`. (The first port had split
  this into `smallestChartTitle()`/`isShorter()` helpers referencing
  `TITLE_SUFFIX`; in a real page that throws `ReferenceError`, as the vm
  serialization test in the owned test file now proves for every function
  passed to `page.evaluate` — `modelSelectorIndex`, `clickTotalCostTab` and
  `readTotalCostChart` alike.)
- `captureEvaluation` now records `selection` (`{ before, after }`) between
  `chartTitle` and `notes` — the key order of the 2026-12-26 research capture
  and of the published `data/aa/cost_charts_capture.json`. Rows keep
  `notes: []` (a bar carries no note of its own; the `*` is parsed apart into
  `declinedTasks`), exactly as the substitute recorded them.
- `declinedTasksMeaning(evaluations)` replaces `DECLINED_NOTE`:
  `buildCaptureDocument` now derives `declinedTasksMarker.meaning` from the
  captured charts — the note printed on every captured chart, verbatim, else
  `null`; per-chart notes stay verbatim in each evaluation's `notes` either
  way. The Orchestrator ratifies this rule (decision D-costjs-notes). The
  function guards a missing `notes` key (`notes ?? []`) and returns `null`
  rather than `''` for an empty candidate (a real page can never print an
  empty note: `printedNotes` requires 15+ capital-led characters).
  `DECLINED_NOTE` is deleted; the literal now appears only in the test
  fixtures, as captured page text.

Deviation from the substitute, recorded: there is no cookie-swallow
deviation. In both the substitute (its line 19) and the port,
`await cookies.first().click().catch(() => {})` binds `.catch` to the click
only — a failing `count()` fails the attempt and retries in both. (An earlier
draft of this note incorrectly claimed the substitute swallowed `count()`
too; the port is faithful and the earlier paragraph was spurious.) The port
keeps the substitute's waits verbatim (1500 / 3000 / 4000 ms, now named
constants) and its locators verbatim.

One more deviation, forced by the coverage gate and worth the Verifier's eye:
`main`'s lazy `require('playwright').chromium` moved into a named
`loadChromium()` helper. The inline arrow inside `??` was reported as an
uncovered branch by the test runner's coverage even when the child-process CLI
test exercised it (the pre-existing `??` reported the same way). Behaviour is
unchanged: real Playwright is still resolved lazily, only when `main` runs
without an injected `chromium`.

## TDD evidence

Baseline (before any edit):
`NODE_PATH=/Users/shafqat/projects/valuerank/node_modules node --test tests/js/capture-aa-cost-charts.test.mjs`
→ 20 pass, 0 fail.

Red (new tests written first, implementation untouched):
same command → 26 tests, 18 pass, **8 fail**, each for the intended reason:
`charts.modelSelectorIndex is not a function`,
`charts.selectAllModels is not a function`,
`charts.declinedTasksMeaning is not a function`, the missing `selection` key
(`['slug','url','finalUrl','chartTitle','notes','rows']` vs expected with
`selection`), and `selection` undefined in `run`'s output. No import, syntax or
environment failure.

Green (targeted file):
same command → 29 tests, 29 pass, 0 fail.

Green (coverage gate, the acceptance command):
`cd /Users/shafqat/projects/valuerank-refresh && NODE_PATH=/Users/shafqat/projects/valuerank/node_modules npm run test:js`
→ 370 pass, 0 fail, and:

```
ℹ all files                      | 100.00 |   100.00 |  100.00 |
ℹ  capture-aa-cost-charts.js     | 100.00 |   100.00 |  100.00 |
```

No test was skipped, weakened or made conditional; thresholds in `package.json`
are untouched, as is every other script under `scripts/**` and
`valuerank/site/assets/js/**` (both still 100% in the same run).

Labelled retrospective coverage (added during the green phase, after the
implementation, covering helper structure only — no new behaviour), each now
marked `// retrospective coverage (added green-phase)` at its test site: the
lazy-`loadChromium` test in `main`, and the fake-browser-DOM empty-results
test for the in-page functions. (The third former retrospective, the direct
`isShorter` test, was removed with the helper in the C1 fix; the
smallest-title search it described is covered red-first by the in-page tests
and the vm serialization test.) Every behavioural assertion above (Select all
order and waits, cookie tolerance, `selection` recording, legend derivation)
was red-first.

Verifier-fix round (C1/H1/M1/L1/L2): the serialization tests and the
`declinedTasksMeaning` guards were written red-first against the pre-fix code
(2 failures: `ReferenceError: smallestChartTitle is not defined` under vm
serialization, and `'' !== null` for the empty-note case; a direct probe also
showed the missing-`notes` case throwing `Cannot read properties of undefined
(reading 'find')`), then fixed green. The other two evaluated functions were
audited the same way and needed only their serialization tests. After the Verifier fixes, the targeted file runs 31/31 and npm run test:js runs 372 passing with 100% coverage.

## What the green does not prove

- It does not prove the ported Select-all works against the live AA page. The
  substitute ran against the live site on 2026-12-26 and produced
  `before: '27 of 83 models', after: '83 of 83 models'` /
  `'27 of 46 models' → '46 of 46 models'`; the port's locators, waits and
  in-page logic are copied from it, but the DOM semantics (the combobox's
  accessible name, the `Select all` option, document order) can only be
  confirmed by a real run, which this item forbids. The first real
  `npm run capture:basket` in a later WBS item is that check; `selection.after`
  differing from the full count, bars missing, or the `*` legend coming back
  `null` would each be visible in the output before anything is applied.
- The chart-bar counts in the 2026-12-26 capture (frontiercode 80 rows,
  itbench-aa 43 rows) are below the selected model counts (83, 46): three
  models per chart render no bar total. That is the substitute's data too, not
  introduced here; see open questions.

## Open questions for the Orchestrator

1. **Legend semantics.** `declinedTasksMeaning` returns the first note printed
   on *every* chart, else `null`. If the two charts ever print different note
   sets, the published `declinedTasksMarker.meaning` becomes `null` and
   `research/2026-12-27-refresh/aa/build_inputs.py:229` (which adds
   `declinedTasksMarker.meaning` as the `cost-chart-legend` surface) records no
   legend surface — the per-chart `notes` still carry each text, so nothing is
   lost, but the legend surface disappears. Alternative recorded for the
   owner's return: per-chart legend text instead of one document-level meaning.
   No change made here beyond the port; the 2026-12-26 capture prints the same
   note on both charts, so today's value is the verbatim text either way.
2. **Bars fewer than selected models.** FrontierCode selected 83 models but
   captured 80 bars; ITBench-AA selected 46 but captured 43. Which models have
   no bar (zero-cost rows do appear, e.g. `Command A+ $0`) is not determinable
   from the capture alone. Worth a look when the real capture runs — it may be
   AA rendering fewer bars than the selector counts, or the tick-label parser
   missing rows, and only the live page can say.
3. **Runbook §1 (not owned here).** `docs/refresh-and-release.md:30` still says
   this script's legend "is today hard-coded as `DECLINED_NOTE`" and that the
   capture scripts "do not record notes yet". The PLAN already tasks dropping
   those sentences once 2.4 lands (WBS 8 housekeeping); this item's files do
   not include the runbook, so it is flagged, not edited.
