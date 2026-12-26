# Meta (Muse) Pareto ladders, read 2026-12-16

## Artificial Analysis Intelligence Index v5.0.2 (read 22:49 UTC, built-in browser on the Mac)
Raw capture: /Users/shafqat/projects/aa-meta-capture-2026-12-16.json (Mac).

| Model | Index | Total cost | Cost/task | Released |
|---|---|---|---|---|
| Muse Ember 1.1 (Max) | 40.76 | $73.72 | $0.077 | 2026-12-08 |
| Muse Ember (Xhigh), deprecated | 34.17 | $116.23 | $0.146 | 2026-11-09 |
| Muse Ember (Max), deprecated | 36.09 | $145.45 | $0.177 | 2026-11-09 |
| Muse Glimmer (High), open weights | 6.31 | $170.33 | $0.149 | 2026-08-10 |
| Muse Spark Open (Xhigh), open weights | 24.88 | $1,514.13 | $1.766 | 2026-10-15 |
| Muse Spark 1.3 (Max), deprecated | 36.62 | $1,905.84 | $2.386 | 2026-09-02 |
| Muse Wonder (High) | 40.53 | $3,520.18 | $4.561 | 2026-10-12 |
| Muse Wonder (Max) | 43.73 | $5,414.45 | $6.952 | 2026-10-12 |
| Muse Wonder Full (Max) | 49.93 | no cost | none | 2026-10-12 |

Meta-only Pareto (same on total cost and cost per task): Muse Ember 1.1 (Max) -> Muse Wonder (Max).
Wonder Full unplaceable (no cost). AA lists Ember 1.1 at Max only.

## Bug Hunt Bench (board updated 2026-12-14, commit 436b2f3)
Meta-only Pareto, all Muse Ember 1.1 in Muse Code:
- On total (planted + genuine unplanted, ValueRank score): minimal 46.3 $0.16, low 53.0 $0.23, medium 78.6 $0.31, high 88.0 $0.42, max 106.0 $0.54, xhigh 108.4 $0.55.
- On planted only (board headline): minimal 22.0, low 23.3, medium 26.3, high 34.2, max 34.8 (xhigh 34.0 at $0.55 is dominated).
- Ember 1.1 has six efforts, minimal to max (Vercel AI Gateway; board notes say Meta's API validates the list).
- Cost per bug: Ember 0.35-0.51 c/total bug vs GPT frontier 1.0 c (Luna high/max) to 15.7 c (Astra high). Costs are list-rate estimates; Ember runs fell in Meta's free week.
