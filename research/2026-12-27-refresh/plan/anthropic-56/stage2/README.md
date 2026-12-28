# Stage 2: Claude's Deep Research — Anthropic 5.6 (2026-12-27)

Method: `anthropic-skills:deep-research` researcher loop run by hand (no Agent tool in this session — recorded, as in the template's stage 2). Three lanes (official / social / code); archives in `archive/` with `MANIFEST.tsv` hashes. Queries in `queries.md`. Stage 1's Part A terms are taken as given; this stage hunts second observers and screens candidates against the Dec-21 offer terms.

Volume: HN 4 targeted queries (0 hits); Bluesky 4 queries (0 priced; 1 restatement); Arctic retries all failed (HTTP 500 / 301 loop); GitHub claude-code searches (203 / 7 / 18 totals) with 3 full issue bodies archived; 4 official pages archived (launch post, models-in-Claude-Code, limit-reset, Holiday 2026 promotion).

What stage 2 added over stage 1:
- **The dedicated promotion terms page** (support article 19096155, "Holiday 2026 usage promotion"): "From December 21, 2026 at 11am PT to January 3, 2027 at 4pm PT, your usage goes twice as far on Pro, Max, Ultra, Team and seat-based Enterprise plans… During the offer, what you use counts half as much toward your five-hour and weekly limits." Reset: "Plans that started before December 21 at 10am PT also get one limit reset to use" by "December 24 at 11:59pm PT". Excludes Free, usage-based Enterprise, HIPAA and government/education Enterprise. This primary page confirms stage 1's two typed records (temporary 2x limit; banked reset) and their exact boundaries.
- **Three GitHub meter-tied candidates, all ineligible for a 5.6 cell** (see table). The strongest (pruthvi-itribe #119769) is a genuine end-user measurement — dated transcript dollars at list prices against the weekly meter on Ultra — but it **mixes Opus 5.5/5.6, Fable 5.2 and Sonnet+Haiku**, and its Dec-21–22 span **uses the free reset** ("Limit reset used, Dec 22, about 16:30 → 0%"), so it is excluded under O112 for any cell and mixed-model (M) for every cell. It corroborates only that the 2x mechanics are observable (22% actual vs 14% predicted at half-count; reporter disputes full application).
- **#119994** (Adzvokatix): meter percentages only (weekly 99%/108% stale after Max→Ultra upgrade; "after I used my free holiday limit reset: 7%") — no dollars/tokens, model unstated. Not a report; corroborates reset use in-window.
- **#119229** (sangelji): priced transcript method ($330 on Dec 21 after reset; ~$3,547 at the Dec-17 90% meter) but the meter is reported broken (59-60% stuck), the 5.6 split is unstated (Fable 0%, one Sonnet cloud run), and the Dec-21 window is partly pre-11am PT. Not a usable 5.6 reading.
- Confirmed: **no second priced observer** for any 5.6 cell in reached venues; HN/Bluesky targeted hunts returned 0 hits; Reddit remains unreachable (Arctic Shift down).

## Candidates screened (stage 2)

| # | Observer (venue) | Plan / model | Span | Figures | Disposition |
|---|---|---|---|---|---|
| 1 | pruthvi-itribe (GitHub claude-code #119769) | Ultra / mixed (Opus 5.5+5.6, Fable 5.2, Sonnet+Haiku) | Dec 19–22, reset used Dec 22 | $1,710 pre-promo; $1,394 promo to ~100%; $680 → 22% post-reset | **Excluded**: mixed-model (M) + reset-spanning (O112). Corroboration only. |
| 2 | Adzvokatix (GitHub #119994) | Max→Ultra / unstated | Dec 19–22 | weekly % only (99/108/10/7/14) | Not a report (no dollars/tokens, M/T). |
| 3 | sangelji (GitHub #119229) | Ultra / unstated (Fable 0%) | Dec 14–21 | $330 Dec-21 partial day; ~$3,547 at Dec-17 90% | Not usable: broken meter, model split unstated, span crosses promo start. |

## Per-cell verdicts (stage 2, cumulative with stage 1)
All six 5.6 cells (Opus/Sonnet × Pro/Max 5x/Max 20x): **0 eligible reports**. The only priced meter-tied measurement in reached venues is mixed-model and reset-spanning. Free/Team/Enterprise rows: 0 priced reports (Enterprise remains usage-at-API-rates).

Outcome line: Stage 2 (Deep Research method) confirmed the holiday-offer terms from the primary promotion page, found no new limit/price change beyond stage 1's two records, and found no eligible 5.6 report — the one real measurement is mixed-model and O112-excluded. Ladder continues to stages 3–4 as briefed (all four stages run regardless).
