---
title: Muse Code usage draining fast? Meta's fixes and resets
id: muse-code-usage-draining-fast-metas-fixes-and-resets
tags:
- plan-allowance-model-evidence-e73309
- muse-code
- part-a-secondary
created: '2026-12-02T15:14:58.568898Z'
updated: '2026-12-02T16:36:00.715702Z'
source: https://limitdigest.com/guides/muse-code-usage-draining-fast/
source_domain: limitdigest.com
fetched_at: '2026-12-02T15:14:58.396234Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'LimitDigest timeline (updated 2026-12-02): Muse Code resets 2026-10-12 (Wang/Douglas,
  Wonder metering bug) and 2026-10-15 (1.4.8); ''No new Meta post on Muse Code usage
  since Oct 16 (checked 2026-12-02)''. Cites X report by bijanbowen: two Wonder Full
  results = 108% of 5-hour and 36% weekly on $50 plan (2026-10-12, Wonder Full, not
  Ember). No Ember-specific metering statement.'
---

*Suggested by [[muse-code-usage-limit-reached-when-it-resets-what-to-do]] — linked guide on Muse Code usage draining and resets*

[Home](https://limitdigest.com/) / [Guides](https://limitdigest.com/guides/) / Muse Code usage draining fast? Meta's fixes and resets
# Muse Code usage draining fast? Meta's fixes and resets
Updated 2026-12-02. From Meta staff posts and Meta's Muse Code docs.
**Quick answer**
Meta fixed the bug that made Muse Code burn through limits on Oct 12, 2026: Alexandr Wang said Muse Wonder and Muse Wonder Full were counting against limits wrongly, and Meta reset everyone's usage once it was fixed. Muse Code 1.4.8 (Oct 14) moved auto-review and background agents to a cheaper model and fixed a bug that sent some Contributor mode users to full-priced models, and Meta reset usage again on Oct 15. If it still drains fast, check that Contributor mode is on and that you aren't defaulting to Wonder Full.
## Timeline: Meta's Muse Code usage fixes and resets  
| When (ET)  | What happened  | Post  |  
| --- | --- | --- |  
| Oct 12, 2:34 PM ET  | Wang confirms a bug in how Muse Wonder and Wonder Full count against Muse Code limits, promises resets  |  
| Oct 12, 5:12 PM ET  | Douglas: fixed, everyone's usage reset as compensation  |  
| Oct 12, 6:31 PM ET  | Wang: fixed, "much lower usage against your limits", Muse Code reset  |  
| Oct 14, 4:25 PM ET  | Muse Code 1.4.8: cheaper model for auto-review and background agents, Contributor mode routing bug fixed  |  
| Oct 15, 2:21 PM ET  | Douglas: everyone's Muse Code usage reset after 1.4.8 (Wang reposted it 20 minutes later)  |  
| Oct 15, 9:54 PM ET  | Douglas: the reset was for Muse Code, not the Muse app  |  
## What we know and what we don't  
| Question  | Answer  |  
| --- | --- |  
| What caused the fast drain on Oct 12?  | A bug in how Muse Wonder and Muse Wonder Full counted against Muse Code limits  |  
| Is it fixed?  | Yes, Meta said so on Oct 12  |  
| Did Meta reset usage?  | Yes, on Oct 12 after the fix and again on Oct 15 after 1.4.8  |  
| Was the Muse app reset too?  | No. Only Muse Code  |  
| Who got the Contributor mode bug?  | "A small number of users" with Contributor mode on, routed to full-priced models  |  
| How much faster did it drain?  | Meta didn't say. One user reported two Wonder Full results using 108% of the 5-hour limit on the $50 plan (reported)  |  
| Any credits beyond the resets?  | None announced  |  
From posts by Meta staff on X, read Oct 23, 2026. No new Meta post on Muse Code usage since Oct 16 (checked 2026-12-02).
## What Meta said about the Muse Code usage bug
> "we are working to resolve a bug in how muse wonder and muse wonder full are counting against usage limits for Muse Code subscribers this is not intended behavior -- we will update everyone once we have fixed it and issue resets"
Alexandr Wang, Meta's chief AI officer, [Oct 12, 2:34 PM ET](https://x.com/alexandr_wang/status/2109714291062620560?utm_source=limitdigest.com) (post 2109714291062620560)
> "If you ran into usage issues earlier today, this has now been fixed. We've reset everyone's usage as compensation. Happy coding!"
Michael Douglas, Muse Code at Meta, [Oct 12, 5:12 PM ET](https://x.com/mjdouglas/status/2109754011452940542?utm_source=limitdigest.com) (post 2109754011452940542)
> "we have identified and fixed the issue that was causing the unusually fast quota usage for muse wonder and muse wonder full. you will now see much lower usage against your limits. also, as promised, now that we've fixed the issue... muse code reset!!"
Alexandr Wang, [Oct 12, 6:31 PM ET](https://x.com/alexandr_wang/status/2109774017574113780?utm_source=limitdigest.com) (post 2109774017574113780)
> "Muse Code 1.4.8 is out and is focused on token efficiency. - Auto-review and background agents now use a cheaper model when available, and long auto-reviews stop sooner instead of burning tokens. - We've fixed a bug that routed a small number of users who had enabled contributor mode to the full-priced models."
Michael Douglas, [Oct 14, 4:25 PM ET](https://x.com/mjdouglas/status/2110466975474319865?utm_source=limitdigest.com) (post 2110466975474319865)
One heavy user, posting on Oct 12, said two Muse Wonder Full results on the $50 plan used "108% of the 5 hour limit and 36% of the weekly limit" ([post](https://x.com/bijanbowen/status/2109703001157906445?utm_source=limitdigest.com)). That is one report, not a Meta number, but it shows the scale people saw before the fix.
## Why Muse Code can still drain fast after the fix
  * **Contributor mode is off.** Meta says Contributor mode gives "more usage from your plan" in exchange for training on your content ([Muse Code subscriptions](https://dev.meta.ai/docs/muse-code/subscriptions?utm_source=limitdigest.com&utm_medium=referral&utm_campaign=guide&utm_content=muse-code)). It is on by default, but it saves per computer, and headless `muse exec` runs can start with it off. Check with `/settings`.
  * **You're on Muse Wonder Full.** It is the higher-capability variant on Power Usage and Maximum Usage. Meta doesn't publish how much faster it counts, but the Oct 12 bug and most complaints involved Wonder and Wonder Full.
  * **An old CLI.** The 1.4.8 savings (cheaper model for auto-review and background agents, shorter auto-reviews) only apply if you've updated.
  * **Long sessions.** `/compact` swaps history for a summary and `/new` starts fresh, so long threads stop resending everything.
  * **A stray API key.** If META_API_KEY is set, Muse Code bills that key pay-as-you-go ahead of your plan. That isn't drain, but it can look like your plan isn't being used.


## Out of Muse Code usage?
Meta gives two options: upgrade (type `/upgrade`, applies right away with a prorated charge) or wait for the limit to refresh. High Usage is $15, Power $50 and Maximum $200 a month (Meta, checked 2026-12-02). On Maximum, waiting is the only option. [Muse Code usage limit reached](https://limitdigest.com/guides/muse-code-usage-limit-reached/) covers each step.
## Will Meta reset Muse Code again?
Meta hasn't promised another one. The latest was on Oct 15, 2:21 PM ET ([post](https://x.com/mjdouglas/status/2110798276932853945?utm_source=limitdigest.com)). Both October resets followed a fix, so a new bug fix is the likeliest trigger (our read). New resets land on the [live resets page](https://limitdigest.com/resets/) within the hour.
## Sources
  * [Alexandr Wang (@alexandr_wang) on X, Oct 12, 2026, post 2109714291062620560](https://x.com/alexandr_wang/status/2109714291062620560?utm_source=limitdigest.com)
  * [Michael Douglas (@mjdouglas) on X, Oct 12, 2026, post 2109754011452940542](https://x.com/mjdouglas/status/2109754011452940542?utm_source=limitdigest.com)
  * [Alexandr Wang (@alexandr_wang) on X, Oct 12, 2026, post 2109774017574113780](https://x.com/alexandr_wang/status/2109774017574113780?utm_source=limitdigest.com)
  * [Michael Douglas (@mjdouglas) on X, Oct 14, 2026, post 2110466975474319865](https://x.com/mjdouglas/status/2110466975474319865?utm_source=limitdigest.com)
  * [Michael Douglas (@mjdouglas) on X, Oct 15, 2026, post 2110798276932853945](https://x.com/mjdouglas/status/2110798276932853945?utm_source=limitdigest.com)
  * [Michael Douglas (@mjdouglas) on X, Oct 15, 2026, post 2110912146725130683](https://x.com/mjdouglas/status/2110912146725130683?utm_source=limitdigest.com)
  * [Meta docs: Muse Code subscriptions (plans, Contributor mode, upgrade or wait)](https://dev.meta.ai/docs/muse-code/subscriptions?utm_source=limitdigest.com&utm_medium=referral&utm_campaign=guide&utm_content=muse-code)
  * [Meta docs: Muse Code interactive sessions (/compact, /new)](https://dev.meta.ai/docs/muse-code/interactive?utm_source=limitdigest.com&utm_medium=referral&utm_campaign=guide&utm_content=muse-code)
  * [Meta docs: Muse Code authentication and billing (META_API_KEY)](https://dev.meta.ai/docs/muse-code/auth?utm_source=limitdigest.com&utm_medium=referral&utm_campaign=guide&utm_content=muse-code)
  * [Meta: Muse Code plans and pricing](https://dev.meta.ai/products/muse-code?utm_source=limitdigest.com&utm_medium=referral&utm_campaign=guide&utm_content=muse-code)


## FAQ
Why is my Muse Code usage draining so fast?
On Oct 12, 2026 it was a bug in how Muse Wonder and Muse Wonder Full counted against limits, which Meta fixed the same day. If it still drains, check Contributor mode, your model choice and that you're on Muse Code 1.4.8 or later.
Did Meta reset Muse Code usage?
Yes, twice in October: on Oct 12 after the Muse Wonder fix and on Oct 15 after the 1.4.8 update.
Was the Meta Muse app reset too?
No. Michael Douglas of the Muse Code team said Meta reset Muse Code, not Muse.
Does Contributor mode give more Muse Code usage?
Yes. Meta says Contributor mode gives you more usage from your plan in exchange for letting Meta train on your content. It's on by default.
What did Muse Code 1.4.8 change?
Auto-review and background agents use a cheaper model when available, long auto-reviews stop sooner, and a bug that sent some Contributor mode users to full-priced models is fixed.
Can I buy extra Muse Code usage?
Meta lists no top-ups. You can upgrade your plan or use a separate Meta Model API key billed pay-as-you-go.
## Related
  * [Muse Ember vs Claude Haiku 5.5: API price and quality](https://limitdigest.com/compare/models/muse-ember-1-0-vs-claude-haiku-5-5/)
  * [Muse Code usage limit reached? What to do](https://limitdigest.com/guides/muse-code-usage-limit-reached/)
  * [Meta Muse Code limits explained](https://limitdigest.com/guides/muse-code-limits-explained/)
  * [Meta Muse Code plans and prices](https://limitdigest.com/tools/muse-code/)
  * [Live AI limit resets](https://limitdigest.com/resets/)
  * [Is Meta Muse worth it?](https://limitdigest.com/guides/is-meta-muse-worth-it/)
  * [Claude Code usage draining fast?](https://limitdigest.com/guides/claude-code-usage-draining-fast/)


## More guides
  * [Codex usage draining fast? 40,000 accounts had the wrong plan limits](https://limitdigest.com/guides/codex-usage-draining-fast-wrong-plan-limits/)
  * [Meta Muse limits explained](https://limitdigest.com/guides/muse-limits-explained/)
  * [Claude Code limits explained](https://limitdigest.com/guides/claude-code-limits-explained/)
  * [Claude Code weekly limit: how it works on Pro, Max and Ultra](https://limitdigest.com/guides/claude-code-weekly-limit/)
  * [MAI Code 2 in GitHub Copilot: price, plans and credits](https://limitdigest.com/guides/mai-code-2-github-copilot/)
  * [Claude Fable 5.2 in Claude Code: limits and cost](https://limitdigest.com/guides/claude-fable-5-2-claude-code/)


Not sure a plan beats the API for you? Try the [plan vs API cost calculator](https://limitdigest.com/models/plan-vs-api/).
