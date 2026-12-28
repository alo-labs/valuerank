**Verdict: CONDITIONAL PASS** — report written to `/Users/shafqat/projects/valuerank-lanes/run/v-f-w22-m.report.md` (only file written; probes under `/private/tmp/vfw22m/`).

**Independent reruns:** pytest (1_2b + manifest_reason + test_verify_aa) → **28 passed, exit 0**; `verify_aa.py` → **ALL PASS, exit 0**.

- **(1) M1 PASS** — all 3 pins `cmp`-equal to `git show 303f73b8:<path>` (`b459d0d7…`, `e64b8750…`, `9d4f3f2f…`); sha-assert loop at `build_inputs.py:107-110` runs before any write; own copied-tree mutation probe: each flipped pin → rc=1, named, no FNF, no writes. No false provenance claim remains. *Low:* `:31` sha typo `aefa7170...v7896` (stray `v`).
- **(2) M2 PASS** — copied-tree cases behavioural: reverting the pin loop in a temp copy makes manifest/register cases exit 0 + write outputs (test fails); inventory case fails via the pin-naming assert (rc=1 from downstream `KeyError`). No FNF pass-through; idempotent case real (two runs, `_tree_shas` equal).
- **(3) L1 PASS** — docstring `:9` and basis `:330` updated; `footnote-proposal.json` vs HEAD differs only in `basis` (other 3 keys identical).
- **(4) verify_aa PASS except Medium** — L2: pre-fix rule returns `[]` on malformed exact row, new rule rejects it; L1 ban patterns absent from source, bite on synthetic. `PLAN.md` untouched (0-line diff). *Medium:* erratum `:26` says `chartCount` — field is `circleCount`; fix before PLAN adoption.
- **(5) PASS** — two real reruns byte-identical (22 files); counts **26/1/0**, 41 models (17/11/13); cohort sha `ce013b3c…e47002`; `aa_metrics`/`coverage_matrix` vs HEAD differ only in `observedAt`.
- **(6) HIGH — Dec-17 overwrite not acceptable:** only Dec-17 file differing from HEAD is `aa_reconciliation_inventory.json` (3 `requiredFamilyModelId` lines, this lane, 19:32). It rewrites the closed prior-release proposal record. Fix: restore it to HEAD bytes and relocate all pins to `research/2026-12-27-refresh/aa/pins/`, repointing `build_inputs.py:35` + test paths.
- **(7) Scope PASS** (owned set) apart from the §6 pin placement; other worktree diffs are other lanes'.

No Critical objections.

<!-- tool calls: {"ctx_read": 10, "bash": 11} -->
