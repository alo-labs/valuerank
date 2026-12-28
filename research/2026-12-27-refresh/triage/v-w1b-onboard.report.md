# Verdict: **FAIL**

Report written (only file written; no repo file touched): `/Users/shafqat/projects/valuerank-lanes/run/w1b-onboard.verify.md`

All plan-listed 1.4 edits are present and correct — the FAIL is on the executor's expected-until-2.2 claim for one test, plus a stale red count.

## Objections

**M1 — Medium. `COHORT_MAP` still carries 9 departed ids; notes claim the LiveBench test "must pass once WBS 2.2 applies `aa_mapping.json`" is false.**
- Evidence: `git diff HEAD -- valuerank/fetch_livebench.py` adds the 12 new ids as `None`, removes nothing. Verifier set-diff vs `aa/cohort.json` (41 ids, itself id-set-equal to the proposal `aa_mapping.json`):
  ```
  departed in COHORT_MAP: {'gemini-4-carbon': None, 'muse-ember-xhigh': None, 'claude-opus-5-5': None}
  COHORT_MAP size 50; aa_metrics size 38
  COHORT_MAP - cohort41 = ['claude-haiku-5-5','claude-haiku-5-5-low','claude-haiku-5-5-medium','claude-opus-5-5','gemini-4-carbon','gpt-6-luna-xhigh','gpt-6.1-sol-medium','muse-ember','muse-ember-xhigh']
  cohort41 - COHORT_MAP = []
  ```
  At HEAD, `COHORT_MAP` (38) == `aa_metrics` (38); after 2.2, `tests/test_fetch_livebench.py:633` (`set(COHORT_MAP)==set(aa_document["models"])`) still fails on those 9 extras. No lane owns the prune.
- Fix: in `fetch_livebench.py` `COHORT_MAP`, delete the 9 strings above (leaving exactly cohort41); amend the expected-until-2.2 paragraph in `notes/wbs1.4-notes.md`. Recheck: both set-diffs vs cohort empty.

**L1 — Low. Reported red `42 failed, 9 passed` is not reproducible from the final test file.**
- Evidence: HEAD package run gives `31 failed, 20 passed` (note: a plain `PYTHONPATH` run falsely passes 51/51 because `pyproject.toml` sets `pythonpath=["."]` — the real red run copied the test + HEAD modules to `/private/tmp/w1b-red2` and used `-o pythonpath=/private/tmp/w1b-red2`). Failure classes match the report (`assert () == ('claude-opus-5-6', …)`, `KeyError: 'GPT-6.3 Astra (low)'`, departed ids present); notes disclose mid-development test rewrites, but the report line was never updated.
- Fix: correct the red figures in report/notes to 31/20, or label 42/9 as pre-rewrite.

## Checks that pass (evidence in report)

1. **Plan-line match (PLAN.md:162-170):** all 3 `EXACT_ALIAS` removals, all 3 additions (`Opus 5.6 (max)`→`claude-opus-5-6`, `Sonnet 5.6 (max)`→`claude-sonnet-5-6`, `Muse Ember 1.1 (xhigh)`→`muse-ember-1-1-xhigh`), E4a comment update, and the exact `TB4_BASE_NAMES` tuples (`Muse Ember 1.1` triple; Opus 5.6 5-tuple; Sonnet 5.6 4-tuple, order included) are present, nothing beyond it in those modules. Extra within-scope additions (Bug Hunt names, LiveBench `None`s, provider keys) are board-verified against `third-party/new-rows.md`; `matchedN` deferral and the WBS-3 builder open question match the plan. E371 (PLAN.md:98) is a WBS-4 item, not referenced by 1.4, correctly untouched.
2. **5-file pytest:** exactly 2 failures — `test_fetch_livebench.py:633` and `test_build_tb4.py:64` — each inspected: extras are exactly the 12 new ids / the 3 new alias ids, caused solely by `data/aa_metrics.json` still holding the old 38-id cohort. `test_build_tb4.py` is unmodified vs HEAD (not weakened).
3. **Red confirmed** vs HEAD modules (above), behavioural, not import/syntax.
4. **Hashes:** `cohort.json` sha256 = `ce013b3c…47002` ✓; `aa_mapping.json` (proposal), `cohort.json`, `data/aa_mapping.json` unchanged (`git diff`/`status` empty); proposal mechanically verified (all 12 displayName/urls = cohort).
5. **`build_scores.py`:** 29 insertions / 0 deletions — `DEVELOPER`/`SHORT` additive only (12 new + `Muse Ember 1.1 (max)`, per cohort displayName; `Claude `-dropping in `SHORT` follows the 5.5 precedent at `build_scores.py:176`).
6. **Provider keys:** all 12 displayNames == `aa_mapping.json` `displayName`; Anthropic ×9, Meta ×2, OpenAI ×1 ✓.
7. **No bare-name effort assignment (O135/O66):** all 12 new ids → `None` in `COHORT_MAP`; `EFFORT_EQUIVALENTS` untouched ✓.

<!-- tool calls: {"ctx_read": 4, "bash": 26} -->
