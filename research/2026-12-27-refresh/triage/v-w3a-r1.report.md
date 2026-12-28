# Verifier report — WBS 3a (coverage + third-party apply), V-loop round 1

Verifier: Ember 1.1 at Max effort (pinned). Read-only on the repo: every probe ran in
`/private/tmp/vw3ar1/` (mutations against a shadow tree there). The only file written in the
repo is this report. Builder reruns (check 3) were executed in place only after hashing;
all outputs proved byte-identical, so no content changed (mtimes only).
Contract: `research/2026-12-27-refresh/PLAN.md` rev 50 item 3a (lines 243-290), the WBS 3
row (lines 212-228) and E376/E370/E282 rows it cites, plus 1.2b (cohort sha256
`ce013b3c…e47002`, 41 configs). Executor report and notes treated as unverified claims.

Severity key: Critical/High/Medium/Low = likely harm to a correct v3.14.0 release.

## Check 1 — every 3a requirement present

**Verdict: PASS with two Low defects (1b, 1c).**

- **1a Cohort hash before build — PASS.** `coverage/build_coverage.py:38` pins
  `COHORT_SHA256_EXPECTED = "ce013b3c…e47002"`; lines 42-46 hash `aa/cohort.json` and assert
  equality and tiers 17/11/13 before any board is read. Independently verified:
  `shasum -a 256 research/2026-12-27-refresh/aa/cohort.json` = the 1.2b literal; 41 configs.
- **1b Copied e4b constants — PASS.** `third-party/e4b/build_third_party.py:33` `COV_REL`,
  `:34` `BUG_COMMIT = "f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb"` (full SHA; matches
  `third-party/bughunt/ls-remote.txt` HEAD), `:35-39` the five `*_READ_AT` constants (each
  equals its capture `readAt.txt`/`livewire.readAt.txt`, enforced by
  `test_read_at_constants_match_this_capture`), `:40` `COHORT`, `:41` `COVERAGE`.
  **Objection 1 (Low):** the Dec-17 ban tests are prefix-based (`2026-12-17T04:`,
  `2026-12-17T23:` in `tests/test_coverage_20261227.py`; `2026-12-17T04:` in
  `tests/test_third_party_20261227.py`). All Dec-17 instants in the December builders are in
  fact `T04:` (verified by grep), and neither new builder contains `2026-12-17T` at all, so
  the ban is materially complete today; it would not catch a hypothetical other-hour instant.
- **1c tbench rewrite (:505-:519) — PASS.** `build_coverage.py:499` reads only
  `tbench/tbench-scrape-2026-12-26.json`; `:500` asserts `startswith("2026-12-26")`. Grep
  confirms no `tbench-v40-scrape-2026-12-17.json` read remains (the string survives only in
  the ban test). Built `tbench-4` board: `updated` = rendered 2026-12-26, `sourceUrl`
  names 4.1 + 63 rendered rows, `basis` states no 4.0 file because the 4.0 URL serves 4.1,
  `versionsOffered["4.0"]` states the same, `rowChangesVsPayload` = 63 vs 76 payload rows.
  Scrape file itself: `scrapedAt 2026-12-26T23:20:35.777Z`, 63 rows after the 7-cell header.
- **1d `sources[key].updated`/`updatedBasis` from capture files — PASS except Argo chunk.**
  AICD: parsed from `aicd/capture.json` `boardUpdated` "December 26th, 2026" → `2026-12-26`
  (builder `swe_tracks_document`, AICD block); basis quotes the capture string. Vulcan:
  `data/swe_tracks.json` `vulcanBench.updated = 2026-12-15` with "was archived on
  2026-12-05" in the basis — correct values/wording, but **Objection 2 (Low):** the builder
  hard-codes `"2026-12-15"` (`build_third_party.py:250`) instead of reading
  `vulcan/capture.json` `boardUpdated` (which is `2026-12-15`); the test derives the
  expectation from the capture, so drift would go red, but the plan's "set from the capture
  file" is honoured by the test, not the builder. LiveBench: `updated = 2026-11-06` from
  the release label; basis = 2026-12-26 re-read + byte-identical table + the capture's
  Last-Modified instant (header file reads `Tue, 22 Dec 2026 20:53:18 GMT`, same instant
  as the plan's `2026-12-22T20:53:18Z`); no "edited in place"/"five models" wording — PASS.
  Argo: `updated = 2026-12-22`, basis carries `2026-12-22T12:02:23+00:00` — PASS; but
  **Objection 3 (Low):** `B622PqOf.js` is absent from `data/swe_tracks.json`
  `sources.argoBench.updatedBasis` (the builder's fallback string naming the chunk never
  fires because `argo/rows.json` `updatedBasis` lacks it). The chunk name does appear in
  the coverage file's Argo `version` field. Provenance text only; no date or value wrong.
  Banned-literal list (`as re-read 2026-12-17`, `the Bug Finding column`, `ClNXxhj3`,
  `2026-12-06`, `December 15th`, `2026-12-16`, `2026-12-14T19:58:23Z`, `five models`):
  absent from every built source `metric`/`updatedBasis` (test-enforced; the only
  `2026-12-06` hits in `swe_tracks.json` are legitimate per-row `tested` dates).
- **1e E376 metric sentence, both branches — PASS.** The sentence ("the board's sixth
  project column ('Bug Fixing Test' at this capture, 'Bug Finding Test' on 2026-12-17) and
  the consistency penalty are excluded (O236)") appears in the e4b AICD metric and in the
  coverage builder's AICD text. The copied builder has no surviving branch that could emit
  the December/O215 wording; `notes/wbs1.5-notes.md:141` confirms 1.5 archived no
  project-identity evidence, so dropping the O215 reason is the correct E376 branch.
- **1f v5.1.1 field tables — PASS.** `build_coverage.py:554-556`: `FRACTION_FIELDS`
  maps `frontierPhysics→frontierphysics`, `frontierCode→frontiercode20`,
  `automationBench→automationbenchPartialScore`; `AA_LEAF_KEYS` and all three `TRACKS`
  (`:578-580`) carry `frontierPhysics`, no `critpt`. Repr of the tables contains no
  `frontierCode20`/`automationBenchPartialScore`/`critptAgenticHard` (test-enforced).
- **1g AA-leaf search path for the five E370 stubs — PASS.** `build_leaf_searches`
  (`build_coverage.py:747+`) gives AA leaves their own path (`AA_LEAF_SOURCE`/`AA_BOARD_URL`,
  `:687`/`:705`) bypassing `LEAF_BOARD` and the `by_key` board-cell lookup, `terminalBench`
  excepted via its tbench entries; the `frontierCode` Cognition candidate is resolved
  `reject` on the stated ground that it is recorded as the 3d O153 supplement. All 40
  stub × AA-leaf searches exist in `leaf-searches.json` and pass the
  `apply_leaf_evidence.py:28-31` shape checks (searchedOn ≥ 2026-12-27, non-empty queries,
  every candidate resolved with a reason, sources naming the stub AA page).
- **1h Pre-7.2a `check_leaf_searches` at 2026-12-31 — PASS.** Test uses
  `PLANNED_CUTOFF = date(2026,12,31)` with the frontier set = every incomplete id;
  `verify_coverage.py` replays it at 2026-12-27, at 2026-12-31 with frontier = all 41,
  and at 2026-12-31 with an empty frontier — all pass.
- **1i Fresh Bug Hunt notes from `readAt`/`BUG_COMMIT` — PASS in code, weak test (see
  check 2).** `build_third_party.py:108/110` derives fresh notes from
  `bug["readAt"][:10]`/`BUG_COMMIT[:7]`. All 39 matched records are currently *carried*
  (value/extras/evaluatedModel/selection unchanged), keeping their December note verbatim;
  the 8 notes still naming `2026-12-17`/`436b2f3` are byte-identical to HEAD
  (`data/bug_hunt.json` vs `git show HEAD:data/bug_hunt.json`, verified per record) —
  exactly the plan's carried-record rule.
- **1j `aicd_values` blank-sixth-column rule — PASS.** `build_coverage.py:333`:
  blank sixth → `bug: None`, five O236 columns summed (80-point value kept); `:331` blank
  in any O236 column raises. Built file: `gpt-6.2-astra-high` and `gpt-6.2-astra-medium`
  are `exact` with `diagnostics.bug = null` (the two cohort rows the plan names).

## Check 2 — tests behavioural

**Verdict: PASS (three mutation reds demonstrated); one Low objection.**

- Green run: `.venv/bin/python3 -m pytest -q tests/test_coverage_20261227.py
  tests/test_third_party_20261227.py` → **13 passed**. `verify_coverage.py` → ALL PASS
  (47 checks).
- Mutations were applied only to copies in `/private/tmp/vw3ar1/shadow/` (shadow repo with
  copied builders/tests, symlinked captures; baseline shadow run = 13 passed, proving the
  harness valid). Results:
  1. **Restore `critpt`/`critptAgenticHard` in the three tables** →
     `test_frontier_physics_replaces_critpt_in_all_three_field_tables` FAILED
     (`FRACTION_FIELDS["frontierPhysics"]` is None). Red as required.
  2. **Blank sixth column drops the leaf** (`bug = float(row["bug"])`) →
     `test_blank_sixth_aicd_column_keeps_80_points_with_null_bug_diagnostic` FAILED
     (ValueError on `''`). Red as required.
  3. **Restore the copied 2026-12-06 literal** into the AICD `updatedBasis` →
     `test_sources_updated_derived_from_capture_and_banned_strings_absent` FAILED
     (`'2026-12-06'` contained in the built basis). Red as required.
  4. Bonus probe — **fresh-note literals** (`read 2026-12-17 at 436b2f3` in the fresh-note
     branch) → test stayed **GREEN**. **Objection 4 (Low):** because all 39 records are
     carried at this pin, the fresh branch is never exercised and the test is vacuous for
     fresh notes today. The builder code is correct by inspection and the first future
     non-carried record would exercise it; no record in this release can be misstamped.
- Existing suites reproduced: `test_bug_hunt_plan_pricing.py` +
  `test_swe_tracks_selection.py` → 16 passed, 1 failed
  (`test_ember_1_1_priced_at_cost_over_lower_bound`, `muse-ember-1-1-xhigh` row), exactly
  as the executor reported; cause is the 3b board + pre-refresh scores, not 3a outputs.

## Check 3 — determinism

**Verdict: PASS.** Hashed all seven outputs before and after rerunning in place:
`PYTHONPATH=. python3 research/2026-12-27-refresh/third-party/e4b/build_third_party.py`
→ byte-identical (`bug_hunt.json 08ae68ff…`, `bug_hunt_scoreboard.json 3305c144…`,
`swe_tracks.json 26a8a7e7…`, `livebench.json e9d9f6a2…`); then
`python3 -I …/coverage/build_coverage.py` + `inject_web_candidates.py
/tmp/wbs3a-search/results.json` → `coverage-2026-12-27.json e95c7cfb…`,
`leaf-searches.json 43c6c34a…` (builder alone writes 119 searches/168 candidates;
injection adds 1,535); `apply_leaf_evidence.py` second run = 0 added/0 replaced/119 kept,
`leaf_evidence.json 907c4603…`. Every sha256 matches the executor report verbatim.
Qualification (Objection 5, Low): byte-identical reproduction of `leaf-searches.json`
depends on the uncommitted `/tmp/wbs3a-search/results.json`; from repo contents alone the
injection step cannot be rerun (see deviation 1).

## Check 4 — outputs sane

**Verdict: PASS on all four items.**

- `data/bug_hunt_scoreboard.json` is built from the f74fd0b board
  (`sourceCommit f74fd0b…`, benchmark sha256 `6fc230c4…` matches both the 3b pinned
  `benchmark.json` and the e4b capture copy; `runs` = 278, non-superseded rows = 191).
  Maxima over all 191 rows recomputed: planted (`fixedOf105`) max **64.7**, unplanted
  (`extras`) max **149**, sum **213.7** — the O170 scale, **not** 64.7/92.3.
- `data/bug_hunt.json`: 41 models, **39 matched** — PASS.
- `data/leaf_evidence.json`: `cognitionCapture`, `supplements` (5 entries, the five E370
  stubs) and `sourceRegistry` are each **equal to HEAD** (parsed-JSON equality, all three);
  the only top-level change vs HEAD is `searches` 188 → 257 (69 added, 50 replaced per
  apply semantics). PASS.
- `ranking-membership.md` counts reproduced from `coverage-2026-12-27.json`
  `membership.perConfiguration`: ValueRank **20/21**, Frontier Leaders **5/36**,
  AI Coding Daily **10/31** — PASS (also `completeByRanking` 20/5/10).

## Check 5 — web-search evidence

**Verdict: PASS; the two numbers measure different units and both are true.**

- `/tmp/wbs3a-search/results.json`: **116 queries, 1,070 result entries** (141 distinct
  URLs). `leaf-searches.json`: **1,535 injected candidates** (counted directly:
  candidates with `foundBy` = Bing) because the injector writes each result into *every*
  search naming its query (66 queries are shared across searches; one query feeds 38
  searches). Total candidates = 1,703 = 168 builder + 1,535 injected, **all `reject`**
  (Counter-verified). So "116 queries run, 1,070 results" (raw) and "1,535 injected
  candidates" (instances) are consistent; "every returned result is carried" holds per
  search.
- Sample of 10 injected candidates (seeded random sample): vendor/docs pages (OpenAI,
  Anthropic, Meta) and unrelated pages — none carries an exact-configuration value of the
  searched leaf; all `reject` dispositions justified. Full scan strengthens this: **zero**
  injected candidates come from a publisher registered in `sourceRegistry[leaf]`
  (registry covers only `bugHunt`, `frontierCode`, `terminalBench`). The only
  board-domain hits are AA model pages injected into non-AA-leaf searches (AA is not
  registered for those leaves and the pages carry no such value) and two VulcanBench
  pages (`/models/gpt-6-astra.html`, `/benchmarks.html`) for `gpt-6.3-astra-low`, whose
  coverage cell is `absent` ("no such model version" on the v4 board) — rejection
  justified; neither is an exact-configuration result for a missing leaf.
  **Objection 6 (Low):** the injector's boilerplate reason ("publisher not registered")
  overstates the ground for those VulcanBench-domain candidates — the true ground is
  "no exact-configuration value on the page", which the snippet and coverage file support.

## Check 6 — scope

**Verdict: PASS.** 3a writes are confined to its owned paths: untracked
`research/2026-12-27-refresh/coverage/`, `…/third-party/e4b/`, `tests/test_coverage_20261227.py`,
`tests/test_third_party_20261227.py`, `notes/wbs3a-notes.md`, and mtime-clustered
(19:51-19:54) writes to the five data files (`bug_hunt.json`, `bug_hunt_scoreboard.json`,
`swe_tracks.json`, `livebench.json`, `leaf_evidence.json`) — the only files the two
builders + apply script write. Other dirty files attribute to other lanes by mtime and
content: `data/tb4.json` 19:27 (3c), `data/bug_hunt_board.json` 19:28 (3b),
`data/aa_metrics.json`/`coverage_matrix.json` 19:13 (WBS 2), `data/plan_cost_routes.json`
19:48 (4.3 lane), `valuerank/value_v3.py` (E375 `changesFound` guard, diff-verified),
`aa/build_inputs.py` and `plan/**` trees (1.2b/plan lanes). `notes/decisions.md` and
`subagent-model-scores.csv` share the 19:54 minute but contain no `wbs3a` string and are
written by no 3a code path; attributed to a parallel lane finishing in the same minute.
Nothing else written by 3a was found. (Verifier reruns updated mtimes of the five data
files and two coverage outputs with byte-identical content.)

## Check 7 — deviations 1-4 and the four open questions

- **Deviation 1 (separate deterministic injection; results JSON uncommitted): acceptable
  with the executor's own condition.** Builder+injection is byte-identical (check 3) and
  every query/disposition is committed in `i28-websearch-log.md`/`open-web-search.md`, but
  repo-only rerunning is impossible until the results JSON is committed. **Low.**
- **Deviation 2 (`PYTHONPATH=.` for e4b instead of `-I`): acceptable.** Required by the
  legacy LiveBench import and identical to the December precedent; inputs are committed
  captures only. **Low/none.**
- **Deviation 3 (`ROOT = parents[3]`): acceptable.** Necessitated by the deeper
  `third-party/e4b/` location; `--root` handling retained. **Low/none.**
- **Deviation 4 (two test-code fixes; carried notes verbatim): acceptable.** No assertion
  weakened (the vacuous fresh-branch caveat is Objection 4, a consequence of the pin state,
  not of the fixes); carried notes verified byte-identical to HEAD per the plan's rule.
  Deviations 5 (mandated `2026-12-17` dated mention) and 6 (release-dated coverage
  filename) likewise acceptable.
- **Open question 1 (Frontier Leaders 5 ranked < E41 floor 8): acceptable to defer.** The
  plan itself forecasts ~5 ranked with labels withheld under O187 and no release hold
  (PLAN lines 390, 549); handling belongs to WBS 6/7.2a. Not a 3a defect. **Low.**
- **Open question 2 (commit the Bing results JSON): yes — recommended.** Closes
  Objection 5; the file sits outside 3a's briefed owned list, so it needs the
  Orchestrator's say-so, as the executor states. **Low.**
- **Open question 3 (re-date the 8 carried notes?): no.** The plan's carried-record rule
  keeps the note verbatim; re-dating would falsify provenance (the notes truthfully
  describe the December read at the old pin, with `sourceCommit` moved separately).
  Keep as built. **Low.**
- **Open question 4 (failing pricing test): acceptable deferral.** Reproduced exactly;
  the failure is the 3b board's `muse-ember-1-1-xhigh` row pricing against pre-refresh
  scores pending the WBS 4.3 E372 clones — outside 3a's owned files and outputs.
  Release-blocking only until 4.3 lands, which is already its planned home. **Low**
  (for 3a).

## Objections summary

| # | Objection | Severity |
|---|---|---|
| 1 | Dec-17 ban tests prefix-based (`T04:`/`T23:`); complete for the actual December instants, brittle in form | Low |
| 2 | Vulcan `updated` hard-coded (`build_third_party.py:250`) instead of derived from `vulcan/capture.json`; value correct, test guards drift | Low |
| 3 | Argo chunk `B622PqOf.js` missing from `swe_tracks.json` `updatedBasis` (present in coverage file) | Low |
| 4 | Fresh-note test vacuous at this pin (0 fresh records); mutation 4 stayed green | Low |
| 5 | `leaf-searches.json` byte-identical reproduction needs uncommitted `/tmp/wbs3a-search/results.json` | Low |
| 6 | Injector boilerplate reason overstates "not registered" for VulcanBench-domain candidates | Low |

No Critical, High or Medium objections: every numeric output (Bug Hunt 39/41 and maxima
64.7/149/213.7, the five data files' hashes, membership 20/5/10, the 119 searches and
their 2026-12-31 freshness) reproduces independently, and the three required behavioural
mutations go red.

Bottom line: PASS
