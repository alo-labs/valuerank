## Coverage Matrix — query phrase → atomic item mapping
| Query phrase (verbatim) | Mapped atomic item(s) | Scope check | Gap? |
|---|---|---|---|
| "Google AI Pro ($19.99), Google AI Ultra 5x ($99.99) and Google AI Ultra 20x ($199.99)" | Plan entities Pro/5x/20x; Sub-Q1-3 | OK all three plans with fees | No |
| "Gemini 4 Neon and Gemini 4 Carbon in Antigravity and the Gemini app" | Model entities Neon+Carbon; Sub-Q1-2 | OK both models, both surfaces | No |
| "measurement windows 2026-11-17 to 2026-12-17" | time_horizons; report-window period | OK queued-after rule | No |
| "For each of the six cells (Neon/Carbon x Pro/Ultra 5x/Ultra 20x) give the number of independent eligible reports" | Sub-Q3; per-cell table | OK six cells | No |
| "meter units (five-hour, weekly, monthly kept distinct)" | required_fields per entity | OK O80/O82 + x52/12 | No |
| "mark mixed-model, tier/model-unstated, derived, aggregator and anomaly reports" | Sub-Q4 eligibility flags | OK all five flags | No |
| "every limit, price, metering or model-availability change since 2026-11-26" | Sub-Q5; freshness-window period | OK typed records | No |
| "2026-11-30 Argon/3.8 Flash removal, 2026-12-01 Carbon API price step to $4/$20, Carbon quota-weight change, December global resets" | time_periods 2026-12-01; Sub-Q5 | OK named events | No |
| "Provider marketing figures never count; only end-user measurements priced at API rates count" | scope_conditions | OK | No |
| "Say not found where nothing was found in reached venues, and list venues not reached" | Sub-Q3-4; coverage-gaps | OK | No |
