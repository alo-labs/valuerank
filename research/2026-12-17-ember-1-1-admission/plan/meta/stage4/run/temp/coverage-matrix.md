## Coverage Matrix — query phrase → atomic item mapping
| Query phrase (verbatim) | Mapped atomic item(s) | Scope check | Gap? |
|---|---|---|---|
| "Muse Ember 1.1 (and Muse Ember 1.0)" | Entities Ember 1.1 + Ember 1.0; Sub-Q1-3 | OK full scope | No |
| "each Muse Code subscription tier (Everyday $5, High $15, Power $50, Maximum $200)" | 4 plan entities; Sub-Q1-2 | OK all tiers+fees | No |
| "to 2026-12-17" | time_horizons; scope queued-after | OK | No |
| "SECOND independent end-user observer (not NavHur/slopsubs, not O234)" | Sub-Q4; observer entities | OK exclusions named | No |
| "weekly or five-hour gauge percentage moved by known tokens/list-cost" | required_fields per entity | OK both units kept separate | No |
| "Five-hour readings stay five-hour; weekly to monthly x52/12; concordant 1.20x" | scope_conditions; required_formats | OK | No |
