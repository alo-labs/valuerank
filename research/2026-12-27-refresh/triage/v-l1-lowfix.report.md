# Verifier Report — Low-fix Executor (l1-lowfix)

## Verdict: **FAIL** — 8 of 9 accepted Lows applied exactly; 1 Low (v-w5 L2) only partially applied

Never trusted the self-report; every item below was read and independently re-run.

## Independently re-run checks

**Pytest (three owned test files):**
```
$ .venv/bin/python -m pytest \
  research/2026-12-27-refresh/third-party/tools/test_parse_aicd.py \
  research/2026-12-27-refresh/third-party/tools/test_rebuild_tbench_scrape.py \
  research/2026-12-27-refresh/plan/meta-meter/test_note.py -v
16 passed in 0.10s   EXIT:0
```
(Brief said “four test files”; the owned list enumerates three —Executor disclosed this, immaterial.)

**AICD byte-identity (re-parsed into `/private/tmp/aicdverify.lTBW3o/`):**
```
$ .venv/bin/python -I …/parse_aicd.py …/aicd/leaderboard.html $D/leaderboard-parsed.json
80 rows -> …
$ .venv/bin/python -I …/parse_aicd.py …/aicd/leaderboard-allrows.html $D/leaderboard-allrows-parsed.json
87 rows -> …
6ee2e80c518b967122cb8a8a7b37257f5ae2fe55a9cc5f2aeda008b7febf45b8  leaderboard-parsed.json
63f8612612d20e016cf0f2242708cbf72db369395b81baf64137df94557a6c05  leaderboard-allrows-parsed.json
cmp vs committed worktree copies: CMP1-OK, CMP2-OK
```
Both hashes match the mandated values exactly.

**Penalty red confirmed (pre-fix reconstruction in `/private/tmp/prefix.foGhGe/`):** copied current `parse_aicd.py`, removed only the Penalty-drop lines (`if projects and projects[-1].startswith("Penalty"): projects = projects[:-1]`) in the single-row branch, ran the owned test against it:
```
$ .venv/bin/python -m pytest $D/test_parse_aicd.py::test_single_row_thead_penalty_not_a_project -v
FAILED … AssertionError: Left contains one more item: {'header': 'Penalty', 'value': '3'}
1 failed
```
Red is genuine and specific to the pre-fix branch; duplicate-header test still passed against the same reconstruction (1 passed), as expected for retrospective coverage.

## Per-Low findings

| Low | Verdict | Evidence |
|---|---|---|
| v-w4-meta L1 | **PASS** | `NOTE.md:12-18` no longer cites `plan_change_records.json` (`"plan_change_records" in note → False`). All cited files exist on disk: `data/plan_reports.json`, `data/plan_cost_routes.json`, stage1 `MANIFEST.tsv`/`README.md`, donor file `research/2026-12-17-muse-ember-1-1-plan-reading/2026-12-17-muse-power-value.md`, `PLAN.md`. Independently verified: `dev.meta.ai` hits in `plan_reports.json` = **0**; donor route `muse-code-power-muse-ember-1-1-owner-reading` (`routes[218]`) `sourceUrl` = exactly that donor path; stage1 MANIFEST contains `meta-subscriptions.html`, README contains `products/muse-code`. |
| v-w4-meta L2 | **PASS** | `test_note.py:11` `TestPerPageVerdicts`: regex `Subscriptions page[^\n]*\*\*unchanged\*\*` and `Products page…` — both match NOTE bullets (`'Subscriptions page: **unchanged**'`, `'Products page: **unchanged**'`). `:20` `TestReverseHashCheck`: every file in dir except `NOTE.md`/`test_note.py` sha256 asserted in NOTE. Both classes pass in the 16-test run. |
| v-w5 L1 | **PASS** | `wbs5-neighbours.md:111` now `(find your frontier)` unquoted; `:112` single retained quote `"Scores, leaderboards, and test methods"` (5 words). Quote-extraction per numbered section: RemakeBench `"Pro"` (1w), Wokey `"Data updated 2026-12-21"` (3w), BenchLM `"BenchLM Leaderboard"` (2w), Klu 5w, SuperCLUE `"Token cost quadrant"` (3w) — **at most one quote <15 words per source section** everywhere. |
| v-w5 L2 | **FAIL (Low)** | See objection below. Correct list added at `:40-43`, but the original imprecise list survives at `:69-70`. |
| v-w5 L3 | **PASS** | `:48` `~$925/mo (Wokey's own rounding; computed $923/mo)`; `:61-62` `Pro $213 × 52/12 ≈ $923 (Wokey's own rounding: ~$925/mo; computed $923; …)`. Labelled both places. |
| v-w3 L1 | **PASS** | `test_rebuild_tbench_scrape.py:85` `test_every_payload_group_best_effort_is_rendered`: groups payload by `(model, agent)`, takes max-`accuracy` row, asserts `f"{model} ({effort})"` ∈ rendered set. Reverse-completeness direction correct; passes. |
| v-w1c L1 | **PASS** | `parse_aicd.py:122-124` single-row branch: `projects = row[7:]` then drops trailing `startswith("Penalty")` header; two-row “Points per project” branch untouched. `test_parse_aicd.py:194` `test_single_row_thead_penalty_not_a_project` asserts fields, `penalty=="3"`, `excludedProjects == [{Bug Fixing…,"7"}]` only. Red reproduced above; green in suite. |
| v-w1c L2 | **PASS** | `test_parse_aicd.py:200` `test_duplicate_o236_header_fails`: duplicate Laravel header → `pytest.raises(ValueError, match="Laravel")`. Passes (also passed pre-fix reconstruction, consistent with retrospective coverage for already-implemented raise in `_project_columns` `len(matches)!=1`). |
| v-w1c L3 | **PASS** | `wbs1.5-notes.md:134`: “The only descriptive `<th>` tooltip in either thead is on Edge-case and is identical in both: …” — exact rewording applied. |

## Objection

### [Low] v-w5 L2 — imprecise `independentReports` field list still present (fix applied additively, not as a replacement)
- **Evidence:** Command `grep -n "weeklyMedianUsd\|reportedFigure" notes/wbs5-neighbours.md` →
  - `:41-43` correct exact list added (`weeklyMedianUsd, weeklyValueLowerUsd, weeklyValueUpperUsd, multiple, accounts, measurementWindow, reportDate, observer` — all 8 confirmed present, and verified against actual `claude-pro-wokey-o235` route subfields in `data/plan_cost_routes.json`).
  - **but `:69-70` still reads:** `` `independentReports[].{observer,reportedFigure/window, weeklyEquivalentUsd}` `` — the exact imprecise formulation the original v-w5 objection targeted (“Fix: replace with the exact subfield list … so the Orchestrator edits field-for-field”). `reportedFigure`/`weeklyEquivalentUsd` are allowance-file fields (correctly used at `:74` for `plan_allowance_measurements.json`), not route `independentReports` subfields. The note is now internally contradictory: §2 gives the Orchestrator two different field lists for the same edit.
- **Exact fix:** At `wbs5-neighbours.md:69-70`, replace `` `independentReports[].{observer,reportedFigure/window, weeklyEquivalentUsd}` `` with the exact subfield list — `` `independentReports[].{weeklyMedianUsd, weeklyValueLowerUsd, weeklyValueUpperUsd, multiple, accounts, measurementWindow, reportDate, observer}` `` (or a cross-reference to the `:40-43` list) — keeping `reportedFigure`/`weeklyEquivalentUsd` only in the `plan_allowance_measurements.json measurements[]` clause at `:74`. No other line needs to change.

## Scope / “nothing else”
No evidence of out-of-owned-list edits by this lane: `parse_aicd.py` Penalty hunk is the only low-fix increment (its large `git diff` vs HEAD is the prior uncommitted WBS 1.5 work, verified by the pre-existing verifier reports); `git status --porcelain -- data/plan_cost_routes.json data/plan_reports.json` → empty; other dirty/untracked files in the worktree are attributable to parallel lanes (aa/automationbench, tbench, triage copies). Owned files’ mtimes cluster at the low-fix edit; meta-meter HTML/headers untouched since fetch.

## Summary
Executor self-report is accurate for 8 of 9 Lows (pytest 16 passed, AICD hashes `6ee2e80c…`/`63f86126…`, Penalty red all independently reproduced). **FAIL solely on v-w5 L2**: the exact Wokey subfield list was added at §2 `:40-43` but the imprecise original list was not replaced at `:69-70`. Apply the one-line replacement above and this becomes PASS with no re-test of code needed (doc-only change; re-run the quote/field grep to confirm).

<!-- tool calls: {"ctx_read": 12, "read": 6, "bash": 10} -->
