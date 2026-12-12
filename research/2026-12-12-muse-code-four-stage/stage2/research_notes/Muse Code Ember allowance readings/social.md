# Muse Code Ember allowance readings: social and forum sweep

Lane: social, forums, blogs, and GitHub issues (used as forum-type sources). Sweep date: 2026-12-12 UTC. Archive: `stage2/archive/`. URLs: `stage2/MANIFEST.tsv`. Failed requests: `stage2/not-reached.tsv`.

## Result

**No qualifying reading.** No post, thread, blog or newsletter outside slopsubs (b41e13f9 and PR #84, excluded per brief) gives an Ember gauge percentage with the tokens or list cost that moved it, on a Muse Code tier, dated 2026-10-02 or later.

None of the blog or newsletter pages archived measures Ember usage on a Muse Code plan. Ember 1.0 has no reading in these channels beyond slopsubs PR #84.

## Closest readings (none qualifies)

| Date (UTC) | Source | Exact quote | Tier | Model | Why it fails |
|---|---|---|---|---|---|
| 2026-10-12 18:05 | HN 50060321, sergiotapia | "I blew through 14% weekly usage"; pasted UI: "Current 52% used … Weekly 17% used" | Everyday $5 | not named | Prose (14%) and UI (17%) conflict, unresolved. No tokens or $. Flag: pre-fix or unknown. |
| 2026-10-12 20:23 | HN 50062474, hugh4life | "Two somewhat small prompts with Muse Wonder Max-contributor used 4% of my weekly quota" | High $15 ("I'm on the $15 plan") | Muse Wonder (Spark 1.3 also named) | Not Ember. No tokens. Flag: pre-fix or unknown. |
| 2026-10-09 02:42 | Reddit perrh0e, r/LLM | "Burned 15B tokens in 18 days with plenty of quota to spare on the $50 plan" | Power $50 | muse-spark-1.3-contributor | Not Ember. No gauge %. Pre-fix. |
| 2026-10-12 11:31 | GitHub muse-code-sdk#102, SomaShoin | Row: "MSP client, muse-spark-1.3-contributor, serve, no flag, settings.json on": 50.5M input tokens, 5h window 0 → 66% | High (per issue) | Spark 1.3 | Not Ember. Flag: pre-fix or unknown. Method is useful: integer % from the web Usage page, tokens summed from session.jsonl. |
| 2026-10-19 10:05 | GitHub muse-code-sdk#110 | "Usage was approximately 1% of the current window and less than 1% weekly" | Power (Wonder Full) | muse-wonder-full-1.0 | Not Ember. No work described. |
| 2026-11-21 06:49 | GitHub dceoy/agsrv#13 | CLI output: "Tier: Muse Code Everyday Usage … Weekly: 27% used, resets in 1d 17h" | Everyday | not named (muse 1.4.24) | No work or model described. |
| 2026-11-05 00:12 | HN 50373256, 0xcoffee | "It has a 5 hour usage limit, and if using the wonder model, you basically only get 1 or 2 prompts" | Everyday $5 | Wonder | No % and no tokens. |

**Metadata for the closest readings** (URL; client; contributor mode; effort; "not stated" where the source is silent):
- HN 50060321: https://news.ycombinator.com/item?id=50060321. Client, contributor and effort not stated.
- HN 50062474: https://news.ycombinator.com/item?id=50062474. Labels "Max-contributor" (Spark 1.3 and Wonder). Client not stated.
- Reddit perrh0e: https://www.reddit.com/r/LLM/comments/1x12xfk/claude_is_too_expensive_for_me_is_there_a_more/perrh0e/. Contributor model at xhigh. Client not stated.
- GitHub #102: https://github.com/meta-models/muse-code-sdk/issues/102. Client 1.4.6; contributor set on or off per row; High plan. Effort not stated.
- GitHub #110: https://github.com/meta-models/muse-code-sdk/issues/110. CLI macOS 1.4.10; Power; Wonder Full. Effort not stated.
- GitHub agsrv #13: https://github.com/dceoy/agsrv/issues/13. Client muse 1.4.24. Model and effort not stated.
- HN 50373256: https://news.ycombinator.com/item?id=50373256. Client, contributor and effort not stated.

**Other non-qualifying items:**
- HN 50063019 (hugh4life, 2026-10-12 21:01): "$15 Muse Code sub with Muse Spark 1.3 gets you around $1500 worth of usage." Value claim, no gauge.
- HN 50059995 (freakynit, 2026-10-12 17:43): "90% of my work has shifted away from codex." Work share, not a gauge.
- HN 50285041 (nikolay, 2026-10-29): "$50/mo Muse Code Wonder Full seems like it can go own forever." Qualitative.
- Reddit pe0ju3g (r/MetaAI, 2026-10-05): "Muse usage is generous af … I've never hit my weekly limit." Tier and model not stated.
- Reddit pevq9so (r/developersIndia, 2026-10-09): "almost 10times more usage than codex claude 20k subscriptions." Comparison, price given only as "5k" (no currency stated), no gauge.
- Reddit pexhrlv (r/kimi, 2026-10-09): "You get $60 worth of muse usage on $10 plan on opencode." OpenCode Go, not Muse Code.
- Reddit 1wwlcbc (r/MetaAI, 2026-10-03): Everyday subscriber's CLI authentication loop. No gauge.
- Reddit 19txihf57mz7l (r/opencode, 2026-12-10): OpenCode Go table, "Muse Ember 1.1 Free … $0.00". OpenCode Go, not Muse Code.
- Reddit 19u0b9v57hd29 (r/opencode, 2026-12-12): "They haven't released the usage allowance." Qualitative.
- GitHub getpaseo/paseo#6161 (2026-10-05): "5-hour 100% left, Weekly 99% left" on muse-spark-1.3-contributor. Not Ember.
- GitHub pingdotgg/t3code#47090 (2026-12-01): session bars "Muse Code 99%", "89%", "91%", pooled "93% left". Linked-environment bug report. No tier, model or work.
- GitHub critchie18/agent-hub#165 (2026-12-05): "Muse weekly is 69%" in a routing config. No tier, no Ember.
- GitHub kunchenguid/quota-axi#414 (2026-12-07): a Muse Code Power Usage dashboard showing "0% week" ("exhausted now"). No model, work or tokens.
- Mastodon post (fedibird, 2026-12-11): tried Muse Code 1.4.28 and unsubscribed after one day ("一天就退訂了"). No gauge.

**Consumer Muse, not Muse Code (excluded):**
- Qiita mirevo_ai a9fac46f1ed4c07c9a2c (2026-11-04) and e0ef86566780248f9040 (2026-11-29): the 100M-tokens-per-week meter. a9fac: "Muse の無料枠は週1億トークンです" (the free consumer Muse tier). Neither mentions Muse Code or Ember.
- ToolColumn consumer tiers: Power $20 ("500 million Muse tokens a week") and Maximum $100 ("3 billion tokens a week"). Not Muse Code.
- Qiita mamono210 bd84212b79481e931b41 (2026-12-10): "無料プラン" with "0% 使用済み" (consumer usage screen).
- gska blog (2026-11-03): consumer Muse, 4% used across video and image jobs ("消費したのはたったの4%でした"). The post has an invite code, which is not recorded here.
- Two consumer-Muse blog pages (itmemo and westeria; both undated in the archive): 0 Muse Code or Ember mentions. Consumer plans only.

**Per-task measures, not plan gauges:**
- Qiita mirevo_ai a1bf942f8c00194c694a (2026-12-10; https://qiita.com/mirevo_ai/items/a1bf942f8c00194c694a): Ember 1.1 per-task tokens. "算術タスクでは completion 50,672 のうち 49,895（98.5%）が推論" (in the arithmetic task, 98.5% of completion tokens were reasoning). Measured on the OpenRouter free route, because api.meta.ai was blocked on the author's network.
- stet.sh (2026-12-10): "Ember 1.1 max scored 54 vs 60 for Opus 5 on 24 merged changes … at $0.07 a task." No plan, gauge or contributor mode.

## Tier limits (no Ember gauge)

- Meta, Muse Code product page (https://dev.meta.ai/products/muse-code; captured 2026-12-12). Everyday Usage $5/mo: "Send 10-50 prompts every 5 hours, including image and video uploads." High Usage $15/mo: "5x more usage than the Everyday Usage plan." Power Usage $50/mo: "20x more usage than the Everyday Usage plan." Maximum Usage $200/mo: "80x more usage than the Everyday Usage plan." No weekly figure. The price table lists muse-ember-1.0 and muse-ember-1.1, with no Ember contributor row.
- ToolColumn (https://www.toolcolumn.com/learn/meta-muse-usage-limits-by-plan; dateModified 2026-12-05; third party): same tiers and multipliers. FAQ: "Muse Code subscriptions default to Contributor mode, which gives more usage in exchange for letting Meta train on your content. Turning it off reduces the effective allowance."
- Enjoy (https://enjoy.dev/blog/muse-code-usage-limit; 2026-11-12; vendor-affiliated, "Enjoy is our product"): "Muse Code tracks a weekly allowance too, which Meta doesn’t size." "Meta lists no top-ups."
- Qiita sakutto-panda a149a8264339f2aa3ab2 (2026-11-14): contributor mode is on by default for subscriptions.

For synthesis: use Meta's page for tier multipliers. ToolColumn and Enjoy repeat them. Do not use the consumer Muse figures (100M, 500M or 3B per week) for Muse Code.

## Coverage and gaps

- **Ember 1.0:** no reading in these channels beyond slopsubs PR #84. Bluesky searchPosts returned 403 on 7 logged queries. DDG HTML returned 202 on 17 logged requests. Reddit search returned 403.
- **PullPush (Reddit):** the Muse Code index's last item is 2026-10-13 11:17 UTC. Empty results after that date are coverage gaps, not evidence of no posts. "Muse Ember" returned nothing for 2026-10-02 to 10-14. The bare "Ember" comment scan stopped at page 7, covering 2026-10-02 00:00–09:45 UTC only (700 items). Ember submissions: one page of 50 (2026-10-02 00:39–09:56). Treat the rest of the window as unread.
- **Arctic Shift (Reddit):** unscoped body and query searches returned HTTP 400. Subreddit-scoped requests: 24 logged. Six succeeded and were archived (MetaAI ×2, MuseAgent, opencode, vibecoding); MuseCode333 returned no items. Eighteen failed: HTTP 422 on 8, HTTP 429 (rate limit) on 10. The r/opencode "Ember" search returned only the newest 100 items (2026-12-09 to 12-12).
- **HN (Algolia):** "Muse Code" comments from 2026-10-02: 1,081 hits, all scanned by regex (the newest 1,000, plus 81 from 2026-10-02 to 10-08). "Ember" comments: 7,070 hits, of which only the newest 1,000 (2026-12-03 onward) were scanned.
- **Mastodon (mastodon.social):** search queries for "Muse Code", "Ember 1.1" and "muse usage" returned no statuses (resolve=false). Tag timelines for musecode, ember, ember11 and museember were archived. The museember tag holds 9 Muse-mentioning posts with no gauge. The one archived Muse Code post I read (fedibird, 2026-12-11) has no gauge. Lemmy (programming.dev, lemmy.ml, lemmy.world): 0 posts and 0 comments.
- **Bing:** 16 pages archived (10 site-restricted, 6 open-web). The first headings repeat across queries ("Muse — Your Personal AI Agent from Meta", "Sign In | Muse"), and one page is an unrelated Neopets page. My link extraction failed, so this is not a full check. Not used as evidence.
- **Brave:** 2 result pages, used only to locate ToolColumn and Enjoy.
- **Other archived pages with no Muse Code or Ember gauge:** dev.to "Muse as brain" article (0 Muse Code or Ember mentions); Substack HTML search (no result titles extracted).
- **Zenn:** the /api/articles search parameter appeared to be ignored (two variants returned the same 50 articles). /api/search returned 400. The 50-article list has no gauge reading.
- **Mojeek and Lobsters:** One Mojeek request returned 403. Four archived Mojeek pages (soc-mojeek-01 to -04) and three archived Lobsters pages (lobsters-search-musecode.html, soc-lobsters-01, -02) contain captcha or challenge markers. Neither was reached.
- **Other logged failures:** linux.do 403 (earlier check, not in the logs); Zhihu, NodeSeek, Medium, Reddit search 403; Qiita tag musecode 404; dev.to 404; Substack search 404; infosec.exchange tag 422; zenn.dev 400 (4); dev.meta.ai 404 (5); ai.meta.com 400; npm registry 404; Codeberg 429; PullPush 3 requests with no HTTP status; muse.meta.com and status.meta.com with no HTTP status.
- **Timing flag:** HN 50060321 and 50062474 (18:05Z and 20:23Z on 2026-10-12) and GitHub #102 (2026-10-12 11:31Z) may fall before or after Meta's metering fix on the evening of 2026-10-12. The fix time and timezone were not found in the archived sources checked, so they stay flagged. Reddit perrh0e (2026-10-09) is pre-fix.
- **Free window (inference):** Qiita a1bf942 reports Meta's free Ember 1.1 API window through 2026-12-15 23:59 PT. Readings from that window may reflect free API use, not plan gauge use.
- **Archive:** `pp-ember-s-p01.json` is truncated and unparseable. The size-50 re-fetch parses. None of the 76 items salvaged from the truncated file mention both Muse and Ember.
