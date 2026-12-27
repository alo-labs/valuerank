# f-w22-post report — WBS 2.2/2.3 follow-ups closed

## v-w22-apply findings (read first, as instructed)
No Critical/High. Its **Medium M1** (pin the previous manifest to the `303f73b8` blob before any rerun, re-assert 26/1/0, re-apply) is exactly Task B — **fixed here**. Lows L1–L4 are in `verify_aa.py`/test wording (not my owned files) — not touched, flagged below.

## Task A — carried-stub name
**Evidence gathered before changing anything (no STOP condition):**
- `requestedName` is read nowhere in `valuerank/` except `capture_aa.py:81` (which writes it from mapping `displayName`). `build_aa_metrics.py` keys the snapshot by page `id`, reads `model`/`url`/`capture`, and takes `displayName` from the mapping (:405).
- Coding Agent matching (`exact_agent_records`, value_v3.py:1031) uses family + effort: family `"GPT-6.1 Sol"` + effort `max` matches `Codex - GPT-6.1 Sol (max)` regardless of displayName.
- Plan/price records key on id `gpt-6.1-sol` (56 hits in `plan_cost_routes.json`, 4 in `price_records.json`, zero displayName hits); `plan_routes.SOURCE_MODEL_IDS` keys on bare `"GPT-6.1 Sol"`. Bare-family keys for this id already exist in `exact_match.TB4_BASE_NAMES`, `bug_hunt_names`, and `build_scores` DEVELOPER/SHORT.

**Action:** ran `write_carried_stubs.py` — all 5 stubs now have `requestedName == mapping displayName`, slug/variant still asserted against the Dec-17 page. `git diff` on `aa-pages.json` is **exactly one line** (`"GPT-6.1 Sol (max)"` → `"GPT-6.1 Sol"`); the other 4 stubs and all other pages byte-unchanged. Sha `b846ef2b…` → `7b42e37198b0399509526483e215d4f37eac47a51b1bcc050c496e006ce30d4a`.

## Task B — M1 (TDD)
**Red:** `.venv/bin/python -m pytest tests/test_build_inputs_manifest_reason.py -q` → 3 failed (`AttributeError: manifest_other_reason`; pinned sha absent) — behavioural, pre-fix.
**Fix (`research/2026-12-27-refresh/aa/build_inputs.py`):** new `manifest_other_reason()` recomputes every non-exact row's reason from the current cohort (multi-model / cohort-family-other-effort / `model outside the cohort (O51)`), keeping a previous reason only when it is not one of the three generated reasons. Previous manifest pinned to `research/2026-12-17-ember-1-1-admission/aa/coding_agents_manifest.json` (sha256 `b459d0d7…a36` = `git show 303f73b8:data/aa/coding_agents_manifest.json`), asserted before any write; the superseded 1.2b guard is replaced by that assert. The inventory-header and footnote-register reads are pinned to the same Dec-17 copies (verified byte-identical to the `303f73b8` data blobs — zero output-byte change) so the rerun is fully idempotent.

## Regeneration chain (in order)
`write_carried_stubs.py` → `build_inputs.py` ×3 (identical sha256s each run) → `verify_aa.py` **exit 0, ALL PASS** → `apply_aa.py --dry-run` then apply (41/17/11/13) → `.venv/bin/python -m valuerank.build_aa_metrics` exit 0 (41 models, v5.1.1, observedAt `2026-12-27T08:13:56Z`).

**Byte changes, every one explained:** `aa-pages.json` + `data/aa/aa_v432_snapshot.json` (the one `requestedName` line); research+data `coding_agents_manifest.json` (exactly the 2 M1 reasons → `"model outside the cohort (O51)"`); `manifest-proposal.json` (basis text only — counts unchanged **26 new / 1 relabelled / 0 vanished**); `data/aa_metrics.json` + `data/coverage_matrix.json` (observedAt stamp only). `cohort.json` unchanged (`ce013b3c…47002`). `data/aa/coding_agents_manifest.json` == research copy; `aa_v432_snapshot` == `aa-pages.json` (cmp clean).

## Tests
- **Green:** `.venv/bin/python -m pytest tests/test_carried_stubs.py tests/test_build_inputs_1_2b.py research/2026-12-27-refresh/aa/test_verify_aa.py tests/test_build_aa_metrics.py tests/test_build_inputs_manifest_reason.py -q` → **96 tests, 0 failures** (junit-verified, exit 0).
- **Full suite:** 90 FAILED + 16 ERROR — **not** only the known manifest test. Causes (all in other lanes' territory, none in my owned files): build_scores fixtures stop at `LiveBench snapshot must contain exactly the current AA model cohort`; emit_docs `KeyError: 'frontierPhysics'` against the pre-refresh scores bundle; plus the known `test_the_manifest_registers_every_aa_row_and_matches_the_grammar`. The carried-stub failure is fixed.

## Deviations / open questions
1. Pinning the inventory/register reads (brief named only the manifest) — needed for true idempotence post-apply; proven byte-neutral. If the Orchestrator wants manifest-only pinning, revert those two lines.
2. `test_build_inputs_1_2b.py`'s copied-tree guard test still passes (pinned file absent → non-zero exit, nothing written) but its stated mechanism no longer matches the code — its owner should confirm/retire it.
3. v-w22-apply Lows L1–L4 (`verify_aa.py` literal-ban test, `vanished_problems` malformed-row case, count/wording nits) are not in my owned files — routed to their owner.
4. `build_scores.py` needs `"GPT-6.1 Sol"` in DEVELOPER/SHORT (it has both spellings already) — no action needed; noted only because the displayName change makes the bare key load-bearing at the next scores build (not my file).

Files changed (owned only): `build_inputs.py`, `tests/test_build_inputs_manifest_reason.py` (new), `aa-pages.json`, `coding_agents_manifest.json` + `manifest-proposal.json` (research), the 10 `apply_aa` data destinations (8 byte-identical), `data/aa_metrics.json`, `data/coverage_matrix.json`, `notes/wbs2.2-notes.md` (§5 appended). Other lanes' dirty files untouched. Nothing committed.

<!-- tool calls: {"ctx_read": 15, "bash": 39, "write": 1, "edit": 3} -->
