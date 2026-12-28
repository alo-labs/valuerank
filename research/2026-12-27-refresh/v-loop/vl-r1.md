# V-loop Round 1 Verification — v3.14.0 RC at `cfad58e2`

**Tree:** `claude/project-thread-tepg88 @ cfad58e2`, base `88771952`. Working copy untouched (final `git status --porcelain | wc -l` = 0; throwaway archives under `/private/tmp/claude-501/s/456862339440/scratchpad/` removed). `refreeze.py` never run. Light tests only.

**Verifier hygiene note:** my `reconcile:aa` check rewrote `checkedAt` in 3 generated files; I restored them byte-identical from HEAD blobs (`git show HEAD:<path>`) and re-verified a clean status. No other writes to the working copy.

---

## Acceptance criteria (PLAN.md:531–541, rev 52) — all but "Released"

### 1. Leaves within O59, match sources, clocks pass O60 — **PASS**
Cutoff `2026-12-28T00:10:50Z` (`data/scores.json` `observedAt`). All 7 `sourceClocks` captured 2026-12-26/27 (1–2 days pre-cutoff, ≤30d O59) with `sourceUpdated` before the cutoff day (AICD 2026-12-26 < 2026-12-28 ✓ O60; tbench `sourceUpdated: null` but captured before cutoff). Build enforces both gates (regen below passes).

### 2. 36 AA pages reconcile ≤1e-3; carried exempt/flagged — **PASS**
`aaStateReconciliation.reconciled = 36` on all three tracks; `check_gate.py` (my run): `pages checked: 41 … GREEN: every row matches expected_gate.json` (36 full + 5 carried stubs gating "valuation basis unverified"); `aa_reconciliation` exit 0, `issues: []`.

### 3. No cross-version/effort transfer (CritPt→FrontierPhysics, AutomationBench old→v1.5 negative tests) — **PASS**
My run: `tests/test_draft_r249.py tests/test_clip_gate_valuation_outside.py tests/test_basket.py` → **59 passed**. E.g. `tests/test_basket.py:256` (`critpt-v2-hard` absent from weights/residual), `tests/test_build_aa_metrics.py:414,482` (CritPt raw/unscored, FrontierPhysics primary). Full-suite evidence at `614215eb`: 2373 passed (`s74.md`) — but see Criterion 5.

### 4. a15 frozen in cutoff build; dual-runs + bridge; scenarios pinned; search logs ≤7d — **PASS**
Frozen files: `v3-2026-12-28-a15{,-common,-aicd}`, `frozenAt 2026-12-28`, `freezing=true`. E184 hashes unchanged vs a14 on all tracks (max `2774ca1a…`, common/aicd `9c122a3e…`; no skip needed, disclosed in `real-7.2b/record.md` step 2). `data/v3_dual_run{,_common,_aicd}.json` present (`previousAnchorVersion a14 → anchorVersion a15`, bars = bridge). Scenarios: seed `20261228`. `searchLog` latest entries 2026-12-26/27 (≤2d), `planResearchCoverage {cells:44, uncovered:[]}`.

### 5. Full `npm run verify` passes; red first — **FAIL** (evidence at HEAD)
`s74.md` records 2373 Python + 372 JS green — but at `614215eb`. HEAD adds `d2edf105…cfad58e2` (incl. `value_v3.py` changes in `33441daa`/`cc3fb87b`). `s75-mac-light.md:5`: "Full npm run verify: pending a Claude cloud session". Cloud verify cited in `review-ladder/triage-log.md` was at `3898f5fb`, still before `cc3fb87b`/`7523d824`. Red-first is well recorded (`tests-red-before-repin.log`, followup reds, ladder reds). → **Objection 1.**

### 6. `releaseHold.hold=false` ×3, no gate state edited; `reconcile:aa` exit 0; O166 disclosed — **PASS** (with E380 caveat)
My extract of `data/scores.json`: top-level `{"hold": false, "heldRankings": []}`; per-track `gates.hold=false`, all clip entries `hold=false`; common `v3` 20 ranked/21 listed, max 5/36, aicd 10/31 of 41; `rankingCoverage.flag` O166 text on all three. `valuerank/release.py` diff = VERSION/DATE only; hold is computed (`build_scores.py:1769`), not hand-set. Caveat: holds are false **because of owner-pending E380** (recorded; see E380 section).

### 7. E170/E216 price records ≤7d; valuation gate = 3e expected — **PASS**
`data/price_records.json observedAt 2026-12-27T07:40:21Z` = 0.69d before cutoff. `check_gate.py` GREEN over expected_gate.json (41 rows incl. stubs — PLAN's "36" amended in `notes/decisions.md:50`).

### 8. Plan side — **PASS**
My checks on `data/plan_cost_routes.json` (275 routes): Argon `valueMultiple 1.5 / $15`, Kimi K3.1 Pro Go `6.0 / $60`, DeepSeek 1017 kept at `capturedOn 2026-11-11` (E375 exception ✓); E378 three Ember Go routes exist (`6.0/$60`, 2026-12-26); E371 = 27 routes, all `evidence_grade = assumption` (my Counter); E372 clones `…-high/xhigh-assumption` grade assumption, donor `…-owner-reading` (11.48) resolves, clones at 10.92; **0 unresolved `donorRouteId`s**; `searchCutoff 2026-12-26`, window `2026-11-28..2026-12-28`, single-provider entries present (freshness is a build gate; build passes); O130 reread recorded (`notes/wbs4.3-notes.md:52`); lifecycle-flagged counts **14/2/10** = 7.2a/7.2b expectation. `tests/test_plan_registry_20261227.py` → **31 passed** (includes Go-limit-equals-archive test exp. 1017). Direct archive recompute not done by me; site-grade API misuse on my part — rely on suite for `site.evidence.route_grade`.

### 9. r249 spec — **FAIL** (O209 sub-bullet only; rest PASS)
PASS parts: latest source is r249 (`tests/test_draft_r249.py:50`, my run green); FrontierPhysics + Index v5.1.1 in chart identity/basket/TB descriptor (`draft-r249.src.md:28,75–76`); old `frontierCode20`/`automationBenchPartialScore` absent (bans pass); line-117 tau ban holds (`tests/test_draft_r249.py:141–142`); `draft_figures check` exit 0 (my run, pinned); O127 sentence present beside cell table (`scores.md:954`, `emit_docs.py:1555`; `tests/test_emit_docs_o127.py` 9 passed).
FAIL: `perplexity/changes-r249.md` + review copy are **stale pre-render copies** (Dec 27 20:20, 404,176 B vs rendered 468,070 B; 0 E380 hits; last touched `d471b21b`); `rehearsal-7.2a/record.md:195` admits "a human sentence-by-sentence O209 re-read is not this lane's step"; no O209 verdict found; carries from `triage/t-w6a-r2.report.md:16` / `t-w6a-r3.report.md:43` unfulfilled. → **Objection 2.**

### 10. Coverage forecast + 7.2c note in decision list, sent pre-merge — **PASS**
`release/decision-list-draft.md` carries final 20/5/10 + named dropped rows and VulcanBench entry (16 configs); `release/vulcan-v4-v5-comparison.md` rehearsal-day reread dated `2026-12-27T10:39:17Z`; "Figures sent to the coordinator" (`notes/decisions.md` 12:50Z). Merge hasn't happened (7.7 pending).

*(Released / 7.7 excluded per brief.)*

---

## Extra checks requested

**E380 commits** (`8b54a533`, `d5178b1b`, `33441daa`, `cc3fb87b`, `7523d824`): content matches `notes/decisions.md` 13:23Z/13:45Z/13:48Z + ladder F3/F8/R2-5F1/F2 — gate population excludes E170 outcome 3/4 + O94-from-a15 rows, rows stay ranked/clipped with unclipped disclosure + non-holding flag; hull for outcome-3; flag-detail fixes; regen outputs. Marked owner-pending in docs (`decision-list-draft.md:7`, `decisions.md:2,9`, coordinator card 13:30Z) — but only 2 of 5 commit subjects carry "(owner-pending)" → Objection 5.

**Revert-as-set: FAIL literally, PASS as recorded deviation.** In a throwaway archive: `7523d824`, `cc3fb87b`, `33441daa` reverse-apply cleanly in sequence; `d5178b1b` fails (CSV context, `record.md` rename, `decisions.md` context — code hunks apply); `8b54a533` then fails (value_v3 context). This matches the recorded drop path (`decision-list-draft.md:94`, v-r2fix objection 2, Low/accepted): hand-resolved revert + re-plan; if owner picks B, Fable 5.2 holds common/API (2.266× > 2). → **Objection 3 (Low, already recorded).**

**Pinned regen: PASS.** Throwaway `git archive cfad58e2` + symlinked `node_modules`: `PATH=…/.venv/bin:$PATH bash …/release/regen.sh` → exit 0, `{"rendered":"draft-r249.md","figures":229}` + `CHECK_OK`; `git status --porcelain` = **0 lines** after.

**Scores/changelog literals: PASS.** Holds false ×3; ranked 20/5/10 of 41; anchors `v3-2026-12-28-a15{,-common,-aicd}`; `release.py:8` `v3.14.0`, tracks `methodologyVersion 3.12.0`; changelog `valuerank/site/changelog.py:48` v3.14.0 entry states Frontier Leaders labels withheld (O187) + E380 sentence.

**Gate state / test weakening audit: PASS with listing.** No hand-edited gate state (above). Tests diff `88771952..HEAD`: **no** `pytest.mark.skip/xfail/skipif` added (only `parametrize` + the word "skip" in logic/comments); no test files deleted; per-file `assert` and `def test_` counts **never lower** than base (my script: empty lists). The weakenings found at `614215eb` (verify-72breal O1–O7) were repaired in `d2edf105` and re-verified (`verify-72bfix3.md` O1–O9 resolved). Suspicious-but-disclosed: `tests/conftest.py` `repo_copy` skip-missing guard (Objection 6); 5 added `assert … >= …` in new tests (count floors, not replacements).

**`subagent-model-scores.csv`: FAIL (duplicated runs).** Five columns on all 732 data rows ✓. But exact-duplicate rows exist: HEAD 17 dup keys (24 extra) vs base 14 (21 extra, pre-existing); in-range: 335 rows added, 0 removed, incl. **3 exact dup pairs** (`2026-12-27T07:31:59Z ember-1.1 max low`, `…07:46:49Z …medium`, `…09:23:54Z …high`) + 1 same-key different-score pair (`14:11:15Z`). → **Objection 4 (Low).**

Light tests run by me: plan_registry 31 ✓; draft_r249+clip+basket 59 ✓; wbs72_guard+draft+snapshot+e4c 140 ✓; emit_docs_o127 9 ✓; draft_figures check ✓; check_gate ✓; reconcile:aa ✓.

---

## Objections

1. **Medium — Criterion 5 unproven at HEAD.** Full verify evidenced at `614215eb`/`3898f5fb`, not `cfad58e2` (`s75-mac-light.md:5`). Run cloud `npm run verify` at `cfad58e2` before 7.7 and commit the log.
2. **Medium — O209 review incomplete (Criterion 9).** Stale perplexity copies, no O209 verdict on rendered r249 (`rehearsal-7.2a/record.md:195`). Regenerate copies from rendered draft; O209 re-read incl. 7.2a amendments (line-55 templating, E380 sentences).
3. **Low — E380 set doesn't revert cleanly** (`d5178b1b`, `8b54a533` conflict). Already recorded (`decision-list-draft.md:94`); ensure owner-B runbook = hand-resolved revert + re-plan, not `git revert`.
4. **Low — CSV duplicated runs** (3 exact pairs added in-range; pre-existing dups remain). Dedup or explicitly accept; five-column shape is clean.
5. **Low — "(owner-pending)" missing from subjects** of `33441daa`, `cc3fb87b`, `7523d824` (docs bundle them correctly). Cosmetic; fix only if history is rewritten for other reasons — do not churn.
6. **Low — `tests/conftest.py` `repo_copy` guard** changes fixture behaviour (disclosed, `real-7.2b/record.md` Step 5). Confirm no-op on committed trees (s74 clean-tree run supports it).
7. **Low — stale literal in `data/price_records.json` review text** ("3.7 days before 2026-12-31", slip note appended). Dated history; harmless.

## Open questions for the Orchestrator

1. Will full cloud verify be (re)run at `cfad58e2` and its log committed before merge/tag? (Obj. 1)
2. Who performs the O209 re-read, and will regenerated `perplexity/` copies be committed? (Obj. 2)
3. E380 owner A/B still pending — RC cannot merge/tag/release until answered (by design). If B: confirm hand-resolved-revert + hold-replan path is staffed.
4. `currentTariffCostUsd` hull is never non-null in shipped data (no outcome-3 rows; unit-tested only) — accept, or require a synthetic-data check in the release record?
5. CSV duplicates: cleanse in-range pairs now, or leave as pre-existing ledger hygiene for the owner?

**Bottom line:** 8/10 criteria PASS; Criteria 5 and 9 FAIL on evidence completeness (not on product/data correctness). No Critical/High defects found in data, gates, or code. Merge/tag remains blocked on the owner's E380 answer regardless.

<!-- tool calls: {"ctx_read": 9, "bash": 63, "ctx_grep": 1} -->
