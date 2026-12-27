# M1-rung2 fixer report — v-f-w22-post M1/M2/L1 + v-w22-apply L1–L4

## (a) v-f-w22-post

### M1 — pins byte-exact to 303f73b8, sha-asserted
- **Files:** `research/2026-12-17-ember-1-1-admission/aa/aa_reconciliation_inventory.json` (overwritten with `git show 303f73b8:data/aa_reconciliation_inventory.json`, sha `e64b8750…bf6`; old Dec-17 proposal sha `aefa7170…7896` recorded in the `build_inputs.py` provenance comment — it was the pre-fixup proposal, the 303f73b8 blob is the post-`post_apply_fixups` applied file, differing only in 3 `requiredFamilyModelId` lines); `footnote_register.json` pin extracted likewise (byte-identical already, sha `9d4f3f2f…eda`, no git diff); manifest pin unchanged (`b459d0d7…a36`).
- **Symbols:** `research/2026-12-27-refresh/aa/build_inputs.py` — new `PREV_INVENTORY_SHA256`, `PREV_REGISTER_SHA256`, `PINNED_PREVIOUS_INPUTS`; `main()` pre-flight now loops all three pins and refuses naming the file before any write; false "byte-identical" comment (old :30-32) replaced with provenance note.
- **Red:** `.venv/bin/python -m pytest tests/test_build_inputs_manifest_reason.py -q` → `1 failed`: `AttributeError: module … has no attribute 'PREV_INVENTORY_SHA256'` (pins unasserted).
- **Green:** new `test_all_three_previous_inputs_are_pinned_to_exact_303f73b8_bytes` (pin-file shas **and** independent `git show 303f73b8:` blob shas) + `test_pinned_inventory_header_fields_match_current_output_headers` (5 read header fields equal current output → output-neutral) pass. Real reruns: `aa_reconciliation_inventory.json`, `coding_agents_manifest.json`, `manifest-proposal.json` byte-identical to pre-lane baseline — no output byte changed, so no STOP.

### M2 — copied-tree guard test now real (`tests/test_build_inputs_1_2b.py:84-118` replaced)
- **Symbols:** `_copied_tree()` now copies all three pins (plus Dec-17 cohort.json); `_run_copied()` symlinks the real `valuerank/` package (first harness attempt with an empty stub `valuerank/` failed on import — test-harness bug, fixed before recording behavioural red); parametrized `test_mutated_pin_refuses_naming_the_pin_and_writes_nothing[×3 pins]` (1 flipped byte → exit ≠0, pin named, no `FileNotFoundError`, no writes) and `test_intact_pins_rerun_idempotently_in_copied_tree(two runs, identical shas)`. Module docstring updated (old guard described as replaced by pins).
- **Red:** `.venv/bin/python -m pytest tests/test_build_inputs_1_2b.py -q` → inventory/register mutation cases failed behaviourally (`assert 0 != 0` — run exited 0 and wrote outputs; manifest-pin case already passed). Idempotent case passed pre-fix by design (behaviour to preserve).
- **Green:** all cases pass (see sweep below).

### L1 — stale "against data/…" basis text
- Docstring :9 now "diff vs the pinned 303f73b8 manifest copy"; footnote-proposal basis (:322) now names the pinned register + sha. Regenerated `footnote-proposal.json` differs from baseline in **that one basis line only** (`alreadyRegistered`/`newNotes`/`allSurfaces` all equal — verified by JSON comparison).

## (b) v-w22-apply Lows (`verify_aa.py`)

- **L1 literal-ban:** `research/2026-12-27-refresh/aa/test_verify_aa.py` (existing verify_aa test file) — `test_verify_source_has_no_count_literals_or_old_folder_paths` now bans `==\s*13\b`, `\b108\b`, `\b164\b` and proves the patterns bite on synthetic `len(retained) == 13, "all 108 circles"` that the old token list missed (demonstrated: old tokens `[]`). Source was already clean — guard-tightening, no `verify_aa.py` literal changed (labelled retrospective-guard, not a behavioural red on repo tests).
- **L2 malformed exact rows:** `verify_aa.py::vanished_problems` now rejects exact rows with no `configurationId` anywhere (row or `exactRegistrations`), reason or not; prior unreasoned-exact rule unchanged. **Red:** `test_vanished_malformed_exact_row_without_any_configuration_id_fails` → `assert []` (problems empty). **Green:** passes; well-formed exact+reason still passes.
- **L3 nits (erratum only, no code change):** 215 (executor's own command, `notes/wbs2.2-notes.md:105`) vs 216 (verifier's wider selection) — neither asserted anywhere; flag string is `"left cohort"` in the retained-row reason while `chartTier` is `"retained"` (`verify_aa.py` keys on the latter). Recorded in erratum.
- **L4 retained-source deviation:** `PLAN.md` **not** edited. Erratum text (verbatim in `research/2026-12-27-refresh/notes/wbs2.2-erratum.md`): retained is read as three-way id-set equality (cohort / `aa_frontier_capture.json` / `aa_reconciliation_inventory.json`) because neither proposal nor chart carries a retained count — stronger than a count, still literal-free; proposed PLAN wording included in the erratum for the next revision.

## Acceptance sweep
- `.venv/bin/python -m pytest tests/test_build_inputs_1_2b.py tests/test_build_inputs_manifest_reason.py research/2026-12-27-refresh/aa/test_verify_aa.py -q` → **28 passed, exit 0**.
- `python3 -I research/2026-12-27-refresh/aa/verify_aa.py` → **ALL PASS**.
- `python3 -I build_inputs.py` run twice on the real tree → identical sha256s (`IDEMPOTENT OK`); counts unchanged **26/1/0**, cohort tiers 17/11/13, **41** models; `cohort.json` sha `ce013b3c…e47002` (never regenerated).
- Byte comparison vs pre-lane baseline: research outputs identical except the intentional `footnote-proposal.json` basis line. `data/aa_metrics.json` + `data/coverage_matrix.json` vs HEAD differ **only** in `observedAt` (08:04:32Z→08:13:56Z, pre-existing from f-w22-post; this lane did not rerun `build_aa_metrics`/`apply_aa`, so `data/*` was untouched — `git diff --stat` for this lane: `build_inputs.py`, `verify_aa.py`, `test_verify_aa.py`, `test_build_inputs_1_2b.py`, `footnote-proposal.json` (1 line), Dec-17 inventory pin (3 lines), new `wbs2.2-erratum.md`, extended untracked `tests/test_build_inputs_manifest_reason.py`).

## Deviations / open questions
1. Pin location is the **existing** Dec-17 research copies (manifest pin's location), per brief — this overwrites the historical Dec-17 inventory *proposal* copy (old bytes recoverable from git; old sha preserved in the `build_inputs.py` comment). Orchestrator to confirm this is acceptable vs a side directory.
2. `notes/wbs2.2-notes.md:105` still records "215 passed" — not an owned file this lane; erratum records the nits. Owner may amend.
3. PLAN revision should adopt the L4 erratum wording (PLAN untouched per instruction).
4. One self-inflicted syntax error during implementation (dropped comma in the basis string) was caught immediately by the test suite and fixed; final files pass `ast.parse` via the green runs above.

<!-- tool calls: {"ctx_read": 10, "read": 3, "bash": 43, "edit": 8, "write": 1} -->
