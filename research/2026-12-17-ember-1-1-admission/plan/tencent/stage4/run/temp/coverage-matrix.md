## Coverage Matrix — query phrase → atomic item mapping

| Query phrase (verbatim) | Mapped atomic item(s) | Scope check | Gap? |
|---|---|---|---|
| "Answer independently, from live fetches archived byte-exact with SHA-256 manifests" | Wrapper rule; step 2 archive procedure | OK | No |
| "Part A: Tencent Cloud Token Plan Personal tiers (intl USD and China CNY)" | Entity: intl Lite/Standard/Pro/Max; Entity: China Hy tiers | OK — both regions separately | No |
| "prices, credits/month, models per tier" | Tier required_fields price/credits/models | OK | No |
| "credit deduction coefficients for Hy4 flash (list + all promotions with exact Beijing-time windows)" | Sub-Q2; Entity: promotions | OK — list + each promo window | No |
| "quota refresh/forfeit rules" | Sub-Q3 | OK | No |
| "every limit/price/metering/availability change since 2026-11-26 (typed, with verbatim quotes)" | Sub-Q4 + typed-change format | OK | No |
| "Flag any Hy4-flash-specific change vs other-model changes (e.g. DeepSeek discontinuations)" | Sub-Q4 scope condition | OK | No |
| "Part B: End-user reports dated 2026-11-17 to 2026-12-17 tying a Token Plan credit meter ... to tokens or API-priced dollars for Hy4 Flash alone on a named tier" | Sub-Q5; Entity: report corpus; eligibility scope condition | OK — full eligibility definition kept | No |
| "Sweep Reddit (Arctic Shift mirror), Hacker News, Bluesky, GitHub, V2EX, forums, blogs" | Sub-Q5 venues | OK — all named venues | No |
| "Provider coefficients are NOT measurements — never present them as eligible reports" | Scope condition | OK | No |
| "Per-cell verdicts for Hy4 Flash x Lite/Standard/Pro/Max (intl and China separately): N independent eligible reports; values or not found" | Sub-Q6; per-cell table format | OK — 8 cells | No |
| "Prior stages (1-3) found: intl tiers $7/$17/$51/$103 for 1000/2600/7900/15900 credits with Hy4 flash listed; list coefficients 10.938/43.906/0.469; promos Nov16-Dec3 50% and Dec4-16 reduced" | Sub-Q1/Sub-Q2 verification targets | OK — verify/refute, not assumed | No |
| "hunt for what they missed, especially China coefficients and any meter reports" | Sub-Q2 (China), Sub-Q5 | OK | No |
| "as of 2026-12-17" | time_horizons; time_periods | OK | No |
