## WBS 1.5 report — AI Coding Daily header binding (E376)

**Files/symbols changed (owned files only; no `.html`/headers, `valuerank/`, or `tests/` touched):**
- `third-party/tools/parse_aicd.py` — `Rows` now collects `<thead>` rows; new `O236_HEADERS`, `_project_columns()` (binds Laravel/React-TS/Python/Improve-Speed/Edge-case by header-text prefix, raises `ValueError` on a missing/duplicate O236 header); header branch in `parse()` binds both layout orders by header ( `--layout` accepted, no effect with a thead) and records every other project column as `excludedProjects: [{header, value}]`. Legacy `bug` field kept (= bug-prefixed excluded cell) so output shape is unchanged apart from the added key; headerless HTML keeps legacy positional layouts with `excludedProjects: []`.
- `third-party/tools/test_parse_aicd.py` (new, 7 tests).
- `third-party/aicd/leaderboard-parsed.json` (80 rows) and `leaderboard-allrows-parsed.json` (87 rows) — re-parsed; diff vs committed files is purely additive (`excludedProjects` per row, all `"Bug Fixing Test (max 20)"`; 4 all-rows rows blank).
- `notes/wbs1.5-notes.md` (new).

**Red:** `.venv/bin/python3 -m pytest research/2026-12-27-refresh/third-party/tools/test_parse_aicd.py -q` → exit 1, 7 failed: new-order table mis-bound positionally (python/speed/bug swapped), `excludedProjects` absent, `--layout` changed result, missing Python header did not raise, extra 7th column shifted edge/penalty.

**Green:** same command → `7 passed` (also confirms flag/no-flag output identical on both real captures).

**Value-level result (from test):** shared (model, harness) rows = **73**; five O236 columns identical in **73/73**, each field equal to its capture's `rawCells` header cell; sixth column differs in **73/73** (old idx 9 vs new idx 11; also all 44 tested-date-unchanged rows, counted in investigation). Expected 73/73 held — no test adjustment.

**Byte-identity (parse run twice):**
- `leaderboard-parsed.json`: `6ee2e80c518b967122cb8a8a7b37257f5ae2fe55a9cc5f2aeda008b7febf45b8`
- `leaderboard-allrows-parsed.json`: `63f8612612d20e016cf0f2242708cbf72db369395b81baf64137df94557a6c05`

**Project identity: none found.** No description/link/tooltip in either capture's HTML states the two headers are the same project. Only identity-bearing text: header `Bug Finding Test (max 20)` with `sortByProject(11)` (2026-12-17) vs `Bug Fixing Test (max 20)` with `sortByProject(15)` (2026-12-26; other sort ids 9/10/12/13 unchanged); identical changelog lines in both (`November 23rd: Re-scoring of Code Review (Bug Hunting) project`, `October 3rd: Added new project worth 10 points for finding bugs`); sole `<th>` tooltip is Edge-case's, identical in both. No policy decided (per E376).

**Deviations:** brief's `python3 -m pytest` fails here ("No module named pytest" on system python3) — used repo `.venv/bin/python3` (pytest 9.1.1). `excludedProjects` present on all rows including headerless (`[]`).

**Open questions:** none blocking; the E376 owner question (whether a reworked sixth project stays excluded, O215 reason unconfirmed by archived evidence) remains for the decision list as planned.

<!-- tool calls: {"ctx_read": 5, "ctx_ls": 5, "bash": 21, "ctx_grep": 1, "write": 3} -->
