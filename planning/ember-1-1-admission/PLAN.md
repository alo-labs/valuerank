# Plan: admit Muse Ember 1.1 into the ValueRank rankings (release v3.12.0)

Owner ask (Shafqat, 2026-12-17 04:13 UTC, "Yes pls" to "Start it in a new thread"): capture Muse Ember 1.1's
Artificial Analysis results and its other leaf results after the 2026-12-03 cutoff, list any benchmark that is
missing, and prepare a release that ranks it. Releases are pre-authorised (merge and publish once checks pass).

## Smallest user-visible result and how it is verified

v3.12.0 is live on https://valuerank.alolabs.dev with Muse Ember 1.1 in the cohort: every Ember 1.1 effort that AA
plots on or within 3 Index points of its rendered frontier is ranked in each ranking whose full leaf set it has, and
listed with its missing leaves (O36/O38) in each ranking it cannot be ranked in.

Verified by: `npm run reconcile:aa` exit 0; Ember 1.1 rows in data/scores.json and on /rankings/ (built-in browser);
green PR checks; green CI on the merged main revision; Pages deploy green; tag v3.12.0 and GitHub release both
published from the Mac; changelog entry for v3.12.0.

## Scoping facts (read 2026-12-17 ~04:20 UTC, built-in browser on the Mac)

- AA (Index v5.0.2): Muse Ember 1.1 (max), released 2026-12-08, Index 40.76, cost to run $73.72. Among AA's 30
  default-selected models it is on the Pareto line (K2 Horizon $0 -> Ember 1.1 $73.7 -> GPT-6.1 Terra (max) $972 ->
  GPT-6.2 Sol (max) -> GPT-6.2 Astra (max) -> GPT-6.3 Astra (max) $5,800, Index 64.03, released 2026-12-11 -> Fable 5.2).
  Only the max effort is in the default selection; the full catalog ("Select all") may plot more Ember 1.1 efforts.
- Consequence (O65, O68, AGENTS.md inclusion rules): reading AA after the cutoff moves the cutoff, so every AA
  source is re-captured, every board re-read, and every new frontier or near-frontier family is reconciled, not only
  Ember 1.1. Likely entrants besides Ember 1.1: GPT-6.3 Astra (frontier), DeepSeek V4.1 Flash 1214 (Index 40.64 at
  $623, within 3 points of Ember 1.1, so near-frontier). The full-catalog capture decides.
- VulcanBench Frontier v4 (archived) added Muse Ember 1.1 on request on 2026-12-15 (efforts Low, Med, High, XHigh,
  Max; board updated 2026-12-15, before the new cutoff's day, so O60 holds). This removes the blocker that keeps
  Muse Ember 1.0 unranked.
- Bug Hunt board (2026-12-14, commit 436b2f3) has all six Ember 1.1 efforts. The leaf file data/bug_hunt.json must be
  re-pinned at the new cutoff (data/bug_hunt_board.json is already on that commit).
- Plan route: O234 `muse-code-power-muse-ember-1-1-owner-reading` (10.92x lower bound) exists; four-stage Muse Code
  search ran 2026-12-12 (research/2026-12-12-muse-code-four-stage/, covers Ember 1.1), inside this calendar month (O164).
- Expected: Frontier Leaders needs LiveBench 2.0 Overall; AI Coding Daily needs AI Coding Daily + Argo-Bench. Ember
  1.1 is probably missing from those boards; then it is ranked in the ValueRank ranking only and listed elsewhere.

## Work breakdown (Executors on the Mac: Pi via pirun launchers, started from a Remote Control session)

Each Executor works in its own clone under /Users/shafqat/projects/valuerank-ember11-<lane>/repo on branch
`claude/project-thread-kdy18n` (lanes commit to separate paths; E4 owns every shared generated file).

- E1 AA capture (tier high; Claude high ladder rung 1: Ember 1.1 Max, Pi --freehand). Full-catalog chart capture
  (research/2026-12-03-recapture/capture_chart.mjs method: headless Chromium, Select all, every circle, the dotted
  path, every tooltip, footnotes verbatim); `python3 -m valuerank.frontier` against data/aa_mapping.json; new
  roster entries in data/aa_mapping.json for every frontier and near-frontier family/effort AA plots (O51); model
  pages for the whole new cohort (capture_pages.py pattern), Coding Agent Index and cost charts (capture:basket),
  notes recorded verbatim (O103) and classified in data/aa/aa_footnote_register.json (O100), new Coding Agent Index
  rows registered in data/aa/coding_agents_manifest.json (O64); reconciliation inventory. All AA captures within 7
  days of each other. Output: research/2026-12-17-ember-1-1-admission/aa/ plus the data/ files above.
- E2 third-party boards (tier medium; rung 1 Ember 1.1 Max). Re-read every board a ranking uses (O68): LiveBench
  2.0, tbench.ai Terminal-Bench 4.x (gap fill), Bug Hunt leaf pin at 436b2f3 or newer, VulcanBench v4 CSV +
  ls-remote, Argo-Bench, AI Coding Daily; each with read instant, source update date (O59/O60), and coverage for
  every new cohort configuration; O36/O38 exhaustive missing-leaf search log for each gap. Output:
  research/2026-12-17-ember-1-1-admission/third-party/. Runs in parallel with E1 (needs only the board, and
  cohort mapping is applied by E4).
- E3 plan freshness (tier medium; rung 1). All-provider freshness check within 7 days of the cutoff (O167); for
  each new cohort model confirm its route per the existing rules (O234 Ember 1.1; O45 lower-of route for a new GPT
  model; O40 Claude assumption routes; O224 no-route = no Plan row), and run a four-stage search only for a cell
  the rules require (O222/O224). SemiAnalysis re-read is recorded (O130, last read must be within 30 days). Output:
  research/2026-12-17-ember-1-1-admission/plan/.
- E4 integration and release prep (tier high; rung 1, after E1-E3 are reviewed). New ordinal decision for the
  release record (next O-number after any taken by the parallel Claude-allowance thread), bump to v3.12.0
  (release.py, package.json, pyproject.toml, ranking history v3110 key), anchors re-frozen with a dual run (O120
  pattern, research/2026-12-08-adopt-vulcan-argo/refreeze.py), regen.sh, methodology draft r248 + the O209-style
  review, tests/conftest.py pinned clock, AGENTS.md/methodology text, changelog. Light checks only on the Mac; the
  full Python/Node/e2e suites run on GitHub CI from the pushed branch (and, if needed before CI, in a Claude cloud
  session).

## Review and release (Orchestrator)

Every Executor result is checked against these criteria with real evidence (diffs, captures, command output). Failed
review -> new helper one rung up with the files and the prior report. Then: PR (ready, assigned to shafqatevo) ->
checks green -> squash merge -> main CI + Pages deploy green -> tag v3.12.0 and GitHub release from the Mac ->
live check in the built-in browser.

## Coordination

The Claude-allowance thread (branch claude/project-thread-7ye6iy) is moving every Anthropic route to Wokey's figures
under a new O-number and releases first. This branch merges main after that release lands, before E4 re-freezes.
