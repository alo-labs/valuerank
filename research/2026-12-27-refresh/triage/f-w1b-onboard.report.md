Both objections are fixed. In the targeted pytest run, 197 tests pass and 2 fail. Both failures are expected, because `data/aa_metrics.json` still holds the old 38-id cohort.

## M1: prune `COHORT_MAP`
**Changed:**
- **Code:** `valuerank/fetch_livebench.py`, `COHORT_MAP`. I deleted the 9 departed ids, left a comment recording the prune, and made no other change.
- **Test:** `tests/test_onboard_5_6.py`, new `test_livebench_cohort_map_keys_equal_the_cohort_json_id_set`. It reads the id set from `aa/cohort.json`, with no hard-coded literals, and asserts `set(COHORT_MAP) == cohort_ids`. I added the `json` and `Path` imports for it.

**Red:** `.venv/bin/python -m pytest tests/test_onboard_5_6.py -q -k cohort_json_id_set` gave `1 failed` (`assert set(COHORT_MAP) == cohort_ids`).
- It failed for the intended reason: extras in `COHORT_MAP` were `claude-opus-5-5`, `muse-ember`, `gpt-6-luna-xhigh`, `claude-haiku-5-5-medium` and `muse-ember-xhigh`, plus 4 more that pytest truncated.
- Pytest truncated the extras list, so I used the earlier verifier set-diff for the full 9. After the prune I checked the missing side directly: nothing was missing.

**Green:**
- `.venv/bin/python -m pytest tests/test_onboard_5_6.py` gave `52 passed`.
- A direct check printed `41 41 set()`, so the `COHORT_MAP` key set equals the `cohort.json` id set.

**Other structures naming the 9 ids** (grep of the owned modules and `exact_match.py`, `bug_hunt_names.py`, `build_tb4.py` and `build_scores.py`):
- **`fetch_livebench.py`:** no other structure names them. `SUPPLEMENTAL_MAP` is empty, and `main()` only reads `COHORT_MAP` and `aa_metrics.json`. Only `COHORT_MAP` needed pruning.
- **`exact_match.TB4_BASE_NAMES`** ("Opus 5.5", "Haiku 5.5", "GPT-6.1 Sol") and **`bug_hunt_names.BUG_HUNT_NAMES`** ("Gemini 4 Carbon", "Haiku 5.5", "Opus 5.5", "Muse Ember"): left alone. They map leaderboard board names to ids, not cohort membership, so the cohort doesn't make them dead. Neither is in the plan's 1.4 lines.
- **`build_tb4.EXACT_ALIAS`:** the 3 departed aliases were already removed by the previous run, and `test_tb4_exact_alias_dropped_departed_ids_and_no_bare_name_fallback` covers that.

I did not touch `cohort.json`, `aa_mapping.json` or `data/`. The `cohort.json` sha256 is unchanged (`ce013b3c…47002`).

## L1: notes
In `research/2026-12-27-refresh/notes/wbs1.4-notes.md` I made these changes:
- **Red figure:** it now says `31 failed, 20 passed`, the verifier's reproducible count. The old `42/9` is labelled pre-rewrite. I did not re-run the red myself, since my attempt to build a HEAD-module copy failed and I deleted it.
- **Prune:** I added the prune record and the M1 red and green evidence.
- **Expected-until-2.2 paragraph:** rewritten. Exactly two tests fail until WBS 2.2 regenerates `data/aa_metrics.json` with the 41 cohort ids:
  - `tests/test_build_tb4.py:64`
  - `tests/test_fetch_livebench.py:633`
- **Set-diff in the note:** after the prune, `COHORT_MAP` (41) minus `aa_metrics` (38) is the 12 new ids. `aa_metrics` minus `COHORT_MAP` is the 9 departed ids. The note says the test would also have failed after 2.2 on the 9 extras without the prune.

## Pytest run
Command: `.venv/bin/python -m pytest tests/test_onboard_5_6.py tests/test_exact_match.py tests/test_fetch_livebench.py tests/test_bug_hunt_plan_pricing.py tests/test_build_tb4.py --tb=no`
Result: `2 failed, 197 passed in 0.69s`.

| Failing test | Cause |
|---|---|
| `tests/test_fetch_livebench.py::test_cohort_map_covers_exactly_the_committed_aa_models` (line 633) | `COHORT_MAP` is the 41-id cohort, but `data/aa_metrics.json` has the old 38 ids. The 12 new ids are extras, and the 9 departed ids are missing from `COHORT_MAP`. |
| `tests/test_build_tb4.py::test_the_live_aliases_name_only_exact_max_effort_rows_of_the_cohort` (line 64) | The new alias ids `claude-opus-5-6`, `claude-sonnet-5-6` and `muse-ember-1-1-xhigh` are not in the old `aa_metrics.json`. |

## Deviations and open questions
- **Deviations:** none. I used `.venv/bin/python` because system `python3` has no pytest.
- **Open question:** the WBS 3 coverage builder tables (`FAMILY` and `AICD_NAME` in the copied `build_coverage.py`) still need the additions listed in the notes. That file belongs to another lane.

<!-- tool calls: {"bash": 16} -->
