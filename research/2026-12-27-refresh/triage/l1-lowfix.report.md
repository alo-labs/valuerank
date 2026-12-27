## Low fixes applied (exactly per `low-fixes-pending.md`)

| Low | Change |
|---|---|
| v-w4-meta L1 | `plan/meta-meter/NOTE.md:12-18`: removed non-existent `data/plan_change_records.json`; now cites `data/plan_reports.json` (0 `dev.meta.ai` hits), donor route `muse-code-power-muse-ember-1-1-owner-reading` `sourceUrl` in `data/plan_cost_routes.json` (`research/2026-12-17-muse-ember-1-1-plan-reading/2026-12-17-muse-power-value.md`), and 2026-12-17 stage1 `MANIFEST.tsv`/`README.md`. |
| v-w4-meta L2 | `plan/meta-meter/test_note.py`: added `TestPerPageVerdicts` (regex `Subscriptions page`/`Products page` … `**unchanged**`, i.e. both pages unchanged) and `TestReverseHashCheck` (every saved file's sha256 except `NOTE.md`/`test_note.py` appears in NOTE.md). |
| v-w5 L1 | `notes/wbs5-neighbours.md:111`: unquoted `find your frontier`; single short quote retained. |
| v-w5 L2 | `notes/wbs5-neighbours.md:40-43`: exact route subfields listed: `weeklyMedianUsd, weeklyValueLowerUsd, weeklyValueUpperUsd, multiple, accounts, measurementWindow, reportDate, observer`. |
| v-w5 L3 | `notes/wbs5-neighbours.md:48,61-62`: `~$925/mo` labelled as Wokey's own rounding vs computed `$923`. |
| v-w3 L1 | `third-party/tools/test_rebuild_tbench_scrape.py`: added `test_every_payload_group_best_effort_is_rendered` (best-effort = max `accuracy` per `(model, agent)` group rendered). |
| v-w1c L1 | `third-party/tools/parse_aicd.py:121-124` `_project_columns` single-row branch: drop trailing header starting with `"Penalty"`; `test_parse_aicd.py`: added `test_single_row_thead_penalty_not_a_project`. |
| v-w1c L2 | `test_parse_aicd.py`: added `test_duplicate_o236_header_fails` (duplicate Laravel → `ValueError`). |
| v-w1c L3 | `notes/wbs1.5-notes.md:134`: “the only descriptive `<th>` tooltip”. |

## TDD (`.venv/bin/python -m pytest` on the 3 owned test files, tests written first)

- **Red (expected):** `test_single_row_thead_penalty_not_a_project` — `excludedProjects` contained `{'header':'Penalty','value':'3'}`.
- **Retrospective coverage (already passed pre-fix):** per-page verdict, reverse hash, tbench reverse completeness, duplicate-header. (Initial duplicate test had a length-assert bug in test helper usage; fixed to 7 values, then passed pre-fix as expected.)
- **Green after fix:** 16 passed.

Final pytest:
```
/Users/shafqat/projects/valuerank-refresh/.venv/bin/python -m pytest \
  research/2026-12-27-refresh/third-party/tools/test_parse_aicd.py \
  research/2026-12-27-refresh/third-party/tools/test_rebuild_tbench_scrape.py \
  research/2026-12-27-refresh/plan/meta-meter/test_note.py
................  [100%] 16 passed in 0.09s
```
Note: owned list contains 3 test files (brief saying “all four test files” appears to count classes/tests); all owned tests pass.

## AICD byte-identity (re-parsed both 2026-12-26 captures to temp)

```
6ee2e80c518b967122cb8a8a7b37257f5ae2fe55a9cc5f2aeda008b7febf45b8  leaderboard-parsed.json (80 rows)
63f8612612d20e016cf0f2242708cbf72db369395b81baf64137df94557a6c05  leaderboard-allrows-parsed.json (87 rows)
cmp vs committed: identical (both)
```

No file outside the owned list was edited (temp outputs in `/tmp` only; parallel-lane changes preserved, no git checkout/stash/reset).

<!-- tool calls: {"ctx_read": 9, "bash": 8, "write": 1, "edit": 4} -->
