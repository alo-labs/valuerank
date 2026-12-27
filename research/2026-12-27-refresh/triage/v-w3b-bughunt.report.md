# Verifier report — WBS 3b (Bug Hunt dated board capture)

## Verdict: **PASS**

Plan item (verbatim, `research/2026-12-27-refresh/PLAN.md:285-286`):

> 3b. create research/2026-12-26-bug-hunt-ranking/ (benchmark.json byte-identical to the pinned f74fd0b file, the `git ls-remote` output naming the commit, the read instant) before build_bug_hunt_board runs.

No Critical, High, or Medium objections. Two Low, non-blocking notes below.

---

## Evidence

### (1) Artefacts exist; sha256 recomputed matches pinned file and report

Command:
```
ls -R research/2026-12-26-bug-hunt-ranking/
shasum -a 256 research/2026-12-26-bug-hunt-ranking/benchmark.json \
             research/2026-12-27-refresh/third-party/bughunt/benchmark.json
cmp research/2026-12-26-bug-hunt-ranking/benchmark.json \
    research/2026-12-27-refresh/third-party/bughunt/benchmark.json
```
Observed:
```
benchmark.json
ls-remote.txt
readAt.txt
6fc230c41349d4dfed4f5e9e8e5572461deb9c2d71f703ab1bee071ca7a1b30f  research/2026-12-26-bug-hunt-ranking/benchmark.json
6fc230c41349d4dfed4f5e9e8e5572461deb9c2d71f703ab1bee071ca7a1b30f  research/2026-12-27-refresh/third-party/bughunt/benchmark.json
CMP_OK identical
```
Matches the Executor report's claimed sha256 (`6fc230c4…a1b30f`, 1,301,809 bytes) exactly. `readAt.txt` content `2026-12-27T07:39:19Z` corroborated by file mtime in UTC (`2026-12-27T07:39:19Z`; local `+1100`).

### (2) Upstream re-checked live; pinned commit still HEAD; fetched bytes identical

Commands:
```
git ls-remote https://github.com/phuryn/bug-hunt-bench
curl -fsSL https://raw.githubusercontent.com/phuryn/bug-hunt-bench/f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb/data/benchmark.json -o /private/tmp/w3b-verify/benchmark.json
diff -u research/2026-12-26-bug-hunt-ranking/ls-remote.txt <fresh ls-remote>
cmp /private/tmp/w3b-verify/benchmark.json research/2026-12-26-bug-hunt-ranking/benchmark.json
cmp /private/tmp/w3b-verify/benchmark.json research/2026-12-27-refresh/third-party/bughunt/benchmark.json
```
Observed:
```
f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb	HEAD
f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb	refs/heads/main
832a88116d9b06713da4c2db8d70c7d3f4b66359	refs/pull/1/head
f221e4e6a7972144f98014a7914c21c85898ab30	refs/pull/4/head
EXIT:0
LSREMOTE_FILE_IDENTICAL
CMP_FETCHED_vs_CAPTURE_OK
CMP_FETCHED_vs_PINNED_OK
```
Fetched file: 1,301,809 bytes, sha256 `6fc230c41349d4dfed4f5e9e8e5572461deb9c2d71f703ab1bee071ca7a1b30f`. HEAD has **not** moved; saved `ls-remote.txt` is byte-identical to a fresh run. No difference to record.

### (3) Omitted git-log file — plan does **not** require it

- Plan `grep -n "git-log"` over `PLAN.md`: no hits; 3b (line 285-286) lists only `benchmark.json`, the `git ls-remote` output, and “the read instant”.
- Brief was conditional: “git-log file only if relevant”.
- Code readers: `grep -rn "git-log" valuerank/ tests/ …/test_bug_hunt_dated_dir.py` → exit 1 (no hits). `valuerank/build_bug_hunt_board.py` `build()` reads only the board dict (`meta`, `runs`) and validates commit/read_at formats; `tests/test_build_bug_hunt_board.py:121-126` globs `*-bug-hunt-ranking` and reads only `benchmark.json`, `readAt.txt`, `ls-remote.txt`.
- The Dec-16 dir's `git-log-since-f2a0768.txt` is therefore precedent, not a requirement.

**Not a FAIL.** No fix needed.

### (4) Owned test re-run green

Command:
```
.venv/bin/python -m pytest research/2026-12-27-refresh/third-party/tools/test_bug_hunt_dated_dir.py -q
```
Observed: `. [100%]`, exit `0` (single test passed). The test asserts the three files exist, `readAt` matches `\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z` and parses, `ls-remote.txt` names `f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb`, and `benchmark.json` sha256 equals the pinned third-party file. (The claimed red run cannot be re-executed without deleting the owned dir; the test's `assert (DIR / n).is_file(), n` is consistent with the reported `AssertionError: benchmark.json`.)

Scope attribution: `git status --porcelain -- research/2026-12-26-bug-hunt-ranking research/2026-12-27-refresh/third-party/tools/test_bug_hunt_dated_dir.py data/bug_hunt*.json` shows only the two new owned untracked paths; `data/` untouched, builder not run — as required.

### (5) O170 inputs readable from the capture

Script (python3 -I) over the capture's `runs[].fixed` / `runs[].extras`:

```
all runs n=278: maxPlanted_fixed=64.7  maxUnplanted_extras=149.0  sum=213.7
live (not superseded) n=191: maxPlanted_fixed=64.7  maxUnplanted_extras=149.0  sum=213.7
planted setters: GPT-6.3 Astra (max effort) - mean of 3 (fixed=64.7)
unplanted setters: Opus 5.6 (max effort) - mean of 3 (extras=149)
meta.updated=2026-12-25  planted_total=105
```

**Largest planted = 64.7; largest unplanted = 149** (O170 scale sum = 213.7). Identical over all 278 runs and over the 191 live rows. Fields map directly via `build_bug_hunt_board.rescore` (`fixed`→planted, `extras`→unplanted) and `quality.bug_hunt_scale` (O170).

---

## Low notes (non-blocking)

1. **Low — expected interim red downstream.** `tests/test_build_bug_hunt_board.py::test_committed_snapshot_is_the_stage_output_of_the_archived_capture` now fails (`boardRows 278 != 254`, `readAt 2026-12-27… != 2026-12-16…`) because the new dir is the latest glob match while `data/bug_hunt_board.json` still holds the Dec-16 capture (`436b2f3…`). This is correct 3b sequencing (plan: create dir *before* `build_bug_hunt_board` runs; brief forbade running it). Exact later fix (integration lane, not 3b): `python3 -m valuerank.build_bug_hunt_board research/2026-12-26-bug-hunt-ranking/benchmark.json --commit f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb --read-at 2026-12-27T07:39:19Z` then re-run that test.

2. **Low — report wording.** Executor's “`git status` shows only the two owned paths” is inaccurate against the current full worktree (many parallel-lane changes). Scoped porcelain/diff above confirms this lane touched only its owned files. Fix: amend report wording to the scoped check; no artefact change.

<!-- tool calls: {"ctx_read": 4, "bash": 14} -->
