# E1 brief: Artificial Analysis re-capture and cohort (Executor; Claude ladder high, rung 1)

Objective: produce every AA input for the new release cutoff, as research files plus apply scripts, so E4 can apply
them. Read first: AGENTS.md ("Required model inclusion", the AA parts of "Value scoring"), docs/refresh-and-release.md
section 1, planning/ember-1-1-admission/PLAN.md, and the 2026-12-03 recapture (research/2026-12-03-recapture/:
build_cohort.py, build_inputs.py, capture_pages.py, build_agent_manifest.py, update_configuration_map.py, regen.sh).

Inputs: research/2026-12-17-ember-1-1-admission/aa/chart-capture.json and cost_charts_capture.json (taken minutes
earlier in the built-in browser; do not re-read the chart or the cost charts yourself).

Owned files: research/2026-12-17-ember-1-1-admission/aa/** only. Do not edit data/, valuerank/, tests/ or site/.

Steps (do them promptly, back to back; the model pages must match the chart's AA state: cost within 1%, Index within 0.5):
1. Frontier and near-frontier list from the chart capture: rendered frontier (the dotted path, never recomputed) and
   O51 near configurations (public rounded Index within 3 of the frontier's Index at their cost), every plotted
   effort its own row; O145 retention of rows that leave. Write cohort.json (2026-12-03 schema) and
   cohort-diff.md (entered, left, retained; with each row's Index, cost and tier). Expect Muse Ember 1.1 and
   GPT-6.3 Astra; check every Ember 1.1 effort AA plots. Roster ids for Ember 1.1 must be muse-ember-1-1 and
   muse-ember-1-1-<effort> (the O234 route binds model id muse-ember-1-1).
2. Model pages for every cohort configuration (capture_pages.py pattern, valuerank.capture_aa) -> aa-pages.json,
   with notes on each page recorded verbatim (O103).
3. Coding Agent Index (valuerank.capture_coding_agents, HTTPS) -> coding_agents_capture.json, with safety-refusal
   counts (O63) and notes (O103). List every new, relabelled or vanished row against data/aa/coding_agents_manifest.json
   and propose registrations (O64) in manifest-proposal.json.
4. Footnotes and notes: every chart footnote, cost-chart legend, page note and index note, each classified against
   data/aa/aa_footnote_register.json by exact text; new ones in footnote-proposal.json with a proposed class and reason
   (O100, O106, O108, O109).
5. Reconciliation inventory proposal (aa_reconciliation_inventory.json shape), aa_mapping proposal (new entries with
   displayName, urls, aaSlug, aaVariant, family), and an apply script apply_aa.py that writes the data/ files from these
   research files (E4 runs it; you may run it in a scratch copy to prove it works, then discard the scratch).
6. AA leaf values for each new configuration from its page (FrontierCode 2.0, Terminal-Bench 4.x, GDP.pdf,
   AutomationBench-AA, AA-Omniscience, HLE-Diamond, Terminal-Bench-Science, CritPt v2) and the cost basket
   components; list every missing value per configuration in missing-aa-leaves.md.
7. README.md in the folder: method, read instants (UTC), counts, checks, open questions.

Acceptance: chart circles all mapped to pages or explicitly unmapped with reason; every cohort configuration has a
page capture within 7 days of the chart and the basket; no unclassified footnote or note; manifest diff complete;
apply_aa.py runs cleanly in a scratch copy; light checks only (no full test suites on the Mac). Work limit: 3 hours.
Commit (signed, files by name) under the owned folder only; push to claude/project-thread-kdy18n after
`git pull --rebase`. Final message: a report with paths, counts, checks run (commands and results), and open issues.
