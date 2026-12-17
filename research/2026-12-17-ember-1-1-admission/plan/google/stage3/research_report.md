# Google first-party plan allowances for Gemini 4 Neon and Gemini 4 Carbon

## Report Metadata

| Field | Value |
|---|---|
| Question | End-user API-priced allowances of Gemini 4 Neon and Gemini 4 Carbon on Google AI Pro, Google AI Ultra 5x and Ultra 20x, measurement windows 2026-11-17 to 2026-12-17, and changes since 2026-11-26 [4] |
| Mode | Deep, started 2026-12-17 [4] |

## Executive Summary

| # | Statement |
|---|---|
| ES1 | Only Gemini 4 Neon on Google AI Pro has a concordant independent pair of end-user reports tied to API-priced meter fractions [4][6] |
| ES2 | Carbon on Pro has one December observer whose weekly figure is a stated ratio [4] |
| ES3 | Carbon on Ultra 20x has one November observer at the introductory list price [7] |
| ES4 | Neon on Ultra 5x has one November monthly observer [4] |
| ES5 | Aggregators corroborate the December Carbon halving but cannot admit a cell [7] |

## Introduction

| # | Statement |
|---|---|
| I1 | Paid Google AI Pro includes frontier Gemini models in a shared quota [1] |
| I2 | This report measures that quota at API list prices for Gemini 4 Neon and Gemini 4 Carbon on Google AI Pro, Google AI Ultra 5x and Google AI Ultra 20x [4] |

## Methodology

| # | Statement |
|---|---|
| M1 | Sources are provider documents, a tracker re-run, first-person measurements on the Google AI developer forum and in GitHub issue 2199, and an aggregator cross-check [4][6][7] |
| M2 | Five-hour figures stay in their own unit; weekly figures convert to monthly at 52/12 [4] |
| M3 | Aggregators never admit a cell [7] |

## Main Analysis

| # | Finding | Evidence |
|---|---|---|
| F1 | Paid Google AI Pro includes "Access to frontier Gemini models—including Gemini 4 Neon, Gemini 4 Carbon, and Gemini 4 Hydrogen—within your shared Gemini quota" | E1 [1] |
| F2 | On Google AI Pro, Gemini 4 Neon High measured "approximately $1.20 per weekly percentage point for Neon High versus $0.40 for Carbon Low" on 2026-12-03 | E3 [4] |
| F3 | The same 2026-12-03 test priced six Carbon Low turns at "$1.2540" of API cost | E4 [4] |
| F4 | Kevin13 measured that "my weekly limit is worth ~$120 of API usage (~$520/month)" on the default agent | E6 [6] |
| F5 | Wokey reports "AI Pro dropped from ≈ $80 to ≈ $40 a week ($20 → $10 per 5 hours)" for Carbon after 2026-12-01 | E7 [7] |
| F6 | Wokey reports "Neon and Hydrogen were unchanged (Pro ~$121/wk, Ultra ~$2,190/wk)" after 2026-12-01 | E8 [7] |
| F7 | On one Ultra 20x account the implied ratio was "Weekly Cap / 5-Hour Cap = 5% / 4% = 1.25x" on 2026-12-06 | E5 [5] |

## Synthesis

| # | Analysis (author) |
|---|---|
| SY1 | Neon on Google AI Pro is the only cell with a concordant independent pair (already admitted) [4][6] |
| SY2 | Carbon on Pro has one December observer (GH#2199) whose weekly figure is a stated per-point ratio; his 5-hour comparison is measured [4] |
| SY3 | Carbon on Ultra 20x rests on one November observer at the introductory price [7] |
| SY4 | Neon on Ultra 5x rests on Huryn's single November monthly reading [4] |
| SY5 | No aggregator (Wokey, or AI Coding Daily as tracker) can admit a cell by itself [3][7] |
| SY6 | Typed change proposals: Carbon API price step 2026-12-01 (price, modelIds gemini-4-carbon, unclear); Carbon quota-weight doubling same day (metering, modelIds gemini-4-carbon); Argon and 3.8 Flash removal 2026-11-30 (availability, non-cohort models); December global resets (reset) [2][4][5] |
| SY7 | Only E4 can register splitters; none is registered by this stage [4] |

## Limitations

| # | Limitation (author) |
|---|---|
| L1 | Search-cli unavailable (host fetch fallback) [4] |
| L2 | Reddit direct 403; Arctic Shift partial [4] |
| L3 | X search not attempted [4] |
| L4 | Wokey is an aggregator cross-check [7] |
| L5 | GH#2199 weekly Carbon figure is his stated ratio, not a quoted weekly meter fraction [4] |

## Counterevidence Register

| CE1 | A post-December single-model Carbon reading at its November dollar allowance would counter the cut finding; none was found in reached venues [4] |
| CE2 | A December Neon reading far from $1.20 per weekly point would counter the stability finding; none was found [4] |

## Claims-Evidence Table

| # | Statement |
|---|---|
| CE-T1 | Findings F1 to F7 in Main Analysis each repeat an archived span (E1 to E8 in evidence.jsonl) [4] |
| CE-T2 | Synthesis and Limitations are labelled author analysis [4] |

## Recommendations

Admit no new Google cell this release. Keep Neon on Google AI Pro admitted at about $120 a week. Register or decline the proposed December change records at integration.

## Bibliography

[1] Google Antigravity plans documentation. https://antigravity.google/docs/plans.md

[2] Gemini API pricing documentation. https://ai.google.dev/gemini-api/docs/pricing.md.txt

[3] AI Coding Daily subscription usage tracker. https://aicodingdaily.com/subscription-usage

[4] GitHub antigravity-cli issue 2199 (2026-12-03). https://github.com/google-antigravity/antigravity-cli/issues/2199

[5] GitHub antigravity-cli issue 2280 (2026-12-06). https://github.com/google-antigravity/antigravity-cli/issues/2280

[6] Google AI developer forum topic 205982 (Kevin13, 2026-11-27). https://discuss.ai.google.dev/t/205982

[7] Wokey Antigravity limits tracker (aggregator, December 2026). https://wokey.ai/antigravity-limits
