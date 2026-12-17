# E4c brief: plan gates, release record, re-freeze and the release build (Executor; Claude ladder high)

Objective: turn the branch into a releasable commit set: every build gate passes on the real clock, anchors are
re-frozen on the 38-row cohort with a dual run, the version is bumped, the documents and site are regenerated, the
owner decisions are recorded, and the methodology draft and changed-text extract are ready for the O209 review.

Preconditions (the Orchestrator starts you only when both hold): the five E3 lanes are merged into the branch with the
Mac session's WebSearch supplements, and the Claude-allowance release (branch claude/project-thread-7ye6iy) has merged
into main. First step: `git fetch origin main && git merge --no-edit origin/main`; resolve conflicts keeping both
threads' intent (their Anthropic routes and O-number stay as they merged; generated files are rebuilt below, so take
main's version of generated files and regenerate).

Read first: AGENTS.md (whole), docs/refresh-and-release.md (sections 2-5), PLAN.md (all notes), every lane README under
research/2026-12-17-ember-1-1-admission/ (aa, third-party, coverage, e4a, e4b, plan/*), the 2026-12-03 and
2026-12-08 release scripts (research/2026-12-03-recapture/{add_report_routes.py,add_cell_readings.py,refreeze.py,regen.sh},
research/2026-12-02-plan-allowances/add_search_log.py, research/2026-12-08-adopt-vulcan-argo/{refreeze.py,regen.sh}),
and the ledger's last entries (research/2026-10-19-methodology-codesign/ledger.md from "O230" on).

Owned files: everything on the branch except site/** by hand (generate it), other users' handoff files, and the lane
research folders (read only; write yours under research/2026-12-17-ember-1-1-admission/e4c/).

Work (scripts under e4c/, idempotent where the earlier releases' were; tests first for code behaviour):
1. Plan registry from E3: one December all-provider searchLog entry (four stages in order, providers Anthropic, OpenAI,
   Google, Meta, Tencent, every cohort model named, each stage's record and outcome from the lanes), the lanes'
   change records (typed, O99/O105/O111), admitted report pairs into data/plan_reports.json (O74/O86/O124/O165 rules),
   Tencent's seller in PLAN_SELLER/listedPlans only if a first-party plan exists, the 2026-12-12 Muse Code targeted
   search in searchLog, reportingWindow ending on the cutoff day (E213), searchCutoff/asOf (E218). Make O71, O81, O222,
   E213, E216, E218 pass; explain any O81 Claude Max 20x finding against what main now holds.
   Also: GPT-6.3 Astra (every effort incl. persistent) takes the O45 common-GPT routes on each ChatGPT plan (lower of the
   two SemiAnalysis figures, labelled user assumption naming its donor; pattern research/2026-12-02-plan-allowances/
   add_gpt62_o45_routes.py), flagged by OpenAI's 2026-12-11 GPT-6.3 Astra limit record from plan/openai/changes. Tencent
   gets its listed plans (International Token Plan Lite/Standard/Pro/Max; China plans only if the build lists non-USD
   plans elsewhere) and seller "Tencent". The SemiAnalysis 2026-12-14 X post on GPT-6.3 Astra (Pro 200, 52x) is not the
   selected article: it changes nothing (O40); record it as a watch item only. Meta's "video creation" page note is
   metering-only (PLAN.md note; record it as the next editorial E-number).
2. Release record: replace the "O2XX-AICD" token with the next free O-number (after any the allowance thread took) for
   the owner's 2026-12-17 05:15Z decision (AI Coding Daily follows the board's new weights, 80 points scaled to 0-100);
   amend AGENTS.md's O234 sentence that says the route moves no ranking because Ember 1.1 is not in the cohort (it now
   prices Muse Ember 1.1 (max)'s Plan rows); record the re-capture (cutoff, cohort 38, entered/left/retained, Ember 1.1
   ranked in ValueRank and Frontier Leaders, listed in AI Coding Daily; GPT-6.3 Astra and Tencent Hy4 Flash listed with
   their missing leaves), LiveBench kept on 20261106 with its in-place edit, VulcanBench n<23 flags, in AGENTS.md
   where rules changed and in the ledger.
3. Version: next minor after main's version (v3.12.0, or v3.13.0 if main took v3.12.0): release.py, package.json,
   pyproject.toml, data/ranking_history_v1.5.json (outgoing release's API ranks), changelog entry in
   valuerank/site/changelog.py naming Ember 1.1's admission and rank changes.
4. Real-clock build, once (it sets the cutoff, O65/E217): an e4c/refreeze.py modelled on 2026-12-08's, freezing every
   ranking's API and Plan anchors on the new cohort (new anchor version a14 or next), previous anchors kept in
   e4c/previous-anchors/, then the O12/O120 dual run for each ranking (python3 -m valuerank.value_v3 dual-run), then
   e4c/regen.sh pinned to the stamped instant (scores, scenarios, scores, reconciliation, docs, OG cards, draft
   figures render and check). Do not read AA or any board after this build; if you must, stop and report (the release
   would restart). Then tests/conftest.py's pinned_clock and every test literal that names the old instant, cohort
   counts or anchors.
5. E170 valuation-basis holds (12-13 rows per ranking in E4b's scratch run): find the cause and resolve it per E141/E170
   with the price records E4b reviewed; never by editing gate state.
6. Methodology draft r-next (after any r-number the allowance thread took): draft-rNNN.src.md and rendered .md with the
   revision-history line, plus a changed-text extract for the O209 targeted check (review copy as earlier releases).
7. Check O60/O69 at the stamped cutoff (no Bug Hunt row dated on the cutoff's day; every source updated before it).

Tests on the Mac: only touched modules (light). Then push; the Orchestrator runs the full suites in a cloud session and on
GitHub CI. Work limit: 4 hours. Commit (signed, by name) on claude/project-thread-kdy18n; git pull --rebase; push.
Final message: report with the stamped cutoff, anchor version, dual-run summary, rank tables per ranking (Ember 1.1's
rows), gate results, files changed, and anything left for the review.
