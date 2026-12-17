# Executor brief: Bug Hunt Plan / API cost toggle (ValueRank)

Role: Executor. Tier: high (interacting methodology invariants). Claude ladder high, first rung: Ember 1.1 Max (Pi --freehand).
Pin effort explicitly. Report the actual model/effort you ran on.

Objective: add a Plan / API toggle to the Bug Hunt chart and table on /rankings/bug-hunt/ and the home page Bug Hunt tab.
API mode = today's behaviour. Plan mode shows only rows whose model has an eligible plan route, x = board cost per run /
the model's selected Value Multiple (lower bound when recorded), with its own cost frontier.

Repo: github.com/alo-labs/valuerank, branch claude/bughunt-plan-cost-1797470664 (from main 2148052). Work in a fresh
worktree or clone, never in ~/projects/valuerank (its checkout must not be switched). Commits must be signed. Never
force-push, never `git add -A`, never bypass Silver Bullet hooks or gates or edit gate state.

Read first: PLAN.md and ADVISOR-1.md in this folder (design decisions are the Advisor's numbered points 1-10; follow them).
Owner decisions already made: "Any harness" (every row whose model has a route is priced, whatever harness).
OWNER DECISION O234 (Shafqat, 2026-12-17 01:47 UTC, verbatim): "Actually our measurement should be considered as good as 2 community
reports and it should be reflected everywhere as applies." So: the owner's own Ember 1.1 Muse Code Power reading counts as an
admitted concordant report pair (O74/O86 grade, same standing as two concordant end-user reports), NOT an owner assumption and
NOT diagnostic. Apply it everywhere it applies: a route in data/plan_cost_routes.json (id e.g.
`muse-code-power-muse-ember-1-1-owner-reading`, model id muse-ember-1-1, valueMultipleLower 10.92, valueMultiple 11.48, upper
12.05; monthly = weekly x 52/12), graded like an admitted report pair (follow how report-pair routes such as
`chatgpt-plus-gpt-6.2-sol-user-reports` are recorded), labelled "owner measurement counted as a concordant report pair (O234)";
Meta's tier ratios may scale it to the other Muse Code tiers under O232, each labelled scaled; it shows on the plans page,
raw-data.md route table, allowance evidence, and Bug Hunt Plan mode. Record O234 in AGENTS.md and the decision ledger, archive the
note under research/2026-12-17-muse-ember-1-1-plan-reading/. It moves no ValueRank ranking (Ember 1.1 is not in the cohort;
O233 for Ember 1.0 is unchanged). Keep it as its own commit(s) after the toggle work.

Owned files: valuerank/site/viewmodel.py (bug_hunt_view), a new shared release-context helper if needed, a committed Bug Hunt
name map (e.g. valuerank/bug_hunt_names.py or data/), valuerank/site/templates (bug hunt partials), site/assets/js/charts/bughunt.js
and the page boot JS, tests (Python, JS unit, e2e), and regenerated outputs (site/, data/, README.md, methodology.md, raw-data.md)
via `npm run build:docs`.

TDD: write the failing tests first (Advisor point 10), show them failing for the intended reason, then implement.
Acceptance criteria:
- Cohort configs on the board get exactly plans.json's candidate multiple and route (parity test passes).
- Non-cohort models with route records are priced; rows without a route are null and hidden in Plan mode.
- Chart: dotted light-gray point-to-point frontier, provider colours, no outlines, frontier dots larger; summary says
  "N of M rows have a plan route" and names the basis. Table cost column follows the basis.
- Home page: one basis toggle drives the Bug Hunt tab too (default Plan, as the site); /rankings/bug-hunt/ syncs basis to URL.
- Light test only on the Mac: the changed Python tests and JS unit tests, plus one e2e file. Full suites and coverage run on
  GitHub CI from the pushed branch (owner rule). Python coverage gate is 100%, JS 100% line/branch/function.
- Push to the branch; do not open or merge the PR (the Orchestrator does).
Work limit: 3 hours. Stop and report if blocked (what failed, what you tried).
Report: commits (sha + one line), tests added and their before/after output, anything left undone.

## Scope addition (owner, 2026-12-17 02:09 UTC, verbatim): "We need the Plan vs API switch in stand-alone benchmark pages, too."
The only stand-alone benchmark page today is /benchmarks/terminal-bench-4/ (site/data/benchmarks/terminal-bench-4.json, its
"Score against cost" chart and "Official leaderboard rows" table, 55 rows with costUsd). Give it the same Plan / API switch with
the same shared pricing helper you build for Bug Hunt (model first, then effort; favorable_selection; lower bound; Any harness;
rows without a route hidden in Plan mode; own Plan frontier; "N of M rows have a plan route"; same URL key and default as the
site). Build the helper once and use it for both pages; any future benchmark page should get the switch by using it.
Do this after the Bug Hunt toggle, before the O234 Ember route commit, as its own commit(s), with its own failing tests first.
