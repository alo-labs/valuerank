# E4b brief: apply the third-party captures, leaf evidence, AICD weights and price review (Executor; Claude ladder high)

Objective: bring every non-plan input of the build up to the 2026-12-17 captures so that, with VALUERANK_NOW pinned in a
scratch copy, build_scores fails only on plan-research gates (E3/E4c) and anchors (E4c). Test first for behaviour
changes. No release build, no version bump, no anchors, no AGENTS.md/methodology edits (the Claude-allowance thread is
editing AGENTS.md and the Anthropic routes; E4c writes the release text after it lands).

Read first: AGENTS.md "Value scoring", PLAN.md (all notes; owner decision on AI Coding Daily weights 2026-12-17 05:15Z),
research/2026-12-17-ember-1-1-admission/third-party/README.md and new-rows.md, coverage/ (README, coverage-2026-12-17.json,
ranking-membership.md, leaf-searches.json, apply_leaf_evidence.py), e4a/README.md and TDD-LOG.md, and how the 2026-12-03
release applied boards: research/2026-12-03-recapture/build_third_party.py, extend_livebench.py, update_swe_tracks.py,
research/2026-12-08-adopt-vulcan-argo/update_tracks.py.

Owned files: data/livebench.json, data/bug_hunt.json, data/tb4.json (and the tb4 scrape it is built from), data/vulcan*,
data/argo*, data/aicd* or wherever the repo keeps those leaves, data/leaf_evidence.json, data/coverage_matrix.json,
data/price_records.json, valuerank/** (not release.py), tests/** (not conftest's pinned clock),
research/2026-12-17-ember-1-1-admission/e4b/**. Not: data/plan_cost_routes.json, data/plan_allowance_measurements.json,
data/plan_reports.json reports, AGENTS.md, methodology.md, README.md, site/**, data/scores.json, anchors.

Work:
1. Third-party snapshots for the 38-row cohort from E2a's captures: LiveBench release 20261106 as re-read 2026-12-17
   (record the in-place edit of 2026-12-16; keep the O211 pin; fix fetch_livebench's stale 2026_06_25 pin reference only
   if the build reads it), Bug Hunt pinned at 436b2f3 (O163/O170 leaf: planted + unplanted, rescaled to the whole live
   board's maxima recomputed now), tbench.ai 4.1 from the built-in-browser read (tbench-scrape-2026-12-17.json),
   VulcanBench v4 (E364 headline, n<23 flagged), Argo-Bench v1.4.3, AI Coding Daily.
2. AI Coding Daily leaf (owner decision 2026-12-17 05:15Z, "Follow the board's new weights"): Laravel 10 + React-TS 10 +
   Python 20 + Edge 20 + Improve-Speed 20 = 80 points, scaled to 0-100; Bug Finding and the consistency penalty stay out;
   a row without Improve-Speed loses the leaf (as O228). Test first. Leave a placeholder O-number token "O2XX-AICD" in
   code comments; E4c replaces it.
3. Run coverage/apply_leaf_evidence.py and make check_leaf_searches pass for every incomplete configuration.
4. Price records (E141/E170, E216): review AA's displayed prices for every cohort model, in particular Muse Ember 1.1,
   GPT-6.3 Astra (all efforts and persistent) and Tencent Hy4 Flash, against each provider's list price page (plain HTTPS;
   archive with SHA-256 under e4b/); record the review with observedAt today. Add a record only for a superseded or
   promotional tariff in force.
5. Scratch proof: VALUERANK_NOW=2026-12-17T08:00:00Z in a scratch copy, python3 -m valuerank.build_scores; list every
   remaining failing gate and why. Expected left: O71/O81/O222/E218 plan gates, report window, anchors. Discard the scratch.

Tests: only the touched modules' tests on the Mac (light). Work limit: 3 hours. Commit (signed, by name) on
claude/project-thread-kdy18n; git pull --rebase; push. Final message: report with diff summary, TDD log, remaining gates.
