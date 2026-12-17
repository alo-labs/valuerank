# Plan: admit Muse Ember 1.1 into the ValueRank rankings (release v3.12.0, or v3.13.0 if the Claude-allowance release takes v3.12.0)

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

## Revision 2 after Advisor review (Fable medium, 2026-12-17; folded by the Orchestrator)

Accepted and changed:
- Order: E1 (AA) is one back-to-back capture session (chart, then cohort, then model pages and basket), because the
  chart and pages must be one AA state (E322). E2 is split: E2a raw board captures now (no cohort needed), E2b
  coverage and O36/O38 searches after the E1 cohort. E3 starts after the E1 cohort.
- File ownership: E1, E2 and E3 write only under research/2026-12-17-ember-1-1-admission/<lane>/, each with an apply
  script (the 2026-12-03 build_cohort.py / build_inputs.py / build_third_party.py pattern). E4 alone runs the apply
  scripts and edits data/ and valuerank/ (including leaf_evidence.json, plan_cost_routes.json, aa_mapping.json and the
  hard-coded maps in build_scores.py, exact_match.py, build_tb4.py, fetch_livebench.py).
- Built-in browser rule: the AA chart and the two AA cost charts are read in the Claude app's built-in browser by the
  Remote Control session on the Mac, with the same logic and output schema as capture_chart.mjs and
  capture_cost_charts_all.js; Pi Executors do every other step (HTTPS page reads, apply scripts, searches).
- E3 must satisfy the build's plan gates (value_v3.py check_o71_search/check_o71_coverage): if a new provider
  enters (for example DeepSeek), a new all-provider four-stage search is logged; every new family with listed plans
  (for example GPT-6.3 Astra on ChatGPT plans) gets a staged search naming it; the 2026-12-12 Muse Code search goes
  into searchLog, and Muse Code goes into listedPlans and PLAN_SELLER so Meta cells are counted; price_records.json
  must be at most 7 days old (E218); searchCutoff/asOf rules (E213/E218) hold.
- O36/O38: every incomplete configuration, old ones too, needs a leaf search logged within 7 days of the cutoff,
  with the I28 open-web step for frontier families (E2b).
- O65/E217: the cutoff is the single real-clock build inside E4's refreeze; any AA read after it restarts the
  release; later rebuilds pin VALUERANK_NOW. Target: E4 build within 5 days of the E1 capture.
- O69: a Bug Hunt record dated on the cutoff's day stops the build; E2a pins the board commit and E4 checks it.
- O234 text: AGENTS.md says the route moves no ranking because Ember 1.1 is not in the cohort; the release record
  amends that sentence (admission makes it price the Ember 1.1 Plan rows). Roster ids are muse-ember-1-1[-effort].
- O64: register every Ember 1.1 (and other new) Coding Agent Index row and move reviewedOn.
- O209: the methodology draft r-next gets the targeted check on changed text only, with Claude reviewers (Fable
  medium, as r240 onward did), a confirmation round, and a clean build before merge.
- Versions/O-number/draft number are taken after the Claude-allowance release lands (it likely takes v3.12.0, the next
  O-number and r248).

Not adopted:
- AGENTS.md "Subagents" (GPT-6.1 Sol Medium) is superseded by the owner's current project instructions (Pi on the
  Mac on the Claude ladders, first rung Ember 1.1 Max). Each run is still logged in subagent-model-scores.csv.
- No owner question now: admitting every frontier/near entrant, applying O234 to the ranked Plan rows ("reflected
  everywhere as applies", O234) and listing (not ranking) any note-only LiveBench value are all set by existing rules.
  A deferral of any entrant would need a dated owner roster decision; none is planned.

## Progress notes

- 2026-12-17 04:30Z E2a done (commit e936d94; reviewed by the Orchestrator against the raw captures: Bug Hunt sha
  70f4edc0..., 254 runs, meta 2026-12-14; VulcanBench CSV rows 64/65/67/68/79 are Ember 1.1). Ember 1.1 rows: Bug Hunt
  six efforts; VulcanBench v4 five (max and medium judged on 22 of 23, E364 headline); LiveBench 20261106 (added in
  place) max 69.88; Argo low-xhigh; AI Coding Daily max only; tbench.ai xhigh (payload; rendered read pending in the
  built-in browser). Consequence: Ember 1.1 cannot be ranked in AI Coding Daily (max-only AICD vs no max on Argo).
- LiveBench: stay on release 20261106 (O211) for this release; the new 20261216 release (harder Coding, drops 17
  models) is a later owner choice, not taken here.
- AI Coding Daily re-ran on 2026-12-06 with new project maxima (Laravel 10, React-TS 10, Bug Finding 20, Python 20,
  Improve-Speed 20, Edge 20). Owner card posted (recommended: follow the board, leaf 80 points scaled to 0-100). E4
  proceeds on the recommendation and switches if the owner picks otherwise.
  OWNER DECIDED 2026-12-17 05:15Z: follow the board's new weights (80 points scaled to 0-100). E4 records it as
  the next O-number after the allowance thread's.
- 2026-12-17 05:15Z: Pi lanes have no web search tool (bash/curl only). E2b's I28 open-web queries are being re-run
  by the Mac Remote Control session with WebSearch. Each E3 lane's stage 1 (and the web-search part of stage 2) gets a
  WebSearch supplement from the Mac session after the lane ends, recorded in its stage folder. Stage 4 HyperResearch runs
  headless through claude -p, which has web search. Follow-up (logged, not in scope): give Pi Executors a web-search
  tool before the next plan search.
- E2b (commit d55aee6e) membership: Ember 1.1 (max) ranked in ValueRank and Frontier Leaders (LiveBench 20261106 max
  69.88), listed in AI Coding Daily (Argo has no max rung). Counts ranked/listed: ValueRank 29/9, Frontier Leaders 8/30,
  AI Coding Daily 14/24. The AICD weights choice does not change any ranked set.
- 2026-12-17 06:44Z: Claude-allowance release is v3.12.0 with O235, merge expected ~08:30Z (before 10:00Z). This
  release is therefore v3.13.0, next O-number O236 (AICD weights), draft r248. E4c brief ready
  (E4C-RELEASE-BUILD-BRIEF.md); starts after E3 lanes land and v3.12.0 is on main.
- 2026-12-17 07:30Z: E3 Tencent done (four stages; Tencent sells first-party plans: International Token Plan
  Lite/Standard/Pro/Max $7/$17/$51/$103 and China Hy/general plans; no admitted report, so Tencent Hy4 Flash has no
  Plan row under O224 with a completed four-stage search). E4c adds Tencent's listed plans and seller. E3 Meta stages
  1-3 done, no new pair (Ember 1.1 Power stays on O234); stage 4 being finished on rung 1. `claude -p` sign-in on the Mac
  has expired, so HyperResearch's agent steps run through a nested Pi run on omniroute/ember-1.1-free (as Tencent did);
  E4c records that as the stage-4 runner in the searchLog entry.
- Editorial classification for E4c (Orchestrator, to be recorded as an E-number): Meta's Muse Code page now lists video
  creation among the uses that share the plan allowance (new since 2026-12-12, undated). It changes what draws on the
  meter, not the allowance's size and not a credit grant, so it is logged as metering-only (O83/O99): no partition
  split, no flag. Disclosed beside the O234 route.
