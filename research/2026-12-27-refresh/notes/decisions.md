# v3.14.0 refresh: autonomous decisions

Each entry: choice, reason, alternative.

## D-W1 New Wokey week (2026-12-14 to 2026-12-21), 2026-12-27T07:30Z
- Choice: keep the O235 figures exactly as the owner admitted them (Pro $205/wk, Max 5x $785/wk, Ultra $1,974/wk) for v3.14.0; disclose the newer week (Pro $213/wk, 32 accounts; Ultra $2,045/wk, 13 accounts; Max 5x unchanged) in the release notes and the neighbour note; raise adoption for the owner when they return.
- Reason: O235 is an owner decision on specific figures, and WBS 5 says a new week is raised as a decision, not applied. Changing an owner decision needs the owner's approval. The new Ultra week rests on about half as many accounts, and the gain is small (Pro about 46.2x vs 44.42x, Ultra about 44.3x vs 42.77x).
- Alternative: adopt the new week now. It is fresher, but it would change an owner-admitted figure without the owner's approval.

## D-E376 AI Coding Daily sixth project column, 2026-12-27T07:34Z
- Choice: keep the sixth project column excluded (O236 five-project score, O215), now bound by header text so the column reorder cannot mis-bind it.
- Reason: the column was renamed from Bug Finding to Bug Fixing with a new sort id (11 to 15) and differs on all 73 shared rows; no archived page says it is the same project, so including it would add an unverified leaf.
- Alternative: treat it as the same project and include it. That would change the owner's five-project choice without evidence; left for the owner on return.

## D-LANE build_scores.py ownership split, 2026-12-27T07:36Z
- Choice: WBS 1.3's build_scores.py edits were folded into the 1.1–1.3 pipeline lane as patch text, applied by a follow-up lane after the 1.4 onboarding lane (which owns build_scores.py) finished.
- Reason: two lanes must never write the same file at once.
- Alternative: serialise 1.3 and 1.4 entirely, which would have delayed 1.4 by one lane run.
## D-units FrontierCode supplement unit, 2026-12-27T07:48Z
- Choice: the five E370 FrontierCode 2.0 supplements for the carried GPT ids are stored as `unit: fraction`, value = Cognition percent / 100; r249 amends E370's wording.
- Reason: FrontierCode's documented raw domain is fraction 0-1 (quality.py LEAF_DOMAINS, E110 clip_audit) and every precedent fill is fraction; the plan's percent wording made leaf_evidence() stop the build.
- Alternative: change LEAF_DOMAINS to percent (touches every FrontierCode reader and the anchors) or convert inside leaf_evidence (a hidden unit rule).

## D-costjs-notes (2026-12-27, WBS 2.4)
Choice: `declinedTasksMarker.meaning` is the note printed on every captured cost chart, else null; each chart's notes stay verbatim in its own `notes` list, so no text is lost.
Reason: the plan asks only to record the legend verbatim; the canonical Python never reads `meaning`, and per-chart notes carry every text for the footnote register (O100/O103).
Alternative: join divergent notes into one string (rejected: invents a composite text AA never printed).

## Acceptance log, 2026-12-27 07:52Z
- Accepted on Verifier PASS (ember-max): WBS 1.1-1.3 pipeline (v-w1a-pipeline, 3 Lows), 1.4 onboarding (v2-w1b-onboard, 1 Low), 1c AICD, 3 tbench, 3b bug hunt, 3d cognition, 3e prices (v-w3e-prices, 3 Lows), 4.0 Meta meter (2 Lows), 5 neighbours note.
- Lows routed: f-lows-1 (3e O1/O2 wording, 1.4 note, capture test O3). v-w1a O1 (build_aa_metrics FrontierCode fallback on None) waits for w21-stubs to release build_aa_metrics.py. v-w3e O3 (closed-world tests test_e366_banded_valuation, test_e4c_release) stays with WBS 6 as planned.
- The bug-hunt committed-snapshot test stays red until the integration run of `python3 -m valuerank.build_bug_hunt_board` (WBS 2.2 integration). Reason: the board is rebuilt from the refreshed capture; regenerating it early would pin pre-refresh data. Alternative (regenerate now) rejected for that reason.
- WBS 4.2 Xiaomi and Z.AI: read in the built-in browser after the lane's JS-shell miss; both no change (see plan/freshness/DECISIONS-PENDING.md, archived with sha256). Alternative (record as not reached) rejected: O167 needs every provider checked within 7 days of the cutoff.
- v-w3e observation that aa_mapping lacks gpt-6.3-astra-low: checked, all 41 cohort ids are in data/aa_mapping.json; no action.
- 07:58Z WBS 2.4 (AA cost-chart capture JS) accepted: v2-w2-costjs PASS, C1/H1/M1/L1/L2 resolved; Low N1 (final totals in notes) routed to f-costjs-n1. Low R1 (expected_gate Opus/Sonnet wording) fixed by f-lows-1b, verifying. v-f-l1-lowfix check 1 fixed by f-l1c-lowfix (alternative wording; 8-field list kept), re-verifying. O1 (build_aa_metrics None fallback) fixed by f-w1a-o1, verifying.
- 08:01Z WBS 1.2a/1.3 (w1-buildscores) accepted: Verifier PASS; Low (cause-A count wording) to f-bs-low; row tests stay red until the 2.2 rebuild (cause B/C, disclosed). WBS 2.1 (w21-stubs) CONDITIONAL PASS: H1 High accepted (check_regime_bounds exempts any page lacking releaseDate; fix: explicit carried_ids), L1 (header capture date) and L2 (stub rebuild + tautological assert) accepted; all three to fixer f-w21-h1 at Sonnet High (one rung up, high tier skips Haiku). Alternative considered: defer H1 to WBS 6; rejected because the 2.2/7 builds rely on the guard. wbs5 Low re-verified PASS (v2-f-l1-lowfix).
- 08:05Z **WBS 4.1/4.2 x4 lanes**: v-x4-kimi CONDITIONAL PASS (H1 change record not machine-applicable, M1 GH #6597 exclusion, M2 checker); v-x4-opencode CONDITIONAL PASS (High E375 scoping, 4 Mediums); v-x4-claude-incr FAIL (H1 Huryn archive missing, M1/M2). All objections accepted (Orchestrator rating, Verifier-checked; no verdict changes); fixers at Sonnet High (high tier, one rung up, Haiku skipped). x4-claude-incr's CSV score corrected 5→3 (row was written before its Verifier failed it). Alternative: let 4.3 rescope records itself — rejected, the lane deliverables must be correct as evidence. **v-f-lows-1b PASS** (R2 Low pre-existing → f-r2-low).
- 08:10Z **f-w21-h1** (Sonnet High) applied H1/L1/L2 with red/green; 162 passed; re-verify v-f-w21-h1 launched. **v-f-w1a-o1 PASS**; its Low V-O1-1 (no committed test for {new:0.0, old:0.42}) accepted, folded into a later low lane. **WBS 2.2 launched in parallel with v-f-w21-h1** (Ember Max): the fixer's red/green evidence makes the regeneration order safe; if the re-verify fails, apply_aa reruns after the fix. Alternative: wait ~15 min serially — rejected, apply_aa is rerunnable and cheap.
- 08:14Z **v-f-costjs-n1 PASS, v-f-bs-low PASS** (WBS 2.4 N1 and WBS 1 cause-A wording closed). **WBS 2.3 second reader v-w23-manifest PASS**: 30/30 exact registrations right incl. O123 vendor agent and effort synonyms; 0 missed among 77 "other" rows; closed world 107=107; footnotes: 2 known texts, newNotes empty. Its Medium M1 accepted: retained rows Claude Haiku 5.5 (Max) and Claude Opus 5.5 (Medium) keep the stale reason "another effort or variant of a cohort model"; fix to "model outside the cohort (O51)" via build_inputs.py reason logic, queued after WBS 2.2's apply_aa finishes (same destination files; reasons do not affect any score). f-r2-low done, Verifier launched.
- 08:22Z **v-f-w21-h1 PASS** (WBS 2.1 accepted; Lows O1 → f-w21-o1, O2 deferred to WBS 6 closed-world tests). **v-f-r2-low PASS**. **check_gate.py exits 2 (36 vs 41 pages)**: caused by WBS 2.1's 5 carried stubs, not a price drift; f-gate-carried (medium, Ember XHigh) makes the check mirror assemble exactly, never a silent exclusion. V-O1-1 test added as labelled retrospective coverage (f-vo11), since the code is already right.

## 2026-12-27 08:08Z
- w22-apply (WBS 2.2) ended exit 0: verify_aa green, apply_aa + build_aa_metrics run. Two test failures reported. (a) manifest test: pre-refresh data/scores.json, resolves at score regeneration (known cause B/C). (b) test_carried_stubs: data/aa_mapping.json now names gpt-6.1-sol "GPT-6.1 Sol" while the WBS 2.1 stub says "GPT-6.1 Sol (max)". Decision: keep build_inputs' uniform single-sibling naming rule (bare family when only one cohort point, as for Tencent Hy4 Flash) and regenerate the stubs from the mapping, which is how write_carried_stubs is designed; alternative (special-case "(max)" for carried stubs) rejected because it forks the naming rule. Queued with the M1 reason fix in one post-apply lane after v-w22-apply.
- Hazard noted: build_inputs reads data/aa/coding_agents_manifest.json as the previous manifest, which apply_aa has now overwritten; the post-apply lane must pin the previous manifest to the 2026-12-17 release copy before any re-run.
- data/coverage_matrix.json rewrite accepted as build_aa_metrics' declared output.
- f-x4-kimi ended exit 0 (checker 9 failures -> 0); f-w21-o1 ended exit 0. Verifiers launched: v-f-x4-kimi, v-w22-apply, v-f-w21-o1 (ember-max).
- Milestone commit 798aefcc pushed.

## 2026-12-27 08:13Z
- Verifiers all PASS: v-w22-apply (WBS 2.2 accepted pending the post-apply lane), v-f-x4-kimi (Kimi 4.1 accepted; Low R1 "six"->"five" registry keys at plan/kimi/reports.json:99, folded into the WBS 4.3 apply lane), v-f-w21-o1 (2.1 notes accepted; two Lows need no change), v-f-gate-carried (3e check_gate accepted: 41 pages, carried stubs gate as "valuation basis unverified", like any page with no AA price vector), v-f-vo11 (V-O1-1 accepted as retrospective coverage).
- PLAN.md 3e acceptance text "all 36 pages" becomes "every aa-pages page (41: 36 full + 5 carried)" at the next plan revision.
- Launched f-w22-post (ember-xhigh, medium): gpt-6.1-sol stub requestedName follows the mapping; M1 manifest reasons recomputed; previous manifest pinned to the v3.13.0 blob 303f73b8; re-run inputs, apply and metrics. Alternative considered: a "(max)" naming special case, rejected because it forks the naming rule.

## 2026-12-27 08:18Z
- v-f-x4-opencode PASS: OpenCode Go 4.1/4.2 accepted (1 High, 4 Medium, 3 Low applied; checker 41 PASS, mutations fail; Argon/Kimi/Ember scoped records hit 1/1/0 routes). Two Low residuals sent to a low fixer (f-x4-opencode-low) rather than carried, since fixers fix accepted Lows between rounds.
- For the WBS 4.3 apply lane: DeepSeek and Hy4.1 records are excluded from partitionSplits by label only; plan_admission never reads "adoption", so 4.3 must omit them from partitionSplits explicitly and a test must pin that.
