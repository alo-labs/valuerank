# WBS 2.4 Verifier-fix report

All five objections fixed, red-first where behavioural. No live capture run; nothing installed; only owned files touched.

## Files and symbols changed

**`scripts/capture-aa-cost-charts.js`**
- C1/H1: `modelSelectorIndex()` now contains the smallest-title search inlined in its own body — literal `': Total Cost to Run'`, inline `!title || element.textContent.length < title.textContent.length` comparison. Deleted `smallestChartTitle()` and `isShorter()` and their exports (no other caller existed: checked `grep` across JS/Python/MJS — only this script, its test, and the substitute scripts' unrelated inline copy). `TITLE_SUFFIX` is kept **Node-side only**: still used at the `readTotalCostChart` call site (passed as the evaluate argument, which is how the self-contained `readTotalCostChart(titleSuffix)` receives it) and in the error message; no evaluated function references it.
- Audit of every evaluated call in the script (only three exist): `page.evaluate(modelSelectorIndex)`, `page.evaluate(clickTotalCostTab, TAB_TEXT)`, `page.evaluate(readTotalCostChart, TITLE_SUFFIX)`. The last two were already self-contained (all inputs via parameters; free names `document`, `MouseEvent`, `location` only) — now proven by serialization tests; no code change needed there. No `locator.evaluate` uses exist.
- M1: `declinedTasksMeaning()` now `(first?.notes ?? [])` / `(evaluation.notes ?? [])` guarded and returns `found || null`.

**`tests/js/capture-aa-cost-charts.test.mjs`**
- New `evaluateSerialized()` helper: rebuilds each exported evaluated function from `fn.toString()` via `node:vm` in a fresh context exposing only the page globals, mimicking Playwright serialization.
- Three serialization tests (one per evaluated function): assert the expected index/true/chart result on a title+box fixture and the `-1`/`false`/`null` no-match cases.
- Existing in-page `modelSelectorIndex` fixture extended with a still-longer title after the minimum (covers the "do not replace" branch the inlined comparison adds).
- M1: `''` expectation changed to `null`; added missing-`notes` cases (`[{slug:'x'}]`, mixed) asserting `null`, no throw.
- L2: `// retrospective coverage (added green-phase): …` comments added above the two surviving retrospective tests (lazy-`loadChromium`, fake-DOM empty-results). The third retrospective (direct `isShorter`) was **removed together with its helper** — it tested a now-deleted dead function; its behaviour (first title accepted, only strictly shorter replaces) is covered red-first by the in-page and serialization tests. A comment at that site records this.

**`research/2026-12-27-refresh/notes/wbs2.4-notes.md`**
- L1: deviation paragraph corrected — `.catch` binds to the click only in both substitute and port; there is no cookie-swallow deviation (earlier paragraph recorded as spurious).
- False "only free names are document and Node" claim corrected; the helper-split bug, its deletion, and the vm tests documented. M1 rule recorded as Orchestrator-ratified (D-costjs-notes), with the `?? []` guard and `found || null`. Retrospective-label section updated to match the test file.

## Red (before any script change)

Command: `NODE_PATH=/Users/shafqat/projects/valuerank/node_modules node --test tests/js/capture-aa-cost-charts.test.mjs`

→ **32 tests, 30 pass, 2 fail**, both for the intended reasons:
- `modelSelectorIndex is self-contained…`: `ReferenceError: smallestChartTitle is not defined` (exactly the live failure; the other two serialization tests passed, confirming those functions were already self-contained).
- `declinedTasksMeaning…`: `AssertionError: '' !== null` (the `''` assertion failed first; the missing-`notes` assertions after it were not reached). Separately probed directly: `declinedTasksMeaning([{slug:'x'}])` → `TypeError: Cannot read properties of undefined (reading 'find')`.

## Green

- Targeted (same command): **31 tests, 31 pass** (32 − 1 removed `isShorter` test).
- Acceptance: `NODE_PATH=/Users/shafqat/projects/valuerank/node_modules npm run test:js` → **372 pass, 0 fail**, summary:
  ```
  ℹ  capture-aa-cost-charts.js     | 100.00 |   100.00 |  100.00 |
  ℹ all files                      | 100.00 |   100.00 |  100.00 |
  ```
  (370 previous + 3 serialization − 1 removed helper test = 372.)

## Deviations from the plan/instructions, with reasons

1. `TITLE_SUFFIX` retained Node-side (instruction allowed keeping Node-side uses not reached from evaluated code; it is used at the `readTotalCostChart` call and error message).
2. The retrospective `isShorter` test was deleted rather than merely labelled — the helper no longer exists, so the test cannot pass and keeping it would require keeping dead code. This is the one "label" that became a removal.
3. The fake `page.evaluate` helper (`tests/js/helpers/fake-playwright.cjs`) was not modified (not owned); the vm serialization tests in the owned test file provide the missing guarantee, per the Verifier's exact fix.

## Open questions for the Orchestrator

None new. The M1 legend rule is applied as ratified (D-costjs-notes); the previous report's open questions 1–3 are unchanged and remain as recorded in `wbs2.4-notes.md` (divergent-chart legend semantics now ratified, with per-chart `notes` still verbatim; bars-vs-selected counts and runbook wording await the live run / WBS 8).

<!-- tool calls: {"ctx_read": 8, "bash": 12, "ctx_grep": 1, "edit": 5, "read": 1} -->
