## WBS 1.4 report

**Files/symbols changed (owned files only)**

- `valuerank/exact_match.py` — `TB4_BASE_NAMES`: "Muse Ember 1.1" → `("muse-ember-1-1", "muse-ember-1-1-high", "muse-ember-1-1-xhigh")`; added "Opus 5.6" (5 ids) and "Sonnet 5.6" (4 ids) exactly as PLAN 1.4 lists.
- `valuerank/build_tb4.py` — `EXACT_ALIAS`: removed `gemini-4-carbon`, `muse-ember-xhigh`, `claude-opus-5-5`; added `"Opus 5.6 (max)" -> claude-opus-5-6`, `"Sonnet 5.6 (max)" -> claude-sonnet-5-6`, `"Muse Ember 1.1 (xhigh)" -> muse-ember-1-1-xhigh`; updated E4a comment.
- `valuerank/bug_hunt_names.py` — `BUG_HUNT_NAMES`: added "Opus 5.6" and "Sonnet 5.6" (Ember 1.1 / GPT-6.3 Astra already present).
- `valuerank/fetch_livebench.py` — `COHORT_MAP`: 12 new ids → `None` (explicitly unmatched in the pinned legacy release; no bare-name effort assignment, O135/O66).
- `valuerank/build_scores.py` — `DEVELOPER`/`SHORT` (provider map): 12 new display-name keys (+ "Muse Ember 1.1 (max)"); bare `"Muse Ember 1.1"` keys kept for the still-current metrics file.
- `tests/test_onboard_5_6.py` (new, 51 tests, one matching test per configuration); `tests/test_exact_match.py` (Ember tuple + Opus/Sonnet 5.6 tuple assertions); `research/2026-12-27-refresh/notes/wbs1.4-notes.md` (new).
- `research/2026-12-27-refresh/aa/aa_mapping.json`: **checked, not edited** — all 12 map correctly (slug/variant/displayName/url verified against `aa-pages.json` + cohort). `aa/cohort.json` byte-identical, sha256 `ce013b3c…47002` recomputed. `tests/test_build_tb4.py`, `tests/test_build_scores.py`: no edit needed.

**Red** — `.venv/bin/python -m pytest tests/test_onboard_5_6.py -q` → `42 failed, 9 passed` (behavioural: `assert () == ('claude-opus-5-6', …)`, missing provider keys, departed ids still aliased).

**Green** — same command → `51 passed`. Targeted: `test_onboard_5_6 + test_exact_match + test_fetch_livebench + test_bug_hunt_plan_pricing` → `143 passed, 1 failed`; `test_build_tb4.py` → `53 passed, 1 failed`. Both failures are the recorded **expected-until-2.2** class (new alias ids not yet in `data/aa_metrics.json`; exact output in notes, assertions not weakened).

**Deviations**

- Used `.venv/bin/python` (system `python3` has no pytest).
- Bug Hunt scoreboard matching needed no code change (names derive from the AA entry via `roster_names`); the red/green evidence is in the new tests.
- tbench `matchedN` not recorded in 1.4: it depends on WBS 3-0/3c regeneration; deferred as an open question.

**Open questions**

1. WBS 3 coverage builder (`FAMILY`/`AICD_NAME` tables in the copied `build_coverage.py`) needs the exact additions listed in `notes/wbs1.4-notes.md` §Open questions — that file is another lane's; LiveBench 2.0/AICD/Argo matching for the 12 ids happens there.
2. Record tbench `matchedN` after 3c runs.
3. `tests/test_build_scores.py` currently shows 22 failures + 6 errors from the concurrent basket/value_v3 lane (`no exhaustive search for automationBench…`, value_v3.py:336); my build_scores diff is additive dict entries only — re-run that file once that lane lands.

<!-- tool calls: {"ctx_ls": 3, "ctx_read": 20, "ctx_grep": 1, "bash": 40, "write": 2, "edit": 8} -->
