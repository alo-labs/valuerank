## Coverage Matrix — query phrase → atomic item mapping

| Query phrase (verbatim) | Mapped atomic item(s) | Scope check | Gap? |
|---|---|---|---|
| "Claude Opus 5.5" | Entity Opus 5.5; sub-Q1 | Full | No |
| "Claude Fable 5.2" | Entity Fable 5.2; sub-Q2; half-week cap | Full | No |
| "Claude Haiku 5.5" | Entity Haiku 5.5; sub-Q3 | Full | No |
| "Claude Pro $20" | Entity Pro | Full | No |
| "Claude Max 5x $100 named Claude Max" | Entity Max 5x | Full — naming note kept | No |
| "Claude Max 20x $200 named Claude Ultra" | Entity Max 20x | Full — naming note kept | No |
| "Free, Team standard and premium seats, Enterprise" | sub-Q3 entities Free/Team/Enterprise | Full | No |
| "window 2026-11-17..2026-12-17" | time_periods + scope_conditions | Full | No |
| "second independent end-user observer ... concordant pair (1.20x)" | sub-Q4, sub-Q5 | Full | No |
| "Five-hour readings stay five-hour; weekly monthly x52/12" | scope_conditions | Full | No |
| "Provider marketing figures never count" | scope_conditions; Part A/B split | Full | No |
| "change ... since 2026-11-26 (O167)" | sub-Q6 | Full | No |
