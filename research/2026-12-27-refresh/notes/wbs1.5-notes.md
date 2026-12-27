# WBS 1.5 notes — AI Coding Daily column reorder (E376)

Parser: `research/2026-12-27-refresh/third-party/tools/parse_aicd.py`
Tests: `research/2026-12-27-refresh/third-party/tools/test_parse_aicd.py` (new)
Outputs regenerated: `research/2026-12-27-refresh/third-party/aicd/leaderboard-parsed.json`,
`research/2026-12-27-refresh/third-party/aicd/leaderboard-allrows-parsed.json`
(HTML and headers files untouched.)

## What changed in the parser

- The `Rows` HTMLParser now also collects the `<thead>` header rows (`header_rows`).
- New `_project_columns(header_rows)`: the project columns are the `<th>` cells of the
  header row following the colspan "Points per project" banner (last header row; single-row
  theads use the cells after the seven fixed columns). The five O236 columns are matched by
  header-text prefix — Laravel, React-TS, Python, Improve-Speed, Edge-case
  (`O236_HEADERS`). If a `<thead>` is present and any of the five is missing (or matched
  more than once), `parse` raises `ValueError` naming the missing header.
- In `parse(text, reordered_cols=False)`, when a thead is present both layout branches bind
  the five O236 fields by header position derived from the thead, so the result is correct
  whichever order the HTML has and `--layout 2026-12-27` has no effect (still accepted).
  Every other project column is recorded per row as
  `excludedProjects: [{"header": <thead text>, "value": <cell>}, ...]` (today:
  `"Bug Fixing Test (max 20)"`; 2026-12-17 capture: `"Bug Finding Test (max 20)"`).
  The legacy `bug` field is kept as the (first) bug-prefixed excluded column's cell, so the
  output shape is unchanged apart from the added `excludedProjects`; `penalty` is the last
  cell. Headerless HTML keeps the pre-existing positional layouts (11/13/14-cell, with and
  without `--layout`) and records `excludedProjects: []`.
- CLI unchanged: `python3 -I parse_aicd.py [--layout 2026-12-27] <in.html> <out.json>`.

## TDD evidence

Red (before the parser change), from the repo root
(`/Users/shafqat/projects/valuerank-refresh`):

```
.venv/bin/python3 -m pytest research/2026-12-27-refresh/third-party/tools/test_parse_aicd.py -q
```

Observed: exit 1, 7 failed / 0 passed, for the intended behavioural reasons:
the new-order synthetic table was mis-bound positionally
(`python`/`speed`/`bug` swapped), `excludedProjects` was absent (`KeyError`),
 `--layout` changed the result, a missing Python header did not raise, and an
extra seventh project column shifted `edge`/`penalty` positionally.

Note on the interpreter: the brief's literal command
`python3 -m pytest ...` fails in this shell with "No module named pytest"
(system python3 has no pytest); the repo venv (`.venv`, pytest 9.1.1 per
`requirements-dev.txt`) was used instead. Same test file and assertions.

Green (after the parser change):

```
.venv/bin/python3 -m pytest research/2026-12-27-refresh/third-party/tools/test_parse_aicd.py -q
→ 7 passed
```

Tests: old-order header binding + excluded record; new-order binding with no
flag; `--layout` equivalence; missing O236 header raises; extra seventh project
column recorded as excluded without shifting O236/penalty; headerless legacy
fallback; and the cross-capture value-level test below.

## Value-level result (E376)

`test_captures_five_o236_identical_and_sixth_differs` parses both archived
`leaderboard-allrows.html` captures with the new parser and checks, over the
(model, harness) rows they share:

- **Shared rows: 73** (75 rows in the 2026-12-17 capture, 87 in the 2026-12-26
  all-rows capture; 14 keys new, 2 keys left).
- **Five O236 columns (Laravel, React-TS, Python, Improve-Speed, Edge-case):
  identical in 73 of 73 shared rows**, and each parsed field equals the cell at
  that capture's header position in its own `rawCells`
  (old indices 7, 8, 10, 11, 12; new indices 7, 8, 9, 10, 12).
- **Sixth column: differs in 73 of 73 shared rows** (old `rawCells[9]`
  "Bug Finding Test (max 20)" vs new `rawCells[11]` "Bug Fixing Test (max 20)";
  also in all 44 shared rows whose `tested` date did not move — counted during
  investigation, not asserted separately).
- The expected 73 / 73-of-73 numbers held exactly; no test adjustment was made.

## Re-parse and byte-identity

Both 2026-12-26 captures were re-parsed into the same output files the parser
already writes (no `--layout` flag; verified separately that flag/no-flag
output is identical):

```
python3 -I research/2026-12-27-refresh/third-party/tools/parse_aicd.py \
  research/2026-12-27-refresh/third-party/aicd/leaderboard.html \
  research/2026-12-27-refresh/third-party/aicd/leaderboard-parsed.json
python3 -I research/2026-12-27-refresh/third-party/tools/parse_aicd.py \
  research/2026-12-27-refresh/third-party/aicd/leaderboard-allrows.html \
  research/2026-12-27-refresh/third-party/aicd/leaderboard-allrows-parsed.json
```

Run twice; sha256 of each output, both runs:

```
6ee2e80c518b967122cb8a8a7b37257f5ae2fe55a9cc5f2aeda008b7febf45b8  leaderboard-parsed.json (80 rows)
63f8612612d20e016cf0f2242708cbf72db369395b81baf64137df94557a6c05  leaderboard-allrows-parsed.json (87 rows)
```

The two runs are byte-identical. Against the previously committed parsed
files the diff is purely additive — one `excludedProjects` record per row
(87 rows all-rows, 80 rows default render), all
`{"header": "Bug Fixing Test (max 20)", "value": <bug cell>}`; 4 of the 87
all-rows rows have a blank sixth column (`value: ""`).

## Project-identity evidence (sixth column)

Question: does the archived board HTML of either capture contain evidence that
"Bug Fixing Test" (2026-12-26) and "Bug Finding Test" (2026-12-17) are the
same project (description text, links, tooltips)? Checked in
`leaderboard.html` and `leaderboard-allrows.html` of both captures
(2026-12-26: `research/2026-12-27-refresh/third-party/aicd/`; 2026-12-17:
`research/2026-12-17-ember-1-1-admission/third-party/aicd/`).

**Finding: none found** — no description, link, href or project tooltip in
either capture states that the two headers name the same project, or describes
what the sixth project is. The only identity-bearing text present is:

- The header text itself, which differs between captures:
  - 2026-12-17: `Bug Finding Test (max 20)`, sort button
    `wire:click="sortByProject(11)" title="Sort by Bug Finding Test points"`.
  - 2026-12-26: `Bug Fixing Test (max 20)`, sort button
    `wire:click="sortByProject(15)" title="Sort by Bug Fixing Test points"`.
  (The other sort ids are unchanged across captures: Laravel 9, React-TS 10,
  Python 12, Improve-Speed 13; edge uses `sortByEdgeCases` in both. The bug
  column's sort project id changed 11 → 15.)
- Both captures carry the identical board changelog lines (undated to either
  change; they predate both captures and do not mention a rename or
  replacement):
  - `November 23rd: Re-scoring of Code Review (Bug Hunting) project`
  - `October 3rd: Added new project worth 10 points for finding bugs`
- The only descriptive `<th>` tooltip in either thead is on Edge-case and is identical in
  both: `title="CSV Import (PHP), Offline Sync (PHP), Shipping Quotes (Go), Rust"`.
  The bug `<th>` carries no `title`; no href in either file mentions a bug or
  project target (the only "project" titles otherwise are the per-row penalty
  cells' `title="Deducted from the original project points"`).

No policy is decided here. Per E376/WBS 1.5, with no archived identity
evidence, the O215 overlap reason is not confirmed by this item and the
question whether a reworked sixth project stays excluded remains for the
decision list on the owner's return; O236's 80 points are unchanged either way
(the parser records the sixth column as excluded in both captures).

## Deviations / notes

- `python3 -m pytest` → `.venv/bin/python3 -m pytest` (system python3 has no
  pytest installed; see TDD evidence). No assertion was weakened.
- `excludedProjects` is added to every row, including headerless legacy
  parses (`[]` there), so consumers can rely on the key being present.
- The brief expected "73 of 73" for the sixth column; measured exactly that.
