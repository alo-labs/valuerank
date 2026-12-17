# Scaffold plan-allowance-anthropic-9c48d3

## User Prompt (verbatim — gospel)
What measured usage allowance does Claude Opus 5.5, Claude Fable 5.2 and Claude Haiku 5.5 get on each Anthropic first-party plan (Claude Pro $20, Claude Max 5x $100 named Claude Max, Claude Max 20x $200 named Claude Ultra, plus Free, Team standard and premium seats, and Enterprise) in the window 2026-11-17..2026-12-17? Is there a second independent end-user observer reporting a weekly or monthly gauge move with known tokens/list-cost for any single named model on a single named plan that forms a concordant pair (largest lower <= 1.20 x smallest upper)? Five-hour readings stay five-hour and are never converted; weekly to monthly is x52/12. Provider marketing figures never count as measurements. Did Anthropic change any limit, price, metering or availability for these plans since 2026-11-26 (O167 freshness)?

## Run config
- vault_tag: plan-allowance-anthropic-9c48d3
- profile: full (run init in run 2; resumed by hand — no claude -p, no re-authentication)
- query_file_path: research/runs/plan-allowance-anthropic-9c48d3/query.md
- modality: collect (per-cell enumeration with named fields)
- wrapper requirements: none (no research/wrapper_contract.json); deliverables archived under repo stage4/ by orchestrator after finish
- Browser-fetcher role SKIPPED (no real browser), per orchestrator note; escalation queue 0.

## Tier rationale
Full tier: per-cell concordance verdicts over conflicting thin gray-literature evidence (Reddit fits, Bluesky exhaustion, X chart) plus a defended absence claim and an O167 freshness verdict — contested-evidence synthesis, not a bounded lookup. Structured format because the deliverable is a per-cell table survey.

## Modality rationale
collect: enumerative coverage of 13 named cells, each with the same fields (eligible reports, pair test, verdict).
