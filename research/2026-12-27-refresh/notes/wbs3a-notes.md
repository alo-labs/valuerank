# WBS 3a notes — this release's coverage file + third-party apply (PLAN.md revision 50)

Owner: Executor lane (Ember Max). Inputs (not redone): WBS 2 (`data/aa_metrics.json` v5.1.1, 41 models;
`research/2026-12-27-refresh/aa/cohort.json`, sha256 `ce013b3c…e47002`, never regenerated), 3-0
(`third-party/tbench/tbench-scrape-2026-12-26.json`), 3b (`research/2026-12-26-bug-hunt-ranking/`), 3d
(Cognition capture + five supplements, already in `data/leaf_evidence.json`), third-party captures in
`research/2026-12-27-refresh/third-party/` (Bug Hunt pinned at `f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb` per
`third-party/bughunt/ls-remote.txt`).

Pattern copied: `research/2026-12-17-ember-1-1-admission/coverage/` and `…/e4b/`. Tests live in
`tests/test_coverage_20261227.py` and `tests/test_third_party_20261227.py` (repo pattern for research tests:
`tests/test_swe_tracks_selection.py` imports a research builder by path; `testpaths = ["tests"]`, so
beside-script tests would not be collected by the default run).

## Deliverable 1 — `research/2026-12-27-refresh/coverage/`

- `build_coverage.py` (copied + adapted): 41-config cohort (sha256 checked against the WBS 1.2b literal);
  v5.1.1 field tables (`frontiercode20` first, `automationbenchPartialScore` only, `frontierPhysics` →
  `frontierphysics` in `FRACTION_FIELDS`/`AA_LEAF_KEYS`/`TRACKS`; no `frontierCode20` /
  `automationBenchPartialScore` / `critptAgenticHard` in the tables); tbench read from
  `tbench-scrape-2026-12-26.json` with the `startswith("2026-12-26")` assert and no 4.0 file (the 4.0 URL
  serves 4.1; `versionsOffered` states it); `aicd_values` blank-sixth rule (blank sixth → `bug: None`, 80
  points kept; blank in any O236 column raises); AA-leaf search path for the five E370 stubs
  (`gpt-6.2-astra-xhigh`, `gpt-6.2-astra`, `gpt-6.1-sol`, `gpt-6.2-astra-medium`, `gpt-6.2-astra-high`):
  board-leaf shape (sources naming the stub page + 2026-12-26 re-read, notes, `openWeb` with the AA-leaf-label
  queries and every candidate resolved; bypasses `LEAF_BOARD` and the board-cell lookup; `terminalBench`
  reuses its tbench entries; `register` only for a publisher already in `sourceRegistry[leaf]` — none arose).
  FrontierCode searches for the stubs also resolve the Cognition candidate (recorded as the 3d O153
  supplement, rejected as an open-web candidate).
- `coverage-2026-12-27.json` (release-dated name, matching the December pattern's `coverage-2026-12-17.json`).
- `leaf-searches.json`: **119 searches** (one per incomplete (configuration, leaf) across the three rankings):
  bugHunt 2, vulcanBench 16, livebench2Overall 33, aiCodingDaily 17, argoBench 11, and 8 AA leaves × 5 stubs
  = 40. All searchedOn 2026-12-27.
- `open-web-search.md` + `i28-websearch-log.md` (the E240/I28 step, actually run): Bing web search via curl
  from the owner's Mac, 2026-12-27T08:46Z–08:49Z; **116 distinct queries run** (every query in
  `leaf-searches.json`, deduplicated in entry order), 1,070 results read, **1,535 candidates injected**, every
  one resolved `reject` (no exact-configuration value from any publisher; no registry addition). DuckDuckGo
  HTML / Brave / Startpage refused automated queries in this session (bot page / captcha / timeout) — recorded
  in both files. Injection is deterministic via `inject_web_candidates.py` + the recorded results JSON
  (builder → injection reproduces `leaf-searches.json` byte-for-byte; proven below).
- `ranking-membership.md`: ValueRank **20 ranked / 21 listed**; Frontier Leaders **5 / 36**; AI Coding Daily
  **10 / 31**. Muse Ember 1.1: ranked in ValueRank and Frontier Leaders, listed in AI Coding Daily (missing
  Argo-Bench). Board exact counts: Bug Hunt 39, VulcanBench 25, LiveBench 7 (+1 site note), AICD 24, Argo 30,
  tbench 9; AA leaves 36/41 each (the 5 stubs miss all 8).
- `verify_coverage.py` (adapted): **ALL PASS** (47 checks), including `check_leaf_searches` replayed at
  2026-12-27 and at the planned cutoff **2026-12-31** with the frontier set = all 41 ids.

## Deliverable 2 — `research/2026-12-27-refresh/third-party/e4b/build_third_party.py`

Copied + adapted: `COV_REL`/`COVERAGE`/`COHORT` pointed at this release; `BUG_COMMIT` = full `f74fd0b…` SHA;
`*_READ_AT` from this capture's files (Bug Hunt 2026-12-26T23:21:47Z, LiveBench …23:21:45Z, Vulcan …
23:21:50Z, AICD livewire …23:22:18Z, Argo …23:22:10Z); fresh Bug Hunt notes from `bug["readAt"][:10]` /
`BUG_COMMIT`; source dates from this capture (AICD 2026-12-26 parsed from `aicd/capture.json` `boardUpdated`
"December 26th, 2026"; Argo 2026-12-22 from `argo/rows.json` update instant 2026-12-22T12:02:23+00:00, chunk
`B622PqOf.js`; Vulcan 2026-12-15 from `vulcan/capture.json`, "was archived on 2026-12-05"; LiveBench 2026-11-06
from the release label, basis = 2026-12-26 re-read + byte-identical table + HTTP Last-Modified
2026-12-22T20:53:18Z from `livebench/table-20261106.headers.txt`, no "edited in place"/"five models" wording);
E376 AICD metric wording in both branches ("the board's sixth project column ('Bug Fixing Test' at this
capture, 'Bug Finding Test' on 2026-12-17) and the consistency penalty are excluded (O236)"; the O215 overlap
reason dropped — WBS 1.5 archived no project-identity evidence). `ROOT` recomputed for the deeper
`third-party/e4b/` location (`parents[3]`; `--root` handling kept).

Run output (both runs identical):

```
bugHuntMatched 39/41; scoreboardRows 191; sweRecords {aiCodingDaily 24, argoBench 30, codeMigration 3,
livebench2Overall 8, vibeCode 8, vulcanBench 25}; aicdDroppedNoSpeed []; livebenchLegacy 0/41
```

Second run byte-identical (sha256, both runs):

```
08ae68ffbf6b3619e93ab1392a432cd0a2e703e5138d5d4da02053f8c663bfa4  data/bug_hunt.json
3305c1445cb81fb283a6ddefb1b4afde6f164ec96c2765b11e667eab05e48b45  data/bug_hunt_scoreboard.json
26a8a7e75434a5c0c952c8bb4f955c1c5d4bc510e416e9f0a568a2d56ce4d1fc  data/swe_tracks.json
e9d9f6a25488673a450dda400df9f12bb28b4146079240e03969d8ed63a1ce52  data/livebench.json
```

Coverage builder + injection second run byte-identical:

```
e95c7cfbe969e85bbbdf648290427d4cdd30c9879ee71500be4558d76927769e  coverage/coverage-2026-12-27.json
43c6c34af1443bead963d59dc3a505e1d5c3a62484063303821108853a1afd4e  coverage/leaf-searches.json
```

## Deliverable 3 — `apply_leaf_evidence.py` (copied, this folder)

First run: 188 → 257 searches (69 added, 50 replaced, 0 kept-identical). Second run: byte-identical no-op
(0 added / 0 replaced / 119 kept-identical), sha256
`907c4603a4265d3025d9510ef326f66f0f7f2cfb6f817cea9c6666a7045e9bd7` (`data/leaf_evidence.json`). `cognitionCapture`,
`supplements` (3d's five) and `sourceRegistry` verified byte-identical to `HEAD` after the apply.

## TDD evidence

Red first (builders merely copied, before adaptation), from the repo root:

```
.venv/bin/python3 -m pytest tests/test_coverage_20261227.py tests/test_third_party_20261227.py -q
→ 2 failed, 11 errors. Failures: both copied-builder bans (the copied builders still named the December
admission path). Errors: the copied coverage builder asserting the 38-config December cohort (KeyError on
the new cohort) and the copied e4b builder reading the December coverage file — the intended behavioural
reasons, not import/syntax failures.
```

Note: system `python3` has no pytest in this shell; `.venv/bin/python3` (pytest 9.1.1) was used throughout
(same command otherwise). No assertion was weakened; two test-code bugs found on the first green run were
fixed in the tests (JSON-parsing `ls-remote.txt`; a `cohort` shape assumption) and are recorded under
Deviations.

Green (after adaptation):

```
.venv/bin/python3 -m pytest tests/test_coverage_20261227.py tests/test_third_party_20261227.py -q
→ 13 passed
python3 -I research/2026-12-27-refresh/coverage/verify_coverage.py → ALL PASS (47 checks)
```

Existing suites (acceptance): `tests/test_bug_hunt*.py` = `tests/test_bug_hunt_plan_pricing.py` (exists);
`tests/test_swe_tracks*.py` = `tests/test_swe_tracks_selection.py` (exists); `tests/test_leaf_evidence*.py`
— none exists. Run: `.venv/bin/python3 -m pytest tests/test_bug_hunt_plan_pricing.py
tests/test_swe_tracks_selection.py -q` → **16 passed, 1 failed**:

- `test_ember_1_1_priced_at_cost_over_lower_bound` — asserts every Muse Ember 1.1 board row prices at
  `muse-ember-1-1`; the board (3b's `data/bug_hunt_board.json`, a separate lane's file, already modified in
  this worktree before 3a ran) now also carries the `muse-ember-1-1-xhigh` row, so the assertion fails on
  `muse-ember-1-1-xhigh`. Cause: the pre-refresh scores bundle + the 3b board (the test reads committed
  `data/scores.json`/`data/plan_cost_routes.json`, both pre-refresh; the xhigh row's price depends on the
  E372 clone routes, WBS 4.3, not yet applied). Not caused by 3a data (`data/bug_hunt.json` carries both
  rows correctly). Named here honestly; fix belongs to WBS 4.3 / the board lane.

## Deviations from the plan (with reasons)

1. **Web-search injection as a separate deterministic step.** The December pattern injected web candidates
   post-hoc into `leaf-searches.json` (the Mac session edited the JSON generated by the builder). To keep
   "both builders run twice byte-identical" true for this lane, the same flow is made reproducible:
   `build_coverage.py` writes the deterministic base, `inject_web_candidates.py` + the recorded 2026-12-27
   results JSON inject the web candidates. Builder + injection together are byte-identical across runs
   (proven above). The results JSON is committed at
   `research/2026-12-27-refresh/coverage/web-search-results-2026-12-27.json` (sha256
   `945f40bfbb8a79cdc7ac124cac64106e8cd5ed4031e26188b15ad00ffc77c2c1`) and is the injector's default
   (WBS 3a round-1 fix 5); the per-query reading is committed in `i28-websearch-log.md`.
2. **`python3 -I` vs `PYTHONPATH=.` for the e4b builder.** `python3 -I` drops `PYTHONPATH`, and the legacy
   LiveBench step imports `valuerank.fetch_livebench`, so `-I` cannot run it (the December README already
   ran it as `PYTHONPATH=. python3 …`). Run as `PYTHONPATH=. python3 …`; the builder reads only committed
   captures and executes no downloaded code. The coverage builders run under `-I` as before.
3. **e4b `ROOT` depth.** The copied builder sat at `research/<release>/e4b/` (`parents[2]`); this copy sits
   at `research/<release>/third-party/e4b/` (`parents[3]`), recomputed per the 3d pattern. `--root` still works.
4. **Two test-code fixes on the first green run** (not assertion weakenings): (a) `test_third_party` parsed
   `ls-remote.txt` as JSON by mistake — fixed to read it as text; (b) `test_coverage` assumed a
   `cohort.configurations` shape the built file does not carry — fixed to assert the membership order. Also
   the carried-note test was aligned to the plan's exact wording ("no **fresh** note contains either [literal]
   and carried records keep their note"): carried records (value/extras/evaluatedModel/selection unchanged)
   keep their December note verbatim with only the pin moved — 8 records in `data/bug_hunt.json` still read
   "read 2026-12-17 at 436b2f3" by design (`gpt-6-luna-low/medium/high`, `muse-ember-1-1`, `gpt-6.3-astra` ×4),
   and the test now asserts they equal the previous note exactly.
5. **AICD metric date literal.** The plan's E376 sentence reads "'Bug Finding Test' on 2026-12-17"; the
   builders say exactly that (both branches). This necessarily puts the string `2026-12-17` in two owned
   files as a dated historical mention (the copied-builder ban test bans paths/instants/commits, not this
   dated mention — the plan itself mandates the wording).
6. **Coverage file name.** `coverage-2026-12-27.json` (the release-dated name the December pattern implies,
   `coverage-2026-12-17.json` → `coverage-2026-12-27.json`), not `coverage.json`.

## Open questions for the Orchestrator

1. **Frontier Leaders has 5 ranked rows** (below E41's floor of 8): the withheld-label state, r249's Plan
   sentences and the O157 freeze risk are WBS 6/7.2a decisions (PLAN.md E379 alternative). No action in 3a.
2. **`inject_web_candidates.py`'s results file** — **closed in WBS 3a round 1 (fix 5)**: the Bing results
   JSON is committed at `research/2026-12-27-refresh/coverage/web-search-results-2026-12-27.json`
   (sha256 `945f40bfbb8a79cdc7ac124cac64106e8cd5ed4031e26188b15ad00ffc77c2c1`, unmodified) and is the
   injector's default (`Path(__file__).with_name(...)`), so `builder → injection` reproduces
   `leaf-searches.json` from repo contents alone; the committed `i28-websearch-log.md` +
   `open-web-search.md` record every query and resolution.
3. **Eight carried Bug Hunt notes** in `data/bug_hunt.json` still name the December read/commit (by the
   plan's carried-record rule). If the Orchestrator prefers all notes re-dated at the pin move, that is a
   one-line change in the copied builder's carry-over branch — not taken here without instruction.
4. **`tests/test_bug_hunt_plan_pricing.py::test_ember_1_1_priced_at_cost_over_lower_bound`** fails as
   described above (3b board + pre-refresh scores; E372 clone routes are WBS 4.3). Flagged, not fixed here
   (owned files only).
