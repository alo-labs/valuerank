# Ember 1.1 and Ember 1.0 measured allowance on Muse Code: is there a second independent observer?

## 1. Question and Qualifying Test

The question asks what measured usage allowance Ember 1.1 (or, failing that, Ember 1.0) gets on each Muse Code subscription tier (Everyday $5, High $15, Power $50, Maximum $200), and whether a second independent observer reports a measured Muse Code plan reading for either model. The qualifying test has four parts. The observer must be a separate account with a separate measurement, not NavHur/slopsubs and not a repeat of that measurement. The reading must be a weekly or five-hour gauge percentage moved by a known token count or a known list-price cost. The date must be 2026-10-02 or later. Readings before Meta's metering fix (2026-10-12 22:31 UTC) and inside Meta's free Ember 1.1 API week (2026-12-08 to 2026-12-15) must be flagged.

The strongest case against the single reading that exists is not that it is false. It is that it may not be a plan reading at all. This draft defends that contrarian case and tests it against the evidence. Its conclusion is that the case is strong enough to block every per-tier claim for Ember, even though it does not prove the NavHur figure wrong.

## 2. Baseline: Stage 1-3 Readings (Not New)

Stage 1 recorded the NavHur/slopsubs readings. The Ember 1.1 weekly reading (A1) is 35% to 63% of the weekly gauge across 44 review sessions on 2026-12-08 at Everyday, $1.79 at list price, giving $6.40 a week. The Ember 1.0 five-hour reading (A2) is 3% of the five-hour window for about $0.04 across 10 runs, about $1.35 per window. Both are baseline, not Stage 4 findings.

Stage 3 found no second observer. Its closest Ember 1.0 observation, masc PR 54694 (2026-11-25), read the window at 3% and the weekly gauge at 1% before and after, so it did not move. The developing-today/code issues (#1167, #1301) give High weighted-unit allowances of 100e9 per five hours and 300e9 per week, with no model attached.

## 3. Stage 4 Search: Channels and Volume

Stage 4 searched the channels the earlier stages covered thinly. Bluesky was read through the public AppView (api.bsky.app searchPosts, 200), after the public.api host returned 403 at the edge. Four searches returned 7 to 12 posts each. X posts were read by id through the fxtwitter mirror (16 ids, 15 returned). Eight YouTube watch pages were archived, with caption tracks empty when fetched headlessly. GitHub was searched for commits and issues that paste muse usage output. The GitHub code-search endpoint returned 401 without auth and was not retried. Qiita, Zenn, Lobsters, Mastodon, Hacker News, npm and three usage trackers were also checked. Arctic Shift was queried only for r/ClaudeAI, as the coordinator directed. Each relied-on page is archived with its SHA-256 in MANIFEST.tsv, and each unreachable URL is logged in not-reached.tsv.

## 4. Every Ember Reading Found or Re-verified

| Date | Observer | Tier | Model | Gauge and window | Tokens or cost | Flags | Archive |
|---|---|---|---|---|---|---|---|
| 2026-12-08 | NavHur/slopsubs (A1, baseline) | Everyday $5 | Ember 1.1 | weekly 35% to 63% | 44 sessions, $1.79 list | free week, single account | archive/gh-pr-slopsubs-172.json |
| 2026-11-16 | NavHur/slopsubs (A2, baseline) | Everyday $5 | Ember 1.0 | five-hour 3% | 10 runs, about $0.04 | single account | archive/gh-pr-slopsubs-172.json |
| 2026-11-25 | jeong-sik/masc#54694 (Stage 3) | unknown | Ember 1.0 | window 3%, weekly 1%, no movement | about $0.006 | below one-point resolution | stage3 research_report.md |
| 2026-12-09 | Qiita mirevo_ai (Stage 4) | not stated | Ember 1.1 | none | token counts, $0 on OpenRouter free route | no plan gauge, different route | archive/qiita-api-mirevo-a1bf942f8c00194c694a |

The contrarian reading starts with the Qiita article. Its author measured Ember 1.1 through OpenRouter's free route. That route is a different meter from a Muse Code plan, and it charged zero. The article gives per-unit token counts (for example 49,895 reasoning tokens of 50,672 completion tokens on an arithmetic unit), which shows that Ember's cost sits in reasoning tokens. It does not show a plan gauge moving. So it is a real observation of the model, not a reading of an allowance.

The GitHub muse-usage snapshot repositories give plan gauges with no model: fuyu7450 records plan "free weekly" at 0% used on 2026-12-12, and an mj3206 commit reads "Free 30% used, resets 2026-12-02" on 2026-11-27. Neither pairs a gauge with a model, a token count or a cost, so neither can carry an Ember movement. The Orca PR 38907 payload (Everyday 5-hour 9%, weekly 3%, 2026-11-06) is real but has no model or work attached.

## 5. Absolute-Units and Tier Evidence

The High evidence is real but unpaired. The developing-today/code weighted-unit limits (100e9 per five hours, 300e9 per week) are an absolute figure in an unexplained unit. Without a model and a token count, they cannot be converted into Ember tokens or dollars. The 5x High multiplier is a published ratio. Power (20x) and Maximum (80x) have no measured reading at all. Every Ember figure for those tiers is scaled from Everyday by the published multiple. Scaled figures are labelled as scaled and never count as an observer.

## 6. What Did Not Qualify and Why

The Qiita article is the strongest near-miss. It is a real Ember measurement by a separate author, but it measured a free route, at $0, with no plan gauge, so it fails the plan-reading test. The GitHub snapshots are plan gauges, but with no model, token count or cost, so they fail the pairing test. The Orca payload fails the same pairing test. The Bluesky posts are a free-week spend test (gunjobiyori, 2026-12-09, a 10-yen monthly limit, no gauge reading) and reposts of published tier multiples (everydevai, scaled). The YouTube descriptions quote Power at $20 per month and Maximum at $100 per month, which do not match the question's $50 and $200 tiers. The Hacker News Wonder thread is pre-fix and reports Muse Wonder, not Ember.

## 7. Opinionated Synthesis

The contrarian case is strong. The single measured Ember 1.1 weekly move can be read as a free-week effect, not a plan allowance. Meta's pricing page says muse-ember-1.1 is free through 2026-12-15, and the NavHur reading falls inside that window. If the free route is metered separately, the gauge move reflects the promotion, not a plan allowance that a paid Everyday subscriber would get. The evidence does not settle this. Meta's text does not say whether the subscription gauge uses the same meter during the free week. That is the open question, and it is why the NavHur figure cannot be generalised across tiers or periods.

The per-tier answer for Ember is therefore not measured at any tier. Everyday has one free-week reading that may not be a plan reading. High, Power and Maximum have only scaled figures or unpaired weighted units. The Ember 1.0 five-hour reading (3% for about $0.04) is a single observer, and the masc null (about $0.006) is below the one-point gauge resolution. The two do not contradict each other, but neither confirms the other.

## Sources

- Stage 1 README: /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage1/README.md (A1, A2 baseline).
- Stage 3 research report: /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage3/research_report.md (masc #54694, #1167, #1301).
- Qiita mirevo_ai article: archive/qiita-api-mirevo-a1bf942f8c00194c694a (fetched 2026-12-12).
- Meta pricing and rate limits: archive/meta-dev-pricing-rate-limits.
- Meta launch post on X: archive/fx-x-2130332900449001661.json (created 2026-12-08 16:05:17 UTC).
- Meta metering-fix post on X: archive/fxwang-2109774017574113780.json (created 2026-10-12 22:31:38 UTC).
- GitHub muse-usage snapshots: archive/gh-raw-fuyu7450-muse-usage-json, archive/gh-commit-mj3206mcj-widget.
- Orca PR 38907: archive/gh-orca-pr38907.json (fetched 2026-12-12T18:29:40Z).
