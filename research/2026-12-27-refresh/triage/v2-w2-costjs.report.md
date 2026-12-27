# Re-verification — WBS 2.4 (AA cost-chart capture port)

**Final verdict: PASS.** Full report written to `/Users/shafqat/projects/valuerank-lanes/run/v2-w2-costjs.report.md` (92 lines). No repository file edited; no live capture run (probe scratch in `/private/tmp/w24-verify` only).

## Per-objection resolution (check 1) — all resolved as prescribed

- **C1 Critical — resolved.** `modelSelectorIndex()` (`scripts/capture-aa-cost-charts.js:139-149`) inlines the smallest-title search with the literal `': Total Cost to Run'` and inline `element.textContent.length < title.textContent.length` comparison. `smallestChartTitle`/`isShorter` deleted (grep finds only the explanatory test comment at test:219); `TITLE_SUFFIX` remains Node-side only (:31, used at :188/:190 as the evaluate argument/error text — never inside evaluated code).
- **H1 High — resolved.** `evaluateSerialized` (test:119-122) rebuilds each function from `fn.toString()` via `node:vm` in a context exposing only page globals; serialization tests cover all three evaluated functions (test:157, 170, 230) with positive and `-1`/`false`/`null` fixtures.
- **M1 Medium — resolved.** Rule ratified as D-costjs-notes (`notes/decisions.md:24-27`). Code (:129-133) guards `(first?.notes ?? [])` / `(evaluation.notes ?? [])` and returns `found || null`; tests (451-461) assert verbatim common note, `'' → null`, and missing-`notes` → `null` without throwing — all confirmed by my probe.
- **L1 Low — resolved.** Deviation paragraph corrected (notes:55-61): `.catch` binds to the click only in both substitute (`capture_cost_charts_all.js:19`) and port (script:159); spurious deviation explicitly retracted. Waits 1500/3000/4000, locators, and `selection` key order match the substitute and the published capture JSON.
- **L2 Low — resolved.** Two surviving retrospectives labelled in-file (test:252, 581); third removed with justification (check 5).

## Remaining checks

2. **Self-containment: PASS.** Exactly three evaluate sites (:161, :183, :188); no `locator.evaluate`/`$eval`. Free names are only `document`/`MouseEvent`, `document`/`location`, `document`/`Node` (+ params). Probe proves sensitivity: an old-style helper-calling function throws `ReferenceError: smallestChartTitle is not defined` under the same rebuild mechanism, while all three current functions rebuild cleanly.
3. **Runs: PASS.** Targeted: **31/31 pass**. `test:js`: **372 pass, 0 fail**, `capture-aa-cost-charts.js | 100.00 | 100.00 | 100.00`, all files 100%; `package.json` thresholds untouched.
4. **Red claims: PASS (behavioural).** Pre-fix body probed directly: returns `""` for `[{notes:['']}]` (fails strict `null` assertion) and throws `TypeError: …reading 'find'` for missing `notes` — matching the fixer's `'' !== null` report; the `ReferenceError` matches the prior Verifier's independent reproduction. Not import/syntax/environment failures.
5. **Retrospective honesty / isShorter deletion: PASS.** Helper and test both gone; its behaviour (first title accepted, only strictly shorter replaces) is covered red-first by test:201 (longer-first replaced, later-longer not), test:223, and the vm test at :230.
6. **Notes vs code: PASS with one new Low nit (N1).** Cookie, free-names, D-costjs-notes, and `DECLINED_NOTE`-deleted claims all verified against code (literal now only at test:388). **N1 (Low, non-blocking):** notes:88-96 still state the pre-fixer totals (29/370) without restating the final 31/372 — exact fix: append one sentence to the verifier-fix paragraph restating final totals.

| ID | Severity | Status |
|----|----------|--------|
| C1 | Critical | Resolved |
| H1 | High | Resolved |
| M1 | Medium | Resolved (ratified + guarded) |
| L1, L2 | Low | Resolved |
| N1 (new) | Low | Open, non-blocking documentation fix |

Live DOM confirmation remains outstanding by design and is honestly recorded in the notes; it awaits the first real capture.

<!-- tool calls: {"ctx_read": 8, "bash": 12} -->
