**Verdict: CONDITIONAL PASS** — report at `research/2026-12-27-refresh/triage/v-f-w22-h.report.md` (only worktree file written; scratch trees deleted, worktree outputs verified byte-identical to pre-run).

**H/M/L all independently reproduced:**
1. **Dec-17 clean** — `git diff --stat/--quiet HEAD`, status, untracked all empty; restored inventory hashes to HEAD `aefa7170…7896`.
2. **4 pins** in `aa/pins/`, each `cmp`-identical to its `303f73b8` blob and to the `PREV_*_SHA256` constants (`b459d0d7…`, `e64b8750…`, `9d4f3f2f…`, `5b52f232…`).
3. **No Dec-17 reads** — grep (only comments/prose remain) + my own instrumented trace in scratch: 11 reads, all HERE/pins, `DEC17_READS=0`. Fourth pin justified: `:361` read Dec-17 `cohort.json`; 303f73b8 `data/aa/` has no cohort blob, and the chosen blob equals HEAD's.
4. **L/M**: `:31` sha = recomputed HEAD sha; erratum `:26` says `circleCount` (108 in chart; `chartCount` absent).
5. **33 passed** (exact brief command), `verify_aa.py` ALL PASS, cohort `ce013b3c…e47002`, counts 26/1/0 and 41 (17/11/13).
6. **Idempotence in scratch copy**: 33 files identical pre → run1 (traced) → run2, and equal to worktree pre-run bytes.
8. **TDD red reconstructed** from fixer before-snapshots: all three new tests fail for the intended reasons (`chartCount` contained, `aefa7170...v7896` contained, pins under Dec-17).

**Findings:**
- **Medium-1 (condition): CI depth-1 failure.** History-free proof (rsync excl. `.git`, `git init`, 1 commit): `test_build_inputs_1_2b.py` fully green, but `test_previous_inputs_are_pinned_to_exact_303f73b8_bytes` fails — `git show 303f73b8:…` rc 128 at `test_build_inputs_manifest_reason.py:127`. CI is depth-1 (`actions/checkout@v4`, no `fetch-depth`) and collects this file (`testpaths=["tests"]`). Inherited pattern (pre-dates f-w22-h, who extended it to pin 4), but ≥Medium per rubric. Fix: drop live-git loop / skip without object / `fetch-depth: 0`.
- **Low-1:** `basis` strings `:292/:334` still cite Dec-17 paths (shas still true).
- **Low-2:** `build_cohort.py:98`, `write_carried_stubs.py:27` still read Dec-17 (out of owned scope).

**Rung assessment: adequate — score 4/5.** Caught the brief's missed `:357` read, disclosed deviations honestly, kept outputs byte-identical; marked down for the CI-depth test.

<!-- tool calls: {"ctx_read": 6, "bash": 21, "read": 2, "write": 1} -->
