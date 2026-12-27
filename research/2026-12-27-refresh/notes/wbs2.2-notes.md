# WBS 2.2 notes (2026-12-27 refresh)

Plan: research/2026-12-27-refresh/PLAN.md (rev 50), WBS 2.2 under "2. AA inputs".
WBS 2.1 done (aa-pages.json 5 carried stubs, missing-aa-leaves.md regenerated);
build_inputs.py was NOT rerun in this lane.

## 1. verify_aa.py — TDD (research/2026-12-27-refresh/aa/test_verify_aa.py, new)

Behaviours, per task:
- (a) Ember: chart-plotted Ember 1.1 names cross-checked against cohort.json,
  aa_mapping.json and configuration-map-proposal.json ids; no effort assumed.
  Real chart plots Muse Ember 1.1 (high), (xhigh) and (max), all frontier.
- (b) Carried pages (`"carried": true` in aa-pages.json) exempt from page/chart
  tolerance and per-page 7-day checks, printed reason
  "E370 Dec-17 carried stubs, no metrics".
- (c) Vanished manifest rows listed + inspected (id, label, prior classification,
  configurationId, reason); fail only if a vanished row was an exact registration
  (classification exact, or bound in manifest-proposal exactRegistrations) of a
  cohort configuration without a recorded reason. Real proposal: 0 vanished rows.
- (d) Expected counts read from manifest-proposal.json (new/relabelled/vanished)
  and chart-capture.json (circleCount/hovers); retained read from
  aa_frontier_capture.json + aa_reconciliation_inventory.json equality with cohort;
  circles read from chart + unmapped-circles.md header. No count literals.
  Docstrings updated to research/2026-12-27-refresh/aa/ (verify_aa.py, apply_aa.py).

Red (before implementation):
`.venv/bin/python -m pytest research/2026-12-27-refresh/aa/test_verify_aa.py -q`
→ 12 failed (all new tests), 0 passed behavioural. Key observed failures:
`AttributeError` on missing helpers (chart_points/ember_*/carried_*/vanished_*/
manifest_count_summary/…), plus verify_aa.main() itself failing for the intended
reasons on real data: "FAIL AA plots only Ember 1.1 (max) (got ['Muse Ember 1.1
(max)', 'Muse Ember 1.1 (xhigh)', 'Muse Ember 1.1 (high)'])",
"FAIL O145 retained == 9 (got 13)", "FAIL unmapped-circles.md covers all 164
circles", then `KeyError: 'intelligenceIndex'` at old verify_aa.py:68 on the
carried stubs. (One test assertion was corrected before the recorded red for a
tautology in my own source-literal check; it was not a weakening.)

Green:
`.venv/bin/python -m pytest research/2026-12-27-refresh/aa/test_verify_aa.py -q`
→ 13 passed.

Real run: `python3 research/2026-12-27-refresh/aa/verify_aa.py` → exit 0, ALL PASS.
Paste (abridged only for vertex lines; full run re-runnable):
- PASS cohort frontier == dotted-path vertices; PASS cohort near == O51 gap<=3
- PASS Ember 1.1 roster: chart plots ['Muse Ember 1.1 (high)', 'Muse Ember 1.1
  (max)', 'Muse Ember 1.1 (xhigh)'] == cohort/aa_mapping/configuration-map ids
- PASS Muse Ember 1.1 (high) (muse-ember-1-1-high) / (xhigh) (muse-ember-1-1-xhigh)
  / (max) (muse-ember-1-1) on dotted-path frontier
- PASS O145 retained == aa_frontier_capture/inventory retained (13 rows)
- PASS unmapped-circles.md covers all 108 circles (mapped 36, unmapped 72)
- PASS every non-carried cohort page within Index 0.5 / cost 1%; 5×
  "EXEMPT carried page …: E370 Dec-17 carried stub, no metrics" (tolerance + 7-day)
- PASS manifest diff complete (26 new / 1 relabelled / 0 vanished, read from
  manifest-proposal.json); vanished rows: 0 inspected individually
- PASS apply_aa.py clean in scratch; RESULT: ALL PASS

## 2. apply_aa.py --dry-run then apply (sha256 before/after)

Commands: `python3 research/2026-12-27-refresh/aa/apply_aa.py --dry-run` (exit 0;
10 files "(dry-run)", cohortRows 41, frontier 17, near 11, retained 13), then
`python3 research/2026-12-27-refresh/aa/apply_aa.py` (exit 0, same counts).

| destination | before | after |
|---|---|---|
| data/aa_frontier_capture.json | 8901d83af5a943c2d3c5e86a427a3a623b646f59df8381d726ef466b95ec0e5b | 6d52e5ee6444d2b2d81574e117730d3163c8ba0ad758969ab43268d453e377c6 |
| data/aa_reconciliation_inventory.json | e64b87506cd39a1b9ea5cadfc55d0e71baec32bfa9d0b86f1d680cec88e95bf6 | 4165135305d9353c9f095b0cdee5f15a51a5b9dd93f3e03d09c98627b7536307 |
| data/aa_mapping.json | ef693404a178dbffe3595641ed3ff99a7ffade96108d3fd09ed6c3105ef45ab3 | d97d360f47c048ae356e2cc87e723679c5d7f6dda2633da8fa4437cf8c4001b9 |
| data/aa/aa_extract.json | 54c24cd65fa803d12b9bb8ded5f8f4722b6eec53a2170535d1f58dd3b2b992dd | 2476e6c576214c2adeaa77b97f143beb4180da62a8cde684e3cfa437705964aa |
| data/aa/aa_v432_snapshot.json | 47f9c041acaa7a747a400a9a1e3c1cefd35caec9feb31dbb96068f691d38ce10 | b846ef2b262891e5e630b3540371d83ce21819269ed4dac6a0566c3af7202a88 (= aa/aa-pages.json sha from WBS 2.1 notes) |
| data/aa/coding_agents_capture.json | caf1b61235ee9d534c68b8b91d2f323dcd16c6d56781f9c3c1b0f65c39908d5f | 50272a70ff69e555e5abac47d65aaa9c403efc40f35a6dc4b7f097a64591871e |
| data/aa/coding_agents_manifest.json | b459d0d781fa4c22cc29b5e03c9b0f8e9cb17e1d163562a2018abd811cab5a36 | e6a78bc92cbe635b07e2aad786f6aa7bc7062fc06730c26210606fe9936f75d8 |
| data/aa/cost_charts_capture.json | 04862b515085f2f20022f040fc9f971ed07bf7c4de66c94bf136e054bf2a5f7d | e1085817f1250d38645cb3d11db4fcefc1f5472c60d715f13a5c97278e6ec6b9 |
| data/aa/aa_footnote_register.json | 9d4f3f2f92ea8c86d2c7f68310d6f20e0bc29b2e9979d07950a98efc7c121eda | 826522dc0615c7932890cfb8b2c92cde99c75bb24ae8595ba2666574560465b0 |
| data/v3_configuration_map.json | 2676dc2974531a4a85490263237723f2c4db9931a288c459e7b02d0e1640a936 | e38410f6e6fab3f74fa6b5a3c3ac59624b7ac7ae046b096bbc138f05138f63bb |
| data/aa_metrics.json (untouched by apply) | 7555a6002ee50fd4f2cf753ddac7899616a3f66ace4586efc7a7b58b791f9da8 | unchanged at this step |

Note: build_aa_metrics (step 3) also rewrites data/coverage_matrix.json
(sha 8b9e885e99e8287c629d5b03dc615926c4a37ffd152c2c26987e27f74d829631 after);
it is a build_aa_metrics output listed in that builder's "outputs", not written
by apply_aa.py. Flagged for the Orchestrator (not in apply's owned list verbatim).

## 3. build_aa_metrics regeneration

Command (repo root): `.venv/bin/python -m valuerank.build_aa_metrics` → exit 0,
models 41, primaryFields 13, additionalFields 5; missingPrimary for every field
is exactly the 5 carried ids (plus speed missing all 41, pre-existing).
data/aa_metrics.json sha after: bd2806591dc0c3fb22b61dc956c52c4babcf1e627633e965183970625f27f90c

- benchmarkVersion = "Artificial Analysis Intelligence Index v5.1.1"
- observedAt = 2026-12-27T08:04:32Z; sourceSnapshot data/aa/aa_v432_snapshot.json
  capturedAt 2026-12-26T23:04:25Z (new stamp, not 2026-12-17). Before: v5.0,
  observedAt 2026-12-17T06:00:00Z.
- metrics.frontierPhysics > 0 for 35 models; == 0 for gpt-6-luna-low; None for
  exactly the 5 carried ids.
- Carried ids (gpt-6.2-astra-xhigh, gpt-6.2-astra, gpt-6.1-sol,
  gpt-6.2-astra-medium, gpt-6.2-astra-high): zero numeric values in metrics or
  supplemental; intelligenceIndexStatus "missing"; no AA leaf, cost
  (aaEvalCost None) or indicative value. Their extraction.sourceObservedAt is
  2026-12-17T04:54:47Z (the stub capture stamp, E370) while the document stamp
  stays 2026-12-26/27.

## 4. Targeted tests

Command: `.venv/bin/python -m pytest tests/test_build_aa_metrics.py tests/test_carried_stubs.py tests/test_value_v3.py -q`
→ **2 failed, 215 passed**, 1 warning (pre-existing RuntimeWarning).

Failures (each attributed; no new cause admitted without flagging):

1. `tests/test_carried_stubs.py::test_writer_rebuilds_and_revalidates_a_corrupted_existing_stub`
   — cause: **the cutoff/move of the applied mapping (WBS 2.2 apply side-effect),
   not B/C in the wbs1-build-scores-pending sense.** The test loads
   `data/aa_mapping.json` and expects a rebuilt gpt-6.1-sol stub to equal the
   on-disk stub. apply_aa.py just replaced data/aa_mapping.json with the
   2026-12-27 research mapping, where gpt-6.1-sol displayName is 'GPT-6.1 Sol'
   (old data mapping: 'GPT-6.1 Sol (max)'); the on-disk stub (WBS 2.1) carries
   requestedName 'GPT-6.1 Sol (max)'. Mismatch is exactly that one field.
   Fix belongs to another owner (writer stub rebuild / mapping displayName
   provenance, or rerunning write_carried_stubs.py — forbidden here via
   "build_inputs.py must NOT be rerun" scope and owned-files list; tests/* and
   write_carried_stubs.py are not owned by this lane). STOP-and-report candidate:
   see Open questions. It passed before this lane's apply (WBS 2.1 notes:
   final acceptance all passed against the then-current data/aa_mapping.json).
2. `tests/test_value_v3.py::test_the_manifest_registers_every_aa_row_and_matches_the_grammar`
   — cause: **cause B/C family (pre-refresh scores bundle vs new manifest)** as
   described in wbs1-build-scores-pending.md "Blocked on pre-refresh data":
   the test iterates committed data/scores.json models (still pre-refresh,
   aaFrontierTier rows from the old bundle) and calls agent_record_for against
   the NEW data/aa/coding_agents_manifest.json applied here. First divergence:
   claude-opus-5-5 — scores bundle still lists it frontier, new manifest
   classifies 'Claude Code - Claude Opus 5.5 (Max, Default Fallback)' as other/
   "model outside the cohort (O51)" and exactRegistrations binds no Opus 5.5
   label, so registered=[] vs grammar=[that label] → ValueError O64.
   Resolves when scores are regenerated under the new cohort/manifest
   (WBS 3+ cutoff build), analogous to cause B (O36 cognition clock) / cause C
   (stale manifest in draft figures) entries. Not loosened here.

No other failures. tests/test_build_aa_metrics.py: all passed.

## Deviations / open questions

- Retained/circles sources: task said counts read from manifest-proposal.json
  and chart-capture.json; retained has no field in either, so retained is read
  from aa_frontier_capture.json retained + aa_reconciliation_inventory.json
  retainedRows (equality with cohort asserted), and circles from
  chart-capture.json circleCount/hovers + unmapped-circles.md header. No literals.
- data/coverage_matrix.json rewritten by build_aa_metrics (its declared output);
  not an apply_aa destination. Orchestrator to confirm ownership.
- OPEN (stop-and-report, step 4): carried-stub requestedName mismatch above.
  Options for its owner: (i) write_carried_stubs.py should take requestedName
  from the Dec-17 page/cohort displayName ('GPT-6.1 Sol (max)') rather than the
  new mapping displayName, then rerun writer (aa-pages.json + snapshot re-apply);
  (ii) new aa_mapping gpt-6.1-sol displayName should be 'GPT-6.1 Sol (max)'.
  Either needs a lane owning write_carried_stubs.py/aa_mapping generation.
  I did not edit either, nor tests/*.
- OPEN: manifest test failure expects scores regeneration (WBS 3+) before it
  can pass; confirms cause B/C attribution but should be re-checked by Verifier
  after the cutoff build.

## 5. Post-apply follow-ups (f-w22-post, 2026-12-27): carried stub name (Task A) + M1 (Task B)

Orchestrator decision (decisions.md 2026-12-27 08:08Z): the single-cohort-sibling naming rule in
build_inputs.py stays uniform; the stub's `requestedName` follows the mapping.

### Task A evidence (no consumer keys on "GPT-6.1 Sol (max)" for a cohort configuration)
- `requestedName` is read nowhere in `valuerank/` except `capture_aa.py:81` (writes it from the
  mapping `displayName`); `build_aa_metrics.py` keys the snapshot by page `id` and reads
  `model`/`url`/`capture` only (displayName comes from the mapping, :405).
- `exact_agent_records` (value_v3.py:1031) matches parsed label model in {family, family without
  "Claude "} + effort; family "GPT-6.1 Sol" + effort "max" matches "Codex - GPT-6.1 Sol (max)"
  either way (verified by test_exact_match.py:62-65 and the manifest exact registrations).
- `plan_routes.SOURCE_MODEL_IDS` keys on bare "GPT-6.1 Sol" -> id `gpt-6.1-sol`; price/plan records
  carry `gpt-6.1-sol` ids (56 hits in plan_cost_routes.json, 4 in price_records.json, no displayName).
- Bare-family keys for this id already exist in live code: exact_match.TB4_BASE_NAMES "GPT-6.1 Sol",
  bug_hunt_names, build_scores DEVELOPER/SHORT both spellings. No STOP condition found.
- Regenerated with `write_carried_stubs.py`: all 5 `requestedName` == mapping `displayName`;
  slug/variant still asserted against the Dec-17 page; the other 4 stubs and every other page are
  byte-unchanged (git diff = 1 line). aa-pages.json sha b846ef2b... -> 7b42e37198b0399509526483e215d4f37eac47a51b1bcc050c496e006ce30d4a.

### Task B (M1, TDD in tests/test_build_inputs_manifest_reason.py, new)
- Red: `.venv/bin/python -m pytest tests/test_build_inputs_manifest_reason.py -q` -> 3 failed
  (`AttributeError: manifest_other_reason`, pinned sha absent from source).
- Fix in build_inputs.py: `manifest_other_reason()` recomputes every non-exact row's reason from the
  current cohort (multi-model / cohort-family-other-effort / outside-cohort); a previous reason is kept
  only when it is not one of the three generated reasons. Previous manifest pinned to
  research/2026-12-17-ember-1-1-admission/aa/coding_agents_manifest.json (sha256
  b459d0d781fa4c22cc29b5e03c9b0f8e9cb17e1d163562a2018abd811cab5a36 = git show
  303f73b8:data/aa/coding_agents_manifest.json) with a sha assert before any write; the superseded
  1.2b guard is replaced by that assert (test_build_inputs_1_2b's copied-tree guard test still passes
  -- in its copied tree the pinned file is absent, so the run exits non-zero writing nothing -- but its
  stated mechanism no longer matches; owner to confirm, see open questions). The inventory-header and footnote-register
  reads are pinned to the same Dec-17 copies (byte-identical to the 303f73b8 data blobs; no output
  bytes change) so the rerun is fully idempotent.
- Green: same command -> 3 passed. Full rerun chain: build_inputs.py x2 (identical sha256s),
  verify_aa.py exit 0 ALL PASS, apply_aa.py --dry-run then apply (41/17/11/13),
  `.venv/bin/python -m valuerank.build_aa_metrics` exit 0 (41 models; observedAt 2026-12-27T08:13:56Z).
- Only byte changes: aa-pages.json + data/aa/aa_v432_snapshot.json (the one requestedName line),
  research+data coding_agents_manifest.json (exactly the 2 M1 reasons -> "model outside the cohort
  (O51)"), manifest-proposal.json (basis text only; counts unchanged 26 new / 1 relabelled / 0 vanished),
  data/aa_metrics.json + data/coverage_matrix.json (observedAt stamp only). cohort.json unchanged
  (ce013b3c...47002). data manifest == research manifest; snapshot == aa-pages.json (cmp clean).
- Targeted acceptance: tests/test_carried_stubs.py tests/test_build_inputs_1_2b.py
  research/2026-12-27-refresh/aa/test_verify_aa.py tests/test_build_aa_metrics.py +
  tests/test_build_inputs_manifest_reason.py -> 96 tests, 0 failures (junit). Full suite: 90 FAILED +
  16 ERROR, all in other lanes' territory (build_scores fixtures stop at "LiveBench snapshot must
  contain exactly the current AA model cohort"; emit_docs KeyError 'frontierPhysics' against the
  pre-refresh scores bundle; the known manifest test) -- none in files this lane owns; the carried-stub
  failure is fixed. v-w22-apply rated no Critical/High; its Medium M1 is this fix; Lows L1-L4 are in
  verify_aa.py/tests wording (not owned here), L3's count nit noted.
