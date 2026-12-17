# Coverage Matrix — query phrase → atomic item mapping

| Query phrase (verbatim) | Mapped atomic item(s) | Scope check | Gap? |
|---|---|---|---|
| "OpenAI cohort (GPT-6 Luna, GPT-6.1 Terra, GPT-6.1 Sol, GPT-6.2 Sol, GPT-6.2 Astra, GPT-6.3 Astra)" | Entities: six models | OK — full scope, efforts pooled | No |
| "ChatGPT Plus, Pro 100, Pro 200 and Pro 500" | Entities: four plans | OK — all listed first-party plans | No |
| "report window 2026-11-17 to 2026-12-17 (cutoff 2026-12-17)" | time_periods: report-window; scope_conditions | OK — 30 days ending at cutoff (E213) | No |
| "(A) Every OpenAI limit, price, metering or model-availability change announced or in force since 2026-11-26" | Sub-Q1 + freshness time_period | OK — typed records with verbatim quotes | No |
| "(B) Every end-user report that ties a weekly or monthly meter to API-priced dollars or tokens for one named model on one named tier, with a stated window" | Sub-Q2..Sub-Q6 + eligibility scope condition | OK — five-hour readings excluded from conversion | No |
| "five-hour readings never convert" | scope_conditions (O80/O82) | OK — kept in 5h units | No |
| "(C) Whether GPT-6.3 Astra on ChatGPT Plus has a second window-stated weekly observer" | Sub-Q4 | OK — dedicated hunt | No |
