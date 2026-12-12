# Stage 4 queries log
| # | Date UTC | Channel | Query / URL | Outcome |
| 1 | 2026-12-12T18:24Z | gh issues/code | "muse usage --json", weekly_weighted_limit, muse-ember weekly, CodexBar muse | found headroom/agent-dashboard/orca/paseo/minibar/openbot artefacts; no Ember gauge |
| 2 | 2026-12-12T18:26Z | Bluesky API | public.api.bsky.app searchPosts Muse Code Ember (x2) | 403 not reached |
| 3 | 2026-12-12T18:26Z | Mastodon | mastodon.social tag musecode timeline | 200, 24 statuses, no gauge reading |
| 4 | 2026-12-12T18:26Z | Lobsters | lobste.rs/search?q=muse+code+ember | 200, no Ember hit |
| 5 | 2026-12-12T18:28Z | YouTube | results Muse Code Ember weekly limit; Muse Code usage weekly | 200 x2, consumer/free-route titles only |
| 6 | 2026-12-12T18:28Z | JP/CN/KR | Qiita API, Juejin search, Velog search, note search probe | 200, no gauge reading |
| 7 | 2026-12-12T18:29Z | trackers | aiusagelimits meta page, aiplans.dev, wokey.ai | 200, no Ember gauge; weekly size not published |
| 8 | 2026-12-12T18:30Z | X mirror | fxTwitter Wang 2109774017574113780 | 200, metering-fix flag re-verified |
| 9 | 2026-12-12T18:30Z | Arctic (other sub) | r/ClaudeAI comments body=Ember | 422 timeout, not reached; excluded 5 subs not queried |
| 10 | 2026-12-12T18:31Z | GitHub deep | orca PR38907/59160, minibar96, openbot10280 bodies | gauge shapes confirmed, no Ember pairing |
| 11 | 18:47Z | GitHub search API (unauth) | muse usage / muse usage --json / Ember 1.1 weekly / weekly_weighted_limit / muse code limit usage (created>2026-10-02); repo search muse usage monitor, muse code usage | see archive gh-search-*.json; logged in stage4 queries.md after tally |
| 11 | 2026-12-12T18:46Z | Bluesky AppView | public.api.bsky.app searchPosts (q="Muse Code", q="Ember 1.1" muse) | 403 x2, not reached; api.bsky.app/xrpc searchPosts musecode usage 200, 1 post, unrelated |
| 12 | 2026-12-12T18:47Z | HN Algolia | hn.algolia.com search "Muse Code", "muse usage", "Ember 1.1" | 200; 0 + 0 + 12 hits; Ember hits are model-launch news, no gauge |
| 13 | 2026-12-12T18:48Z | Mastodon tag | mas.to, fosstodon.org tag/musecode (hachyderm 422) | 200 x2 (45 statuses), no usage reading; hachyderm 422 not reached |
| 14 | 2026-12-12T18:48Z | npm | registry search "muse code usage" | 200, 20 packages, SDKs only, no gauge |
| 15 | 2026-12-12T18:49Z | Lobsters | lobste.rs/search "muse code" usage | 200, 0 Muse Code hits |
| 16 | 2026-12-12T18:50Z | GitHub search (7 queries) | "muse usage", "muse usage --json", "Ember 1.1" weekly, weekly_weighted_limit, muse code limit, repo search | 200 x7; 181 unique items; 42 Ember+Muse items >=2026-10-02, 6 PR bodies read; see gh-*.json |
| 17 | 2026-12-12T18:53Z | X mirror | api.fxtwitter.com/status for 16 X ids from archive | 15 OK, 1 404 (2100438258325037118) |
| 18 | 2026-12-12T18:56Z | YouTube | watch pages for 3 ids in archive | 3 OK; Unity Muse Code video (5iOIck1AWAg) has no gauge; captions endpoint 200 empty, not reached |
| 19 | 2026-12-12T18:57Z | Threads | threads.com/@inn.chu/post/DgywQm5k4ML | 200 page, no Ember reading |

## Attempt 3 (Haiku Max rerun, 2026-12-12 19:57Z onward), widening pass

| # | UTC | Channel | Query / URL | Result |
|---|---|---|---|---|
| 20 | 19:57Z | Bluesky AppView | searchPosts q="Muse Ember", limit 25 | 403 BunnyCDN edge block (HTML). Logged in not-reached.tsv; not retried, no bypass |
| 21 | 19:57Z | HN Algolia | comments for "muse ember" (50 hitsPerPage) | 200, 13 hits, archived as hn-algolia-muse-ember-comments-2026-12-12. No Ember gauge reading (6 %-matches are unrelated) |
| 22 | 19:59Z | GitHub search (issues) | "muse usage --json" + ember, created after 2026-10-01 | 200, 27 items, archived. Screened: Orca (feature proposing Muse Ember as a probe model), masc sibling PR (same account), usaturn and harness-relay (config notes). No new reading |
| 23 | 20:00Z | GitHub search (issues) | "muse-ember" weekly usedPercent | 200, 2 items. agent-hub (CLI note, no Ember %) and lifecycle-platform (test-pass table, not gauge). Not readings |
| 24 | 2026-12-12T20:23Z | Qiita API (mirevo_ai 3rd, lead from Bluesky post) | qiita.com/api/v2/items/a1bf942f8c00194c694a + page | see MANIFEST |
| 25 | 2026-12-12T20:27Z | X mirror | fxtwitter 2109668574147035426 (synthwavedd, quoted by archived pages) and 2130793015321215148 (OfficialLoganK) | see MANIFEST |
| 26 | 2026-12-12T20:28Z | Bluesky (api.bsky.app searchPosts) | q="muse code limit"; q="ember 1.1 weekly" | see MANIFEST |
| 27 | 2026-12-12T20:28Z | Zenn API | zenn.dev/api/articles?q=Muse Code | see MANIFEST |
| 28 | 2026-12-12T20:33Z | usage-tracker (lead from Bluesky limitdigest post) | limitdigest.com home | see MANIFEST |
| 29 | 2026-12-12T20:33Z | Bluesky (api.bsky.app) | q="muse code weekly"; q="muse code 5-hour" | see MANIFEST |
| 30 | 2026-12-12T20:34Z | YouTube watch pages (8 Muse Ember/usage videos from search pages) | youtube.com/watch?v= ids 5jiZxgHM2Og b-pE_4ATROw H1PjFvy7-P4 B4zOmq-G-dI yMYiPoe8d0M tqb2H9QI0DE PE72wi1wYec BvGf85P6OWQ | see MANIFEST |
| 31 | 2026-12-12T20:31Z | Meta primary (step-8 gap cc-2) | dev.meta.ai/docs/pricing-rate-limits (linked from a YouTube description) | see MANIFEST or not-reached |
| 32 | 2026-12-12T20:27Z | GitHub commits search (unauth) | "muse usage --json" commits | see MANIFEST |
| 33 | 2026-12-12T20:27Z | GitHub issues search (unauth) | muse-ember usage created>2026-10-02 | see MANIFEST |
