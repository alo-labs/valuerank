# A/B results (stats only)

Code under test: the short-task runs used `41a7548` (`src/` is identical in `f6071fa`); the long-task Opus runs used `49dcb1b`. The long-task Sonnet runs straddle the review-v2 gate change: the first ctxctl run started at `49dcb1b`, and the two later ctxctl runs logged the provider-aware decision format added in `e285c1b`. Those later runs therefore used the uncommitted working tree written at 12:31 IST, a few minutes before `e285c1b` was committed. `e285c1b` changed the Gemini/Vertex pricing and the anchorless-rewrite handling; none of the runs used Gemini. Neither gate version is head.

Measured 8 Dec 2026 (IST), pi 1.8.0, Anthropic API key, `cacheWarming: off`, stock pi vs `-e` this package. Medians per arm; n is small, so read these as direction, not significance. Cost is recomputed at list prices from session usage. The raw per-session logs are not committed. Peak ctx and prune columns were not recorded for the short task (`-`).

## short task (tomli, date/time removed), Opus 5.5

| arm | n | success | hit % | cost $ | turns | $/turn | wall min | prunes | tokens pruned | peak ctx |
|---|---|---|---|---|---|---|---|---|---|---|
| stock | 9 | 9/9 | 78.6 | 0.188 | 6 | 0.0284 | 0.7 | 0 | 0 | - |
| ctxctl | 9 | 9/9 | 80.9 | 0.198 | 7 | 0.0311 | 0.7 | 0 | 0 | - |

## short task, Sonnet 5.5

| arm | n | success | hit % | cost $ | turns | $/turn | wall min | prunes | tokens pruned | peak ctx |
|---|---|---|---|---|---|---|---|---|---|---|
| stock | 4 | 4/4 | 81.7 | 0.090 | 7 | 0.0124 | 0.5 | 0 | 0 | - |
| ctxctl | 4 | 4/4 | 83.0 | 0.090 | 7.5 | 0.0126 | 0.5 | 0 | 0 | - |

## long task, Opus 5.5

| arm | n | success | hit % | cost $ | turns | $/turn | wall min | prunes | tokens pruned | peak ctx |
|---|---|---|---|---|---|---|---|---|---|---|
| stock | 4 | 4/4 | 93.4 | 1.634 | 24.5 | 0.0666 | 2.5 | 0 | 0 | 174038.5 |
| ctxctl | 4 | 4/4 | 81.1 | 1.379 | 20.5 | 0.0670 | 2.2 | 5 | 94065.5 | 104067 |

## long task, Sonnet 5.5

| arm | n | success | hit % | cost $ | turns | $/turn | wall min | prunes | tokens pruned | peak ctx |
|---|---|---|---|---|---|---|---|---|---|---|
| stock | 3 | 3/3 | 91.5 | 0.638 | 16 | 0.0397 | 1.4 | 0 | 0 | 146535 |
| ctxctl | 3 | 3/3 | 83.9 | 0.544 | 14 | 0.0403 | 1.7 | 2 | 52570 | 105459 |

Short task: the model never asked to prune (0 prunes in 26 runs), so it measures overhead only. Long task: ctxctl is cheaper per run (Opus -16%, Sonnet -15%), but cost per turn is flat, so part of the saving is fewer turns, not cheaper turns. Cache hit rate is lower with ctxctl because pi rewrites the prefix after an edit (inferred).
