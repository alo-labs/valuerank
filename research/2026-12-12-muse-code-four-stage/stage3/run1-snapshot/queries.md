# Stage 3 queries log

Every search query / probe URL used in this run, with outcome. Archiving via arch.sh writes MANUAL manifest + not-reached automatically; this file is the human-readable query log.

| # | Date UTC | Channel | Query / URL | Outcome |
|---|---|---|---|---|
| 0 | 2026-12-12T17:28Z | probe | `command -v search` (search-cli availability) | NOT installed; curl/gh fallback adopted, recorded in run_manifest.json |
| 1 | 2026-12-12T17:30Z | gh | gh issue view developing-today/code#1167 (+comments) — Stage 2 open lead | (result below in retrieval notes) |
| 2 | 2026-12-12T17:30Z | gh | gh issue view jeong-sik/masc#54694 — Stage 2 open lead | (result below) |
| 3 | 2026-12-12T17:30Z | gh | gh pr view luxdotdev/polaris#148 — Stage 2 open lead | (result below) |
| 4 | 2026-12-12T17:30Z | gh | gh pr view Simple-With-Us/Usage-Monitor#2136 — Stage 2 open lead | (result below) |
| 5 | 2026-12-12T17:31Z | gh api | repos/developing-today/code/issues/1301,3347 comments (grep ember/weighted) | no Ember model mention found in sampled comments (see retrieval_notes.md) |
| 6 | 2026-12-12T17:31Z | curl via arch.sh | api.github.com/repos/jeong-sik/masc/pulls/54694 ; github.com/jeong-sik/masc/pull/54694 ; api.github.com/repos/developing-today/code/issues/1167/comments ; api.github.com/repos/luxdotdev/polaris/pulls/148 ; api.github.com/repos/Simple-With-Us/Usage-Monitor/pulls/2136 | all 200, archived (see MANIFEST.tsv) |
| 7 | 2026-12-12T17:33Z | gh search issues | "muse-ember weekly" created>=2026-10-02; "\"muse usage\" ember"; "muse-ember-1.1 usage"; "muse-ember-1.0 weekly" | 0-2 hits, none a gauge reading (see retrieval_notes.md updates) |
| 8 | 2026-12-12T17:33Z | gh api graphql | Discussions muse-code-sdk (first 20); developing-today/code (first 20) | muse-code-sdk: none; developing-today/code: 3 old (2023) test/dashboard threads, irrelevant |
| 9 | 2026-12-12T17:33Z | gh search code | weekly_weighted_limit | (see output; fixtures only expected — verify) |
| 10 | 2026-12-12T17:31Z | Arctic Shift comments | subreddit=MuseAgent body=Ember after=2026-10-13 limit=20 | 200 (16 items); 1 gauge-adjacent qualitative hit (Wren-Assistant, no numbers). Re-probe via arch.sh got 422 timeout (logged) |
| 11 | 2026-12-12T17:31Z | Arctic Shift comments | subreddit=LocalLLaMA body=Ember after=2026-10-13 limit=20 | 200 (19 items); no Muse Code gauge reading |
| 12 | 2026-12-12T17:32Z | Arctic Shift comments | subreddit=MetaAI body=Ember after=2026-10-13; subreddit=opencode body="Muse Code" after=2026-10-13; subreddit=singularity body=Ember after=2026-10-13 (spaced ~10s) | MetaAI 422 timeout (not reached); opencode 200 archived; singularity 422 timeout (not reached) |
| 13 | 2026-12-12T17:30Z | curl via arch.sh | api.github.com/search/code?q=weekly_weighted_limit (unauthenticated) | 401 FAIL (not reached; gh search code used instead) |
| 14 | 2026-12-12T17:33Z | arch.sh trackers/blogs | aiusagelimits.com/ ; aiplans.dev/ ; aiusagelimits.com/meta-muse-usage-limits/ (after /muse-code/ and /meta-muse/ 404s) | home+meta page 200; no Ember gauge (see notes) |
| 15 | 2026-12-12T17:33Z | arch.sh JP/CN | qiita.com/api/v2/items?query=Muse+Code ; zenn.dev/api/articles (latest 20, search param ignored per Stage 2) ; note.com/search?q=Muse+Code ; so.csdn.net search ; api.juejin.cn search ; zhihu.com/search | Qiita/Zenn/note/Juejin 200, no gauge reading; CSDN shell page (0 hits); Zhihu 403 not reached |
| 16 | 2026-12-12T17:33Z | arch.sh video/social | youtube.com/results Muse Code Ember weekly limit (x2 queries) ; mastodon.social tag musecode ; v2ex.com/ (API search 404) ; html.duckduckgo.com (202 challenge, not bypassed) ; bing.com/search | YouTube titles = consumer/OpenRouter/free routes, no plan-gauge video; Mastodon 24 statuses, none qualifying; Bing results unrelated |
| 17 | 2026-12-12T17:34Z | arch.sh official | dev.meta.ai/docs/pricing-rate-limits ; dev.meta.ai/products/muse-code ; api.fxtwitter.com/alexandr_wang/status/2109774017574113780 | all 200; flags/prices verified verbatim |
| 18 | 2026-12-12T17:34Z | gh search code + HN Algolia | "muse-ember usedPercent" (0 hits); HN Algolia "Muse Code Ember" comments since 2026-10-02 (27 hits) | no gauge reading in either |
| 19 | 2026-12-12T17:36Z | Arctic Shift comments (critique loopback) | subreddit=singularity body=Ember after=2026-10-13 (retry, spaced) | 422 timeout again (not reached) |
| 20 | 2026-12-12T17:36Z | gh api (critique loopback) | jeong-sik/masc PR #54694 body + comments tier-string scan | 0 hits for tier names/tier/subscription in body; comments contain no Ember/tier statement. Verdict unchanged |
