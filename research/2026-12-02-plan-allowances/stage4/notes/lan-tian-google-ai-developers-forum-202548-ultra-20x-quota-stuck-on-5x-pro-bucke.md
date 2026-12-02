---
title: 'LAN-TIAN, Google AI Developers Forum 202548: Ultra 20x quota stuck on 5x Pro
  bucket'
id: lan-tian-google-ai-developers-forum-202548-ultra-20x-quota-stuck-on-5x-pro-bucke
tags:
- plan-allowance-model-evidence-e73309
- post-critic-fill
created: '2026-12-02T16:24:37.905338Z'
updated: '2026-12-02T16:36:00.926792Z'
source: https://discuss.ai.google.dev/t/202548
status: review
type: note
content_type: forum
deprecated: false
summary: '> PROVENANCE: built from archived Discourse JSON discuss.ai.google.devt202548.jsonb84f8186da11.raw
  (url https://discu...'
---

> PROVENANCE: built from archived Discourse JSON discuss.ai.google.dev_t_202548.json__b84f8186da11.raw (url https://discuss.ai.google.dev/t/202548.json, fetched 2026-12-02T15:34:42Z UTC, sha256 b84f8186da11ce675c898c07b324e91e6343456624de8889b8ffdc3b0711fea6). Post text verbatim (HTML stripped).

# Paid US Google AI Ultra 20x ($199.99/mo) quota feels stuck on 5x Pro bucket after 11/17 upgrade & 11/18 forced reset — request backend entitlement audit & Reset Cards

## Post 1 — LAN-TIAN — 2026-11-19T10:20:15.869Z (staff=False)
https://discuss.ai.google.dev/t/paid-us-google-ai-ultra-20x-199-99-mo-quota-feels-stuck-on-5x-pro-bucket-after-11-17-upgrade-11-18-forced-reset-request-backend-entitlement-audit-reset-cards/202548/1

Hi Google Antigravity Team,

I am a full-price US-region **Google AI Ultra (30 TB / 20x, $199.99/mo)** subscriber via Google Play, reporting what appears to be a **backend entitlement / quota-bucket desync** following an upgrade and the recent forced global quota reset:

Timeline & Observed Issue

**2026-11-17:** Upgraded directly from **Google AI Pro (5 TB / 5x)** to full-price US **Google AI Ultra (30 TB / 20x, $199.99/mo)** via Google Play (prorated Pro refund processed on `2026-11-17`). Initially had the abundant native 20x Ultra quota pool.

**2026-11-18:** Antigravity engineers executed a forced global quota reset directly across accounts instead of issuing optional, user-controlled **Quota Reset Cards / Vouchers**.

**2026-11-18 – 2026-11-19:** Immediately after the forced reset, effective usable quota dropped drastically — in real-world usage it feels capped at roughly **5x (Google AI Pro)** capacity (`<1/3` of the original native 20x Ultra pool).


Server-Side `loadCodeAssist` Diagnostic Traces (`2026-11-19`, Desktop `v2.33.0` / LS `2.33.0`, `agy 1.5.12`, Windows 11)
Local `language_server.log` repeatedly records `[AuthProvider] SetUserTier called with userTier: “”, tierDisplayName: “”` right before `v1internal:loadCodeAssist` calls:


`2026-11-19 16:10:25 UTC+8` — `loadCodeAssist` Trace: `0x6469263bd4dc04ac`

`2026-11-19 16:10:26 UTC+8` — `loadCodeAssist` Trace: `0xa500327049fea7de`

`2026-11-19 16:20:33 UTC+8` — `loadCodeAssist` Trace: `0x5d5adb5bbada80df`

`2026-11-19 17:01:14 UTC+8` — `loadCodeAssist` Trace: `0xbdc5bbe1ef703b06`


Requested Action

Please inspect the backend quota bucket / tier resolved for the traces above and verify whether accounts upgraded from **Pro (5x) → Ultra (20x)** right before the forced reset were erroneously mapped back to a **5x Pro** quota bucket or a reduced reset pool.

Immediately resync and restore full native **20x Ultra** quota capacity.

Replace unilateral forced global resets with **user-controlled Quota Reset Cards / Vouchers** so newly subscribed paying Ultra users are never forcibly downgraded.


*(Cross-referenced public CLI issue: [Bug]: Paid Google AI Ultra 20x ($199.99/mo) quota pool shrunk (<1/3 of native pool) by forced reset — issue user-controlled Reset Cards instead · Issue #1650 · google-antigravity/antigravity-cli · GitHub. Full account email, Google Play Order IDs, payment receipt, and Google One Support Case IDs have been submitted privately via Google One Support and antigravity-support@google.com and can be shared via private DM with Google staff upon request.)*

## Post 2 — discourse_ai_spam — 2026-11-19T10:20:18.347Z (staff=True)
https://discuss.ai.google.dev/t/paid-us-google-ai-ultra-20x-199-99-mo-quota-feels-stuck-on-5x-pro-bucket-after-11-17-upgrade-11-18-forced-reset-request-backend-entitlement-audit-reset-cards/202548/2



## Post 3 — system — 2026-11-19T10:47:32.895Z (staff=True)
https://discuss.ai.google.dev/t/paid-us-google-ai-ultra-20x-199-99-mo-quota-feels-stuck-on-5x-pro-bucket-after-11-17-upgrade-11-18-forced-reset-request-backend-entitlement-audit-reset-cards/202548/3



## Post 4 — Jagadeesh_Vadapalli — 2026-11-23T22:22:02.677Z (staff=False)
https://discuss.ai.google.dev/t/paid-us-google-ai-ultra-20x-199-99-mo-quota-feels-stuck-on-5x-pro-bucket-after-11-17-upgrade-11-18-forced-reset-request-backend-entitlement-audit-reset-cards/202548/4

Hi @LAN-TIAN , Welcome to the Forum!

Forum support can’t manually resync entitlements or inspect account billing directly, so here is what to check while your Google AI Ultra subscription is active:



Confirm account & plan eligibility: Make sure your active paid (non-trial) Google AI Ultra plan is tied to the exact personal @gmail.com account signed into Antigravity (not a trial, partner promo, or Workspace account), that age 18+ verification is complete, and that your region is supported. Per the Antigravity Plans docs, Google AI Ultra provides the highest five-hour refresh quota, highest weekly rate limits, and third-party model access (and Gemini 4 Carbon requires Google AI Ultra or Enterprise, while Gemini 4 Hydrogen and Claude 5.5 require non-trial paid subscriptions).




Refresh your session: Try revoking Antigravity’s access under your Google Account permissions (or running Antigravity: Reset Onboarding in the IDE or /logout in the CLI), then restart Antigravity and sign back in. In the CLI, you can also run /usage (or /quota) to trigger a fresh backend quota check.




Contact Google One Support: If your account and session check out and the quota still looks off, reach out to Google One Support ([``https://one.google.com/support``]to review your subscription and entitlement provisioning.




If this persists after checking those items, let us know how your plan was activated and share a screenshot of your plan/settings status.

## Post 5 — LAN-TIAN — 2026-11-24T05:13:34.778Z (staff=False)
https://discuss.ai.google.dev/t/paid-us-google-ai-ultra-20x-199-99-mo-quota-feels-stuck-on-5x-pro-bucket-after-11-17-upgrade-11-18-forced-reset-request-backend-entitlement-audit-reset-cards/202548/5

Hi @Jagadeesh_Vadapalli, thank you for looking into this. Here are the activation details and 4 screenshots you requested—plus an urgent regression update right after today’s (Nov 24) tier-bucket reset showing the issue has gotten even worse:

1. Plan Activation & Account Eligibility

How activated: Upgraded in-place on Nov 17, 2026 via Google Play to US full-price $199.99/mo Google AI Ultra (20x Pro, 30 TB) from paid Google AI Pro ($19.99/mo). Personal @gmail.com account, 18+ verified, non-trial, non-partner promo, non-Workspace, supported region.


2. Critical Regression After Today’s (Nov 24) Reset (Day 7)
Instead of fixing the post-11/18 quota shrinkage, today’s reset collapsed my Gemini weekly quota 1:1 to equal a single 5-hour window:


Gemini Models — Weekly Limit (resets in 6d 17h): 97% available (-3% used)

Gemini Models — 5-Hour Limit (resets in 3h 55m): 97% available (-3% used)

Burning 3% of ONE 5-hour window simultaneously burned 3% of the entire 7-day weekly pool. (Meanwhile Claude & GPT Models separates Weekly 63% vs 5-Hour 100% normally.)


3. Support Escalation Status (Day 7 — Unresolved)

Google One Case 3-8038000041881 (screen recording submitted): now 32+ hours past its 72-hour SLA with only template holding replies.

Cases 9-2783000042181 & 8-5906000042297: still pending.

antigravity-support@google.com: zero human response.

GitHub #1650 (comp:billing/quota): corroborated by other paid $199.99/mo Ultra 20x users (e.g., BreBryBro / Forum topic 203267):

[Bug]: Paid Google AI Ultra 20x ($199.99/mo) quota pool shrunk (<1/3 of native pool) by forced reset — issue user-controlled Reset Cards instead · Issue #1650 · google-antigravity/antigravity-cli · GitHub


Could you please escalate this with the 4 attached screenshots to the Antigravity quota/entitlement engineering team?

## Post 6 — LAN-TIAN — 2026-11-24T15:58:22.795Z (staff=False)
https://discuss.ai.google.dev/t/paid-us-google-ai-ultra-20x-199-99-mo-quota-feels-stuck-on-5x-pro-bucket-after-11-17-upgrade-11-18-forced-reset-request-backend-entitlement-audit-reset-cards/202548/6

Quick same-day follow-up from further testing on 2026-11-24 (comparing 13:00 UTC+8 right after the 11/24 reset vs 23:31 UTC+8 10.5 hours later):


2026-11-24 13:00 UTC+8: Gemini Weekly 97% (-3%) == 5-Hour 97% (-3%) | Claude & GPT: 63% Weekly / 100% 5-Hour

2026-11-24 23:31 UTC+8: Gemini Weekly 93% (resets in 6d 6h, -7% cumulative today) vs fresh 5-Hour 98% (resets in 4h 20m, -2% used) | Claude & GPT: 63% Weekly / 100% 5-Hour


Side-by-side comparison below proves every 1% used across individual 5-hour windows continues deducting 1% from the entire 7-day Ultra weekly pool — so this is not a v2.33.0 local UI cache artifact (confirmed also by @BreBryBro on antigravity-cli#1650 using agy CLI):

image (2)1280×1404 482 KB

Also today (2026-11-24 07:13 PST), Antigravity-Support (Case 4-9100000042513) confirmed Community Support cannot inspect loadCodeAssist traces or issue credits and directed billing adjustments strictly to Google One. Complete before/after snapshots and a compressed screen recording have now been submitted to both Google One (Case 9-2783000042181) and Antigravity-Support (Case 4-9100000042513), and cross-logged in antigravity-cli#1650.

## Post 7 — LAN-TIAN — 2026-11-24T16:50:47.503Z (staff=False)
https://discuss.ai.google.dev/t/paid-us-google-ai-ultra-20x-199-99-mo-quota-feels-stuck-on-5x-pro-bucket-after-11-17-upgrade-11-18-forced-reset-request-backend-entitlement-audit-reset-cards/202548/7

@Jagadeesh_Vadapalli — Following up on #4: I executed your exact Refresh your session procedure in full, and it had ZERO effect. This is confirmed to be a backend quota/entitlement BUG, not a client session or cache desync.

Here is the verified result from testing just now (2026-11-25 00:40–00:46 UTC+8):


Already on latest builds: Desktop v2.35.0 (main.log: Up to date (2.35.0)) + CLI agy 1.5.16.

Revoked full OAuth client grant: Removed Google Antigravity (client_id: 1071006060591-tmhssin2h21lcre235vtolojh4g403ep.apps.googleusercontent.com) under myaccount.google.com/permissions. language_server.log at 00:40:44 UTC+8 immediately confirmed unauthenticated state (You are not logged into Antigravity.).

Restarted, re-authenticated & ran /usage:

Full model catalog restored (Neon / Carbon / Argon / Hydrogen), yet language_server.log STILL emits [AuthProvider] SetUserTier called with userTier: "", tierDisplayName: "" upon login (00:40:58, 00:41:02).

/usage immediately after clean re-login: Gemini Weekly 90% vs 5-Hour 92% (still broken/synced near 1:1!), whereas Claude & GPT remains normally separated (Weekly 63% / 5-Hour 100%), and /credits = 0.




Fresh post-revocation v1internal:loadCodeAssist Trace IDs: 0x4e319b02****, 0xe3ec196**** (00:41:00), 0x8d0d385**** (00:41:03), 0xd87b8a8**** (00:46:08).


Because this persists after server-side OAuth token revocation on v2.35.0 / agy 1.5.16—and also affects other paid $199.99/mo Ultra users (e.g. @BreBryBro on antigravity-cli#1650)—please treat this as a confirmed backend entitlement / quota-bucket BUG requiring Quota Engineering inspection rather than client session troubleshooting.

