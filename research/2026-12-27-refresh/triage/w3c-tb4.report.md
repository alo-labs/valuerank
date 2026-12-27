**Report — WBS 3c + `data/bug_hunt_board.json` row (2026-12-27 refresh)**

Files changed (owned only):
- `data/tb4-scrape.json` — copied from `research/2026-12-27-refresh/third-party/tbench/tbench-scrape-2026-12-26.json` (sha256 `edb7d18a…d8ad`, both identical; gitignored, not shown by `git status`).
- `data/tb4.json` — rebuilt by `valuerank.build_tb4`.
- `data/bug_hunt_board.json` — rebuilt by `valuerank.build_bug_hunt_board`.
- `tests/test_tb4_20261227.py` — new test.

tb4 (3c):
- Clock note: `valuerank/clock.py` `iso_z()` truncates microseconds, so `VALUERANK_NOW=2026-12-26T23:20:35.777Z` emits `observedAt == "2026-12-26T23:20:35Z"`; `source.capturedAt` is the scrape's raw `scrapedAt` (`2026-12-26T23:20:35.777Z`). Test asserts that exact form.
- Red: `.venv/bin/python3 -m pytest tests/test_tb4_20261227.py -q` → FAILED `assert doc["source"]["capturedAt"].startswith("2026-12-26")` with `'2026-12-17T04:52:05.303Z'` (stale Dec-17 build) — behavioural, not import/env. (System `python3 -m pytest` has no pytest module; `.venv/bin/python3` is the working interpreter, same test.)
- Green: `VALUERANK_NOW=2026-12-26T23:20:35.777Z python3 -m valuerank.build_tb4 data/tb4-scrape.json data/tb4.json` (twice, sha256 `debb27d95e22ef37117eeba6e2e1aef2352b4b590bb1d5b48d9017f3e2b823da` both runs). Counts: rows 63, cohortN 41, **matchedN 9** (`claude-fable-5-2, claude-opus-5-6, claude-sonnet-5-6, gemini-4-neon, gpt-6.1-sol, gpt-6.2-astra, gpt-6.2-sol, gpt-6.3-astra, muse-ember-1-1-xhigh`), providerClaimN 0. Test then passes (1 passed).

bug_hunt_board:
- `valuerank/build_bug_hunt_board.py` takes the board JSON as an argument and does **not** read `data/bug_hunt.json`, so WBS-3a lane output was not a dependency; proceeded without waiting.
- Command (per module docstring Usage): `VALUERANK_NOW=2026-12-27T07:39:19Z python3 -m valuerank.build_bug_hunt_board research/2026-12-26-bug-hunt-ranking/benchmark.json --commit f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb --read-at 2026-12-27T07:39:19Z data/bug_hunt_board.json` (commit from `ls-remote.txt` HEAD line, read-at from `readAt.txt`). Twice byte-identical: sha256 `ab1d2abf707017466745117e2a042071125eb91b8e2073870c05a10303ca5cf8`. Result: boardUpdated 2026-12-25, boardRows 278, liveRows 191, pricedRows 187, frontierRows 13.

Existing tests: `.venv/bin/python3 -m pytest tests/test_build_tb4.py tests/test_tb4_20261227.py tests/test_build_bug_hunt_board.py -q` → **68 passed** (all dots, no failures).

Deviations: none substantive. Used `.venv/bin/python3` for pytest (system python3 lacks pytest). No other files touched; no commits.

<!-- tool calls: {"ctx_read": 3, "ctx_grep": 1, "bash": 10, "write": 1} -->
