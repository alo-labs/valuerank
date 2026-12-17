# E4a brief: apply the AA capture and prepare the code for the new cohort (Executor; Claude ladder high, rung 1)

Objective: make the repository accept the 2026-12-17 AA capture: apply E1's files to data/ and change valuerank/ so
the AA-side gates pass for the 38-row cohort, test first. No release build, no version bump, no anchors.

Read first: AGENTS.md, docs/testing.md, docs/development.md, PLAN.md (rev 2 and progress notes),
research/2026-12-17-ember-1-1-admission/aa/README.md (E1's open items), research/2026-12-03-recapture/ (how the
last cohort change was applied), valuerank/aa_reconciliation.py, valuerank/build_scores.py (frontier/roster checks and
the hard-coded developer/family maps), valuerank/exact_match.py, valuerank/value_v3.py (PLAN_SELLER, PLAN_PROVIDER,
cohort_providers), data/plan_reports.json listedPlans.

Owned files: data/aa/**, data/aa_mapping.json, data/aa_frontier_capture.json, data/aa_metrics.json,
data/aa_reconciliation_inventory.json (via research/2026-12-17-ember-1-1-admission/aa/apply_aa.py), valuerank/** (not
valuerank/release.py), tests/** (not tests/conftest.py's pinned clock), research/2026-12-17-ember-1-1-admission/e4a/**.
Do NOT edit data/plan_cost_routes.json, data/plan_allowance_measurements.json, AGENTS.md, methodology.md, README.md,
scores.md, raw-data.md, site/** or data/scores.json (another thread is editing the Anthropic routes; E4 does the rest).

Work, each behaviour change with a test that fails for the intended reason first (record red and green in the TDD log):
1. Run apply_aa.py; commit the data/aa* files it writes.
2. Effort grammar: accept AA's "persistent" reasoning mode as its own configuration (GPT-6.3 Astra (persistent),
   id gpt-6.3-astra-persistent), never mapped to another effort (no transfer across efforts), with the AA note
   "Persistent reasoning gives the model a deadline instead of an effort level..." registered in
   data/aa/aa_footnote_register.json as not a pricing omission (E1's proposal).
3. Tencent Hy4 Flash: the chart name has no effort and the page says effort "high"; record one explicit equivalence
   (chart label "Tencent Hy4 Flash" = page effort high) so build_scores' frontier check accepts it, and E214 still
   stops the build if AA ever plots it both ways.
4. Roster maps: developer/family entries for Muse Ember 1.1 (Meta, family "Muse Ember 1.1", ids muse-ember-1-1),
   GPT-6.3 Astra (OpenAI) and Tencent Hy4 Flash (Tencent) wherever build_scores.py, exact_match.py, build_tb4.py and
   fetch_livebench.py keep hard-coded tables.
5. Plan sellers: add Muse Code (Meta; tiers Everyday 5, High 15, Power 50, Maximum 200, the O234 route's plan name as
   data/plan_cost_routes.json spells it) to data/plan_reports.json listedPlans and "Muse Code" -> "Meta" to PLAN_SELLER,
   so Meta cells are counted (Advisor finding). Add Tencent only if Tencent sells a first-party plan (leave a TODO for E3
   otherwise). Show with a test that the O234 route prices a Muse Ember 1.1 (max) Plan row.
6. Coding Agent Index manifest: register the 13 new and 3 relabelled rows from E1's manifest-proposal.json and move
   reviewedOn.
7. Prove the AA gates in a scratch copy: VALUERANK_NOW pinned to 2026-12-17T06:00:00Z, run python3 -m
   valuerank.build_scores and python3 -m valuerank.aa_reconciliation; list every gate that still fails and why
   (expected: leaf searches, plan searches, third-party coverage, anchors; those are other lanes). Discard the scratch.
   Never run the real-clock build (it would set the release cutoff).

Tests: run only the tests you touch plus their modules on the Mac (light). The full suites run on GitHub CI later.
Work limit: 3 hours. Commit (signed, files by name) on claude/project-thread-kdy18n; git pull --rebase; push. Final
message: report with the diff summary, TDD log path, the remaining gate failures, and open questions.
