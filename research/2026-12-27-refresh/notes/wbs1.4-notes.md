# WBS 1.4 notes — onboarding the 12 new cohort configurations

Date: 2026-12-27. Plan: `research/2026-12-27-refresh/PLAN.md` rev 50, WBS 1.4.
New ids (12): `claude-opus-5-6-low/medium/high/xhigh` + `claude-opus-5-6` (max),
`claude-sonnet-5-6-low/medium/high` + `claude-sonnet-5-6` (max),
`muse-ember-1-1-high`, `muse-ember-1-1-xhigh`, `gpt-6.3-astra-low`.
`muse-ember-1-1` (max) is not new; its display name becomes "Muse Ember 1.1 (max)".

## aa_mapping proposal check (no edit made)

`research/2026-12-27-refresh/aa/aa_mapping.json` maps all 12 correctly. Checked
mechanically against `aa/cohort.json` and `aa/aa-pages.json` (all 41 pages carry
`id`): for each new id the proposal `aaSlug` equals the page `model.slug`,
`aaVariant` equals the page `model.effort.slug`, `displayName` equals the cohort
display name, and `urls` equals `[cohort url]`; no page carries an `error`.
Families: "Claude Opus 5.6" ×5, "Claude Sonnet 5.6" ×4, "Muse Ember 1.1" ×2 new
(+ existing max), "GPT-6.3 Astra" for low. **No entry was missing or wrong, so
the file was not edited** (brief: edit only to fix). `data/aa_mapping.json` was
not touched (WBS 2.2 applies the proposal). `aa/cohort.json` untouched:
sha256 `ce013b3cdbefe2ca8d6703948bb371e30fcb28f4f7160e240fe592c430e47002`
(recomputed at the end; unchanged).

## Changes made (owned files only)

- `valuerank/exact_match.py` (`TB4_BASE_NAMES`): "Muse Ember 1.1" extended to
  `("muse-ember-1-1", "muse-ember-1-1-high", "muse-ember-1-1-xhigh")`; added
  "Opus 5.6" `("claude-opus-5-6", "claude-opus-5-6-xhigh", "claude-opus-5-6-high",
  "claude-opus-5-6-medium", "claude-opus-5-6-low")` and "Sonnet 5.6"
  `("claude-sonnet-5-6", "claude-sonnet-5-6-high", "claude-sonnet-5-6-medium",
  "claude-sonnet-5-6-low")` exactly as PLAN 1.4 lists, so `select_tb4_row` finds
  the rendered xhigh/max rows and never a sibling's.
- `valuerank/build_tb4.py` (`EXACT_ALIAS`): removed `"Gemini 4 Carbon (high)" ->
  gemini-4-carbon`, `"Muse Ember (xhigh)" -> muse-ember-xhigh`, `"Opus 5.5 (max)"
  -> claude-opus-5-5` (ids left the cohort); added `"Opus 5.6 (max)" ->
  claude-opus-5-6`, `"Sonnet 5.6 (max)" -> claude-sonnet-5-6`, `"Muse Ember 1.1
  (xhigh)" -> muse-ember-1-1-xhigh`; updated the E4a comment (xhigh row now
  aliased; Tencent "none" still not an exact effort). `COHORT_ALIAS` stays `{}`.
  `matchedN` after 3c runs: not computable in 1.4 (the scrape file is rebuilt in
  WBS 3-0 and `data/tb4.json` is regenerated in WBS 3); the three new aliases are
  each backed by a rendered row in `third-party/tbench/rows-v41.json`
  (Opus 5.6 max 70.30, Sonnet 5.6 max 69.39, Muse Ember 1.1 xhigh 47.27).
- `valuerank/bug_hunt_names.py` (`BUG_HUNT_NAMES`): added `"Opus 5.6": ("Claude
  Opus 5.6", "claude-opus-5-6")` and `"Sonnet 5.6": ("Claude Sonnet 5.6",
  "claude-sonnet-5-6")` (the board lists both families; Muse Ember 1.1 and
  GPT-6.3 Astra were already present). No `TB4_NAMES` addition needed: tbench's
  "Opus 5.6"/"Sonnet 5.6" bases are now in the merged map via BUG_HUNT_NAMES.
- `valuerank/fetch_livebench.py` (`COHORT_MAP`): added the 12 ids mapped to
  `None` (explicitly unmatched in the pinned 2026_06_25 legacy release, which
  predates them). No bare-name effort assignment was made (O135/O66: none has a
  research record assigning an effort to a bare row in that release).
  **Prune (verifier M1 fix):** the 9 departed ids `claude-haiku-5-5`,
  `claude-haiku-5-5-low`, `claude-haiku-5-5-medium`, `claude-opus-5-5`,
  `gemini-4-carbon`, `gpt-6-luna-xhigh`, `gpt-6.1-sol-medium`, `muse-ember`,
  `muse-ember-xhigh` were deleted from `COHORT_MAP`; its key set is now exactly
  the 41 ids of `aa/cohort.json` (guarded by
  `test_livebench_cohort_map_keys_equal_the_cohort_json_id_set`). No other
  structure in `fetch_livebench.py` names those ids (`SUPPLEMENTAL_MAP` is
  empty; `main` and the helpers read `COHORT_MAP`/`aa_metrics.json` only). The
  same ids still appear in `exact_match.TB4_BASE_NAMES` ("Opus 5.5", "Haiku
  5.5", "GPT-6.1 Sol") and `bug_hunt_names.BUG_HUNT_NAMES` ("Gemini 4 Carbon",
  "Haiku 5.5", "Opus 5.5", "Muse Ember"); these are board-name→id maps for
  historical/board rows, not cohort lists, so they are left alone (not made
  dead by the cohort; out of 1.4's plan lines).
- `valuerank/build_scores.py` (`DEVELOPER`/`SHORT`, provider map): added the 12
  new display names (Anthropic ×9, Meta ×2 + "Muse Ember 1.1 (max)", OpenAI for
  "GPT-6.3 Astra (low)"), keyed by the aa_mapping proposal displayNames, so the
  `identity mapping missing` check passes after 2.2. The bare `"Muse Ember 1.1"`
  keys are kept (current `data/aa_metrics.json` still uses the bare display
  name for `muse-ember-1-1`; harmless once 2.2 renames it).
- Bug Hunt scoreboard matching needed **no code change**: `scoreboard_matches`
  derives names from the AA entry (`roster_names`), so once 2.2 lands the new
  display/short names exist, the board rows (`Opus 5.6 (low effort) - mean of 3`
  etc.) match exactly as the tests demonstrate. `EFFORT_EQUIVALENTS` unchanged:
  no new id has a bare-name equivalence record.

## id × board outcome (exact row text / not listed / bare-name unassigned)

Boards read from `third-party/new-rows.md` + the raw captures it cites
(2026-12-26). "Matched" here means the owned matcher now resolves that exact
row to that id; swe_tracks boards (LiveBench 2.0, AICD, Vulcan, Argo) are built
by WBS 3's builder — see Open questions for the exact alias text it needs.

| id | LiveBench (legacy pinned / 2.0 20261106) | Bug Hunt | tbench TB 4.1 | AICD | Vulcan v4 | Argo |
|---|---|---|---|---|---|---|
| claude-opus-5-6-low | unmatched / not listed (20261216 max only) | matched `Opus 5.6 (low effort) - mean of 3` 51.3 | not listed | matched `Opus 5.6 (Low)` Claude Code 91.12 | not listed | matched low 62.949 |
| claude-opus-5-6-medium | unmatched / not listed | matched (medium) 51.0 | not listed | matched (Medium) 91.63 | not listed | matched medium 65.3475 |
| claude-opus-5-6-high | unmatched / not listed | matched (high) 52.7 | not listed | matched (High) 91.24 | not listed | matched high 64.0664 |
| claude-opus-5-6-xhigh | unmatched / not listed | matched (xhigh) 58.0 | not listed (max row only; no transfer) | not listed | not listed | matched xhigh (Extra high) 68.9048 |
| claude-opus-5-6 | unmatched / not listed in 20261106 (20261216 max 87.36 not taken, E373) | matched (max) 64.3 | matched `Opus 5.6 (max)` 70.30 | not listed | not listed | not listed (no max rung) |
| claude-sonnet-5-6-low | unmatched / not listed | matched (low) 38.3 | not listed | matched (Low) 83.79 | not listed | matched low 49.2176 |
| claude-sonnet-5-6-medium | unmatched / not listed | matched (medium) 37.3 | not listed | matched (Medium) 86.35 | not listed | matched medium 45.3118 |
| claude-sonnet-5-6-high | unmatched / not listed | matched (high) 43.7 | not listed | matched (High) 89.14 | not listed | matched high 49.7658 |
| claude-sonnet-5-6 | unmatched / not listed in 20261106 (20261216 max 82.78 not taken) | matched (max) 49.0 | matched `Sonnet 5.6 (max)` 69.39 | not listed (no Max row) | not listed | not listed (no max rung) |
| muse-ember-1-1-high | unmatched / not listed (board row is max) | matched (high, mean of 5) 34.2 | not listed (xhigh row only) | not listed (Max row only) | matched high 85.5916 | matched high 33.2596 |
| muse-ember-1-1-xhigh | unmatched / not listed (max row only) | matched (xhigh, mean of 5) 34.0 | matched `Muse Ember 1.1 (xhigh)` 47.27 | not listed | matched extra-high 85.4352 | matched xhigh (Extra high) 38.0377 |
| gpt-6.3-astra-low | unmatched / not listed (max row 85.03 only) | matched (low) 50.3 | not listed (max row only) | matched (Low) Codex 88.99 | not listed | matched low 44.41 |
| muse-ember-1-1 (max, not new) | unmatched / matched `muse-ember-1.1` max 69.88 (20261106) | matched (max, mean of 5) 34.8 | not listed (xhigh row only) | matched (Max) OpenCode 83.04 | matched max 84.5848 | not listed (no max rung) |

Bare-name rows: LiveBench 2.0 lists one row per model at its top (max) effort —
for Opus/Sonnet 5.6 that row exists only in release 20261216 (not taken, E373),
so in the taken 20261106 release those ids are "not listed", and in the legacy
pinned release all 12 are unmatched by explicit `None`. No bare-name row was
assigned an effort anywhere in 1.4 (no O135/O66 record exists for these ids).
Vulcan lists no Opus 5.6 / Sonnet 5.6 / GPT-6.3 Astra row at any effort
(board byte-identical to 2026-12-17) — recorded as not listed, not transferred
from GPT-6.2 or persistence rows.

## Tests (red first, then green)

Command (all runs): `cd /Users/shafqat/projects/valuerank-refresh && .venv/bin/python -m pytest tests/test_onboard_5_6.py -q`
(system `python3` has no pytest; `.venv` is the project interpreter).

- Red (before any matcher edit): reproducible figure for the final test file
  run against the HEAD modules (verifier, `-o pythonpath=<copy of HEAD modules>`
  because `pyproject.toml` sets `pythonpath=["."]`): **`31 failed, 20 passed`**.
  (The earlier `42 failed, 9 passed` was taken before the mid-development test
  rewrites described below and is pre-rewrite; it is not reproducible from the
  final file.) Failures were the
  missing aliases themselves (e.g. `assert () == ('claude-opus-5-6', ...)`,
  `KeyError: 'GPT-6.3 Astra (low)'`, departed ids still in EXACT_ALIAS), i.e.
  behavioural, not import/syntax. In the pre-rewrite run, the 9 passes were the negative sibling tests.
  One test initially used a wrong lookup string ("(low)" vs the board's
  "(low effort)"); corrected to production's roster-name derivation before the
  red run above was taken as evidence (the correction is in the test, labelled
  here, not hidden).
- Green after edits: `51 passed` in `tests/test_onboard_5_6.py`. One Bug Hunt
  scoreboard assertion was rewritten mid-green (family name matches every
  effort; exactness is `efforts_match`) — a test-logic fix mirroring
  `check_bug_hunt_selection`, not a weakened assertion: it still requires
  exactly one exact-effort match and rejects a sibling effort.
- M1 fix (TDD): added `test_livebench_cohort_map_keys_equal_the_cohort_json_id_set`
  (reads the id set from `aa/cohort.json`). Red:
  `.venv/bin/python -m pytest tests/test_onboard_5_6.py -q -k cohort_json_id_set`
  → `1 failed` (`assert set(COHORT_MAP) == cohort_ids`; extras = the 9 departed
  ids above, none missing). Green after deleting the 9 entries: the same file →
  `52 passed`; `set(COHORT_MAP) ^ cohort ids == set()` (41 == 41).
- Targeted run after the fix:
  `.venv/bin/python -m pytest tests/test_onboard_5_6.py tests/test_exact_match.py tests/test_fetch_livebench.py tests/test_bug_hunt_plan_pricing.py tests/test_build_tb4.py`
  → `2 failed, 197 passed`. Both failures are expected-until-2.2 (below).
  `tests/test_build_scores.py` showed 22 failures + 6 errors from the concurrent
  basket/value_v3 lane (`ValueError: claude-fable-5-2-high: no exhaustive search
  for automationBench logged within 7 days of the cutoff (O36)`, value_v3.py:336);
  my `build_scores.py` diff is additive dict entries only. Not mine to fix;
  re-run after that lane lands.

### Expected-until-2.2 failures (exact output, not weakened)

`tests/test_build_tb4.py` (required: every alias id in `data/aa_metrics.json`,
line 64; that file still holds the old cohort until WBS 2.2):

```
.venv/bin/python -m pytest tests/test_build_tb4.py::test_the_live_aliases_name_only_exact_max_effort_rows_of_the_cohort
E       AssertionError: assert {'claude-fabl...2-astra', ...} <= {'claude-fabl...-medium', ...}
E         Extra items in the left set:
E         'claude-sonnet-5-6'
E         'muse-ember-1-1-xhigh'
E         'claude-opus-5-6'
tests/test_build_tb4.py:64: AssertionError
```

`tests/test_fetch_livebench.py::test_cohort_map_covers_exactly_the_committed_aa_models`
(line 633) — same root cause, same status (file not in my owned list; recorded,
not edited). Set-diff now (verified): `COHORT_MAP` (41, == cohort.json) minus
`aa_metrics` models (38) = the 12 new ids; `aa_metrics` minus `COHORT_MAP` = the 9
departed ids. Without the M1 prune the test would also fail after 2.2 on those 9
extras; with it, it passes once `aa_metrics.json` holds the 41 cohort ids. The
output below was captured before the prune (it lists the 12 new extras, which
the current run still shows):

```
E       AssertionError: assert {'claude-fabl...-medium', ...} == {'claude-fabl...-medium', ...}
E         Extra items in the left set:
E         'claude-sonnet-5-6-medium'
E         'muse-ember-1-1-high'
E         'muse-ember-1-1-xhigh'
E         'claude-sonnet-5-6-high'
E         'claude-opus-5-6'...
tests/test_fetch_livebench.py:633: AssertionError
```

Exactly these two tests fail until WBS 2.2 regenerates `data/aa_metrics.json`
(applying `aa_mapping.json` so its `models` become the 41 cohort ids); both
failures are caused solely by `aa_metrics.json` still holding the old 38-id
cohort, and both clear when it holds the 41 ids (`COHORT_MAP` == `aa_metrics`
models; the three alias ids `claude-opus-5-6`, `claude-sonnet-5-6`,
`muse-ember-1-1-xhigh` exist in it). Every other test in the five targeted
files passes. No assertion was weakened, skipped or relaxed.

Also updated: `tests/test_exact_match.py` — the "Muse Ember 1.1" tuple assertion
to the PLAN 1.4 triple, plus Opus/Sonnet 5.6 tuple assertions (red for the old
expectation, green after the edit).

## Open questions for the Orchestrator (files owned by other lanes)

1. **WBS 3 coverage builder** (`research/2026-12-17-ember-1-1-admission/coverage/build_coverage.py`
   pattern, copied forward; its `FAMILY`/`EFFORT`/`AICD_NAME` tables drive
   LiveBench 2.0, AICD, Vulcan, Argo in `data/swe_tracks.json`). 1.4 cannot edit
   it. Exact additions needed, old -> new:
   - `FAMILY` dict: add `"claude-opus-5-6-low": ("Opus 5.6", "claude-opus-5-6")`,
     `...-medium`, `...-high`, `...-xhigh`, `"claude-opus-5-6": ("Opus 5.6", "claude-opus-5-6")`,
     `"claude-sonnet-5-6-low": ("Sonnet 5.6", "claude-sonnet-5-6")`, `...-medium`,
     `...-high`, `"claude-sonnet-5-6": ("Sonnet 5.6", "claude-sonnet-5-6")`,
     `"muse-ember-1-1-high": ("Muse Ember 1.1", "muse-ember-1-1")`,
     `"muse-ember-1-1-xhigh": ("Muse Ember 1.1", "muse-ember-1-1")`,
     `"gpt-6.3-astra-low": ("GPT-6.3 Astra", "gpt-6.3-astra")`
     (key format per that table: (board family label, board model key)).
   - `AICD_NAME`: add `"Opus 5.6": "Opus 5.6", "Sonnet 5.6": "Sonnet 5.6"`
     (board labels are `Opus 5.6 (Low|Medium|High)`, `Sonnet 5.6 (Low|Medium|High)`,
     Claude Code; GPT-6.3-Astra and Muse Ember 1.1 labels already exist).
   - Argo needs no table (family+effort rung match; board model names are
     "Claude Opus 5.6"/"Claude Sonnet 5.6", efforts low/medium/high/xhigh).
     Vulcan needs no new row (no Opus/Sonnet 5.6 or GPT-6.3 Astra rows exist);
     Ember 1.1 high/extra-high already match via `V_EFFORT`.
   - LiveBench 2.0 in 20261106: only `muse-ember-1-1` (max) and `gpt-6.3-astra`
     (max) match; the 12 new ids are absent there (Opus/Sonnet 5.6 rows exist
     only in 20261216). The builder must record them absent with that reason,
     not match the 20261216 rows (E373).
2. **tbench `matchedN`**: record after WBS 3c runs `build_tb4.main` on the
   rebuilt scrape (`tests/test_build_tb4.py:64` gate also clears only after 2.2).
3. Concurrent-lane note: `tests/test_build_scores.py` failures above trace to
   the basket/value_v3 lane's in-flight diff; the 1.4 owner should re-run that
   file once that lane lands before judging 1.4's build_scores entries.
