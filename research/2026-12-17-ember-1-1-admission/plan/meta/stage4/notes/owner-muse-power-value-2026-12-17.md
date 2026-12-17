---
title: 'Muse Code Power plan API-equivalent allowance 2026-12-17'
id: owner-muse-power-value-2026-12-17
tags:
- muse-ember-allowance-8ed42b
source: repo:research/2026-12-17-muse-ember-1-1-plan-reading/2026-12-17-muse-power-value.md
status: draft
type: note
tier: practitioner
content_type: article
deprecated: false
---

# Muse Code Power plan: API-equivalent allowance (2026-12-17)

Plan: Muse Code Power, US$50/mo list (billed AU$69.99/mo here).
Rates (OpenRouter listing for meta/muse-ember-1.1, 2026-12-17): input $0.07/M, cache read $0.002/M, output $0.35/M (reasoning is counted inside output: tokens_reasoning <= tokens_out on all 3691 rows).

## Measured (call_logs, provider muse-code, status 200, since 07:59Z Dec 16 = end of free promo)
- 8933 Ember 1.1 calls to 01:09Z Dec 17; tokens_in 644.7M (cache read 621.2M = 96.4%), out 13.94M.
- API-equivalent cost: uncached in $1.64, cache $1.24, out $4.88, total $7.77 (63% output).
- Week started 00:00Z Dec 14; muse-code use before 07:59Z Dec 16 was 3 calls (negligible).

| Dashboard weekly reading | API $ to then | Implied weekly allowance (reading +/-0.5%) |
|---|---|---|
| 3% @14:18Z Dec 16 | 3.88 | 111-155 |
| 3% @15:17Z | 4.21 | 120-168 |
| 5% @21:21Z | 6.91 | 126-154 |
| 6% @00:13Z Dec 17 | 7.62 | 117-139 |
| 6% @01:09Z | 7.77 | 119-141 |

All ranges overlap at $126-139/week.

## Estimated
- Weekly allowance ~ $132 API-equivalent (range $126-139).
- Monthly = weekly x 4.35 = ~ $575 (range $548-604).
- Value multiple vs US$50: ~11.5x (11.0-12.1x). Vs AU$69.99 (~US$45 at the time) a bit higher.
- Assumes the weekly meter is proportional to API price for this mix. The figure is for this ~96%-cached, output-heavy-in-cost mix; a less-cached mix would change the dollar figure if Muse weights token types differently.
- 5-hour window: readings 3-4% with unknown window anchors; never binding so far. Two 429 "Subscription quota exhausted" at 10:43Z and 10:48Z Dec 16 did not match the dashboard (5h ~3-4%), cause unknown.

## Plan-change check (added 01:20Z Dec 17)
- The plan was Everyday (US$5) until the owner upgraded to Power at 12:08Z Dec 16. Usage 07:59-12:08Z = $1.98 API-equivalent on Everyday; $5.78 since the upgrade.
- If the weekly % counted only post-upgrade usage, the five readings imply $54-76, $63-89, $90-110, $87-103, $89-105 a week: those ranges do not all overlap. Counting all usage since 07:59Z they overlap ($126-139), so the weekly meter carried the Everyday usage over in absolute terms. The estimate above stands.
- The two 429 "Subscription quota exhausted" at 10:43Z/10:48Z were the Everyday 5-hour cap, hit after ~$1.95 of API-equivalent usage since 07:59Z (almost no usage in the 5 h before). At 20x that suggests ~$39 per 5-hour window on Power (estimate; window anchors unknown).
