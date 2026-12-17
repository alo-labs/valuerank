# Stage 1: plain web search (2026-12-17)

Method and volume: official docs/pricing/changelog fetched raw; AI Coding Daily re-read in full; 19 Google AI
forum topics read as Discourse JSON; GitHub antigravity-cli issue searches for quota/Neon/Carbon since
2026-11-26 (issues 2199, 2280, 2622 read in full); Hacker News Algolia; Reddit via Arctic Shift (Carbon title
sweep 25 posts OK; Neon title and weekly-comment sweeps HTTP 422); Bluesky 403, X search login-walled.
Every relied-on page is in `archive/` with `MANIFEST.tsv` (URL, fetch UTC, SHA-256, bytes, status).
Queries: `queries.md`. This stage is Stage 1 of the four-stage ladder (O71/O222); later stages do not
replace it — discrepancies are kept.

## Part A: plan terms and changes since 2026-11-26 (O167 freshness check)

Standing terms (archived): paid Pro gets Neon and Carbon "within your shared Gemini quota" (plans.md);
Ultra gets "the highest, most generous quota, refreshed every five hours" and "the highest weekly rate
limits"; Neon/Carbon are on paid Pro and Ultra in Antigravity (models.md), not Free/Plus. API list prices
now: Neon $3.00/$15.00/$0.15 cached; Carbon $4.00/$20.00/$0.20 per 1M (ai.google.dev pricing page fetched
2026-12-17). Changelog 2026-11-30–12-15 reviewed in full: display/quota-indicator changes only, no limit,
price or metering change stated by Google in that window.

| Date | Plans | Change | Typed record proposed | Source |
|---|---|---|---|---|
| 2026-11-30 (effective) | Pro, Ultra 5x/20x | Gemini 4 Argon and Gemini 3.8 Flash leave Antigravity | (availability; Argon/Flash not cohort models — flags nothing for Neon/Carbon cells; already in announcedChanges) | 9to5Google 2026-11-23 via prior archive; models.md current table (Argon absent) |
| 2026-12-01 | API pricing for Carbon (pool is API-weighted) | Carbon list $2/$10/$0.10 -> $4/$20/$0.20 | price record scoped to modelIds [gemini-4-carbon]; direction unclear for plan value (same quota buys half the tokens if the pool tracks list price; Google publishes no quota-dollar figure) — E4 to decide registration | ai.google.dev pricing (fetched 2026-12-17, Carbon $4/$20/$0.20) |
| 2026-12-01~/05 | Pro, Ultra | Reported one-time global quota reset (Dec 1 ~06:19 UTC per 2026-12-03 freshness check; GH#2280: "global 100% reset" ~2026-12-05 22:00 UTC) | reset (O112/O156: flags nothing, splits nothing; reading spanning it carries ACROSS_RESETS_FLAG) | prior freshness check; GH#2280 archived |
| Dec 2026 (multiple users) | Ultra 20x esp. | Reports of drastically faster weekly drain after Dec 1 (GH#2280: weekly cap ~$230 vs ~$1,144 in Nov on same account; GH#2622: entitlement-flag bug locking weekly at 4.0x of 5h) | metering/unclear — NOT a provider announcement; O99/O101: user-detected changes need corroboration; logged, proposed only as an investigation note, not a splitter | GH#2280, GH#2622, forum 211995/212076 archived |

No provider-announced limit or price change to Pro/Ultra 5x/20x plan fees or stated quotas was found since
2026-11-26. The Carbon API-price step (2026-12-01) is the one in-force price change affecting Carbon cells'
dollar readings (readings taken before it must be repriced or excluded per-partition; see Part B).

## Part B: end-user reports (measurement window 2026-11-17..2026-12-17)

Flags: MIX mixed-model · TIER? tier unstated · WIN? window unstated (O194) · DER derived by recorder/
observer ratio · AGG aggregator · ANOM anomaly/bug account · SHORT window spans the 2026-12-01 Carbon price
step or Dec reset. [arith] = our labelled arithmetic from quoted figures.

| # | Observer | Plan | Model | Date / window | Quoted figures | Derived allowance | Flags |
|---|---|---|---|---|---|---|---|
| S1-1 | AI Coding Daily (tracker re-run) | Google AI Pro $20 | Gemini 4 Neon | page "Updated 13 days ago" at 2026-12-17 fetch ≈ 2026-12-04; prior run 21 days ago | Med 11% weekly $11.63; High 18% $20.93; Xhigh 28% $33.46 (20-prompt run, meters before/after) | [arith] weekly ≈ $105.7/$116.3/$119.5 (whole-% ranges ~$101–122); monthly ×52/12 ≈ $458–518 | Same observer as admitted pair; NOT a new independent report |
| S1-2 | GitHub antigravity-cli #2199 author (banmaczk; issue 2026-12-03) | Google AI Pro (paid) | Gemini 4 Neon High AND Gemini 4 Carbon Low/High (separate runs, same account) | 2026-12-03, Antigravity CLI 1.5.23, default agent | Neon High: $1.2059 for ~4.02 pts of 5h; Carbon Low: $1.2540 for ~11.55–12.54 pts; Carbon High: $0.8977 for ~8.50–8.98 pts; "approximately $1.20 per weekly percentage point for Neon High versus $0.40 for Carbon Low" | Neon: 5h ~$30, weekly ~$120. Carbon: 5h ~$10–11, weekly ~$40 (point estimates as quoted; weekly is a "similar pattern" statement, 5h is the measured comparison) | Carbon weekly DER (observer's ratio statement, no weekly meter fraction quoted); 5h rows eligible-grade |
| S1-3 | Yuansamas3, GH#2280 | Google AI Ultra 20x $199.99 | Gemini pool MIXED (Neon XHigh ×3 sessions + Carbon Low ×1) | 2026-12-06 02:58–03:58 UTC, clean window after reset | $9.21 total API cost; 5% of 5h, 4% of weekly | implied caps ~$184/5h, ~$230/week (mixed pool) | MIX, ANOM (claims ~75–80% cut vs Nov 12 same account) — cross-check only |
| S1-4 | qxjz12345, GH#2622 | Google AI Ultra 20x (upgraded from $1.99 Pro promo) | mostly Carbon (97.8% of calls in traced cycle) + mixed audit | 2026-11-21..12-16 | weekly bucket "~$1,050–$1,140 API-equivalent"; 5h:weekly delta ratio exactly 4.0000 | weekly ~$1,050–1,140 for this account | ANOM (self-described entitlement bug locking pool at ~4x of 5h; "normal Ultra 20x accounts get more than double") — cross-check only |
| S1-5 | Kevin13, forum 205982/206231 (re-read) | Google AI Pro (paid student) | Gemini 4 Neon High | 2026-11-26..30 | default agent $1.20 per 1% weekly; custom-agent 4x episode reverted 2026-11-30 | weekly ~$120 | Already tabulated/admitted; corroborates S1-2 Neon $1.20/pt |
| S1-6 | Sako_Ryu, forum 208607 | Google AI Pro (family member) | Gemini pool (models unstated in excerpt) | Dec 1–2 window | "~$2.62 of equivalent local usage cannot exhaust a weekly pool" (both pools at 0%) | none (anomaly bound) | MIX/M?, ANOM |
| S1-7 | Matthieu_Britel, forum 212076 | Google AI Ultra 20x (€219.99) | Gemini 4 Neon XHigh | Dec 2026 cycle | ~7% of 5h deducted ~3% of weekly, consistently | ratio evidence only (~2.3:1), no dollars | no API-priced figure |
| S1-8 | NoAsk2261, r/google_antigravity (Arctic Shift) | Pro ("we pro users") | Gemini 4 Carbon | 2026-12-07 | "it took 30% of my weekly" (no dollars/tokens) | none | no API-priced figure |
| — | Huryn (2026-11-20, Ultra 5x Neon monthly $2,530–2,630); ubelai (2026-11-11, Ultra 20x Carbon weekly $815.7–817.2 at $2/$10) | Ultra 5x / 20x | Neon / Carbon | Nov windows | as tabulated | single-observer cells; ubelai basis is pre-Dec-1 Carbon price | already tabulated; no December successor found in Stage 1 |

Not found in Stage 1: any Carbon × Ultra 5x dollar reading; any second independent Neon × Ultra (5x or 20x)
weekly/monthly reading; any Carbon × Pro weekly reading from a second observer; any monthly-unit reading
dated after 2026-11-26.

## Per-cell verdicts after Stage 1 (weekly unit unless noted; monthly = ×52/12)

| Cell | Independent eligible reports in window | Verdict |
|---|---|---|
| Neon × Pro | AI Coding Daily (admitted pair, Nov) + Kevin13 + 12HCL + S1-2 (Dec) — pair already admitted at 2026-12-03 | PASS already (route exists); Dec readings concordant (~$120/wk) |
| Neon × Ultra 5x | Huryn monthly (single, Nov) | FAIL: 1 report |
| Neon × Ultra 20x | none single-model (S1-3 mixed/anomaly) | FAIL: 0 |
| Carbon × Pro | S1-2 weekly ~$40 (DER-grade) + 5h ~$10–11 measured | FAIL: 1 observer, weekly derived |
| Carbon × Ultra 5x | none (Yiji inferred 5h, Nov, ineligible) | FAIL: 0 |
| Carbon × Ultra 20x | ubelai weekly (Nov, $2/$10 basis) | FAIL: 1 report; pre-price-step basis |

Outcome line: Stage 1 finds no NEW concordant pair for any unrouted cell. It adds one eligible-grade
December Neon+Carbon Pro reading (GH#2199) and corroborates the admitted Neon × Pro weekly ~$120.
Stages 2–4 run.
