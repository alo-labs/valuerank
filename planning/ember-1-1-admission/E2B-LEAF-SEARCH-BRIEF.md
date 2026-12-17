# E2b brief: cohort coverage and missing-leaf searches (Executor; Claude ladder medium, rung 1)

Objective: for the new cohort (research/2026-12-17-ember-1-1-admission/aa/cohort.json from E1), map every
configuration to its rows on every board E2a captured, list every missing leaf per ranking, and log the O36/O38
exhaustive search for each gap, so the build's check_leaf_searches (valuerank/value_v3.py) passes at a cutoff on or
before 2026-12-22.

Read first: AGENTS.md "Value scoring" (leaves per ranking, O36/O38/O41, O54/O66 effort rules, E214, E364), PLAN.md
(incl. progress notes and the AI Coding Daily weights note), research/2026-12-03-recapture/third-party/
(build_coverage.py, coverage-2026-12-03.json, README.md), research/2026-12-03-recapture/aa-leaf-search.md and
add_aa_leaf_searches.py, data/leaf_evidence.json (supplements shape), valuerank/value_v3.py check_leaf_searches and
the I28 open-web step (lines ~300-340), and the E2a and E1 folders.

Owned files: research/2026-12-17-ember-1-1-admission/coverage/** only (apply script apply_leaf_evidence.py writes
data/leaf_evidence.json when E4 runs it). Do not edit data/, valuerank/, tests/, site/.

Steps:
1. coverage-2026-12-17.json (2026-12-03 shape): per cohort configuration and leaf, the matched board row (model,
   effort and version exact; nothing transferred across efforts or versions; harness rules as before), or missing.
   Use LiveBench release 20261106 (O211 pin; the in-place additions count, record that the release was edited in place
   on 2026-12-16). VulcanBench: headline over judged tasks (E364), flag n<23. AI Coding Daily: compute the leaf both
   ways (new board weights, 80 points scaled to 0-100; and the O228 90-point mix) and report both; E4 applies the
   owner's choice. tbench.ai: use the built-in-browser read in third-party/tbench/ when it lands.
2. For every incomplete configuration (old ones too), the O36/O38 search: the board itself, the model's own pages,
   and for frontier and near-frontier families the I28 open-web step (WebSearch, standard mode, queries recorded,
   every candidate resolved). Record each search in leaf-searches.json in data/leaf_evidence.json's supplements shape,
   dated 2026-12-17 or later.
3. ranking-membership.md: per ranking (ValueRank, Frontier Leaders, AI Coding Daily), which configurations have the
   full leaf set and which are listed with which leaves missing. State Muse Ember 1.1's result explicitly.
4. apply_leaf_evidence.py (idempotent) and README.md.

Acceptance: every cohort configuration x leaf cell resolved; every gap has a logged search meeting check_leaf_searches
and I28; apply script proven in a scratch copy and discarded. Light checks only. Work limit: 2.5 hours. Commit (signed,
files by name) under the owned folder; git pull --rebase; push to claude/project-thread-kdy18n. Final message: report
with paths, counts, Ember 1.1's membership per ranking, open issues.
