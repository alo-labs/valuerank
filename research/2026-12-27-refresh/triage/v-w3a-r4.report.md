# Verifier report — WBS 3a (coverage + third-party apply), V-loop round 4

Verifier and rung Assessor: Ember 1.1 at Max effort (pinned). Read-only on the repo except
this report. All probes ran in real copies under `/private/tmp/vw3ar4/` (`ci/`, `reg/`;
`find <copy> -type l` = 0 in both; no builder/injection script was run against the live repo).
Live hashes re-checked after all probes: unchanged (builder `4cdb08e5…`, build_coverage
`deb65682…`, injector `6832f9b9…`, and all data/coverage outputs as in Check 4). Contract:
`research/2026-12-27-refresh/PLAN.md` rev 50 item 3a (lines 243-290). Binding prior log
applied: `triage/w3a-cov.report.md`, `triage/v-w3a-r1.report.md`, `triage/t-w3a-r1.md`,
`triage/f-w3a-r1.report.md`, `triage/v-w3a-r2.report.md`, `triage/t-w3a-r2.md` (round 2 NOT
clean: N1 Medium + R2-1 Low), `triage/f-w3a-r2.report.md`; round 3
(`triage/v-w3a-r3.report.md`) was clean. Rejected round-1 objection 1 not re-raised.
Out of scope per brief and not assessed as an objection: `tests/test_build_inputs_manifest_reason.py`
(another lane). Severity = likely harm to a correct v3.14.0 release. Round 2 broke the clean
streak, so this round and the previous must both be clean to close the loop. This round is a
fresh, independent check of the whole 3a deliverable, not only the round-2 fixes.

## Check 1 — N1 and R2-1 fixed exactly as t-w3a-r2.md specifies

**Verdict: PASS. Both objections closed; no material deviation.**

- **Fixture byte-identical to v3.13.0.** `third-party/bughunt/bug_hunt-v3.13.0.json`
  sha256 `658dd57ed0ffcfb10c6250033cb38885a35aba708b947d8c00c116ba2a8dfdc6`, and `cmp`
  against a fresh `git show c69cd76e:data/bug_hunt.json` (stream hash also `658dd57e…dfdc6`)
  reports identical. c69cd76e is tag v3.13.0. Path is exactly the triage's prescribed path.
- **Test uses tmp_path + monkeypatched builder ROOT; no git-history dependency.**
  `tests/test_third_party_20261227.py:105` signature `(builder, tmp_path, monkeypatch)`;
  `:112` asserts the fixture's full sha256; `:113-115` mkdirs `tmp_path/data`, copies the
  fixture there (`hashlib`/`shutil` imports, no `subprocess` anywhere) and
  `monkeypatch.setattr(builder, "ROOT", tmp_path)`; `:116` calls
  `builder.bug_hunt_document()`; `:118` builds `previous` from the pinned fixture.
  Triage substance verbatim (named constants `BUG_HUNT_V3_13_0`/`_SHA256` at `:24-25` and
  `shutil.copyfile` instead of `shutil.copy` are immaterial). `bug_hunt_document()` reads
  prior input only from `ROOT/data/bug_hunt.json` (builder `:81`; `COHORT`/`COVERAGE` load
  from `HERE` at import, `:40-41`), so repointing `ROOT` affects nothing else — confirmed
  empirically in Checks 2-3.
- **`len(fresh_ids) == 12` kept** (`:136`). Independently recomputed vs the fixture on the
  live build: exactly 12 fresh matched records (`muse-ember-1-1-high/-xhigh`,
  `gpt-6.3-astra-low`, nine claude-opus/sonnet-5-6), 0 fresh-note Dec-17 violations,
  8 carried records keep their December note verbatim per the plan rule.
- **Builder source unchanged.** `build_third_party.py` sha256
  `4cdb08e5f1cee8fdc389c9b4e884add907648dbeab068e1d61ab0d148ea358a0` (identical before and
  after all probes); fresh-note lines `:108/:110` still derive from `bug["readAt"][:10]`
  and `BUG_COMMIT[:7]`; no `436b2f3` anywhere in the builder.

## Check 2 — CI compatibility (single-commit copy, no git history)

**Verdict: PASS.** Rsync'd the worktree (excluding `.git`, `.venv`, `node_modules`) to a
real copy at `/private/tmp/vw3ar4/ci/` (0 symlinks), then `git init` + `git add -A` + one
commit (`b81f576`, `git rev-list --count HEAD` = 1, so `c69cd76e` does not exist there —
the depth-1 condition; `.github/workflows/ci.yml:22` `actions/checkout@v4` has no
`fetch-depth`). Ran the prescribed interpreter and both 3a lane files:

`/Users/shafqat/projects/valuerank-refresh/.venv/bin/python -m pytest -q tests/test_third_party_20261227.py tests/test_coverage_20261227.py`

→ **15 passed** (5 third-party + 10 coverage by collect-only), exit 0. The live repo run
of the same two files also gives 15 passed. This is the exact condition under which the
round-2 test failed (`CalledProcessError … invalid object name 'c69cd76e'`).

## Check 3 — mutation in the copy must fail

**Verdict: PASS (red, then reverted green).** In `/private/tmp/vw3ar4/ci/` I mutated both
fresh-note lines (`build_third_party.py:108` and `:110`) to write the literal
`read 2026-12-17 at 436b2f3`. The copy's `data/bug_hunt.json` is the post-build live file
(sha256 `08ae68ff…bfa4`) — the state under which R2-1 said the old test stayed green.
The fresh-note test **FAILED** (exit 1) at `tests/test_third_party_20261227.py:134`:
`AssertionError: ('muse-ember-1-1-high', 'Owner-published mean of 5, read 2026-12-17 at 436b2f3 (E206 …)')`.
This proves the fresh branch is exercised regardless of disk state. Reverted from a saved
copy: `cmp` identical to the live builder (sha256 `4cdb08e5…` restored), both lane files
green again (15 passed).

## Check 4 — regression: double rebuild byte-identical to live; contract points unchanged

**Verdict: PASS.** In a second real copy (`/private/tmp/vw3ar4/reg/`, 0 symlinks) I ran
twice in full: `PYTHONPATH=. …/third-party/e4b/build_third_party.py`, then
`python3 -I …/coverage/build_coverage.py`, then `python3 -I …/coverage/inject_web_candidates.py`
(**no argument**; reported `{"injected": 1535, "resultsFile": "<copy>/…/web-search-results-2026-12-27.json"}`
both runs, proving the committed-results default resolves inside the copy), then
`apply_leaf_evidence.py` (0 added / 0 replaced / 119 kept-identical, needed for
`leaf_evidence.json`). All hashes byte-identical across run 1, run 2, and live:

| File | sha256 (all three) |
|---|---|
| `data/bug_hunt.json` | `08ae68ffbf6b3619e93ab1392a432cd0a2e703e5138d5d4da02053f8c663bfa4` |
| `data/bug_hunt_scoreboard.json` | `3305c1445cb81fb283a6ddefb1b4afde6f164ec96c2765b11e667eab05e48b45` |
| `data/livebench.json` | `e9d9f6a25488673a450dda400df9f12bb28b4146079240e03969d8ed63a1ce52` |
| `data/swe_tracks.json` | `8cca58a5e2c9c9636ece898d4df771348c2a077c3eef4a7a9338a878b2fffac6` |
| `data/leaf_evidence.json` | `2389282e81649dd6a4861cea37297ac92ca31b9657ae5293789187cb36e45adf` |
| `coverage/leaf-searches.json` | `e2e6ca8f1d0a4be525194835e0ed93e22023e45a11d07bcdc55898396cf9b7af` |

(`coverage/coverage-2026-12-27.json` `e95c7cfb…7769e` and the results file `945f40bf…c2c1`
also identical, though not required.) `verify_coverage.py` in the regression copy: ALL PASS,
including `check_leaf_searches` at 2026-12-27 and planned cutoff 2026-12-31.

Sampled 3a contract points recomputed independently on the rebuilt/live outputs: Bug Hunt
maxima over the 191 scoreboard rows planted **64.7** / unplanted **149** (sum 213.7);
`bug_hunt.json` 41 models, **39 matched**, 12 fresh vs the pin; `completeByRanking`
**20 / 5 / 10** (ValueRank `common` / Frontier Leaders `max` / AICD `aicd`); board counts
bug-hunt 39/2, vulcan 25/16, livebench 7/34, aicd 24/17, argo 30/11, tbench-4 9/32 (exact/absent, 0 plausible); Dec-17 ban intact (below).

## Full 3a contract re-check (fresh, PLAN lines 243-290)

**Verdict: PASS on every item sampled; nothing has regressed since round 3.**

- **Cohort and pointers.** `aa/cohort.json` sha256 `ce013b3c…e47002` (the 1.2b literal,
  asserted in `build_coverage.py:38-44` before the build), 41 configs (17/11/13); never
  regenerated. Copied builders point `COV_REL`/`COVERAGE`/`COHORT` at the 2026-12-27
  files; `BUG_COMMIT` is the full f74fd0b SHA
  (`f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb`, matching `bughunt/ls-remote.txt` HEAD).
  Provenance stamps in built outputs use it: scoreboard `sourceCommit`/`sourceUrl`,
  `capturedAt 2026-12-26T23:21:47Z`, `sourceUpdated 2026-12-25`, scoreboard `sha256`
  equals the pinned `benchmark.json` file hash; `bug_hunt.json` `sourceCommit`, sources
  URLs likewise. All five `*_READ_AT` constants match their capture `readAt.txt` files
  (test-enforced, passing): board `2026-12-26T23:21:47Z`, LiveBench `…23:21:45Z`,
  Vulcan `…23:21:50Z`, AICD `…23:22:18Z`, Argo `…23:22:10Z`.
- **tbench.** `build_coverage.py:499-500` reads only `tbench-scrape-2026-12-26.json`
  with `startswith("2026-12-26")`; no 4.0 scrape read remains. Built tbench fields state
  63 rendered rows, 4.0 URL serves 4.1 (`versionsOffered["4.0"]` wording), `sourceUrl`
  and `basis` rewritten for this capture, `rowChangesVsPayload` 63 vs 76.
- **Source dates/wording** (built `data/swe_tracks.json`): AICD `2026-12-26` parsed from
  capture "December 26th, 2026"; Argo `2026-12-22` with chunk `B622PqOf.js` and instant
  `2026-12-22T12:02:23+00:00`; Vulcan `2026-12-15` from `vulcan/capture.json
  boardUpdated` (builder reads the capture, no hard-coded literal — test-enforced),
  "was archived on 2026-12-05" as a dated past event; LiveBench `2026-11-06`
  (release 20261106), re-read 2026-12-26, Last-Modified `Tue, 22 Dec 2026 20:53:18 GMT`
  read from this capture's headers file, no "edited in place"/"five models" wording.
  Banned-literal scan (the PLAN list) over every source `metric`/`updatedBasis`: no hits.
- **E376** sentence present in both branches (e4b AICD metric `:243` and coverage
  `computationNewBoardWeights` `:377`): "the board's sixth project column ('Bug Fixing
  Test' at this capture, 'Bug Finding Test' on 2026-12-17) and the consistency penalty
  are excluded (O236)"; no O215 reason retained.
- **Field tables.** `FRACTION_FIELDS`/`AA_LEAF_KEYS`/all three `TRACKS` carry
  `frontierPhysics` (`frontierphysics`), no `critpt`, and no `frontierCode20` /
  `automationBenchPartialScore` / `critptAgenticHard` spellings (grep + passing test).
- **AA-leaf search path.** The five E370 stubs miss all 8 AA leaves each; each missing
  pair has a board-shaped search (sources naming stub page + re-read date, notes,
  `openWeb` with queries, every candidate resolved, `register` only for a publisher in
  `sourceRegistry[leaf]` — in fact 0 registers in the built `leaf-searches.json`).
  119 searches total = exactly the union-missing pairs; `check_leaf_searches` passes at
  2026-12-27 and at planned cutoff 2026-12-31 (also via `verify_coverage.py`).
- **Fresh Bug Hunt notes.** Builder derives date/commit from `bug["readAt"][:10]` /
  `BUG_COMMIT[:7]` (`:108/:110`); test asserts no fresh note contains `2026-12-17` /
  `436b2f3` and carried notes are kept verbatim — closing R2-1 (Check 3 mutation).
- **Blank sixth AICD column.** 4 of 87 capture rows blank (incl. cohort
  `gpt-6.2-astra-high`/`-medium`): cells `exact`, `diagnostics.bug = None`, values
  89.47/88.79 (the 80-point sums scaled); a blank in any O236 column still raises
  (test-enforced). No `436b2f3` in either builder; the only `2026-12-17` strings in
  either builder are the two mandated E376 mentions (`e4b:243`, `coverage:377`) — no
  Dec-17 path/instant/commit writes. Dec-17 strings in built outputs are E376 wording,
  capture row `tested` dates, non-matching-row notes, or the 8 carried Bug Hunt notes,
  none of them a fresh read instant.

## Check 5 — scan of every 3a-owned test for other git-history dependencies

**Verdict: PASS; none found.** Searched both 3a-owned test files
(`tests/test_third_party_20261227.py`, `tests/test_coverage_20261227.py`) and the three
3a scripts (`build_third_party.py`, `build_coverage.py`, `inject_web_candidates.py`, plus
`apply_leaf_evidence.py`/`verify_coverage.py`) for `subprocess`, `check_output`, `Popen`,
`os.system`, `git show`, `git log`, `rev-parse`, bare `git` execution. The single hit in
any of them is comment text at `test_third_party_20261227.py:24` ("# byte copy of
`git show c69cd76e:…`" provenance note) — no command is constructed or run. The empirical
proof agrees: both files pass in the single-commit copy (Check 2), where no older commit
exists. Adjacent non-3a files (`test_tb4_20261227.py` 3c, `test_plan_registry_20261227.py`
4.3, `test_e4b_aicd.py` December lane) were only noted for ownership and contain no git
use either; per brief, `tests/test_build_inputs_manifest_reason.py` is out of scope and
was not raised.

## Fixer run (f-w3a-r2) adequacy — score 5/5

Independently re-assessed, not carried over from round 3. The fixer implemented
`t-w3a-r2.md`'s one-change fix exactly: fixture at the prescribed path with
`cmp`-verified byte-identity and full sha256, `tmp_path` +
`monkeypatch.setattr(builder, "ROOT", tmp_path)` rewrite, `len(fresh_ids) == 12` kept,
builder untouched. His evidence reproduces point for point in my fresh probes: the old
test's history-free failure honestly labelled retrospective (the pin file itself is new),
5 passed live and in the one-commit scratch copy, and the mutation red at the same assert
(`:134`, same failing `muse-ember-1-1-high` note) from the post-build disk state that
defeated the round-2 test. Acceptance greps re-verify today modulo the one harmless
comment mention in Check 5. He correctly left the out-of-scope manifest-test flag for
the Orchestrator without touching another lane's files. Only immaterial deviations:
named module constants instead of the triage's inline `PIN`, and `shutil.copyfile`
instead of `shutil.copy`. Nothing in his report was found inaccurate.

## Objections summary

| # | Objection | Severity |
|---|---|---|
| — | None. No Critical, High, Medium or Low objections. | — |

N1 (Medium) remains closed: the test no longer shells out to git history, the pinned
fixture is byte-identical to `c69cd76e:data/bug_hunt.json`, and both lane files pass
(15/15) in a single-commit, depth-1-equivalent copy. R2-1 (Low) remains closed: the
prescribed Dec-17 mutation reds from the post-build state (Check 3). The full 3a
deliverable re-checks clean — double rebuild byte-identical across runs and to live,
contract points (64.7/149, 39/41 matched, 20/5/10, source wordings/dates, cohort and
commit provenance, field tables, AA-leaf searches, blank-sixth rule) unchanged, Dec-17
ban intact, no other git-history dependency in any 3a-owned test. Round-1 rejected
objection 1 was not re-raised; the out-of-scope manifest test was not assessed. This
round is clean — the second consecutive clean round, closing the loop.

Bottom line: PASS
