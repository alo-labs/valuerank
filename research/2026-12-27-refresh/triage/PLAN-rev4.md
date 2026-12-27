# ValueRank v3.14.0 refresh plan (2026-12-27 AEDT; UTC day 2026-12-26), revision 4

Owner request (Shafqat, 2026-12-26 22:39Z): continue from the handoff and refresh all ValueRank benchmarks, autonomously.
Base: origin/main 88771952 (v3.13.0 data, methodology 3.11.0, anchors a14, cutoff 2026-12-17T08:32:22Z). Branch: claude/project-thread-tepg88.
Next ids: O237 onward (owner decisions only; none taken here), E367 onward (this plan uses E367–E374). Runbook: docs/refresh-and-release.md. New methodology version: 3.12.0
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
  re-captured. Any AA read after the stamp moves the cutoff, re-captures every AA source and re-freezes. The cutoff build runs unpinned;
  every rebuild after it (freeze reruns, scenarios, verify) pins `VALUERANK_NOW` to `ranking_summary.json` observedAt (the 2026-12-17
  regen.sh pattern).
- O59: every non-AA capture is at most 30 days before the cutoff (all are 2026-12-26).
- Anchors: freeze **a15** at the new cutoff (O65: AA re-captured after the 2026-12-17 cutoff; workload redefined by E367/E368; reference rows left or lost cost); unconditional. Mechanism (2026-12-17 precedent e4c/refreeze.py + regen.sh): copy the three a14 files
  (`v3_frozen.json`, `v3_frozen_common.json`, `v3_frozen_aicd.json`) to research/2026-12-27-refresh/previous-anchors/, bump
  `ANCHOR_POLICY` 14→15, freeze each ranking inside the cutoff build before tracks are built, then the O12/O120 dual run per ranking
  against a14, the old-to-new bar bridge, and `value_v3 scenarios` regenerated pinned to the stamp. Own high-tier task (WBS 7.2).

## Decisions (Orchestrator under the owner's 2026-12-26 delegation; editor ids, each marked "pending owner ratification")

| id | decision | why |
|---|---|---|
| E367 | FrontierPhysics succeeds CritPt v2 (hard) at its weight (3.33 in every ranking) under a **new leaf key `frontierPhysics`** read only from AA's `frontierphysics` field. No fallback to any CritPt field (`critptAgenticHard` stays in aa_metrics as raw, unscored, as O220 did for GDPval-AA). Basket residual: 54 tasks, Index weight 0.10. Partial-credit leaf (not in SOLVED_FRACTION_LEAVES); sampling n=54 labelled an approximation. A zero score (GPT-6 Luna low) counts. | O136 used a new key when the benchmark changed (`tbScience`); CritPt v2 is still on 34 pages, so a shared key risks a cross-benchmark read; FrontierPhysics covers all 36 current pages, keeping CritPt would unrank Ember high/xhigh (O36). Real fork: flagged for ratification; a CritPt-kept comparison is cheap with separate keys. |
| E368 | AutomationBench-AA v1.5 replaces v1.x: 100 tasks, score read only from `automationbenchPartialScore`; the old field never fills the leaf. Confirm on AA's evaluation page that the score (not only the cost) is over 100 tasks. Disclose: sampling SD about 2.6× wider (13⅓% of quality), continuing rows moved −0.104 to +0.099. | AA publishes only v1.5; O8; no transfer across versions |
| E369 | FrontierCode 2.0 field rename only: readers of `frontierCode20` take `frontiercode20` first, the old spelling as fallback (values identical, checked on every page). The bare `frontiercode` field (FrontierCode 1.x; on 9 pages, values differ from 2.0) is not read. Not applied to any other leaf. | old captures stay readable |
| E370 | GPT-6.2 Astra ×4 and GPT-6.1 Sol (stub pages, unplotted) retained once under O145 and listed with **all AA leaves and cost missing**: no 2026-12-17 value enters any score or indicative value (pages 9.7 days older than the chart, beyond the 7-day one-state rule). Removed from a15 anchor references (API and the `gpt-6.1-sol@chatgpt-pro-500` Plan reference); O38 searches logged. | O145, E282 precedent; one-state rule |
| E371 | Claude Opus 5.6 and Sonnet 5.6 Plan routes: after the mandatory four-stage search (O164/O222), any cell no admitted report covers takes the O235 Wokey medians as **separate labelled assumption routes** (not added to `claude-*-wokey-o235`, which is Opus 5.5 only and graded "reports"). Before that, check for a limit or price announcement at the 5.6 launch (O77/O83) and confirm Pro availability (O217 precedent). | O235, O40/O217 transfer; build stops on an uncovered cell |
| E372 | Muse Ember 1.1 high/xhigh take the O234 route by extending its model coverage (O87), with a per-plan O126 meter record. | O87, O126 |
| E373 | LiveBench stays on release 20261106 (O211), re-read in full for in-place edits (O68); 20261216 is not taken. Moving is an owner choice, asked on a non-blocking card. | O211 |
| E374 | Cutoff disclosure: the build:scores stamp, run between 2026-12-27 and 2027-01-02 UTC; AI Coding Daily (dated 2026-12-26) then passes O60; any AA read after the stamp moves the cutoff (O65). Basket admission and O17 subset scoring are the build's existing rules (O15/O57/O17 for admitted components only); the per-ranking admission result is published, no new rule. | runbook; O60; E217; O65 |

Owner-facing flags (in the final report, not holds): VulcanBench v4 is archived and has no Opus 5.6, Sonnet 5.6 or GPT-6.3 Astra low row,
so those frontier rows are listed not ranked (O38) and the O166 coverage-drop flag will fire; E367 and E373 are offered on cards.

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
| refresh:external | done as substitute | third-party/ captures (LiveBench, tbench 4.1) | capture-manifest.json |
| 7-day inventory gate | to do | aa_reconciliation_inventory.json dated 2026-12-26 | reconcile:aa |
| O64 manifest | to do | classify and register all 26 new row ids + 1 relabelled (closed world over 107 rows) | manifest diff |
| O100/O103 notes | to do | footnote register incl. page/CAI/cost-chart notes (Opus/Sonnet 5.6 refusal-fallback note) | register diff |
| hand-curated files | to do | aa_mapping, aa_reconciliation_inventory, bug_hunt, bug_hunt_board, provider_claims, plan_cost_routes, plan_allowance_measurements (if changed) | git diff |

## WBS (tier per item; tiers: low = local explicit edit, medium = connected/investigative, high = consequential or rule-heavy)

1. **Pipeline adaptation (high)** — TDD, red first, in valuerank/:
   1.1 basket.py: automationbench-aa 657→100; critpt-v2-hard 40 → frontierphysics 54 / 0.10 (new key); red = a 2026-12-27 page fixture fails
       reconciliation. (medium)
   1.2 Field readers, named by symbol (every reader of `frontierCode20` and `automationBenchPartialScore` in build_aa_metrics, value_v3,
       cost_diagnostics, quality, emit_docs, viewmodel; found by grep, not line number): FrontierCode 2.0 new-then-old (E369; bare
       `frontiercode` not read); AutomationBench new only, with a red test that an old-only page is missing. (high)
   1.2a AA version strings: every "Index v5.0"/"v5.0.2" label (build_aa_metrics benchmarkVersion, provider-claim exact-version gate and
       note; capture_aa.py; viewmodel `AA_SOURCE`) set to v5.1.1 consistently with test literals; the claim gate compares against v5.1.1
       (a claim citing v5.0 is no longer exact-version); aa_reconciliation inventory-vs-metrics version check passes. (medium)
   1.3 FrontierPhysics leaf under new key `frontierPhysics`, every surface (about 22 refs in 9 modules, 21 in 6 test files):
       build_aa_metrics (:38/:310; `critptAgenticHard` kept raw, unscored), value_v3 mapping and residual (:64/:79/:2164), basket
       (:37/:44), quality labels/source/weights, build_scores (:274/:1061), emit_docs, publication/viewmodel URLs (:99), cost_diagnostics
       (:36/:61/:72; not a solved-fraction leaf), SAMPLING_TASKS n=54 (approximation); red tests: CritPt-only page leaves the leaf
       missing; GPT-6 Luna low scores exactly 0. (high)
   1.4 Onboarding: Claude Opus 5.6 (5 efforts), Sonnet 5.6 (4), Muse Ember 1.1 high/xhigh, GPT-6.3 Astra low in aa_mapping, matchers,
       provider map, LiveBench/AI Coding Daily/Argo/Vulcan/tbench alias lists; one matching test per configuration. `persistent` already
       handled (E4a). Any bare-name effort assignment needs a research record and an id (O135/O66). (medium)
   1.5 AI Coding Daily column reorder (Laravel, React-TS, Python, Improve-Speed, Bug Fixing, Edge-case; "Bug Finding" renamed "Bug
       Fixing"): red parser test on the new layout; check O236's exclusion still names the right column. (medium)
   1.6 Development runs: targeted pytest on Mac (light). Final gate in WBS 7.
2. **AA inputs (high: carried pages are where cross-version contamination can occur)** —
   2.1 merge: each of the 5 `error` entries in aa-pages.json is replaced by an entry carrying only identity, a `carried: true` flag and
       `capture.observedAt` 2026-12-17 (document stamp stays new); no 2026-12-17 metric or cost value is copied (change build_inputs.py,
       which now copies whole Dec-17 `model` payloads); red test first: a carried id publishes no AA leaf, no cost and no indicative value
       (E370). build_inputs.py leaf readers and header date.
   2.2 verify_aa.py: Ember checks moved to high/xhigh, carried pages exempt from chart tolerance (reason stated), vanished manifest rows
   inspected rather than asserted zero; verify_aa.py reads its expected counts (new/relabelled/vanished rows, retained, circles) from manifest-proposal.json and
       chart-capture.json (108), not literals; apply_aa.py --dry-run then apply.
   2.3 O64 manifest: 26 new + 1 relabelled; footnote register (O100/O103).
   2.4 canonical cost-chart capture script records the legend and notes verbatim, with a test (runbook §1).

3. **Non-AA boards (high)** — one substep per hand-curated file, each naming builder/script, capture input, cohort-exact set and clock,
   recorded inside the file (runbook §1): `swe_tracks.json` (LiveBench/AICD/Vulcan/Argo leaf records; builder paths updated from
   Nov-26 to this capture), `source_rereads.json` (O68 re-read records), `leaf_evidence.json` (searches, supplements),
   `plan_reports.json`, `v3_configuration_map.json`, `price_records.json` (E170/E366 price recheck), `bug_hunt_scoreboard.json`;
   create the dated capture dir research/2026-12-26-bug-hunt-ranking/ the board test globs. Cognition: `cognition_frontiercode.json`
   ended as a fill under O136; keep the file as history and confirm its clock no longer gates the build, or remove the gate with a test.
   Per board record the pin/release used and its source clock (O60/O69); LiveBench stays on release 20261106 (O211,
   E373; re-read in full 2026-12-26T23:21Z: unchanged, every category score identical to 2026-12-17), O67 weights from that release; Bug Hunt: both data/bug_hunt.json (pinned to f74fd0b) and data/bug_hunt_board.json via
   build_bug_hunt_board; tbench 4.1 via build_tb4; VulcanBench v4 (archived; a configuration with no v4 row is listed not ranked); Argo;
   AI Coding Daily. O36/O38: a logged search for every configuration missing any leaf, within 7 days of the cutoff; E240 open-web
   discovery for listed frontier/near families, every candidate resolved.
4. **Plan checks (high)**, split:
   4.1 four-stage search (web, Claude Deep Research, Silver Bullet Deep Research, HyperResearch; O222), mandatory (O164): Claude Opus
       5.6 and Sonnet 5.6 × Pro / Max 5x / Max 20x, incl. a limit/price announcement check at the 5.6 launch and Pro availability; any new
       report archived with SHA-256 (O165); each stage logged as an `evidencePolicy.searchLog` entry naming model, provider and plans,
       dated on or after O222; then E371 routes; E372 Ember high/xhigh route + O126 meter record; one route-selection test per new
       configuration (9 Claude 5.6 rows, Ember high/xhigh). (high, the long pole)
   4.2 dated O167 all-provider freshness check within 7 days of the cutoff; O130 SemiAnalysis figure-table re-read (latest read
   within 30 days); any limit, price, metering, credit or availability change found is entered as a typed plan-change record
   (O99/O105/O111) before the build; O224: no configuration published as missing a Plan row without its completed four-stage search.
5. **Neighbour watch (low)** — RemakeBench, Wokey weekly, BenchLM, Klu, SuperCLUE; when a change is found, update positioning copy,
   named neighbours and plan_allowance_measurements together; a new Wokey week that would change O235 figures is raised as a decision.
6. **Docs + decisions (medium)** — E367–E374 in the ledger, emitter and policy sources and AGENTS.md (README/methodology/scores are
   generated in WBS 7); bump `METHODOLOGY_VERSION` (value_v3.py:50) to 3.12.0; data/previous_ranking_coverage.json → v3.13.0 (O166);
   changelog; research README; triage log; O209-style targeted review of the changed methodology text (Advisor lane, as at v3.13.0),
   findings fixed before 7.6.
7. **Build + release (high)**, in runbook §2 order:
   7.1 add outgoing v3.13.0 ranks (`v3130`) to data/ranking_history_v1.5.json; bump release.py VERSION/DATE/SHORT_DATE, package.json,
       pyproject.toml;
   7.2 a15 refreeze-in-build (high): copy the three a14 files to previous-anchors/; bump `ANCHOR_POLICY` to 15; one unpinned cutoff
       build that freezes each ranking before building tracks (stamps the cutoff); then, pinned to the stamp, the dual run per ranking
       against a14, the bar bridge, `value_v3 scenarios`, and a rebuild; then pin tests/conftest.py `pinned_clock` and every test literal
       asserting it;
   7.3 (merged into 7.2);
   7.4 `npm run reconcile:aa`, `npm run build:publication`;
   7.5 final gate: full `npm run verify` in a Claude cloud session (Testing rule), then the §4 checks on Mac: `git status --short`,
       untracked site/ files, read the README table, `npm run preview` home + rankings, OG home + one model card;
   7.6 review ladder (6 Ember rungs, plain Pi, Triager per rung) until two clean rounds; one subagent-model-scores.csv row per completed
       rung, Triager run and rework run, after each assessment;
   7.7 PR (attribution lines), CI green, squash-merge (one publication commit), deploy; verify live; tag v3.14.0 + GitHub release.
   Rollback: revert the publication commit and push; if only the deploy job failed, re-run only that job.
   Non-release merges to main are held until 7.7 is live.
8. **Housekeeping (after live, low)** — PR #7 decision card (close as superseded by #18), PR #41 assessment against v9.

## Acceptance criteria

- Every ranked row's leaves come from captures within the O59 window, match source values, and every board's clock passes O60.
- The 36 current AA pages reconcile to their published totals within 1e-3; carried pages are exempt and flagged.
- No value transferred across versions or efforts (negative tests for CritPt→FrontierPhysics and AutomationBench old→v1.5 pass).
- a15 frozen inside the cutoff build; three per-ranking dual-run files and the bridge published; scenarios current (pinned to the stamp); search logs (O38, E240) and four-stage coverage (O164/O224) present and dated within 7 days.
- Full `npm run verify` passes; red observed first for each behaviour change.
- Released: v3.14.0 tag + GitHub release + live site showing v3.14.0.

## Risks

- New Claude 5.6 and GPT-6.3 Astra low rows have no VulcanBench v4 row (board archived), so they **will** be listed not ranked (O38),
  with logged searches; the O166 coverage drop is flagged.
- AutomationBench v1.5 and FrontierPhysics move quality for every row; rank shifts disclosed in the changelog.
- Four-stage research is long; it runs in parallel with WBS 1–3 so the build stays inside the 2027-01-02 bound.
