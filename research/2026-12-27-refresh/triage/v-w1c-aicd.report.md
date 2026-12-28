# Verifier report — WBS 1.5 (AI Coding Daily header binding, E376)

## Verdict: **PASS**

All acceptance criteria in PLAN.md WBS 1.5 / E376 and the brief are met, verified independently below. Four Low-severity, non-blocking objections follow (none affects the current captures).

## Evidence per check

**1. Tests green (new parser).**  
`.venv/bin/python -m pytest research/2026-12-27-refresh/third-party/tools/test_parse_aicd.py -q` → `7 passed`, exit 0 (verbose run confirms all 7 named tests collected).

**2. Tests fail against the HEAD (old) parser.**  
Copied `git show HEAD:…/parse_aicd.py` to `/private/tmp/w15v/` and ran a path-adjusted copy of the test file against it (no repo files touched, no stash): `7 failed`, exit 1 — failures are behavioural (`AssertionError` on mis-bound fields; `KeyError: 'excludedProjects'` at test lines 117/130/163), not import/syntax errors. This independently confirms the Executor's red claim.

**3. Parser re-run twice into `/private/tmp`, byte-identity.**  
Two runs each of both 2026-12-26 captures: run1 = run2 (80 rows `6ee2e80c…febf45b8`; 87 rows `63f86126…a6c05`), both `cmp`-identical to the committed worktree outputs, and identical with `--layout 2026-12-27` added (`flag_identical`). SHA-256 values match the Executor report exactly. `parse(..., reordered_cols=True) == parse(..., False)` also holds on the 2026-12-17 capture (75 rows, excluded header `Bug Finding Test (max 20)`), confirming both layout branches/orderings bind by header.

**4. Independent 73 / 73 / 73 recompute (from raw HTML, own parser, own header derivation).**  
Parsed both `leaderboard-allrows.html` captures with an independent minimal HTMLParser, derived project order from the `<thead>` text in each file (old: Laravel, React-TS, **Bug Finding**, Python, Improve-Speed, Edge-case; new: Laravel, React-TS, Python, Improve-Speed, **Bug Fixing**, Edge-case), joined on (model, harness): **shared = 73** (75 old / 87 new, 0 duplicate keys; 2 old-only, 14 new-only — as the notes state); **five O236 columns agree in 73/73** (0 mismatches per field); **sixth column differs in 73/73**, including all 44 tested-date-unchanged shared rows; new capture has exactly 4 blank sixth-column cells. Matches E376 verbatim.

**5. Bound fields equal the rawCells cells under the matching headers.**  
Cross-checked every row of both committed parsed files against header-derived rawCells indices (new: laravel 7, react 8, python 9, speed 10, bug 11, edge 12): **0 mismatches** in bound fields, legacy `bug`, and `excludedProjects` records.

**6. Parsed-JSON diff vs HEAD is additive only.**  
Value comparison HEAD vs worktree: `leaderboard-parsed.json` 1600 values unchanged / **0 changed / 0 removed** / 80 added key instances; `leaderboard-allrows-parsed.json` 1740 / **0 / 0** / 87. `rawCells` identical in both. The only addition is per-row `excludedProjects: [{"header": "Bug Fixing Test (max 20)", "value": …}]` (83 non-blank + 4 blank in all-rows).

**7. Project-identity search (both captures, all files).**  
Searched `leaderboard.html`, `leaderboard-allrows.html`, **and** `livewire-update-response.json` in both captures for Bug Finding/Fixing/Hunting, hrefs, `<th>` titles, changelog, `sortByProject`: no description/link/tooltip states the two headers are the same project. Confirmed: sort ids unchanged (Laravel 9, React-TS 10, Python 12, Improve-Speed 13; `sortByEdgeCases` both) except bug **11 → 15**; changelog lines (`November 23rd: Re-scoring of Code Review (Bug Hunting) project`, `October 3rd: Added new project…`) present only in the default renders of both captures; Edge-case description tooltip identical. Nothing was missed; "none found" stands, and no policy was decided (per E376).

**Scope:** only owned files changed by this item (parser, test, two parsed JSONs, notes); no `.html`/headers modified.

## Objections

**Low #1 — Single-row `<thead>` path mis-records Penalty as an excluded project.**  
Evidence: synthetic single-row thead parse → `excludedProjects: [{'header': 'Bug Fixing Test (max 20)', 'value': '7'}, {'header': 'Penalty', 'value': '0'}]` (the `_project_columns` single-row branch slices `row[7:]` without dropping the trailing Penalty header; the real two-row captures are unaffected).  
Fix: in `_project_columns`, drop a trailing header starting with `Penalty` in the single-row branch, and add a single-row test asserting `excludedProjects` contains only the bug column.

**Low #2 — Duplicate-header raise is implemented but untested.**  
Evidence: manual duplicate-Laravel synthetic raises `ValueError`, but no test in `test_parse_aicd.py` covers it (only missing-header).  
Fix: add a duplicate-header test mirroring `test_missing_o236_header_fails`.

**Low #3 — Notes wording: "sole `<th>` tooltip is Edge-case's" is imprecise.**  
Evidence: thead dump shows every project `<th>` carries a `title="Sort by … points"` (plus Penalty's); Edge-case uniquely has an additional descriptive tooltip (`CSV Import (PHP), …`). Substance is unaffected (sort titles are quoted in the notes).  
Fix: reword to "the only descriptive `<th>` tooltip".

**Low #4 — E376 decision-list entry not yet written (Orchestrator/WBS 6, not Executor-owned).**  
Evidence: `notes/decisions.md` contains only D-W1; `notes/wbs1.5-notes.md` correctly records that the question "remains for the decision list".  
Fix: in WBS 6, add the E376 entry (choice: sixth column stays excluded under O236/O215-unconfirmed; reason: no archived identity evidence and 73/73 differ; alternative: owner revisits on return).

No Critical, High, or Medium objections.

<!-- tool calls: {"ctx_read": 7, "bash": 13} -->
