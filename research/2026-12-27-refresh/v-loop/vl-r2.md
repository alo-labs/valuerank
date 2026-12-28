# V-loop Round 2 Verification — v3.14.0 RC at `adfcc9d0`

**Tree:** `claude/project-thread-tepg88 @ adfcc9d0`, base `origin/main 88771952`. Read-only: nothing edited/committed/pushed in the working copy (final `git status --porcelain | wc -l` = **0**); throwaway archive/clone under `/private/tmp/claude-501/s/456862339440/scratchpad/vl2-{regen,revert}` removed afterwards; `refreeze.py` never run. Light tests only.

## Acceptance criteria (PLAN.md:533–544, rev 52) — all but “Released”

### 1. Leaves within O59, match sources, clocks pass O60 — **PASS**
Cutoff `2026-12-28T00:10:50Z` (`data/scores.json:observedAt`). My extract of `v3.sourceClocks` (identical on all three tracks): captured 2026-12-26/27 (1–2 d pre-cutoff, ≤30 d O59); `sourceUpdated` before the cutoff day on every board (AICD 2026-12-26 < 12-28 ✓ O60; tbench `sourceUpdated: null` but captured 2026-12-26T23:20Z). The build gates enforce both (regen below passes).

### 2. 36 AA pages reconcile ≤1e-3; carried exempt — **PASS**
My extract: `aaStateReconciliation.reconciled = 36` on common/max/aicd. My run:
```
$ python3 -I research/2026-12-27-refresh/prices/check_gate.py
pages checked: 41 … carried stubs gated like every other page: [gpt-6.2-astra-xhigh, gpt-6.2-astra, gpt-6.1-sol, gpt-6.2-astra-medium, gpt-6.2-astra-high]
GREEN: every row matches expected_gate.json … exit:0
```

### 3. No cross-version/effort transfer — **PASS**
My runs: `test_draft_r249 + test_clip_gate_valuation_outside + test_leaf_enumerations + test_plan_registry_20261227` → **121 passed**; `test_basket.py` → **26 passed** (incl. CritPt-absent-from-weights and FrontierPhysics-leaf pins).

### 4. a15 frozen in cutoff build; dual-runs/bridge; scenarios; search logs ≤7 d — **PASS**
Frozen files (my extract): `v3-2026-12-28-a15{,-common,-aicd}`, `frozenAt 2026-12-28`, `freezing=true`; mainWorkloads max `2774ca1a…`, common/aicd `9c122a3e…` — unchanged vs a14. My run: `e184_check.py …previous-anchors data` → `run:max/run:common/run:aicd`, exit 0 (no E184 skip). `data/v3_dual_run{,_common,_aicd}.json`: `previousAnchorVersion a14 → anchorVersion a15`, `bars` = bridge. Scenarios: `status current`, seed `20261228`. `searchLog` tail: all-provider 2026-12-26, targeted Anthropic/Kimi/OpenCode Go 2026-12-27; `planResearchCoverage {cells:44, uncovered:[]}`.

### 5. Full `npm run verify`; red first — **FAIL (evidence at final head; known pending)**
`verify-cloud-7523d824.md` relays cloud green (2380 py / 372 js / 37 e2e) at `7523d824`; `git diff 7523d824 cfad58e2` is records-only (4 files), so that covers round 1. But `cfad58e2..HEAD` adds code (`valuerank/emit_docs.py`, `site/viewmodel.py`, `draft_figures.py:318 neitherLeading`, new `leaf_names.py`, touched `value_v3.py` strings) and no `verify-cloud-<adfcc9d0>.md` exists; `s75-mac-light.md:5` itself says “the final head needs its own run”. Per brief the coordinator’s cloud run at the new head is still pending — recorded here as criterion-not-yet-proven, **not a new finding**. Red-first sub-bullet: well recorded (`tests-red-before-repin.log`, v-fixes-r1 spot-checks, O209 red tests) — PASS as in round 1.

### 6. `releaseHold.hold=false` ×3, no gate edited; `reconcile:aa` 0; O166 disclosed — **PASS**
My extract: top-level `{"hold": false, "heldRankings": []}`; per-track `gates.hold=false`, every clip entry `hold=false`; `rankingCoverage.flag` carries the O166 “smaller share (informational, no hold)” text on all three (20/41 vs 29/38, 5/41 vs 8/38, 10/41 vs 14/38). `git diff 88771952..HEAD -- valuerank/release.py` = VERSION/DATE only; hold is computed, and my pinned regen (below) reproduces it byte-clean. `regen.sh`’s `aa_reconciliation` step exits 0 as part of CHECK_OK (I did not run `npm run reconcile:aa` separately in the working copy — round-1 hygiene note).

### 7. E170/E216 price records ≤7 d; valuation gate = 3e list — **PASS**
`data/price_records.json:observedAt 2026-12-27T07:40:21Z` (0.69 d before cutoff). My `check_gate.py` run above: GREEN over all 41 rows incl. the 5 carried stubs (17 unverified incl. Claude 5.6 ×9 + Fable 5.2 ×3 + stubs ×5). This is the same evidence as criterion 2.

### 8. Plan side — **PASS**
From `data/plan_cost_routes.json` (275 routes), my extract: Argon `1.5 / $15`, Kimi K3.1 Pro Go `6.0 / $60`, DeepSeek 1017 kept `capturedOn 2026-11-11` (E375 exception ✓); E378 three Ember Go routes exist (`6.0/$60`, 2026-12-26); **0 unresolved `donorRouteId`s**. My grade run (`plan_routes.evidence_grade(route, modelIds[0])`): E371 = **27 routes, all `assumption`**; both E372 clones (`…-high/xhigh-assumption`, 10.92, donor `…-owner-reading` 11.48 resolves) grade `assumption`. O130 re-read recorded at `plan_cost_routes.json:1755` (2026-12-26 freshness lane, figures unchanged). Lifecycle-flagged Plan rows (my extract): common **14**, max **2**, aicd **10** = 7.2a/7.2b expectation (`real-7.2b/record.md` step 4). `check_freshness` passes as a build gate (regen CHECK_OK on committed data); Go-limit-equals-archive is covered by `test_plan_registry_20261227` in my 121-pass run.

### 9. r249 specification — **PASS** (round-1 FAIL resolved)
Latest source is r249; FrontierPhysics is the leaf with Index v5.1.1 identity (`draft-r249.src.md:71,85`); old field names `frontierCode20`/`automationBenchPartialScore` absent (grep clean; `test_draft_r249` bans green in my 121-pass run, incl. the line-117 tau ban). `perplexity/draft-r249.md` is **byte-identical** to the rendered draft (`cmp` → IDENTICAL); `perplexity/changes-r249.md` (240,872 B) carries E380 ×5. O209: `ledger.md:3357-3363` records review + confirmation rounds 2–7 ending on **two clean rounds**; `o209/CONFIRM6-r249.md` “No new High or Medium”, `T-CONFIRM6-r249.md` “Round clean: YES”; round-7 L1–L3 fixes visible at `draft-r249.src.md:69,98,108` (effort columns, VulcanBench SE in S1T, `common.share.*`). E380 lines (`src:63,184` “editor proposal, pending owner ratification…”) hash identical (`01d78751…`) at 7ab77707/d43e215a/f00bac4e/HEAD. `draft_figures check` passes via regen; O127 sentence verbatim at `scores.md:954` beside the report-cell table.

### 10. Coverage forecast + 7.2c note sent pre-merge — **PASS**
`release/decision-list-draft.md:64-65` carries final 20/5/10 with named dropped rows; `:34` carries the VulcanBench-v4/7.2c entry; `release/vulcan-v4-v5-comparison.md` rehearsal-day re-read `2026-12-27T10:39:17Z` (all SAME, no citable v5); figures sent to coordinator (`notes/decisions.md` 12:50Z entry). Merge itself is 7.7, still to come.

*(“Released: v3.14.0 tag + GitHub release + live site” excluded per brief — step 7.7.)*

## Extra checks requested

**E380 commits — content PASS, pending-marking PASS, clean revert FAIL-literal (known/recorded).** `8b54a533` gate-population exclusion + disclosure, `d5178b1b` outcome-3 hull + changelog/history lines, `33441daa` (F3/F8) and `cc3fb87b` flag-detail fixes, `7523d824` regen outputs — all match `notes/decisions.md` 13:23Z/13:45Z/13:48Z and the decision list. Owner-pending everywhere it matters: `decision-list-draft.md:7`, `ledger.md:3353`, `draft-r249.src.md:63,184`, coordinator card (`notes/decisions.md` 13:30Z). (Only 2 of 5 subjects carry “(owner-pending)” — round-1 O5, **rejected** in `t-vl-r1.md`; not re-raised.) My revert trial in a throwaway clone at `adfcc9d0`: `7523d824`, `cc3fb87b`, `33441daa` revert cleanly; `d5178b1b` conflicts (5 files incl. `valuerank/site/changelog.py`, `draft-r249.src.md`, CSV, renamed rehearsal record); `8b54a533` conflicts (6 files incl. `value_v3.py`). This is exactly the recorded drop path (`decision-list-draft.md:97`, v-r2fix objection 2): hand-resolved revert + re-plan; under B, Fable 5.2 holds common/API (2.266× > 2).

**Scores/changelog literals — PASS.** Holds false ×3 (top + per-track `gates.hold`); ranked common **20**, max **5**, aicd **10** of 41; anchors `v3-2026-12-28-a15{,-common,-aicd}`; `version v3.14.0`, `methodologyVersion 3.12.0` on all tracks; `valuerank/site/changelog.py:53` v3.14.0 entry states “Frontier Leaders 5 of 41 against 8, below its 8-row floor, so its interval labels are withheld again (O187)” plus the E380 sentence.

**Pinned regen — PASS.** Throwaway `git archive HEAD` + `git init` snapshot, `node_modules` symlinked from the working copy, `PATH=…/.venv/bin:$PATH bash …/release/regen.sh` → exit 0, `{"rendered":"draft-r249.md","figures":230}` + `CHECK_OK` (230 not 229: `neitherLeading` added post-cfad in f440a974; `data/figures.json:204 "26"`), `git status --porcelain` = **0 lines**. `refreeze.py` never run.

**Gate state / test weakening (`88771952..HEAD`, `tests/`) — PASS with listing.** No gate state edited (above; `tests/conftest.py` diff = the `pinned_clock` instant only — round-1’s `repo_copy` objection O6 was a false positive at cfad and remains absent at HEAD). No added `skip`/`xfail`/`skipif` markers (the 3 textual hits are a `skip=` parameter, a `skip=(…)` argument, and a docstring word). Per-file `assert`/`def test_` counts never lower than base; 229 removed assert lines vs 1,489 added — removals are the documented v3.14.0 re-pins (`real-7.2b/record.md` step 5; strength restored in `d2edf105`). `cfad58e2..HEAD` removes only **7** assert lines, each justified in `v-fixes-r1.md` (O41 listed-page replacement is strictly stronger; provenance-date changes; harness-text update; the CF1 literal “8 of … 10” pin). **Nothing suspicious beyond the disclosed items.**

**`subagent-model-scores.csv` — five columns PASS; duplicated runs FAIL-literal (decided).** All 783 data rows have 5 fields. Exact-duplicate keys: HEAD 17 keys / 24 extra vs base 14 / 21; in-range introductions are the same 3 pairs as round 1 (`2026-12-27T07:31:59Z/07:46:49Z/09:23:54Z ember-1.1 max 5`). Binding disposition: `t-vl-r1.md` O4 **REJECTED** (internal ledger, no code consumer; owner hygiene). No new evidence since round 1 (post-cfad rows added none).

**Round-1 fixes + post-cfad commits — PASS.** All accepted v-fixes landed in `f440a974` and still present (`viewmodel.py:635,847` listed/O41 branch; `draft_figures.py:318 neitherLeading`; `ledger.md:3353` E380 entry; decision-list AGENTS.md:19 line). O209 rounds 2–7 landed (`7ab77707..85727288`) with the `leaf_names.py` root-cause fix and all verifier-checked pins. `git diff cfad58e2..HEAD -- valuerank/value_v3.py` is **two evidence-description strings only** (tb4/sweTracks provenance) — no scoring/gate logic touched; E380 rule lines unchanged since `7ab77707`. My light tests at HEAD: **121 + 26 + 15 passed** (`test_draft_r249`, clip-gate, leaf-enumerations, plan-registry, basket, neitherLeading, site-viewmodel-pages).

## Objections

**New objections: none.** No new Critical/High/Medium/Low found at `adfcc9d0`.

Carried items (already decided/recorded; **not** re-raised with new evidence):
1. **Criterion 5 unproven at final head** (known; coordinator cloud run pending per brief) — Medium-by-criterion, expected to close when `verify-cloud-<sha>.md` lands.
2. **E380 five-commit set does not revert cleanly** — Low, accepted/recorded (`decision-list-draft.md:97`); HEAD file list above confirms, does not worsen, the hand-resolved-revert path.
3. **CSV duplicated runs** — Low, rejected as owner hygiene (`t-vl-r1.md` O4).
4. **“(owner-pending)” absent from 3 E380 commit subjects** — Low, rejected (`t-vl-r1.md` O5).

## Open questions for the Orchestrator

1. Will the cloud `npm run verify` log be committed as `verify-cloud-<final-sha>.md` before 7.7 — and is `adfcc9d0` the frozen RC head for it (any further commit re-opens criterion 5 and the regen evidence)?
2. E380 owner A/B is due by **2027-01-02T22:54Z** (decision list `:7`); if B, is the hand-resolved revert + re-plan staffed, given `d5178b1b`/`8b54a533` now also conflict in `changelog.py`/`draft-r249.src.md` at HEAD?
3. AGENTS.md:19 L12 edits still await owner confirmation (decision-list entry) — confirm they ride with the E367/E368 ratification ask.

**Bottom line:** 9/10 criteria PASS; criterion 5 FAILs only on missing final-head verify evidence (known pending). Round-1’s two FAILs are closed (O209 complete; verify interim-recorded). No new defects in data, gates, code or tests. Merge/tag remains blocked on the owner’s E380 answer by design.

<!-- tool calls: {"bash": 32, "ctx_read": 1} -->
