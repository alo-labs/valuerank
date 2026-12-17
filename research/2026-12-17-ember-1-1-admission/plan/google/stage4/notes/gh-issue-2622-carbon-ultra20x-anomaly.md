---
title: 'GitHub antigravity-cli #2622 qxjz12345 Carbon Ultra 20x entitlement anomaly'
id: gh-issue-2622-carbon-ultra20x-anomaly
tags:
- google-plan-allowances-575231
source: https://github.com/google-antigravity/antigravity-cli/issues/2622
status: draft
type: note
tier: practitioner
content_type: article
deprecated: false
summary: 'Imported stage-4 gap-fill from stage1 archive (Meta route); raw bytes stay in stage1/archive.'
---

# GitHub antigravity-cli #2622 qxjz12345 Carbon Ultra 20x entitlement anomaly

Source: https://github.com/google-antigravity/antigravity-cli/issues/2622 (imported from gh-issue-2622-api.json; see stage1/MANIFEST.tsv for raw SHA-256)

My $199.99/mo Google AI Ultra plan expires in a few days, and before moving my daily work over to 6.3 Astra I want to leave a complete technical record here for the Antigravity engineering team and leadership - both so this upgrade bug actually gets fixed, and as a warning to anyone upgrading from a Pro promo to Ultra on the same Google account.

### What Happened (Stuck Promo/Pro Flag Across All 5 Resets Since Day 1)

On Nov 20, 2026, I took the $1.99 Google AI Pro intro offer to test Antigravity on my main repo. Loved the workflow, so the very next day (Nov 21) I topped up my US Google Play balance and paid the full $199.99/mo to upgrade directly to Google AI Ultra (20x). Google Play refunded the $1.86 prorated Pro charge, the app header switched to `Your plan: Google AI Ultra`, and I assumed provisioning worked.

It didn't. Upgrading over an active Pro promo left a stale tier flag on `v1internal:loadCodeAssist`. After auditing every single one of my `36,429` local API calls across `292` local session databases from Nov 21 through Dec 16 against the live model token rates (accounting for Carbon's 2x introductory price step-up on Dec 1), my 100% weekly Gemini bucket has been hard-locked to the exact same fractional ceiling (~$1,050-$1,140 API-equivalent / ~9.2M-9.5M Carbon output tokens in December) across **all five consecutive resets** since the second I upgraded.

In `agy usage --json` (CLI `v1.5.25` - `v1.5.31`, `Use AI Credits: Off`), every time my 5-hour meter drops `4.0000%`, my entire 7-day weekly meter drops `1.0000%`:
- **Dec 5 - Dec 11 full cycle (`100% -> 0%`)**: Hit `0.000669` (`0%` hard lockout, 38h before reset) after `9.28M` total output tokens (`6,369` calls, 97.8% `Gemini 4 Carbon`), while normal Ultra 20x accounts on Carbon get more than double that (>21.6M output tokens). Depletion Trace (`2026-12-11 10:21:26 UTC`): `0x981e4d0a48c1f344`
- **Dec 13 weekly reset (`2026-12-13 00:28:20 UTC`) - did NOT self-heal**:
  - First turn (`2026-12-13 06:14:49-53 UTC`): `gemini-5h` `0.996936` (`-0.3064%`) vs. `gemini-weekly` `0.999234` (`-0.0766%`) -> **Ratio = `4.0001x`** (Traces: `0x39d92fc65cda2b49`, `0x46d41dd87fbfbcb2`, `0x752efb0918ee8ee0`)
  - 80 mins later (`2026-12-13 07:35:11-19 UTC`): `gemini-5h` `0.950802` (`-4.9198%`) vs. `gemini-weekly` `0.987700` (`-1.2300%`) -> **Ratio = `4.0000x`** (Traces: `0xe6b31b5d362f196a`, `0xf251dba1f4665323`, `0x9f23c326af9d61fa`)
  - By Dec 16 (`05:38 UTC`): `74.82%` burned (`25.18%` left) after `7.11M` output tokens (implied 100% pool = `9.51M` output tokens / `$1,085`). Recent Traces: `0x94877f5b862b8239`, `0x8c4529d4ab78a387`, `0x44450c1dcb8be4c7`

### Why Paying Customers Are Leaving: A Two-Week Support Catch-22

Bugs happen. What actually drove me off the platform was trying to get anyone at Google to fix a paid $200/mo account:

1. **Dec 2 (`2026-12-03 06:09:54 UTC`)**: Submitted full server logs via in-app `Give Feedback` (`Auth and Billing` + `Attach Antigravity server logs`). Complete black hole - zero reply to this day.
2. **Dec 3 - Dec 5**: Docs tell paying subscribers to contact Google One. Waited in live chat queues and went through three tickets (`2-4233000041825`, `8-7542000042223`, `6-7893000041894`) to reach a specialist, only to hit a deadlock: forum docs point to Google One, while Google One says they cannot inspect or sync Antigravity entitlements and points right back to the unread in-app feedback button (after offering one-time credits that never engage when the weekly cap hits 0%).
3. **Dec 6 - Dec 7**: Pushed back with full telemetry until Google One escalated to "higher-tier support" (Dec 6) and forum staff acknowledged Topic #210009 (https://discuss.ai.google.dev/t/210009) on Dec 7, asking for fresh CLI v1.5.25 `/feedback` logs (submitted `2026-12-07 18:18:52 UTC`).
4. **Dec 7 - Dec 16**: Complete silence on a fix. When I hit 0% lockout on Friday and politely asked for an update on my forum thread, the same staffer logged in 2.5 hours later, answered 15 brand-new threads in a row, and skipped right over mine. Google One has sent the exact same copy-paste "still waiting on higher-tier" template for over a week without ever asking for a single log file. Also emailed `antigravity-support@google.com` directly (`2026-12-15 03:25:40 UTC`) with only an automated receipt so far.

Honestly, I didn't want to leave even after GPT-6.3 Astra came out days ago. I focus on a single codebase, had my entire workflow dialed in here, and even after canceling my Dec 21 auto-renew to stop throwing another $200 into a broken bucket, I explicitly told support my funds are still sitting untouched in my Google Play gift card balance - fix the 20x flag and extend the lost days (or refund to Play balance until fixed) and I will resubscribe the same day. Got the exact same canned template back a few hours later, ignoring everything I wrote.

For a company of Google's scale, having zero working escalation path where a trivial billing-upgrade bug leaves $200/mo customers stranded for weeks is unreal. If anyone else here upgraded from a $1.99 or trial Pro plan to Ultra, check your 5h-vs-weekly delta in `agy usage --json` - curious how many other "20x" accounts are quietly stuck on a fractional tier.
