# E3 Google lane: four-stage plan search (2026-12-17)

Scope: Gemini 4 Neon and Gemini 4 Carbon (the cohort's Google models, efforts pooled per O87) on Google AI Pro,
Google AI Ultra 5x and Google AI Ultra 20x, in Antigravity and the Gemini app. Report window 2026-11-17 to 2026-12-17;
readings after 2026-12-17 are queued. Plan changes since 2026-11-26 are checked with the O167 freshness method.
Output: reports.json (candidate reports with archives and SHA-256), search-log-entry.json (one record per stage),
change-records.json (proposed typed records; nothing registered here), and the stage folders.

## Status

- Stage 1 (plain web search): **complete.** `stage1/`.
- Stage 2 (Claude's Deep Research method by hand): **complete.** `stage2/`.
- Stage 3 (Silver Bullet Deep Research, deep mode): **complete.** `stage3/`. Validation passes; evidence spans match.
- Stage 4 (HyperResearch): **complete.** 16-step pipeline run BY HAND (Meta/Tencent route; `claude -p` not used, browser-fetcher skipped); `run verify` PASSED and `run finish` done. 18 vault notes (12 kept + 6 gap-fill imports), 21 manifest rows. No new concordant pair; verdicts unchanged. See `stage4/README.md` and `stage4/final_report.md`.

The four-stage record is therefore complete for this lane. It is recorded as such in search-log-entry.json.

## Per-cell verdicts (O86 concordance; weekly unit unless noted; monthly = weekly x52/12)

Concordance: largest lower bound <= 1.20 x smallest upper bound; two non-provisional eligible reports with a meter
fraction, one model, a stated window, not an aggregator.

| Cell | Eligible reports in window (counted) | Verdict |
|---|---|---|
| Gemini 4 Neon x Google AI Pro | AI Coding Daily (2026-11-26, $115.8-161.1/wk), Kevin13 (2026-11-27 to 11-30, $119.8-120.0/wk), 12HCL (2026-11-25, $114.9/wk). Already admitted (route `google-ai-pro-gemini-4-neon-user-reports`). O86 check: max lower 119.83 <= 1.20 x min upper 137.93 -> concordant. | **PASS (already admitted; no change).** Kevin13 and 12HCL share one thread (weaker independence, noted in stage 4 of 2026-12-02). |
| Gemini 4 Neon x Google AI Ultra 5x | Huryn (2026-11-20, monthly ~$2,530-2,630; one observer). Pho3niX90 (#2280, 2026-12-13, weekly deltas; tier stated only as Ultra, so not counted to 5x). Zydr114 (2026-11-19, ~15% weekly for ~17.5M uncached input; cache anomaly, excluded). | **FAIL: 1 eligible report.** No second concordant reading. |
| Gemini 4 Neon x Google AI Ultra 20x | ferghost1 (posted 2026-12-01; weekly 4.37% = ~$306/wk at list, window from a simultaneous reset with no clock time; thread is a suspected weekly-sizing bug, ANOM, counted only if corroborated). Yuansamas3 (2026-12-11, 5h only, mixed phases). Pho3niX90 (2026-12-13, weekly deltas, tier not stated). | **FAIL: 0 counted** (1 report pending corroboration; 2 not countable: 5h unit only / tier unstated). |
| Gemini 4 Carbon x Google AI Pro | banmaczk (#2199, 2026-12-03): 5h measured (Carbon Low $1.2540 for 11.55-12.54 pts, ~$10-10.9 per 5h); weekly only a stated ratio (DER). Wokey aggregator: ~$40/wk after the 2026-12-01 change (cross-check only). | **FAIL: 1 observer on the 5h meter; weekly not measured.** |
| Gemini 4 Carbon x Google AI Ultra 5x | None in window. Yiji_Kong (2026-11-13, derived 5h, pre-window). | **FAIL: 0.** |
| Gemini 4 Carbon x Google AI Ultra 20x | ubelai (2026-11-11, pre-window, $2/$10 intro basis). qxjz12345 (#2622, 2026-12-16; self-described entitlement bug, derived API-equivalent). mkask-dev (#2086, mixed Carbon and Hydrogen). Yuansamas3 (#2280 2026-12-06, mixed). | **FAIL: 0 counted** (none is a clean single-model measured reading in window). |

Owner measurements (O234): searched the lane archives for an owner or Shafqat-account Google reading; none found (the text search over this folder matched only unrelated words). Muse Ember is not in this lane.

## Post-2026-11-26 plan changes (O167 freshness, proposed typed records in change-records.json)

- **2026-12-01 Carbon API list price $2/$10 -> $4/$20** (price, unclear; ai.google.dev pricing archived 2026-12-17).
- **2026-12-01 Carbon quota-weight doubling 1.5x -> 3x list** (metering, adverse, factor 0.5 as the aggregator states it).
  Source is Wokey (aggregator) and GitHub #2199 measurements; **not a Google announcement**. It is logged under O99/O101 and
  flagged for E4 review, not registered.
- **2026-12-01 reported global reset** (reset; reading spanning it carries the reset flag, O112). Time 06:19 UTC comes from
  the freshness README only.
- **2026-11-30 Argon and Gemini 3.8 Flash leave Antigravity** (availability; neither is a cohort model).
- No change to the Pro, Ultra 5x or Ultra 20x plan fees or stated quotas was announced by Google in the window; the
  changelog Nov 30 to Dec 15 has display and quota-indicator changes only (stage1/README.md Part A).

## Reconciliations and corrections made in the resumed run

- stage1/README.md: the GitHub #2199 author is banmaczk (the earlier text said "Sleepless-cloud", which the archive does not support).
- stage1/MANIFEST.tsv: four files fetched in the first run but not listed (#2199 raw issue and comments, #2280 and #2622
  comments) and the Huryn X copy are now listed. The Reddit 422 retries are listed with their status.
- stage2/MANIFEST.tsv: the Bluesky searchPosts JSON (11 posts) is now listed. Stage 2's README did not claim a Bluesky
  archive before; the notes say Bluesky returned "no qualifying reading".
- stage4/: MANIFEST added for the fetch-layer output.

## Limits

- Reddit (Arctic Shift) returned HTTP 422 timeouts for the Neon title and comment sweeps; no Neon Reddit reading is in this lane.
- X search login-walled; Bluesky searchPosts gave 11 posts, none with a meter reading.
- Google's own pages carry no quota-dollar figure, so every dollar in this lane is either a tracker, an observer's
  list-price arithmetic ([arith]) or a GitHub observer's stated number.
- HyperResearch completed by hand in the resumed run (no `claude -p`); Reddit/X gaps above still bound the second-observer absence. See stage4/README.md.
