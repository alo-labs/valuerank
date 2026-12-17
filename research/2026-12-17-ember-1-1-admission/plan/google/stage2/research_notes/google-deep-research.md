# Stage 2 research note: Claude's Deep Research method (anthropic-skills:deep-research, researcher loop by hand)

Deviation recorded: no Agent/Skill tool is available in this Pi session, so — as in the 2026-12-02 Stage 2 —
the deep-research researcher loop was followed by hand in one process. Queries were decomposed by cell,
swept across HN (Algolia, 30 hits per query × 3), Bluesky (api.bsky.app searchPosts), the Wokey tracker,
AI Coding Daily, official docs/pricing/changelog, and (via Stage 1 archives) the Google AI forum and
GitHub antigravity-cli. Every claim below quotes its source; arithmetic is labelled [arith].

## Key new evidence (Stage 2)

1. **Wokey tracker re-measurement (aggregator — cross-check only, O-rules: never an admitting report).**
   Wokey measured gateway traffic Dec 1 13:30 UTC–Dec 5 across accounts and reports: "around 13:30 UTC on
   2026-12-01 ... Google doubled Carbon's Antigravity quota weight from 1.5x to 3x its list price —
   cutting Carbon's effective quota in half: AI Pro dropped from ≈ $80 to ≈ $40 a week ($20 → $10 per
   5 hours), and Ultra 5-hour Carbon dropped from ≈ $355 to ≈ $200"; "Neon and Hydrogen were unchanged
   (Pro ~$121/wk, Ultra ~$2,190/wk)"; "The $99.99 tier still has too few Gemini gateway accounts to publish."
   Cutover pinpoints: "Pure-Carbon AI Pro 5-hour stretches pinpoint the cutover: $19.6 at 12:56–13:11 UTC
   on Dec 1, $14.7 during 13:11–13:26 UTC, and $10.0 from 13:48 UTC onward." Archive: stage2/archive/wokey.html.
   As an aggregator of many accounts it is NOT countable under O11/O124 as an end-user report; it is the
   strongest corroboration that (a) Carbon's quota weight doubled on 2026-12-01 (a metering change that
   halves Carbon's dollar allowance at list prices) and (b) Neon was unchanged. It also explains GH#2199's
   Carbon $0.40/weekly-point exactly (3x weight × $4/$20 list), and GH#2280's "quality changed" reports
   (Carbon-heavy accounts halved; Neon-heavy accounts unchanged) without any announced limit change.

2. **HN:** no API-priced meter reading found in 90 comments swept. Closest: mil22 (2026-12-12) "Antigravity
   + Gemini 4 Neon Orchestrator is proving to be very powerful, and the quota goes a lot further than
   Fable 5.2" — no figures. nickthegreek (2026-12-06) Pro account "gone in a blink" — no figures.

3. **Bluesky:** api.bsky.app searchPosts returned data (not the 403 public AppView); no qualifying
   API-priced reading with a stated window was found in the returned posts (full JSON in stage archive).

4. **Official:** changelog Nov 30–Dec 15 has no limit/price/metering announcement; plans.md still states
   relative quotas only. The Dec 1 Carbon weight doubling is therefore a detected (user/tracker-measured)
   metering change, not a provider announcement: under O99/O101 it is logged as metering with modelIds
   [gemini-4-carbon] and proposed as a partition split ONLY if E4 registers it as a price-type record
   (the API list-price step $2/$10→$4/$20 on the same day is a price change for the model; the quota
   weight doubling is its mechanism). Recorder's proposal (for E4): two records — (i) type price,
   modelIds [gemini-4-carbon], date 2026-12-01, direction unclear (fee buys fewer Carbon tokens at list;
   the plan fee itself did not change); (ii) type metering, same scope/date, basis Wokey + GH#2199.
   If (i) is registered as a splitter, pre-Dec Carbon $ readings (ubelai Nov) fall out of the current
   partition and Carbon × Ultra 20x needs post-Dec reports — none exist single-model.

## Per-cell verdicts after Stage 2 (unchanged from Stage 1 except corroboration strength)
Neon × Pro: PASS already admitted; Dec corroboration concordant.
Neon × Ultra 5x: 1 (Huryn) FAIL. Neon × Ultra 20x: 0 single-model FAIL.
Carbon × Pro: GH#2199 single observer — weekly point ~$40 (observer-stated ratio) FAIL as a pair.
Carbon × Ultra 5x: 0 FAIL. Carbon × Ultra 20x: ubelai Nov single, pre-step basis FAIL.
Outcome: no new concordant pair. Stage 3 runs.
