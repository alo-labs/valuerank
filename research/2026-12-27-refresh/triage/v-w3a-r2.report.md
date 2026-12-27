# Verifier report — WBS 3a (coverage + third-party apply), V-loop round 2

Verifier and rung Assessor: Ember 1.1 at Max effort (pinned). Read-only on the repo except
this report. All probes ran in real copies under `/private/tmp/vw3ar2/` (no symlinks into or
out of the repo — `find copy -type l` = 0; no builder/injection script was run against the
live repo). Live hashes re-checked after all probes: unchanged (below).
Contract: `research/2026-12-27-refresh/PLAN.md` rev 50 item 3a (lines 243-290). Binding prior
log applied: `triage/w3a-cov.report.md`, `triage/v-w3a-r1.report.md`,
`triage/t-w3a-r1.md` (round 1 clean; Lows 2-6 accepted with minimal fixes),
`triage/f-w3a-r1.report.md` + `.summary.md`. Rejected round-1 objection 1 is not re-raised.
Severity = likely harm to a correct v3.14.0 release.

## Check 1 — fixes 2-6 landed as specified; deviations acceptable

**Verdict: PASS for all five fixes; one new Low on fix 4's residual guard (R2-1, below).**

- **Fix 2 (Vulcan `updated` from capture) — landed.** `build_third_party.py:250-251`:
  `vulcan_capture = json.loads((TP / "vulcan" / "capture.json").read_text())` and
  `"updated": vulcan_capture["boardUpdated"]`. Capture `boardUpdated` is `2026-12-15`, and the
  built `data/swe_tracks.json` `vulcanBench.updated` is `2026-12-15` (behaviour-identical on
  this capture, as the fixer states). Test adds the source-shape asserts
  (`'"vulcan" / "capture.json"' in builder_text`, `'"updated": "2026-12-15"' not in builder_text`)
  next to the value assert. Local-variable deviation from the triage one-liner: acceptable,
  same read, matches the file's `aicd_capture`/`argo_rows` locals.
- **Fix 3 (Argo chunk) — landed.** `build_third_party.py:260` always appends
  `" (data chunk B622PqOf.js)"`; built `argoBench.updatedBasis` now ends
  `…(v1.4.3; the changelog dates it Nov 2026) (data chunk B622PqOf.js)`. Test assert
  `"B622PqOf.js" in sources["argoBench"]["updatedBasis"]` present. The simple-suffix form is
  the triage's own "or simply" option; the chunk literal drifts only if a future capture/PLAN
  changes it, at which point the test/PLAN change with it. Acceptable.
- **Fix 4 (baseline from v3.13.0) — landed as triage specified.**
  `tests/test_third_party_20261227.py` now builds `previous` from
  `git show c69cd76e:data/bug_hunt.json` (verified: c69cd76e is the v3.13.0 commit) and asserts
  `len(fresh_ids) == 12`. Independently recomputed vs c69cd76e: exactly 12 fresh matched records
  (`muse-ember-1-1-high/-xhigh`, `gpt-6.3-astra-low`, nine claude-opus/sonnet-5-6), every fresh
  note clean (no `2026-12-17`/`436b2f3`, ending "read/Read 2026-12-26 at f74fd0b"), and the 8
  carried December notes byte-identical to c69cd76e. Builder untouched, as specified. The
  `len == 12` guard is load-bearing against the round-1 vacuity — mutation evidence in
  Check 4 (MutC reds on the assert; MutD shows vacuity returns without it). Residual caveat
  R2-1 below.
- **Fix 5 (committed results default) — landed.** `inject_web_candidates.py:55` defaults to
  `Path(__file__).with_name("web-search-results-2026-12-27.json")` (argv still overrides);
  `coverage/README.md:25,89` names the committed path and sha256 `945f40bf…c2c1` (no
  `<results.json>` placeholder); `notes/wbs3a-notes.md` Deviation 1 and Open question 2
  (now ~:139/:168) record the file as committed with that sha256. Results file live hash is
  still `945f40bfbb8a79cdc7ac124cac64106e8cd5ed4031e26188b15ad00ffc77c2c1`. My no-argument
  copy runs (Check 2) reproduced the injection, proving the default.
- **Fix 6 (truthful board-domain reason) — landed.** `inject_web_candidates.py` has the
  `BOARD_DOMAIN` map, `coverage_status()` helper, and the board-domain branch
  ("the board's own page; carries no exact-configuration value of this leaf for <family>,
  effort <effort> (coverage cell: <status>)…"). All 12 `vulcanbench.com` injected candidates
  (2 pages × the six `gpt-6.3-astra*`/vulcanBench searches) carry it with
  `coverage cell: absent`; no other injected candidate is on its leaf's board domain
  (board-domain scan over the six board leaves: only vulcanBench, 12). Test pins both
  branches and the `gpt-6.3-astra-low` case. Generalising the domain map beyond vulcanBench
  changed nothing else on this data. Acceptable.

No deviation changes any owner (O-numbered) decision.

## Check 2 — determinism and diff confinement (real copy, twice)

**Verdict: PASS.** In `/private/tmp/vw3ar2/copy/` (real copies of `data/`, `valuerank/`,
`tests/`, `research/2026-12-27-refresh/{aa,coverage,third-party}`; no symlinks) I ran twice,
in full: `PYTHONPATH=. python3 …/third-party/e4b/build_third_party.py`, then
`python3 -I …/coverage/build_coverage.py`, then `python3 -I …/coverage/inject_web_candidates.py`
(**no argument**), then `apply_leaf_evidence.py` (twice per run: 0 added / 0 replaced /
119 kept-identical). Injection reported 1,535 candidates each run, resolving to the copy's
own committed results file.

All eight hashes are byte-identical across run 1, run 2, and the live files:

| File | sha256 (all three) |
|---|---|
| `data/swe_tracks.json` | `8cca58a5…fffac6` |
| `data/bug_hunt.json` | `08ae68ff…bfa4` (unchanged vs round 1) |
| `data/bug_hunt_scoreboard.json` | `3305c144…48b45` (unchanged) |
| `data/livebench.json` | `e9d9f6a2…1ce52` (unchanged) |
| `data/leaf_evidence.json` | `2389282e…45adf` |
| `coverage/coverage-2026-12-27.json` | `e95c7cfb…7769e` (unchanged) |
| `coverage/leaf-searches.json` | `e2e6ca8f…9b7af` |
| `coverage/web-search-results-2026-12-27.json` | `945f40bf…c2c1` (unchanged) |

Versus the fixer's round-1 before-copies (`/private/tmp/fw3ar1/before/`, hashes match the
round-1 report), parsed-JSON confinement is exact: `swe_tracks.json` = 1 leaf diff (only
`sources.argoBench.updatedBasis` gains the chunk suffix); `leaf-searches.json` and
`leaf_evidence.json` = exactly 12 leaf diffs each, all `.reason` strings on the
`vulcanbench.com` candidates; `bug_hunt.json`, `bug_hunt_scoreboard.json`, `livebench.json`,
`coverage-2026-12-27.json` = 0 diffs. This matches the fixer's stated confinement verbatim.

## Check 3 — full 3a contract re-check (nothing round 1 passed has regressed)

**Verdict: PASS on every item.**

- Cohort: `aa/cohort.json` sha256 `ce013b3c…e47002` (1.2b literal), 41 configs; builder run
  prints 17 frontier / 11 near / 13 retained. `BUG_COMMIT` is the full f74fd0b SHA;
  `*_READ_AT` constants match the capture `readAt.txt` files (test-enforced, passing).
- tbench: builder reads only `tbench-scrape-2026-12-26.json` with the `startswith("2026-12-26")`
  assert; built board states 63 rendered rows, no 4.0 file because the 4.0 URL serves 4.1
  (`versionsOffered["4.0"]`, `basis`, `sourceUrl`, `rowChangesVsPayload` 63 vs 76).
- Source dates/wording (built `data/swe_tracks.json`, recomputed live): AICD `2026-12-26`
  parsed from capture "December 26th, 2026"; Argo `2026-12-22` with chunk `B622PqOf.js`;
  Vulcan `2026-12-15` from capture with "was archived on 2026-12-05" as a dated past event;
  LiveBench `2026-11-06`, re-read 2026-12-26, table byte-identical, Last-Modified
  `Tue, 22 Dec 2026 20:53:18 GMT` read from this capture's headers file, no "edited in
  place"/"five models" wording. Banned-literal scan over every source `metric`/`updatedBasis`
  (the PLAN list): no hits.
- E376 sentence present in both branches (e4b AICD metric and coverage
  `computationNewBoardWeights`): "the board's sixth project column ('Bug Fixing Test' at this
  capture, 'Bug Finding Test' on 2026-12-17) and the consistency penalty are excluded (O236)".
- Field tables: `FRACTION_FIELDS`/`AA_LEAF_KEYS`/all three `TRACKS` carry `frontierPhysics`
  (`build_coverage.py:555-556,578-580`), no `critpt` (grep + passing test).
- Coverage cells: bug-hunt 39 exact/2 absent; vulcan 25/16; livebench 7/34; aicd 24/17;
  argo 30/11; tbench-4 9/32; AA leaves 36/41 each (5 stubs miss all 8).
  Membership `completeByRanking`: ValueRank **20**, Frontier Leaders **5**, AICD **10**.
- Bug Hunt maxima recomputed from the 191 live scoreboard rows: planted max **64.7**,
  unplanted max **149** (sum 213.7); `bug_hunt.json` 41 models, **39 matched**.
- AICD blank sixth: `gpt-6.2-astra-high`/`-medium` are `exact` with `diagnostics.bug = None`
  (values 89.47/88.79 = the 80-point sums scaled); blank O236 column still raises (test).
- `leaf_evidence.json`: `cognitionCapture`, `supplements`, `sourceRegistry` each parsed-equal
  to HEAD; searches 257 vs HEAD 188. `verify_coverage.py` → ALL PASS, including
  `check_leaf_searches` at 2026-12-27 and at planned cutoff 2026-12-31.
- Dec-17 ban: the only `2026-12-17` strings in either builder are the two mandated E376
  dated mentions; no `436b2f3`, no Dec-17 path/instant in either builder (grep; tests pass).

## Check 4 — lane tests and mutations

**Verdict: PASS (15 passed; mutations red), with caveat R2-1.**

- Live: `.venv/bin/python3 -m pytest -q tests/test_coverage_20261227.py
  tests/test_third_party_20261227.py` → **15 passed** (10 coverage + 5 third-party).
- Mutations ran only in copies under `/private/tmp/vw3ar2/` (the copy has no `.git`, so the
  harness baseline there reads `/private/tmp/fw3ar1/before/bug_hunt_c69cd76e.json`, verified
  byte-identical to `git show c69cd76e:data/bug_hunt.json`; an unmutated control copy passes,
  proving the harness):
  1. **Fix-3 regression** (chunk suffix removed from the builder) →
     `test_sources_updated_derived…` FAILED at the `B622PqOf.js` assert. Red.
  2. **Fix-4 vacuity regression** (test baseline reverted to the builder's own post-build
     `data/bug_hunt.json`, clean builder) → FAILED on `assert len(fresh_ids) == 12`
     (`0 == 12`); removing that one assert makes the vacuous test pass again. Red, and the
     assert is exactly the load-bearing guard.
  3. **Fresh-note literal defect** (Dec-17 literals in the builder's fresh-note branch) with
     the builder's input file at its pre-build (c69cd76e) state → FAILED on the fresh-note
     assert. Red.
- **R2-1 (Low):** mutation 3 stays green when the disk file is already post-build (the live
  state), because `bug_hunt_document()` reads `data/bug_hunt.json` as its own previous-input
  and therefore classifies those 12 records as carried, copying their (correct) disk notes —
  the broken fresh-note code is never reached until a record's value changes vs disk or a
  build is run from the pre-build state. So `len(fresh_ids) == 12` genuinely guards the
  round-1 *baseline* vacuity (mutations 2/MutD), but the test does not deterministically
  exercise fresh-note *generation* from the post-build state. No harm to this release: the
  builder code is correct by inspection (`bug["readAt"][:10]`/`BUG_COMMIT[:7]` at
  `build_third_party.py:108-110`), the 12 built notes are verified clean directly (Check 1),
  and a build run from the pre-build state catches the defect (mutation 3). Minimal fix
  (test-only, when the Triager schedules it): in `test_fresh_bug_hunt_…`, point the builder
  at a tmp previous-input — e.g. monkeypatch `builder.ROOT` to a tmp dir whose
  `data/bug_hunt.json` is the c69cd76e content before calling `bug_hunt_document()` — so the
  fresh branch is exercised regardless of disk state; or add fix-2-style source-shape asserts
  on the fresh-note lines.

## Check 5 — fixer's open question: AA-domain pages in non-AA-leaf searches

**Verdict: the retained boilerplate is true for those rows; no objection. Fixer's scope
call is correct.**

22 Bing-injected candidates sit on `artificialanalysis.ai` inside non-AA-leaf searches
(livebench2Overall 7, vulcanBench 6, aiCodingDaily 5, argoBench 3, bugHunt 1; sample:
`muse-ember-1-1` AA page in aiCodingDaily/livebench2Overall/argoBench searches). Their
reason says, in substance: not a first-party publication of <that leaf> for the exact
configuration; a page from a publisher not registered for this leaf; carrying no
exact-configuration value of this leaf. Each clause is true: AA is not the publisher of
AI Coding Daily / LiveBench / VulcanBench / Argo / Bug Hunt, and `sourceRegistry` (live
`data/leaf_evidence.json`) registers AA only for `frontierCode` and `terminalBench` —
the four non-AA leaves above have no registry entry at all and `bugHunt` registers only
"Bug Hunt Bench owner (Product Compass)". An AA model page carries AA-leaf values, not a
value of the searched leaf. This is also exactly the triage rule ("when the candidate's
host is the leaf's own board domain"): AA is not these leaves' board domain, so fix 6
correctly leaves them on the boilerplate (the new test pins this branch). There are zero
AA-domain injected candidates in AA-leaf searches, so no AA-leaf row gets the boilerplate
wrongly either. No widening needed; the one-line domain-map change the fixer floated is
not recommended.

## Objections summary

| # | Objection | Severity |
|---|---|---|
| R2-1 | Fix-4 test guards baseline vacuity (len==12 reds) but not fresh-note generation from post-build disk state (builder self-input masks the branch; mutation green in that state). Data and builder correct today; test-only hardening specified in Check 4. | Low |

No Critical, High or Medium objections. Fixes 2, 3, 5, 6 landed exactly as specified with
acceptable deviations; fix 4 landed as specified (baseline + count guard proven by mutation)
with the residual Low above. Determinism and confinement reproduce byte-for-byte in a real
copy over two full runs, the full 3a contract re-checks clean (64.7/149, 39/41 matched,
20/5/10, all four source wordings, Dec-17 ban), 15/15 lane tests pass, and the AA-domain
boilerplate is truthful as retained. Round-1 rejected objection 1 was not re-raised.

Bottom line: PASS
