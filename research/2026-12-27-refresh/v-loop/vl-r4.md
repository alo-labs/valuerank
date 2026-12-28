# V-loop Round 4 — Verifier report

**Tree:** `/Users/shafqat/projects/valuerank-refresh`, `claude/project-thread-tepg88` @ `1b6d1b80`, base `origin/main 88771952`. Read-only: nothing edited/committed/pushed in the working copy (`git status --porcelain` empty at start and end); throwaway trees under `/private/tmp/claude-501/s/456862339440/scratchpad/vlr4-{regen,revert}` created and removed; `refreeze.py` never run. Light tests only: 256 passed across 6 single files (below). Evidence base: `PLAN.md` rev 52, `notes/decisions.md`, `release/decision-list-draft.md`, `release/README.md`, `release/real-7.2b/record.md`, `release/rehearsal-7.2a/record.md`, `review-ladder/triage-log.md`, `triage/`, prior v-loop records.

## Acceptance criteria (PLAN.md:533–543; “Released” :544 excluded = step 7.7)

**1. O59/O60 leaves, sources match — PASS.** Cutoff `2026-12-28T00:10:50Z` (`data/scores.json:observedAt`). My extract of `v3.sourceClocks`: captures 2026-12-26/27 (≤30 d, O59); every `sourceUpdated` before the cutoff day (AICD `2026-12-26`, Vulcan `2026-12-15`, Argo `2026-12-22`, Bug Hunt `2026-12-25`; tbench `sourceUpdated: null` but captured `2026-12-26T23:20:35.777Z`, pre-cutoff-day — round-1 rejection stands). Build gate passes inside the clean regen `CHECK_OK` (below).

**2. 36 AA pages reconcile ≤1e-3; carried exempt/flagged — PASS.** `aaStateReconciliation.reconciled = 36` on all three tracks (my extract). My run:
```
$ .venv/bin/python research/2026-12-27-refresh/prices/check_gate.py
pages checked: 41 … carried stubs gated like every other page: [gpt-6.2-astra-xhigh, gpt-6.2-astra, gpt-6.1-sol, gpt-6.2-astra-medium, gpt-6.2-astra-high]
GREEN: every row matches expected_gate.json … EXIT:0
```

**3. No cross-version/effort transfer — PASS.** Negative-test surface green in my runs: `tests/test_draft_r249.py` → **64 passed** (no-CritPt-scored-leaf / old-field bans), plus criteria 2/4 reconciliation evidence. CritPt→FrontierPhysics and AutomationBench old→v1.5 tests were green in round 3 and unchanged since `f86cdca2` except the stub-cost guard (criterion 3 extra check below).

**4. a15 in cutoff build; dual-runs/bridge; scenarios; search logs ≤7 d — PASS.** Frozen `v3-2026-12-28-a15{,-common,-aicd}`, `frozenAt 2026-12-28`, methodology `3.12.0` on all tracks/files (my extract); `mainWorkload` max `2774ca1a…`, common/aicd `9c122a3e…` = a14 (no E184 skip). `data/v3_dual_run{,_common,_aicd}.json`: `previousAnchorVersion a14 → anchorVersion a15`, `bars` = 2 each (bridge). Scenarios: `seed 20261228` + `inputHash` on all three files. Search log: all-provider freshness `2026-12-26` (dict `changesFound`), targeted Anthropic/Kimi/OpenCode Go `2026-12-27`; cutoff `2026-12-28` ⇒ ≤7 d.

**5. Full `npm run verify`; red first — FAIL (known pending, deferred; not a new finding).** Latest in-repo cloud record is `release/real-7.2b/verify-cloud-7523d824.md` (2380 py / 372 js / 37 e2e, relayed, raw log not in repo); `s75-mac-light.md:5` itself says “the final head needs its own run”. No `verify-cloud-1b6d1b80.md` exists (`ls release/real-7.2b/verify-cloud-*.md` → only `7523d824`). Per brief: coordinator’s cloud run at `1b6d1b80` pending; `adfcc9d0` was all green (Python without coverage, PyPI blocked there; GitHub CI on the draft PR measures coverage); round-2 C1 defers the record to the final release head. Red-first sub-bullet: PASS as recorded (`tests-red-before-repin.log`, per-lane red/green in `notes/decisions.md`, stub-null RED in `x-stubnull.md`).

**6. `releaseHold.hold=false` ×3, no gate edited; `reconcile:aa` 0; O166 disclosed — PASS.** Top-level `{"hold": false, "heldRankings": []}`; per-track `gates.hold=false`, every clip entry `hold=false` (my extract). `rankingCoverage.flag` O166 on all three (20/41 vs 29/38, 5/41 vs 8/38, 10/41 vs 14/38). `git diff 88771952..HEAD -- valuerank/release.py` = VERSION/DATE only — hold is computed, and my regen reproduces it byte-clean (its `aa_reconciliation` step exits 0 inside `CHECK_OK`). E380 is the recorded, owner-pending gate-rule change (below), not a silent edit.

**7. E170/E216 ≤7 d; gate = 3e list — PASS.** `data/price_records.json:observedAt 2026-12-27T07:40:21Z` (≈0.7 d pre-cutoff). `check_gate.py` GREEN over 41 pages = criterion 2 evidence (17 unverified incl. Claude 5.6 ×9, Fable 5.2 ×3, stubs ×5).

**8. Plan side — PASS.** My extracts/runs: Argon `1.5 / $15` (`capturedOn 2026-12-26`), Kimi K3.1 Pro Go `6.0 / $60`, DeepSeek 1017 kept `2026-11-11` (E375 exception); E378 three Ember Go routes `6.0/$60`; **0 unresolved `donorRouteId`s** (275 routes). Grades (my run): E371 = **27 routes, all `assumption`**; E372 clones `…-high/xhigh-assumption` at `10.92`, donor `…-owner-reading`, grade `assumption`. E379 stamps present: 11.72 / 8.19 / 27.93, all `admittedOn 2026-12-03`. O130 re-read `readOn 2026-12-26` at `data/plan_cost_routes.json → sourceEvidence/semianalysis/rereads[4]`. Lifecycle-flagged Plan rows: common **14**, max **2**, aicd **10** = 7.2a/7.2b expectation (rehearsal + real records identical). `check_freshness` passes as a build gate; `tests/test_plan_registry_20261227.py` → **31 passed**.

**9. r249 specification — PASS.** Latest source `draft-r249.src.md`; my literal scan of the body above `## Revision history`: `657`, `CritPt v2 40`, `automationBenchPartialScore`, `frontierCode20`, `v3-2026-12-17-a14`, `fills none today`, `labels are issued again`, `v5 board is draft data`, `runs/v4 runs only on request` all **absent**; `FrontierPhysics`, `Intelligence Index v5.1.1`, `frontierphysics`, `automationbenchPartialScore`, `frontiercode20` all **present**. Lint pre-check (my run, cohort-filtered scores): `lint problems []`. `perplexity/draft-r249.md` byte-identical to rendered `draft-r249.md` (`cmp` → identical); `perplexity/changes-r249.md` present (240,872 B, the review copy per CONFIRM records). O209: `ledger.md:3281` heading “v3.14.0, draft r249; pending owner ratification” + O209 section records review + confirmation rounds 2–7 ending on two clean rounds. `draft_figures check` passes via regen; O127 sentence verbatim at `scores.md:954`. `tests/test_draft_r249.py` 64 passed (incl. line-117 no-None-tau pin).

**10. Coverage forecast + 7.2c note pre-merge — PASS.** `release/decision-list-draft.md` carries final 20/5/10 with named dropped rows; `release/vulcan-v4-v5-comparison.md:93,161` states no citable v5, 16 cohort configs without a v4 row, archive-notice loss. Figures sent to coordinator recorded (`notes/decisions.md` 12:50Z); merge itself is 7.7, still to come.

## Extra checks

**E380 commits — content PASS; pending-marking PASS; clean set-revert FAIL-literal (decided/recorded).** `8b54a533` gate-population exclusion + `valuationOutsideGate` disclosure, `d5178b1b` outcome-3 `currentTariffCostUsd` hull + changelog/r249 lines, `33441daa` (F3/F8: every firing basis named; explicit `freezing` record wins), `cc3fb87b` flag-detail rewording, `7523d824` regen outputs — all match `notes/decisions.md` 13:23Z–13:48Z and the decision list. Owner-pending everywhere it matters: `decision-list-draft.md:7` (“Waiting on the owner”), `ledger.md` E380 subsection (“pending owner ratification”, commits listed), subjects of `8b54a533`/`d5178b1b`. (Only 2 of 5 subjects carry “(owner-pending)” — round-1 O5, **rejected** in `t-vl-r1.md`; not re-raised.)

My revert trial (throwaway clone at `1b6d1b80`, reverse-chronological):
```
revert 7523d824 exit:0 · cc3fb87b exit:0 · 33441daa-after exit:0 (M data/scores.json, methodology.md, scores.md, tests/test_clip_gate_valuation_outside.py, valuerank/value_v3.py)
revert d5178b1b exit:1 — UU draft-r249.src.md, UD decisions.md, AA rehearsal-7.2a/record.md, UU subagent-model-scores.csv, UU valuerank/site/changelog.py  (8b54a533 never reached)
```
Substance matches the recorded hand-resolved-revert path, including the round-3 appended sentence at `decision-list-draft.md:98` (“33441daa conflicts when reverted alone … reverts cleanly only after 7523d824 and cc3fb87b … then stops at d5178b1b”).

**Scores/changelog literals — PASS.** Holds false ×3; ranked common **20**, max **5**, aicd **10** of 41; anchors `v3-2026-12-28-a15{,-common,-aicd}`; version `v3.14.0`, methodology `3.12.0` per track; `valuerank/site/changelog.py:53` v3.14.0 entry states Frontier Leaders labels withheld (O187), the E380 sentence, and the 6-left-cohort/5-stubs split.

**Pinned regen — PASS.** Throwaway `git archive HEAD` + `git init` snapshot, `node_modules` symlinked from the working copy:
```
PATH=/…/.venv/bin:$PATH bash research/2026-12-27-refresh/release/regen.sh → exit 0
{"wrote": "data/v3_dual_run.json", …} ×3 · {"rendered": "draft-r249.md", "figures": 230} · CHECK_OK
git status --porcelain | wc -l → 0
```
`refreeze.py` never run.

**Gate state / test weakening (`88771952..HEAD`, `tests/`) — PASS with listing.** No gate state edited (criterion 6). `tests/conftest.py` diff = `pinned_clock` instant only (`2026-12-28T00:10:50Z`). No added `skip`/`xfail`/`skipif` markers (grep hits are parameter names/docstring words). Per-file `assert`/`def test_` counts never lower than base (scripted count: no file flagged; 20 new test files). Diff totals: 230 removed vs 1,551 added assert lines; 338 added vs 4 removed `def test_` — the 4 removals are renames/re-points with equal-or-stricter bodies (`test_roster_has_38…→41…20` now also recomputes listed coverage per-row; `test_unranked_and_subset_documents` subject re-pointed to a listed stub with exact plan-set/missing-set asserts; e2e counts remain exact `equal` (5/41/63) plus `deepEqual(broken, [])`). Removals are the documented v3.14.0 re-pins (departed ids, `2026-12-17→2026-12-28`, 38→41, 29→20). Nothing suspicious beyond the disclosed items.

**`subagent-model-scores.csv` — five columns PASS; duplicated runs FAIL-literal (decided, unchanged).** 801 rows incl. header, column-count set `{5}`, 0 exceptions. Exact-duplicate extra: base 21 → HEAD 24; the 3 in-range introductions are the same pairs as rounds 1–3 (`2026-12-27T07:31:59Z`, `07:46:49Z`, `09:23:54Z` ember-1.1 max 5 — duplicates *within* the added rows; no pre-existing key’s count increased). Binding disposition: `t-vl-r1.md` O4 **REJECTED** (internal ledger). No new evidence since round 2.

**Round-2/3 fixes landed; post-`f86cdca2` broke nothing — PASS.** Round 2: `valuerank/site/viewmodel.py:89` Bug Hunt unit, `:314` `listed_coverage`, `:524-529` table override; `changelog.py:53` departures split; `decision-list-draft.md` stage-4 O222 question + revert bullet. Round 3: five E370 stubs publish no cost in any ranking — my extract: all 15 `listedIndicative` entries (5 stubs × 3 tracks) have `workload=None`, `api.costUsd=None`, `plan.costUsd=None`, and `tests/test_carried_stubs.py` → **14 passed**; E380 revert-order note present (`decision-list-draft.md:98`); v-loop records + CSV committed (`git ls-files` lists all 17 `v-loop/*.md`; `1b6d1b80` includes them + CSV +8). `git log f86cdca2..HEAD` = `0864cba6` (guard at `value_v3.py:1234` + regen + 2 tests, 129 insertions/0 deletions in the test file) + `1b6d1b80` (records/CSV/one decision-list line); `valuerank/` diff in that range is the 3-line guard only. My light tests: `test_carried_stubs` 14, `test_draft_r249` 64, `test_clip_gate_valuation_outside` 21, `test_wbs72_refreeze_guard` 114, `test_e4c_release` 12, `test_plan_registry_20261227` 31 — **256 passed, 0 failed**.

## Objections

**New objections: none.** No new Critical/High/Medium/Low found at `1b6d1b80`.

Carried items (already decided/recorded; not re-raised as new):
1. Criterion 5 unproven at final head — known pending (coordinator cloud run at `1b6d1b80`; `verify-cloud-<final-sha>.md` deferred to release head; coverage via GitHub CI on the draft PR).
2. E380 five-commit set does not revert cleanly — Low, accepted/recorded; hand-resolved revert + re-plan/re-render/full-verify is the recorded B path (`decision-list-draft.md:98`).
3. CSV duplicated runs (3 pairs) — Low, rejected as owner hygiene (`t-vl-r1.md` O4).
4. “(owner-pending)” absent from 3 E380 commit subjects — Low, rejected (`t-vl-r1.md` O5).
5. `decision-list-draft.md:98` original unqualified “revert cleanly” clause remains, qualified only by the appended sentence (v-stubnull Low #2; bullet as a whole is true per my trial above).

## Open questions for the Orchestrator

1. Will the coordinator’s cloud `npm run verify` at `1b6d1b80` (and its `verify-cloud-1b6d1b80.md` record) land before merge — any further commit re-opens criterion 5 and the regen evidence, so `1b6d1b80` should freeze first if it is the RC head?
2. E380 owner A/B is due by **2027-01-02T22:54Z** (`decision-list-draft.md:7`); if B, is the hand-resolved revert (now stopping at `d5178b1b`, 5 conflicts) plus re-plan/re-render/full-verify staffed?
3. AGENTS.md:19 L12 edits still await owner confirmation — confirm they ride with the E367/E368 ratification ask (carried from rounds 2–3).

**Bottom line:** 9/10 criteria PASS; criterion 5 FAILs only on missing final-head verify evidence (known pending). E380 content/pending-marking PASS, clean set-revert FAIL-literal per the recorded hand-resolved path. Round-2 and round-3 fixes all landed; `f86cdca2..HEAD` broke nothing. Merge/tag remains blocked on the owner’s E380 answer by design.

<!-- tool calls: {"ctx_ls": 1, "bash": 18, "ctx_read": 9} -->
