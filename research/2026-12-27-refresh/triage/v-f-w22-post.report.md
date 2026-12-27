# v-f-w22-post — Verifier report (f-w22-post)

## Verdict: CONDITIONAL PASS

Task A and the M1 root fix (Task B) are real, byte-correct and idempotent
(proven in a temp copy). Conditions: the inventory-pin justification is
stated falsely (M1 below) and the old 1.2b guard test now passes for the
wrong reason (M2). Neither changes any output byte today; both undermine
the pinning guarantee the lane exists to create, so fix before relying on
them. No Critical/High.

Evidence below is from files/commands run by this Verifier, not the
Executor report (read only for its claims). Temp work was in
`/tmp/vw22-JTE0rY` (cp -R, removed after); nothing in the repo was edited.

## Check 1 — Task A carried stubs: PASS

```
python3 # compare aa-pages.json pages[] vs data/aa_mapping.json (and research copy)
gpt-6.2-astra-xhigh  requestedName='GPT-6.2 Astra (xhigh)'  displayName='GPT-6.2 Astra (xhigh)'  match=True
gpt-6.2-astra        requestedName='GPT-6.2 Astra (max)'    displayName='GPT-6.2 Astra (max)'    match=True
gpt-6.1-sol          requestedName='GPT-6.1 Sol'            displayName='GPT-6.1 Sol'            match=True
gpt-6.2-astra-medium requestedName='GPT-6.2 Astra (medium)' displayName='GPT-6.2 Astra (medium)' match=True
gpt-6.2-astra-high   requestedName='GPT-6.2 Astra (high)'   displayName='GPT-6.2 Astra (high)'   match=True
git diff HEAD -- research/2026-12-27-refresh/aa/aa-pages.json
  @@ -12229,7 +12229,7 @@  "id": "gpt-6.1-sol",
  -      "requestedName": "GPT-6.1 Sol (max)",
  +      "requestedName": "GPT-6.1 Sol",
cmp research/.../aa-pages.json data/aa/aa_v432_snapshot.json  -> IDENTICAL
shasum -a 256 (both)  7b42e37198b0399509526483e215d4f37eac47a51b1bcc050c496e006ce30d4a
grep -rn requestedName valuerank/
  valuerank/capture_aa.py:81  "requestedName": entry.get("displayName"),   # writes it; never reads it back
grep -rn displayName valuerank/build_aa_metrics.py
  :405 display_name = mapping.get(model_id, {}).get("displayName", entry["displayName"])  # from mapping, keyed by id
```
All 5 `carried: true`. `requestedName` occurs in `valuerank/` only at
capture_aa.py:81 (writer side); scoring/matching never read it
(build_aa_metrics keys by page `id`, displayName from aa_mapping), so the
one-line change cannot alter a match. Note: `cohort.json` still displays
gpt-6.1-sol as "GPT-6.1 Sol (max)" — pre-existing, brief forbade touching
cohort.json (sha pinned, see Check 5); the stub follows aa_mapping, which
is what write_carried_stubs.py/test_carried_stubs.py define.

## Check 2 — Task B / M1 pin + recompute: PASS (mutations in temp copy)

```
git show 303f73b8:data/aa/coding_agents_manifest.json | shasum -a 256
  b459d0d781fa4c22cc29b5e03c9b0f8e9cb17e1d163562a2018abd811cab5a36
shasum -a 256 research/2026-12-17-ember-1-1-admission/aa/coding_agents_manifest.json
  b459d0d781fa4c22cc29b5e03c9b0f8e9cb17e1d163562a2018abd811cab5a36   (identical)
```
`build_inputs.py:100-102` asserts that sha (`PREV_MANIFEST_SHA256`, :35)
as the first statement of `main()` — before any HERE write (first at
:217). `manifest_other_reason` (:44-58) recomputes every non-exact reason
(multi-model / cohort-family-other-effort / `model outside the cohort
(O51)`), keeping a previous reason only if not in
`GENERATED_MANIFEST_REASONS` (:38-42); call site :271-272 passes
`previous_reason=None` when prev was exact. Research manifest diff vs
HEAD is exactly the 2 M1 rows → `"model outside the cohort (O51)"`.

Mutation 1 (temp copy, 1 byte flipped at offset 100 of pinned file):
```
sha256 -> 77a652fdfdc73a8e3703bba743a8d36379d53ae9b6dcb0086f05b39cd4165701
python -I <tmp>/.../build_inputs.py
build_inputs.py: pinned previous manifest ... no longer has sha256 b459d0d7...a36; refusing to rerun
EXIT:1
```
Mutation 2 (temp copy; test copied into temp tree `tests/`, since it
derives ROOT from its own location — it does support this): revert
Haiku 5.5 (Max) reason to the stale generated string, then
```
pytest <tmp>/tests/test_build_inputs_manifest_reason.py -q
FAILED test_on_disk_manifest_reasons_match_current_cohort (tests/...:53)
AssertionError: Claude Code - Claude Haiku 5.5 (Max)
1 failed, 2 passed      EXIT:1
```
Rerunning build_inputs in the temp copy restored sha `20bf97bd…`.

## Check 3 — inventory/register pins vs 303f73b8: PARTIAL (see M1)

```
git show 303f73b8:data/aa/aa_footnote_register.json | shasum -a 256
  9d4f3f2f92ea8c86d2c7f68310d6f20e0bc29b2e9979d07950a98efc7c121eda
shasum research/2026-12-17-.../aa/footnote_register.json  -> same 9d4f3f2f...  IDENTICAL
git show 303f73b8:data/aa_reconciliation_inventory.json | shasum -a 256
  e64b87506cd39a1b9ea5cadfc55d0e71baec32bfa9d0b86f1d680cec88e95bf6
shasum research/2026-12-17-.../aa/aa_reconciliation_inventory.json
  aefa7170a57f82d7dbc994882007cae8ad12dc4d18c4bbab2f06990d676f7896   NOT identical
diff (303 blob vs Dec-17 copy): 3 lines only, each
  "requiredFamilyModelId": "gemini-4-neon-medium" (303f73b8) -> "gemini-4-neon" (Dec-17)
```
Register notes are equal (3 notes; only `reviewedOn` differs, and it is
overwritten from aa-pages capturedAt at :328) → pin is byte-identical.
Inventory is **not** byte-identical to the 303f73b8 blob, contrary to
build_inputs.py:30-32 and the Executor report. It is, however,
output-neutral: build_inputs reads only the 5 header fields
(mode/intelligenceIndexPrecision/nearFrontierPolicy/
requiredFamilyPolicy/nearFrontierFamilyPolicy, :200) from prev_inv, and
those 5 are equal in 303 blob, Dec-17 copy and current data (verified by
direct JSON comparison). The differing field sits in nearFrontierRows,
which is rebuilt, never read.

## Check 4 — Idempotence (temp copy): PASS

Copied the needed tree (research aa inputs+outputs, Dec-17 pins,
`valuerank/`, data manifest) to `/tmp/vw22-JTE0rY`, ran
`python -I <tmp>/research/2026-12-27-refresh/aa/build_inputs.py` → exit 0
(`frontier 17, near 11, retained 13, mapping 41`). sha256 of all 11
outputs before/after identical, and identical to the files on disk:
aa_frontier_capture 6d52e5ee…, aa_reconciliation_inventory 41651353…,
aa_extract 2476e6c5…, aa_mapping d97d360f…, coding_agents_manifest
20bf97bd…, manifest-proposal 0f3847cb…, footnote-proposal 7ed0e5e9…,
footnote_register 826522dc…, aa-leaves b02d97d6…, missing-aa-leaves
cbdf05cb…, configuration-map-proposal e38410f6….

## Check 5 — Counts / stamps: PASS

```
manifest-proposal.json: newRows=26 relabelledRows=1 vanishedRows=0
  relabelled: Kimi K3.1 Pro -> Kimi K3.1 Pro (Max)
cmp research/.../coding_agents_manifest.json data/aa/coding_agents_manifest.json -> IDENTICAL
shasum research/.../cohort.json  ce013b3cdbefe2ca8d6703948bb371e30fcb28f4f7160e240fe592c430e47002
data/aa_metrics.json models: 41
git diff --stat HEAD -- data/aa_metrics.json data/coverage_matrix.json
  2 files changed, 2 insertions(+), 2 deletions(-)
git diff (word-diff sample): only "observedAt": "2026-12-27T08:04:32Z" -> "2026-12-27T08:13:56Z" in each file
```

## Check 6 — Test runs: PASS

```
.venv/bin/python -m pytest tests/test_carried_stubs.py tests/test_build_inputs_1_2b.py \
  research/2026-12-27-refresh/aa/test_verify_aa.py tests/test_build_aa_metrics.py \
  tests/test_build_inputs_manifest_reason.py -q   -> exit 0 (96 tests, dots only)
.venv/bin/python research/2026-12-27-refresh/aa/verify_aa.py
  ... PASS manifest diff complete (26 new / 1 relabelled / 0 vanished) ...
  RESULT: ALL PASS   EXIT:0
```

## Check 7 — Deviations

Deviation 1 (pin inventory/register reads): **justified in effect,
mis-stated in justification.** Pinning both forward-merged reads to the
Dec-17 copies makes a post-apply rerun independent of the applied data/
files, and Check 4 proves zero output-byte change. But the claim
"byte-identical to the 303f73b8 data blobs" (build_inputs.py:30-32,
Executor report) is false for the inventory (Check 3), and neither pin
is runtime-asserted (shas only in comments :36-37) unlike the manifest.

Deviation 2 (1_2b guard test): **the guard-specific test no longer
tests its stated mechanism** — see M2. The rest of
test_build_inputs_1_2b.py (leaf readers, header date, cohort sha,
missing-leaves header) still tests real behaviour and passed in Check 6.

## Check 8 — Scope: PASS

`git diff --name-only HEAD` for this lane = exactly its owned list:
build_inputs.py, aa-pages.json, research coding_agents_manifest.json,
manifest-proposal.json, notes/wbs2.2-notes.md, data/aa/aa_v432_snapshot.json,
data/aa/coding_agents_manifest.json, data/aa_metrics.json,
data/coverage_matrix.json, plus untracked tests/test_build_inputs_manifest_reason.py.
Ignored per instructions: other lanes' dirty `research/.../plan/**` and
`subagent-model-scores.csv`; the concurrent w43-apply files (data/
plan_cost_routes.json, plan_reports.json, valuerank/value_v3.py,
tests/test_plan_registry_20261227.py — clean at check time, ignored
regardless); `notes/decisions.md` (orchestrator/other-lane appends,
incl. the 08:26Z entry about this lane — not an Executor edit).

## Objections

**Medium M1 — Inventory pin claim false; pins unasserted.**
`research/2026-12-27-refresh/aa/build_inputs.py:30-32` claims the Dec-17
inventory/register copies are "byte-identical to the 303f73b8 data/
blobs"; the inventory differs in 3 `requiredFamilyModelId` lines
(Check 3), and :36-37 record shas only in comments with no runtime
assert (contrast manifest :100-102).
Fix: reword the comment (and report) to "header fields identical to the
303f73b8 blob; full inventory differs only in nearFrontierRows
requiredFamilyModelId, which build_inputs never reads", **or** pin to an
extracted 303f73b8 blob; and add sha256 asserts for
PREV_INVENTORY_PATH/PREV_REGISTER_PATH next to :100 so a drifted Dec-17
copy refuses before writing.

**Medium M2 — 1_2b pre-flight guard test is vacuous post-pin.**
`tests/test_build_inputs_1_2b.py:84-118`: the copied tree creates only
`research/2026-12-17-.../aa/cohort.json` (:91-93) — the pinned manifest
is absent, so build_inputs dies with FileNotFoundError on
`PREV_MANIFEST_PATH.read_bytes()` before any write, and the carefully
built "data manifest holds every capture id" fixture (:107-109) is
never consulted. It passes (Check 6) but tests missing-pin fail-closed,
not the named mechanism; its docstring (:10-11) and the build_inputs
pre-flight comment describe a guard that no longer exists.
Fix: copy the pinned Dec-17 manifest into the tree, then (a) mutate one
byte and assert non-zero exit + no writes (real pin test), and (b)
assert a data-current tree reruns idempotently; rename/update docstring
accordingly, or retire the test if (a) is covered in
test_build_inputs_manifest_reason.py (it currently is not, behaviourally).

**Low L1 — Stale basis text after Deviation 1.**
`build_inputs.py:322` (footnote-proposal basis) still says notes are
"classified … against data/aa/aa_footnote_register.json", and the module
docstring :9 still says manifest-proposal is a diff vs data/. The code
now reads the pinned Dec-17 copies (:253, :287). Fix the two strings
(this changes research footnote-proposal.json bytes intentionally;
data/ register unchanged) or note the equivalence explicitly.

No other objections. M1 (v-w22-apply) is closed: pin asserted, reasons
recomputed, 26/1/0 preserved, rerun idempotent.
