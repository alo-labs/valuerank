# WBS 3a — final report

## Files and symbols changed (owned files only)

**`research/2026-12-27-refresh/coverage/`** (copied from the December folder + adapted):
- `build_coverage.py` — cohort sha256 checked vs WBS 1.2b literal (41 configs, 17/11/13); v5.1.1 tables (`FRACTION_FIELDS`: `frontierPhysics→frontierphysics`, `frontiercode20`, `automationbenchPartialScore`; `AA_LEAF_KEYS`/`TRACKS` with `frontierPhysics`, no `critpt`); tbench from `tbench-scrape-2026-12-26.json` (`startswith("2026-12-26")`, no 4.0 read, `versionsOffered` states the 4.0 URL serves 4.1); `aicd_values()` blank-sixth → `bug: None` + 80 kept, blank O236 → `ValueError`; new AA-leaf search path (`AA_LEAF_SOURCE`/`AA_BOARD_URL`, bypasses `LEAF_BOARD`/board-cell lookup, `terminalBench` excepted) for the five E370 stubs; per-board dated rewrites (Bug Hunt f74fd0b/278 runs, Vulcan "was archived on 2026-12-05", LiveBench byte-identical table + Last-Modified 2026-12-22T20:53:18Z, Argo `B622PqOf.js`/2026-12-22T12:02:23+00:00, AICD Dec 26/87 rows).
- `coverage-2026-12-27.json` (builder output), `leaf-searches.json` (119 searches: board leaves ungated + 8 AA leaves × 5 stubs; searchedOn 2026-12-27; 1,535 injected web candidates, all `reject`), `inject_web_candidates.py` (new deterministic injector), `open-web-search.md`, `i28-websearch-log.md`, `ranking-membership.md` (ValueRank 20/21, Frontier Leaders 5/36, AICD 10/31; Ember 1.1 ranked in VR+FL, listed in AICD), `verify_coverage.py` (adapted), `apply_leaf_evidence.py` (copied; date floor 2026-12-27), `README.md`.
- `research/2026-12-27-refresh/third-party/e4b/build_third_party.py` + `README.md` — constants at this capture (`BUG_COMMIT` full `f74fd0b…`, `*_READ_AT` from `readAt.txt` files, `ROOT=parents[3]`); fresh-note rule (`bug["readAt"][:10]`/`BUG_COMMIT`); `sources[key].updated` derived from capture files (AICD 2026-12-26, Argo 2026-12-22, Vulcan 2026-12-15, LiveBench 2026-11-06); E376 metric wording both branches (O215 reason dropped per WBS 1.5).
- Outputs written: `data/bug_hunt.json` (39/41 matched), `data/bug_hunt_scoreboard.json` (191 rows), `data/swe_tracks.json` (aicd 24, argo 30, vulcan 25, livebench 8, vibe 8, migration 3), `data/livebench.json` (0/41 legacy), `data/leaf_evidence.json` (188→257 searches; 3d `cognitionCapture`/`supplements`/`sourceRegistry` verified unchanged vs HEAD), `research/2026-12-27-refresh/notes/wbs3a-notes.md`.
- Tests: `tests/test_coverage_20261227.py`, `tests/test_third_party_20261227.py` (in `tests/` per repo pattern — `testpaths=["tests"]`; beside-script tests would not be collected).

## Red → green

- **Red:** `.venv/bin/python3 -m pytest tests/test_coverage_20261227.py tests/test_third_party_20261227.py -q` (builders merely copied) → **2 failed, 11 errors**: both copied-builder Dec-17 bans failed (builders still named the December path/commit), and the builders errored on the 38-config December cohort / December coverage file. Intended behavioural reasons.
- **Green:** same command → **13 passed**. `python3 -I research/2026-12-27-refresh/coverage/verify_coverage.py` → **ALL PASS (47 checks)**, incl. `check_leaf_searches` at 2026-12-27 and planned cutoff **2026-12-31** (frontier = all 41).
- **Byte-identical second runs:** e4b builder twice — `bug_hunt.json 08ae68ff…`, `bug_hunt_scoreboard.json 3305c144…`, `swe_tracks.json 26a8a7e7…`, `livebench.json e9d9f6a2…` (identical both runs); coverage builder + injection twice — `coverage-2026-12-27.json e95c7cfb…`, `leaf-searches.json 43c6c34a…`; apply twice — second run 0/0/119 no-op, `907c4603…`.
- **Existing suites:** `tests/test_bug_hunt_plan_pricing.py` + `tests/test_swe_tracks_selection.py` (the only `test_bug_hunt*`/`test_swe_tracks*`; no `test_leaf_evidence*` exists) → **16 passed, 1 failed**: `test_ember_1_1_priced_at_cost_over_lower_bound` asserts only `muse-ember-1-1` rows, but 3b's board (`data/bug_hunt_board.json`, separate lane, already modified before 3a) carries `muse-ember-1-1-xhigh`, whose price needs the WBS 4.3 E372 clones against pre-refresh `scores.json`. Not caused by 3a data; named honestly in the notes.

## Deviations (full details in `notes/wbs3a-notes.md`)

1. Web injection is a separate deterministic step (`inject_web_candidates.py` + recorded results JSON) so builder+injection is byte-identical; the results JSON is uncommitted (`/tmp/wbs3a-search/results.json`) — see open question 2. Web run: Bing via curl, 2026-12-27T08:46–08:49Z, **116 queries run, 1,070 results, all `reject`** (DDG/Brave/Startpage refused automated queries first; recorded).
2. e4b run as `PYTHONPATH=. python3 …` ( `-I` drops the path the legacy LiveBench step needs, as in December); coverage builders run under `-I`.
3. `ROOT` depth recomputed for `third-party/e4b/`; two test-code bugs fixed on first green run (no assertion weakened); carried Bug Hunt notes keep December text by the plan's rule (8 records), fresh notes never contain either literal.
4. No `valuerank/` change was needed — stopped short of touching the other lane's files; nothing in 3a required it.

## Open questions for the Orchestrator

1. Frontier Leaders ranks only 5 (below E41's floor of 8) — withheld-label/O157-freeze handling is WBS 6/7.2a.
2. Should the Bing results JSON be committed under `coverage/` so the injection can be re-run by the Verifier? (Outside my owned list as briefed.)
3. Should the 8 carried Bug Hunt notes be re-dated at the pin move, or kept verbatim per the plan's carried rule?
4. The one failing existing test above (3b board + pre-refresh scores; fix belongs to WBS 4.3/board lane).

<!-- tool calls: {"ctx_read": 12, "ctx_ls": 3, "bash": 68, "write": 12, "read": 4, "edit": 5} -->
