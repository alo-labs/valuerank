# Ember 1.1 and Ember 1.0 measured allowance on Muse Code: is there a second independent observer?

## 1. Question and Qualifying Test

The question asks what measured usage allowance Ember 1.1 (or, failing that, Ember 1.0) gets on each Muse Code subscription tier (Everyday $5, High $15, Power $50, Maximum $200), and whether a second independent observer reports a measured Muse Code plan reading for either model. The qualifying test has four parts, and every reading must clear all four. The observer must be a separate account with a separate measurement, not NavHur/slopsubs and not a repeat of that measurement. The reading must be a weekly or five-hour gauge percentage that moved by a known token count or a known list-price cost. The date must be 2026-10-02 or later. Readings from before Meta's metering fix (2026-10-12 22:31 UTC) and from Meta's free Ember 1.1 API week (2026-12-08 to 2026-12-15) must be flagged.

Under this test, the answer is no. Stage 4 found no second independent observer. The only measured Ember 1.1 weekly movement remains the NavHur/slopsubs reading, which is one account, one Everyday tier, inside the free week. Absolute allowance figures exist for High, but they are in weighted units with no model and no token count, so they do not convert to Ember tokens. The tier multiples (5x, 20x, 80x) are published ratios, and any figure derived from them is scaled and does not count as an observer.

Two rules govern the arithmetic. Five-hour readings never convert to weekly or monthly. Weekly converts to monthly at 52/12. Ember list prices used for conversion are Ember 1.0 at $0.10 input, $0.004 cached and $0.50 output per 1M tokens (above 200K input, $0.30, $0.012 and $1.50), and Ember 1.1 at $0.07, $0.002 and $0.35 per 1M tokens. Meta's pricing page confirms these rates for muse-ember-1.1 and muse-ember-1.0 in Standard mode.

## 2. Baseline: Stage 1-3 Readings (Not New)

Stage 1 recorded the NavHur/slopsubs readings. The Ember 1.1 weekly reading (A1) is 35% to 63% of the weekly gauge across 44 review sessions on 2026-12-08 at Everyday, costing $1.79 at list price, which gives $6.40 a week. The Ember 1.0 five-hour reading (A2) is 3% of the five-hour window for about $0.04 across 10 runs, or about $1.35 per window. These are restated here as the baseline, not as Stage 4 findings.

Stage 2 and Stage 3 found no second observer. Stage 3 searched the developing-today/code issues (#1167 and #1301), which give High weighted-unit allowances of 100e9 per five hours and 300e9 per week, with no model attached. It also checked jeong-sik/masc#54694, which reports Ember 1.0 with no gauge movement at about $0.006, and polaris#148 and Usage-Monitor#2136. None of those is a second Ember reading that qualifies.

## 3. Stage 4 Search: Channels and Volume

Stage 4 widened the search across channels the earlier stages covered thinly. Bluesky was queried through the public AppView (api.bsky.app searchPosts, which returned 200 for the Muse queries after the public.api host returned 403 at the edge). The searches returned 7 to 12 posts per query. X posts were read by id through the fxtwitter mirror (16 ids, 15 ok, 1 404). YouTube was searched and 8 watch pages were read, with caption tracks empty headlessly. GitHub was searched for commits and issues that paste muse usage output, with the code-search endpoint returning 401 without auth. Qiita, Zenn, Lobsters, Mastodon, Hacker News, npm, Threads and three usage trackers were also checked. Arctic Shift was queried only for r/ClaudeAI, because the coordinator excluded the other five subreddits. Every relied-on page is archived with its SHA-256 in MANIFEST.tsv, and every unreachable URL is logged in not-reached.tsv.

## 4. Every Ember Reading Found or Re-verified

The table lists every Ember reading in the corpus, including the re-verified baseline, with its observer, tier, model, gauge and window, tokens or cost, and flags.

| Date | Observer | Tier | Model | Gauge and window | Tokens or cost | Flags | Archive |
|---|---|---|---|---|---|---|---|
| 2026-12-08 | NavHur/slopsubs (A1, baseline) | Everyday $5 | Ember 1.1 | weekly 35% to 63% | 44 sessions, $1.79 list | free week, single account, not new | gh-pr-slopsubs-172.json |
| 2026-11-16 | NavHur/slopsubs (A2, baseline) | Everyday $5 | Ember 1.0 | five-hour 3% | 10 runs, about $0.04 | single account, not new | gh-pr-slopsubs-172.json |
| 2026-11-25 | jeong-sik/masc#54694 (Stage 3) | unknown | Ember 1.0 | window 3%, weekly 1%, no movement before and after | about $0.006 | below one-point resolution | stage3 research_report.md |
| 2026-12-09 | Qiita mirevo_ai (Stage 4) | not stated | Ember 1.1 | none | token counts only, $0 (OpenRouter free route) | no plan gauge, different route | qiita-api-mirevo-a1bf942f8c00194c694a |

Stage 4 adds one reading that is a real observer and a real Ember measurement but does not qualify: the mirevo_ai Qiita article. It measures Ember 1.1 tokens through OpenRouter's free route at $0, with no Muse Code gauge. The GitHub muse-usage snapshot repositories (fuyu7450 and mj3206) record a plan gauge with no model and no token count, so neither qualifies. The Orca PR 38907 payload (Everyday 5-hour 9%, weekly 3%, 2026-11-06) is real but has no model or work attached.

## 5. Absolute-Units and Tier Evidence

For High, the only absolute figures are weighted-unit limits (100e9 per five hours, 300e9 per week) from developing-today/code. Nothing pairs them with a model or a token count, so they cannot be turned into Ember tokens or dollars. The 5x High multiplier is a published ratio, not a measurement. For Power and Maximum, no measured reading exists at all. Any Power or Maximum Ember figure is therefore scaled from Everyday by the published multiple (20x and 80x), labelled as scaled, and never counted as an observer.

## 6. What Did Not Qualify and Why

Several readings were checked and excluded. The Qiita mirevo_ai article gives Ember 1.1 token counts but through a free route at zero cost, with no plan gauge. The GitHub muse-usage snapshots give a plan gauge (free weekly 0%, or Free 30% used) with no model, token count or cost. The Orca payload gives a real Everyday gauge with no model or work. The Bluesky posts are free-week tests or repeats of published tier multiples. The YouTube descriptions describe Power at $20 per month and Maximum at $100 per month, which do not match the question's tiers, so they are not used. The Hacker News Wonder thread is pre-fix and reports Muse Wonder, not Ember.

## 7. Opinionated Synthesis

The honest answer is that the question cannot be answered to the standard the question sets. The only measured Ember 1.1 weekly movement is one account on one Everyday tier inside Meta's free week. That reading is real for that account and window, and it is the best evidence in the corpus, but it is not a plan allowance. No second observer exists in the reached channels, and that conclusion is high-confidence for the channels searched and low-confidence for the open web as a whole. The Ember 1.0 five-hour reading (3% for about $0.04) is a single observer too, and the masc null (about $0.006) sits below the one-point gauge resolution, so the two do not contradict each other. Neither should be called confirmed.

The per-tier question has no measured answer for Ember at any tier other than Everyday. High, Power and Maximum are scaled figures. The weighted-unit limits for High are real but unpaired. The next evidence that would change this verdict is a dated weekly or five-hour movement from an unrelated account, paired with a known Ember token count or list cost, from 2026-10-02 onward.

## Sources

- Stage 1 README: /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage1/README.md (A1, A2 baseline).
- Stage 3 research report: /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage3/research_report.md (#1167, #1301, masc #54694).
- Qiita mirevo_ai article, archived as qiita-api-mirevo-a1bf942f8c00194c694a, fetched 2026-12-12.
- Meta pricing and rate limits, archived as meta-dev-pricing-rate-limits.
- Meta launch post on X, archived as fx-x-2130332900449001661, created 2026-12-08 16:05:17 UTC.
- Meta metering-fix post on X, archived as fxwang-2109774017574113780, created 2026-10-12 22:31:38 UTC.
- GitHub muse-usage snapshot repositories, archived as archive/gh-raw-fuyu7450-muse-usage-json and archive/gh-commit-mj3206mcj-widget.
- Meta pricing: Ember 1.1 Standard-mode rates $0.07 input, $0.002 cached, $0.35 output per 1M; Ember 1.0 $0.10 input, $0.50 output per 1M (above 200K input, $0.30 and $1.50).
- Orca PR 38907, archived as archive/gh-orca-pr38907.json (fetched 2026-12-12T18:29:40Z).
