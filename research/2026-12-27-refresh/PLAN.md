# ValueRank v3.14.0 refresh plan (2026-12-27 AEDT; UTC day 2026-12-26), revision 52

Owner request (Shafqat, 2026-12-26 22:39Z): continue from the handoff and refresh all ValueRank benchmarks, autonomously.
Base: origin/main 88771952 (v3.13.0 data, methodology 3.11.0, anchors a14, cutoff 2026-12-17T08:32:22Z). Branch: claude/project-thread-tepg88.
Next ids: O237 onward (owner decisions only; none taken here), E367 onward (this plan uses E367–E376, E378 and E379, plus E377 only if 3e registers a banded record). Runbook: docs/refresh-and-release.md. New methodology version: 3.12.0
(leaf succession and basket redefinition are methodology changes).

Revision 2 applies the round-1 review: 21 objections, 20 accepted by the Triager (t1-plan, Opus Medium), #5 rejected (facts correct).
Triage log: triage/r1-objections.md and triage/r1.md.
Revision 3 applies the Advisor review (a1-plan, Fable Medium, report in triage/a1-advice.md): new leaf key for FrontierPhysics,
carried stubs score nothing, Orchestrator calls numbered as E (pending owner ratification), LiveBench stays on 20261106 (O211),
Claude 5.6 routes as separate labelled assumptions after a mandatory four-stage search, and the missing WBS items.
Revision 4 applies R-loop round 2 (Reviewer r2-plan, Ember Max; Triager t2-plan, Opus Medium; triage/r2-objections.md, triage/r2.md):
11 of 12 accepted (Critical 1, High 1, Medium 6, Low 3), #2 rejected as resolved in rev 3. Changes: a15 refreeze inside the cutoff build
with scenarios and per-ranking dual runs; carried-entry merge mechanism; per-file builder/clock substeps; AA version strings; searchLog
entries and route tests; 26 new manifest rows; runbook preflight; canonical cost-chart legend; deadline instant and VALUERANK_NOW pin
rule; E369 narrowed; CSV rows per run.
Revision 52 applies the plan's own slip clause (4.3 slip steps; no new decision): target build day 2026-12-28 UTC, the earliest day the rules allow (coordinator request 2026-12-27T09:45Z); the 7.2a rehearsal runs pinned to a 2026-12-28 instant; slip steps by lane w-slip28; 7.2c's row list is superseded by the full list in release/vulcan-v4-v5-comparison.md (16 cohort configurations without a v4 row, Verifier v-72c O1).
Revision 51 applies the WBS 7.2 tooling V-loop round 4 plan text (Triager t-w72-r4, Opus Medium, triage/t-w72-r4.report.md; docs only, no logic): 7.2b's re-pin clause adds the anchorVersion literals, the previous-anchors path names research/2026-12-27-refresh/release/previous-anchors/ at all three places, and the before-stamp failure includes a crash part-way through the freeze, with the (a15,a15,truncated) case on the README's manual fallback.
Revision 50 applies A-loop round 12 (Advisor a13-plan, Fable Medium, triage/a13-advice.md; Triager ta13-plan, Opus Medium, triage/ta13.md: Low only, 1/1 accepted narrowed; the second consecutive clean A-loop round, so the A-loop closes and execution (step 4) starts): the slip path and Risks say a cutoff day after 2027-01-04 hard-expires the SemiAnalysis routes and their transfers.
Revision 49 applies A-loop round 11 (Advisor a12-plan, Fable Medium, triage/a12-advice.md; Triager ta12-plan, Opus Medium, triage/ta12.md: Low only, 4/4 accepted, three narrowed; a clean round, the first of the two needed to close the A-loop; Low-only fixes need no R-loop re-entry): 7.2a's rehearsal runs refreeze, the per-ranking dual runs against a14, the bar bridge, `value_v3 scenarios` and a rebuild before it reads `releaseHold.hold`, records each ranking's main workload hash beside a14's and its measured Plan reference count, and gains an E184 no-dual-run branch; the copied coverage builder keeps the 80-point AI Coding Daily value when the excluded sixth column is blank; emit_docs.py:1240 and r248:28 and :79 state the aicd exclusion as dated facts, the leaf label is kept; E379's alternative records that removal would stop the O157 freeze.
Revision 48 applies R-loop round 37 (Reviewer r37-plan, Ember Max, triage/r37-objections.md; Triager t37-plan, Opus Medium, triage/t37.md: Low only, 1/1 accepted narrowed; the second consecutive clean round, so the R-loop re-entry ends and A-loop round 11 follows): the AA-leaf search path bypasses the board-cell lookup and the dict claim excepts terminalBench.
Revision 47 applies R-loop round 36 (Reviewer r36-plan, Ember Max, triage/r36-objections.md; Triager t36-plan, Opus Medium, triage/t36.md: Low only, 2/2 accepted; clean, the first of two for the re-entry): the coverage builder's AA-leaf searches take the board-leaf shape with an open-web step, and critpt becomes frontierPhysics in all three field tables.
Revision 46 applies A-loop round 10 (Advisor a11-plan, Fable Medium, triage/a11-advice.md; Triager ta11-plan, Opus Medium, triage/ta11.md: 4/4 accepted, Medium 1 narrowed, Low 3; not clean, so the A-loop streak resets and the changed parts go back through the R-loop): the aicd sixth project column was re-scored in 73 of 73 shared rows, so 1.5 binds the five O236 columns by header in both branches and 3a's metric sentence is true in both (E376); 3a names the coverage builder's AA-leaf search path and a pre-7.2a search check; fresh Bug Hunt notes derive their read date and commit; the OpenCode Go hy4-flash entry gets a recorded disposition.
Revision 45 applies R-loop round 35 (Reviewer r35-plan, Ember Max, triage/r35-objections.md; Triager t35-plan, Opus Medium, triage/t35.md: Low only, 2/2 accepted, one narrowed; the second consecutive clean round, so the R-loop re-entry ends and A-loop round 10 follows): the Argo basis names this capture's update instant and the LiveBench basis drops the copied edit clause's claims; both stale literals join the ban list.
Revision 44 applies R-loop round 34 (re-entry after A-loop round 9; Reviewer r34-plan, Ember Max, triage/r34-objections.md; Triager t34-plan, Opus Medium, triage/t34.md: Low only, 7/7 accepted; the first clean round of the re-entry): 1.4 cites the matcher table spans and lists the TB4_BASE_NAMES tuples; 3a's source-date test states each expected value's derivation, bans the stale metric and basis literals, sets the LiveBench Last-Modified clause from this capture and makes the Bug Fixing Test rename conditional on 1.5; the copied coverage builder's tbench fields (:505-:519) are named.
Revision 43 applies A-loop round 9 (Advisor a10-plan, Fable Medium, triage/a10-advice.md; Triager ta10-plan, Opus Medium, triage/ta10.md: 3/3 accepted, Medium 1, not clean; the A-loop streak resets): 3a sets every copied `sources[key].updated`/`updatedBasis` from this capture under a test against the third-party capture files, rewords the Bug Finding metric text, drops the 4.0 tbench read (Medium); 3-0's rate test uses a 0.05 tolerance on a stated join key; 3c's command is literal with a relative capturePath assert; 1.4 names both tbench matcher tables, removals included; the decision list records the scrape rebuild. Not Low-only, so the changed parts go back through the R-loop before A-loop round 10.
Revision 42 applies A-loop round 8 (Advisor a9-plan, Fable Medium, triage/a9-advice.md; Triager ta9-plan, Opus Medium, triage/ta9.md: Low only, 1/1 accepted; a clean round, the first of the two A-loop rounds needed): new substep 3-0 rebuilds the tbench.ai 4.1 scrape file build_tb4 and coverage need (tbench/tbench-scrape-2026-12-26.json, from the saved rendered rows, tested and byte-identical), named in the WBS 3 row, 3a and 3c, with the VALUERANK_NOW pin stated literally; the section-1 refresh:external cell corrected.
Revision 41 applies R-loop round 33 (r33-plan, Ember Max, triage/r33-objections.md; Triager t33-plan, Opus Medium, triage/t33.md: Low only, 1/2 accepted (#1 rejected: Low-only rounds are clean under the v9 rule, and t32's closing sentence is superseded); the second consecutive clean round, so this R-loop re-entry ends): the red test's and the emitter red test's present-tense bans become literal-string bans, decidable without a date predicate, and dated history is written in the past tense.
Revision 40 applies R-loop round 32 (r32-plan, Ember Max, triage/r32-objections.md; Triager t32-plan, Opus Medium, triage/t32.md: Low only, 4/4 accepted, three narrowed; a clean round, the first of this re-entry): r248:92's present-tense VulcanBench sentence joins the 6a rewrite and the 7.2c amend list, with the dated-history allowance per `_SENTENCE` unit; the lint call passes `release_day(s)`; the pre-check is marked interim, the 7.2a scratch `check` being the binding gate; 7.2c's amend steps are given per file.
Revision 39 applies R-loop round 31 (r31-plan, Ember Max, triage/r31-objections.md; Triager t31-plan, Opus Medium, triage/t31.md: 7/7 accepted, Medium 1 and Low 6, five narrowed; not a clean round): 6a's lint pre-check is defined as `lint` with `known_names` and `configuration_names` on scores filtered to the cohort ids (5 problems on r248 at lines 43, 44, 55, 162); line 55's whole sentence loses its departed-model mentions (the today-branch ignores dates); the O209 reviewer and 7.2a cover the whole 6a re-read set; emit_docs.py:61 reworded; the rename alternative counts about 110 tracked files; present-tense "only on request" banned; VulcanBench wording dated to the 2026-12-26 capture, with an amend path and named 7.2c re-read targets; the Risks line dated.
Revision 38 applies A-loop round 7 (Advisor a8-plan, Fable Medium, triage/a8-advice.md; Triager ta8-plan, Opus Medium, triage/ta8.md: 2/2 accepted, Medium 1 and Low 1, both narrowed; not a clean round): 6a rewrites r248 lines 43, 44 and 47 (Index reconciliation) from the 2026-12-26 pages with no sign claim, rewords line 55's example, widens the re-read rule to undated present-state sentences naming a model or a count, and adds a lint pre-check with the new cohort's names (red on r248, green on r249); WBS 1.1 rewrites the basket.py:41 comment; the VulcanBench wording becomes dated (archived 2026-12-05; the 2026-12-26 page shows no archive notice) in emit_docs.py:1240, r249:80, third-party/README.md:22 and :78 and new O38 notes, with a red-test ban on the present-tense "v5 board is draft data"; `VULCAN_LABEL` is kept (decision list); 7.2c hashes the v4 page and CSV and states the banner removal.
Revision 37 applies R-loop round 30 (r30-plan, Ember Max, triage/r30-objections.md; Triager t30-plan, Opus Medium, triage/t30.md: 1/1 accepted, Low; clean round, second of the streak, so the R-loop re-entry ends): the "today" rule is case-insensitive and governs over the named minimum list, which adds lines 55 and 124 and all three of line 34's parentheticals. A-loop round 7 reviews the whole plan.
Revision 36 applies R-loop round 29 (r29-plan, Ember Max, triage/r29-objections.md; Triager t29-plan, Opus Medium, triage/t29.md: 3/3 accepted, all Low; clean round, first of the streak): the "today" clause is defined by `draft_figures._SENTENCE` and the re-read list names lines 19, 23, 43, 53, 58, 59, 93, 98, 100, 108, 133 and 137 (the false placeholder carve-out removed); line 63's literal becomes `{{max:anchorVersion}}`, the max track's string; 7.2a's post-amendment render/check re-runs in the scratch tree against the rehearsal's scores.
Revision 35 applies R-loop round 28 (r28-plan, Ember Max, triage/r28-objections.md; Triager t28-plan, Opus Medium, triage/t28.md: 6/6 accepted, Medium 2/2 narrowed, Low 4/4; not a clean round): 6a re-reads every no-placeholder "today" clause against the WBS 3/3d/3e results (line 34's "fills none today" reworded) and 7.2a re-checks them with a defined amendment path (amend, regenerate changes-r249.md and the review copy, O209 re-read, render/check, before 7.4); line 63's `v3-2026-12-17-a14` literal and "fills none today" join the red-test bans; the undefined WBS-3 scratch render is removed (7.2a is the render gate); 7.2a re-checks the changelog's Frontier Leaders sentence against `labelGate`; the acceptance line requires the red test and the O209-reviewed changes-r249.md.
Revision 34 applies A-loop round 6 (Advisor a7-plan, Fable Medium, triage/a7-advice.md; Triager ta7-plan, Opus Medium, triage/ta7.md: 2/2 accepted, Medium 1 narrowed, Low 1; not a clean round): 6a covers the Frontier Leaders withheld-label state at r248:117 (no None tau placeholder), the a14-against-a15 dual run at :63, the v5.1.1 capture and banded rows at :162, the extended red test and the named changes-r249/review-copy step; the decision list, Risks, changelog and 7.2a record the Frontier Leaders drop and `labelGate` per ranking. The changed parts go back through the R-loop, then A-loop round 7 reviews the whole plan.

Revision 33 applies R-loop round 27 (Reviewer r27-plan, Ember Max; Triager t27-plan, Opus Medium, triage/t27.md: Low 1/1 accepted, narrowed; a clean round, the second, so the R-loop re-entry ends): the 6a v5.1.1 check names the three present-tense statements (r248:28, :42, :76), start-dated statements and dated re-captures keep v5.0.x.

Revision 32 applies R-loop round 26 (Reviewer r26-plan, Ember Max; Triager t26-plan, Opus Medium, triage/t26.md: Low 5/5 accepted, #1 #2 #5 narrowed; a clean round): 6a red test bans the old field names case-sensitively and checks v5.1.1 as current (no bare "Index v5" ban); the line-95 citation quotes the hard-coded sentence; 6b defines its routes by the plan_admission.py:520 predicate, no literal date, red test with another date and a part-stamped route; the AGENTS.md:19 clause is written in 7.2c after the re-read; PR #7 joins the WBS 6 decision list.

Revision 31 applies A-loop round 5 (Advisor a6-plan, Fable Medium, triage/a6-advice.md; Triager ta6-plan, Opus Medium, triage/ta6.md: 3/3 accepted, Medium 1, Low 2, #2 #3 narrowed; not clean): new 6a (spec draft r249 carrying E367–E370 and E379, red test on the latest draft body, r249 under the O209 review, render and check in the 7.2a rehearsal); 6b (generated O127 sentence beside the report-cell table, red test); 7.2c rehearsal-day re-read of the v5 page dating the note and the AGENTS.md clause; 7.2a records the passing-cell count; acceptance criterion for r249; housekeeping 8 records PR #7 in the decision list, not on a card (coordinator relay). The Medium change goes back through the R-loop for the changed parts, then the A-loop continues on the whole plan.

Revision 30 applies R-loop round 25 (Reviewer r25-plan, Ember Max; Triager t25-plan, Opus Medium, triage/t25.md: Low 1/1 accepted, narrowed; the second consecutive clean round, closing the R-loop re-entry): E379 says E194 stops the build from the first allowed day and O81 raises by the planned build day.

Revision 29 applies R-loop round 24 (Reviewer r24-plan, Ember Max; Triager t24-plan, Opus Medium, triage/t24.md: Low 4/5 accepted, #2 #3 narrowed, #5 rejected; a clean round): title and id range name E379; E379's alternative is restated under O224 (removal, since unstamped routes stop the build); the O81 red test names its cells input; 1.2b records the cohort sha256.

Revision 28 applies A-loop round 4 (Advisor a5-plan, Fable Medium; Triager ta5-plan, Opus Medium, triage/ta5.md: 4/4 accepted, two narrowed; Medium 1, Low 3): E379 stamps `admittedOn` on the three report-pair routes under O127 (red tests first) and the soft-expiry crossing dates are corrected to the `partitionStage` ages; 3a reuses the existing aa/cohort.json with a hash check; the decision list offers the owner VulcanBench v4 runs on request; the Haiku 5.5 queries are kept on purpose. The changed parts go back through the R-loop.

Revision 27 applies R-loop round 23 (Reviewer r23-plan, Ember Max; Triager t23-plan, Opus Medium, triage/t23.md: 4/4 accepted at Low, two narrowed; clean round; with round 22 the R-loop re-entry ends after two consecutive clean rounds): E378 names its template route and per-model fields; the DeepSeek 1017 route's published status is pinned; the separate Anthropic entry option is specified field for field; the Muse Code Power comparison multiple is 11.48 for max and 10.92 for the E372 clones.
Revision 26 applies R-loop round 22 (Reviewer r22-plan, Ember Max; Triager t22-plan, Opus Medium, triage/t22.md: 1/1 accepted, Low; clean round): the acceptance line's Go-limit check excepts the superseded DeepSeek 1017 route (E375).
Revision 25 applies R-loop round 21 (Reviewer r21-plan, Ember Max; Triager t21-plan, Opus Medium, triage/t21.md: 4/4 accepted, three narrowed; Medium 1, Low 3): WBS 4.3 enumerates every E375/E378 write and owns their tests, E378 routes built field for field incl. `planPriceUsd: 10`, DeepSeek 1017 excluded from the re-capture list and the API-equality map (no 1214-to-1017 transfer, O8), WBS 6 names E378, and the Fable 5.2/Haiku 5.5 queries are logged in a dated Anthropic entry written by 4.3.
Revision 24 applies A-loop round 3 (Advisor a4-plan, Fable Medium, triage/a4-advice.md; Triager ta4-plan, Opus Medium, triage/ta4.md):
7 of 7 accepted (Medium 3, Low 4). Changes: OpenCode Go limits cited from the archived API JSON, Kimi K3.1 Pro Go route corrected to
$60 / 6.0, a limit-equals-API test, DeepSeek snapshot disposition, confirmed Go routes re-captured (E375); Muse Ember 1.1 Go routes (E378);
Anthropic staged search extended to Fable 5.2 and Haiku 5.5 Claude-plan cells; degraded-search disclosure; dated VulcanBench v5 clause;
target build day and go/no-go day.

## What changed at the source (facts captured 2026-12-26/27)

- AA Intelligence Index is **v5.1.1** (methodology page, saved): FrontierPhysics (54 tasks, ×3 repeats, Index weight 10%) replaces CritPt v2
  hard subset; AutomationBench-AA v1.5 counts **100** tasks (was 657). Other seven evaluations unchanged. Recomputing each current page's
  published total as Σ weightedCostPerTask ÷ weight × tasks reconciles all 36 current pages (worst 8.7e-4 < 1e-3).
- AA renamed page fields: `frontierCode20`→`frontiercode20`, `frontierCode`→`frontiercode` (values identical), and
  `automationBenchPartialScore`→`automationbenchPartialScore` (the rename coincides with v1.5: values changed).
- Chart (108 circles, read 22:54:29Z): frontier 17, near 11; Claude Opus 5.6 (5 efforts) and Sonnet 5.6 (4) entered; Muse Ember 1.1
  high/xhigh entered. 13 configurations left the frontier/near gap and are retained once under O145.
- GPT-6.2 Astra (4 efforts) and GPT-6.1 Sol pages are stubs (no Index cost; Sol deprecated) and are not plotted (checked against all 108
  chart tooltips). cohort-diff.md shows their previous-chart (2026-12-17) values; its column header says so.
- Cost charts lag: FrontierCode 1.1 chart has no Opus/Sonnet 5.6 rows; ITBench-AA has no cohort rows. Coding Agent Index: 107 rows,
  26 new row ids, 1 relabelled, 0 vanished (aa/manifest-proposal.json; 30 exact registrations).
- Non-AA boards (all re-read 2026-12-26, hashes in third-party/capture-manifest.json): LiveBench latest release 20261216 (not taken; E373); Terminal-Bench 4.1
  board updated 2026-12-22T16:34Z; VulcanBench v4 updated 2026-12-15 (v5 absent); Argo v1.4.3 2026-12-22; Bug Hunt meta 2026-12-25,
  HEAD f74fd0b; AI Coding Daily dated December 26th 2026 (87 rows, re-scored, columns reordered).

## Cutoff and anchors

- Cutoff = the instant `npm run build:scores` stamps (never set VALUERANK_NOW). O60 needs every board's last update before the cutoff's
  day, and AI Coding Daily updated 2026-12-26, so the build runs on or after 2026-12-27 UTC. The binding age rule is the inventory gate (`aa_reconciliation.py`: now − observedAt
  ≤ 7 days, inventory observedAt 2026-12-26T22:54:29Z), so the cutoff build runs by **2027-01-02T22:54Z**; after that every AA source is
  re-captured. Target build day: **2026-12-28 UTC** (moved from 2026-12-31 at rev 52, 2026-12-27T10:38Z: the earliest day the rules allow, coordinator request; 4.3's slip steps re-run for it) (lifecycle flags: after 4.3's E379 stamp the report pairs age on `partitionStage`, plan_routes.py:711: Google AI Pro Gemini 4 Neon is
  possibly-superseded from 12-27 and GPT-6.2 Sol and GPT-6.2 Astra from 12-28; nothing changes from 12-28 to 01-02, so the build day inside that span does not change the flags); the 7.2a rehearsal runs before the build, pinned to a build-day instant; go/no-go on **2027-01-01 12:00Z** at the latest: if the build has not run
  by then, it runs on 2027-01-01 or 2027-01-02 before the bound, or, if WBS 1-6 cannot finish by 2027-01-02T22:54Z, every AA source is re-captured and the plan's dates move; a cutoff day after 2027-01-04 puts the eleven SemiAnalysis routes (evidence 2026-10-06) and the routes resting on them past the 90-day hard expiry (O155: listed, flagged, out of the label competition; plan_routes.py:38, :198-200, :224-225), so 7.2a's flag count, r249's Plan sentences and the decision list are redone before that build. Any AA read after the stamp moves the cutoff, re-captures every AA source and re-freezes. The cutoff build runs unpinned;
  every rebuild after it (freeze reruns, scenarios, verify) pins `VALUERANK_NOW` to `ranking_summary.json` observedAt (the 2026-12-17
  regen.sh pattern).
- O59: every non-AA capture is at most 30 days before the cutoff (all are 2026-12-26 except Cognition's FrontierCode 2.0 `data.json`, captured 2026-12-03, which WBS 3d re-captures before the build: a dated new capture, since `check_source_clocks` judges O59 on `capturedOn` alone, value_v3.py:966-981).
- Anchors: freeze **a15** at the new cutoff (O65: AA re-captured after the 2026-12-17 cutoff; workload redefined by E367/E368; reference rows left or lost cost); unconditional. Mechanism (2026-12-17 precedent e4c/refreeze.py + regen.sh): copy the three a14 files
  (`v3_frozen.json`, `v3_frozen_common.json`, `v3_frozen_aicd.json`) to research/2026-12-27-refresh/release/previous-anchors/, bump
  `ANCHOR_POLICY` 14→15, freeze each ranking inside the cutoff build before tracks are built, then the O12/O120 dual run per ranking
  against a14, the old-to-new bar bridge, and `value_v3 scenarios` regenerated pinned to the stamp. Own high-tier task (WBS 7.2).

## Decisions (Orchestrator under the owner's 2026-12-26 delegation; editor ids, each marked "pending owner ratification")

| id | decision | why |
|---|---|---|
| E367 | FrontierPhysics succeeds CritPt v2 (hard) at its weight (3.33 in every ranking) under a **new leaf key `frontierPhysics`** read only from AA's `frontierphysics` field. No fallback to any CritPt field (`critptAgenticHard` stays in aa_metrics as raw, unscored, as O220 did for GDPval-AA). Basket residual: 54 tasks, Index weight 0.10. Partial-credit leaf (not in SOLVED_FRACTION_LEAVES); sampling n=54 labelled an approximation. A zero score (GPT-6 Luna low) counts. | O136 used a new key when the benchmark changed (`tbScience`); CritPt v2 is still on 34 pages, so a shared key risks a cross-benchmark read; FrontierPhysics covers all 36 current pages, keeping CritPt would unrank Ember high/xhigh (O36). Real fork: flagged for ratification; a CritPt-kept comparison is cheap with separate keys. |
| E368 | AutomationBench-AA v1.5 replaces v1.x: 100 tasks, score read only from `automationbenchPartialScore`; the old field never fills the leaf. Confirm on AA's evaluation page that the score (not only the cost) is over 100 tasks. Disclose: sampling SD about 2.6× wider (13⅓% of quality), continuing rows moved −0.104 to +0.099. | AA publishes only v1.5; O8; no transfer across versions |
| E369 | FrontierCode 2.0 field rename only: readers of `frontierCode20` take `frontiercode20` first, the old spelling as fallback (values identical, checked on every page). The bare `frontiercode` field (FrontierCode 1.x; on 9 pages, values differ from 2.0) is not read. Not applied to any other leaf. | old captures stay readable |
| E370 | GPT-6.2 Astra ×4 and GPT-6.1 Sol (stub pages, unplotted) retained once under O145 and listed with **no AA-sourced leaf or cost**; each takes Cognition's FrontierCode 2.0 score (the `v2_0Map` of the WBS 3d re-capture; on the 2026-12-03 capture 44.19, 44.12, 43.56, 42.20, 39.65, recomputed from the new capture, never hard-coded) as a registered O153 supplement entry written in WBS 3d, which also enters its O41 indicative quality, so check_cognition_fills (value_v3.py:2439-2446, run over ranked and listed rows at :3197-3198) passes; with no cost they stay listed: no 2026-12-17 value enters any score or indicative value (pages 9.7 days older than the chart, beyond the 7-day one-state rule). Removed from a15 anchor references (API and the `gpt-6.1-sol@chatgpt-pro-500` Plan reference); O38 searches logged. | O145, E282 precedent; one-state rule |
| E371 | Claude Opus 5.6 and Sonnet 5.6 Plan routes: after the mandatory four-stage search (O164/O222), any cell no admitted report covers takes the O235 Wokey medians as **separate labelled assumption routes** (not added to `claude-*-wokey-o235`, which is Opus 5.5 only and graded "reports"), modelled field for field on `claude-max5x-claude-fable-5-1-common-wokey-assumption` (`valueMultipleKind: user_assumption`, `donorRouteId` naming the O235 route, `sourceEvidenceClass: owner_admitted_gateway_median`), so plan_routes.evidence_grade (:155-160) grades them `assumption`: one route per configuration id in aa_mapping (5 Opus 5.6 ids, 4 Sonnet 5.6 ids, each set including the unsuffixed max id) on each of Pro, Max 5x and Max 20x (27 routes); tests assert grade `assumption` and full id coverage. Before that, check for a limit or price announcement at the 5.6 launch (O77/O83) and confirm Pro availability (O217 precedent). | O235, O40/O217 transfer; build stops on an uncovered cell |
| E372 | Muse Ember 1.1 high/xhigh each take a separate labelled `user_assumption` route on Muse Code Power with `donorRouteId` = `muse-code-power-muse-ember-1-1-owner-reading` (the O234 owner reading) and no `sameModelAcrossEfforts`: the same-model branch is unbuildable because that donor is `owner_measurement`, not in `CONTROLLED_KINDS` (plan_routes.py:41, rejected at :401-402). Fields, one route per configuration (O45): `modelIds` `["muse-ember-1-1-high"]` and `["muse-ember-1-1-xhigh"]` respectively; `valueMultipleKind: user_assumption`; `evidenceClass: user_assumption` (as on the Claude assumption routes; no code branches on it beyond publication.py:73, so grades and multiples are unchanged) and `sourceEvidenceClass: owner_measurement`, with `numeratorKind`, `allocationRegime` and `sourceEvidenceId` as on the donor (never the Claude routes' `owner_admitted_gateway_median`); plan, fee, `valueMultiple: 10.92` and `apiEquivalentUsd: 546` (the donor's comparison multiple, its lower bound, plan_routes.py:802-805: these routes are never rebased, :683-685, so the clones are never cheaper than the donor row; the test asserts both), a caution naming the donor (it may cite the 11.48 midpoint) and that allowances may differ by effort, in `assumptionScope` and `notes`; each clone's own `planLabel` naming plan, fee, model with effort (high / xhigh), "labelled assumption" and the donor id, as on `claude-max5x-claude-fable-5-1-common-wokey-assumption` (test: neither contains "owner measurement" or "report pair"; `publication.plan_evidence_label` returns "Provisional assumption" for both; each clone's `notes` are its own assumption-framed text, never the donor's, and contain neither "not an owner assumption" nor "counts as an admitted concordant report pair"); every remaining donor field copied (`validFrom`, `checkedOn`, `sourcePublicationDate`, `sourceUrl`, `confidence`, `provisional`) except `measurementCapacityStatus` (the donor's own measurement) and no route-level `asOf` (only the registry-level one is read, value_v3.py:1124); and none of the donor's report-pair identity fields (no `ownerMeasurementReportPair`, `independentReports`, `measurementWindow`, `identification` or `valueMultipleLower`/`Upper`: one assumed multiple). The grade test covers both `plan_routes.evidence_grade` and `site.evidence.route_grade` (evidence.py:35 grades any `ownerMeasurementReportPair` route "estimate"), each returning "assumption". A test asserts both routes grade as assumption, never measured (plan_routes.evidence_grade :155), and that check_same_model_routes is not engaged. WBS 4.0 records whether Meta now documents the meter denomination as a dated, archived note only. Everyday, High and Maximum have no Ember route. | O87, O88, O126, O234 |
| E373 | LiveBench stays on release 20261106 (O211), re-read in full for in-place edits (O68); 20261216 is not taken. Moving is an owner choice; while the owner is away it is decided on the recommendation (stay) and recorded, with choice, reason and alternative, in the WBS 6 decision list. | O211 |
| E374 | Cutoff disclosure: the build:scores stamp, run between 2026-12-27 and 2027-01-02 UTC; AI Coding Daily (dated 2026-12-26) then passes O60; any AA read after the stamp moves the cutoff (O65). Basket admission and O17 subset scoring are the build's existing rules (O15/O57/O17 for admitted components only); the per-ranking admission result is published, no new rule. | runbook; O60; E217; O65 |
| E375 | O167 freshness scope: the dated all-provider freshness check's `changesFound` is a list of dicts `{provider, type, date, record}` (check_freshness reads `change["provider"]`, value_v3.py:842) listing every limit, price, metering, credit and reset change found (O167's "limit, price and metering changes"; credit O111, reset O156), on any provider's plans, whether or not a cohort route sits on them. Found in the 2026-12-26 check: Anthropic (holiday promotion, benign limit; banked reset), Kimi (weekly quota removed on all plans, limit, undated, observed 2026-12-26; O84 splits every Kimi plan) and OpenCode Go (Gemini 4 Argon allowance $30→$15, limit, undated). Kimi and OpenCode Go each get a typed `limit` change record (`date` = the first-seen day 2026-12-26 where the provider gives none, E365 style; `direction: benign` for Kimi (weekly quota removed, 5-hour window and price unchanged, plan/freshness/README.md:36; still splits every Kimi plan, O84) and `direction: adverse` for OpenCode Go, O196; record `provider` the routes' provider: `"Kimi"`; `"OpenCode"` with `plans: ["OpenCode Go"]`, `modelIds: ["gemini-4-argon"]`, since only Argon's limit changed and applies(), plan_admission.py:214-223, narrows only by `modelIds`; the Kimi record stays all-plans, O84), and the existing route `opencode-go-gemini-4-argon-dollar-limit` is updated to `monthlyLimitUsd: 15`, `apiEquivalentUsd: 15`, `valueMultiple: 1.5`, `planLabel` at $15, `notes` rewritten to derive 1.5 from $15, `sourcePublicationDate` and `checkedOn` 2026-12-26, the expired "50% off through 2026-11-30" clause dropped from `openCodePrices` (`sourceUrls` unchanged), and no `changeDetectedOn` or `blockingChangeOn` (re-captured at the new limit), `capturedOn` 2026-12-26 (the evidence clock for `provider_dollar_limit`, plan_routes.py:199/246; `checkedOn` never restarts it) and `sourceReference`/`sourceUrl` at plan/freshness archive/opencode-go-v1-models.json (the `go` limit, `gemini-4-argon` go 15; full sha256 9dc48a5eecb8b390812eeb168187479278c040de25feb2f22d3025a8fbc810cd, MANIFEST.tsv:12), the docs page archive/opencode-go-docs.html (MANIFEST.tsv:10) kept in `sourceUrls` for the fee and terms only, since it carries no Argon dollar figure (O198 recomputes the multiple from the stored limit, value_v3.py:1153, so a stale $30 would publish silently). The same archived API read shows `kimi-k3.1-pro` at go 60 (a change logged in the 2026-11-26 README, Finding 1, row 27, never applied): `opencode-go-kimi-k3-1-pro-dollar-limit` is updated the same way to `monthlyLimitUsd: 60`, `apiEquivalentUsd: 60`, `valueMultiple: 6.0`, `planLabel` at $60, `notes` deriving 6.0 from $60, `capturedOn`/`checkedOn`/`sourcePublicationDate` 2026-12-26, source the API JSON as for Argon, with a second typed OpenCode `limit` record (`provider: "OpenCode"`, `plans: ["OpenCode Go"]`, `modelIds: ["kimi-k3-1-pro"]`, `direction: benign`, `date` 2026-12-26, first-seen) in `changesFound` and `partitionSplits`. DeepSeek: the API now lists the 2026-12-14 snapshot at the same $100 limit; `opencode-go-deepseek-v4-1-flash-1017-dollar-limit` is kept at `capturedOn` 2026-11-11 (not re-captured: the archive has no 1017 row, and 1214 evidence is never transferred to 1017, O8) with a `notes` line saying OpenCode now lists the 1214 snapshot and the 1017 route is superseded; it publishes `expiry_status` "possibly-superseded" (older than `SOFT_EXPIRY_DAYS`, plan_routes.py:230; asserted in 4.3) (disposition in the decision list; alternative: retire the route; both DeepSeek snapshots are outside the cohort, so no ranked value moves). Every other `provider_dollar_limit` route whose limit the archived API read confirms unchanged (Haiku 5.5 ×5, GPT-6 Luna ×5, MiMo-V2.6-Pro) is re-captured: `capturedOn` and `checkedOn` 2026-12-26 and the API JSON added to its sources, so no confirmed route is published as possibly superseded. Each also gets a staged search entry, flagged `singleProvider: true` (else all_provider(), value_v3.py:793-797, counts it as an all-provider search and moves `searchCutoff`), dated on or after the check, whose `providers` list contains the `changesFound` provider string exactly (the `changesFound` entries use `provider: "Anthropic"`, `"Kimi"` and `"OpenCode Go (O198)"`: labels for the search check, separate from the change records' `provider` (`"OpenCode"` for OpenCode Go) that applies() reads; the staged entries carry `providers: ["Anthropic"]`, `["Kimi"]`, `["OpenCode Go (O198)"]`) (the 4.1 Claude 5.6 entry names "Anthropic"; 4.1 adds staged Kimi and OpenCode Go searches naming "Kimi" and "OpenCode Go (O198)", the strings past entries use), so check_freshness (:843-848) passes and O167's owed search is done. The 2026-12-21 Claude limit record splits the report partition (O83) but the O235 Wokey routes stand: they are owner-admitted `owner_admitted_gateway_median` evidence, not `plan_reports` cells, and their standing-limit figure is conservative during a benign temporary promotion; the routes resting on those medians gain a one-line caution in `notes` saying so: defined by rule, not by list: the three `claude-*-wokey-o235` routes plus every route whose `donorRouteId` names one of them (on the 2026-12-27 registry, 50 existing routes, all `sourceEvidenceClass: owner_admitted_gateway_median`: the two Fable `*-wokey-assumption` routes and 48 `*-opus55-assumption` routes, plus the E371 routes created, at most 27: 53 today, 80 if all 27 are created); the nine `*-opus55-assumption` routes marked `controlled_account_workload_projection` and every SemiAnalysis-backed route are controlled measurements and get no such caution (applied and tested in 4.3). Availability-only changes (Google Gemini Helium 2026-12-18, Anthropic 5.6 availability 2026-12-21) are typed O105 records recorded in the check's notes, not in `changesFound`. Providers the check could not reach (Xiaomi, Z.AI: JS shells) are retried in 4.2 through the built-in browser; any still unreached is named in the check's notes with the attempt instants. Tests: check_freshness passes with this log; fails if the only Anthropic, Kimi or OpenCode Go staged entry predates the check; a `changesFound` given as a string fails with a `ValueError` from a new list-of-dicts guard in check_freshness (owned by 4.3) rather than a TypeError; `searchCutoff` still equals the freshness check's `searchedOn` with the single-provider entries present; the Argon route publishes multiple 1.5 with no "$30", 3x/3.0 derivation or "2026-11-30" text in any string field of the route, `expiry_status` "fresh" and `label_denied` false; no OpenCode Go route other than the Argon and Kimi K3.1 Pro routes is flagged by the two OpenCode records; every `provider_dollar_limit` route's `monthlyLimitUsd` equals the archived API `go` value for its model (opencode-go-v1-models.json, matched through an explicit route-to-API-id map in the test: every effort of a model maps to its base API id, e.g. `claude-haiku-5-5-high` → `claude-haiku-5-5`, `kimi-k3-1-pro` → `kimi-k3.1-pro`; the superseded `opencode-go-deepseek-v4-1-flash-1017-dollar-limit` is excluded from the test by name, and any other route missing from the map or whose API id the archive does not list fails); the Kimi K3.1 Pro route publishes 6.0 with no "$15" or 1.5 derivation; every re-captured Go route has `capturedOn` 2026-12-26 and `expiry_status` "fresh"; and check_freshness fails when the separate Kimi or OpenCode Go staged entry is removed. | O167, O84, O105, O111, O156, O198 |
| E376 | AI Coding Daily's sixth project column (headed "Bug Fixing Test" at the 2026-12-26 capture, "Bug Finding Test" on 2026-12-17) stays excluded with the consistency penalty (O236), whichever project it is: the five O236 columns (Laravel, React-TS, Python, Improve-Speed, Edge-case) bind by header text and are identical in all 73 (model, harness) rows the two captures share, while the sixth column differs in 73 of 73 (also in the 44 rows whose tested date did not move; 4 of the 87 new rows leave it blank), so it is likely a reworked test, not a rename. The O215 overlap reason is kept only if 1.5 archives evidence of project identity; otherwise the question whether a reworked sixth project stays excluded waits in the decision list for the owner's return (no card; O236's 80 points are unchanged in both branches). | O236 |
| E378 | Muse Ember 1.1 on OpenCode Go (O198/O203 pattern): the archived API read lists `muse-ember-1.1` at go 60 with `limited_regions: true`; three `provider_dollar_limit` routes (`opencode-go-muse-ember-1-1{,-high,-xhigh}-dollar-limit`, one per cohort effort, `modelIds` the exact cohort id) built field for field from the template `opencode-go-kimi-k3-1-pro-dollar-limit` as updated under E375 (structural fields such as `provider: "OpenCode"`, `evidenceClass: "provider_dollar_limit"`, `valueMultipleKind`, `numeratorKind`, `assumptionScope`, `valuationBasis`, cap shares copied; per-model fields set fresh: `openCodePrices` from the archived `muse-ember-1.1` cost block ($0.07 / $0.35 / $0.002 cache read), `aaListPrices` from the WBS 3 AA capture for Muse Ember 1.1 (never from the template, O8), `sourceReference`/`sourceUrl`/`sourceUrls` as for the Argon route under E375, `validFrom` 2026-12-26, `notes` rewritten for Muse; `plan: "OpenCode Go"`, `planPriceUsd: 10`, `monthlyLimitUsd: 60`, `apiEquivalentUsd: 60`, `valueMultiple: 6.0`, `capturedOn`/`checkedOn`/`sourcePublicationDate` 2026-12-26, `planLabel` at $60, source the API JSON; `planPriceUsd` is required by the O198 recompute, value_v3.py:1153), with a `notes` caveat quoting the docs' region limit (archive/opencode-go-docs.md, "Availability is limited to regions permitted by Meta's Geographic Use Policy"). Route-selection tests: Muse Code Power (11.48 for max; E372 clones at 10.92 for high/xhigh, the donor's lower bound, plan_routes.py:803) still wins; the Go routes appear as disclosed alternatives. Alternative: no Go routes, with the reason recorded (they cannot win). Pending owner ratification. | O198, O203 |
| E379 | Report-pair admission stamp (O127): `chatgpt-plus-gpt-6.2-sol-user-reports`, `chatgpt-plus-gpt-6.2-astra-user-reports` and `google-ai-pro-gemini-4-neon-user-reports` rest on seven reports dated 2026-11-25 to 11-30, admitted at v3.7.0 (commit 1e2ad7f5, O223) but carrying no `admittedOn`, so from the first allowed build day (window ending 2026-12-27) `check_report_window` (plan_routes.py:326-331, E194) stops the build, and `check_routes` (plan_admission.py:516-523, O81) also raises by the planned build day. 4.3 writes `admittedOn: "2026-12-03"` on each of the seven `independentReports` items; it records an existing admission, so the multiples stay 11.72, 8.19 and 27.93. Alternative: remove the three routes (left unstamped they stop the build, E194/O81); GPT-6.2 Sol and Astra rows then fall back to their common-gpt-assumption routes, and Gemini 4 Neon configurations have no Plan row and stay ranked on the API basis (O224); removal would also likely leave Frontier Leaders with about 1 and AI Coding Daily with 0 measured Plan anchor references, so the O157 freeze would stop (value_v3.py:1837-1838, `plan_measured` :1790-1794), needing a further owner decision on those rankings' Plan anchors. Pending owner ratification. | O127, O223 |

Owner-facing flags (in the final report, not holds): VulcanBench v4 (archived 2026-12-05; its 2026-12-26 page no longer shows the archive notice) has no Opus 5.6, Sonnet 5.6 or GPT-6.3 Astra low row,
so those frontier rows are listed not ranked (O38) and the O166 coverage-drop flag will fire. No owner cards while the owner is away
(coordinator relay 2026-12-27T01:49Z, under the owner's autonomy delegation): each of these is decided on the recommendation and written,
with choice, reason and alternative, into the decision list for the owner's return (WBS 6): VulcanBench stays on v4 (the move to v5 stays
the owner's, AGENTS.md:19; staying is the status quo), E367, E373, and E372 (alternative: the O235 pattern, extending the donor's `modelIds`
at grade "reports"; E372 stays the default).
The Anthropic holiday promotion is a benign temporary limit change; the O235 Wokey routes stand through it (E375) with a one-line caution.

## Runbook §1 checklist (dated; standard command or research substitute, with evidence)

| step | status | command / substitute | evidence |
|---|---|---|---|
| preflight (runbook prerequisites) | to do | clean worktree at base 88771952 on the working branch; `.venv` pip installs; `npx playwright install chromium`; full base `npm run verify` in a Claude cloud session (Testing rule) | log in notes/ |
| AA chart capture | done 2026-12-26 22:54Z | built-in browser + aa/chart-capture.json | 108 hovers, path |
| frontier roster | done | `python3 -m valuerank.frontier` | aa/frontier-output.txt |
| roster onboarding (aa_mapping, matchers) | to do | WBS 1.4 | tests |
| build:aa (pages) | done as substitute | aa/capture_pages.py → aa-pages.json (41 entries, 5 stubs) | file + hashes |
| capture:basket | done as substitute | aa/capture_cost_charts_all.js, coding_agents_capture.json; canonical scripts/capture-aa-cost-charts.js extended to record the legend and notes verbatim (replacing hardcoded `DECLINED_NOTE`), with a test (WBS 2.4) | files |
| capture:deepswe | n/a | DeepSWE withdrawn (O49) | — |
| refresh:external | done as substitute | third-party/ captures (LiveBench; tbench 4.1 HTML payload and rendered rows, the scrape-shaped file rebuilt in 3-0) | capture-manifest.json; tbench/capture.json |
| 7-day inventory gate | to do | aa_reconciliation_inventory.json dated 2026-12-26 | reconcile:aa |
| O64 manifest | to do | classify and register all 26 new row ids + 1 relabelled (closed world over 107 rows) | manifest diff |
| O100/O103 notes | to do | footnote register incl. page/CAI/cost-chart notes | register diff |
| hand-curated files | to do | per WBS 3's builder table (one builder, capture input and clock field per file) plus aa_mapping, aa_reconciliation_inventory, provider_claims, plan_cost_routes (WBS 4.3), plan_allowance_measurements (if changed) | git diff + builder second run byte-identical |

## WBS (tier per item; tiers: low = local explicit edit, medium = connected/investigative, high = consequential or rule-heavy)

1. **Pipeline adaptation (high)** — TDD, red first, in valuerank/:
   1.1 Precondition: a dated note aa/automationbench-v1.5.md quoting AA's AutomationBench evaluation page that the benchmark (score and cost) covers 100 tasks, page archived with SHA-256; without it E368 is not applied. basket.py: automationbench-aa 657→100; critpt-v2-hard 40 → frontierphysics 54 / 0.10 (new key); red = a 2026-12-27 page fixture fails
       reconciliation; the basket.py:41 comment is rewritten from the 2026-12-26 pages (24 of 36 reconcile exactly; 12 Claude pages,
       Opus 5.6 ×5, Sonnet 5.6 ×4, Fable 5.2 ×3, differ by at most 8.75e-4, inside O175's 1e-3 band), with no sign claim. (medium)
   1.2 Field readers, named by symbol (every reader of `frontierCode20` and `automationBenchPartialScore` in build_aa_metrics, value_v3,
       cost_diagnostics, quality, emit_docs, viewmodel; found by grep, not line number): FrontierCode 2.0 new-then-old (E369; bare
       `frontiercode` not read); AutomationBench new only, with a red test that an old-only page is missing. (high)
   1.2b After 1.2, fix the build_inputs.py leaf readers (old names `frontierCode20`/`automationBenchPartialScore` at :257-262), drop the
       dead CritPt v2 entry from `leaves_cfg` (:261-264; E367 keeps `critptAgenticHard` raw and unscored, FrontierPhysics is already listed),
       take the header capture date (:270-271) from aa-pages.json `capturedAt` instead of a literal (`CLEAN_DATE` :23 changes only if the
       footnote register is reviewed again), and regenerate its outputs aa/aa-leaves.json (:308) and aa/missing-aa-leaves.md (written at :309; the 2026-12-27 copy was read with the old
       field names and is wrong, e.g. Ember high listed missing FrontierCode 2.0 and AutomationBench-AA); a check asserts no page is
       reported missing a field it carries, and aa/cohort.json (no leaf fields; regenerating it would refetch AA, a second AA state
       against O65) stays byte-identical (sha256 ce013b3cdbefe2ca8d6703948bb371e30fcb28f4f7160e240fe592c430e47002, recorded 2026-12-27). build_inputs.py runs only before 2.2's apply_aa.py applies (after it, the data manifest it reads as
       "previous" at :183 already holds the new rows and manifest-proposal.json would show 0 new): a pre-flight guard at the top of `main()`,
       before any write, loads data/aa/coding_agents_manifest.json and coding_agents_capture.json, counts in memory the capture ids missing
       from the data manifest, and exits non-zero with nothing written if the count is 0 (it checks the data manifest, not the proposal
       file on disk). (low)
   1.2a AA version strings: every "Index v5.0"/"v5.0.2" label (build_aa_metrics benchmarkVersion, provider-claim exact-version gate and
       note; capture_aa.py; viewmodel `AA_SOURCE`) set to v5.1.1 consistently with test literals; the claim gate compares against v5.1.1
       (a claim citing v5.0 is no longer exact-version); aa_reconciliation inventory-vs-metrics version check passes; every data/provider_claims.json
       entry is re-checked against the v5.1.1 gate (build_aa_metrics.py:361) and either updated with source and date or recorded "no
       change" in the WBS 1 notes (this owns the §1 provider_claims row). (medium)
   1.3 FrontierPhysics leaf under new key `frontierPhysics`, every surface (about 22 refs in 9 modules, 21 in 6 test files):
       build_aa_metrics (:38/:310; `critptAgenticHard` kept raw, unscored), value_v3 mapping and residual (:64/:79/:2164), basket
       (:37/:44), quality labels/source/weights, build_scores (:274/:1061), emit_docs, publication/viewmodel URLs (:99), cost_diagnostics
       (:36/:61/:72; not a solved-fraction leaf), SAMPLING_TASKS n=54 (approximation); red tests: CritPt-only page leaves the leaf
       missing; GPT-6 Luna low scores exactly 0. (high)
   1.4 Onboarding: Claude Opus 5.6 (5 efforts), Sonnet 5.6 (4), Muse Ember 1.1 high/xhigh, GPT-6.3 Astra low in aa_mapping, matchers,
       provider map, LiveBench/AI Coding Daily/Argo/Vulcan/tbench alias lists; one matching test per configuration. The tbench tables are
       two: `build_tb4.EXACT_ALIAS` (:23-36, E4a comment :34) and `exact_match.TB4_BASE_NAMES` (:34-67). Remove the three aliases whose ids left the cohort
       (`gemini-4-carbon`, `muse-ember-xhigh`, `claude-opus-5-5`; tests/test_build_tb4.py:64 requires every alias id in aa_metrics), add the
       three new exact rendered rows ("Opus 5.6 (max)" → `claude-opus-5-6`, "Sonnet 5.6 (max)" → `claude-sonnet-5-6`, "Muse Ember 1.1 (xhigh)"
       → `muse-ember-1-1-xhigh`), update the :34 comment; in TB4_BASE_NAMES extend "Muse Ember 1.1" (:64) to ("muse-ember-1-1", "muse-ember-1-1-high",
       "muse-ember-1-1-xhigh") and add "Opus 5.6" ("claude-opus-5-6", "claude-opus-5-6-xhigh", "claude-opus-5-6-high", "claude-opus-5-6-medium",
       "claude-opus-5-6-low") and "Sonnet 5.6" ("claude-sonnet-5-6", "claude-sonnet-5-6-high", "claude-sonnet-5-6-medium", "claude-sonnet-5-6-low"),
       as aa/cohort.json lists them, so `select_tb4_row` (exact_match.py:105-111) finds the rendered xhigh and max rows; record the resulting `matchedN` after 3c runs. `persistent` already
       handled (E4a). Any bare-name effort assignment needs a research record and an id (O135/O66). (high: identity errors propagate to every leaf)
   1.5 AI Coding Daily column reorder (Laravel, React-TS, Python, Improve-Speed, Bug Fixing, Edge-case): parse_aicd.py binds the five
       O236 columns by `<thead>` header text, not position, in both branches, and records every other project column as excluded with
       its header text (today "Bug Fixing Test"); red test first: it fails on a missing O236 header and on an unrecorded extra column; the
       value-level test is the five-column identity across the 73 (model, harness) rows the 2026-12-17 and 2026-12-26 captures share,
       against each capture's `rawCells`. E376 records the 73-of-73 result (five columns identical, sixth column different in every
       shared row). The O215 overlap reason is kept only if archived board evidence shows project identity; otherwise the question
       whether a reworked sixth project stays excluded goes into the decision list for the owner's return (O236's 80 points are unchanged
       in both branches; no card while the owner is away). (high)
   1.6 Development runs: targeted pytest on Mac (light). Final gate in WBS 7.
2. **AA inputs (high: carried pages are where cross-version contamination can occur)** —
   2.1 merge: each of the 5 `error` entries in aa-pages.json is replaced, **in the file on disk before apply_aa.py runs** (apply_aa.py:28
       copies aa-pages.json verbatim; build_inputs.py merges only in memory), by research/2026-12-27-refresh/aa/write_carried_stubs.py
       (idempotent: a second run is byte-identical), with a stub of exactly this shape:
       `{"id", "url", "requestedName" (optional, from data/aa_mapping `displayName`, matching every other page's shape), "carried": true, "capture": {"observedAt": "2026-12-17T…"}, "model": {"slug": <aaSlug>, "effort": {"slug": <aaVariant>}, "notes": []}}`
       where `<aaSlug>`/`<aaVariant>` are the configuration's data/aa_mapping values and the script asserts `<aaSlug>` equals the Dec-17
       page's `model.slug` (the pages dict is keyed by `model.slug`, value_v3.py:296/:1094; ids such as `gpt-6.2-astra-xhigh` differ from
       slugs such as `gpt-6-2-astra-xhigh`) and `<aaVariant>` its `model.effort.slug` (identity checks build_aa_metrics.py:284-290 then
       pass); no `metrics`, `costs` or other `model` keys (document stamp stays new); no 2026-12-17 metric or cost value is copied (change
       build_inputs.py, which now copies whole Dec-17 `model` payloads at :48-50; this merge belongs to 2.1: delete :48-50 so no Dec-17 `model` payload enters `pages`, and replace
       them with an assert that every aa/cohort.json id, cohort and retained, is in `pages` and that the 5 previously failed ids are stubs
       with `carried: true` of the shape above). Red tests first, against the readers that touch `model`
       (build_aa_metrics.py:273/:284-290, value_v3.py:296/:1094/:1443): the stub loads without KeyError or identity error, and a carried
       id publishes no AA-sourced leaf, no cost and no indicative value from any AA leaf (E370), and the build passes
       check_cognition_fills with the five stubs present (red first: the stub without the O153 supplement stops the build). If a reader cannot take the stub, add a guard there under the same
       red test rather than adding keys to the stub (build_inputs.py readers are 1.2b). (high)
   2.2 verify_aa.py: Ember checks moved to high/xhigh, carried pages exempt from chart tolerance (reason stated), vanished manifest rows
   inspected rather than asserted zero; verify_aa.py reads its expected counts (new/relabelled/vanished rows, retained, circles) from manifest-proposal.json and
       chart-capture.json (108), not literals; apply_aa.py --dry-run then apply (build_inputs.py is not rerun after this, 1.2b); then run `python3 -m valuerank.build_aa_metrics` (apply_aa.py
       does not, apply_aa.py:16; build_tb4.py:88 and build_scores.py:803 read its output), asserting data/aa_metrics.json carries v5.1.1 and
       the new capture stamp, before WBS 3.
   2.3 O64 manifest: 26 new + 1 relabelled; footnote register (O100/O103). (medium) A second reader (separate Verifier run) checks every
       `exactRegistrations` entry that binds a row to a cohort configuration against the AA row label and the configuration's model and effort,
       and every new row the E267 grammar does not match that is classified "other", recorded in the WBS notes: `exact_agent_records`
       (value_v3.py:1012-1026) matches a label's model and effort only against the mapping's own family and `aaVariant` strings and ignores
       the agent prefix, so the second reader covers what the grammar cannot: whether the mapping's family and effort are right, the agent
       prefix, and effort synonyms.
   2.4 scripts/capture-aa-cost-charts.js: port the Select-all legend step and the cookie decline from aa/capture_cost_charts_all.js:17-32,
       and record the legend and notes verbatim (replacing hardcoded `DECLINED_NOTE`), red test first; `test:js` (package.json:26) holds
       100% line, branch and function coverage on `scripts/**`, so the new branches are covered before 7.5. (medium)

3. **Non-AA boards (high)** — one substep per hand-curated file; each builder is copied into research/2026-12-27-refresh/third-party/
   with its input paths pointed at this capture, run, then run again (second run byte-identical); its pin/release and source clock are
   recorded inside the file (O60/O69):

   | file | builder (copied, paths updated) | capture input | clock field the build reads |
   |---|---|---|---|
   | data/bug_hunt.json, data/bug_hunt_scoreboard.json | e4b/build_third_party.py (scoreboard_document, bug_hunt_document) | Bug Hunt repo pinned at f74fd0b | models[].observedAt; scoreboard capturedAt/sourceUpdated |
   | data/bug_hunt_board.json | valuerank.build_bug_hunt_board | same pin; dated dir research/2026-12-26-bug-hunt-ranking/ (created in 3b) the board test globs | `readAt`/`boardUpdated` (site view only; not a gated source clock) |
   | data/swe_tracks.json | e4b/build_third_party.py (swe_tracks_document) | LiveBench 20261106 table.csv (re-read 2026-12-26T23:21Z), VulcanBench v4, Argo, AI Coding Daily captures in third-party/ | `sources[key].capturedAt`/`.updated` (value_v3.py:749-752) |
   | data/livebench.json (legacy) | e4b/build_third_party.py (livebench_legacy_document), release 20261106 kept | same LiveBench capture | observedAt |
   | data/tb4.json | valuerank.build_tb4 | data/tb4-scrape.json (gitignored) copied from third-party/tbench/tbench-scrape-2026-12-26.json (built in 3-0) | source.capturedAt |
   | data/leaf_evidence.json | coverage/apply_leaf_evidence.py (searches); 3d (cognitionCapture, the five Cognition supplements) | this release's leaf-searches.json (O36/O38 searches within 7 days of cutoff; E240 open-web discovery); the 3d Cognition capture | searches[].searchedOn; cognitionCapture.capturedOn |
   | data/source_rereads.json | hand entry under a test | one O68 record per board found unchanged, naming the pinned capture's hash | rereads[].reReadAt |
   | data/v3_configuration_map.json | aa/build_configuration_map.py + apply_aa.py | aa_mapping + aa-pages.json | from frontier capture |
   | data/price_records.json | e4b/prices pattern (archived pricing pages, review note) | this release's prices/ dir (E170/E366 recheck) | top-level `observedAt`, ≤7 days before the cutoff (value_v3.py:1160-1162) |
   | data/plan_reports.json | WBS 4 | four-stage search output | reports[].windowEnd |

   Substeps that the builders need before they can run byte-identical:
   3-0. rebuild the tbench.ai 4.1 scrape: no saved file has the 7-cell-header shape build_tb4.py:65-67 and coverage's
       `parse_rendered` read (rows-v41.json is 76 dict rows from the HTML payload; capture.json says the rendered scrape JSON stayed
       in the page). A tested script, third-party/tools/rebuild_tbench_scrape.py, writes tbench/tbench-scrape-2026-12-26.json from
       tbench/rendered-v41-rows.txt: `rows[0]` = ["RANK","MODEL","AGENT","RESOLUTION RATE","RELEASE DATE","TOKENS","COST"] plus the
       63 rendered rows, `scrapedAt` "2026-12-26T23:20:35.777Z", `finalUrl` "https://www.tbench.ai/?version=4.1", and a
       `captureMethod` saying it is rebuilt from the saved rendered rows, naming that file's sha256 dc381b59260c43c4….
       Red first: the test asserts 63 rows after the header, every row splits into 7 cells that pass `parse_rate`/`parse_cost`,
       and every rendered rate and ± half-width is within 0.05 (+1e-9) of rows-v41.json's for the same key, the key being
       (f"{model} ({effort})", agent) built from the payload's separate `model`/`effort` fields (unique there; all 63 rendered rows hit it;
       Python rounding of 45.15 and 44.85 is why no `round(x, 1)` comparison is used); it fails before the script exists. Two runs
       are byte-identical, and the file's sha256 is recorded in capture.json. A re-scrape is the fallback only if the
       conversion test cannot pass (a non-AA read; the cutoff does not move; O60 holds while the board's last update, 2026-12-22,
       is before the cutoff day).
   3a. build this release's coverage file (coverage/build_coverage.py on the 2026-12-17 pattern, copied
       into research/2026-12-27-refresh/) after WBS 2; the cohort is the existing aa/cohort.json, never regenerated (aa/build_cohort.py:41-52
       refetches AA, 1.2b, O65), its sha256 checked against the 1.2b literal before the build; point the copied e4b/build_third_party.py constants (`COV_REL`, `COVERAGE`,
       `COHORT`, the `*_READ_AT` read instants; Dec-17 values at :35/:42) at them, and `BUG_COMMIT` (Dec-17 :36, `436b2f3…`; stamps
       `sourceCommit`/`sourceUrl`, :73-74/:95) at the full f74fd0b SHA; a test asserts the copied builder names no 2026-12-17 path, no
       2026-12-17 read instant and not the Dec-17 commit. The copied coverage/build_coverage.py reads the tbench scrape from
       tbench/tbench-scrape-2026-12-26.json (3-0), its `scrapedAt` assert reading `startswith("2026-12-26")`, and drops the
       `tbench-v40-scrape-2026-12-17.json` read (:500): this capture has no 4.0 file because the 4.0 URL serves the 4.1 board, which
       `versionsOffered` states; the tbench fields at :505-:519 (`updated`, `sourceUrl`, `basis`, `versionsOffered`,
       `rowChangesVsPayload`) are rewritten for this capture (2026-12-26, 63 rendered rows, the 4.0 URL serves 4.1). Source dates come from this capture, not the copied literals (e4b/build_third_party.py:217-249): each
       `sources[key].updated` and `updatedBasis` is set from the matching capture file (AI Coding Daily 2026-12-26 from aicd/capture.json
       `boardUpdated`; Argo 2026-12-22 from argo/rows.json, with its update instant 2026-12-22T12:02:23+00:00 and the new chunk name B622PqOf.js; VulcanBench 2026-12-15 with the archive worded as a dated
       past event, "was archived on 2026-12-05"; LiveBench release 20261106 with the 2026-12-26T23:21Z re-read, the copied edit clause either dropped
       or reduced to this capture's HTTP Last-Modified 2026-12-22T20:53:18Z (livebench/table-20261106.headers.txt) with the table byte-identical to
       the Dec-17 capture; no "edited in place" or "five models added" wording), and, per E376, the AI Coding Daily metric text says, in
       both branches, "the board's sixth project column ('Bug Fixing Test' at this capture, 'Bug Finding Test' on 2026-12-17) and the
       consistency penalty are excluded (O236)", keeping the O215 overlap reason only if 1.5 confirms project identity. Red first: a test asserts each built `sources[key].updated` equals its expected value derived from the
       capture file (AI Coding Daily: aicd/capture.json `boardUpdated` "December 26th, 2026" parsed to 2026-12-26; Argo: the date of
       argo/rows.json's update instant, 2026-12-22; VulcanBench: vulcan/capture.json `boardUpdated`, 2026-12-15; LiveBench: the release
       label 20261106 mapped to 2026-11-06), failing on the copied 2026-12-06 and 2026-12-14 literals, and that no `metric` or `updatedBasis`
       of those sources contains "as re-read 2026-12-17", "the Bug Finding column", "ClNXxhj3", "2026-12-06",
       "December 15th", "2026-12-16", "2026-12-14T19:58:23Z" or "five models". Literals in the copied coverage/build_coverage.py are changed only where
       published or asserted, plus its v5.1.1 field tables: `FRACTION_FIELDS` and `AA_LEAF_KEYS` read the new AA fields (no
       `frontierCode20`, `automationBenchPartialScore` or `critptAgenticHard`, :554-556), and `critpt` becomes `frontierPhysics` (AA
       field `frontierphysics`) in all three of `FRACTION_FIELDS`, `AA_LEAF_KEYS` (:556, which drives `missing` at :572 and so the
       search keys) and `TRACKS` (:577-581). The copied builder gains an AA-leaf search path (E282 precedent): for the five E370 stubs it writes one O38
       search per missing AA leaf in the board-leaf shape: sources naming the stub page and its re-read date, notes, and `openWeb` with
       queries for the AA-leaf label and every candidate resolved (`register` only for a publisher already in `sourceRegistry[leaf]`),
       since the stubs are frontier rows (build_scores.py:1181-1183, value_v3.py:4635) and `check_open_web` (value_v3.py:318-330) and
       apply_leaf_evidence.py:28-31 require the open-web step; the new path bypasses both the `LEAF_BOARD` lookup and the board-cell lookup
       (:582-583, :705-707; `by_key` holds only the six board builds, :594-595, so a `LEAF_BOARD` key would only move the `KeyError`
       to :707), and `BOARD_SOURCE`, `LEAF_LABEL`, `open_web_queries` and the `board_url` dict (:664, :679, :690-693, :721-726) have no
       AA-leaf key except `terminalBench` (:676, :680, :693, :726), so the path gives them AA-leaf keys or bypasses them, and may reuse
       the existing tbench entries (`FAMILY_DISPLAY` already covers the stubs' families, :681-682); red test first: an AA-leaf missing pair gets a search that passes
       apply_leaf_evidence.py's shape checks. Before the 7.2a rehearsal, a check asserts that every (id, missing leaf) pair of every incomplete configuration has a
       search dated within 7 days of the planned cutoff (check_leaf_searches, value_v3.py:306-319). Fresh Bug Hunt records' `note`
       (e4b/build_third_party.py:108-110) takes its read date from `bug["readAt"][:10]` and its commit from `BUG_COMMIT`, never the
       literal "2026-12-17" or "436b2f3"; a test asserts no fresh `models[].note` contains either and carried records keep their note.
       In the copied builder's `aicd_values` (coverage/build_coverage.py:329, called at :401), a blank sixth project column (4 of the 87
       rows at 2026-12-26, two of them the cohort ids `gpt-6.2-astra-high` and `gpt-6.2-astra-medium` on Codex CLI, whose five O236 columns
       sum to the total) gives `bug: None` in the diagnostics and keeps the 80-point leaf value; red test first: a blank-sixth-column row
       yields its 80-point value and a null diagnostic, and a blank in any of the five O236 columns still drops the leaf (O228).
   3b. create research/2026-12-26-bug-hunt-ranking/ (benchmark.json byte-identical to the pinned f74fd0b file, the `git ls-remote`
       output naming the commit, the read instant) before build_bug_hunt_board runs.
   3c. run valuerank.build_tb4 after WBS 2 (it reads data/aa_metrics.json and data/provider_claims.json) under `VALUERANK_NOW` pinned to the
       3-0 scrape's `scrapedAt`, literally 2026-12-26T23:20:35.777Z (it stamps `observedAt: iso_z()`, build_tb4.py:114), so the second run is byte-identical. The command, from the repository root,
       is literally `python3 -m valuerank.build_tb4 data/tb4-scrape.json data/tb4.json` (as package.json:14); run bare, :61/:122 would
       publish an absolute local `capturePath`. A test asserts `source.capturePath == "data/tb4-scrape.json"`.
   3d. Cognition FrontierCode 2.0 (the standing O153 gap-fill; Cognition is in `sourceRegistry.frontierCode`): always re-capture its 2.0
       `data.json` on the build_cognition.py pattern (research/2026-12-03-recapture/build_cognition.py, copied into
       research/2026-12-27-refresh/third-party/ like the other builders with `ROOT` recomputed for that depth as `parents[3]`, and pointed at
       the new files), never an O68 re-read (a re-read leaves `capturedOn` at 2026-12-03, and O59 is judged
       on `capturedOn` alone, value_v3.py:966-981; a fresh download whose hash matches the old one is still a genuine capture on its day):
       new dated artifact, full sha256, `lastModified` (the O60 `sourceUpdated`, value_v3.py:765) taken from the new fetch's
       response header and `artifact` pointed at the new file, a dated capture JSON holding a reviewed `cohortMapping` for the current
       cohort (`"exact"` or `"no row"` per configuration, the precedent tokens; exact matches only, never best-of across efforts, value_v3.py:2410), `leaf_evidence.cognitionCapture.capturedOn` = the real fetch day (clock read at value_v3.py:762-765
       and :4583), O60 clock checked; `v2_0Map` rebuilt from the new capture. 3d then writes five `leaf_evidence.supplements` entries, one
       per carried stub: `modelId` = the stub's configuration id, `leaf: frontierCode`, `value` = the score read from the `v2_0` board
       through `v2_0Map`, `benchmarkVersion: "FrontierCode 2.0"` and `metric` = the literal `"main new_score (percent; Cognition FrontierCode 2.0 board, exact model and effort)"`, matching
       `cognition_score` at value_v3.py:2415 (E237, :145-149; a test checks every entry carries exactly this string),
       `publisher: "Cognition (FrontierCode's author)"` (E239, value_v3.py:160-164), `sourceType: independent`, `unit: percent`, `url`,
       `artifact: "leafEvidence"` or omitted (value_v3.py:281 looks it up in `EVIDENCE_FILES`, never a path), default `locator`. Tests: each entry passes E237/E239; check_cognition_fills passes with the stubs present and
       stops the build when an entry is removed (red first); the cross-source diagnostic (:3329) keeps working. The Cognition clock joins
       the cutoff deadline: one more than 30 days before the cutoff stops the build. LiveBench stays on 20261106 (O211, E373; every category score identical to 2026-12-17), O67 weights from that release.
   3e. Price records and the E170 valuation gate (high), done before 7.2a: a dated prices/ capture for this release (archived provider
       pricing pages with SHA-256, review note, e4b pattern) and data/price_records.json top-level `observedAt` no more than 7 days before the
       cutoff (E216, value_v3.py:1160-1162; today's 2026-12-17T09:39Z would stop the build). Run `valuation_gate` (scoping at value_v3.py:1216)
       over all 36 current pages: today 16 return "valuation basis unverified" (the 3 known Fable 5.2 rows, all nine Claude 5.6 rows, GPT-6.3
       Astra high, xhigh, max and persistent). For each, register a banded record from an archived provider page (E366 pattern; reserve
       E377 only if one is registered) or record that the row stays unverified, as Fable 5.2 does; order: first save the intended per-row
       gate result after registration as a file plus a small check script under research/2026-12-27-refresh/prices/ that compares it with
       `valuation_gate` over the 36 pages; run it red on today's registry, register records until it is green, and rerun the same check for
       the acceptance line. Slip action: if `observedAt` is more than 7 days before the actual cutoff, take a fresh dated prices capture
       (archived pages with SHA-256, review note) and rerun the check.
   VulcanBench v4 stays the leaf (O230; a configuration with no v4 row is listed not ranked). O36/O38: a logged search for every configuration
   missing any leaf, within 7 days of the cutoff; E240 open-web discovery for listed frontier/near families, every candidate resolved.
4. **Plan checks (high)**, split. Real order: 4.0; the Claude 5.6 part of 4.1 and its Fable 5.2/Haiku 5.5 queries; 4.2 (dated on or before 2026-12-27, the Claude 5.6
   staged entry's `searchedOn`, or the Anthropic search re-run if it slips, check_freshness value_v3.py:843-848); the Kimi and OpenCode Go
   staged searches of 4.1; 4.3.
   4.0 Meta meter re-check for E372 (dated, archived source), before 4.1; a dated note only, it changes no route. (low)
   4.1 four-stage search (web, Claude Deep Research, Silver Bullet Deep Research, HyperResearch; O222), mandatory (O164): Claude Opus
       5.6 and Sonnet 5.6 × Pro / Max 5x / Max 20x, incl. a limit/price announcement check at the 5.6 launch and Pro availability, plus, in every stage, incremental queries for Claude Fable 5.2 and Claude Haiku 5.5 × Pro / Max 5x / Max 20x (their Claude-plan routes, last searched 2026-12-17, sit on plans the 2026-12-21 limit change covers; O167 owes a search for the provider, and narrowing it to the 5.6 models is not taken on our authority; the Haiku 5.5 queries are kept on purpose, not droppable, because its 15 Claude-plan routes are still published, recorded in the WBS 6 decision list), logged either by amending the Anthropic entry to name all four models with `searchedOn` the day the last query ran (on or after the 4.2 check) or as a separate staged Anthropic entry so dated with the Claude 5.6 entry's flags (`targetedCells: true`, no `freshnessCheck`, `providers: ["Anthropic"]`, `models` Claude Fable 5.2 and Claude Haiku 5.5, `plans` Claude Pro / Max 5x / Max 20x, the four O222 stages; the `searchCutoff` = D test covers it) (written by 4.3); any new
       report archived with SHA-256 (O165); each stage logged as an `evidencePolicy.searchLog` entry naming model, provider and plans,
       dated on or after O222; then E371 routes; the two E372 Ember high/xhigh assumption routes; one route-selection test per new
       configuration (9 Claude 5.6 rows, Ember high/xhigh), plus the E378 test that Muse Code Power (11.48 for max; E372 clones at 10.92 for high/xhigh) still wins for Ember max/high/xhigh with the Go routes as disclosed alternatives. Also, under E375, the owed staged searches for Kimi (all Kimi plans × Kimi
       K3.1 Pro, O84 split) and OpenCode Go (its plans × cohort models it serves; the archived API's `hy4-flash`, "Hy4.1 flash", released 2026-11-30 with prices identical to AA's Tencent Hy4 Flash of 2026-11-16, gets no route because the name and date indicate a different version, O8, recorded in the staged search; alternative: an E378-style route), each stage logged with `providers` "Kimi" /
       "OpenCode Go (O198)", dated on or after the 4.2 check. These and the extended Anthropic queries use real search tools (WebSearch, the built-in browser) and the headless `/hyperresearch` pipeline for stage 4 (O222); any limit that remains (unreachable site, missing tool) is logged in the entry's `unreachable` field and named in the decision list. (high, the long pole)
   4.2 dated O167 all-provider freshness check within 7 days of the cutoff; O130 SemiAnalysis figure-table re-read (latest read
   within 30 days); any limit, price, metering, credit or availability change found is entered as a typed plan-change record
   (O99/O105/O111) before the build, scoped by E375; Xiaomi and Z.AI retried through the built-in browser, any still unreached named
   in the check's notes with attempt instants; the check's `searchedOn` fixes the release's plan-evidence day (4.3); O224: no configuration published as missing a Plan row without its completed
   four-stage search. (medium)
   4.3 apply script research/2026-12-27-refresh/plan/apply_plan_registry.py on the 2026-12-17 e4c pattern (idempotent, second run a
       no-op): writes into data/plan_cost_routes.json the staged per-stage `evidencePolicy.searchLog` entries (the targeted Claude 5.6
       four-stage entry naming models, provider "Anthropic" and plans, with `targetedCells: true` and **no** `freshnessCheck` key, its
       string `changesFound` removed from plan/anthropic-56/search-log-entry.json before writing; the Kimi and OpenCode Go staged entries;
       and the all-provider freshness entry with `freshnessCheck: true`, `changesFound` as the E375 list of `{provider, type, date,
       record}` dicts, unstaged as on 2026-12-03 (`stages: []`: the check ran one search per provider, not the O222 stages, and a stage tuple would
       let it satisfy its own owed-search test and become the `three_stage` clock, value_v3.py:836/843-848)), the typed change records (exactly three Claude records, each `meterFamily: "Claude"`, `date: 2026-12-21` (the provider's date): (a) `limit`, `direction: benign` (holiday promotion), (b) `reset`, no direction (O156), (c) `availability`, flag only (O105), which is the Anthropic O105 record and is not added twice; directions are never copied from plan/anthropic-56/reports.json (`favourable (temporary)` fails check_directions), `validUntil` kept only as a note; only (a) and (b) go in `changesFound`, (c) in the check's notes; plus
       the Kimi and OpenCode Go limit records and the Google O105 record; every typed record is **appended to
       `evidencePolicy.reportEligibilityProfile.partitionSplits`** with its `basis` text (the only list the build reads, `profile_records`,
       value_v3.py:1140; e4c/apply_plan_registry.py:163/:326), never filed in `announcedChanges` instead; no existing `announcedChanges` item matches any new record
       (the items are two OpenAI shared-allowance items, the already-typed Anthropic credit expiry and the Google Argon/Carbon price rise),
       so none is edited), the E371/E372 routes, four `chatgpt-{plus,pro100,pro200,pro500}-gpt-6.3-astra-low-common-gpt-assumption`
       routes copying the sibling Astra effort routes field for field (same donor, `modelIds: ["gpt-6.3-astra-low"]`, `notes` rewritten to name `gpt-6.3-astra-low` as e4c
       rewrites notes, apply_plan_registry.py:359-381, `checkedOn` set to the day 4.3 is applied as e4c sets `CUTOFF` on clones (:371), `planLabel` unchanged since the siblings' label is effort-neutral; the newly entered
       Astra low row otherwise gets no Plan row, since report_covers matches assumption routes by exact id, plan_routes.py:585-590, and
       check_o222_unrouted skips it by prefix, value_v3.py:907; covering search: the 2026-12-17 four-stage entry for GPT-6.3 Astra ×
       the four ChatGPT plans, efforts sharing one search, O87), any price records, and the
       O130 SemiAnalysis `rereads` record `{readOn: 2026-12-26, result, file: archive/semianalysis-anthropic-subscriptions-offer-5x.html,
       sha256 (full, from plan/freshness/MANIFEST.tsv:18), fetchedAt 2026-12-26T23:45:56Z}` (e4c pattern), deduped on readOn+sha256, and
       every E375 write: the Argon and Kimi K3.1 Pro route updates, both typed OpenCode `limit` records (Argon, Kimi K3.1 Pro) in `changesFound`
       and `partitionSplits`, the DeepSeek 1017 superseded `notes` line, the re-capture of the 11 confirmed Go routes (Haiku 5.5 ×5, GPT-6 Luna ×5,
       MiMo-V2.6-Pro), and the O235 caution lines; and the three E378 Muse Go routes; and the E379 stamp, `admittedOn: "2026-12-03"` (O127; v3.7.0 admission, commit 1e2ad7f5) on each of the seven `independentReports` items of the three report-pair routes. Its red tests include every E375 and E378 test (limit equals
       the API value with the id map, Argon 1.5, Kimi 6.0, re-captured routes `fresh`, only Argon and Kimi flagged, E378 fields incl. `planPriceUsd`, `evidenceClass: provider_dollar_limit`, the Muse `openCodePrices` and no Kimi string in any field; the DeepSeek 1017 route publishes `expiry_status` "possibly-superseded"). Red first for E379: on today's registry, with the reporting window ending on the planned build day, `check_report_window` (plan_routes.py:326-331) raises E194 and `check_routes` (plan_admission.py:516-523) raises O81, run on the cells `plan_admission.evaluate` produces from the real data/plan_reports.json on the build day, the test asserting that this input has no passing cell for the three (plan, model) keys (else :525-527 applies instead); after the stamp both pass and the three multiples stay 11.72, 8.19 and 27.93.
       It also writes the Anthropic Fable 5.2/Haiku 5.5 staged entry (4.1) and tests that `cell_search_dates` for (Claude Fable 5.2 / Claude Haiku 5.5,
       Claude Pro / Max 5x / Max 20x) equals its `searchedOn`. It also adds the check_freshness list-of-dicts guard (`ValueError`) under its red test, validating `changesFound` only on `freshnessCheck` entries inside the existing
       loop (value_v3.py:841-842), with a test that the legacy string entries of 2026-11-26, 2026-12-02 and 2026-12-17 still pass. Dates: the plan-evidence day D is the all-provider freshness entry's `searchedOn`
       (fixed by 4.2, checked ≤7 days before the E374 cutoff day); `evidencePolicy.searchCutoff` and the registry `asOf` = D
       (value_v3.py:1118-1125); `evidencePolicy.reportingWindow.end` = the cutoff day and `.start` = end − 30 days (check_report_window,
       plan_routes.py:318-328); if the 7.2 build day differs from the end it wrote, 4.3 is re-run before the build (window end/start only), and release.py
       `DATE`/`SHORT_DATE` and the dated research README are re-set; a pre-build assertion checks `DATE` equals the build's UTC day.
       It also appends the E375 caution to the `notes` of exactly the E375 set of Wokey-derived routes (by its rule: the three O235 routes plus every route
       whose `donorRouteId` names one), with a test that the cautioned routes equal exactly that rule's set (53 on the 2026-12-27 registry plus the E371 routes created; no literal count is asserted)
       and include no SemiAnalysis-backed or `controlled_account_workload_projection` route. The three O235 routes stay in `routes` as donors
       after Opus 5.5 leaves the cohort mapping (O235 works mechanically; their `modelIds` are unchanged); a test asserts every `donorRouteId`
       in the registry resolves, after 4.3 is applied, within `{r.id for r in routes}` (excludedRoutes excluded, chains followed as the build does,
       value_v3.py:1107, plan_routes.py:170-179); 0 unknown donors on 2026-12-27, so the test runs green on today's registry first.
       Red tests first: `profile_records` returns every new typed record; `splitting()` includes the Kimi record, `applies()` is true for
       every distinct Kimi `plan` in data/plan_reports.json, and on "Kimi Allegro (legacy, CN)" the existing `kojimako-allegro-5h-1025` stays at partition 1 while a
       synthetic report on the same plan with `windowStart` 2026-12-27 gets partition 2 (O84); Astra low selects its common-GPT route on each of the four
       ChatGPT plans, and each low route's `notes` contains "gpt-6.3-astra-low" and names no other effort id, and its `checkedOn` is the apply day; with the 2026-12-21 records present, the SemiAnalysis routes' `changeDetectedOn`/`blockingChangeOn` stay 2026-09-28 and 2026-10-09 (Pro) or 2026-10-07 (Max 5x, Max 20x) (check_change_records takes the earliest applicable record, plan_admission.py:196-200), and the Wokey and assumption routes carry no flag (the DECISIONS-PENDING note to set 2026-12-21 on them is superseded); check_freshness passes; a 29- or 31-day window fails; an uncovered cell stops the build. (high)
5. **Neighbour watch (low)** — RemakeBench, Wokey weekly, BenchLM, Klu, SuperCLUE; when a change is found, update positioning copy,
   named neighbours and plan_allowance_measurements together; a new Wokey week that would change O235 figures is raised as a decision.
6. **Docs + decisions (medium)** — E367–E376, E378 and E379 (plus E377 only if 3e registers a banded record) in the ledger, emitter and policy sources and AGENTS.md (README/methodology/scores are
   generated in WBS 7); bump `METHODOLOGY_VERSION` (value_v3.py:50) to 3.12.0; data/previous_ranking_coverage.json → v3.13.0 (O166);
   changelog; research README; triage log; O209-style targeted review of the changed methodology text (Advisor lane, as at v3.13.0),
   findings fixed before 7.6; the AGENTS.md leaf sentences and the emitter's methodology text are high tier inside that review.
   6a Specification draft (high; A-loop round 5): the latest draft source governs the published methodology (emit_docs.py:1185;
       `latest_source`, draft_figures.py:641-645), and draft-r248.src.md still names CritPt v2 (40 problems, `critptAgenticHard`) as the
       scored leaf, AutomationBench at 657 tasks, Index v5, `automationBenchPartialScore` and `frontierCode20`. Write
       research/2026-10-19-methodology-codesign/draft-r249.src.md from r248 carrying E367–E370 and E379 into its body: FrontierPhysics
       (54 tasks, leaf key `frontierPhysics`, AA field `frontierphysics`) scored at CritPt v2's weight, CritPt raw and unscored,
       AutomationBench-AA v1.5 at 100 tasks read from `automationbenchPartialScore`, Index v5.1.1, `frontiercode20`, and the
       subset-pooling sentence at r248 line 95 (which hard-codes "the route's 27.93× against the cell's 26.85× over all 3 admitting
       reports, at O223" and says in the present tense that the cell pools all three readings) reworded so it stays true when the three
       stamped routes count under O127 with no passing cell (the 26.85× may stay only dated to O223, as history); r248 line 117 reworded
       for the withheld state (Frontier Leaders falls from 8 to about 5 ranked, below E41's floor, so attemptCheck.tau is None and labels
       are withheld under O187; follow r247's pattern, "cannot be computed", panel size as a placeholder, and no tau placeholder that can
       be None, since `fmt(None, ".2f")` raises FigureError, draft_figures.py:107-108); line 63 as the a14 anchor objects against the a15
       re-freeze, its literal `v3-2026-12-17-a14` (the max track's string, value_v3.py:1853 with `FILE_TRACK = "max"`) replaced by `{{max:anchorVersion}}` (already used on that line); line 162's capture sentence (the first under Intelligence Index v5.1.1) and its banded-row list rebuilt from the 3e
       result (Haiku 5.5 has left the cohort); every no-placeholder "today" clause in the body (a sentence under `draft_figures._SENTENCE` that contains "today", case-insensitive, and no `{{…}}`; the named lines below are a minimum and that rule governs; not only sentences beginning "Today") re-read against the WBS 3, 3d and 3e
       results already in the real tree, with line 34's three "today" parentheticals re-read (provider-claimed "today none: …", closed-source "today Artificial Analysis
       …" and gap-fill "fills none today: AA runs every cohort configuration it publishes", the last reworded, since 3d's Cognition supplements fill the five E370 stubs, or replaced by a placeholder), and lines 19, 23, 43,
       53, 55, 58, 59, 93, 98, 100, 108, 124, 133 and 137 re-read; the same re-read covers every undated present-state sentence that
       names a model or carries a count ("at this release", "now", "since O…", and present-tense statements of what the pages print);
       lines 43 (both sentences), 44 and 47 (Index reconciliation) rewritten from the 2026-12-26 pages (24 of 36 exact; 12 Claude pages,
       Opus 5.6 ×5, Sonnet 5.6 ×4, Fable 5.2 ×3, within O175's 1e-3 band), the sign claim dropped, the residual rows a placeholder or a
       list generated from `rows[].cost.indexReconciliation` where cheap, otherwise a dated sentence; line 55's whole sentence (one
       `_SENTENCE` unit holding both the OpenCode Go example and the "Claude Haiku 5.5's long-context tier" clause) has every
       departed-model mention removed, replaced by a placeholder or split out of that sentence (lint's today-branch,
       draft_figures.py:585-600, ignores dates, so dating a clause does not clear it); line 80's VulcanBench sentence and line 92's ("runs v4 only on request; the v5 board is draft
       data", in the O230 adoption bullet) reworded to dated facts (archived
       2026-12-05; at the 2026-12-26 capture the v4 page showed no archive notice; at the 2026-12-27 v5-status read the live v5 page
       answered 307 to the v4 board); 7.2a re-checks them against
       its scores; plus a revision-history line. Lint pre-check first: `draft_figures.lint(body, known_names(s), configuration_names(s), release_day(s))`
       on the body above `## Revision history`, where s is data/scores.json with `models` filtered to the aa/cohort.json ids, reports exactly 5 problems on r248 (lines 43, 44 and 55 once each,
       line 162 twice; verified in triage/t31.md) and none on r249. The pre-check is interim: it covers only cohort configurations
       already in the v3.13.0 scores (12 of the 41 cohort ids are new), and the 7.2a scratch `draft_figures check` under the rehearsal
       scores is the binding lint gate. Red test first: the body of the latest draft source, above its revision history, contains no "657", no "CritPt v2 40", no
       CritPt key as a scored leaf, and (case-sensitive) no `automationBenchPartialScore` and no `frontierCode20` (the new names are `automationbenchPartialScore` and `frontiercode20`),
       and each present-tense Index statement names Intelligence Index v5.1.1: the chart identity (r248:28), the basket definition (r248:42,
       "six SDLC evaluations of AA's Intelligence Index …") and the Terminal-Bench 4.1 leaf descriptor (r248:76); statements of when
       something started (r248:42 "successor of 4.0 in v5.0.2", r248:43 "from Index v5.0.2 AA's pages print") and the dated re-capture
       paragraphs (r248:65, :95) keep v5.0.x, so "Index v5" is not banned; the body also has no "a13 anchor objects against the a14", no
       "third under Intelligence Index v5.0.2", no `v3-2026-12-17-a14`, no "fills none today", no "labels are issued again", no "v5 board is draft data", no "runs v4 only on request" and no "v4 runs only on request"
       (literal strings, all present tense, banned outright in the body above `## Revision history`, so the test needs no date
       predicate; dated history is written in the past tense, e.g. "ran v4 only on request", "were issued again", which the literals
       do not match); it
       fails on r248 and passes on r249. Then `draft_figures render` and `check` produce draft-r249.md; r249 is the object of the O209-style review above, and the
       ledger heading names it ("v3.14.0, draft r249"). The O209 extract is regenerated as perplexity/changes-r249.md with
       perplexity/tools/changed_text.py and its review copy with perplexity/tools/review_copy.py (both under
       research/2026-10-19-methodology-codesign/); the O209 reviewer also reads the body's unchanged sentences in the 6a re-read set (no-placeholder "today" clauses and undated present-state sentences naming a model or carrying a count, enumerated by grepping the body for the cohort and departed model names and for "today", "now", "at this release" and "since O"). 7.2a is the render gate.
   6b O127 disclosure (medium): `report_cells_markdown` (emit_docs.py:1512-1522) gains one generated sentence beside the cell table
       naming the routes that keep counting after the 30-day window because their reports were admitted at an earlier release (O127),
       with their admission date. The routes are those the plan_admission.py:520 predicate skips (non-empty `independentReports`, every
       report carrying `admittedOn`), read from the routes document, with ids and dates from the registry (one date per route if they
       differ; 2026-12-03 for the three E379 routes), never a literal. Red test first: a registry fixture with a non-2026-12-03 stamp and
       no passing cell prints the sentence with that route id and date; a route with only some reports stamped is not named; a registry
       without stamped routes prints none.
   AGENTS.md:19 gains a dated factual clause, written in 7.2c from its re-read (forward reference; see 7.2c), O230 and the owner's planned move unchanged; quality.py:66 stays (historical).
   VulcanBench wording (A-loop round 7): emit_docs.py:1240 (methodology.md:128) reworded to dated facts (archived 2026-12-05; at
   the 2026-12-26 capture the v4 page showed no archive notice; at the 2026-12-27 v5-status read the live v5 page answered 307 to the
   v4 board), under the O209 review, and emit_docs.py:61 (methodology.md's leaf table, "archived board") reworded to "Frontier v4
   board, archived 2026-12-05; O230"; the emitter's red test bans the same literal strings ("v5 board is draft data", "runs v4 only on
   request", "v4 runs only on request") in the generated methodology.md; third-party/README.md:22 and :78 corrected the same way; new O38 search notes
   use the dated wording, and existing data/leaf_evidence.json notes stay as dated history. `VULCAN_LABEL` (quality.py:69) and the
   swe_tracks benchmark label stay (decision list: keep; reason: the label names the board version, which is unchanged; alternative:
   rename, touching about 110 tracked files, 86 of them site goldens). The AI Coding Daily exclusion is worded on 3a's branch-neutral
   pattern, under the O209 review: emit_docs.py:1240 (methodology.md:128, "its bug-finding column excluded because it overlaps Bug Hunt")
   and r248:28 and :79 (carried into r249 by 6a) say that the board's sixth project column ('Bug Finding Test' until the 2026-12-17
   capture, 'Bug Fixing Test' at 2026-12-26) and the consistency penalty are excluded (O236), keeping the overlap reason, as the
   owner's reason at O215, only if 1.5 confirms project identity; in the not-confirmed branch the emitter's red test and 6a's red test
   also ban the present-tense "excluded because it overlaps". The leaf label "AI Coding Daily (excl. bug finding)" (quality.py:101)
   stays (decision list: keep; reason: it names the excluded scope, not the column's title; alternative: rename, touching 27 tracked
   files, 17 of them under site/, plus README.md, scores.md, raw-data.md and methodology.md). Runbook §1: drop "do not record notes yet" and the hard-coded-legend sentence once 2.4 lands. One line in the ledger records the
   delegation basis (owner delegation 2026-12-26 under project instructions v9) for using the Ember, Opus and Fable rungs instead of
   AGENTS.md's GPT-6.1 Sol rule. Next-refresh list: record the end of Anthropic's holiday promotion (2027-01-03) as a typed record.
   Final report: write the decision list for the owner's return, each item with choice, reason and alternative. First: the ranked-coverage
   drop (forecast for the ValueRank ranking about 18-20 of 41 ranked against 29 of 38 in v3.13.0; Frontier Leaders about 5 of 41 against 8,
   below E41's floor, so its interval labels are withheld under O187 with no release hold, and AI Coding Daily about 10 against 14; figures come from 7.2a: 6 ranked rows leave the cohort, 5 carried stubs become listed rows
   under E370, all nine Claude 5.6 rows and GPT-6.3 Astra low have no VulcanBench v4 row), replaced by the 7.2a figures per ranking with
   the names of currently ranked rows that drop, and the 7.2c VulcanBench v5 readiness note, which states that the v4 page lost its archive notice between 2026-12-17 and 2026-12-26 (CSV byte-identical) so "v4 runs only on request" is now unconfirmed. Then PR #7: close as superseded by #18 (recommendation; coordinator relay). Then VulcanBench stays on v4
   (O230; no citable v5 board exists; alternative for the owner's return, no outreach in this release: ask VulcanBench for v4 runs of the 10
   missing configurations, the nine Claude 5.6 rows and GPT-6.3 Astra low, since AGENTS.md:19 says v4 runs only on request, now unconfirmed), `VULCAN_LABEL` kept (see above), E367, E373 (stating that Claude Opus 5.6, 87.36, and Sonnet 5.6, 82.78, exist only in LiveBench release
   20261216, so the Claude 5.6 rows need both the VulcanBench v5 move and a LiveBench release decision to rank wherever LiveBench is a
   leaf), E372 default, the Wokey caution (E375), the Kimi K3.1 Pro Go correction and the DeepSeek 1214 disposition (E375), E378, E379 (alternative: remove the three routes, since unstamped they stop the build; GPT-6.2 Sol and Astra fall back to their common-gpt-assumption routes and Gemini 4 Neon has no Plan row, ranked on the API basis, O224; removal would also likely leave Frontier Leaders with about 1 and AI Coding Daily with 0 measured Plan anchor references, so the O157 freeze would stop and need a further owner decision on those rankings' Plan anchors), the tbench.ai 4.1 scrape file rebuilt from the saved rendered rows in 3-0 (alternative: re-scrape, which moves the tbench capture off 2026-12-26), the Haiku 5.5 queries kept on purpose (its Claude-plan routes are published; O167), the v5 move having no target while the v5 page is withdrawn, the 2026-12-26/27 Anthropic search's degraded conditions (no WebSearch tool, Reddit and X unreachable, stage 4 run by hand rather than the headless `/hyperresearch` pipeline: a deviation from O222, outcome likely unchanged) and any limits logged by the later searches, E376 (the aicd sixth project column re-scored in 73 of 73 shared rows; it stays excluded with O236's 80 points unchanged; the owner question is whether a reworked sixth project stays excluded), and OpenCode Go hy4-flash (no route, a different version under O8; alternative: an E378-style route at its Go limit).
7. **Build + release (high)**, in runbook §2 order:
   7.1 add outgoing v3.13.0 ranks (`v3130`) to data/ranking_history_v1.5.json; bump release.py VERSION/DATE/SHORT_DATE, package.json,
       pyproject.toml;
   7.2 a15 refreeze-in-build (high): create research/2026-12-27-refresh/release/refreeze.py (calls `refreeze_then_build`, e4c pattern) and
       regen.sh (pinned regen, e4c pattern), because value_v3.build loads the frozen files on disk (value_v3.py:4699); refreeze.py runs
       once on the real clock (the only exceptions are the 7.2a rehearsal and the 7.2b recovery paths), and refuses to run if any on-disk frozen anchor file already carries `-a15` (`freeze()` stamps
       `a{ANCHOR_POLICY['version']}` at runtime, value_v3.py:1853, so the bump comes first); copy the three a14 files to research/2026-12-27-refresh/release/previous-anchors/;
       bump `ANCHOR_POLICY` to 15; one unpinned cutoff
       build that freezes each ranking before building tracks (stamps the cutoff);
       7.2a rehearsal first: the same refreeze.py with `--rehearsal`, pinned to the planned cutoff instant, in a scratch worktree built from a committed WBS 1–7.1 checkpoint on the task branch (into which the uncommitted `ANCHOR_POLICY` bump and
       the release/ files are then copied; a check confirms the scratch tree's diff against the real tree is only the discarded outputs) whose outputs are discarded, runs the full 7.2b sequence pinned to the planned cutoff: refreeze, the per-ranking dual run against a14,
       the bar bridge, `value_v3 scenarios` and a rebuild (the scenario `inputHash` covers the anchors, value_v3.py:4287, so the v3.13.0
       scenario files are stale after the freeze and hold the release, :4527-4534, :4711-4715, build_scores.py:1739), and only then reads
       `releaseHold.hold`, which must be false on all three rankings, with every gate cleared, before the real run. It records each
       ranking's main workload hash beside a14's and its measured Plan anchor reference count (O157, value_v3.py:1790-1794, :1837-1838)
       beside the lifecycle-flag count. E184 branch: if a ranking's main workload hash differs from a14's, `dual_run` cannot score it
       (value_v3.py:4498, :3134-3136, :1898-1900), so that ranking has no dual run; this is disclosed under E184 (2026-11-26 precedent,
       ledger.md:2955, :2983), r249:63 is amended through the 7.2a amend path, and the acceptance line covers only the rankings whose main
       workload is unchanged. The rehearsal is valid only for its pinned UTC day: report pairs
       cross the 30-day soft expiry (plan_routes.py:230) on their `partitionStage`, which follows the most advanced report (plan_routes.py:507, :711):
       after the E379 stamp, Google AI Pro Gemini 4 Neon is possibly-superseded from 2026-12-27 and ChatGPT Plus GPT-6.2 Sol and GPT-6.2 Astra
       from 2026-12-28, with no change from 12-28 to 01-02, so the rehearsal records the expected count of lifecycle-flagged Plan rows (value_v3.py:3203), the real run is compared with it,
       and if the real build day differs, 4.3's slip steps and the rehearsal are re-run. The rehearsal also records the passing report-cell
       count beside that flag count, and runs `draft_figures render` and `draft_figures check` in the scratch tree, so a draft problem
       shows before the stamp. It also re-checks r249's 6a re-read set (no-placeholder "today" clauses and undated present-state sentences naming a model or
       carrying a count) and the v3.14.0 changelog's Frontier Leaders
       sentence against its scores, recorded `labelGate` and ranked counts; if any is false, draft-r249.src.md or the changelog is amended
       in the real tree, changes-r249.md and its review copy are regenerated, the O209 reviewer re-reads the amended sentences, and
       `draft_figures render` and `check` re-run in the 7.2a scratch tree against the rehearsal's scores with the amended
       draft-r249.src.md (and changelog) copied in, all before 7.4. Its ranked count and `labelGate` per ranking and the names of
       currently ranked rows that drop replace the forecast in the decision list and go to the coordinator as information (no hold);
       7.2c VulcanBench v5 readiness note (medium; coordinator relay 2026-12-27T02:30Z): no citable v5 board exists
       (third-party/vulcan/v5-status/: leaderboard-v5.html answers 307 to the v4 board, the repository at HEAD 9dcdd8e6 has no v5 page or
       data, and the 2026-12-17 page was headed draft, "do not cite"; its data file was never captured), so the requested comparison cannot
       be computed. Write research/2026-12-27-refresh/release/vulcan-v4-v5-comparison.md in the real tree: the evidence above, the 7.2a
       ranked/listed figures, and the rows that would need a v5 row to rank (all nine Claude 5.6 rows, GPT-6.3 Astra low; rev 52: the full list is the 16 cohort configurations without a v4 row, in the note). If a citable v5
       board with data appears before 7.2a, archive it with SHA-256 and its updated date and record it in the note as input for a later
       release. On the rehearsal day, re-read leaderboard-v5.html (response headers) and the repository HEAD, hashed and saved under
       third-party/vulcan/v5-status/ with the fetch instant, and re-read the live v4 page (https://vulcanbench.com/leaderboard.html), the repo copy of leaderboard.html and
       assets/data/swe-v4-board.csv at the repository HEAD, each hashed with SHA-256, recording whether the archive notice is present
       (not an AA source, so the cutoff does not move); if that read differs from the 2026-12-26 facts, before 7.4: r249:80 and :92
       are amended through the 7.2a amend path as written; emit_docs.py:61 and :1240 are amended, the emitter red test re-run and the
       O209 reviewer re-reads the amended sentences; third-party/README.md:22 and :78 are amended and the change recorded in the note; the note, the AGENTS.md:19
       clause and the coordinator message are dated from that read; after the re-read, write the AGENTS.md:19 clause ("as of <re-read
       date> the v5 page redirects to v4; no v5 data", or what the re-read finds; O230 and the owner's planned move unchanged) before 7.4
       regenerates the docs and before 7.5; no what-if runs in this release (O230). A check asserts the real data/swe_tracks.json still names v4 after the rehearsals. v3.14.0 ships v4; the note informs a
       later release unless the owner answers before the real 7.2 run. It goes to the coordinator before merge (7.7), saying the
       comparison could not be computed and stating the v4 banner removal;
       7.2b recovery: a failure before the stamp, including a crash part-way through the freeze, restores the three a14 files from
       research/2026-12-27-refresh/release/previous-anchors/ and reruns unpinned (the (a15,a15,truncated) case, where every readable
       file is `-a15`, uses the release README's manual fallback); a failure
       after the stamp re-freezes in place pinned to the stamp, with a ledger entry (E366 precedent); the `-a15` guard admits exactly
       these two paths, each only by an explicit flag (`--recover-before-stamp`, `--recover-after-stamp <stamp>`), under red tests first:
       a plain rerun with an `-a15` file on disk is refused, each recovery flag is admitted in its own state, and either flag in the other
       state, or any other bypass, is refused; then, pinned to the stamp, the dual run per ranking
       against a14, the bar bridge, `value_v3 scenarios`, and a rebuild; then pin tests/conftest.py `pinned_clock` and every test literal
       asserting it, and the anchorVersion literals (e.g. tests/test_e4c_release.py:179);
   7.3 (merged into 7.2);
   7.4 export one `VALUERANK_NOW` read from data/ranking_summary.json `observedAt` and run, under it, `npm run reconcile:aa`
       (aa_reconciliation calls utcnow() at :153), `npm run build:publication`, `draft_figures render` and `draft_figures check`;
   7.5 final gate: full `npm run verify` in a Claude cloud session (Testing rule), then the §4 checks on Mac: `git status --short`,
       untracked site/ files, read the README table, `npm run preview` home + rankings, OG home + one model card;
   7.6 review ladder (6 Ember rungs, plain Pi, Triager per rung) until two clean rounds; one subagent-model-scores.csv row per completed
       rung, Triager run and rework run, after each assessment;
   7.7 PR (attribution lines), CI green, squash-merge (one publication commit), deploy; verify live; tag v3.14.0 + GitHub release.
   Rollback: revert the publication commit and push; if only the deploy job failed, re-run only that job.
   Non-release merges to main are held until 7.7 is live.
8. **Housekeeping (after live, low)** — PR #7 stays open for the owner (recommendation recorded in the WBS 6 decision list, no card); PR #41 assessment against v9.

## Acceptance criteria

- Every ranked row's leaves come from captures within the O59 window, match source values, and every board's clock passes O60.
- The 36 current AA pages reconcile to their published totals within 1e-3; carried pages are exempt and flagged.
- No value transferred across versions or efforts (negative tests for CritPt→FrontierPhysics and AutomationBench old→v1.5 pass).
- a15 frozen inside the cutoff build; a dual-run file for every ranking whose main workload is unchanged (an E184 no-dual-run ranking disclosed) and the bridge published; scenarios current (pinned to the stamp); search logs (O38, E240) and four-stage coverage (O164/O224) present and dated within 7 days.
- Full `npm run verify` passes; red observed first for each behaviour change.
- `releaseHold.hold` false on all three rankings with no gate state edited; `npm run reconcile:aa` exits 0; the O166 coverage-drop flag is disclosed.
- E170/E216: price_records.json `observedAt` within 7 days of the cutoff; the valuation gate result on all 36 pages equals the 3e expected list.
- Plan side: check_freshness passes; the O130 re-read is recorded; every E371/E372 route grades as assumption; the Argon route publishes 1.5 and the Kimi K3.1 Pro Go route 6.0, every Go limit equals the archived API value (the superseded DeepSeek 1017 route excepted, E375); the E378 routes exist or the alternative is recorded;
  every `donorRouteId` resolves; the lifecycle-flagged Plan row count equals the 7.2a expectation.
- The latest draft source is draft-r249.src.md, its body names FrontierPhysics as the leaf and Intelligence Index v5.1.1 in the chart identity, basket definition and Terminal-Bench leaf descriptor, with no superseded task count, CritPt leaf or old field name (`automationBenchPartialScore`, `frontierCode20`), 6a's red test and lint pre-check pass on r249 with all its bans (line 117 has no tau placeholder that can be None), changes-r249.md and its review copy exist and were O209-reviewed (with any 7.2a amendments re-read), `draft_figures check` passes, and the O127 sentence prints beside the report-cell table.
- The coverage forecast and the 7.2c VulcanBench v5 readiness note (dated from its rehearsal-day re-read) are in the decision list and were sent to the coordinator before merge.
- Released: v3.14.0 tag + GitHub release + live site showing v3.14.0.

## Risks

- New Claude 5.6 and GPT-6.3 Astra low rows have no VulcanBench v4 row (archived 2026-12-05; notice absent at the 2026-12-26 capture), so they **will** be listed not ranked (O38),
  with logged searches; the O166 coverage drop is flagged. Forecast (ValueRank ranking): about 18-20 of 41 ranked against 29 of 38 in v3.13.0 (6 ranked rows
  leave the cohort, 5 carried stubs become listed under E370), the most visible effect of this refresh; 7.2a gives the real figures and
  7.2c records that no citable v5 alternative exists.
- Frontier Leaders forecast about 5 of 41 (Claude Opus 5.5 leaves the cohort; GPT-6.2 Astra max and GPT-6.1 Sol max become E370
  stubs), below E41's eight-row floor: interval labels withheld under O187, no hold (v3.12.0 precedent, commit 844a7493); 7.2a confirms,
  records `labelGate` per ranking beside the ranked counts, and the v3.14.0 changelog says the labels are withheld again (O187), as
  changelog.py:45 did.
- AutomationBench v1.5 and FrontierPhysics move quality for every row; rank shifts disclosed in the changelog.
- Four-stage research is long; it runs in parallel with WBS 1–3 so the build stays inside the 2027-01-02 bound. A slip past 2027-01-04 also hard-expires the SemiAnalysis routes and their transfers (see Cutoff and anchors).
