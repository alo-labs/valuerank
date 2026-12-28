# V-loop Round 5 — Verifier report

**Tree:** `/Users/shafqat/projects/valuerank-refresh`, `claude/project-thread-tepg88` @ `13ceff8f`, base `origin/main 88771952`. Read-only: nothing edited/committed/pushed (`git status --porcelain` shows only the pre-existing external `M subagent-model-scores.csv`); throwaway trees under the scratchpad created and removed; `refreeze.py` never run. Light tests only: **168 passed** across 6 single files (below). Evidence base: `PLAN.md` rev 52, `notes/decisions.md`, `release/decision-list-draft.md`, `release/README.md`, `release/real-7.2b/record.md`, `release/rehearsal-7.2a/record.md`, `review-ladder/triage-log.md`, `v-loop/` records.

## Acceptance criteria (`PLAN.md:533–543`; “Released” :544 excluded = step 7.7)

**1. O59/O60 leaves, sources match — PASS.** Cutoff `2026-12-28T00:10:50Z` (`data/scores.json:observedAt`). My extract of `v3.sourceClocks`: all captures 2026-12-26/27 (≤30 d, O59); every `sourceUpdated` before the cutoff day (AICD `2026-12-26`, Vulcan `2026-12-15`, Argo `2026-12-22`, Bug Hunt `2026-12-25`; tbench `sourceUpdated: null` but captured `2026-12-26T23:20:35.777Z` — round-1 rejection stands). Build gate passes inside my clean regen `CHECK_OK` (below).

**2. 36 AA pages reconcile ≤1e-3; carried exempt/flagged — PASS.** `aaStateReconciliation.reconciled = 36` on all three tracks (my extract). My run:
```
$ .venv/bin/python research/2026-12-27-refresh/prices/check_gate.py
pages checked: 41 … carried stubs gated like every other page: [gpt-6.2-astra-xhigh, gpt-6.2-astra, gpt-6.1-sol, gpt-6.2-astra-medium, gpt-6.2-astra-high]
GREEN: every row matches expected_gate.json … EXIT:0
```

**3. No cross-version/effort transfer — PASS.** My runs: `tests/test_basket.py` → **26 passed**, `tests/test_draft_r249.py` → **64 passed** (no-CritPt-scored-leaf / old-field bans), `tests/test_carried_stubs.py` → **14 passed**. The one removed `grade == "reports"` assert for the old Ember route is replaced by a stricter table (`EMBER_1_1_EXPECTED`) asserting per-effort route/grade/flags exactly, including `assumption` for the E372 clones — strengthening, not weakening.

**4. a15 in cutoff build; dual-runs/bridge; scenarios; search logs ≤7 d — PASS.** Frozen `v3-2026-12-28-a15{,-common,-aicd}`, `frozenAt 2026-12-28`, `freezing=true`, methodology `3.12.0` on all tracks; `mainWorkload` max `2774ca1a24867d8c`, common/aicd `9c122a3ecb672aae` = a14 (no E184 skip). `data/v3_dual_run{,_common,_aicd}.json`: `a14 → a15`, `bars` = 2 each (bridge). Scenarios on all tracks: `status current`, `seed 20261228`. Search logs in `data/plan_cost_routes.json:evidencePolicy.searchLog`: all-provider freshness `2026-12-26` (dict `changesFound`), targeted Anthropic/Kimi/OpenCode Go four-stage entries `2026-12-27`; cutoff `2026-12-28` ⇒ ≤7 d.

**5. Full `npm run verify`; red first — PASS (qualified; known deferral, not new).** Cloud verify at code head `1b6d1b80` ran green (`release/real-7.2b/cloud-verify-1b6d1b80-report.md`, committed in `13ceff8f`): test:py 2460 passed without coverage (PyPI blocked), test:js 372 at 100%, test:e2e 37, verify:docs clean. `13ceff8f` is records-only (below), so that run still covers code/data/site at HEAD. Remaining gaps are the decided round-2 C1 items: the record is not yet named `verify-cloud-<final-sha>.md` at the final release head, and Python coverage is via GitHub CI on the draft PR. Red-first: recorded (`tests-red-before-repin.log`; `v-loop/x-stubnull.md:5` RED section for the stub-cost fix).

**6. `releaseHold.hold=false` ×3, no gate state edited; `reconcile:aa` 0; O166 disclosed — PASS.** Top-level `{"hold": false, "heldRankings": []}`; per-track manifest: no `failed` rule on any ranking (`clip gate (E20): passed`, `valuation outside gate (E380): fired/vacuous` informational). `rankingCoverage.flag` (O166) on all three (20/41 vs 29/38, 5/41 vs 8/38, 10/41 vs 14/38). `git diff 88771952..HEAD -- valuerank/release.py` = VERSION/DATE only — the hold is computed, and my regen reproduces it byte-clean (its `aa_reconciliation` step = `reconcile:aa` exits 0 inside `CHECK_OK`). E380 is the recorded, owner-pending gate-rule change, not a silent edit.

**7. E170/E216 ≤7 d; gate = 3e list — PASS.** `data/price_records.json:observedAt 2026-12-27T07:40:21Z` (≈0.7 d pre-cutoff). `check_gate.py` GREEN over 41 pages = criterion 2 evidence (17 unverified incl. Claude 5.6 ×9, Fable 5.2 ×3, stubs ×5).

**8. Plan side — PASS.** My extracts: Argon `1.5 / $15` (`capturedOn 2026-12-26`), Kimi K3.1 Pro Go `6.0 / $60`, DeepSeek 1017 kept `2026-11-11` (E375 exception); E378 three Ember Go routes `6.0/$60`; **0 unresolved `donorRouteId`s** (275 routes). Grades (my run, `plan_routes.evidence_grade(route, model_id)`): E371 = **27 routes, all `assumption`**; E372 clones at `10.92`, donor multiple `11.48`, grade `assumption`. E379 stamps present: 11.72 / 8.19 / 27.93, all `admittedOn 2026-12-03`. O130 re-read `readOn 2026-12-26` (`plan_cost_routes.json → sourceEvidence/semianalysis/rereads[4]`). Lifecycle-flagged Plan rows: common **14/20**, max **2/5**, aicd **10/10** = 7.2a/7.2b expectation. `tests/test_plan_registry_20261227.py` → **31 passed**; `tests/test_e4c_release.py` → **12 passed**.

**9. r249 specification — PASS.** Latest source `draft-r249.src.md`; my literal scan of the body above `## Revision history`: `657`, `CritPt v2 40`, `automationBenchPartialScore`, `frontierCode20`, `v3-2026-12-17-a14`, `fills none today`, `labels are issued again`, `v5 board is draft data` all **absent**; `FrontierPhysics`, `Intelligence Index v5.1.1`, `frontierphysics`, `automationbenchPartialScore`, `frontiercode20` all **present**. `draft_figures check` passes via regen; `tests/test_draft_r249.py` 64 passed (incl. the line-117 no-None-tau pin). `perplexity/changes-r249.md` present (240,872 B, the review copy). O209: `ledger.md:3281` heading “draft r249; pending owner ratification”, `:3359` records review + confirmation rounds 2–7 ending on two clean rounds. O127 sentence verbatim at `scores.md:954`.

**10. Coverage forecast + 7.2c note pre-merge — PASS.** `release/decision-list-draft.md:35` carries the 7.2c note (no citable v5, 16 cohort configurations without a v4 row, archive-notice loss); `release/vulcan-v4-v5-comparison.md:93` states the 16-configuration figure. Final 20/5/10 figures in the decision list (`:66`). Merge itself is 7.7, still to come.

## Extra checks

**E380 commits — content PASS; pending-marking PASS; clean set-revert FAIL-literal (decided/recorded).** `8b54a533` gate-population exclusion + `valuationOutsideGate` disclosure, `d5178b1b` outcome-3 `currentTariffCostUsd` hull + changelog/r249 lines, `33441daa` (F3/F8), `cc3fb87b` flag rewording, `7523d824` regen outputs — all match `notes/decisions.md:162-180` and the decision list. Owner-pending: `decision-list-draft.md:7` (“owner pending”), subjects of `8b54a533`/`d5178b1b`.

My revert trial (throwaway clone at `13ceff8f`, reverse-chronological):
```
revert 7523d824 exit:0 · cc3fb87b exit:0 · 33441daa-after exit:0
revert d5178b1b exit:1 — UU draft-r249.src.md, UD decisions.md, AA rehearsal-7.2a/record.md, UU subagent-model-scores.csv, UU valuerank/site/changelog.py  (8b54a533 never reached)
revert 33441daa alone exit:1 — UU valuerank/value_v3.py
```
Matches the recorded hand-resolved-revert path at `decision-list-draft.md:98`, whose clause `13ceff8f` now qualifies in place (“revert cleanly **when reverted in that order, newest first** (33441daa alone conflicts…)”). The R4-accepted L2 records fix is landed.

**Scores/changelog literals — PASS.** Holds false on all three; ranked common **20**, max **5**, aicd **10** of 41; anchors `v3-2026-12-28-a15{,-common,-aicd}`; version `v3.14.0`, methodology `3.12.0` per track. `valuerank/site/changelog.py:53` v3.14.0 entry states Frontier Leaders labels withheld (O187), the E380 sentence, and the six-left-cohort/five-stubs split.

**Pinned regen — PASS.** Throwaway `git archive HEAD` + `git init` snapshot, `node_modules` symlinked from the working copy:
```
PATH=/…/.venv/bin:$PATH bash research/2026-12-27-refresh/release/regen.sh → exit 0
{"wrote": "data/v3_dual_run.json", …} ×3 · {"rendered": "draft-r249.md", "figures": 230} · CHECK_OK
git status --porcelain | wc -l → 0
```
`refreeze.py` never run; scratch removed afterwards.

**Gate state / test weakening (`88771952..HEAD`, `tests/`) — PASS with listing.** No gate state edited (criterion 6). Scripted per-file counts: no existing file has fewer `assert`s or `def test_` than base; 20 new test files. Totals: 230 removed vs 1,551 added assert lines; 4 removed vs 338 added `def test_` (the 4 are renames/re-points with equal-or-stricter bodies, e.g. the Ember plan table above). Skip/xfail markers: **0 in both trees** (`pytest.mark.skip`/`xfail` count 0 at base and at HEAD; grep hits are parameter names/docstring words). Removed asserts are the documented v3.14.0 re-pins (departed ids, `2026-12-17→2026-12-28`, 38→41, 29→20, e2e counts re-pinned to exact `equal` 5/41). Nothing suspicious beyond the disclosed items.

**`subagent-model-scores.csv` — five columns PASS; duplicated runs FAIL-literal (decided, unchanged).** At HEAD: 803 rows incl. header, column-count set `{5}`, 0 exceptions. Exact-duplicate extra: base 21 → HEAD 24; the 3 in-range introductions are the same pairs as rounds 1–4 (`2026-12-27T07:31:59Z`, `07:46:49Z`, `09:23:54Z` ember-1.1 max 5); no pre-existing key’s count increased. Binding disposition: `t-vl-r1.md` O4 **REJECTED** (internal ledger, no code consumer). The worktree additionally carries 2 uncommitted external rows (`10:46:37Z`/`10:46:18Z`, out of order) — the R4 L1 hygiene pattern, repeat only.

**Round-2/3 fixes landed; post-`f86cdca2` broke nothing — PASS.** Round 2: `valuerank/site/viewmodel.py:89` Bug Hunt unit, `:314` `listed_coverage`, `:524-529` table override; `changelog.py:53` departures split. Round 3: five E370 stubs publish no cost in any ranking — my extract: all 15 `listedIndicative` entries (5 stubs × 3 tracks) have `workload=None`, `api.costUsd=None`, `plan.costUsd=None` (guard at `value_v3.py:1234`, commit `0864cba6`); E380 revert-order note present and now qualified (`decision-list-draft.md:98`); v-loop records + CSV committed (`13ceff8f` stat). `git log f86cdca2..HEAD` = `0864cba6` + `1b6d1b80` + `13ceff8f`; the only `valuerank/` change in that range is the 3-line stub guard. My light tests: carried_stubs 14, draft_r249 64, clip_gate 21, plan_registry 31, e4c 12, basket 26 — **168 passed, 0 failed**.

**`13ceff8f` records-only — PASS.** `git diff --stat 1b6d1b80 HEAD`: 7 files, all under `research/2026-12-27-refresh/` plus `subagent-model-scores.csv` (+2); the single deletion is the replaced decision-list line at `:98`. No code, data or site file touched, so the cloud verify at `1b6d1b80` still covers code, data and site at HEAD.

## Objections

**New objections: none.** No new Critical/High/Medium/Low found at `13ceff8f`.

Carried items (already decided/recorded; re-confirmed with fresh evidence, not re-raised as new):
1. Criterion 5 final-head record naming (`verify-cloud-<final-sha>.md`) and cloud Python coverage — Low, decided round-2 C1; deferred to the final release head / GitHub CI.
2. E380 five-commit set does not revert cleanly — Low, accepted/recorded; hand-resolved revert + re-plan/re-render/full-verify is the recorded B path (`decision-list-draft.md:98`).
3. CSV duplicated runs (3 pairs) — Low, rejected as owner hygiene (`t-vl-r1.md` O4).
4. “(owner-pending)” absent from 3 E380 commit subjects — Low, rejected (`t-vl-r1.md` O5).
5. Uncommitted CSV rows in the working copy (+2) — Low hygiene repeat (R4 L1 pattern); commit deliberately or drop before merge.

Explicitly **not** re-raised (decided in R4 triage, deferred to next release): the changelog E370 “taking only Cognition’s FrontierCode 2.0 supplement” wording, and the carried-id chart-component guard.

## Open questions for the Orchestrator

1. E380 owner A/B is due by **2027-01-02T22:54Z** (`decision-list-draft.md:7`); if B, is the hand-resolved revert (stopping at `d5178b1b`, 5 conflicts) plus re-plan/re-render/full-verify staffed?
2. Should `13ceff8f` freeze as the release head (keeping the `1b6d1b80` cloud verify valid and the final record rename to `verify-cloud-13ceff8f.md` sufficient), or will any further code/data commit force a new cloud run?
3. Commit or discard the 2 uncommitted `subagent-model-scores.csv` rows in the working copy — as-is they dirty the tree for any in-tree regen check.

**Bottom line:** 9/10 criteria PASS outright; criterion 5 PASSes qualified on the known, decided deferral (final-head record naming + Python coverage via GitHub CI). E380 content/pending-marking PASS, clean set-revert FAIL-literal per the recorded hand-resolved path. Round-2 and round-3 fixes all landed; `f86cdca2..HEAD` broke nothing; `13ceff8f` is records-only. Merge/tag remains blocked on the owner’s E380 answer by design.

<!-- tool calls: {"bash": ~30, "ctx_read": 4} -->

<!-- tool calls: {"bash": 29, "ctx_read": 4} -->
