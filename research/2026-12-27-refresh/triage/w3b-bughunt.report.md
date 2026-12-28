**WBS 3b — report**

**Files created**
- `research/2026-12-26-bug-hunt-ranking/benchmark.json` — fetched from `https://raw.githubusercontent.com/phuryn/bug-hunt-bench/f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb/data/benchmark.json`
- `research/2026-12-26-bug-hunt-ranking/ls-remote.txt` — full `git ls-remote https://github.com/phuryn/bug-hunt-bench` output (4 lines, HEAD/`main` = `f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb`, unchanged — HEAD has not moved)
- `research/2026-12-26-bug-hunt-ranking/readAt.txt` — `2026-12-27T07:39:19Z` (real UTC instant at write)
- `research/2026-12-27-refresh/third-party/tools/test_bug_hunt_dated_dir.py` — one test asserting the three files exist, `readAt` parses as strict ISO UTC, `ls-remote.txt` names the full pinned SHA, and `benchmark.json` sha256 equals the pinned file.

No git-log file: the builder/test only read `benchmark.json`, `readAt.txt`, `ls-remote.txt` (`tests/test_build_bug_hunt_board.py:121-126` globs `*-bug-hunt-ranking`, reads those three; `build_bug_hunt_board.build()` validates the `YYYY-MM-DDTHH:MM:SSZ` format), matching the 2026-12-16 layout minus the optional git-log.

**Red:** `.venv/bin/python -m pytest research/2026-12-27-refresh/third-party/tools/test_bug_hunt_dated_dir.py -q` → `AssertionError: benchmark.json` (dir missing), 1 failed. (System `python3` has no pytest; used repo `.venv`.)
**Green:** same command after creating files → `1 passed`.

**sha256 match:** both files `6fc230c41349d4dfed4f5e9e8e5572461deb9c2d71f703ab1bee071ca7a1b30f` — new `benchmark.json` is byte-identical (`cmp` clean) to the pinned file at `research/2026-12-27-refresh/third-party/bughunt/benchmark.json`.

**Deviations:** none material. `git-log-since-*.txt` omitted (not read by builder/test; task said "only if relevant").

**Open questions:** none. `build_bug_hunt_board` not run; `data/` untouched; nothing else changed (`git status` shows only the two owned paths).

<!-- tool calls: {"ctx_read": 4, "ctx_ls": 1, "ctx_grep": 2, "bash": 5, "write": 1, "edit": 1} -->
