## Coverage Matrix — query phrase → atomic item mapping

| Query phrase (verbatim) | Mapped atomic item(s) | Scope check | Gap? |
|---|---|---|---|
| "as of 2026-12-02" | time_periods: as-of | OK | No |
| "first-party subscription plans" | scope_conditions[0] | OK | No |
| "five models that currently have **no plan route** in ValueRank" | entities: 5 models; ValueRank context | OK | No |
| "Use live web search and cite every claim with a URL and a date" | required_formats: URL+date citations; citation_style inline | OK | No |
| "Say "not found"" | required_formats | OK | No |
| "Do not estimate, extrapolate or convert" / "(separately, labelled) show any arithmetic" | required_formats; heading 6 Labelled Arithmetic | OK | No |
| "GPT-6.2 Sol" / "GPT-6.2 Astra" | entities | OK | No |
| "launched in Codex and ChatGPT Work 2026-11-17" | entities.launched; time_periods; surfaces Codex, ChatGPT Work | OK | No |
| "ChatGPT Plus ($20), ChatGPT Pro 100, Pro 200, Pro 500" | plan entities | OK — all four | No |
| "Gemini 4 Neon" (2026-11-18) | entity + time_period | OK | No |
| "Gemini 4 Carbon (Ultra since 2026-11-10, paid AI Pro in Antigravity since 2026-11-23)" | entity + two time_periods | OK | No |
| "Google AI Pro, Google AI Ultra 5x ($99.99), Google AI Ultra 20x ($199.99)" | plan entities | OK | No |
| "in Antigravity and the Gemini app" | surfaces; scope_conditions | OK — both surfaces | No |
| "Muse Ember (Meta, launched 2026-11-09)" | entity + time_period | OK | No |
| "Muse Code plans Everyday ($5), High ($15), Power ($50), Maximum ($200)" | plan entities | OK | No |
| "Allowances are effort-invariant" | scope_conditions | OK | No |
| "Part A ... changes since 2026-11-05" | sub_questions 1-6; heading 3 | OK | No |
| "usage limits, plan price, credits, metering rules (shared allowances, speed-mode multipliers, cache accounting) or which models the plan includes" | sub_questions 1-5 | OK — all five dimensions incl. three metering subtypes | No |
| "date, provider, plan(s), model(s), source URL, one-line verbatim quote, cuts/raises/unchanged/cannot be classified (stated factor)" | required_formats Part A table | OK | No |
| "provider-published numerators (dollar or credit quota, token allowance, message estimates per five hours)" | sub_question 6; required_formats | OK | No |
| "Part B ... dated 2026-10-02 to 2026-12-02" | sub_questions 7-9; time_periods; heading 4 | OK | No |
| "tie a plan's usage meter (five-hour, weekly or monthly percentage, or hitting the limit) to API-priced dollars or token counts" | sub_question 7; scope_conditions | OK | No |
| "one named model on one named plan tier" | scope_conditions eligibility | OK | No |
| Venue list (Reddit subs, HN, forums, X, Bluesky, GitHub, V2EX, LINUX DO, Zhihu, YouTube, blogs, trackers) | entity "Source venues to sweep" | OK — all enumerated | No |
| "observer handle, URL, plan tier, model, report date, measurement window ... start/end, quoted figures, effort or speed mode, entrypoint" | required_formats Part B table | OK | No |
| "List only reports you could open" | scope_conditions | OK | No |
| "Mark any report where tier/model not stated, several models mixed, derived from ratio or credit table, aggregator" | sub_question 9; required_formats flags | OK | No |
| "Evidence rules" (archive, MANIFEST.tsv, no credentials, no login/Cloudflare automation, write only in stage folder) | wrapper requirements in scaffold (not atomic research items) | OK — tracked in scaffold | No |
| "method and volume (queries, sources swept)" | sub_question 10; heading 1 | OK | No |
| "what was reached and not reached" | heading 2 | OK | No |
| "per-cell verdict line ("N independent eligible reports; values ...")" | sub_question 11; heading 5 | OK | No |
