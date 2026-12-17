# Executor brief: Claude plan allowances from Wokey (O235)

Role: Executor. Tier: high (interacting methodology invariants). Claude ladder high, first rung: Ember 1.1 Max (Pi --freehand).
Pin effort explicitly. Report the actual model/effort you ran on.

Objective: every Claude configuration's Plan-basis Value Multiple comes from Wokey's gateway medians, admitted by owner
decision O235, with the routes, labels, docs and site regenerated, and the branch pushed green-ready.

Repo: github.com/alo-labs/valuerank, branch `claude/project-thread-7ye6iy` (main d950250 + planning commit 935e2c2).
Work in a fresh clone, e.g. `git clone -b claude/project-thread-7ye6iy https://github.com/alo-labs/valuerank ~/projects/valuerank-o235`,
never in ~/projects/valuerank (its checkout must not be switched). Commits must be signed. Never force-push, never
`git add -A`, never bypass Silver Bullet hooks or gates or edit gate state. Mac testing is LIGHT ONLY: run only the focused
tests named below; the Orchestrator runs the full suite in the cloud and CI runs on GitHub.

Read first: PLAN.md and ADVISOR-1.md in this folder. Follow the Advisor's points 1-6; this brief records the Orchestrator's
decisions where they choose.

OWNER DECISION O235 (Shafqat, 2026-12-17 04:13 UTC, verbatim): "Yes pls and also update the Claude allowance as per Wokey
reports, which is now corroborated by our own analysis". Record it in AGENTS.md under "Subscription allowance value-multiple
evidence", after O234, saying: Wokey's 2026-12-14 gateway medians (Pro $205/wk n=49 week 12-07..14; Max $785/wk n=10 week
11-30..12-07; Ultra $1,974/wk n=25 week 12-07..14; monthly = weekly x 52/12) are admitted at the "reports" grade (like O234),
corroborated by the owner's own measurement (agents-env ea7f741: Ultra $1,630-1,860/wk adjusted, 6-17% below Wokey; Max
~$890/wk floor, 13% above); they are treated as Opus 5.5's figure on each plan (mixed-model, plan-level data, by owner
authorisation) and every other Claude model takes them as the O40/O217 labelled transfer; the SemiAnalysis Opus routes stay
recorded and are outranked through O78; the O218 Ultra report route is excluded (O86-discordant with the owner's reading);
evidence dated after the 2026-12-03 cutoff is admitted by this decision without moving the cutoff; Fable 5.1 moves to
Wokey too (owner card, 2026-12-17 05:15 UTC: "Move Fable 5.1 to Wokey too"); Pro rests on Wokey alone.

Figures (median priced; NO valueMultipleLower/Upper; middle half disclosed in report fields):
- Claude Pro ($20): weekly 205 (193-213) -> monthly 888.33 -> 44.4167x
- Claude Max 5x ($100): weekly 785 (741-826) -> 3401.67 -> 34.0167x
- Claude Max 20x ($200): weekly 1974 (1779-2098) -> 8554.00 -> 42.77x

Steps:
1. TDD first: write tests/test_o235_claude_wokey_routes.py per ADVISOR-1 point 5; run it and confirm it FAILS because the
   routes do not exist. Commit it.
2. Archive evidence (O165): under research/2026-12-17-claude-wokey-allowance/ save curl copies of
   https://wokey.ai/claude-max-limits and https://wokey.ai/claude-pro-vs-max with fetch instant, SHA-256 and the quoted
   spans (Ultra $1,974 ($1,779-$2,098), 25 accounts, 12/07-12/14; Max $785 ($741-$826), 10 accounts, 11/30-12/07; Pro $205
   ($193-$213), 49 accounts, 12/07-12/14; "Data updated 2026-12-14"), plus copies of the owner's two notes from
   ~/projects/agents-env (omni/research/2026-12-17-claude-plan-value.md, claude/research/2026-12-17-claude-allowance-measurement.md)
   and a README. If the live pages no longer show these figures, STOP and report.
3. Data per ADVISOR-1 point 2: three new routes (canonical plan keys), sourceEvidence "wokey-2026-12-14" entry, repoint the
   48 transfers (keep ids), leave the 9 O88 routes; FABLE 5.1 (owner chose 2026-12-17 05:15 UTC): move
   claude-max5x-fable51-semianalysis and claude-max20x-fable51-semianalysis to excludedRoutes (reason O235; they carry no
   blockingChangeOn, so O78 cannot outrank them) and add two O40-style transfer routes for model id claude-fable-5-1 on
   Claude Max 5x (34.0167x) and Claude Max 20x (42.77x) from the O235 donors, graded assumption, no Pro route (as before),
   noting Fable's own weekly sub-cap (owner reading: at least ~$560/wk on Ultra) as the caution; move O218 to excludedRoutes, measurement rows in
   plan_allowance_measurements.json, measurementCapacityStatus recorded, text updates (evidencePolicy.claudeApplication,
   positioning.py, templates/plans.html, methodology source text), the "(O234)" hard-codes read route["ownerDecision"], and
   an O235 post-cutoff flag in plan_cost.
4. Make the new test pass; update the pinned tests the Advisor lists; run only those focused tests on the Mac.
5. Version bump to v3.12.0 per docs/refresh-and-release.md section 2 (release.py, package.json, pyproject,
   ranking_history_v1.5.json gets the outgoing v3110 key); changelog entry for v3.12.0 naming O235.
6. Regenerate with the pinned clock: `VALUERANK_NOW=$(node -p "require('./data/ranking_summary.json').observedAt") npm run build:scores`
   then the same with `npm run build:publication`. Do NOT run the full suite or e2e on the Mac.
7. Commit in logical signed commits (tests; data+code; regenerated outputs) and push to origin claude/project-thread-7ye6iy.

Acceptance: new test failed first then passes; plans.json shows 44.42x/34.02x/42.77x on every Claude route (Fable 5.1 included)
and the O88 routes' superseded status; raw-data.md route table shows the O235 labels; rank moves roughly match ADVISOR-1
point 4 (report the actual ones); no gate state edited; branch pushed.

Work limit: 3 hours. Report: commits pushed, test output (fail then pass), actual rank moves per ranking, files changed,
anything you could not do, and the model/effort you actually ran on.
