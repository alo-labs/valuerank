---
title: Interim report — muse-ember-allowance-and-usage-audit
id: interim-report-muse-ember-allowance-and-usage-audit
tags:
- plan-allowance-model-evidence-e73309
- locus-muse-ember-allowance-and-usage-audit
created: '2026-12-02T15:36:31.834416Z'
updated: '2026-12-02T16:36:00.279885Z'
status: review
type: interim
deprecated: false
summary: Muse Code 5/15/50/200 USD plans with Ember on all; only numerator Everyday
  10-50 prompts per 5h, 5x/20x/80x; no dated change since 11-05 besides Ember inclusion
  11-09; Ember Part B 0 eligible
---

# Interim report: muse-ember-allowance-and-usage-audit

**Locus question:** Confirm Muse Code price ladder and Ember inclusion with dates, any dateable Meta change >= 2026-11-05, and audit the absence of Ember Part B reports.
**Flavor:** synthesis

## What the corpus already said
Meta's own subscriptions doc [[subscriptions-meta-model-api]] (https://dev.meta.ai/docs/muse-code/subscriptions, fetched 2026-12-02) lists four plans and Ember on the base tier. The Ember model doc [[muse-ember-meta-model-api]] and the Ember blog [[start-building-with-muse-ember-our-smallest-most-efficient-model]] give inclusion and metering. LimitDigest [[muse-code-usage-draining-fast-metas-fixes-and-resets]] holds the "draining fast" timeline. OneHuman [[muse-limits-and-pricing-nov-2026-onehuman]] and tokscale [[muse-ember-10-usage-active-users-est-cost-tokscale]] are aggregators.

## What the new sources say
- [[muse-code-new-plans-and-features]] (https://dev.meta.ai/resources/blog/muse-code-new-plans-and-features, fetched 2026-12-02, byte-archived via archive_page.py; page carries NO date). Verbatim: "Subscription plans are rolling out for users to get started easier." and "The following three subscription options are available today". It lists three plans, while current docs list four, so Maximum was added after this post, on an undated page. No Ember mention.
- Wayback snapshot nearest 2026-11-05 exists (http://web.archive.org/web/20261105211254/https://dev.meta.ai/docs/muse-code/subscriptions, per the availability API). NOT REACHED: the crawler got a 175-byte anti-bot stub, and a plain curl to the id_ raw form returned HTTP 403. I did not try to bypass this. So "was Ember absent from plans before 11-09" is not settled by a primary snapshot. The developer.meta.com/ai/products/muse-code snapshot nearest 11-05 is dated 2026-09-18 (out of window, not fetched).
- Changelog [[changelog-meta-model-api]] (https://dev.meta.ai/docs/muse-code/changelog, ~418k chars): zero occurrences of "Ember", no dated Oct-Dec 2026 entries. Generic undated entries exist, e.g. "`muse usage` shows your subscription allowance (window and weekly use, reset times, tier)". It cannot date any Part A change.

## Part A table (Muse Code)
Cut-off is on/after 2026-11-05. Pre-cut-off items are context only.

| Date | Provider / plan(s) / model | URL | Verbatim | Classification |
|---|---|---|---|---|
| 2026-11-09 (launch per brief; tokscale first-seen 2026-11-09) | Meta; all four Muse Code plans; Ember | https://dev.meta.ai/resources/blog/build-with-muse-ember | "Muse Ember is now available in all Muse Code subscription plans" | Inclusion: raises (model access added). No factor. Whether Ember was absent pre-11-09 is unverified (Wayback not reached). |
| undated (fetched 2026-12-02) | Meta; Everyday (High/Power/Maximum via "Everything from...") | https://dev.meta.ai/docs/muse-code/subscriptions | "Access to Muse Ember, Muse Spark, Muse Wonder and Muse Image" / "Send 10-50 prompts every 5 hours" | Standing terms; unchanged-in-window cannot be shown. Provider numerator: 10-50 prompts per 5h (Everyday only). |
| undated | Meta; High / Power / Maximum | same | "5x more usage than the Everyday Usage plan" / "20x more usage than the Everyday Usage plan" / "80x more usage than the Everyday Usage plan" | Multipliers relative to Everyday; no absolute numerator for higher tiers. |
| undated | Meta; all plans; Ember | https://dev.meta.ai/docs/muse-ember | "On a Muse Code subscription, a request with more than 200K input tokens uses your plan's usage faster." | Metering rule; cannot classify; no factor. API rates (Ember blog): $0.10 in / $0.50 out per M tokens up to 200K input; $0.30 / $1.50 above. |
| undated | Meta; all plans | subscriptions doc | "In Contributor mode, you get more usage from your plan in exchange for letting Meta use your content" | Metering rule; no factor. Ember doc: Model API Ember "has no Contributor-mode variant"; applicability to Ember in Muse Code is unclear. |
| undated | Meta; all plans | subscriptions doc | "Your plan has a five-hour allowance and a weekly allowance. Both limits apply" | Shared allowance (coding, image, 3D); no numerator. |
| 2026-10-12 / 10-14 / 10-15 (BEFORE window) | Meta; all plans; Wonder / Wonder Full (NOT Ember) | https://x.com/alexandr_wang/status/2109774017574113780 (via LimitDigest) | "you will now see much lower usage against your limits ... muse code reset!!" | Out of window; Wonder-only; no factor. 10-14 (1.4.8): "Auto-review and background agents now use a cheaper model when available". Resets 10-12 and 10-15. |

Dateable Meta change >= 2026-11-05 other than Ember inclusion: not found. LimitDigest: "No new Meta post on Muse Code usage since Oct 16 (checked 2026-12-02)". The "usage draining" event is 2026-10-12, outside the Part A window, and concerned Wonder. Prices $5/$15/$50/$200; no in-window price change evidenced. OneHuman (aggregator, verified 2026-11-30) says "Muse Ember added since Nov 3", conflicting with the 11-09 launch; treat as unreliable.

## Part B audit (Ember on a named plan, 2026-10-02 to 2026-12-02)
| Venue | Reached? | Result |
|---|---|---|
| tokscale Ember page | yes | Aggregator, not plan-tied: 617.2M tokens, $2 est. at list price, 991 accounts, peak 4 daily users, first seen 2026-11-09. No tier, no meter %. Not eligible. |
| LimitDigest | yes | Only a Wonder Full report (bijanbowen, X, 2026-10-12, $50 Power: "108% of the 5 hour limit and 36% of the weekly limit"). Not Ember, pre-launch, aggregator-relayed, X post not opened by me. |
| Press/reviews (eesel, felloai, DataCamp, the-decoder, etc.) | yes (vault) | API-price commentary only; no meter-to-dollar report. |
| X, Reddit (r/MetaAI etc.), HN, GitHub, V2EX, LINUX DO, Zhihu | not directly searched by me; width sweep found no Ember plan report | Not found. |

Per-cell verdict: Muse Ember: 0 independent eligible reports; values none.

## Evidence synthesis
Meta primary docs agree on the ladder and Ember inclusion. The only absolute numerator is the Everyday prompt count; everything else is a multiplier. Secondary sources add no Ember meter data. The October drain was a Wonder metering bug resolved before the window.

## Committed position
The Muse Code ladder is $5 / $15 / $50 / $200 with Ember on every plan. Multipliers are 1x / 5x / 20x / 80x of Everyday, and the only absolute numerator is "10-50 prompts every 5 hours" on Everyday. The only in-window plan-term change is Ember's inclusion (about 2026-11-09), and even that cannot be proven a change because the pre-launch snapshot was blocked. The October "draining" event is a Wonder bug (fixed 2026-10-12, resets 10-12 and 10-15), predating the window and not involving Ember. No Ember meter-to-dollar report was found in any venue I could open.

Per-plan verdicts:
- **Everyday ($5):** Ember included; numerator 10-50 prompts/5h; no Ember dollar anchor; Part B none.
- **High ($15):** Ember included; 5x Everyday; no absolute numerator; Part B none.
- **Power ($50):** Ember included; 20x Everyday; no absolute numerator; Part B none (the only $50 report is Wonder Full, not Ember).
- **Maximum ($200):** Ember included; 80x Everyday; no absolute numerator; Part B none.

- **Position:** Keep API-cost fallback for Ember on all four plans; no plan-derived rate is supportable without deriving figures, which the brief forbids.
- **Confidence:** high for ladder and inclusion; medium for "no in-window change" (undated docs, blocked snapshot); high for Part B absence in reached venues, low for venues not searched.
- **Boundary conditions:** Holds as of 2026-12-02 for docs fetched that day; undated docs could have changed in-window untraceably.
- **What would change this position:** An archived 2026-11-05 subscriptions page with a different plan list, price or multiplier; a Meta post after 11-05 on Ember limits; a dated user post naming Ember, a plan and a meter percentage.
- **Evidence weight:** 3 Meta primary pages plus 1 undated Meta blog; 2 aggregators (LimitDigest, OneHuman, the latter with a conflicting Nov-3 date); 1 blocked primary archive.

## Open questions
- Wayback 2026-11-05 snapshot needs a browser-fetcher escalation.
- Meta X posts (@AIatMeta, @mjdouglas) after 11-05 not opened.
- Whether Ember is weighted differently within the 10-50 prompt range: Meta does not say.

## Sources
1. [[subscriptions-meta-model-api]]
2. [[muse-ember-meta-model-api]]
3. [[start-building-with-muse-ember-our-smallest-most-efficient-model]]
4. [[muse-code-new-plans-and-features]]
5. [[changelog-meta-model-api]]
6. [[muse-code-usage-draining-fast-metas-fixes-and-resets]]
7. [[muse-limits-and-pricing-nov-2026-onehuman]]
8. [[muse-ember-10-usage-active-users-est-cost-tokscale]]
