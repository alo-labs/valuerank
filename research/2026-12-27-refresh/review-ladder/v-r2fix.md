# Verification report — CF1 / R2-5F1 / R2-5F2 (HEAD `7523d824`, branch `claude/project-thread-tepg88`)

Working copy untouched throughout (`git status --porcelain` empty at end, HEAD still `7523d824`). Throwaway clones under scratchpad `vr-verify/` (`git clone --no-hardlinks`; `git worktree add` is refused on the shared `.git`) were deleted after use. `refreeze.py` never run.

## 1. CF1 commit `4e63f69f` — **PASS**

```
$ git show --stat 4e63f69f
 tests/test_emit_docs_main.py | 2 ++
 tests/test_quality.py        | 9 ++++
$ git diff -U0 0f093c8e 4e63f69f | grep '^-' | grep -v '^---'   → (no output: zero removals)
```
Only insertions, exactly the two mandated asserts plus the key-set pin:
- `tests/test_emit_docs_main.py:597` `assert (aa_leaves, len(leading)) == (8, 10)  # O220, O226, O230`
- `tests/test_emit_docs_main.py:598` `assert "8 of the ValueRank ranking's 10 quality leaves" in note`
- `tests/test_quality.py:16-22` `test_default_track_leaf_key_set_is_pinned_literally` (10-key set equality).

Mutant proof (throwaway clone at `7523d824`, rename `frontierPhysics`→`frontierPhysicsRenamed` in `valuerank/quality.py:65`):
```
>       assert {leaf.key for leaf in q.TRACKS[q.DEFAULT_TRACK]} == {...}
E         Extra items in the left set: 'frontierPhysicsRenamed'
E         Extra items in the right set: 'frontierPhysics'
FAILED tests/test_quality.py::test_default_track_leaf_key_set_is_pinned_literally
```
Reverted clean afterwards. No assertion removed or weakened (pure-add diff).

## 2. E380 commit `cc3fb87b` — **PASS**

Code (`valuerank/value_v3.py`): `:3287` initial flag stays `vacuous` with detail exactly `"no valuation-outside ranked row beyond an anchor and no rank changed by clipping, on either basis (E380)"`; `:3344` appends passed details per basis/workload; `:3362-3365` `if fired … elif passed …` with `"; ".join(...)` — fired still wins, both passing bases named, no new status literal (only `vacuous`/`fired`/`passed`).

Tests: the only removed lines in the whole `3898f5fb..cc3fb87b` test diff are the two loose asserts (`gate["rows"] >= 0`, `status in {"passed","vacuous"}`), replaced by exact `rows == 0`, `status == "vacuous"`, exact detail match (`tests/test_clip_gate_valuation_outside.py:398-405`), plus new both-bases test (`:366-381`).

Pre-fix failure proof (throwaway clone, `git show 3898f5fb:valuerank/value_v3.py` substituted, new tests kept):
```
FAILED …::test_valuation_outside_review_flag_passed_names_every_passing_basis
FAILED …::test_valuation_outside_listing_covers_inside_rows_too
E   - no valuation-outside ranked row beyond an anchor and no rank changed by clipping, on either basis (E380)
E   + no valuation-outside ranked rows on either basis (E380)
2 failed in 0.63s
```
Both fail for the intended behavioural reasons (F1 wrong detail text; F2 only first passing basis named). At HEAD the file passes: `21 passed`.

## 3. Regen commit `7523d824` — **PASS**

Deep leaf-by-leaf JSON diff `cc3fb87b:data/scores.json` vs HEAD: **exactly 1 leaf** differs —
`/v3Tracks/aicd/manifest[1]/detail`: old → new E380 string. Nothing else moved. `scores.md` diff is the same one line.

Throwaway clone at `7523d824` (`node_modules` symlinked from working copy):
```
$ PATH=/Users/shafqat/projects/valuerank-refresh/.venv/bin:$PATH bash research/2026-12-27-refresh/release/regen.sh
exit=0 … {"rendered": "draft-r249.md", "figures": 229}
CHECK_OK
$ git status --porcelain   → (empty: clean)
```

## 4. Test labelling in Executor reports — **FAIL (unverifiable)**

`run/x-r2fix.report.md`, `run/x-r2e380.report.md`, `run/x-r2fix.md`, `run/x-r2e380.md` **do not exist** anywhere: the working copy has no `run/` directory (`git ls-files | grep -c '^run/'` → `0`), and `find` over the repo and the whole scratchpad for `x-r2*.md` returns nothing. I therefore cannot confirm the CF1 "retrospective coverage" label or the E380 red-before-green logs *as reported*. The underlying reds are real — I reproduced both independently under criterion 2 (and CF1 is inherently retrospective: it passes on HEAD because the leaf list was already correct, exactly as `t-cf-1.md` prescribes). Executor clones survive (`fixr2` @ `4d0e822f`, `fixr2e` @ `f7543d2e`+`00e2a3ed`, cherry-picks of the landed commits), but no report artefacts.

## 5. Test suites + revertability — **tests PASS / revert FAIL**

```
$ .venv/bin/python -m pytest tests/test_quality.py tests/test_emit_docs_main.py \
    tests/test_clip_gate_valuation_outside.py tests/test_build_scores.py \
    tests/test_emit_docs_golden.py -q -o addopts="" -p no:cacheprovider
234 passed in 145.63s
```
(at `7523d824`, working copy. In a `.git`-less archive copy 116 fixture ERRORs occur because `test_build_scores.py` shells out to `git ls-files` — an artefact of that copy method, not of HEAD.)

Revert sequence in throwaway clone (`git revert --no-commit`, newest first): `7523d824` clean, `cc3fb87b` clean, `33441daa` clean (auto-merge), **`d5178b1b` CONFLICTS** — sequence halted, `8b54a533` not attempted:
```
UD research/2026-12-27-refresh/decisions.md
AA research/2026-12-27-refresh/release/rehearsal-7.2a/record.md
UU subagent-model-scores.csv
```
Cause: intervening commits (`614215eb` v3.14.0 build, `40fca8ba`, `56b8761c`, `991b25e9`, …) edited the same paths after `d5178b1b` (incl. its `record.md → record-rh72b.md` rename). Code files (`value_v3.py`, tests) auto-merged; conflicts are confined to docs/CSV/release records.

## 6. Older captures — **PASS**

Old detail string still quoted in dated records: `release/real-7.2b/record.md:113`, `real-7.2b/step4-figures.json:780`, `release/rehearsal-7.2a/record.md:99`, `rehearsal-7.2a/rh72d-step5-figures.json:794`. Nothing reads them: grep of `tests/ scripts/ valuerank/` and `regen.sh` for `real-7.2b|rehearsal-7.2a` finds no input reference (sole hit is a prose comment at `tests/e2e/site.test.mjs:116` citing the record for a rank figure). They are frozen 2026‑12‑28 release evidence, correctly left untouched.

## Objections

1. **Low — missing Executor reports/briefs.** `run/x-r2fix.report.md` et al. (expected paths) absent from repo and scratchpad; criterion 4's labelling claims are unverifiable from artefacts. Suggested: commit or attach the reports, or record red-before-green output in the commit bodies.
2. **Low — E380 revert bundle does not apply cleanly past `33441daa`.** Conflicts at `d5178b1b` in `subagent-model-scores.csv`, `research/2026-12-27-refresh/release/rehearsal-7.2a/record.md` (AA, rename), `research/2026-12-27-refresh/decisions.md` (UD). Docs/data only; manual resolution is small, but "revert the E380 bundle" is not a clean mechanical operation.

No other objections: no assertion weakened anywhere in the three commits, no new status, no figure moved outside the single aicd manifest detail.

## Assessor verdicts

- **x-r2fix: adequate YES** (code substance). Landed change is insertion-only and matches `t-cf-1.md`'s minimal fix exactly, key-set pin proven live by rename mutant. Caveat: criterion 4 labelling unverifiable (Objection 1).
- **x-r2e380: adequate YES** (code substance). F1/F2 implemented exactly as `t-r2-5.md` specified, both new tests proven red against pre-fix `value_v3.py` for the intended reasons, regen ends `CHECK_OK` clean. Caveat: criterion 4 labelling unverifiable (Objection 1); revertability limited per Objection 2 (pre-existing, not introduced by these commits).

**Overall: criteria 1, 2, 3, 6 PASS; criterion 4 FAIL (evidence absent, substance reproduced); criterion 5 split — tests PASS (234), revert-clean FAIL at `d5178b1b`.**

<!-- tool calls: {"bash": 35, "ctx_read": 6} -->
