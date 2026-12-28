**Verdict: PASS** — report written to `research/2026-12-27-refresh/triage/v-w3c-tb4.report.md` (only worktree file touched; probes in `/private/tmp/vw3c/`).

**1. Scrape identity — PASS**
`sha256(data/tb4-scrape.json) = edb7d18a…d8ad` = third-party capture; `cmp` identical. Gitignored (`.gitignore:47`) as planned.

**2. TB4 rebuild + matches — PASS**
`VALUERANK_NOW=2026-12-26T23:20:35.777Z python3 -m valuerank.build_tb4 data/tb4-scrape.json <tmp>` → byte-identical to `data/tb4.json` (sha256 `debb27d9…23da`, also on 2nd run and with system python3). `rowN=63, cohortN=41, matchedN=9`; cohort sha256 `ce013b3c…47002`. Independent family+effort re-derivation (Claude-prefix normalised — literal displayName match gives only 6) yields exactly the 9 `cohortRows`: `claude-fable-5-2, claude-opus-5-6, claude-sonnet-5-6, gemini-4-neon, gpt-6.1-sol, gpt-6.2-astra, gpt-6.2-sol, gpt-6.3-astra, muse-ember-1-1-xhigh`. No missed exact rows; all 32 unmatched configs have only different-effort same-base rows (e.g. Luna/Terra `(max)` vs low/med/high), cross-version rows correctly unmatched, `COHORT_ALIAS={}`. `rowsWithoutCostN` 1→0 legitimate: Dec-17 sole null was Muse Spark 1.3; new scrape prices all 63 rows (Spark `$2.0k`).

**3. Tests — PASS**
`.venv/bin/python3 -m pytest tests/test_tb4_20261227.py tests/test_build_tb4.py tests/test_build_bug_hunt_board.py -q` → **68 passed** (1+54+13). Probe with HEAD Dec-17 `tb4.json` in `/tmp`: test **fails** at `tests/test_tb4_20261227.py:12` (`capturedAt='2026-12-17…'`), reproducing executor red — real behavioural test.

**4. Bug Hunt board — PASS**
`--commit f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb` = ls-remote HEAD, matches PLAN `BUG_COMMIT`; `--read-at 2026-12-27T07:39:19Z` = `readAt.txt`; tmp rebuild byte-identical (sha256 `ab1d2abf…a5cf8`, twice); `boardUpdated=2026-12-25` = benchmark `meta.updated`. File carries **no** O170 scale field (correct — builder emits none); every-run maxima from live benchmark are planted 64.7 / unplanted 149 (same live-only; setters both live). Note: release scale is read from 3a scoreboard (`value_v3.py:1105`), still Dec-17 in worktree — cross-lane, flagged in report, not a 3c defect.

**5. Scope — PASS**
Owned files only: `M data/tb4.json`, `M data/bug_hunt_board.json`, `?? tests/test_tb4_20261227.py`, gitignored `data/tb4-scrape.json`; builders diff vs HEAD = 0 lines; mtimes cluster 19:27–19:28 vs other lanes.

**Objections:** Critical/High/Medium: none. **Low-1** `tests/test_tb4_20261227.py:18-21` derives expected from live `EXACT_ALIAS` and doesn't pin `cohortN`/`rowsWithoutCostN`/literal ids — fix: add three asserts (exact text in report). **Low-2** executor's `VALUERANK_NOW` on bug-board command is a no-op (builder reads no clock; verified byte-identical without it) — report hygiene only, no code fix.

<!-- tool calls: {"ctx_read": 12, "bash": 19, "write": 1} -->
