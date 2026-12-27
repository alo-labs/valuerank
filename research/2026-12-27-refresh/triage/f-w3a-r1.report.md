# WBS 3a round 1 — Executor (fixer) report: accepted Lows 2, 3, 4, 5, 6

Role: Executor (fixer), WBS 3a round 1 accepted Lows. Ladder: Claude, high tier, rung Ember 1.1 at Max effort (pinned; round was clean, no escalation). Inputs implemented exactly: `triage/t-w3a-r1.md` Minimal fixes 2, 3, 4, 5, 6 (objection 1 rejected — untouched). PLAN.md rev 50 item 3a read in full (lines 243–290). No commit/push/branch/stash/reset/checkout; no symlinks; no other lane's files touched (`data/plan_cost_routes.json` shows `M` from the 4.3 lane, mtime 19:48 — before this session — untouched here).

Before-state copies and logs: `/private/tmp/fw3ar1/` (real copies, `before/`, `red.txt`, `green1.txt`, `green2.txt`, `second.txt`).

## Fix 2 — Vulcan `updated` read from capture

- **File/symbol:** `research/2026-12-27-refresh/third-party/e4b/build_third_party.py`, `swe_tracks_document()` (~:249–251). Replaced hard-coded `"updated": "2026-12-15"` with `vulcan_capture = json.loads((TP / "vulcan" / "capture.json").read_text())` and `"updated": vulcan_capture["boardUpdated"]`. (The card's one-liner `json.loads(...)["boardUpdated"]` normalised to the file's existing `*_capture` local style; behaviour identical.) The `updatedBasis` literal “the board's own 'Updated 2026-12-15' …” is unchanged (it quotes the page; the capture value is the same `2026-12-15`, so output is byte-identical for this field).
- **Test first:** `tests/test_third_party_20261227.py::test_sources_updated_derived_from_capture_and_banned_strings_absent` gained source-shape asserts (`'"vulcan" / "capture.json"' in builder_text`, `'"updated": "2026-12-15"' not in builder_text`) next to the pre-existing value assert (`sources["vulcanBench"]["updated"] == capture["boardUpdated"] == "2026-12-15"`). The value assert alone passed before *and* after (value was correct); the source-shape asserts are what make the round-1 red behavioural for this fix (see Red below — in the combined red run this test failed first at the fix-3 assert, lines in order; the fix-2 asserts sit immediately after and were verified by grep against the pre-fix builder: `'"updated": "2026-12-15"'` present at old :250, no `vulcan/capture.json` read in the Vulcan block).
- **Value stays `2026-12-15`** — confirmed in rebuilt `data/swe_tracks.json` (diff below shows this field unchanged).

## Fix 3 — Argo `updatedBasis` always names chunk `B622PqOf.js`; test assert added

- **File/symbol:** same builder, `swe_tracks_document()` Argo block (~:259–260). Fallback string now `"the board data's own update instant (v1.4.3)"` and the result is always `+ " (data chunk B622PqOf.js)"`, so the chunk is named whether or not `argo/rows.json` carries its own `updatedBasis` (it does, and lacks the chunk — hence the round-1 defect).
- **Test first:** `assert "B622PqOf.js" in sources["argoBench"]["updatedBasis"]` added to `test_sources_updated_derived_from_capture_and_banned_strings_absent` (after the Argo `updated` assert, per triage “after line 70” guidance).
- **Output effect (only field changed in `swe_tracks.json`):**
  - old: `the board data's own update time 2026-12-22T12:02:23+00:00 (v1.4.3; the changelog dates it Nov 2026)`
  - new: `… (v1.4.3; the changelog dates it Nov 2026) (data chunk B622PqOf.js)`

## Fix 4 — `bug_hunt` baseline from v3.13.0 commit; fresh-count assert (12)

- **File/symbol:** `tests/test_third_party_20261227.py::test_fresh_bug_hunt_notes_use_readat_and_commit_carried_notes_unchanged` (~:98 in round-1 numbering). Baseline is now
  `json.loads(subprocess.check_output(["git", "show", "c69cd76e:data/bug_hunt.json"], cwd=ROOT))["models"]` (c69cd76e = “ValueRank v3.13.0”, verified by `git log`), replacing the builder's own `data/bug_hunt.json` output. Added `import subprocess`, a `fresh_ids` accumulator, and `assert len(fresh_ids) == 12`. Carried-note rule and builder untouched.
- **Red/green honesty:** this test **passed both before and after** the change (the builder was already correct; the defect was the vacuous baseline). It is therefore *not* a red→green behavioural test; the red evidence is the direct count probe run before the edit: fresh-vs-self = **0** (vacuous branch), fresh-vs-c69cd76e = **12** (`muse-ember-1-1-high/-xhigh`, `gpt-6.3-astra-low`, nine claude-opus/sonnet-5-6 records — exactly the triage list), with all 12 fresh notes clean (no `2026-12-17`/`436b2f3`, each ending “read/Read 2026-12-26 at f74fd0b”) and all carried notes byte-equal to c69cd76e. After the edit the test exercises the fresh branch (12 iterations) and still passes — confirming the release data, with a guard that can now fail.

## Fix 5 — injector default path = committed results file; README/notes updated

- **Files:** `research/2026-12-27-refresh/coverage/inject_web_candidates.py` (`main()` default and module docstring): default is now `Path(__file__).with_name("web-search-results-2026-12-27.json")`; an explicit argv path still overrides. `coverage/README.md` Checks command now names the committed path explicitly (`inject_web_candidates.py research/2026-12-27-refresh/coverage/web-search-results-2026-12-27.json`, no `<results.json>` placeholder) and the `inject_web_candidates.py` file-table row records the committed file with its sha256. `notes/wbs3a-notes.md` lines 138 (Deviation 1) and 165 (Open question 2) now say the file is committed, with sha256 `945f40bfbb8a79cdc7ac124cac64106e8cd5ed4031e26188b15ad00ffc77c2c1`.
- **Committed file:** `coverage/web-search-results-2026-12-27.json` — not modified; sha256 before and after = `945f40bf…c2c1` (verified at start and after every rebuild).
- **Test:** `tests/test_coverage_20261227.py::test_injector_default_results_path_is_committed_file` (new) asserts the `with_name` default, absence of `/tmp/wbs3a-search/results.json`, the file's sha256, and the README command. **Retrospective caveat:** this test was written a phase before the README edit landed, so its first green run (below) still failed on the README assert — the remaining failure was the not-yet-done doc edit, fixed next; code/doc assertions were not weakened.
- **Byte-identical reproduction with no argument (acceptance for fix 5):** after the change, `python3 -I research/2026-12-27-refresh/coverage/inject_web_candidates.py` (no argument) on a fresh builder output injected the same **1,535** candidates and produced the same `leaf-searches.json` hash on both rebuilds (`e2e6ca8f…`, see Determinism). The only difference vs the round-1 hash is the 12 fix-6 reason strings.

## Fix 6 — truthful reject reason for board-domain candidates; rerun injection + apply

- **File/symbol:** `inject_web_candidates.py`: new `BOARD_DOMAIN` (leaf → its own board/publisher domains, from `build_coverage.py` `BOARD_SOURCE`/`AA_BOARD_URL`: bugHunt `bughunt.productcompass.pm`, vulcanBench `vulcanbench.com`, livebench2Overall `livebench.ai`, aiCodingDaily `aicodingdaily.com`, argoBench `argo-bench.com`, terminalBench `artificialanalysis.ai`/`tbench.ai`/`www.tbench.ai`, the seven other AA leaves `artificialanalysis.ai`), new `coverage_status()` helper (board cell status from `coverage-2026-12-27.json` benchmarks, or AA-leaf `missing`/`present`), and the branch in `main()`: when the candidate host is the leaf's own board domain the reason is
  `the board's own page; carries no exact-configuration value of this leaf for <family>, effort <effort> (coverage cell: <status>). In this run: see i28-websearch-log.md Q<n>. [Bing run, query Q<n>, open-web-search.md]`;
  otherwise the previous boilerplate is emitted verbatim. Following the triage wording, the condition is “candidate host is the leaf's own board domain” (no AA/non-AA split). **Scope note:** in this run the only injected board-domain hits are the **12** `vulcanbench.com` candidates (2 pages × 6 searches: `gpt-6.3-astra{,-low,-medium,-high,-xhigh,-persistent}` / vulcanBench, all coverage cell `absent`). AA-domain pages injected into *non-AA* leaf searches (e.g. `artificialanalysis.ai` into aiCodingDaily/livebench searches) are not that leaf's board domain, keep the boilerplate, and are truthful there (AA is not registered for those leaves) — the Verifier's round-1 scan found the same set. No `vulcanbench.com` candidate lands in any other leaf's search.
- **Test first:** `tests/test_coverage_20261227.py::test_board_domain_candidates_get_truthful_reject_reason` (new): every Bing-injected candidate on the leaf's own board domain must carry the new reason (contains “the board's own page”, “carries no exact-configuration value”, `coverage cell: <status>` from the coverage file; must not contain “publisher not registered”/“not a first-party publication”); every other Bing candidate (excluding the vulcanbench.com host, which belongs to neither branch on other leaves) keeps “publisher not registered”; and the concrete round-1 case is pinned (`gpt-6.3-astra-low`/vulcanBench → exactly `…/models/gpt-6-astra.html` + `…/benchmarks.html`, both `coverage cell: absent`, ≥1 board-domain hit overall).
- **Rerun:** coverage builder → injection (no argument) → `apply_leaf_evidence.py`. Apply: 0 added / **6 replaced** / 113 kept-identical (the six searches above, 2 reason strings each); second apply 0/0/119.

## TDD evidence

Baseline (before any edit): `.venv/bin/python3 -m pytest tests/test_coverage_20261227.py tests/test_third_party_20261227.py -q` → **13 passed**.

**Red** (tests edited, code untouched) — same command → **3 failed, 12 passed**, exit 1 (`/private/tmp/fw3ar1/red.txt`), each failing for the intended behavioural reason:
- `test_sources_updated_derived_from_capture_and_banned_strings_absent` — `assert 'B622PqOf.js' in sources["argoBench"]["updatedBasis"]` failed (fix 3; the fix-2 source-shape asserts below it were grep-verified against the pre-fix builder).
- `test_board_domain_candidates_get_truthful_reject_reason` — existing vulcanbench.com reasons still said “not a first-party publication … publisher not registered” (fix 6).
- `test_injector_default_results_path_is_committed_file` — default still `/tmp/wbs3a-search/results.json` (fix 5).
- Fix 4's test passed pre-edit by necessity (builder already correct; vacuous baseline) — red evidence is the 0-vs-12 fresh-count probe recorded above, not a pytest failure. Labelled honestly, not dressed up as red→green.

**Green** (after code fixes 2/3/5-code/6 + rebuild/apply; README doc edit still pending at that moment) — same command → **14 passed, 1 failed** (`test_injector_default_results_path_is_committed_file`, README assert only; `/private/tmp/fw3ar1/green1.txt`). After the README/notes edits — same command → **15 passed** (`/private/tmp/fw3ar1/green2.txt`). `python3 -I research/2026-12-27-refresh/coverage/verify_coverage.py` → **ALL PASS** (incl. `check_leaf_searches` at 2026-12-27 and at planned cutoff 2026-12-31).

## Determinism — two full rebuilds, byte-identical

Commands, run twice in full: `PYTHONPATH=. python3 research/2026-12-27-refresh/third-party/e4b/build_third_party.py`; `python3 -I …/coverage/build_coverage.py`; `python3 -I …/coverage/inject_web_candidates.py` (no argument); `python3 -I …/coverage/apply_leaf_evidence.py`. Hashes identical across both runs (`/private/tmp/fw3ar1/second.txt`):

| File | Round-1 (before) | After round-1 fixes (both runs) |
|---|---|---|
| `data/swe_tracks.json` | `26a8a7e75434a5c0c952c8bb4f955c1c5d4bc510e416e9f0a568a2d56ce4d1fc` | `8cca58a5e2c9c9636ece898d4df771348c2a077c3eef4a7a9338a878b2fffac6` |
| `data/bug_hunt.json` | `08ae68ffbf6b3619e93ab1392a432cd0a2e703e5138d5d4da02053f8c663bfa4` | **unchanged** `08ae68ff…` |
| `data/bug_hunt_scoreboard.json` | `3305c1445cb81fb283a6ddefb1b4afde6f164ec96c2765b11e667eab05e48b45` | **unchanged** `3305c144…` |
| `data/livebench.json` | `e9d9f6a25488673a450dda400df9f12bb28b4146079240e03969d8ed63a1ce52` | **unchanged** `e9d9f6a2…` |
| `research/2026-12-27-refresh/coverage/coverage-2026-12-27.json` | `e95c7cfbe969e85bbbdf648290427d4cdd30c9879ee71500be4558d76927769e` | **unchanged** `e95c7cfb…` |
| `research/2026-12-27-refresh/coverage/leaf-searches.json` | `43c6c34af1443bead963d59dc3a505e1d5c3a62484063303821108853a1afd4e` | `e2e6ca8f1d0a4be525194835e0ed93e22023e45a11d07bcdc55898396cf9b7af` |
| `data/leaf_evidence.json` | `907c4603a4265d3025d9510ef326f66f0f7f2cfb6f817cea9c6666a7045e9bd7` | `2389282e81649dd6a4861cea37297ac92ca31b9657ae5293789187cb36e45adf` |
| `…/coverage/web-search-results-2026-12-27.json` | `945f40bfbb8a79cdc7ac124cac64106e8cd5ed4031e26188b15ad00ffc77c2c1` | **unchanged** `945f40bf…` |

Second apply: 0 added / 0 replaced / 119 kept-identical. Final test run after the second rebuild: **15 passed**.

## Diff summary (parsed-JSON, before copies in `/private/tmp/fw3ar1/before/`)

- **`data/swe_tracks.json`: exactly one field** — `sources.argoBench.updatedBasis` gained ` (data chunk B622PqOf.js)` (fix 3). `vulcanBench.updated` unchanged at `2026-12-15` (fix 2 is behaviour-identical on this capture); no record/source/metric changes.
- **`leaf-searches.json`: exactly 12 leaf diffs, all `.reason` strings** on injected `vulcanbench.com` candidates in the six `gpt-6.3-astra*` / vulcanBench searches; new reason e.g. `the board's own page; carries no exact-configuration value of this leaf for GPT-6.3 Astra, effort low (coverage cell: absent). In this run: see i28-websearch-log.md Q19. [Bing run, query Q19, open-web-search.md]`. No other candidate, query, source or search field changed; candidate/search counts unchanged (119 searches, 1,535 injected).
- **`data/leaf_evidence.json`: only `searches`** — same 257 (modelId, leaf) pairs; the same six searches differ, each by exactly 2 `.reason` strings; every other top-level key (`schemaVersion`, `observedAt`, `rule`, `openWebRule`, `supplementsNote`, `cognitionCapture`, `supplements`, `sourceRegistry`) parsed-equal to before, and `cognitionCapture`/`supplements`/`sourceRegistry` still equal to HEAD.
- **`data/bug_hunt.json` unchanged** (hash above); `bug_hunt_scoreboard.json`, `livebench.json`, `coverage-2026-12-27.json` likewise byte-identical.

## Files changed (owned files only)

- `research/2026-12-27-refresh/third-party/e4b/build_third_party.py` — `swe_tracks_document()` (fixes 2, 3).
- `research/2026-12-27-refresh/coverage/inject_web_candidates.py` — `BOARD_DOMAIN`, `LEAF_BOARD_KEY`, `coverage_status()`, `main()` default + board-domain branch (fixes 5, 6).
- `research/2026-12-27-refresh/coverage/README.md` — Checks command + injector row (fix 5).
- `research/2026-12-27-refresh/notes/wbs3a-notes.md` — Deviation 1 (line ~138) + Open question 2 (line ~165) (fix 5). No other note text touched; prior hashes quoted in the notes are the round-0 record and were left as written.
- `tests/test_third_party_20261227.py` — `subprocess` import; fix-2/fix-3 asserts in `test_sources_updated_…`; c69cd76e baseline + fresh-count assert in `test_fresh_bug_hunt_…` (fixes 2, 3, 4).
- `tests/test_coverage_20261227.py` — `urllib.parse` import; `BOARD_DOMAIN`/`LEAF_BOARD_KEY`/`_coverage_status` + two new tests (fixes 5, 6). 13 → 15 tests.
- Regenerated by the builders/injection/apply only (no hand edits): `data/swe_tracks.json`, `coverage/leaf-searches.json`, `data/leaf_evidence.json`. (`bug_hunt.json` rewritten byte-identically by the builder.)
- This report: `research/2026-12-27-refresh/run/f-w3a-r1.report.md` (the `run/` directory did not exist; created for this report per the brief's path).

## Deviations from the plan / triage wording

1. Fix 2 uses a local `vulcan_capture` variable instead of the triage's inline `json.loads(...)["boardUpdated"]` one-liner — same read, matches the file's `aicd_capture`/`argo_rows` locals. No behavioural difference.
2. Fix 3 appends ` (data chunk B622PqOf.js)` (triage's “or simply” option) rather than deriving a parenthetical from `argo/rows.json` `source`. The chunk name is thus a builder literal exactly as the PLAN names it; if a future capture changes chunk, the PLAN/test must change with it (the new test would go red on the built string only if the builder literal were changed without the test — noted as a known limit of the accepted minimal fix).
3. Fix 6's board-domain map also covers the other leaves (not only vulcanBench), per the triage's general rule (“when the candidate's host is the leaf's own board domain”). Effect on this run's data is exactly the 12 vulcanBench strings; AA-domain pages in non-AA searches deliberately keep the boilerplate (truthful there). The test pins both sides.
4. Fix 4's test cannot be red against the current builder (the builder was right; the baseline was wrong). Recorded as a 0-vs-12 probe, not as a pytest red. The test is stronger now: it fails if the fresh branch regresses or if the fresh count drifts from 12 at this pin.
5. The historical hashes quoted inside `notes/wbs3a-notes.md` (round-0 run outputs) were not rewritten — they are the record of the round-0 runs; this report carries the round-1 hashes.

## Open questions for the Orchestrator

None blocking. For the Verifier: the round-1 criterion “`bug_hunt.json` unchanged” holds byte-for-byte; “leaf files only reject-reason strings for board-domain candidates” holds (12 strings in `leaf-searches.json`, propagated to the same 12 in `leaf_evidence.json`); “swe_tracks.json only `argoBench.updatedBasis`” holds (1 field). The one judgement call to check is deviation 3 (AA-domain-in-non-AA-search boilerplate retained) — if the Verifier prefers those pages to also get a board-page reason, that is a one-line domain-map change in `inject_web_candidates.py`, but it would widen the diff beyond the triage's “leaf's own board domain” rule.
