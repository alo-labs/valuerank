# Plan: Claude plan allowances from Wokey, corroborated by the owner's measurement (O235)

Status: draft for Advisor review, 2026-12-17 ~04:20 UTC. Branch `claude/project-thread-7ye6iy` (from main d950250).

## Owner ask (Shafqat, 2026-12-17 04:13 UTC, verbatim)

"Yes pls and also update the Claude allowance as per Wokey reports, which is now corroborated by our own analysis"
(the analysis: agents-env commit ea7f741, notes `omni/research/2026-12-17-claude-plan-value.md` and
`claude/research/2026-12-17-claude-allowance-measurement.md`, section "What still separates these figures from Wokey's").

Recorded as owner decision **O235** (next free number; the Ember refresh thread takes O236+).

## Smallest user-visible result

The Plans page, raw-data.md route table, model pages and the Plan ranking price every Claude configuration at Wokey's
measured weekly API value per plan, monthly = weekly x 52/12, labelled "Wokey gateway median (n accounts, data week),
corroborated by owner measurement (O234/O235)". Verify: plans.json shows the new multiples on every Claude route; the
live site's Plans page shows them after release; tests pin the figures.

## Figures (Wokey, page "Data updated 2026-12-14", https://wokey.ai/claude-max-limits and /claude-pro-vs-max)

| Plan (alias) | Fee | Weekly median (middle half) | n | Data week | Monthly (x52/12) | Multiple (middle half) |
|---|---:|---:|---:|---|---:|---:|
| Claude Pro | $20 | $205 ($193-213) | 49 | 2026-12-07..14 | $888.33 | 44.42x (41.82-46.15) |
| Claude Max (was Max 5x) | $100 | $785 ($741-826) | 10 | 2026-11-30..12-07 | $3,401.67 | 34.02x (32.11-35.79) |
| Claude Ultra (was Max 20x) | $200 | $1,974 ($1,779-2,098) | 25 | 2026-12-07..14 | $8,554.00 | 42.77x (38.55-45.46) |

Method (Wokey): limit changes on real subscription accounts behind its gateway vs traffic served; spans of >=10 points,
>=70% gateway coverage; median per account then across accounts; priced at official API rates incl. cache reads and
5m/1h writes, at one fixed traffic split (~92.8% cache reads, Claude Code traffic, week to 2026-11-02). Ultra model mix
Opus 5.5 50%, Fable 5.2 37%, other 13%. Mixed-model, plan level.

Owner corroboration (O234 grade, own accounts): Ultra (sourcevo) $1,630-1,860/wk after the two corrections (6-17% below
Wokey); Max (gmail) ~$890/wk floor, 13% above Wokey. O86 concordance holds on both plans (largest lower <= 1.20 x
smallest upper). Pro: no owner reading; Wokey only.

## Proposed change

1. New O235 routes, one per Claude plan, evidence class owner-admitted third-party gateway median (grade "reports",
   like O234), numerator = Wokey weekly median x 52/12, interval = Wokey middle half. Archive the two Wokey pages
   (SHA-256) and the owner notes under `research/2026-12-17-claude-wokey-allowance/` (O165 archive rule).
2. They replace, for every Claude model the Plan ranking prices (Opus 5.5 at every effort, Opus 5, Opus 4.8, Sonnet 5 /
   5.5, Haiku 5.5, Fable 5 / 5.2), the SemiAnalysis Opus 5.5 routes (O40), the O40/O217 common-assumption routes and
   the O218 Ultra user-report route. Superseded routes are kept in the record, demoted with a reason (O235), not deleted.
   Fable 5.2 keeps O217's terms (all-model figure applied as a labelled assumption; still excluded from Pro). Fable 5.1's
   own SemiAnalysis routes: untouched if no cohort row uses them (Advisor to confirm).
3. Record O235 in AGENTS.md, plan_allowance_measurements.json (Wokey + owner rows), raw-data.md (generated), methodology.md
   if it names SemiAnalysis as the Claude source.
4. TDD: a failing test first pinning each Claude configuration's selected Plan route and multiple to the O235 figures.
5. Regenerate every output (pinned clock), run the release gates; anchors/re-freeze if a Claude Plan cost moves past the
   frozen anchors (the multiples fall 25-42%, so Plan costs rise 1.3-1.7x).
6. PR, CI green, merge, CI green on main, tag + GitHub release + changelog, verify live.

## Open questions for the Advisor

- Exact mechanism to supersede SemiAnalysis (O73: controlled measurement keeps precedence) and the O218 pair without
  breaking the admission checks (plan_admission.check_routes, report table data/plan_reports.json, O81 "build refuses a
  report route no passing cell supports").
- Do the routes go through data/plan_reports.json cells (Wokey as a report + owner reading as a pair) or as an
  O234-style owner route?
- valueMultipleLower: Wokey's middle half would make Plan cost use 38.55x (Ultra) instead of the 42.77x median. Owner
  said "as per Wokey" -> use the median as the priced figure?
- Cutoff/evidence-date handling: evidence dated after the 2026-12-03 cutoff (O234 route "affects no ranking"); this one
  must move the Plan ranking. Does that need a cutoff move, source re-reads (O59/O68/O130) or an anchor re-freeze (O120)?
- O130: the SemiAnalysis re-read gate; still needed for Codex routes.
- Tests and generated files that will change.
