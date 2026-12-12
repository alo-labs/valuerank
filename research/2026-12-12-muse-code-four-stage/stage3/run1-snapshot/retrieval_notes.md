# Stage 3 retrieval notes (working file — verify against archive/)

## Stage-2 leads re-verified first-hand (2026-12-12)

- developing-today/code#1167 comment 2026-10-27T05:10:21Z (dezren39): High tier, 5h 1% used, weekly 8% used (API exact 8.83%). NO model named, no tokens. Also documents `GET dev.meta.ai/api/portal/teams/{team_id}/subscription-quota` -> weighted used/limit. Archive: gh-devtoday-1167-comments.json. NOTE: comment contains a payment-method fragment (Visa •••• 9545) — do NOT quote that part in report/bibliography; archived raw bytes only.
- jeong-sik/masc PR #54694 (NOT an issue; gh api pulls/54694): muse 1.4.25, model muse-ember-1.0, 2026-11-25. Token tables given. "`muse usage --json` read window 3 %, weekly 1 % before and after." => gauge delta ZERO for ~121,903 input tokens (93851 requests + 28052 reviews). Tier NOT stated in PR body. This is an independent Ember 1.0 observation but with zero measured movement (whole-percent gauge) — does it qualify? Brief wants "gauge percentage moved by a known token count". Zero movement at integer resolution gives only an upper bound; treat as near-miss/bound, flag in critique. Archive: gh-masc-pr54694-api.json/.html.
- luxdotdev/polaris PR #148 (2026-12-09): Everyday plan limits via `muse usage --json`; verified with one real muse-ember-1.1 turn; Tokens list includes muse-ember-1.1. No before/after gauge pair, no token-to-gauge pairing. Archive: gh-polaris-pr148-api.json.
- Simple-With-Us/Usage-Monitor PR #2136 (2026-12-08): live payload 5h 100% remaining (0% used), weekly 64% used (resets 2026-12-14). No model, no work described. Archive: gh-usage-monitor-pr2136-api.json.

## Gap-channel results (2026-12-12, Stage 3)

- Arctic Shift (after 2026-10-13): MuseAgent 16 comments (1 qualitative weekly-bar hit, no numbers); LocalLLaMA 19 (no gauge); opencode "Muse Code" 20 (no gauge); MetaAI + singularity 422 timeouts (not reached). Archives as-*.json.
- GitHub Discussions: muse-code-sdk none; developing-today/code 3 pre-2024 threads. gh issue searches for Ember+weekly/usage: empty. gh code search weekly_weighted_limit: 30 transport/plugin files (fixtures/adapters, already known class) — no new Ember reading.
- JP/CN blogs: Qiita API 20 latest Muse Code items — no plan gauge (one Ember 1.1 free-API news item); Zenn latest-20 (search ignored) — none; note.com search page — no gauge extracted; Juejin API — unrelated; CSDN shell — 0 hits; Zhihu 403.
- YouTube search pages (2 queries): titles concern consumer Muse plans, OpenRouter free Ember 1.1, or Spark — no Muse Code plan-gauge measurement video found. No video description was relied on.
- Trackers: aiusagelimits (2026-12-03 check) states Muse Code weekly size NOT published; repeats 10-50 prompts + 5x/20x/80x only. aiplans.dev home: 0 Muse Code hits.
- Mastodon musecode tag: 24 statuses; newest Muse Code trial post (2026-12-11) has no gauge. V2EX API search 404; homepage 0 Muse hits. DDG 202 challenge (not bypassed). Bing: unrelated results. HN Algolia 27 hits: none with gauge.
- Official re-archived: pricing page (free week + list prices), product page (10-50 prompts, 5x...), Wang fxTwitter JSON (fix 2026-10-12 22:31:38 UTC, Wonder-scoped wording).

- Critique loopback (2026-12-12): r/singularity retry 422; masc tier scan zero hits. No report correction needed.
