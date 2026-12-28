# v-f-w22-r2 — recheck of WBS 2.2 after fixer f-w22-ci (Sonnet High)

Verifier/Assessor recheck of prior Medium-1 in `v-f-w22-h.report.md`. Read-only on the worktree except this report; all probes in real copies under `/private/tmp/vfw22r2/` (deleted after use). Fixer report (`f-w22-ci.report.md`, identical to the lane copy) claims: live `git show 303f73b8` loop replaced by four literal sha256s, history-free green, one-byte pin mutation red, no other file touched, other tests checked by grep only.

## (1) Medium-1 closed — PASS

`tests/test_build_inputs_manifest_reason.py` now contains exactly four git subprocess calls, all HEAD-only and depth-1-safe:

- `:167` `git diff --quiet HEAD -- <DEC17>/`, `:168` `git diff --stat HEAD -- …`, `:171` `git ls-files --others …`
- `:189` `git show HEAD:<DEC17>/aa/aa_reconciliation_inventory.json`

Every `303f73b8` occurrence (`:3, :25-28, :111-112, :122-133, :139, :146, :155`) is a comment, docstring, function name, dict key, or the `assert "byte-identical to the 303f73b8" not in source` check — no subprocess, no non-HEAD revision anywhere in the file.

The four literals (dict `:125-133`, and the `PREV_*_SHA` module constants `:24-28`) each equal all three independent references I recomputed myself:

| pin file (`aa/pins/`) | sha256 | `git show 303f73b8:<src> \| shasum -a 256` | `build_inputs.py` constant |
|---|---|---|---|
| `coding_agents_manifest.json` | `b459d0d7…cab5a36` | `data/aa/coding_agents_manifest.json` → same | `PREV_MANIFEST_SHA256` `:38` → same |
| `aa_reconciliation_inventory.json` | `e64b8750…88e95bf6` | `data/aa_reconciliation_inventory.json` → same | `PREV_INVENTORY_SHA256` `:40` → same |
| `footnote_register.json` | `9d4f3f2f…121eda` | `data/aa/aa_footnote_register.json` → same | `PREV_REGISTER_SHA256` `:42` → same |
| `previous_cohort.json` | `5b52f232…7446287` | `research/2026-12-17-ember-1-1-admission/aa/cohort.json` → same | `PREV_COHORT_SHA256` `:44` → same |

Pin-file hashes (`shasum -a 256 aa/pins/*.json`) match the same values. CI context confirmed directly: `.github/workflows/ci.yml:22` is `actions/checkout@v4` with no `fetch-depth` (default depth 1), and `pyproject.toml:9` sets `testpaths = ["tests"]`, so this file is collected at depth 1 — exactly the prior failure mode.

## (2) History-free and depth-1 runs — PASS (independent reproduction)

In a real copy at `/private/tmp/vfw22r2/probe` (rsync excl. `.git`/`.venv`/caches/node_modules, then `git init` + **one** commit of the current tree; `303f73b8` absent, rc 128; `HEAD~1` does not exist), using `/Users/shafqat/projects/valuerank-refresh/.venv/bin/python`:

- `pytest tests/test_build_inputs_manifest_reason.py tests/test_build_inputs_1_2b.py` → **19 passed** (9 + 10), matching the fixer's counts.
- Stronger CI analogue: `git clone --depth 1 file://…/probe` (1 commit, `303f73b8` absent) → **19 passed**. The HEAD-only calls work at depth 1 because a checkout still has `.git` + `HEAD`; `tests/conftest.py:26` `git ls-files` likewise needs only index/worktree.
- Mutation: appending one space to `pins/previous_cohort.json` in the copy → sha `4713b466…564290` ≠ `5b52f232…`, **`test_previous_inputs_are_pinned_to_exact_303f73b8_bytes` FAILED** at `:116` (`AssertionError: previous_cohort.json`), as the fixer reported. Restored → green.
- Worktree run of the same two files → 19 passed; worktree files unchanged by my probes (owned test mtime/sha intact, scratch deleted).

## (3) Assertions not weaker — PASS

Same four pins, both constants and literals checked, in fact one respect stronger:

- Pin file == test `PREV_*` constant (`:114-116`) **and** == independent dict literal (`:137-138`, triple equality `actual == sha == expected_303f73b8_sha256[name]`, plus a key-set equality `:135` so a fifth/sixth pin cannot slip in unchecked).
- `build_inputs.py` module constants == test constants (`:118-120` for manifest/inventory/register; cohort constant covered via `test_every_pinned_previous_input_lives_under_aa_pins:160` sorted equality of `module.PINNED_PREVIOUS_INPUTS` vs test `PINNED_INPUTS`).
- Mutation-proved, not just read: (a) one-char edit to the dict literal only → red at `:138`; (b) one-char edit to `build_inputs.py` `PREV_COHORT_SHA256` only → red at `:160`. So a consistent-but-wrong edit to the test constants alone, or to `build_inputs.py` alone, is still caught. `build_inputs.py` also self-guards all four pin hashes at runtime (`:111-113`).
- Trade-off vs the old live loop: provenance to the `303f73b8` blob is now asserted by literals (verified equal by me above) rather than re-derived from git at test time. That is the accepted fix shape the prior report itself proposed ("drop live-git loop"); see Low-1.

## (4) Only that test file changed — corroborated, not git-provable

The test file is **untracked** (`?? tests/test_build_inputs_manifest_reason.py`, never committed), so no `git diff HEAD` can isolate the fixer's delta — an evidence limit, not a discrepancy. Corroboration: owned test mtime `20:20:30`, fixer report `20:22:23`, prior verifier report `20:19:34`; in that window no `aa/build_inputs.py` (20:10) or `aa/pins/*` (19:48) mtimes, and all pin hashes still equal the `303f73b8` blobs. Other 20:19–20:20 mtimes in the tree belong to parallel lanes. No evidence of any further change by f-w22-ci.

## (5) Other refresh tests — no non-HEAD git call

Grepped `tests/*2026*12*`, `tests/test_build_inputs*`, `tests/test_third_party_20261227.py`, `tests/test_wbs6_docs_2026_12_27.py`, `tests/test_draft_r249.py`, `tests/test_emit_docs_o127.py`, `tests/test_emit_docs_wording_2026_12_27.py` for subprocess/git/rev patterns and sha-shaped revisions:

- `test_third_party_20261227.py:24` — `c69cd76e` in a comment only.
- `test_wbs6_docs_2026_12_27.py:7` docstring mention; `:39` asserts the string appears in a JSON pin file's `source` field (a file read, not a git call).
- `test_build_inputs_1_2b.py:126` — subprocess runs `sys.executable build_inputs.py`, no git.
- `test_cognition_refresh_2026_12_27`, `test_coverage_20261227`, `test_plan_registry_20261227`, `test_price_records_2026_12_27`, `test_tb4_20261227`, `test_draft_r249`, `test_emit_docs_o127`, `test_emit_docs_wording_2026_12_27` — no git/subprocess hits at all.
- Whole `tests/` sweep: the only other `"git"` call is `tests/conftest.py:26` `git ls-files --cached --others` (no revision; depth-1-safe).

This confirms the fixer's grep claim; per his disclosure I did not run those other files history-free (brief scope for (2) was the two build_inputs files).

## Findings

- **Critical:** none. **High:** none. **Medium:** none — prior Medium-1 is closed (evidence above).
- **Low-1 (new, minor):** the `303f73b8` provenance link is now manual — the same four sha256s are duplicated in three places (test `PREV_*` `:24-28`, literal dict `:127-133`, `build_inputs.py` `:38-44`, cross-checked by tests) and a coordinated edit of pin + all copies would pass without equalling the historical blob. Related pre-existing nit: `module.PREV_COHORT_SHA256` is not asserted directly alongside the other three at `:118-120` (covered indirectly via `:160`, mutation-proved). Minimal fix (optional): add `assert module.PREV_COHORT_SHA256 == PREV_COHORT_SHA`; optionally keep a live `git show` check behind `fetch-depth: 0` as a belt-and-braces provenance test.
- **Low-2 (pre-existing, out of scope):** with `.git` removed entirely (stricter than CI), the two HEAD tests (`:164-173`, `:186-193`) fail with rc 128 — they require a repo, not history. Depth-1 CI checkouts have `HEAD`, proved green above. Optional fix: skip when not in a git work tree.

## Fixer rung assessment — 4/5

Correct, minimal, single-file fix with honest reporting: literals verified against `303f73b8` before claiming, self-disclosed the `git checkout -- .` mishap and redid the run from a fresh copy, and accurately labelled the other-tests check as grep-only. Every quantitative claim (9 history-free, 19 worktree, one-byte mutation red, `303f73b8` only in comments/docstrings) reproduced independently. Marked down one point for stopping at grep for sibling tests and for leaving the duplicated-literal provenance (Low-1) without noting the indirect cohort-constant coverage.

<!-- tool calls: {"ctx_read": 3, "bash": 13, "write": 1} -->

Bottom line: PASS
