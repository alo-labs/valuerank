# Release (WBS 7.2): the a15 refreeze-in-build, its guard and the pinned regeneration (v3.14.0)

Anchors: **a15**, frozen inside the one real-clock cutoff build (O65); previous a14 objects in
`previous-anchors/` for the O12 dual run. Follows the 2026-12-17 e4c precedent. Python is `python3`
throughout (the e4c convention; `docs/refresh-and-release.md` installs deps into `.venv` but its
commands also run under `python3` resolving to that environment).

| File | What |
|---|---|
| `refreeze.py` | The guarded a15 refreeze: refuses if any on-disk frozen file already carries `-a15` or `ANCHOR_POLICY["version"] != 15`; otherwise freezes each ranking inside the score build, then builds. `--rehearsal --pin <instant>` (scratch worktree only, outputs discarded), `--recover-before-stamp` (restore a14 from `previous-anchors/`, rerun unpinned) and `--recover-after-stamp <stamp>` (re-freeze pinned to the stamp) are the only admitted bypasses, each in its own state. |
| `regen.sh` | Pinned regeneration to `data/ranking_summary.json` `observedAt`: the three per-ranking dual runs against a14 (which are also the old-to-new bar bridge — `dual_run()` publishes each bar under both bar objects; there is no separate bridge command), `value_v3 scenarios`, `build_scores`, `aa_reconciliation`, `build:docs`, `generate:og`, `draft_figures render` + `check`. Before any step, `e184_check.py` compares each ranking's a14 `mainWorkload` with the current frozen file's: a changed ranking stops the script unless listed in `E184_TRACKS` (e.g. `E184_TRACKS="common aicd"`, after the disclosure is recorded), in which case its dual run is skipped with `E184: no dual run for <track>`; a listed ranking whose hashes match stops as a stale listing. |
| `e184_check.py` | The E184 pre-check helper called by `regen.sh` (tested in `tests/test_wbs72_refreeze_guard.py`). |
| `previous-anchors/` | The a14 anchor objects (`v3-2026-12-17-a14`, `-common`, `-aicd`) for the O12 dual run (`data/v3_dual_run*.json`). |

Run order (each step now, before the next — WBS 7.2a rehearsal first in a scratch tree, then 7.2b): every action first asserts that `valuerank.release.DATE` (parsed as "%B %d, %Y") equals the build's UTC day (current UTC day for `run`/`--recover-before-stamp`, the pin's UTC day for `--rehearsal`, the stamp's UTC day for `--recover-after-stamp`) and refuses, writing nothing, otherwise.

1. `PYTHONPATH=. python3 research/2026-12-27-refresh/release/refreeze.py` — once, on the real clock
   (the rehearsal is the same script with `--rehearsal --pin <planned cutoff>` in a scratch worktree).
2. `bash research/2026-12-27-refresh/release/regen.sh` — pinned to the stamped instant.
3. After regen.sh, re-pin `tests/conftest.py` `pinned_clock` and the literals asserting it and the anchorVersion literals (e.g. tests/test_e4c_release.py:179) (PLAN 7.2b).
   regen.sh already runs these PLAN 7.4 steps: `aa_reconciliation`, `build:docs`, `generate:og` and
   `draft_figures render` + `check`. PLAN 7.4's remaining steps (`reconcile:aa`, `build:publication`,
   `draft_figures`) still run afterwards under the same pin.

Operator note: do not start the cutoff build (step 1) within a few minutes of 00:00 UTC. `build_scores`
reads `observedAt` and `release_day` sub-second apart, so a UTC midnight between the two reads would stamp
`frozenAt` one day after the `observedAt` date, and `--recover-after-stamp <observedAt>` would then refuse.

Recovery (7.2b; see `refreeze.py --help`):

- A crash mid-freeze (some but not all three frozen files carry `-a15`, or one is truncated while another
  is still a14 or absent) is a
  before-stamp failure: recover with `--recover-before-stamp`. It restores all three a14 files
  from `previous-anchors/` (checking `-a14` and sha256 first) and reruns unpinned. It is refused
  only when all three files carry `-a15`, which is a complete stamp and goes to `--recover-after-stamp <stamp>`.
- `--recover-after-stamp` and `--rehearsal --pin` need a full ISO instant with a time component (the
  `observedAt` of `data/ranking_summary.json`). A bare date is refused because it would pin midnight.
- Manual fallback, only if `--recover-before-stamp` refuses an unreadable file because every readable
  file is `-a15`: inspect `data/v3_frozen*.json` by hand before doing anything. Copy
  `previous-anchors/v3_frozen*.json` into `data/` only if `data/ranking_summary.json` still carries the
  pre-refresh `observedAt` (no stamp was written), then run `--recover-before-stamp`. If a new
  `observedAt` was written (the stamp exists), no admitted path covers the state: stop and escalate.
