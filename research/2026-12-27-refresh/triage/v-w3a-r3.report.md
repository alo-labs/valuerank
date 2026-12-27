# Verifier report — WBS 3a (coverage + third-party apply), V-loop round 3

Verifier and rung Assessor: Ember 1.1 at Max effort (pinned). Read-only on the repo except
this report. All probes ran in real copies under `/private/tmp/vw3ar3/` (`ci/`, `reg/`;
`find <copy> -type l` = 0 in both; no builder/injection script was run against the live repo).
Live hashes re-checked after all probes: unchanged (builder `4cdb08e5…`, all seven data/coverage
outputs and the fixture/test hashes as in Check 4 / Check 1). Contract:
`research/2026-12-27-refresh/PLAN.md` rev 50 item 3a (lines 243-290). Binding prior log applied:
`triage/w3a-cov.report.md`, `triage/v-w3a-r1.report.md`, `triage/t-w3a-r1.md`,
`triage/f-w3a-r1.report.md`, `triage/v-w3a-r2.report.md`, `triage/t-w3a-r2.md` (round 2 NOT
clean: N1 Medium + R2-1 Low), `triage/f-w3a-r2.report.md`. Rejected round-1 objection 1 not
re-raised. Out of scope per brief and not assessed as an objection:
`tests/test_build_inputs_manifest_reason.py` (another lane). Severity = likely harm to a
correct v3.14.0 release. Round 2 broke the clean streak, so this round and the next must
both be clean to close the loop.

## Check 1 — N1 and R2-1 fixed exactly as t-w3a-r2.md specifies

**Verdict: PASS. Both objections closed; no deviation that matters.**

- **Fixture byte-identical to v3.13.0.** `third-party/bughunt/bug_hunt-v3.13.0.json`
  sha256 `658dd57ed0ffcfb10c6250033cb38885a35aba708b947d8c00c116ba2a8dfdc6`, and `cmp`
  against a fresh `git show c69cd76e:data/bug_hunt.json` (hash of that stream also
  `658dd57e…dfdc6`) reports identical. c69cd76e is tag v3.13.0
  ("ValueRank v3.13.0: admit Muse Ember 1.1…"). Path is exactly the triage's
  `TP / "bughunt/bug_hunt-v3.13.0.json"`.
- **Test uses tmp_path + monkeypatched builder ROOT, no git-history dependency.**
  `tests/test_third_party_20261227.py:105` signature is
  `(builder, tmp_path, monkeypatch)`; `:112` asserts the fixture's full sha256;
  `:113-115` mkdirs `tmp_path/data`, copies the fixture there with `shutil.copyfile`
  (imports are now `hashlib`/`shutil`, `:10/:12`; no `subprocess` import anywhere) and
  `monkeypatch.setattr(builder, "ROOT", tmp_path)`; `:116` calls
  `builder.bug_hunt_document()`; `:118` builds `previous` from the pinned fixture.
  This is the triage snippet verbatim in substance (named constants
  `BUG_HUNT_V3_13_0`/`BUG_HUNT_V3_13_0_SHA256` at `:24-25` instead of an inline `PIN` —
  immaterial). `bug_hunt_document()` reads only `ROOT/data/bug_hunt.json` from `ROOT`
  (builder `:81`; `COHORT`/`COVERAGE` load from `HERE` at import, `:40-41`), so moving
  `ROOT` affects nothing else — confirmed by the test running in the history-free copy
  (Check 2) and by the mutation (Check 3).
- **`len(fresh_ids) == 12` kept** (`:136`), with the fresh/carried classification against
  the pinned baseline. Independently recomputed vs the fixture on the live build:
  exactly 12 fresh matched records (`muse-ember-1-1-high/-xhigh`, `gpt-6.3-astra-low`,
  nine claude-opus/sonnet-5-6), 0 fresh-note Dec-17 violations, 8 carried records keep
  their December note per the plan rule.
- **Builder source unchanged.** `build_third_party.py` sha256
  `4cdb08e5f1cee8fdc389c9b4e884add907648dbeab068e1d61ab0d148ea358a0` (identical before and
  after all probes); fresh-note lines `:108/:110` still derive from
  `bug["readAt"][:10]` and `BUG_COMMIT[:7]`; no `436b2f3` anywhere in the builder.
  The fixer’s scratch-only mutation + revert (`cmp` identical afterwards) is consistent
  with this; I re-derived the same result independently (Check 3).

## Check 2 — CI compatibility (single-commit copy, no git history)

**Verdict: PASS.** Rsync'd the worktree (excluding `.git`, `.venv`, `node_modules`) to a
real copy at `/private/tmp/vw3ar3/ci/` (0 symlinks), then `git init` + `git add -A` +
one commit (`d6942a1`, `git rev-list --count HEAD` = 1, so `c69cd76e` does not exist in
that repo — the depth-1 condition; `.github/workflows/ci.yml:22` has no `fetch-depth`).
Ran with the prescribed interpreter:

`/Users/shafqat/projects/valuerank-refresh/.venv/bin/python -m pytest -q tests/test_third_party_20261227.py tests/test_coverage_20261227.py`

→ **15 passed** (collect-only: 5 third-party + 10 coverage), exit 0. This is precisely
the command the round-2 test failed under (triage reproduction:
`CalledProcessError … fatal: invalid object name 'c69cd76e'`); it now passes with no
history present. The live repo run of the same two files also gives 15 passed.

## Check 3 — mutation in the copy must fail

**Verdict: PASS (red, then reverted green).** In `/private/tmp/vw3ar3/ci/` I mutated both
fresh-note lines of the builder (`:108` and `:110`) to write the literal
`read 2026-12-17 at 436b2f3` (the brief's prescribed defect). The copy's
`data/bug_hunt.json` is the post-build live file (sha256 `08ae68ff…bfa4`) — the exact
disk state under which R2-1 said the old test stayed green. The fresh-note test now
**FAILED** (exit 1) at `tests/test_third_party_20261227.py:134`:
`AssertionError: ('muse-ember-1-1-high', 'Owner-published mean of 5, read 2026-12-17 at 436b2f3 (E206 …)')`.
This proves the fresh branch is exercised regardless of disk state (R2-1 closed), not
merely that the baseline count is guarded. Reverted from a saved copy:
`cmp` identical to the live builder, test green again.

## Check 4 — regression: double rebuild byte-identical to live; contract points unchanged

**Verdict: PASS.** In a second real copy (`/private/tmp/vw3ar3/reg/`, 0 symlinks) I ran
twice in full: `PYTHONPATH=. …/third-party/e4b/build_third_party.py`, then
`python3 -I …/coverage/build_coverage.py`, then `python3 -I …/coverage/inject_web_candidates.py`
(**no argument**; reported `{"injected": 1535, "resultsFile": "<copy>/…/web-search-results-2026-12-27.json"}`
both runs, proving the committed-results default resolves inside the copy), then
`apply_leaf_evidence.py` (0 added / 0 replaced / 119 kept-identical, needed for
`leaf_evidence.json`). All seven hashes are byte-identical across run 1, run 2, and the
live files:

| File | sha256 (all three) |
|---|---|
| `data/bug_hunt.json` | `08ae68ffbf6b3619e93ab1392a432cd0a2e703e5138d5d4da02053f8c663bfa4` |
| `data/bug_hunt_scoreboard.json` | `3305c1445cb81fb283a6ddefb1b4afde6f164ec96c2765b11e667eab05e48b45` |
| `data/livebench.json` | `e9d9f6a25488673a450dda400df9f12bb28b4146079240e03969d8ed63a1ce52` |
| `data/swe_tracks.json` | `8cca58a5e2c9c9636ece898d4df771348c2a077c3eef4a7a9338a878b2fffac6` |
| `data/leaf_evidence.json` | `2389282e81649dd6a4861cea37297ac92ca31b9657ae5293789187cb36e45adf` |
| `coverage/coverage-2026-12-27.json` | `e95c7cfbe969e85bbbdf648290427d4cdd30c9879ee71500be4558d76927769e` |
| `coverage/leaf-searches.json` | `e2e6ca8f1d0a4be525194835e0ed93e22023e45a11d07bcdc55898396cf9b7af` |

Sampled 3a contract points recomputed independently on the rebuilt/live outputs:
Bug Hunt maxima over the 191 scoreboard rows are planted **64.7** / unplanted **149**
(sum 213.7); `bug_hunt.json` 41 models, **39 matched**, 12 fresh vs the pin;
`completeByRanking` membership **20 / 5 / 10** (ValueRank `common` / Frontier Leaders
`max` / AICD `aicd`); Dec-17 ban intact — the only `2026-12-17` strings in either builder
are the two mandated E376 dated mentions, no `436b2f3` in either builder, 0 fresh-note
violations (the 8 notes still naming Dec-17 are carried records kept verbatim per the
plan rule). `verify_coverage.py` in the regression copy: ALL PASS (including
`check_leaf_searches` at 2026-12-27 and planned cutoff 2026-12-31).

## Check 5 — scan of every 3a-owned test for other git-history dependencies

**Verdict: PASS; none found.** Searched both 3a-owned test files
(`tests/test_third_party_20261227.py`, `tests/test_coverage_20261227.py`) for
`subprocess`, `check_output`, `Popen`, `os.system`, `git show`, `git log`, `rev-parse`,
and bare `git` execution. The only two hits in either file are comment text in
`test_third_party_20261227.py` (`:24` "# byte copy of `git show c69cd76e:…`" provenance
note and `:108` "# no git history needed…") — no command is ever constructed or run.
`test_coverage_20261227.py` has zero hits. The builders/injector themselves contain no
`subprocess`/`git show` either. The empirical proof agrees: both files pass in the
single-commit copy (Check 2), where no older commit exists. Adjacent files that mention
the builders are not 3a-owned (`test_tb4_20261227.py` is 3c, `test_plan_registry_20261227.py`
is 4.3, `test_e4b_aicd.py` is the December lane and has no git use); per brief,
`tests/test_build_inputs_manifest_reason.py` is out of scope and was not raised.

## Fixer run (f-w3a-r2) adequacy — score 5/5

The fixer implemented `t-w3a-r2.md`'s one-change fix exactly: fixture at the prescribed
path with `cmp`-verified byte-identity and full sha256, `tmp_path` +
`monkeypatch.setattr(builder, "ROOT", tmp_path)` test rewrite, `len(fresh_ids) == 12`
kept, builder untouched (scratch-only mutation, reverted `cmp`-identical). His evidence
matches my independent reproduction point for point: the old test's history-free failure
(`CalledProcessError … invalid object name 'c69cd76e'`, honestly labelled retrospective
since the pin file itself is new), 5 passed live and in the one-commit scratch copy,
and the mutation red at the same assert (`:134`, same failing note) run against the
post-build disk state that defeated the round-2 test. Acceptance greps (no
`git", "show`, no `subprocess` references) re-verify today modulo the two harmless
comment mentions noted in Check 5. He correctly left the out-of-scope manifest-test
flag for the Orchestrator without touching another lane's files. Only immaterial
deviations: named module constants instead of the triage's inline `PIN`, and
`shutil.copyfile` instead of `shutil.copy`. Nothing in his report was found inaccurate.

## Objections summary

| # | Objection | Severity |
|---|---|---|
| — | None. No Critical, High, Medium or Low objections. | — |

N1 (Medium) is closed: the test no longer shells out to git history, the pinned fixture
is byte-identical to `c69cd76e:data/bug_hunt.json`, and both lane files pass (15/15) in
a single-commit, depth-1-equivalent copy. R2-1 (Low) is closed: with the builder
monkeypatched to a tmp tree holding the v3.13.0 previous-input, the fresh-note branch
runs whatever `data/bug_hunt.json` holds on disk, and the prescribed Dec-17 mutation
reds from the post-build state (Check 3). Builder source is unchanged; the double
rebuild in a real copy is byte-identical across runs and to the live files, with the
sampled contract points (64.7/149, 39/41 matched, 20/5/10, Dec-17 ban) unchanged.
Round-1 rejected objection 1 was not re-raised; the out-of-scope manifest test was not
assessed. This round is clean (first of the two consecutive clean rounds required).

Bottom line: PASS
