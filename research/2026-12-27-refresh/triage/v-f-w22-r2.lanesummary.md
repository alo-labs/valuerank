Recheck complete. Report: `research/2026-12-27-refresh/triage/v-f-w22-r2.report.md` (only worktree file written; probes in `/private/tmp/vfw22r2/` deleted).

**Medium-1 closed, independently reproduced:**
- Owned test's only git calls are HEAD-only (`:167-171`, `:189`); all `303f73b8` mentions are comments/docstrings/dict keys. Each of the four literals equals `git show 303f73b8:<src> | shasum -a 256`, the `aa/pins/` file hash, and the `PREV_*_SHA256` constant in `build_inputs.py:38-44`.
- History-free copy (one commit, `303f73b8` absent) and a stronger depth-1 clone both: **19 passed** (both build_inputs test files). One-space pin mutation → red at `:116`; literal-only and `build_inputs.py`-only mutations also red → assertions not weaker (both constants and literals triple-checked).
- Scope: owned test untracked so not git-diffable, but mtimes/hashes corroborate single-file change. Sibling refresh tests: no non-HEAD git calls (`c69cd76e` only in comments/JSON fields; `conftest.py:26` is revision-free `ls-files`).

**Findings:** Critical/High/Medium: none. Low-1: provenance now rests on duplicated literals (optional direct `PREV_COHORT_SHA256` assert). Low-2: HEAD tests need a `.git` dir (fine at CI depth 1, proved green).

**Fixer score: 4/5** — minimal correct fix, honest self-disclosure, all claims reproduced; docked for grep-only sibling check.

Bottom line: PASS

<!-- tool calls: {"ctx_read": 6, "bash": 16, "write": 1} -->
