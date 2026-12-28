# Verdict: **PASS**

Both prior objections are resolved. The only remaining failures in the targeted run are the two expected-until-WBS-2.2 failures, each caused by `data/aa_metrics.json` still holding the old 38-id cohort. One residual Low editorial ambiguity in the notes (below) does not affect any acceptance criterion.

## Checks

**1. `COHORT_MAP` keys == the 41 cohort ids — PASS**
```
$ PYTHONPATH=. python3 -c "…set(COHORT_MAP) vs cohort.json ids…"
cohort len 41 unique 41
COHORT_MAP len 41
COHORT_MAP - cohort: []
cohort - COHORT_MAP: []
equal: True
all None? True
```
Also reproduced with `.venv/bin/python -I` (path inserted): `[] / [] / True 41 41`. The `git diff HEAD` hunk for `valuerank/fetch_livebench.py` is the single `COHORT_MAP` block (@@ -53,16 +53,23): the 9 departed ids deleted (with an explanatory comment), the 12 new ids added as `None`, nothing else.

**2. M1 red/green evidence is real — PASS**
- Green re-run: `.venv/bin/python -m pytest tests/test_onboard_5_6.py::test_livebench_cohort_map_keys_equal_the_cohort_json_id_set -v` → `1 passed`; whole file → `52 passed`.
- Test reads the id set from `aa/cohort.json` (tests/test_onboard_5_6.py:192–197, no hard-coded literals).
- Red reproduced without touching the repo (reverting is forbidden): HEAD `COHORT_MAP` (38 ids, via `git show HEAD:` + AST) ∪ the 12 new ids gives extras vs cohort41 = exactly `['claude-haiku-5-5','claude-haiku-5-5-low','claude-haiku-5-5-medium','claude-opus-5-5','gemini-4-carbon','gpt-6-luna-xhigh','gpt-6.1-sol-medium','muse-ember','muse-ember-xhigh']`, missing = `[]` — matching the notes' recorded red (`1 failed`, extras = the 9, none missing). The fixer's own report honestly notes pytest truncated the extras list.

**3. Five-file pytest — PASS (exactly the 2 expected failures)**
```
$ .venv/bin/python -m pytest tests/test_onboard_5_6.py tests/test_exact_match.py tests/test_fetch_livebench.py tests/test_bug_hunt_plan_pricing.py tests/test_build_tb4.py --tb=no
2 failed, 197 passed in 0.71s
FAILED tests/test_fetch_livebench.py::test_cohort_map_covers_exactly_the_committed_aa_models
FAILED tests/test_build_tb4.py::test_the_live_aliases_name_only_exact_max_effort_rows_of_the_cohort
```
- `tests/test_fetch_livebench.py:633`: direct set diff — `COHORT_MAP − aa_metrics` = the 12 new ids exactly; `aa_metrics (38) − COHORT_MAP` = the 9 departed. Passes once 2.2 makes `aa_metrics` the 41 cohort ids, since `COHORT_MAP` now equals cohort41.
- `tests/test_build_tb4.py:64`: assertion message lists extras `{'claude-sonnet-5-6','claude-opus-5-6','muse-ember-1-1-xhigh'}` — verified directly as `EXACT_ALIAS.values() − aa_metrics models`, a 3-subset of the 12 new ids. Clears when `aa_metrics` holds the new cohort.

**4. L1 note corrections — PASS**
- `notes/wbs1.4-notes.md:115–117`: headline now reads "**31 failed, 20 passed**" (attributed to the verifier's HEAD-module run) and the old `42 failed, 9 passed` is explicitly labelled pre-rewrite/not reproducible.
- Expected-until-2.2 paragraph (line 181: "Exactly these two tests fail until WBS 2.2…") matches the observed run above exactly, including both set-diffs and the note that without the prune the fetch test would still fail after 2.2.

**5. Hashes and untouched inputs — PASS**
```
$ shasum -a 256 research/2026-12-27-refresh/aa/cohort.json
ce013b3cdbefe2ca8d6703948bb371e30fcb28f4f7160e240fe592c430e47002
$ git diff HEAD -- research/…/aa/cohort.json research/…/aa/aa_mapping.json data/aa_mapping.json data/aa_metrics.json
(empty)
```
`git status` shows no change to `aa_mapping.json` (proposal or data) or `data/aa_metrics.json`. The modified `data/cognition_frontiercode.json`, `data/leaf_evidence.json`, `data/price_records.json` carry parallel-lane timestamps (18:45) and are outside this lane's owned files — not attributable to the fixer.

**6. Fixer scope — PASS**
Fixer owned only `fetch_livebench.py`, `tests/test_onboard_5_6.py`, `notes/wbs1.4-notes.md` (all mtime 18:43, clustered). In `fetch_livebench.py` the 9 ids survive only in the prune comment; `SUPPLEMENTAL_MAP` is still empty and no other symbol changed. Leftover board-name→id entries in `exact_match.TB4_BASE_NAMES`/`bug_hunt_names.BUG_HUNT_NAMES` were left alone with a stated reason (historical board rows, not cohort lists) — within the fixer's discretion and outside nothing. Nothing outside PLAN WBS 1.4 scope was changed by the fixer.

## Objections

- **M1 (was Medium) — Resolved.** Evidence: checks 1–3 above. No fix needed.
- **L1 (was Low) — Resolved.** Evidence: check 4 — 31/20 labelled, expected-until-2.2 paragraph true against the reproduced run.
- **Residual Low (editorial, non-blocking):** notes line 121 still says "The 9 passes were the negative sibling tests," which strictly describes only the pre-rewrite 42/9 run mentioned immediately above, not the corrected 20-pass run. Exact fix: prefix it with "In the pre-rewrite run," (or delete the sentence). This does not affect L1's acceptance criteria (labelled 31/20 headline; accurate expected-until-2.2 paragraph), hence PASS rather than FAIL.

<!-- tool calls: {"ctx_read": 8, "bash": 14} -->
