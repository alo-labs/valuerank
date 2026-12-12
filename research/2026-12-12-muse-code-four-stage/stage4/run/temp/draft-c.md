# Ember 1.1 and Ember 1.0 measured allowance on Muse Code: is there a second independent observer?

## 1. Question and Qualifying Test

The question asks what measured usage allowance Ember 1.1 (or, failing that, Ember 1.0) gets on each Muse Code subscription tier (Everyday $5, High $15, Power $50, Maximum $200), and whether a second independent observer reports a measured Muse Code plan reading for either model. A reading qualifies only if it comes from a separate account with a separate measurement, is a weekly or five-hour gauge percentage moved by a known token count or list-price cost, is dated 2026-10-02 or later, and is flagged where it falls before the metering fix (2026-10-12 22:31 UTC) or inside the free Ember 1.1 API week (2026-12-08 to 2026-12-15).

Three boundaries decide what each reading can say. The five-hour window and the weekly gauge are different units and never convert into each other. A weekly figure converts to monthly at 52/12. The free week and the fix each change what a reading means, so each must be stated. This draft reconciles the readings within those three boundaries and reports what survives.

## 2. Baseline: Stage 1-3 Readings (Not New)

Stage 1 recorded the NavHur/slopsubs readings. The Ember 1.1 weekly reading (A1) is 35% to 63% of the weekly gauge across 44 review sessions on 2026-12-08 at Everyday, $1.79 at list price, which gives $6.40 a week. The Ember 1.0 five-hour reading (A2) is 3% of the five-hour window for about $0.04 across 10 runs, about $1.35 per window. Stage 3 added masc PR 54694 (2026-11-25, Ember 1.0), which read the window at 3% and the weekly gauge at 1% before and after, so it did not move. Its spend, about $0.006, is far below the one-point gauge resolution.

## 3. Stage 4 Search: Channels and Volume

Stage 4 searched the channels the earlier stages covered thinly. Bluesky was queried through the public AppView (api.bsky.app, 200), after the public.api host returned 403. X posts were read by id through the fxtwitter mirror (16 ids, 15 returned). Eight YouTube watch pages were archived, with caption tracks empty headlessly. GitHub was searched for commits and issues that paste muse usage output. Its code-search endpoint returned 401 without auth. Qiita, Zenn, Lobsters, Mastodon, Hacker News, npm, Threads and three usage trackers were checked. Arctic Shift was queried only for r/ClaudeAI, as the coordinator directed. Each relied-on page is archived with its SHA-256 in MANIFEST.tsv, and each unreachable URL is in not-reached.tsv.

## 4. Every Ember Reading Found or Re-verified

| Date | Observer | Tier | Model | Gauge and window | Tokens or cost | Flags | Archive |
|---|---|---|---|---|---|---|---|
| 2026-12-08 | NavHur/slopsubs (A1, baseline) | Everyday $5 | Ember 1.1 | weekly 35% to 63% | 44 sessions, $1.79 list | free week, single account | archive/gh-pr-slopsubs-172.json |
| 2026-11-16 | NavHur/slopsubs (A2, baseline) | Everyday $5 | Ember 1.0 | five-hour 3% | 10 runs, about $0.04 | single account | archive/gh-pr-slopsubs-172.json |
| 2026-11-25 | jeong-sik/masc#54694 (Stage 3) | unknown | Ember 1.0 | window 3%, weekly 1%, no movement | about $0.006 | below one-point resolution | stage3 research_report.md |
| 2026-12-09 | Qiita mirevo_ai (Stage 4) | not stated | Ember 1.1 | none | token counts, $0 on OpenRouter free route | no plan gauge, different route | archive/qiita-api-mirevo-a1bf942f8c00194c694a |

Reconciling the Ember 1.0 readings is the first boundary. A2 moved 3% for about $0.04, and masc moved nothing for about $0.006. Both can hold. On A2's rate, $0.006 would move the window by about 0.2%, which is under the one-point resolution, so masc's null is a resolution limit, not a contradiction. The two readings separate cleanly once spend is taken into account. A controlled pair above about $0.04 from an unrelated account would test them directly, and none was found.

The second boundary is the free week. The NavHur Ember 1.1 weekly move falls inside 2026-12-08 to 2026-12-15, so it is flagged free-window. Meta's pricing page confirms the free period and 150 RPM for muse-ember-1.1. Whether the subscription gauge uses the same meter during the promotion is not stated on the page, so the reading holds for that window and that account only.

The third boundary is the fix. The fix (2026-10-12 22:31 UTC) names Muse Wonder and Wonder Full, in Meta's own text, so Ember readings are not confounded by it on the text. No archived source shows an Ember gauge before and after the fix, so that boundary remains untested for Ember.

The Qiita article gives Ember 1.1 per-unit token counts through OpenRouter's free route at $0. It is a real measurement of the model but not a plan reading, so it sits on the model side of the boundary, not the allowance side. The GitHub muse-usage snapshots carry a plan gauge but no model or token count, so they sit on the gauge side without a pairing. The Orca payload (Everyday 5-hour 9%, weekly 3%) is a real gauge with no model or work.

## 5. Absolute-Units and Tier Evidence

High has absolute weighted-unit limits (100e9 per five hours, 300e9 per week) from developing-today/code. They are measured in their own unit and reconcile with the 5x multiplier as a ratio, but nothing pairs them with a model or token count, so they do not give Ember tokens or dollars. Power and Maximum have no measured Ember reading. Their Ember figures are scaled from Everyday by 20x and 80x, labelled as scaled and never counted as observers.

## 6. What Did Not Qualify and Why

The Qiita article fails the plan-reading boundary: it is a free route at $0 with no gauge. The GitHub snapshots fail the pairing boundary: a gauge with no model or count. The Orca payload fails the same pairing boundary. The Bluesky free-week test and the everydevai tier-multiple repost are not measurements. The YouTube Power and Maximum prices ($20 and $100) do not match the question's tiers. The Hacker News Wonder thread is pre-fix and reports Muse Wonder.

## 7. Opinionated Synthesis

Each reading holds inside its own boundary, and none holds outside it. The NavHur Ember 1.1 weekly move is real for one account on Everyday in the free week, and it cannot be generalised to other tiers or to paid weeks. The Ember 1.0 five-hour move (about 3% for about $0.04) and the masc null (about $0.006) are compatible: the null is below resolution. The fix does not reach Ember on its own text, but no Ember gauge spans it, so that remains untested rather than cleared.

The answer to the question is therefore that no measured Ember allowance exists for any tier other than the one free-week Everyday reading, and that reading is not yet a plan allowance. The next evidence that would change this is a dated movement from an unrelated account, paired with a known Ember token count or list cost, from 2026-10-02 onward, and recorded outside the free week or with a Meta statement that the free route uses a separate meter.

## Sources

- Stage 1 README: /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage1/README.md (A1, A2 baseline).
- Stage 3 research report: /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage3/research_report.md (masc #54694, #1167, #1301).
- Qiita mirevo_ai article: archive/qiita-api-mirevo-a1bf942f8c00194c694a (fetched 2026-12-12).
- Meta pricing and rate limits: archive/meta-dev-pricing-rate-limits.
- Meta launch post on X: archive/fx-x-2130332900449001661.json (created 2026-12-08 16:05:17 UTC).
- Meta metering-fix post on X: archive/fxwang-2109774017574113780.json (created 2026-10-12 22:31:38 UTC).
- GitHub muse-usage snapshots: archive/gh-raw-fuyu7450-muse-usage-json, archive/gh-commit-mj3206mcj-widget.
- Orca PR 38907: archive/gh-orca-pr38907.json (fetched 2026-12-12T18:29:40Z).
