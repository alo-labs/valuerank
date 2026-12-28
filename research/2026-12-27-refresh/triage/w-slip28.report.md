# Slip to 2026-12-28 — executor report

All work in `/Users/shafqat/projects/valuerank-refresh` (branch `claude/project-thread-tepg88`). No commit/push/branch/stash/checkout. Other lanes' dirty files (`AGENTS.md`, `PLAN.md`, `notes/decisions.md`, `subagent-model-scores.csv`, untracked triage/vulcan files) were already dirty or changed concurrently and were not touched.

## 1. Plan registry window — `apply_plan_registry.py`, `data/plan_cost_routes.json`

- Changed: `BUILD_DAY = "2026-12-28"`, `WINDOW_START = "2026-11-28"` (= end − 30 days), docstring build-day date. Script symbols otherwise untouched.
- **Red:** after updating only test expectations (item 2), `.venv/bin/python -m pytest tests/test_plan_registry_20261227.py -q` → 2 FAILED (`test_freshness_entry_shape_and_dates`, `test_window_is_thirty_days_ending_on_build_day`): `{'start': '2026-12-01', 'end': '2026-12-31'} != {'start': '2026-11-28', 'end': '2026-12-28'}` against the old registry.
- **Green:** `PYTHONPATH=. .venv/bin/python research/2026-12-27-refresh/plan/apply_plan_registry.py` → `addedEntries/Records/Routes 0, cautionedNow 0` (idempotent; second run byte-identical). The script's re-run rewrote only the window, so no manual JSON edit was needed. `git diff data/plan_cost_routes.json` vs HEAD is exactly:
  ```diff
  -      "start": "2026-12-01",
  -      "end": "2026-12-31"
  +      "start": "2026-11-28",
  +      "end": "2026-12-28"
  ```
  `searchCutoff` and registry `asOf` stay `2026-12-26` (D). Test file then green (31 passed).

## 2. `tests/test_plan_registry_20261227.py`

- Changed: `BUILD_DAY = date(2026, 12, 28)`; `widened_policy` and all window expectations → `{"start": "2026-11-28", "end": "2026-12-28"}`; the 29-day bad-window fixture → `{"start": "2026-11-29", "end": "2026-12-28"}`.
- **Red/green** as in item 1.
- **E379/E194/O81 check (required):** both E379 tests hold unchanged at end 2026-12-28 — stamped reports pass `check_report_window`/`check_routes` (multiples 11.72/8.19/27.93); unstamped deep copy still raises E194 ("outside the report window") and O81 ("no passing O71 cell"). Not weakened; no STOP needed.

## 3. `valuerank/release.py`, `tests/test_wbs71_release_bump.py`

- Changed: `DATE = "December 28, 2026"`, `SHORT_DATE = "Dec 28"`; `VERSION` stays `v3.14.0`. Test `test_release_constants` expectations updated.
- **Red:** `pytest tests/test_wbs71_release_bump.py -q` → 1 FAILED: `assert 'December 31, 2026' == 'December 28, 2026'`.
- **Green:** same command → 4 passed.
- Note: `tests/test_release_metadata.py` fails pre-existing at HEAD (`data/ranking_summary.json` still `v3.13.0` vs `release.VERSION v3.14.0`) — unrelated to this slip, for WBS 7 integration. Other Dec-31 pins are listed under "Remaining pins" below; none edited.

## 4. Pre-build DATE assertion — `release/refreeze.py`, `release/README.md`, `tests/test_wbs72_refreeze_guard.py`

- Added `date_in_sync(release_date, build_day)` (parses `"%B %d, %Y"`) and `_check_release_date(state, args)`. `decide()` enforces it when the caller supplies both `release_date` and `build_day` in state; `main()` always enforces it before admitting any action and before writing anything:
  - `run` / `--recover-before-stamp`: current UTC day via `valuerank.clock.utcnow()` (same clock `build_scores` uses; `VALUERANK_NOW` is already refused for these unpinned modes by the existing guard).
  - `--rehearsal --pin`: the pin's UTC day (`_stamp_date(pin)`).
  - `--recover-after-stamp`: the stamp's UTC day (`_stamp_date(stamp)`).
  - An unparseable pin/stamp (`build_day is None`) skips the DATE check so `decide()`'s existing bare-date/garbage refusals keep their messages (preserves the N2 test).
  - Refusal: non-zero exit (1), clear stderr message naming `valuerank.release.DATE`, expected day, and the re-set instruction; nothing written, build never reached.
- **Red:** appended tests first; `.venv/bin/python -m pytest tests/test_wbs72_refreeze_guard.py -q -k slip` → 10 FAILED (`AttributeError: ... has no attribute 'date_in_sync'`; mismatched DATE admitted — `main()` returned 0).
- **Green:** full file → **114 passed** (101 pre-existing + 13 new slip tests: helper unit, `decide()` mismatch per mode, `main()` refusal per mode with data snapshot unchanged, matching-date admission per mode).
- `release/README.md`: one sentence added in the run-order section describing the assertion.
- **Deviations (test-side, implementation unchanged):** (a) two of my new `decide()` tests initially specified the mismatch backwards for rehearsal/recover-after (Dec-28 DATE vs Dec-28 pin is a match) — corrected to Dec-31 DATE vs Dec-28 pin; (b) one new test misused `ACTION_ARGV`'s 2026-12-27 stamp against 2026-12-28 frozen files — corrected. (c) The 101 pre-existing tests pin 2026-12-27 instants and predate the assertion, so an appended autouse fixture aligns `release.DATE` to "December 27, 2026" for `tree`-using tests only; **no pre-existing test was edited or weakened**, and `decide()` without the new state keys behaves exactly as before.

## 5. Coverage replay date — `coverage/{README.md, verify_coverage.py, build_coverage.py, coverage-2026-12-27.json}`

- Changed: planned-cutoff text/replay `2026-12-31` → `2026-12-28` in `README.md` (3 places), `verify_coverage.py` (docstring + replay days `(2026-12-27, 2026-12-28)` + empty-frontier replay), `build_coverage.py` (`"cutoff"` text, line 630).
- Regenerated: `python3 -I .../build_coverage.py` then `python3 -I .../inject_web_candidates.py .../web-search-results-2026-12-27.json` (the builder alone strips injected candidates from `leaf-searches.json`; the injector restores them — documented sequence). Result: `coverage-2026-12-27.json` diff is only the cutoff text line (12); `leaf-searches.json` byte-identical (0-line diff).
- **Result:** `python3 -I research/2026-12-27-refresh/coverage/verify_coverage.py` → **ALL PASS**, explicitly including `check_leaf_searches passes at cutoff 2026-12-28 (frontier = all 41)` and at 2026-12-28 with empty frontier. (No red was possible here: 2026-12-27 searches are within 7 days of both 12-28 and 12-31, so this is a replay-pin/text update verified by the ALL PASS output naming 2026-12-28.)

## 6. `notes/wbs4.3-notes.md`

- Appended "## Slip to 2026-12-28 (2026-12-27)" section (what changed, commands, red/green results). Earlier text untouched, per instruction — its historical `2026-12-01..2026-12-31` mentions (lines 20, 94, 108) intentionally remain.

## 7. "The dated research README" — open question, not edited

Searched `PLAN.md` (lines 365, 380) and `docs/refresh-and-release.md`: neither names a file path. Candidates found: `research/2026-12-27-refresh/{coverage,release,prices,third-party}/README.md` (none names the release/build date; coverage README's date is the 2026-12-27 cohort/capture date), root `README.md` (`**Updated:** December 17, 2026` — emitter-generated, refreshed by `build:docs` in regen.sh at WBS 7), and prior-release research READMEs. **Ambiguous → reported as an open question for the Orchestrator; no file edited under this item.**

## Remaining `2026-12-31` / `December 31, 2026` / `Dec 31` pins (for WBS 7 integration re-pin; none edited)

Functional pins (stale planned-cutoff/release-date expectations, still passing incidentally where the 7-day clocks allow):
- `tests/test_coverage_20261227.py:27` — `PLANNED_CUTOFF = date(2026, 12, 31)`; `:110` docstring.
- `tests/test_price_records_2026_12_27.py:5` docstring, `:33` — `CUTOFF_DAY = datetime(2026, 12, 31, tzinfo=timezone.utc)`, `:56` message text.
- `research/2026-12-27-refresh/prices/README.md:10`, `:72` — "3.7 days before 2026-12-31T00:00Z" / planned-cutoff text.

Incidental/historical (not release pins; listed for completeness):
- `tests/test_plan_routes.py:723-724` — arbitrary fixture `sourcePublicationDate: "2026-12-31"` in fault-window tests.
- `research/2026-12-27-refresh/notes/wbs3a-notes.md:46`; `notes/wbs4.3-notes.md:20,94,108` (append-only file); `notes/decisions.md:70,102,112` (Orchestrator log).
- `research/2026-12-27-refresh/triage/*.md` — ~80 historical report lines (incl. `PLAN-rev21`…`PLAN-rev49` snapshots, `a5/a8/a9-advice`, `v-w3a-r*`, `v-w43-r*`, `v-w71.report.md:42-43`, `w71.report.md:7`, `w43-apply.report.md`, etc.): dated verification history, not live pins.
- Intentional mentions in my new slip text: `tests/test_plan_registry_20261227.py:24`, `tests/test_wbs72_refreeze_guard.py:788,798`, `plan/apply_plan_registry.py:33`, `notes/wbs4.3-notes.md` slip section.

Excluded per brief (archived third-party pages): `plan/{opencode-go/stage{1,3,4}/archive,freshness/archive}/opencode-go-docs.md` (Dec-31 discount/ZDR text); `third-party/bughunt/{benchmark.json,rows.json}` ("Google list rates through 2026-12-31" board notes). `valuerank/` has no remaining Dec-31 pins. `PLAN.md` untouched by me.

## Acceptance check

- `git diff data/plan_cost_routes.json`: exactly the two window fields ✓
- `release.py` DATE/SHORT_DATE updated; `test_wbs71_release_bump.py` green (4 passed) ✓
- `test_plan_registry_20261227.py` green (31 passed); `test_wbs72_refreeze_guard.py` green (114 = 101 + 13 new) ✓
- `verify_coverage.py` ALL PASS at 2026-12-28 ✓
- Combined final run: `.venv/bin/python -m pytest tests/test_plan_registry_20261227.py tests/test_wbs71_release_bump.py tests/test_wbs72_refreeze_guard.py -q` → all passed.

## Open questions for the Orchestrator

1. **Item 7 identity:** which file is "the dated research README" (PLAN 4.3)? If it is root `README.md`, it is emitter-generated and re-pins automatically at regen/`build:docs`; if it is a research-folder README, name it and I (or the WBS 7 lane) will re-set its date to 2026-12-28.
2. Should `tests/test_coverage_20261227.py:27` (`PLANNED_CUTOFF`) and `tests/test_price_records_2026_12_27.py:33` (`CUTOFF_DAY`) be re-pinned to 2026-12-28 in WBS 7 integration (recommended; both still pass today only because the 7-day clocks are satisfiable from either date)?

<!-- tool calls: {"ctx_ls": 3, "ctx_read": 28, "ctx_grep": 2, "bash": 29, "edit": 16} -->
