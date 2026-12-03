# Four-stage plan-allowance research, 2026-12-02 (owner decision O222)

The owner asked why GPT-6.2 Sol, GPT-6.2 Astra, Gemini 4 Neon and Gemini 4 Carbon sat on the API-cost fallback and directed that HyperResearch be added as a fourth stage of the plan-allowance research ladder and run here with the other three. This folder is that search, for the five cohort models with no plan route (Muse Ember too), on every plan that offers them. The shared brief is `brief.md`.

## Stages

| Stage | Method | Record |
|---|---|---|
| 1 | Plain web search (38 WebSearch queries, 24 exploratory and 59 API queries against Arctic Shift, Hacker News, GitHub, the OpenAI forum and LINUX DO); 144 archived files | `stage1/` |
| 2 | Claude's Deep Research (`anthropic-skills:deep-research`, loaded through the Skill tool, researcher loop followed by hand because the subagent had no Agent tool); Reddit (Arctic Shift, about 5,144 items), Hacker News, Bluesky, the Google and OpenAI forums, V2EX, X by id; 345 archived files | `stage2/` |
| 3 | Silver Bullet Deep Research (`silver-deep-research`, deep mode, from the Silver Bullet checkout in this environment; search-cli absent, so WebSearch/WebFetch/curl, recorded in `run_manifest.json`); 43 sources, 103 evidence quotes, 47 claims, every quote an exact substring of its archived copy; 86 archived files | `stage3/` |
| 4 | HyperResearch (`hyperresearch` 0.13.3 from PyPI, own virtualenv, vault outside the repository, `/hyperresearch` pipeline run headless through `claude -p` at the full tier, all 16 steps plus the cite check, 94.8 minutes, `run verify` passed); about 230 sources, 26 planned queries, the OpenAI community threads 1409401 and 1411466 read in full, the openai/codex and antigravity-cli GitHub issue searches, about 30 Google forum threads; 397 manifest rows (316 archived) | `stage4/` (`final_report.md`, `run/` with its archive and manifest, `notes/`, `run-verify.json`, `run-report.json`) |

Every stage archived the pages it relied on with SHA-256 manifests. Not reached by any stage: reddit.com directly (HTTP 403; the Arctic Shift mirror keeps posts as first captured, so later edits such as IndividualPlus2011's updated table are missing), GitHub issue pages (session policy), LINUX DO and Zhihu (Cloudflare; not automated), X search, YouTube.

## What stage 4 added

HyperResearch agreed with stages 1 to 3 on every cell: no cell has an in-window concordant weekly or monthly pair. It added readings the other stages had not found (haowang's pre-correction GPT-6.2 Sol five-hour windows on Plus, aungaung99's one-task Plus reading, ferghost1's Neon token ledger on Ultra 20x after the 2026-12-01 reset, Zydr114's Neon Ultra 5x session), excluded several near-misses for model mixing (GitHub openai/codex #64133, #65228; antigravity-cli #2086, #1665), and noted that Kevin13 and 12HCL wrote in the same forum thread, so their independence is weaker than two separate posts. It did not surface the SearchInformed or AI Coding Daily weekly figures, which stages 1 to 3 found. Its per-cell verdicts are in `stage4/final_report.md` section 5.

## Plan changes registered (up to the 2026-11-26 cutoff)

- **OpenAI, GPT-6.2 billing correction** (limit, adverse, scoped to the two models, E360): "you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on Sol" (Sottiaux, X, 2026-11-26T02:50Z; emails of 2026-11-24/25; "no rate-limit changes for GPT-6.1 Sol, GPT-6 Astra, or other models"). Registered from 2026-11-24 with factors 0.8 (Sol) and 1/1.4 (Astra). `add_change_records.py`.
- **Google AI Pro bucket merge, 2026-11-23** (limit, benign, no factor): Argon's bucket moved into the general Gemini bucket (Varun Mohan, X), the weekly pool read at $105 then $120 by two users.
- Logged as metering, not split (O99): Google's caching gains (2026-11-21, and 2026-11-25: "28% more tasks within quota ... increased Neon usage on the subscription by close to 75% through caching and harness improvements"); the Antigravity CLI custom-agent 4x quota charge (about 2026-11-26 to its revert on 2026-11-30; default-agent metering unchanged, per Kevin13's side-by-side test).
- After the cutoff (queued with the reports): Argon and Gemini 3.8 Flash removed from Antigravity and Carbon's API price raised to $4/$20 (2026-11-30 / 12-01); one user's reading of a smaller Ultra 20x weekly pool after the 2026-12-01 reset (one observer, unannounced; O79 keeps it out).

## Routes

- **GPT-6.2 Sol and Astra**: the fallback was an omission, not missing evidence. O45 gives every GPT model without its own SemiAnalysis figure the lower of the two figures per ChatGPT plan; the 36 routes (nine configurations, four plans) are written by `add_gpt62_o45_routes.py`. The correction above flags them and widens their cost hulls by its factors (O196).
- **Gemini 4 Neon, Gemini 4 Carbon, Muse Ember**: stay on the API-cost fallback. No Google cell has two concordant weekly or monthly reports measured inside the report window (2026-10-27 to 2026-11-26) and its current partition; five-hour figures never convert (O82); Muse Ember has no report of any kind.

## Reports queued for the next re-capture

The reports that would admit cells were measured after the 2026-11-26 cutoff, which the build's window test excludes (`plan_admission.exclusion`); moving the cutoff is a full re-capture under O65/O68. They are listed in `reports.json` with their archives; the one in-window reading (AI Coding Daily, Neon on Google AI Pro) is also in `data/plan_reports.json`, where its cell fails with one report:

| Cell (weekly) | Reports after the cutoff | Concordance (O86) |
|---|---|---|
| GPT-6.2 Sol x ChatGPT Plus | SearchInformed via FinalEditor5344, $53 (whiskers about $48-$60), Nov 26-27, Codex CLI medium; AI Coding Daily, $2.61 / $4.12 / $5.78 for 5% / 8% / 10% of the week, about 2026-11-27 ($47.5-$60.8 a week allowing whole-percent rounding) | passes on these two (about $54 a week, about 11.7x) |
| GPT-6.2 Astra x ChatGPT Plus | SearchInformed, $39 (whiskers about $35-$43), Nov 28-29; AI Coding Daily, $7.26 / $13.07 for 20% / 35% ($35.4-$37.9) | passes (about $38 a week, about 8.2x) |
| Gemini 4 Neon x Google AI Pro | Kevin13 (Google forum 205982, 206231), default agent, $0.562 for 0.469% of the week and $1.20 per 1% after the revert (about $120), 2026-11-27 to 11-30; AI Coding Daily, $11.68 / $19.10 / $33.03 for 8% / 16% / 21% (about 2026-11-26, in window: $115.8-$161.1) | would pass with Kevin13 once inside the window (about $129 a week, about 28x); paid student AI Pro for Kevin13 |

Also recorded, not admitting: IndividualPlus2011's five-hour readings ($9.75 on 11-24; $7.80 and Astra $5.80 on 11-26), daichiyukine's Astra five-hour windows ($5.55-$5.88, weekly extrapolated), Tenriffa's token log (three five-hour windows), 12HCL ($1.10 per 1% of the week, 11-23 to 11-25, spans the bucket merge), Zachattackrandom (Neon on Pro, window unstated), Huryn (Neon on Ultra 5x, 25.8x a month, one observer), ubelai (Carbon on Ultra 20x, one observer), lex_orandi_62 (Carbon on Ultra 20x after the price change, derived), and the aggregators (Wokey, AdamHoltererer).

Review addendum (2026-12-03, O223 confirmation review N2): 12HCL's single-day reading, "25 Nov: $18.39 of Neon used 16% of the weekly limit", is $18.39 / 0.16 = $114.94 a week. It was taken before the 1.5.17 custom-agent rate reached the observer, and is tabulated in `data/plan_reports.json` beside the 23-25 Nov aggregate. Kevin13's admitted $1.20 per 1% comes from a controlled A/B test: two fresh conversations with identical messages, with the meter read before and after each turn (forum 206231).
