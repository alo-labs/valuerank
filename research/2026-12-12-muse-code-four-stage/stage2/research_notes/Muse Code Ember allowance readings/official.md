# Muse Code Ember allowance: what Meta says, and the usage-endpoint facts

Researcher: official-sources pass (rerun). Fetched 2026-12-12/13 UTC. All pages are archived in `stage2/archive/` and listed in `stage2/MANIFEST.tsv`.

## Bottom line

1. **No second independent observer with an Ember reading was found.** I found no measured Muse Code gauge percentage paired with tokens or list cost for Ember 1.0 or 1.1 from anyone other than NavHur/slopsubs. I also found no reading that states absolute weekly or five-hour token or dollar limits for a tier and ties them to a model, a client version and a date. Nothing is estimated or invented here.
2. **Meta publishes no absolute allowance numbers and no per-model weights.** It publishes only the Everyday prompt range and plan multiples.
3. **Meta says nothing official on whether Ember 1.1 counted against subscription allowance during the free week (2026-12-08 to 12-15).** The free-week wording covers Model API prices only. The slopsubs reading did move the weekly gauge, which suggests the subscription still metered it, but that is inference, not a Meta statement.
4. **The slopsubs 2026-12-08 reading does not record the Muse Code client version.** Its contributor setting is only implied: "contributor mode on", with the note that Ember has no contributor variant.
5. **The client usage endpoints return percentages only.** Absolute figures exist only as opaque "weighted units" in the web portal API, and the fixtures that show limits conflict with each other.

## 1. What Meta officially states

| Claim | Exact wording | Source (archived) | Date |
|---|---|---|---|
| Everyday allowance | "Send 10-50 prompts every 5 hours" | https://dev.meta.ai/products/muse-code and https://dev.meta.ai/help/subscriptions/what-is-a-muse-code-subscription | fetched 2026-12-12 |
| Higher tiers | High "5x more usage than the Everyday Usage plan"; Power 20x; Maximum 80x | same pages | 2026-12-12 |
| Models in Everyday | "Access to Muse Ember, Muse Spark, Muse Wonder* and Muse Image**" (no weighting stated) | Everyday plan page | 2026-12-12 |
| Contributor mode | "Muse Code subscriptions default to Contributor mode. ... you get more usage from your plan in exchange for letting Meta use your content ... to train future Meta models." Can be turned off. Not available with ZDR accounts. | help page | 2026-12-12 |
| Contributor mode, API | "Contributor mode isn't available for Muse Wonder or Muse Ember on Model API." In Muse Code "subscriptions default to Contributor mode, and you can turn it on or off in settings". | https://dev.meta.ai/docs/pricing-rate-limits (`archive/dev-docs-pricing-rate-limits`) | 2026-12-13 |
| Ember 1.1 free week | "Muse Ember 1.1 is free on Model API from December 8 until 11:59pm Pacific Time on December 15, 2026. ... While it's free, muse-ember-1.1 is rate limited to 150 RPM and 3,000,000 TPM." Rates after: $0.07 input, $0.35 output, $0.002 cached. | pricing-rate-limits page | 2026-12-13 |
| Ember 1.1 blog | "from December 8th to 14th, 2026, introductory input, output and cached input token prices are $0 / $0 / $0 on Meta Model API, OpenRouter, Vercel, OpenCode, Oracle and Google Cloud." Muse Code subscriptions are not in that list. | https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1 (Dec 7, 2026) | 2026-12-07 |
| Ember 1.0 availability | "available now in all Muse Code subscription plans" | Ember 1.0 blog on dev.meta.ai | |

Note a small inconsistency inside Meta's own pages: the blog says the free window runs Dec 8 to 14, and the pricing page says until 11:59pm PT Dec 15.

**Not stated anywhere I could reach:** absolute tokens or dollars per window or week, per-model weighting or burn rate for Ember, whether free-priced Ember 1.1 counts against a subscription gauge, and the 2026-10-12 metering fix. Meta's changelog has no Ember weighting entry.

### Muse Code changelog (https://dev.meta.ai/docs/muse-code/changelog, shows 1.4.28 dated Dec 8, 2026)
- 1.4.6: "Contributor mode is now on by default for subscribers". Subscribers only. Each family routes to its `-contributor` model.
- 1.4.8: with contributor mode on, requests route to the family's `-contributor` model. Turning it off "fully opts out, including background requests".
- 1.4.9, 1.4.11, 1.4.14: contributor-mode fixes.
- 1.4.11: `muse exec --json` prints a `run.usage` line with per-model token usage and the allowance.
- 1.4.13: `muse usage` shows "your subscription allowance (window and weekly use, reset times, tier) without running a model turn".
- 1.4.28: serve protocol `usage/read` returns last-seen 5-hour and weekly windows, and `usage/changed` pushes updates.
- No changelog entry mentions Ember metering, a metering fix, or 2026-10-12.

### The 2026-10-12 metering fix
The only direct evidence is Alexandr Wang's post, https://x.com/alexandr_wang/status/2109774017574113780 (archived as `x-alexandr_wang-status-2109774017574113780.json` and `.html`). It was posted 2026-10-12 22:31:38 UTC. Exact text: "we have identified and fixed the issue that was causing the unusually fast quota usage for muse wonder and muse wonder full. you will now see much lower usage against your limits. also, as promised, now that we've fixed the issue... muse code reset!!"
- The fix is described for Wonder and Wonder Full only, not for Spark or Ember.
- Usage was reset. Any reading dated before 2026-10-12 22:31 UTC must be flagged as pre-fix.
- The o-mega.ai guide (stage1 archive) is the secondary source that dates the first-day reports to 18:05–20:49 UTC.
- Slopsubs' readings (2026-11-16 and 2026-12-08) are after the fix.

### Official channels checked, nothing relevant
`dev.meta.ai/status` (Model API only, "Status information is unavailable"); the official Bluesky accounts `aiatmeta.bsky.social` (0 posts) and `metaai.bsky.social` (one 2023 post); `api.fxtwitter.com` lookups for AIatMeta, MetaAI, MuseCode, muse_code, metamodels and MetaDevelopers (all "User not found"). See the not-reached list below.

## 2. slopsubs reading: facts I could verify (not new, but the questions asked)

Source: NavHur/slopsubs commit b41e13f9 (2026-12-09T04:21Z), PR #172, `scripts/muse-caps.ts` at that commit (`archive/slopsubs-muse-caps-b41e13f9.ts`), `research/plans/meta.json` at main.

Exact code comment: "2026-12-08: 44 review sessions, clamped to `high`, moved the weekly gauge 35% -> 63%. They read 150.8M cached and 7.9M fresh input tokens and wrote 2.68M output and reasoning: $1.79 at $0.07/$0.35, cache reads $0.002."

PR #172 body: "Muse Code clamped the requested `xhigh` to `high`; ... These are readings from one subscription, and High, Power and Maximum are assumed to scale by their published multiples."

- **Tier:** Everyday ($5).
- **Model:** muse-ember-1.1. **Effort:** requested xhigh, clamped to high.
- **Client version: NOT RECORDED** for the 2026-12-08 reading. The commit, PR body, PR comments and `plans.md` do not name a version. Muse Code 1.4.28 was released the same day, but that is the changelog date, not a statement from slopsubs. The 2026-11-16 readings were taken on "Muse Code 1.4.20" per the same file. I could not tie the Dec 8 reading to either.
- **Contributor mode:** Not stated for 2026-12-08. The file header says the readings are "contributor mode on". The 2026-11-16 Ember 1.0 line says "No contributor variant, so both toggle states: 24% -> 25%, 26% -> 28%". `meta.json` notes say "Ember has none" (no contributor variant). Meta's pricing page agrees that Ember has no contributor mode on Model API. So the setting is probably irrelevant to Ember, but the Muse Code subscription path is not documented for this.
- **Free-week overlap:** The reading is dated the first day of the free API week. The slopsubs repo does not say whether subscription metering differed. The $6.40/week figure uses list prices ($0.07/$0.35), not free prices. If the gauge was charged at list price, the implied week is about $6.4 on Everyday, but this is a single reading from one account.
- **Rounding caveat:** the gauge shows whole percents, and 28 points over 44 sessions gives about ±2% on the result.
- Earlier slopsubs Ember 1.0 reading (2026-11-16, Muse Code 1.4.20, high effort, 10 runs of about 39K input tokens, 3% of the 5-hour window, about $4/week implied) is also from the same observer.

## 3. Usage-endpoint shape (client source and SDK)

**Client / SDK (percent only):**
- `@muse-code/sdk` 1.4.28 (`archive/npm-muse-code-sdk.json`, `muse-code-sdk-1.4.28.tgz`): `SubscriptionUsage = {observedAtMs, tier, weekly:{resetsAtMs, usedPercent}, window:{resetsAtMs, usedPercent, windowDurationMins}}`. Integer percentages, "verbatim from the provider", may exceed 100. No absolute fields.
- `muse usage --json` (schemaVersion 1; `archive/hemsoft-muse-testdata-measured.json`, pinned 1.4.13-R6996.1): `{"allowance":{"asOfMs","source":"mint","tier":"Muse Code Power Usage","weekly":{"resetsAtMs","usedPercent":5},"window":{...,"usedPercent":15}}}`.
- Key endpoint `POST https://api.meta.ai/muse-code/key` (parsed in CodexBar `steipete-CodexBar-muse.ts`, wakamex shape file `wakamex-muse-shape-2026-10-25.json`, orca `stablyai-orca-muse-usage-response.ts`): `subs_usage:{window:{used_percent, window_duration_mins, resets_at}, weekly:{used_percent, resets_at}, tier}`, `subs_tier_name`, `is_subs_active`. Percent only.

**Web portal (absolute, in opaque "weighted units"):** `GET https://dev.meta.ai/api/portal/teams/{team}/subscription-quota`, which needs a dev.meta.ai browser session. Fields: `tier, as_of, window_weighted_limit, window_duration_secs, window_weighted_used, window_resets_at, weekly_weighted_limit, weekly_weighted_used, weekly_resets_at` (string integers). A GraphQL route (`LLMDCUsageQuery`) is also used by token-balance. I did not call either endpoint (it would need login).

**What the weighted units are worth:** no source maps a weighted unit to tokens or dollars, and none says per-model weights.

## 4. Candidate "absolute limit" values (do not treat as Meta's published limits)

| Source (archived) | Tier | window limit | weekly limit | as_of | Status |
|---|---|---|---|---|---|
| CodexBar / insula fixtures (`wlx-*`) | Power | 20e9 | 60e9 | 2026-09-25 | test fixture; pre-2026-10-02 |
| ErcinDedeoglu/token-balance fixture (`wlx-ErcinDedeoglu__token-balance__...muse_web_test.rs`) | Power | 400e9 | 1200e9 | 2026-09-16 | fixture; pre-2026-10-02; the same repo's other test uses limits of 100 |
| other fixtures | High | 100e9 | 300e9 | varies | fixtures |
| developing-today/code issue #1167 comment (https://github.com/developing-today/code/issues/1167#issuecomment-6434305564) | High ("Muse Code High Usage") | 100e9 | 300e9 | 2026-10-27 00:03 CDT | **one real laptop reading**: 5h window 1% used, weekly "8% used (API exact 8.83%)"; used about 1.02e9 window, 26.48e9 weekly. No model, no tokens, no client version, no contributor mode, no effort. |
| developing-today/code issue #1301 and #3347 | High | 100e9 | 300e9 | 2026-11-05 about 16:29 UTC | weekly used 300.5e9 vs limit 300e9 (100%). A pooled coding-agent account, no model breakdown, so not a controlled reading. |

Caveats: the fixtures disagree by a factor of up to 20 for the same tier, and several are labelled synthetic in their repos. The real High reading gives weighted units but cannot be turned into tokens or dollars without a paired token count. Within each fixture family the weekly limit is 3x the window limit (60e9/20e9, 300e9/100e9, 1200e9/400e9), which is consistent with slopsubs' "a third as fast" observation. That is a consistency check only. It is not evidence about Ember weighting, and the fixtures are not verified as real limits.

## 5. Closest non-qualifying readings (second-observer search result: none for Ember)

| Reading | Quote / numbers | Source | Date | Tier | Model | Client | Contributor | Why not qualifying |
|---|---|---|---|---|---|---|---|---|
| SDK issue #102 (SomaShoin) | "1.4.6: muse serve without --contributor-mode bills at standard rates..."; run 1 muse-spark-1.3-contributor, 50.5M input tokens (including cache), 5h window 0 to 66%; run 2 muse-spark-1.3, 5.8M tokens, 66 to 79% | https://github.com/meta-models/muse-code-sdk/issues/102 | 2026-10-12T11:31Z | High | Spark 1.3 | 1.4.6 | on / off compared | Spark, not Ember. **Pre-fix** (before 2026-10-12 22:31 UTC). Fix was for Wonder, per Wang. |
| HN 50063019 (hugh4life) | "$15 High sub with Spark 1.3 gets you around $1500 worth of usage" | HN | 2026-10-12 | High | Spark 1.3 | n/a | n/a | Spark claim, unverified, pre-fix. Linked tweet (PawelHuryn/status/2106724136932327458) not checked. |
| SDK issue #148 | Ember utility-call model selection, Muse Code CLI 1.4.15-R8339.1, SDK 1.4.14 | https://github.com/meta-models/muse-code-sdk/issues/148 | 2026-11-11 | n/a | Ember | 1.4.15 | n/a | no gauge readings |
| phuryn bughunt (`phuryn-bughunt-ember11-enum.txt`) | Ember 1.1 effort enum from Muse Code 1.4.28 `muse exec --list-models`: accepts minimal/low/medium/high/xhigh/max; `none` and `ultra` return 400 | phuryn/experiments | 2026-12-09 | Everyday | Ember 1.1 | 1.4.28 | n/a | no gauge data. It does support "client clamps effort to high" being plausible, but isn't a clamp test. |
| Already in sibling `social.md` | HN 50060321, HN 50062474, Reddit perrh0e, SDK #110 | | Oct 2026 | | not Ember | | | see social.md |

## 6. Where I searched (this pass)
- Meta official: dev.meta.ai products/muse-code, help/subscriptions page, docs/muse-code/subscriptions, docs/muse-code/auth, docs/muse-code/configuration, docs/muse-code/changelog, docs/pricing-rate-limits, resources/blog (Ember 1.0 and 1.1), models/muse-ember pages, research.meta.ai Ember posts, Meta newsroom/engineering index pages, dev.meta.ai/status.
- Meta social: Bluesky (AIatMeta, MetaAI feeds), fxtwitter profile lookups, Threads probe, Alexandr Wang tweet.
- Code/issue sources: meta-models/muse-code-sdk (npm package, issues #102, #110, #113, #148), GitHub code search for `weekly_weighted_limit` (57 files, archived as `wlx-*`), developing-today/code issues #1167, #1301, #3347, #6079, token-balance, CodexBar, orca, hemsoft, wakamex, openusage, rawroute-bridge, slopsubs repo tree (333 paths; only `research/plans/meta.json` and `scripts/muse-caps.ts` are about Muse), slopsubs PR #84 and #172.
- Not reached or 404: `dev.meta.ai/blog`, `/changelog`, `/docs/muse-code/usage`, `/help/muse-code`, `/docs/pricing-and-rate-limits`, `/docs/muse-code/authentication-and-billing` (404); `status.meta.com` and `muse.meta.com` (not reached); Threads and X official account profiles (not found). Not done: no login, no portal endpoint calls, no Cloudflare bypass, no cookie use. The `usage/read` and `subscription-quota` payloads were not observed live by me.

## 7. Suggested follow-ups for the main agent
- State plainly in the final report that only one observer (NavHur/slopsubs) has an Ember gauge reading.
- If time remains, check Pawel Huryn's tweet and the `phuryn/experiments` Muse Code folder for any Ember run after 2026-10-02 (Stage 1 saw the latest commit on 2026-10-02, no Ember).
- Anyone with an Everyday account could reproduce the 2026-12-08 reading with `muse exec --json` (the `run.usage` line gives tokens and the allowance) after a known list-priced load, and record `muse --version` and the contributor setting. That would be the second observer.
