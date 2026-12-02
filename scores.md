# ValueRank v3.5.0 Scores

**Updated:** December 2, 2026 · methodology 3.5.0 · SDLC basket v1 · anchor version `v3-2026-11-26-a8`

Value = 25% × cost score + 75% × quality. Costs are USD per basket run; the cost score is log-scaled against the frozen anchors of the row's workload (see [methodology.md](methodology.md)).

## Ranking

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/) | 1 | 68.86 | 81.64 | 1 | 61.70 | 53.00 | 64.60 | 100% | main |
| [GPT-6.1 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-1-sol/) | 2 | 65.41 | 74.38 | 2 | 59.18 | 49.46 | 62.41 | 100% | main |
| [GPT-6.1 Terra (max)](https://valuerank.alolabs.dev/models/gpt-6-1-terra/) | 3 | 64.69 | 81.60 | 4 | 57.53 | 52.98 | 59.05 | 100% | main |
| [Claude Opus 5.5 (max)](https://valuerank.alolabs.dev/models/claude-opus-5-5/) | 4 | 61.49 | 61.55 | 9 | 49.23 | 12.51 | 61.47 | 100% | main |
| [Claude Sonnet 5.5 (max)](https://valuerank.alolabs.dev/models/claude-sonnet-5-5/) | 5 | 61.47 | 64.29 | 10 | 48.86 | 13.86 | 60.53 | 100% | main |
| [GPT-6.2 Astra (max)](https://valuerank.alolabs.dev/models/gpt-6-2-astra/) | 6 | 59.37 | 30.53 | 3 | 58.75 | 28.03 | 68.99 | 100% | main |
| [GPT-6 Astra (max)](https://valuerank.alolabs.dev/models/gpt-6-astra/) | 7 | 54.35 | 25.62 | 6 | 53.02 | 20.29 | 63.93 | 100% | main |
| [GPT-6 Luna (max)](https://valuerank.alolabs.dev/models/gpt-6-luna/) | 8 | 53.27 | 100.00 | 8 | 50.14 | 87.49 | 37.69 | 100% | main |
| [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 9 | 50.91 | 0.00 | 5 | 56.30 | 21.57 | 67.88 | 100% | main |
| [Gemini 4 Carbon (high)](https://valuerank.alolabs.dev/models/gemini-4-carbon/) | 10 | 48.68 | 0.00 | 7 | 52.83 | 16.61 | 64.91 | 100% | main |

## Not ranked

| Model | Reasons |
|---|---|
| Claude Fable 5.2 (high) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no LiveBench 2.0 Overall; AI Coding Daily ranking: no AI Coding Daily (excl. bug finding) |
| Claude Fable 5.2 (max) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; AI Coding Daily ranking: no AI Coding Daily (excl. bug finding) |
| Claude Fable 5.2 (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Vibe Code Bench v1.1 (Vals); AI Coding Daily ranking: no AI Coding Daily (excl. bug finding) |
| Claude Haiku 5.5 (high) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| Claude Haiku 5.5 (low) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; AI Coding Daily ranking: no AI Coding Daily (excl. bug finding) |
| Claude Haiku 5.5 (medium) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| Claude Haiku 5.5 (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; AI Coding Daily ranking: no AI Coding Daily (excl. bug finding) |
| Claude Opus 5.5 (high) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| Claude Opus 5.5 (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; AI Coding Daily ranking: no AI Coding Daily (excl. bug finding) |
| GPT-6 Astra (high) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6 Astra (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; AI Coding Daily ranking: no AI Coding Daily (excl. bug finding) |
| GPT-6 Luna (high) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6 Luna (low) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; AI Coding Daily ranking: no AI Coding Daily (excl. bug finding) |
| GPT-6 Luna (medium) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6 Luna (xhigh) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6.1 Sol (high) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6.1 Sol (low) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6.1 Sol (medium) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6.1 Sol (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; AI Coding Daily ranking: no AI Coding Daily (excl. bug finding) |
| GPT-6.1 Terra (high) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6.1 Terra (low) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; AI Coding Daily ranking: no AI Coding Daily (excl. bug finding) |
| GPT-6.1 Terra (medium) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6.1 Terra (xhigh) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6.2 Astra (high) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6.2 Astra (medium) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6.2 Astra (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; AI Coding Daily ranking: no AI Coding Daily (excl. bug finding) |
| GPT-6.2 Sol (high) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6.2 Sol (low) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6.2 Sol (medium) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| GPT-6.2 Sol (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; AI Coding Daily ranking: no AI Coding Daily (excl. bug finding) |
| Gemini 4 Neon (high) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| Gemini 4 Neon (medium) | Not in the max-effort ranking: no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; ranked in the AI Coding Daily ranking, common-leaf diagnostic ranking |
| MiMo-V2.6-Flash | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Bug Hunt Bench, LiveBench 2.0 Overall; AI Coding Daily ranking: no Bug Hunt Bench |
| Muse Ember (max) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Bug Hunt Bench, LiveBench 2.0 Overall; AI Coding Daily ranking: no Bug Hunt Bench |
| Muse Ember (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): Max-effort ranking: no Bug Hunt Bench, Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall; AI Coding Daily ranking: no Bug Hunt Bench, AI Coding Daily (excl. bug finding) |

## Quality leaf scores

Each leaf's score z on its fixed 0–100 anchors; "—" marks a leaf with no eligible exact-configuration result.

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | Vibe Code Bench v1.1 (Vals) | LiveBench 2.0 Overall | GDP.pdf (AA) | AutomationBench-AA | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | CritPt v2 (hard subset) | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (max) | 44.4 | 60.1 | 79.5 | 79.5 | 80.3 | 30.0 | 71.3 | 70.2 | 64.0 | 67.6 | 62.5 | 64.60 | no |
| GPT-6.1 Sol (max) | 40.6 | 56.6 | 78.7 | 75.1 | 81.2 | 31.0 | 64.9 | 71.0 | 58.8 | 58.1 | 69.5 | 62.41 | no |
| GPT-6.1 Terra (max) | 42.1 | 56.6 | 63.7 | 75.5 | 78.6 | 28.6 | 60.2 | 64.8 | 47.3 | 57.6 | 68.0 | 59.05 | no |
| Claude Opus 5.5 (max) | 46.9 | 59.1 | 36.4 | 78.5 | 83.4 | 26.2 | 69.5 | 74.1 | 67.9 | 59.0 | 68.0 | 61.47 | no |
| Claude Sonnet 5.5 (max) | 41.9 | 65.2 | 55.7 | 80.9 | 76.8 | 25.8 | 71.8 | 65.2 | 53.3 | 53.3 | 59.0 | 60.53 | no |
| GPT-6.2 Astra (max) | 45.4 | 64.6 | 88.1 | 78.6 | 84.9 | 29.8 | 77.2 | 75.0 | 72.2 | 78.1 | 71.5 | 68.99 | no |
| GPT-6 Astra (max) | 42.4 | 59.1 | 71.8 | 77.5 | 84.2 | 31.0 | 68.5 | 71.2 | 63.8 | 63.3 | 70.5 | 63.93 | no |
| GPT-6 Luna (max) | 25.2 | 12.6 | 29.5 | 65.3 | 60.4 | 22.8 | 53.2 | 45.9 | 22.2 | 8.6 | 42.5 | 37.69 | no |
| Gemini 4 Neon (xhigh) | 44.4 | 65.2 | 74.0 | 80.2 | 87.4 | 28.0 | 79.3 | 77.4 | 71.3 | 70.0 | 60.5 | 67.88 | no |
| Gemini 4 Carbon (high) | 40.6 | 66.2 | 59.1 | 75.8 | 83.3 | 28.4 | 77.8 | 76.8 | 69.1 | 64.8 | 69.0 | 64.91 | no |

## AI Coding Daily ranking

The configurations AI Coding Daily has tested, mostly at high and medium effort, scored on the AA leaves plus AI Coding Daily. Anchor version `v3-2026-11-26-a8-aicd`; leaves: FrontierCode 2.0 21%, Terminal-Bench 4.1 (AA run) 17%, Bug Hunt Bench 12%, AI Coding Daily (excl. bug finding) 10% (software engineering 60%), plus the 6 leaves outside software engineering every ranking shares.

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.2 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-medium/) | 1 | 61.04 | 66.49 | 3 | 57.22 | 51.22 | 59.22 | 100% | main |
| [GPT-6.2 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-high/) | 2 | 60.54 | 59.54 | 2 | 57.44 | 47.15 | 60.87 | 100% | main |
| [GPT-6.2 Astra (high)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-high/) | 3 | 57.11 | 23.91 | 1 | 57.70 | 26.29 | 68.18 | 100% | main |
| [GPT-6.2 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-low/) | 4 | 57.04 | 81.69 | 9 | 51.65 | 60.12 | 48.82 | 100% | main |
| [GPT-6.1 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-1-sol-high/) | 5 | 56.30 | 58.17 | 5 | 53.34 | 46.35 | 55.67 | 100% | main |
| [GPT-6.2 Astra (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-medium/) | 6 | 56.03 | 30.63 | 4 | 55.93 | 30.23 | 64.49 | 100% | main |
| [GPT-6.1 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-sol-medium/) | 7 | 55.84 | 67.68 | 8 | 51.90 | 51.92 | 51.90 | 100% | main |
| [Claude Opus 5.5 (high)](https://valuerank.alolabs.dev/models/claude-opus-5-5-high/) | 8 | 55.21 | 61.38 | 17 | 45.07 | 20.84 | 53.15 | 100% | main |
| [GPT-6.1 Terra (max)](https://valuerank.alolabs.dev/models/gpt-6-1-terra/) | 9 | 55.16 | 49.90 | 6 | 53.06 | 41.50 | 56.92 | 100% | main |
| [GPT-6.1 Terra (high)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-high/) | 10 | 53.30 | 79.26 | 14 | 48.16 | 58.69 | 44.65 | 100% | main |
| [GPT-6.1 Terra (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-medium/) | 11 | 52.97 | 87.61 | 15 | 46.96 | 63.58 | 41.42 | 100% | main |
| [GPT-6.1 Terra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-xhigh/) | 12 | 52.83 | 70.10 | 12 | 48.64 | 53.33 | 47.08 | 100% | main |
| [GPT-6.1 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-1-sol-low/) | 13 | 51.55 | 80.92 | 16 | 46.24 | 59.66 | 41.76 | 100% | main |
| [GPT-6 Luna (max)](https://valuerank.alolabs.dev/models/gpt-6-luna/) | 14 | 51.25 | 99.68 | 18 | 43.99 | 70.65 | 35.11 | 100% | main |
| [Claude Haiku 5.5 (high)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-high/) | 15 | 49.54 | 100.00 | 19 | 42.38 | 71.38 | 32.71 | 100% | main |
| [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 16 | 48.72 | 0.00 | 10 | 51.51 | 11.17 | 64.96 | 100% | main |
| [GPT-6 Astra (high)](https://valuerank.alolabs.dev/models/gpt-6-astra-high/) | 17 | 48.34 | 19.08 | 13 | 48.24 | 18.69 | 58.09 | 100% | main |
| [Gemini 4 Neon (high)](https://valuerank.alolabs.dev/models/gemini-4-neon-high/) | 18 | 47.63 | 0.00 | 7 | 52.46 | 19.30 | 63.51 | 100% | main |
| [GPT-6 Luna (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-luna-xhigh/) | 19 | 47.30 | 100.00 | 20 | 41.53 | 76.94 | 29.73 | 100% | main |
| [GPT-6 Luna (high)](https://valuerank.alolabs.dev/models/gpt-6-luna-high/) | 20 | 45.87 | 100.00 | 21 | 41.29 | 81.70 | 27.82 | 100% | main |
| [Claude Haiku 5.5 (medium)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-medium/) | 21 | 45.83 | 100.00 | 22 | 40.61 | 79.10 | 27.78 | 100% | main |
| [Gemini 4 Neon (medium)](https://valuerank.alolabs.dev/models/gemini-4-neon-medium/) | 22 | 43.38 | 0.00 | 11 | 50.65 | 29.08 | 57.84 | 100% | main |
| [GPT-6 Luna (medium)](https://valuerank.alolabs.dev/models/gpt-6-luna-medium/) | 23 | 41.83 | 100.00 | 23 | 39.04 | 88.83 | 22.44 | 100% | main |

### AI Coding Daily ranking: quality leaf scores

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | AI Coding Daily (excl. bug finding) | GDP.pdf (AA) | AutomationBench-AA | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | CritPt v2 (hard subset) | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (medium) | 41.4 | 53.5 | 68.2 | 93.7 | 29.2 | 70.3 | 67.1 | 50.7 | 60.5 | 64.0 | 59.22 | no |
| GPT-6.2 Sol (high) | 40.2 | 58.1 | 73.6 | 93.3 | 28.8 | 69.9 | 69.2 | 58.3 | 67.6 | 61.5 | 60.87 | no |
| GPT-6.2 Astra (high) | 47.1 | 62.1 | 97.6 | 95.4 | 28.6 | 76.0 | 73.4 | 65.9 | 75.2 | 71.5 | 68.18 | no |
| GPT-6.2 Sol (low) | 31.4 | 37.9 | 46.5 | 93.2 | 28.6 | 63.2 | 62.4 | 34.5 | 37.1 | 58.0 | 48.82 | no |
| GPT-6.1 Sol (high) | 36.7 | 51.0 | 55.0 | 93.5 | 32.0 | 64.5 | 70.5 | 51.9 | 46.2 | 68.5 | 55.67 | no |
| GPT-6.2 Astra (medium) | 46.6 | 59.1 | 81.2 | 94.8 | 28.4 | 72.8 | 72.4 | 56.0 | 74.8 | 67.5 | 64.49 | no |
| GPT-6.1 Sol (medium) | 33.4 | 48.0 | 42.7 | 92.4 | 30.0 | 62.6 | 70.1 | 46.0 | 37.1 | 67.0 | 51.90 | no |
| Claude Opus 5.5 (high) | 35.9 | 56.1 | 30.5 | 94.8 | 28.8 | 63.2 | 71.2 | 55.6 | 49.0 | 59.5 | 53.15 | no |
| GPT-6.1 Terra (max) | 42.1 | 56.6 | 63.7 | 86.5 | 28.6 | 60.2 | 64.8 | 47.3 | 57.6 | 68.0 | 56.92 | no |
| GPT-6.1 Terra (high) | 37.5 | 42.9 | 11.8 | 76.8 | 28.0 | 58.5 | 63.9 | 35.4 | 33.3 | 61.5 | 44.65 | no |
| GPT-6.1 Terra (medium) | 34.5 | 31.8 | 10.5 | 78.2 | 28.4 | 57.8 | 63.3 | 31.3 | 24.8 | 56.5 | 41.42 | no |
| GPT-6.1 Terra (xhigh) | 36.9 | 46.5 | 20.3 | 79.6 | 26.6 | 59.9 | 64.5 | 42.3 | 41.9 | 60.5 | 47.08 | no |
| GPT-6.1 Sol (low) | 20.2 | 30.8 | 33.4 | 88.5 | 27.0 | 52.6 | 69.0 | 38.2 | 11.0 | 62.5 | 41.76 | no |
| GPT-6 Luna (max) | 25.2 | 12.6 | 29.5 | 85.0 | 22.8 | 53.2 | 45.9 | 22.2 | 8.6 | 42.5 | 35.11 | no |
| Claude Haiku 5.5 (high) | 23.2 | 22.7 | 14.4 | 87.2 | 17.2 | 33.7 | 52.6 | 23.7 | 10.0 | 45.0 | 32.71 | no |
| Gemini 4 Neon (xhigh) | 44.4 | 65.2 | 74.0 | 87.7 | 28.0 | 79.3 | 77.4 | 71.3 | 70.0 | 60.5 | 64.96 | no |
| GPT-6 Astra (high) | 40.1 | 54.5 | 53.9 | 94.0 | 31.0 | 66.6 | 72.3 | 59.3 | 59.5 | 71.5 | 58.09 | no |
| Gemini 4 Neon (high) | 43.3 | 63.6 | 66.3 | 87.3 | 33.4 | 79.2 | 76.9 | 68.4 | 65.7 | 59.0 | 63.51 | no |
| GPT-6 Luna (xhigh) | 18.4 | 8.1 | 18.7 | 82.4 | 18.6 | 47.8 | 43.5 | 18.9 | 5.2 | 37.0 | 29.73 | no |
| GPT-6 Luna (high) | 18.6 | 5.1 | 12.9 | 79.1 | 18.2 | 47.8 | 43.6 | 15.6 | 2.9 | 31.0 | 27.82 | no |
| Claude Haiku 5.5 (medium) | 16.1 | 15.2 | 11.5 | 85.9 | 15.2 | 28.6 | 52.1 | 16.8 | 7.1 | 30.5 | 27.78 | no |
| Gemini 4 Neon (medium) | 36.9 | 55.1 | 49.6 | 86.6 | 32.8 | 77.8 | 75.5 | 63.6 | 54.8 | 61.5 | 57.84 | no |
| GPT-6 Luna (medium) | 12.8 | 2.5 | 2.9 | 68.8 | 13.8 | 40.5 | 43.2 | 15.1 | 1.4 | 27.5 | 22.44 | no |

### AI Coding Daily ranking: displayed record and noise

- API basis, displayed record (not a claim; E203): cheapest at or above quality 51.9: GPT-6.1 Sol (medium) ($360.71 per basket run; 12 reach it); at or above quality 35.1: GPT-6 Luna (max) ($112.84 per basket run; 18 reach it); at or above quality 58.1: GPT-6.2 Sol (medium) ($376.68 per basket run; 7 reach it).
- API basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6 Luna (max): GPT-6 Luna (low), GPT-6 Luna (non-reasoning).
- API basis, common-leaf diagnostic ranking at the same bar positions (O172; its own bar levels; no label by owner policy, O121, not for want of evidence; not a claim): cheapest at or above quality 53.6: GPT-6.2 Sol (medium); at or above quality 35.6: GPT-6.1 Terra (medium); at or above quality 57.3: GPT-6.2 Sol (max).
- API basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 51.9: rounding-stable only (contested by GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low)), 11 cheaper rows compared; at or above quality 35.1: rounding-stable only (contested by Claude Haiku 5.5 (high), GPT-6 Luna (xhigh)), 5 cheaper rows compared; at or above quality 58.1: rounding-stable only, 12 cheaper rows compared.
- API basis, noise-margin companion (O44; each bar plus 5.6 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 57.5: GPT-6.2 Sol (medium) ($376.68 per basket run); at or above quality 40.7: GPT-6.1 Terra (medium) ($174.91 per basket run); at or above quality 63.7: GPT-6.2 Astra (medium) ($1,385.56 per basket run).
- Plan basis, displayed record (not a claim; E203): cheapest at or above quality 51.9: GPT-6.1 Sol (medium) on ChatGPT Pro 500 ($33.49 per basket run; 12 reach it); at or above quality 35.1: GPT-6 Luna (max) on ChatGPT Pro 500 ($10.47 per basket run; 18 reach it); at or above quality 58.1: GPT-6.2 Sol (medium) on ChatGPT Pro 500 ($34.97 per basket run; 7 reach it).
- Plan basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6 Luna (max): GPT-6 Luna (low), GPT-6 Luna (non-reasoning).
- Plan basis, common-leaf diagnostic ranking at the same bar positions (O172; its own bar levels; no label by owner policy, O121, not for want of evidence; not a claim): cheapest at or above quality 53.6: GPT-6.2 Sol (medium) on ChatGPT Pro 500; at or above quality 35.6: GPT-6.1 Terra (medium) on ChatGPT Pro 500; at or above quality 57.3: GPT-6.2 Sol (max) on ChatGPT Pro 500.
- Plan basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 51.9: rounding-stable only (contested by GPT-6.1 Terra (xhigh) on ChatGPT Pro 500, GPT-6.2 Sol (low) on ChatGPT Pro 500), 11 cheaper rows compared; at or above quality 35.1: rounding-stable only (contested by Claude Haiku 5.5 (high) on Claude Pro, GPT-6 Luna (xhigh) on ChatGPT Pro 500), 5 cheaper rows compared; at or above quality 58.1: rounding-stable only, 12 cheaper rows compared.
- Plan basis, noise-margin companion (O44; each bar plus 5.6 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 57.5: GPT-6.2 Sol (medium) on ChatGPT Pro 500 ($34.97 per basket run); at or above quality 40.7: GPT-6.1 Terra (medium) on ChatGPT Pro 500 ($16.24 per basket run); at or above quality 63.7: GPT-6.2 Astra (medium) on ChatGPT Pro 500 ($128.63 per basket run).
- Safety-refusal flags (O63; costs and scores unchanged) on these bars' cheapest rows: GPT-6.2 Astra (medium) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966).
- Plan route flags on these bars' cheapest plan rows: GPT-6 Luna (max) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.1 Sol (medium) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.1 Terra (medium) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.2 Astra (medium) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.2 Sol (medium) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)).
- These outputs compare ranked configurations only; listed families shown with an indicative value (O41) are outside them (O43): GPT-6.2 Astra (max), GPT-6.2 Sol (max), Gemini 4 Carbon, GPT-6.1 Sol (max), Claude Opus 5.5 (max), GPT-6 Astra (max), Claude Sonnet 5.5, Claude Fable 5.2 (high), Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), Claude Haiku 5.5 (low), Claude Haiku 5.5 (xhigh), Claude Opus 5.5 (xhigh), GPT-6 Astra (xhigh), GPT-6 Luna (low), GPT-6.1 Sol (xhigh), GPT-6.1 Terra (low), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (xhigh), MiMo-V2.6-Flash, Muse Ember (max), Muse Ember (xhigh).

Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 4.3 value points (median, 95%) to separate, and 0 of 22 adjacent API ranks and 0 of 22 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 0 at correlation 0.3, 0 at correlation 0.6; Plan 0 at correlation 0.3, 1 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 15 Plan rows on an owner assumption (15 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.9 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise. AI Coding Daily's noise treats its seven graded projects as seven trials of the share of 80 points (n = 7, the wide reading, E263); read as 80 trials, the median threshold would be 3.3 (API) and 3.3 (Plan), with 0 and 0 adjacent ranks separable.


**Listed frontier families: indicative value, not ranked and not comparable (O41).** Quality is the mean over the leaves the configuration has, renormalised, with no imputation, so these values cannot be compared with the ranking above.

| Configuration | Missing | Quality (remaining leaves) | Quality coverage | Plan value (indicative) | API value (indicative) | API cost (USD per basket run) | Plan cost (USD per basket run) |
|---|---|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra (max) | AI Coding Daily (excl. bug finding) | 64.8 | 90% | 50.8 | 52.9 | $3,055.74 | $283.67 |
| GPT-6.2 Sol (max) | AI Coding Daily (excl. bug finding) | 60.1 | 90% | 56.6 | 54.9 | $788.34 | $73.18 |
| Gemini 4 Carbon | AI Coding Daily (excl. bug finding) | 59.5 | 90% | 44.6 | 46.5 | $5,716.87 | $5,716.87 |
| GPT-6.1 Sol (max) | AI Coding Daily (excl. bug finding) | 57.4 | 90% | 53.3 | 52.1 | $950.68 | $88.25 |
| Claude Opus 5.5 (max) | AI Coding Daily (excl. bug finding) | 54.7 | 90% | 49.1 | 42.0 | $7,048.37 | $119.67 |
| GPT-6 Astra (max) | AI Coding Daily (excl. bug finding) | 58.3 | 90% | 44.9 | 46.3 | $4,767.90 | $329.16 |
| Claude Sonnet 5.5 | AI Coding Daily (excl. bug finding) | 55.5 | 90% | 50.1 | 42.8 | $6,644.38 | $112.81 |
| Claude Fable 5.2 (high) | AI Coding Daily (excl. bug finding) | 57.8 | 90% | 51.9 | 44.7 | $6,545.30 | $114.33 |
| Claude Fable 5.2 (max) | AI Coding Daily (excl. bug finding) | 61.8 | 90% | 47.3 | 46.4 | $19,550.04 | $341.49 |
| Claude Fable 5.2 (xhigh) | AI Coding Daily (excl. bug finding) | 58.8 | 90% | 49.2 | 44.1 | $10,674.12 | $186.45 |
| Claude Haiku 5.5 (low) | AI Coding Daily (excl. bug finding) | 16.8 | 90% | 37.6 | 34.8 | $36.79 | $0.62 |
| Claude Haiku 5.5 (xhigh) | AI Coding Daily (excl. bug finding) | 31.0 | 90% | 48.2 | 39.4 | $164.01 | $2.78 |
| Claude Opus 5.5 (xhigh) | AI Coding Daily (excl. bug finding) | 53.0 | 90% | 51.5 | 42.8 | $4,214.23 | $71.55 |
| GPT-6 Astra (xhigh) | AI Coding Daily (excl. bug finding) | 57.5 | 90% | 47.1 | 47.3 | $3,186.48 | $219.99 |
| GPT-6 Luna (low) | AI Coding Daily (excl. bug finding) | 9.5 | 90% | 32.1 | 32.1 | $7.95 | $0.74 |
| GPT-6.1 Sol (xhigh) | AI Coding Daily (excl. bug finding) | 55.3 | 90% | 54.7 | 52.3 | $617.20 | $57.30 |
| GPT-6.1 Terra (low) | AI Coding Daily (excl. bug finding) | 29.8 | 90% | 47.3 | 40.3 | $104.95 | $9.74 |
| GPT-6.2 Astra (xhigh) | AI Coding Daily (excl. bug finding) | 66.2 | 90% | 54.5 | 55.5 | $2,085.11 | $193.57 |
| GPT-6.2 Sol (xhigh) | AI Coding Daily (excl. bug finding) | 57.4 | 90% | 57.0 | 54.3 | $555.09 | $51.53 |
| MiMo-V2.6-Flash | Bug Hunt Bench | 35.5 | 88% | 38.2 | 45.5 | $82.84 | $72.16 |
| Muse Ember (max) | Bug Hunt Bench | 44.6 | 88% | 43.9 | 52.2 | $86.22 | $86.22 |
| Muse Ember (xhigh) | Bug Hunt Bench, AI Coding Daily (excl. bug finding) | 37.4 | 78% | 39.5 | 47.4 | $74.03 | $74.03 |

### AI Coding Daily ranking: Plan routes and calibration

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `9c122a3ecb672aae`: measured anchors $10.35 to $391.32 from Claude Opus 5.5 (high), GPT-6 Astra (high), GPT-6.1 Sol (high), GPT-6.1 Sol (low), GPT-6.1 Sol (medium); anchor ratio 37.8 against the official 37.8. Official Plan anchors are set by GPT-6.1 Sol (low) on ChatGPT Pro 500 (same-model measurement from another effort) at the low end and GPT-6 Astra (high) on ChatGPT Pro 200 (same-model measurement from another effort) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| Claude Opus 5.5 (high) ‡ | 55.21 | 55.21 | 0 |
| GPT-6 Astra (high) ‡ | 48.34 | 48.34 | 0 |
| GPT-6.1 Sol (high) ‡ | 56.30 | 56.30 | 0 |
| GPT-6.1 Sol (low) ‡ | 51.55 | 51.55 | 0 |
| GPT-6.1 Sol (medium) ‡ | 55.84 | 55.84 | 0 |

Pairwise reversals: none. Largest value change: 0.00 points.

‡ measured on the same model at another effort (an O88 route; measured evidence under O90).

### AI Coding Daily ranking: interval outputs

**API basis, main workload: frontier.** Not evaluable: none. Competing without a label of its own (E183): Claude Haiku 5.5 (high): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor; Claude Haiku 5.5 (medium): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| GPT-6.2 Astra (high) | certified | certified | — | — |
| Gemini 4 Neon (high) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Astra (medium) |
| Gemini 4 Neon (xhigh) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high) |
| GPT-6.2 Astra (medium) | certified | certified | — | — |
| GPT-6.2 Sol (high) | certified | certified | — | — |
| Gemini 4 Neon (medium) | disproved | disproved | GPT-6.2 Astra (medium) | GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (medium) |
| GPT-6.2 Sol (medium) | certified | certified | — | — |
| GPT-6.1 Sol (high) | disproved | disproved | GPT-6.2 Sol (high) | GPT-6.2 Sol (high), GPT-6.2 Sol (medium) |
| GPT-6.1 Sol (medium) | certified | certified | — | — |
| GPT-6.1 Terra (max) | disproved | disproved | GPT-6.2 Sol (high) | GPT-6.2 Sol (high), GPT-6.2 Sol (medium) |
| GPT-6.2 Sol (low) | certified | certified | — | — |
| GPT-6 Astra (high) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), Gemini 4 Neon (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (medium) |
| GPT-6.1 Sol (low) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low) |
| Claude Opus 5.5 (high) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), Gemini 4 Neon (medium), GPT-6.2 Sol (medium), GPT-6.1 Sol (high), GPT-6.1 Terra (max) |
| GPT-6.1 Terra (xhigh) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low) |
| GPT-6.1 Terra (high) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low) |
| GPT-6 Luna (max) | certified | certified | — | — |
| GPT-6.1 Terra (medium) | certified | certified | — | — |
| GPT-6 Luna (xhigh) | certified | certified | — | — |
| GPT-6 Luna (high) | certified | certified | — | — |
| GPT-6 Luna (medium) | certified | certified | — | — | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (medium) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (high) (14 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.45 on 23 configurations, low agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

**API basis, main workload: cheapest at or above quality 51.9** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 11 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 12 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 16.3 | certified | certified | disproved |
| Gemini 4 Neon (high) | 11.6 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 13.1 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 12.6 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 9.0 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 5.9 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 7.3 | certified | certified | certified |
| GPT-6.1 Sol (high) | 3.8 | certified | certified | disproved |
| GPT-6.1 Sol (medium) | 0.0 | disproved | certified | certified |
| GPT-6.1 Terra (max) | 5.0 | certified | certified | disproved |
| GPT-6.2 Sol (low) | -3.1 | disproved | disproved | disproved |
| GPT-6 Astra (high) | 6.2 | certified | certified | disproved |
| GPT-6.1 Sol (low) | -10.1 | disproved | disproved | disproved |
| Claude Opus 5.5 (high) | 1.3 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | -4.8 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -7.2 | disproved | disproved | disproved |
| GPT-6 Luna (max) | -16.8 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -10.5 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -22.2 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -24.1 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -29.5 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 35.1** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 17 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6 Luna (max): GPT-6 Luna (low), GPT-6 Luna (non-reasoning); GPT-6.1 Terra (medium): GPT-6.1 Terra (low).

Bar comparison: compares 18 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 33.1 | certified | certified | disproved |
| Gemini 4 Neon (high) | 28.4 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 29.8 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 29.4 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 25.8 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 22.7 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 24.1 | certified | certified | disproved |
| GPT-6.1 Sol (high) | 20.6 | certified | certified | disproved |
| GPT-6.1 Sol (medium) | 16.8 | certified | certified | disproved |
| GPT-6.1 Terra (max) | 21.8 | certified | certified | disproved |
| GPT-6.2 Sol (low) | 13.7 | certified | certified | disproved |
| GPT-6 Astra (high) | 23.0 | certified | certified | disproved |
| GPT-6.1 Sol (low) | 6.7 | certified | certified | disproved |
| Claude Opus 5.5 (high) | 18.0 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | 12.0 | certified | certified | disproved |
| GPT-6.1 Terra (high) | 9.5 | certified | certified | disproved |
| GPT-6 Luna (max) | 0.0 | disproved | certified | certified |
| GPT-6.1 Terra (medium) | 6.3 | certified | certified | certified |
| GPT-6 Luna (xhigh) | -5.4 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -7.3 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -12.7 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 58.1** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: GPT-6.2 Sol (medium).

Configurations that can be confirmed to qualify: 6 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 7 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 10.1 | certified | certified | disproved |
| Gemini 4 Neon (high) | 5.4 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 6.9 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 6.4 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 2.8 | certified | certified | disproved |
| Gemini 4 Neon (medium) | -0.3 | disproved | disproved | disproved |
| GPT-6.2 Sol (medium) | 1.1 | certified | certified | certified |
| GPT-6.1 Sol (high) | -2.4 | disproved | disproved | disproved |
| GPT-6.1 Sol (medium) | -6.2 | disproved | disproved | disproved |
| GPT-6.1 Terra (max) | -1.2 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -9.3 | disproved | disproved | disproved |
| GPT-6 Astra (high) | 0.0 | disproved | certified | disproved |
| GPT-6.1 Sol (low) | -16.3 | disproved | disproved | disproved |
| Claude Opus 5.5 (high) | -4.9 | disproved | disproved | disproved |
| GPT-6.1 Terra (xhigh) | -11.0 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -13.4 | disproved | disproved | disproved |
| GPT-6 Luna (max) | -23.0 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -16.7 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -28.4 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -30.3 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -35.7 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

### AI Coding Daily ranking: scenario shares

The scenario panel is the 23 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261126); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

### API basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% |
| GPT-6.1 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 65.9% | 100.0% | 100.0% | 33.2% | 34.3% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.0% | 5.6% |
| GPT-6.2 Sol (high) | 0.0% | 0.0% | 23.3% | 0.0% | 0.0% | 32.9% | 33.5% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 10.8% | 0.0% | 0.0% | 27.8% | 26.5% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### API basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.4% | 2.2% |
| GPT-6.1 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.1% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.4% | 1.8% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 86.1% | 87.0% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 41.9% | 40.9% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 84.7% | 85.5% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 81.3% | 81.6% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 0.6% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 85.4% | 86.3% |
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 49.0% | 0.0% | 0.0% | 46.5% | 48.1% |
| Claude Opus 5.5 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.2% | 98.5% |
| GPT-6 Luna (max) | 100.0% | 100.0% | 99.0% | 100.0% | 100.0% | 83.0% | 82.0% |
| GPT-6 Luna (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (xhigh) | 100.0% | 100.0% | 99.1% | 100.0% | 100.0% | 67.2% | 67.3% |
| GPT-6.1 Sol (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.9% | 1.0% |
| GPT-6.1 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.4% |
| GPT-6.1 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 84.2% | 86.3% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 7.5% | 7.2% |
| GPT-6.1 Terra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.2% | 4.2% |
| GPT-6.1 Terra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.7% | 99.1% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 6.7% | 0.0% | 0.0% | 27.4% | 25.5% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 89.7% | 90.8% |
| GPT-6.2 Astra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 88.7% | 89.4% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 72.1% | 73.9% |
| GPT-6.2 Sol (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.6% | 99.6% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.5% | 99.6% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.3% | 3.9% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.4% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 11.2% | 11.7% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.68 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 1.34 (+0.00) |
| Claude Haiku 5.5 (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.81 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 1.29 (+0.00) |
| Claude Opus 5.5 (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.52 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 1.34 (+0.00) |
| GPT-6 Astra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.42 (+0.00) | 1.41 (+0.00) |
| GPT-6 Luna (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.75 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 1.32 (+0.00) |
| GPT-6 Luna (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.65 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 1.34 (+0.00) |
| GPT-6 Luna (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.66 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.33 (+0.00) | 1.36 (+0.00) |
| GPT-6 Luna (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.74 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.33 (+0.00) | 1.33 (+0.00) |
| GPT-6.1 Sol (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.43 (+0.00) | 1.44 (+0.00) |
| GPT-6.1 Sol (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.69 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 1.39 (+0.00) |
| GPT-6.1 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.41 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.44 (+0.00) | 1.40 (+0.00) |
| GPT-6.1 Terra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.57 (+0.00) | 1.56 (+0.00) |
| GPT-6.1 Terra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.07 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.56 (+0.00) | 1.53 (+0.00) |
| GPT-6.1 Terra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.50 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.52 (+0.00) | 1.53 (+0.00) |
| GPT-6.1 Terra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.54 (+0.00) | 1.55 (+0.00) |
| GPT-6.2 Astra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.47 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.39 (+0.00) | 1.35 (+0.00) |
| GPT-6.2 Astra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.47 (+0.00) | 1.44 (+0.00) |
| GPT-6.2 Sol (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.30 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 1.42 (+0.00) |
| GPT-6.2 Sol (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.47 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.43 (+0.00) | 1.37 (+0.00) |
| GPT-6.2 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.47 (+0.00) | 1.42 (+0.00) |
| Gemini 4 Neon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.51 (+0.00) | 1.50 (+0.00) |
| Gemini 4 Neon (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.49 (+0.00) | 1.49 (+0.00) |
| Gemini 4 Neon (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.53 (+0.00) | 1.50 (+0.00) |

Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings and O198 published dollar limits; E167): Claude Haiku 5.5 (high) on Claude Pro, Claude Haiku 5.5 (medium) on Claude Pro, GPT-6 Luna (high) on ChatGPT Pro 500, GPT-6 Luna (max) on ChatGPT Pro 500, GPT-6 Luna (medium) on ChatGPT Pro 500, GPT-6 Luna (xhigh) on ChatGPT Pro 500, GPT-6.1 Terra (high) on ChatGPT Pro 500, GPT-6.1 Terra (max) on ChatGPT Pro 500, GPT-6.1 Terra (medium) on ChatGPT Pro 500, GPT-6.1 Terra (xhigh) on ChatGPT Pro 500, GPT-6.2 Astra (high) on ChatGPT Pro 500, GPT-6.2 Astra (medium) on ChatGPT Pro 500, GPT-6.2 Sol (high) on ChatGPT Pro 500, GPT-6.2 Sol (low) on ChatGPT Pro 500, GPT-6.2 Sol (medium) on ChatGPT Pro 500 depend on an owner assumption and are unevaluable there (—), never reselected or replaced by API cost.

### Plan basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (high) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (high) on Claude Pro | 0.0% | 0.0% | 4.0% | 0.0% | 0.0% | 16.3% | 16.7% |
| GPT-6 Astra (high) on ChatGPT Pro 200 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (high) on ChatGPT Pro 500 | 0.0% | 100.0% | 93.6% | 100.0% | 100.0% | 49.1% | 50.1% |
| GPT-6.1 Sol (low) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.0% | 0.0% | 2.4% | 0.0% | 0.0% | 34.6% | 33.1% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| Gemini 4 Neon (high) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Plan basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (high) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (high) on Claude Pro | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 96.4% | 97.0% |
| GPT-6 Astra (high) on ChatGPT Pro 200 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (high) on ChatGPT Pro 500 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.0% | 99.1% |
| GPT-6.1 Sol (low) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 5.9% | 5.3% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.5% | 98.6% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| Gemini 4 Neon (high) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (high) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (high) on Claude Pro | 0.0% | 100.0% | 97.4% | 100.0% | 100.0% | 67.4% | 68.4% |
| GPT-6 Astra (high) on ChatGPT Pro 200 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 80.7% | 80.9% |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (max) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (high) on ChatGPT Pro 500 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 80.1% | 80.3% |
| GPT-6.1 Sol (low) on ChatGPT Pro 500 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (low) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| Gemini 4 Neon (high) on API-cost fallback | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 95.8% | 96.1% |
| Gemini 4 Neon (medium) on API-cost fallback | 0.0% | 0.0% | 31.6% | 0.0% | 0.0% | 44.8% | 43.8% |
| Gemini 4 Neon (xhigh) on API-cost fallback | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 69.6% | 69.9% |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (high) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Opus 5.5 (high) on Claude Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.53 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 1.35 (+0.00) |
| GPT-6 Astra (high) on ChatGPT Pro 200 | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.44 (+0.00) | 1.40 (+0.00) |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Sol (high) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.43 (+0.00) | 1.40 (+0.00) |
| GPT-6.1 Sol (low) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.69 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 1.40 (+0.00) |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.41 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.45 (+0.00) | 1.39 (+0.00) |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (low) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| Gemini 4 Neon (high) on API-cost fallback | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.49 (+0.00) | 1.51 (+0.00) |
| Gemini 4 Neon (medium) on API-cost fallback | 0.00 (+0.00) | 0.00 (+0.00) | 1.29 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.47 (+0.00) | 1.51 (+0.00) |
| Gemini 4 Neon (xhigh) on API-cost fallback | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.52 (+0.00) | 1.49 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 51.9 | GPT-6.2 Sol (medium) | not scenario-supported | 49.6% to 50.4% | UU not met, UH not met, HU not met, HH not met | no |
| quality 51.9 | GPT-6.1 Sol (medium) | not scenario-supported | 49.6% to 50.3% | UU not met, UH not met, HU not met, HH not met | no |
| quality 35.1 | GPT-6 Luna (max) | not scenario-supported | 49.2% to 50.9% | UU not met, UH not met, HU not met, HH not met | no |
| quality 35.1 | GPT-6.1 Terra (medium) | not scenario-supported | 49.1% to 50.8% | UU not met, UH not met, HU not met, HH not met | no |
| quality 58.1 | GPT-6.2 Sol (medium) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.45 on 23 configurations, low agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

### AI Coding Daily ranking: diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 0.45 (interval 0.09 to 0.75), low agreement; panel (23): Claude Haiku 5.5 (high), Claude Haiku 5.5 (medium), Claude Opus 5.5 (high), Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6 Astra (high), GPT-6 Luna (max), GPT-6 Luna (high), GPT-6 Luna (medium), GPT-6 Luna (xhigh), GPT-6.1 Sol (high), GPT-6.1 Sol (low), GPT-6.1 Sol (medium), GPT-6.1 Terra (max), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium).
- **Rank separability (O39, independent-task approximation):** median separation 4.27 value points (API) and 4.24 (Plan); separable adjacent ranks: API 0 of 22, Plan 0 of 22. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; Vals Vibe Code Bench: Vals' published standard error per record, read as the leaf's SD; AI Coding Daily: judged points over its seven graded projects read as a binomial share of 80 points (an assumption; the board publishes no error).
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.91 (interval 0.81 to 0.98) on 22 rows. Cognition minus AA: mean +0.2 points, largest 3.9.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset +0.2 points (third party minus AA) — API quality 51.9: GPT-6.1 Sol (medium) in all three; API quality 35.1: GPT-6 Luna (max) in all three; API quality 58.1: GPT-6.2 Sol (medium) in all three; Plan quality 51.9: GPT-6.1 Sol (medium) in all three; Plan quality 35.1: GPT-6 Luna (max) in all three; Plan quality 58.1: GPT-6.2 Sol (medium) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Claude Code -0.08, Codex -0.03, DeepSeek Harness +0.36, Devin CLI -0.10, GitHub Copilot -0.25, Grok Build +0.15, Kimi Code CLI +0.22, Mistral Vibe -0.17, Muse Code +0.70, OpenCode -0.11, Pi -0.48, Qwen Code -0.14, mini-swe-agent -0.08); API ranks with each agent's effect removed: GPT-6.2 Astra (high) 1; GPT-6.2 Sol (high) 2; GPT-6.2 Sol (medium) 3; GPT-6.2 Astra (medium) 4; GPT-6.1 Sol (high) 5; GPT-6.1 Terra (max) 6; Gemini 4 Neon (high) 7; GPT-6.1 Sol (medium) 8; GPT-6.2 Sol (low) 9; Gemini 4 Neon (xhigh) 10; Gemini 4 Neon (medium) 11; GPT-6.1 Terra (xhigh) 12; GPT-6 Astra (high) 13; GPT-6.1 Terra (high) 14; GPT-6.1 Terra (medium) 15; GPT-6.1 Sol (low) 16; Claude Opus 5.5 (high) 17; GPT-6 Luna (max) 18; Claude Haiku 5.5 (high) 19; GPT-6 Luna (xhigh) 20; GPT-6 Luna (high) 21; Claude Haiku 5.5 (medium) 22; GPT-6 Luna (medium) 23. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): GPT-6.2 Astra (high): Codex; Gemini 4 Neon (xhigh): Antigravity CLI; GPT-6.2 Astra (medium): Codex; GPT-6.2 Sol (high): Codex; GPT-6.2 Sol (medium): Codex; GPT-6.1 Terra (max): Codex; GPT-6.2 Sol (low): Codex; GPT-6 Luna (max): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.76 (interval 0.61 to 0.88) on 23 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.66 (interval 0.40 to 0.85) on 23 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.60 (interval 0.31 to 0.78) on 23 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.68 (interval 0.52 to 0.83) on 23 rows.
- **Quality source shares:** AA-run 78%, independent 22%.
- **Non-discriminating leaves:** none.
- **Group drift:** estimated; flagged: none.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): 7 rows move; largest move 2 (Gemini 4 Neon (xhigh)).
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $38.19 to $5,458.73; 15 rows move; largest move 3 (Claude Opus 5.5 (high), GPT-6 Astra (high)).

- **Basket readiness (E22):** priced leaves cover 61% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: Coding Agent Index, ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 8 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 78% priced quality weight; basket/matched cost-order reversals with separated intervals: 2; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 16 frontier and near-frontier references move API no rank changes (value points per cost doubling 2.79 vs 2.79 frozen); Plan anchors unavailable: fewer than 2 measured references (O157).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 48.8 over 16 configurations; cheapest at or above it on the API main workload: not unique; possibly GPT-6.1 Sol (medium), GPT-6.2 Sol (low) (compares 13 configurations that can qualify).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (5 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 44.7 / 27.8 / 51.9 against 51.9 / 35.1 / 58.1 frozen; anchors rebuilt from its 5 references move API 6 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6 Astra (high), GPT-6.1 Sol (medium), GPT-6.1 Terra (high), GPT-6.2 Astra (high), GPT-6.2 Sol (high)) (value points per cost doubling 3.01 vs 2.79 frozen); Plan anchors unavailable: fewer than 2 measured references (O157).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 51.9: 12 of 23; quality 35.1: 18 of 23; quality 58.1: 7 of 23; the current population would freeze 51.9 / 35.1 / 58.1; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag.
- **Token mix (E208):** 20 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 51.9: 12 can qualify, 11 confirmed; possibly cheapest GPT-6.2 Sol (medium), GPT-6.1 Sol (medium); quality 35.1: 18 can qualify, 17 confirmed; possibly cheapest GPT-6 Luna (max), GPT-6.1 Terra (medium); quality 58.1: 7 can qualify, 6 confirmed; GPT-6.2 Sol (medium) confirmed cheapest.
- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 51.9, with the mean score their missing leaves would need: GPT-6.1 Sol (medium) (no missing leaf; reporting precision only).
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 51.9: 12 → 12; quality 35.1: 18 → 18; quality 58.1: 7 → 7; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 23; Bug Hunt: Codex CLI 17, Antigravity CLI 3, Claude Code 3; AI Coding Daily: Codex CLI 17, Antigravity 3, Claude Code 3.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** GPT-6.2 Astra (high) (6 blocked of 966 attempts); GPT-6.2 Astra (medium) (6 blocked of 966 attempts); GPT-6.2 Sol (high) (14 blocked of 966 attempts); GPT-6.2 Sol (medium) (13 blocked of 966 attempts); GPT-6.2 Sol (low) (6 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| AA-Briefcase | 2 rows move; largest move 1 (Gemini 4 Neon (xhigh), GPT-6.2 Sol (low)) | 2 rows move; largest move 2 (Claude Opus 5.5 (high), GPT-6.2 Astra (medium)) | 2.82 |
| GDP.pdf | 2 rows move; largest move 1 (GPT-6.1 Sol (medium), GPT-6.2 Sol (low)) | 6 rows move; largest move 1 (Claude Opus 5.5 (high), GPT-6.1 Sol (high), GPT-6.1 Terra (max), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (low)) | 2.78 |
| AutomationBench-AA | 6 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6 Astra (high), GPT-6.1 Sol (low), GPT-6.1 Sol (medium), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh)) | 13 rows move; largest move 2 (GPT-6.1 Sol (high)) | 2.74 |
| Terminal-Bench 4.1 (AA Index run) | no rank changes | 4 rows move; largest move 1 (Claude Opus 5.5 (high), GPT-6.1 Terra (max), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh)) | 2.78 |
| FrontierCode 2.0 | 7 rows move; largest move 2 (Gemini 4 Neon (xhigh)) | 5 rows move; largest move 2 (GPT-6.1 Terra (max)) | 2.83 |
| Terminal-Bench-Science | 5 rows move; largest move 2 (Gemini 4 Neon (xhigh)) | 9 rows move; largest move 2 (GPT-6.1 Sol (medium)) | 2.81 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 79% | evaluated | 11 rows move; largest move 2 (Gemini 4 Neon (xhigh), GPT-6.1 Sol (low), GPT-6.1 Terra (medium)) | 12 rows move; largest move 3 (Claude Haiku 5.5 (high), GPT-6.1 Sol (low)) |
| leave-out:terminalBench | 83% | evaluated | 14 rows move; largest move 3 (Claude Opus 5.5 (high), GPT-6.2 Sol (low)) | 15 rows move; largest move 4 (GPT-6 Luna (max)) |
| leave-out:bugHunt | 88% | evaluated | 13 rows move; largest move 4 (GPT-6.1 Terra (high)) | 14 rows move; largest move 9 (GPT-6.2 Astra (high)) |
| leave-out:aiCodingDaily | 90% | evaluated | 9 rows move; largest move 2 (Gemini 4 Neon (xhigh), GPT-6.1 Sol (high), GPT-6.2 Sol (low)) | 11 rows move; largest move 3 (Claude Haiku 5.5 (high)) |
| leave-out:gdpPdf | 93% | evaluated | 3 rows move; largest move 2 (Gemini 4 Neon (xhigh)) | 10 rows move; largest move 1 (Claude Haiku 5.5 (high), Claude Haiku 5.5 (medium), Claude Opus 5.5 (high), Gemini 4 Neon (xhigh), GPT-6 Luna (high), GPT-6.1 Sol (high), GPT-6.1 Terra (max), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (medium)) |
| leave-out:automationBench | 87% | evaluated | 11 rows move; largest move 2 (Claude Haiku 5.5 (medium)) | 12 rows move; largest move 2 (Claude Haiku 5.5 (medium), GPT-6.1 Terra (max)) |
| leave-out:omniscience | 90% | evaluated | 5 rows move; largest move 2 (GPT-6.1 Sol (medium)) | 9 rows move; largest move 2 (GPT-6.1 Terra (max)) |
| leave-out:hle | 97% | evaluated | 2 rows move; largest move 1 (GPT-6 Astra (high), GPT-6.1 Terra (high)) | 6 rows move; largest move 1 (Claude Opus 5.5 (high), Gemini 4 Neon (high), GPT-6 Luna (xhigh), GPT-6.1 Terra (max), GPT-6.2 Astra (high), GPT-6.2 Sol (low)) |
| leave-out:tbScience | 97% | evaluated | 2 rows move; largest move 1 (GPT-6 Astra (high), GPT-6.1 Terra (high)) | 6 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6 Luna (xhigh), GPT-6.1 Sol (medium), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (low)) |
| leave-out:critpt | 97% | evaluated | 3 rows move; largest move 2 (Gemini 4 Neon (xhigh)) | 2 rows move; largest move 1 (GPT-6 Luna (max), GPT-6.1 Sol (low)) |
| leave-source-out:Artificial Analysis | 22% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | 7 rows move; largest move 2 (GPT-6.1 Sol (medium)) | 9 rows move; largest move 2 (GPT-6.1 Terra (max)) |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | 2 rows move; largest move 1 (GPT-6 Astra (high), GPT-6.1 Terra (high)) |
| api | alternative workload, recalibrated anchors | no rank changes |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 10 rows move; largest move 1 (Claude Opus 5.5 (high), Gemini 4 Neon (xhigh), GPT-6 Astra (high), GPT-6.1 Sol (medium), GPT-6.1 Terra (max), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (low)) |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 4 rows move; largest move 1 (Claude Opus 5.5 (high), GPT-6.1 Terra (max), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh)) |

### AI Coding Daily ranking: release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no basis exceeds the clipping allowance |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: cost term offsetting (-65% of value variance); Plan: cost term offsetting (-7% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 20 of 23 plan rows carry a possibly-superseded or expired route: claude-haiku-5-5-high@claude-pro, claude-haiku-5-5-medium@claude-pro, claude-opus-5-5-high@claude-pro, gpt-6-astra-high@chatgpt-pro-200, gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6-luna@chatgpt-pro-500, gpt-6.1-sol-high@chatgpt-pro-500, gpt-6.1-sol-low@chatgpt-pro-500, gpt-6.1-sol-medium@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.1-terra@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500, gpt-6.2-sol-high@chatgpt-pro-500, gpt-6.2-sol-low@chatgpt-pro-500, gpt-6.2-sol-medium@chatgpt-pro-500 |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 16 of 23 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6-luna@chatgpt-pro-500, gpt-6.1-sol-high@chatgpt-pro-500, gpt-6.1-sol-low@chatgpt-pro-500, gpt-6.1-sol-medium@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.1-terra@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500, gpt-6.2-sol-high@chatgpt-pro-500, gpt-6.2-sol-low@chatgpt-pro-500, gpt-6.2-sol-medium@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | fired | ranked at the published cost; compete in interval outputs and the scenario labels' BlockerSafe test over [C, factor × C] ([C, ∞) without a stated factor, O98) without a label (scenario frequencies draw them at the published cost, O114), and leave the anchor population at the next freeze: claude-haiku-5-5-high (up to 5×), claude-haiku-5-5-medium (up to 5×) |
| valuation-basis gate (E170) | passed | every ranked row is compatible as captured or after evidenced revaluation |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), the three-stage all-provider plan search (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | first v3 release: no previous v3 release to compare |
| ranking coverage (O166) | vacuous | ranks 23 of 45 cohort configurations; first v3 release: no previous v3 release to compare |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: gpt-6.2-astra, gpt-6.2-sol, gemini-4-carbon, gpt-6.1-sol, claude-opus-5-5, gpt-6-astra, claude-sonnet-5-5, claude-fable-5-2-high, claude-fable-5-2, claude-fable-5-2-xhigh, claude-haiku-5-5-low, claude-haiku-5-5, claude-opus-5-5-xhigh, gpt-6-astra-xhigh, gpt-6-luna-low, gpt-6.1-sol-xhigh, gpt-6.1-terra-low, gpt-6.2-astra-xhigh, gpt-6.2-sol-xhigh, mimo-v2-6-flash, muse-ember, muse-ember-xhigh |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |

## Common-leaf ranking (diagnostic)

Diagnostic only (O121): every configuration with AA's leaves and Bug Hunt, at any effort, scored on the ten leaves the two leading rankings share; it earns no label and never holds a release. Anchor version `v3-2026-11-26-a8-common`; leaves: FrontierCode 2.0 25%, Terminal-Bench 4.1 (AA run) 20%, Bug Hunt Bench 15% (software engineering 60%), plus the 6 leaves outside software engineering every ranking shares.

**Diagnostic ranking (O121).** It earns no interval or scenario label and its clip gate (passes on its own) never holds the release. Its bars sit at the same ladder positions as the leading rankings' but at its own levels, so the comparison below asks whether a configuration the leading rankings cannot rank would answer the same question. The answers are displayed records, not claims: a difference smaller than this ranking's quality noise margin (5.1 points, O44) is not evidence.

| Basis | Bar position | Cheapest here | Cheapest, max-effort ranking | Cheapest, AI Coding Daily ranking |
|---|---|---|---|---|
| API | median | GPT-6.2 Sol (medium) | GPT-6.2 Sol (max) (differs) | GPT-6.1 Sol (medium) (differs) |
| API | lower quartile | GPT-6.1 Terra (medium) | GPT-6.2 Sol (max) (differs) | GPT-6 Luna (max) (differs) |
| API | upper quartile | GPT-6.2 Sol (max) | GPT-6.2 Sol (max) | GPT-6.2 Sol (medium) (differs) |
| Plan | median | GPT-6.2 Sol (medium) on ChatGPT Pro 500 | GPT-6.2 Sol (max) on ChatGPT Pro 500 (differs) | GPT-6.1 Sol (medium) on ChatGPT Pro 500 (differs) |
| Plan | lower quartile | GPT-6.1 Terra (medium) on ChatGPT Pro 500 | GPT-6.2 Sol (max) on ChatGPT Pro 500 (differs) | GPT-6 Luna (max) on ChatGPT Pro 500 (differs) |
| Plan | upper quartile | GPT-6.2 Sol (max) on ChatGPT Pro 500 | GPT-6.2 Sol (max) on ChatGPT Pro 500 | GPT-6.2 Sol (medium) on ChatGPT Pro 500 (differs) |

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.2 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-medium/) | 1 | 59.04 | 70.69 | 8 | 52.45 | 44.31 | 55.16 | 100% | main |
| [GPT-6.2 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-high/) | 2 | 58.98 | 64.61 | 5 | 53.13 | 41.23 | 57.10 | 100% | main |
| [GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/) | 3 | 58.25 | 52.90 | 3 | 53.85 | 35.28 | 60.04 | 100% | main |
| [GPT-6.2 Sol (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-xhigh/) | 4 | 58.25 | 61.35 | 7 | 52.80 | 39.57 | 57.21 | 100% | main |
| [GPT-6.2 Astra (high)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-high/) | 5 | 57.34 | 33.44 | 2 | 55.33 | 25.39 | 65.31 | 100% | main |
| [GPT-6.2 Astra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-xhigh/) | 6 | 57.13 | 29.48 | 1 | 55.61 | 23.38 | 66.35 | 100% | main |
| [GPT-6.1 Sol (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-sol-xhigh/) | 7 | 55.97 | 58.80 | 10 | 50.83 | 38.27 | 55.02 | 100% | main |
| [GPT-6.2 Astra (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-medium/) | 8 | 55.65 | 39.32 | 6 | 52.91 | 28.38 | 61.09 | 100% | main |
| [GPT-6.1 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-1-sol/) | 9 | 55.08 | 48.39 | 9 | 51.23 | 32.99 | 57.31 | 100% | main |
| [GPT-6.1 Terra (max)](https://valuerank.alolabs.dev/models/gpt-6-1-terra/) | 10 | 54.21 | 56.17 | 13 | 49.41 | 36.94 | 53.56 | 100% | main |
| [GPT-6.1 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-1-sol-high/) | 11 | 54.08 | 63.41 | 14 | 48.38 | 40.62 | 50.97 | 100% | main |
| [GPT-6.2 Astra (max)](https://valuerank.alolabs.dev/models/gpt-6-2-astra/) | 12 | 53.58 | 20.27 | 4 | 53.18 | 18.70 | 64.68 | 100% | main |
| [GPT-6.2 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-low/) | 13 | 53.46 | 83.98 | 21 | 45.23 | 51.07 | 43.29 | 100% | main |
| [Claude Fable 5.2 (high)](https://valuerank.alolabs.dev/models/claude-fable-5-2-high/) | 14 | 53.37 | 42.16 | 22 | 45.18 | 9.39 | 57.11 | 100% | main |
| [GPT-6.1 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-sol-medium/) | 15 | 52.97 | 71.73 | 19 | 46.24 | 44.84 | 46.71 | 100% | main |
| [Claude Opus 5.5 (xhigh)](https://valuerank.alolabs.dev/models/claude-opus-5-5-xhigh/) | 16 | 52.61 | 53.45 | 27 | 42.94 | 14.77 | 52.33 | 100% | main |
| [Claude Opus 5.5 (high)](https://valuerank.alolabs.dev/models/claude-opus-5-5-high/) | 17 | 52.33 | 66.22 | 30 | 41.09 | 21.26 | 47.70 | 100% | main |
| [Claude Sonnet 5.5 (max)](https://valuerank.alolabs.dev/models/claude-sonnet-5-5/) | 18 | 52.03 | 42.48 | 25 | 43.71 | 9.20 | 55.21 | 100% | main |
| [Claude Fable 5.2 (xhigh)](https://valuerank.alolabs.dev/models/claude-fable-5-2-xhigh/) | 19 | 51.16 | 30.38 | 24 | 44.41 | 3.40 | 58.08 | 100% | main |
| [Claude Opus 5.5 (max)](https://valuerank.alolabs.dev/models/claude-opus-5-5/) | 20 | 50.71 | 41.06 | 29 | 42.57 | 8.48 | 53.93 | 100% | main |
| [GPT-6.1 Terra (high)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-high/) | 21 | 50.55 | 81.86 | 28 | 42.58 | 49.99 | 40.11 | 100% | main |
| [GPT-6.1 Terra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-xhigh/) | 22 | 50.40 | 73.84 | 26 | 43.42 | 45.92 | 42.59 | 100% | main |
| [Claude Fable 5.2 (max)](https://valuerank.alolabs.dev/models/claude-fable-5-2/) | 23 | 49.88 | 15.81 | 20 | 45.93 | 0.00 | 61.23 | 100% | main |
| [GPT-6 Astra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-astra-xhigh/) | 24 | 49.53 | 26.40 | 15 | 47.48 | 18.19 | 57.24 | 100% | main |
| [GPT-6.1 Terra (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-medium/) | 25 | 49.48 | 89.16 | 31 | 40.61 | 53.70 | 36.25 | 100% | main |
| [Claude Haiku 5.5 (xhigh)](https://valuerank.alolabs.dev/models/claude-haiku-5-5/) | 26 | 47.86 | 100.00 | 33 | 36.48 | 54.49 | 30.48 | 100% | main |
| [GPT-6 Astra (max)](https://valuerank.alolabs.dev/models/gpt-6-astra/) | 27 | 47.75 | 16.69 | 18 | 46.89 | 13.26 | 58.10 | 100% | main |
| [GPT-6.1 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-1-sol-low/) | 28 | 47.56 | 83.31 | 32 | 39.41 | 50.72 | 35.64 | 100% | main |
| [GPT-6 Astra (high)](https://valuerank.alolabs.dev/models/gpt-6-astra-high/) | 29 | 47.46 | 29.22 | 23 | 45.07 | 19.63 | 53.55 | 100% | main |
| [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 30 | 46.61 | 0.00 | 12 | 50.09 | 13.92 | 62.14 | 100% | main |
| [GPT-6 Luna (max)](https://valuerank.alolabs.dev/models/gpt-6-luna/) | 31 | 46.59 | 99.72 | 34 | 36.42 | 59.06 | 28.88 | 100% | main |
| [GPT-6.1 Terra (low)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-low/) | 32 | 46.34 | 100.00 | 35 | 36.33 | 59.95 | 28.46 | 100% | main |
| [Gemini 4 Neon (high)](https://valuerank.alolabs.dev/models/gemini-4-neon-high/) | 33 | 45.31 | 0.00 | 11 | 50.33 | 20.09 | 60.41 | 100% | main |
| [Claude Haiku 5.5 (high)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-high/) | 34 | 44.52 | 100.00 | 36 | 34.43 | 59.62 | 26.03 | 100% | main |
| [Gemini 4 Carbon (high)](https://valuerank.alolabs.dev/models/gemini-4-carbon/) | 35 | 44.21 | 0.00 | 17 | 46.97 | 11.04 | 58.95 | 100% | main |
| [GPT-6 Luna (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-luna-xhigh/) | 36 | 42.27 | 100.00 | 37 | 33.23 | 63.84 | 23.03 | 100% | main |
| [GPT-6 Luna (high)](https://valuerank.alolabs.dev/models/gpt-6-luna-high/) | 37 | 40.90 | 100.00 | 38 | 32.76 | 67.45 | 21.20 | 100% | main |
| [Claude Haiku 5.5 (medium)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-medium/) | 38 | 40.47 | 100.00 | 39 | 31.84 | 65.48 | 20.63 | 100% | main |
| [Gemini 4 Neon (medium)](https://valuerank.alolabs.dev/models/gemini-4-neon-medium/) | 39 | 40.34 | 0.00 | 16 | 47.22 | 27.51 | 53.79 | 100% | main |
| [GPT-6 Luna (medium)](https://valuerank.alolabs.dev/models/gpt-6-luna-medium/) | 40 | 37.17 | 100.00 | 40 | 30.39 | 72.86 | 16.23 | 100% | main |
| [Claude Haiku 5.5 (low)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-low/) | 41 | 37.07 | 100.00 | 41 | 30.26 | 72.77 | 16.10 | 100% | main |
| [GPT-6 Luna (low)](https://valuerank.alolabs.dev/models/gpt-6-luna-low/) | 42 | 31.70 | 100.00 | 42 | 29.58 | 91.52 | 8.94 | 100% | main |

### Common-leaf ranking (diagnostic): quality leaf scores

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | GDP.pdf (AA) | AutomationBench-AA | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | CritPt v2 (hard subset) | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (medium) | 41.4 | 53.5 | 68.2 | 29.2 | 70.3 | 67.1 | 50.7 | 60.5 | 64.0 | 55.16 | no |
| GPT-6.2 Sol (high) | 40.2 | 58.1 | 73.6 | 28.8 | 69.9 | 69.2 | 58.3 | 67.6 | 61.5 | 57.10 | no |
| GPT-6.2 Sol (max) | 44.4 | 60.1 | 79.5 | 30.0 | 71.3 | 70.2 | 64.0 | 67.6 | 62.5 | 60.04 | no |
| GPT-6.2 Sol (xhigh) | 42.8 | 55.1 | 72.8 | 28.4 | 70.6 | 69.3 | 61.8 | 66.7 | 62.5 | 57.21 | no |
| GPT-6.2 Astra (high) | 47.1 | 62.1 | 97.6 | 28.6 | 76.0 | 73.4 | 65.9 | 75.2 | 71.5 | 65.31 | no |
| GPT-6.2 Astra (xhigh) | 49.0 | 66.2 | 95.0 | 28.0 | 76.1 | 74.1 | 67.3 | 78.6 | 70.5 | 66.35 | no |
| GPT-6.1 Sol (xhigh) | 38.5 | 53.5 | 71.4 | 31.8 | 66.6 | 71.2 | 55.8 | 50.5 | 69.5 | 55.02 | no |
| GPT-6.2 Astra (medium) | 46.6 | 59.1 | 81.2 | 28.4 | 72.8 | 72.4 | 56.0 | 74.8 | 67.5 | 61.09 | no |
| GPT-6.1 Sol (max) | 40.6 | 56.6 | 78.7 | 31.0 | 64.9 | 71.0 | 58.8 | 58.1 | 69.5 | 57.31 | no |
| GPT-6.1 Terra (max) | 42.1 | 56.6 | 63.7 | 28.6 | 60.2 | 64.8 | 47.3 | 57.6 | 68.0 | 53.56 | no |
| GPT-6.1 Sol (high) | 36.7 | 51.0 | 55.0 | 32.0 | 64.5 | 70.5 | 51.9 | 46.2 | 68.5 | 50.97 | no |
| GPT-6.2 Astra (max) | 45.4 | 64.6 | 88.1 | 29.8 | 77.2 | 75.0 | 72.2 | 78.1 | 71.5 | 64.68 | no |
| GPT-6.2 Sol (low) | 31.4 | 37.9 | 46.5 | 28.6 | 63.2 | 62.4 | 34.5 | 37.1 | 58.0 | 43.29 | no |
| Claude Fable 5.2 (high) | 49.1 | 60.1 | 42.7 | 21.8 | 71.4 | 82.0 | 73.8 | 70.0 | 73.0 | 57.11 | no |
| GPT-6.1 Sol (medium) | 33.4 | 48.0 | 42.7 | 30.0 | 62.6 | 70.1 | 46.0 | 37.1 | 67.0 | 46.71 | no |
| Claude Opus 5.5 (xhigh) | 44.2 | 59.6 | 35.4 | 26.6 | 65.0 | 71.6 | 64.0 | 61.9 | 67.5 | 52.33 | no |
| Claude Opus 5.5 (high) | 35.9 | 56.1 | 30.5 | 28.8 | 63.2 | 71.2 | 55.6 | 49.0 | 59.5 | 47.70 | no |
| Claude Sonnet 5.5 (max) | 41.9 | 65.2 | 55.7 | 25.8 | 71.8 | 65.2 | 53.3 | 53.3 | 59.0 | 55.21 | no |
| Claude Fable 5.2 (xhigh) | 47.6 | 61.6 | 47.2 | 21.4 | 74.2 | 82.4 | 75.8 | 67.6 | 73.5 | 58.08 | no |
| Claude Opus 5.5 (max) | 46.9 | 59.1 | 36.4 | 26.2 | 69.5 | 74.1 | 67.9 | 59.0 | 68.0 | 53.93 | no |
| GPT-6.1 Terra (high) | 37.5 | 42.9 | 11.8 | 28.0 | 58.5 | 63.9 | 35.4 | 33.3 | 61.5 | 40.11 | no |
| GPT-6.1 Terra (xhigh) | 36.9 | 46.5 | 20.3 | 26.6 | 59.9 | 64.5 | 42.3 | 41.9 | 60.5 | 42.59 | no |
| Claude Fable 5.2 (max) | 48.8 | 61.6 | 59.4 | 24.2 | 76.4 | 83.4 | 80.2 | 73.3 | 76.5 | 61.23 | no |
| GPT-6 Astra (xhigh) | 41.4 | 60.1 | 69.0 | 32.2 | 67.2 | 71.8 | 61.5 | 54.8 | 71.0 | 57.24 | no |
| GPT-6.1 Terra (medium) | 34.5 | 31.8 | 10.5 | 28.4 | 57.8 | 63.3 | 31.3 | 24.8 | 56.5 | 36.25 | no |
| Claude Haiku 5.5 (xhigh) | 29.9 | 28.8 | 18.0 | 18.2 | 36.0 | 53.9 | 28.8 | 18.1 | 47.5 | 30.48 | no |
| GPT-6 Astra (max) | 42.4 | 59.1 | 71.8 | 31.0 | 68.5 | 71.2 | 63.8 | 63.3 | 70.5 | 58.10 | no |
| GPT-6.1 Sol (low) | 20.2 | 30.8 | 33.4 | 27.0 | 52.6 | 69.0 | 38.2 | 11.0 | 62.5 | 35.64 | no |
| GPT-6 Astra (high) | 40.1 | 54.5 | 53.9 | 31.0 | 66.6 | 72.3 | 59.3 | 59.5 | 71.5 | 53.55 | no |
| Gemini 4 Neon (xhigh) | 44.4 | 65.2 | 74.0 | 28.0 | 79.3 | 77.4 | 71.3 | 70.0 | 60.5 | 62.14 | no |
| GPT-6 Luna (max) | 25.2 | 12.6 | 29.5 | 22.8 | 53.2 | 45.9 | 22.2 | 8.6 | 42.5 | 28.88 | no |
| GPT-6.1 Terra (low) | 24.5 | 15.2 | 7.9 | 25.6 | 56.2 | 61.5 | 24.9 | 7.6 | 50.5 | 28.46 | no |
| Gemini 4 Neon (high) | 43.3 | 63.6 | 66.3 | 33.4 | 79.2 | 76.9 | 68.4 | 65.7 | 59.0 | 60.41 | no |
| Claude Haiku 5.5 (high) | 23.2 | 22.7 | 14.4 | 17.2 | 33.7 | 52.6 | 23.7 | 10.0 | 45.0 | 26.03 | no |
| Gemini 4 Carbon (high) | 40.6 | 66.2 | 59.1 | 28.4 | 77.8 | 76.8 | 69.1 | 64.8 | 69.0 | 58.95 | no |
| GPT-6 Luna (xhigh) | 18.4 | 8.1 | 18.7 | 18.6 | 47.8 | 43.5 | 18.9 | 5.2 | 37.0 | 23.03 | no |
| GPT-6 Luna (high) | 18.6 | 5.1 | 12.9 | 18.2 | 47.8 | 43.6 | 15.6 | 2.9 | 31.0 | 21.20 | no |
| Claude Haiku 5.5 (medium) | 16.1 | 15.2 | 11.5 | 15.2 | 28.6 | 52.1 | 16.8 | 7.1 | 30.5 | 20.63 | no |
| Gemini 4 Neon (medium) | 36.9 | 55.1 | 49.6 | 32.8 | 77.8 | 75.5 | 63.6 | 54.8 | 61.5 | 53.79 | no |
| GPT-6 Luna (medium) | 12.8 | 2.5 | 2.9 | 13.8 | 40.5 | 43.2 | 15.1 | 1.4 | 27.5 | 16.23 | no |
| Claude Haiku 5.5 (low) | 8.0 | 12.6 | 9.3 | 11.2 | 22.9 | 51.1 | 14.1 | 1.9 | 21.5 | 16.10 | no |
| GPT-6 Luna (low) | 2.2 | 0.0 | 9.3 | 9.0 | 12.0 | 41.0 | 10.2 | 1.0 | 9.5 | 8.94 | no |

### Common-leaf ranking (diagnostic): displayed record and noise

- API basis, displayed record (not a claim; E203): cheapest at or above quality 53.6: GPT-6.2 Sol (medium) ($376.68 per basket run; 22 reach it); at or above quality 35.6: GPT-6.1 Terra (medium) ($174.91 per basket run; 32 reach it); at or above quality 57.3: GPT-6.2 Sol (max) ($788.34 per basket run; 12 reach it).
- API basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 53.6: rounding-stable only, 16 cheaper rows compared; at or above quality 35.6: rounding-stable only, 10 cheaper rows compared; at or above quality 57.3: rounding-stable only (contested by GPT-6.1 Sol (xhigh), GPT-6.1 Terra (max), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh)), 22 cheaper rows compared.
- API basis, noise-margin companion (O44; each bar plus 5.1 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 58.7: GPT-6.2 Sol (max) ($788.34 per basket run); at or above quality 40.7: GPT-6.2 Sol (low) ($216.88 per basket run); at or above quality 62.4: GPT-6.2 Astra (high) ($1,768.79 per basket run).
- Plan basis, displayed record (not a claim; E203): cheapest at or above quality 53.6: GPT-6.2 Sol (medium) on ChatGPT Pro 500 ($34.97 per basket run; 22 reach it); at or above quality 35.6: GPT-6.1 Terra (medium) on ChatGPT Pro 500 ($16.24 per basket run; 32 reach it); at or above quality 57.3: GPT-6.2 Sol (max) on ChatGPT Pro 500 ($73.18 per basket run; 12 reach it).
- Plan basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 53.6: rounding-stable only, 16 cheaper rows compared; at or above quality 35.6: rounding-stable only, 10 cheaper rows compared; at or above quality 57.3: rounding-stable only (contested by Claude Opus 5.5 (xhigh) on Claude Pro, GPT-6.1 Sol (xhigh) on ChatGPT Pro 500, GPT-6.1 Terra (max) on ChatGPT Pro 500, GPT-6.2 Sol (high) on ChatGPT Pro 500, GPT-6.2 Sol (medium) on ChatGPT Pro 500, GPT-6.2 Sol (xhigh) on ChatGPT Pro 500), 24 cheaper rows compared.
- Plan basis, noise-margin companion (O44; each bar plus 5.1 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 58.7: GPT-6.2 Sol (max) on ChatGPT Pro 500 ($73.18 per basket run); at or above quality 40.7: GPT-6.2 Sol (low) on ChatGPT Pro 500 ($20.13 per basket run); at or above quality 62.4: GPT-6.2 Astra (high) on ChatGPT Pro 500 ($164.20 per basket run).
- Safety-refusal flags (O63; costs and scores unchanged) on these bars' cheapest rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966).
- Plan route flags on these bars' cheapest plan rows: GPT-6.1 Terra (medium) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.2 Astra (high) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.2 Sol (low) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.2 Sol (medium) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.2 Sol (max) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)).
- These outputs compare ranked configurations only; listed families shown with an indicative value (O41) are outside them (O43): MiMo-V2.6-Flash, Muse Ember (max), Muse Ember (xhigh).

Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 3.8 value points (median, 95%) to separate, and 0 of 41 adjacent API ranks and 2 of 41 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 1 at correlation 0.3, 1 at correlation 0.6; Plan 2 at correlation 0.3, 2 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 27 Plan rows on an owner assumption (27 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.9 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise.


**Listed frontier families: indicative value, not ranked and not comparable (O41).** Quality is the mean over the leaves the configuration has, renormalised, with no imputation, so these values cannot be compared with the ranking above.

| Configuration | Missing | Quality (remaining leaves) | Quality coverage | Plan value (indicative) | API value (indicative) | API cost (USD per basket run) | Plan cost (USD per basket run) |
|---|---|---:|---:|---:|---:|---:|---:|
| MiMo-V2.6-Flash | Bug Hunt Bench | 29.8 | 85% | 35.7 | 38.1 | $82.84 | $72.16 |
| Muse Ember (max) | Bug Hunt Bench | 39.9 | 85% | 42.1 | 45.5 | $86.22 | $86.22 |
| Muse Ember (xhigh) | Bug Hunt Bench | 36.6 | 85% | 40.6 | 43.5 | $74.03 | $74.03 |

### Common-leaf ranking (diagnostic): Plan routes and calibration

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `9c122a3ecb672aae`: measured anchors $10.35 to $658.32 from Claude Opus 5.5 (max), Claude Opus 5.5 (high), Claude Opus 5.5 (xhigh), GPT-6 Astra (max), GPT-6 Astra (high), GPT-6 Astra (xhigh), GPT-6.1 Sol (max), GPT-6.1 Sol (high), GPT-6.1 Sol (low), GPT-6.1 Sol (medium), GPT-6.1 Sol (xhigh); anchor ratio 63.6 against the official 63.6. Official Plan anchors are set by GPT-6.1 Sol (low) on ChatGPT Pro 500 (same-model measurement from another effort) at the low end and GPT-6 Astra (max) on ChatGPT Pro 200 (controlled measurement) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| Claude Opus 5.5 (high) ‡ | 52.33 | 52.33 | 0 |
| Claude Opus 5.5 (max) | 50.71 | 50.71 | 0 |
| Claude Opus 5.5 (xhigh) ‡ | 52.61 | 52.61 | 0 |
| GPT-6 Astra (high) ‡ | 47.46 | 47.46 | 0 |
| GPT-6 Astra (max) | 47.75 | 47.75 | 0 |
| GPT-6 Astra (xhigh) ‡ | 49.53 | 49.53 | 0 |
| GPT-6.1 Sol (high) ‡ | 54.08 | 54.08 | 0 |
| GPT-6.1 Sol (low) ‡ | 47.56 | 47.56 | 0 |
| GPT-6.1 Sol (max) | 55.08 | 55.08 | 0 |
| GPT-6.1 Sol (medium) ‡ | 52.97 | 52.97 | 0 |
| GPT-6.1 Sol (xhigh) ‡ | 55.97 | 55.97 | 0 |

Pairwise reversals: none. Largest value change: 0.00 points.

‡ measured on the same model at another effort (an O88 route; measured evidence under O90).

### Common-leaf ranking (diagnostic): interval outputs

**API basis, main workload: frontier.** Not evaluable: none. Competing without a label of its own (E183): Claude Fable 5.2 (max): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (high): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (xhigh): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Haiku 5.5 (xhigh): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor; Claude Haiku 5.5 (high): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor; Claude Haiku 5.5 (low): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor; Claude Haiku 5.5 (medium): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| GPT-6.2 Astra (high) | certified | certified | — | — |
| GPT-6.2 Astra (max) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Astra (xhigh) |
| Gemini 4 Neon (high) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh) |
| GPT-6.2 Sol (max) | certified | certified | — | — |
| Gemini 4 Carbon (high) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Astra (max), Gemini 4 Neon (high), GPT-6.2 Sol (max), Gemini 4 Neon (xhigh), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh) |
| Gemini 4 Neon (xhigh) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Astra (max), GPT-6.2 Astra (xhigh) |
| GPT-6.2 Astra (medium) | certified | certified | — | — |
| GPT-6.2 Sol (high) | certified | certified | — | — |
| Gemini 4 Neon (medium) | disproved | disproved | GPT-6.2 Sol (max) | GPT-6.2 Sol (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.1 Sol (max), GPT-6.1 Sol (xhigh), GPT-6.2 Sol (xhigh) |
| GPT-6.2 Sol (medium) | certified | certified | — | — |
| GPT-6.1 Sol (max) | disproved | disproved | GPT-6.2 Sol (max) | GPT-6.2 Sol (max) |
| Claude Opus 5.5 (max) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Astra (max), Gemini 4 Neon (high), GPT-6.2 Sol (max), Gemini 4 Carbon (high), Gemini 4 Neon (xhigh), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.1 Sol (max), GPT-6 Astra (max), Claude Sonnet 5.5 (max), Claude Fable 5.2 (high), GPT-6 Astra (xhigh), GPT-6.1 Sol (xhigh), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (xhigh) |
| GPT-6.1 Sol (high) | disproved | disproved | GPT-6.2 Sol (high) | GPT-6.2 Sol (high), GPT-6.2 Sol (medium) |
| GPT-6 Astra (max) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Astra (max), Gemini 4 Neon (high), GPT-6.2 Sol (max), Gemini 4 Neon (xhigh), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh) |
| Claude Sonnet 5.5 (max) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Astra (max), Gemini 4 Neon (high), GPT-6.2 Sol (max), Gemini 4 Carbon (high), Gemini 4 Neon (xhigh), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.1 Sol (max), GPT-6 Astra (max), Claude Fable 5.2 (high), GPT-6 Astra (xhigh), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (xhigh) |
| GPT-6.1 Sol (medium) | certified | certified | — | — |
| GPT-6.1 Terra (max) | disproved | disproved | GPT-6.2 Sol (high) | GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.1 Sol (xhigh), GPT-6.2 Sol (xhigh) |
| GPT-6.2 Sol (low) | certified | certified | — | — |
| GPT-6 Astra (high) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), Gemini 4 Neon (high), GPT-6.2 Sol (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), Gemini 4 Neon (medium), GPT-6.2 Sol (medium), GPT-6.1 Sol (max), GPT-6.1 Terra (max), GPT-6.1 Sol (xhigh), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (xhigh) |
| GPT-6.1 Sol (low) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low), GPT-6.1 Terra (medium) |
| Claude Opus 5.5 (high) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Sol (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), Gemini 4 Neon (medium), GPT-6.2 Sol (medium), GPT-6.1 Sol (max), GPT-6.1 Sol (high), GPT-6.1 Terra (max), GPT-6.1 Sol (xhigh), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (xhigh) |
| GPT-6.1 Terra (xhigh) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low) |
| GPT-6.1 Terra (high) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low) |
| GPT-6 Luna (max) | certified | certified | — | — |
| GPT-6.1 Terra (medium) | certified | certified | — | — |
| GPT-6 Luna (xhigh) | certified | certified | — | — |
| GPT-6 Luna (high) | certified | certified | — | — |
| GPT-6 Luna (medium) | certified | certified | — | — |
| Claude Opus 5.5 (xhigh) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Astra (max), Gemini 4 Neon (high), GPT-6.2 Sol (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), Gemini 4 Neon (medium), GPT-6.2 Sol (medium), GPT-6.1 Sol (max), GPT-6.1 Terra (max), GPT-6 Astra (high), GPT-6 Astra (xhigh), GPT-6.1 Sol (xhigh), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (xhigh) |
| GPT-6 Astra (xhigh) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Astra (max), Gemini 4 Neon (high), GPT-6.2 Sol (max), GPT-6.2 Astra (medium), GPT-6.1 Sol (max), GPT-6.2 Astra (xhigh) |
| GPT-6 Luna (low) | certified | certified | — | — |
| GPT-6.1 Sol (xhigh) | disproved | disproved | GPT-6.2 Sol (high) | GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh) |
| GPT-6.1 Terra (low) | certified | certified | — | — |
| GPT-6.2 Astra (xhigh) | certified | certified | — | — |
| GPT-6.2 Sol (xhigh) | certified | certified | — | — | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (medium) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (xhigh) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (high) (14 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (xhigh) (22 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.65 on 42 configurations, uncertain agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

**API basis, main workload: cheapest at or above quality 53.6** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: GPT-6.2 Sol (medium).

Configurations that can be confirmed to qualify: 18 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 19 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 11.7 | certified | certified | disproved |
| GPT-6.2 Astra (max) | 11.1 | certified | certified | disproved |
| Gemini 4 Neon (high) | 6.8 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 6.5 | certified | certified | disproved |
| Gemini 4 Carbon (high) | 5.4 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 8.6 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 7.5 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 3.5 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 0.2 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 1.6 | certified | certified | certified |
| GPT-6.1 Sol (max) | 3.7 | certified | certified | disproved |
| Claude Opus 5.5 (max) | 0.4 | certified | certified | disproved |
| GPT-6.1 Sol (high) | -2.6 | disproved | disproved | disproved |
| GPT-6 Astra (max) | 4.5 | certified | certified | disproved |
| Claude Sonnet 5.5 (max) | 1.6 | certified | certified | disproved |
| GPT-6.1 Sol (medium) | -6.9 | disproved | disproved | disproved |
| GPT-6.1 Terra (max) | 0.0 | disproved | certified | disproved |
| GPT-6.2 Sol (low) | -10.3 | disproved | disproved | disproved |
| GPT-6 Astra (high) | -0.0 | disproved | disproved | disproved |
| GPT-6.1 Sol (low) | -17.9 | disproved | disproved | disproved |
| Claude Opus 5.5 (high) | -5.9 | disproved | disproved | disproved |
| GPT-6.1 Terra (xhigh) | -11.0 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -13.5 | disproved | disproved | disproved |
| GPT-6 Luna (max) | -24.7 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -17.3 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -30.5 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -32.4 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -37.3 | disproved | disproved | disproved |
| Claude Opus 5.5 (xhigh) | -1.2 | disproved | disproved | disproved |
| GPT-6 Astra (xhigh) | 3.7 | certified | certified | disproved |
| GPT-6 Luna (low) | -44.6 | disproved | disproved | disproved |
| GPT-6.1 Sol (xhigh) | 1.5 | certified | certified | disproved |
| GPT-6.1 Terra (low) | -25.1 | disproved | disproved | disproved |
| GPT-6.2 Astra (xhigh) | 12.8 | certified | certified | disproved |
| GPT-6.2 Sol (xhigh) | 3.6 | certified | certified | disproved |

**API basis, main workload: cheapest at or above quality 35.6** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: GPT-6.1 Terra (medium).

Configurations that can be confirmed to qualify: 28 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 29 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 29.7 | certified | certified | disproved |
| GPT-6.2 Astra (max) | 29.0 | certified | certified | disproved |
| Gemini 4 Neon (high) | 24.8 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 24.4 | certified | certified | disproved |
| Gemini 4 Carbon (high) | 23.3 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 26.5 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 25.4 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 21.5 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 18.1 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 19.5 | certified | certified | disproved |
| GPT-6.1 Sol (max) | 21.7 | certified | certified | disproved |
| Claude Opus 5.5 (max) | 18.3 | certified | certified | disproved |
| GPT-6.1 Sol (high) | 15.3 | certified | certified | disproved |
| GPT-6 Astra (max) | 22.5 | certified | certified | disproved |
| Claude Sonnet 5.5 (max) | 19.6 | certified | certified | disproved |
| GPT-6.1 Sol (medium) | 11.1 | certified | certified | disproved |
| GPT-6.1 Terra (max) | 17.9 | certified | certified | disproved |
| GPT-6.2 Sol (low) | 7.6 | certified | certified | disproved |
| GPT-6 Astra (high) | 17.9 | certified | certified | disproved |
| GPT-6.1 Sol (low) | 0.0 | disproved | certified | disproved |
| Claude Opus 5.5 (high) | 12.1 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | 6.9 | certified | certified | disproved |
| GPT-6.1 Terra (high) | 4.5 | certified | certified | disproved |
| GPT-6 Luna (max) | -6.8 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | 0.6 | certified | certified | certified |
| GPT-6 Luna (xhigh) | -12.6 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -14.4 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -19.4 | disproved | disproved | disproved |
| Claude Opus 5.5 (xhigh) | 16.7 | certified | certified | disproved |
| GPT-6 Astra (xhigh) | 21.6 | certified | certified | disproved |
| GPT-6 Luna (low) | -26.7 | disproved | disproved | disproved |
| GPT-6.1 Sol (xhigh) | 19.4 | certified | certified | disproved |
| GPT-6.1 Terra (low) | -7.2 | disproved | disproved | disproved |
| GPT-6.2 Astra (xhigh) | 30.7 | certified | certified | disproved |
| GPT-6.2 Sol (xhigh) | 21.6 | certified | certified | disproved |

**API basis, main workload: cheapest at or above quality 57.3** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: GPT-6.2 Sol (max).

Configurations that can be confirmed to qualify: 9 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 10 configurations that can qualify and 2 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 8.0 | certified | certified | disproved |
| GPT-6.2 Astra (max) | 7.4 | certified | certified | disproved |
| Gemini 4 Neon (high) | 3.1 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 2.7 | certified | certified | certified |
| Gemini 4 Carbon (high) | 1.6 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 4.8 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 3.8 | certified | certified | disproved |
| GPT-6.2 Sol (high) | -0.2 | disproved | disproved | disproved |
| Gemini 4 Neon (medium) | -3.5 | disproved | disproved | disproved |
| GPT-6.2 Sol (medium) | -2.2 | disproved | disproved | disproved |
| GPT-6.1 Sol (max) | 0.0 | disproved | certified | disproved |
| Claude Opus 5.5 (max) | -3.4 | disproved | disproved | disproved |
| GPT-6.1 Sol (high) | -6.3 | disproved | disproved | disproved |
| GPT-6 Astra (max) | 0.8 | certified | certified | disproved |
| Claude Sonnet 5.5 (max) | -2.1 | disproved | disproved | disproved |
| GPT-6.1 Sol (medium) | -10.6 | disproved | disproved | disproved |
| GPT-6.1 Terra (max) | -3.7 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -14.0 | disproved | disproved | disproved |
| GPT-6 Astra (high) | -3.8 | disproved | disproved | disproved |
| GPT-6.1 Sol (low) | -21.7 | disproved | disproved | disproved |
| Claude Opus 5.5 (high) | -9.6 | disproved | disproved | disproved |
| GPT-6.1 Terra (xhigh) | -14.7 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -17.2 | disproved | disproved | disproved |
| GPT-6 Luna (max) | -28.4 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -21.1 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -34.3 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -36.1 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -41.1 | disproved | disproved | disproved |
| Claude Opus 5.5 (xhigh) | -5.0 | disproved | disproved | disproved |
| GPT-6 Astra (xhigh) | -0.1 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -48.4 | disproved | disproved | disproved |
| GPT-6.1 Sol (xhigh) | -2.3 | disproved | disproved | disproved |
| GPT-6.1 Terra (low) | -28.9 | disproved | disproved | disproved |
| GPT-6.2 Astra (xhigh) | 9.0 | certified | certified | disproved |
| GPT-6.2 Sol (xhigh) | -0.1 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

### Common-leaf ranking (diagnostic): scenario shares

The scenario panel is the 42 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261126); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

### API basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Sonnet 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.2% |
| GPT-6.1 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (high) | 0.0% | 0.0% | 5.2% | 0.0% | 0.0% | 32.8% | 31.6% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.5% | 4.0% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.5% | 3.1% |
| GPT-6.2 Astra (xhigh) | 100.0% | 100.0% | 94.8% | 100.0% | 100.0% | 44.2% | 45.5% |
| GPT-6.2 Sol (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.5% | 3.6% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.4% | 8.5% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.4% | 1.1% |
| GPT-6.2 Sol (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.4% | 2.4% |
| Gemini 4 Carbon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### API basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Sonnet 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.4% | 2.3% |
| GPT-6.1 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.5% | 1.2% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 76.8% | 76.9% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 23.6% | 23.7% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 18.0% | 19.0% |
| GPT-6.2 Astra (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 83.4% | 83.9% |
| GPT-6.2 Sol (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 23.2% | 22.6% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 99.8% | 100.0% | 100.0% | 41.9% | 41.5% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 11.7% | 11.7% |
| GPT-6.2 Sol (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 16.7% | 16.7% |
| Gemini 4 Carbon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.3% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.3% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.5% | 0.4% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (high) | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 12.1% | 11.3% |
| Claude Haiku 5.5 (low) | 0.0% | 0.0% | 44.5% | 0.0% | 0.0% | 46.0% | 46.4% |
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 25.7% | 0.0% | 0.0% | 36.6% | 36.7% |
| Claude Haiku 5.5 (xhigh) | 100.0% | 100.0% | 89.3% | 100.0% | 100.0% | 67.1% | 67.5% |
| Claude Opus 5.5 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Sonnet 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.8% | 99.9% |
| GPT-6 Luna (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (max) | 100.0% | 100.0% | 63.7% | 100.0% | 100.0% | 56.1% | 55.4% |
| GPT-6 Luna (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (xhigh) | 100.0% | 100.0% | 99.8% | 100.0% | 100.0% | 79.6% | 79.3% |
| GPT-6.1 Sol (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.4% |
| GPT-6.1 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 11.4% | 11.3% |
| GPT-6.1 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 87.2% | 87.6% |
| GPT-6.1 Sol (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.3% | 8.4% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% | 9.9% | 10.1% |
| GPT-6.1 Terra (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.7% | 99.7% |
| GPT-6.1 Terra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.9% | 2.1% |
| GPT-6.1 Terra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.3% | 99.2% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 30.2% | 0.0% | 0.0% | 37.0% | 36.8% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 90.7% | 90.3% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 20.0% | 20.0% |
| GPT-6.2 Astra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 57.6% | 60.1% |
| GPT-6.2 Astra (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 66.1% | 66.9% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 75.9% | 76.6% |
| GPT-6.2 Sol (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.7% | 99.8% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 74.0% | 74.1% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.9% | 100.0% |
| GPT-6.2 Sol (xhigh) | 100.0% | 100.0% | 69.3% | 100.0% | 100.0% | 45.4% | 46.6% |
| Gemini 4 Carbon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 0.4% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.7% | 1.7% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.02 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 1.35 (+0.00) |
| Claude Fable 5.2 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 0.97 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 1.37 (+0.00) |
| Claude Fable 5.2 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.02 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 1.35 (+0.00) |
| Claude Haiku 5.5 (high) | 0.00 (+0.00) | 0.00 (+0.00) | 0.77 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 1.13 (+0.00) |
| Claude Haiku 5.5 (low) | 0.00 (+0.00) | 0.00 (+0.00) | 0.93 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.87 (+0.00) | 0.87 (+0.00) |
| Claude Haiku 5.5 (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 0.86 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.99 (+0.00) | 1.00 (+0.00) |
| Claude Haiku 5.5 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 0.71 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.23 (+0.00) |
| Claude Opus 5.5 (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.04 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.33 (+0.00) | 1.33 (+0.00) |
| Claude Opus 5.5 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 0.94 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 1.34 (+0.00) |
| Claude Opus 5.5 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 0.94 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 1.36 (+0.00) |
| Claude Sonnet 5.5 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 0.84 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 1.38 (+0.00) |
| GPT-6 Astra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 0.83 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 1.41 (+0.00) |
| GPT-6 Astra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 0.95 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 1.45 (+0.00) |
| GPT-6 Astra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 0.92 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.45 (+0.00) | 1.43 (+0.00) |
| GPT-6 Luna (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.04 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.90 (+0.00) | 0.90 (+0.00) |
| GPT-6 Luna (low) | 0.00 (+0.00) | 0.00 (+0.00) | 0.86 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.48 (+0.00) | 0.47 (+0.00) |
| GPT-6 Luna (max) | 0.00 (+0.00) | 0.00 (+0.00) | 0.93 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.11 (+0.00) | 1.12 (+0.00) |
| GPT-6 Luna (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.07 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.72 (+0.00) | 0.74 (+0.00) |
| GPT-6 Luna (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 0.95 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.97 (+0.00) | 0.96 (+0.00) |
| GPT-6.1 Sol (high) | 0.00 (+0.00) | 0.00 (+0.00) | 0.84 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 1.42 (+0.00) |
| GPT-6.1 Sol (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.11 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.25 (+0.00) |
| GPT-6.1 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.10 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 1.45 (+0.00) |
| GPT-6.1 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 0.88 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 1.38 (+0.00) |
| GPT-6.1 Sol (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.02 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.45 (+0.00) | 1.45 (+0.00) |
| GPT-6.1 Terra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.29 (+0.00) | 1.29 (+0.00) |
| GPT-6.1 Terra (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.29 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.06 (+0.00) | 1.07 (+0.00) |
| GPT-6.1 Terra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 0.75 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.44 (+0.00) | 1.44 (+0.00) |
| GPT-6.1 Terra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 1.24 (+0.00) |
| GPT-6.1 Terra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 0.99 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 1.33 (+0.00) |
| GPT-6.2 Astra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 1.38 (+0.00) |
| GPT-6.2 Astra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.44 (+0.00) | 1.43 (+0.00) |
| GPT-6.2 Astra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.05 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 1.48 (+0.00) |
| GPT-6.2 Astra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 1.38 (+0.00) |
| GPT-6.2 Sol (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.02 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.43 (+0.00) | 1.44 (+0.00) |
| GPT-6.2 Sol (low) | 0.00 (+0.00) | 0.00 (+0.00) | 0.83 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 1.36 (+0.00) |
| GPT-6.2 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.03 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.47 (+0.00) | 1.46 (+0.00) |
| GPT-6.2 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 0.88 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.44 (+0.00) | 1.45 (+0.00) |
| GPT-6.2 Sol (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 0.95 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 1.45 (+0.00) |
| Gemini 4 Carbon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.05 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.35 (+0.00) | 1.36 (+0.00) |
| Gemini 4 Neon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 0.97 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 1.38 (+0.00) |
| Gemini 4 Neon (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.02 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 1.37 (+0.00) |
| Gemini 4 Neon (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.06 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 1.41 (+0.00) |

Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings and O198 published dollar limits; E167): Claude Fable 5.2 (high) on Claude Max 5x, Claude Fable 5.2 (max) on Claude Max 5x, Claude Fable 5.2 (xhigh) on Claude Max 5x, Claude Haiku 5.5 (high) on Claude Pro, Claude Haiku 5.5 (low) on Claude Pro, Claude Haiku 5.5 (medium) on Claude Pro, Claude Haiku 5.5 (xhigh) on Claude Pro, Claude Sonnet 5.5 (max) on Claude Pro, GPT-6 Luna (high) on ChatGPT Pro 500, GPT-6 Luna (low) on ChatGPT Pro 500, GPT-6 Luna (max) on ChatGPT Pro 500, GPT-6 Luna (medium) on ChatGPT Pro 500, GPT-6 Luna (xhigh) on ChatGPT Pro 500, GPT-6.1 Terra (high) on ChatGPT Pro 500, GPT-6.1 Terra (low) on ChatGPT Pro 500, GPT-6.1 Terra (max) on ChatGPT Pro 500, GPT-6.1 Terra (medium) on ChatGPT Pro 500, GPT-6.1 Terra (xhigh) on ChatGPT Pro 500, GPT-6.2 Astra (high) on ChatGPT Pro 500, GPT-6.2 Astra (max) on ChatGPT Pro 500, GPT-6.2 Astra (medium) on ChatGPT Pro 500, GPT-6.2 Astra (xhigh) on ChatGPT Pro 500, GPT-6.2 Sol (high) on ChatGPT Pro 500, GPT-6.2 Sol (low) on ChatGPT Pro 500, GPT-6.2 Sol (max) on ChatGPT Pro 500, GPT-6.2 Sol (medium) on ChatGPT Pro 500, GPT-6.2 Sol (xhigh) on ChatGPT Pro 500 depend on an owner assumption and are unevaluable there (—), never reselected or replaced by API cost.

### Plan basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (high) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (high) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.8% |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (xhigh) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.2% | 1.1% |
| Claude Sonnet 5.5 (max) on Claude Pro | 0.0% | — | — | — | — | — | — |
| GPT-6 Astra (high) on ChatGPT Pro 200 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (max) on ChatGPT Pro 200 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (xhigh) on ChatGPT Pro 200 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (high) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 10.1% | 9.5% |
| GPT-6.1 Sol (low) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 29.0% | 28.5% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.3% | 2.2% |
| GPT-6.1 Sol (xhigh) on ChatGPT Pro 500 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 56.5% | 57.8% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| Gemini 4 Carbon (high) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (high) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Plan basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (high) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (high) on Claude Pro | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 13.7% | 13.5% |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.4% | 1.3% |
| Claude Opus 5.5 (xhigh) on Claude Pro | 0.0% | 0.0% | 2.6% | 0.0% | 0.0% | 17.3% | 18.0% |
| Claude Sonnet 5.5 (max) on Claude Pro | 0.0% | — | — | — | — | — | — |
| GPT-6 Astra (high) on ChatGPT Pro 200 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (max) on ChatGPT Pro 200 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (xhigh) on ChatGPT Pro 200 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.2% |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (high) on ChatGPT Pro 500 | 0.0% | 100.0% | 98.3% | 100.0% | 100.0% | 62.1% | 62.0% |
| GPT-6.1 Sol (low) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 100.0% | 98.7% | 100.0% | 100.0% | 84.3% | 84.2% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 27.0% | 26.7% |
| GPT-6.1 Sol (xhigh) on ChatGPT Pro 500 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 94.0% | 94.1% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| Gemini 4 Carbon (high) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (high) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (high) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (high) on Claude Pro | 0.0% | 100.0% | 92.7% | 100.0% | 100.0% | 64.8% | 65.4% |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 1.6% | 0.0% | 0.0% | 6.5% | 6.4% |
| Claude Opus 5.5 (xhigh) on Claude Pro | 0.0% | 0.0% | 3.0% | 0.0% | 0.0% | 14.2% | 14.0% |
| Claude Sonnet 5.5 (max) on Claude Pro | 0.0% | — | — | — | — | — | — |
| GPT-6 Astra (high) on ChatGPT Pro 200 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.2% | 4.5% |
| GPT-6 Astra (max) on ChatGPT Pro 200 | 0.0% | 100.0% | 98.1% | 100.0% | 100.0% | 42.5% | 44.3% |
| GPT-6 Astra (xhigh) on ChatGPT Pro 200 | 0.0% | 0.0% | 47.3% | 0.0% | 0.0% | 41.8% | 43.2% |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (high) on ChatGPT Pro 500 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 86.5% | 86.1% |
| GPT-6.1 Sol (low) on ChatGPT Pro 500 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 78.1% | 78.6% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Sol (xhigh) on ChatGPT Pro 500 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 92.8% | 93.0% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (low) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (xhigh) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| Gemini 4 Carbon (high) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 5.9% | 6.3% |
| Gemini 4 Neon (high) on API-cost fallback | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 69.3% | 68.4% |
| Gemini 4 Neon (medium) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.6% |
| Gemini 4 Neon (xhigh) on API-cost fallback | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 70.1% | 70.0% |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 5x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 5x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 5x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (high) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Opus 5.5 (high) on Claude Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.04 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.34 (+0.00) | 1.32 (+0.00) |
| Claude Opus 5.5 (max) on Claude Pro | 0.00 (+0.00) | 0.00 (+0.00) | 0.94 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.35 (+0.00) | 1.36 (+0.00) |
| Claude Opus 5.5 (xhigh) on Claude Pro | 0.00 (+0.00) | 0.00 (+0.00) | 0.94 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.35 (+0.00) | 1.35 (+0.00) |
| Claude Sonnet 5.5 (max) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Astra (high) on ChatGPT Pro 200 | 0.00 (+0.00) | 0.00 (+0.00) | 0.82 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.41 (+0.00) | 1.41 (+0.00) |
| GPT-6 Astra (max) on ChatGPT Pro 200 | 0.00 (+0.00) | 0.00 (+0.00) | 0.94 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.43 (+0.00) | 1.46 (+0.00) |
| GPT-6 Astra (xhigh) on ChatGPT Pro 200 | 0.00 (+0.00) | 0.00 (+0.00) | 0.91 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.44 (+0.00) | 1.46 (+0.00) |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Sol (high) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 0.83 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 1.40 (+0.00) |
| GPT-6.1 Sol (low) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.10 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.24 (+0.00) | 1.24 (+0.00) |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.08 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.44 (+0.00) | 1.47 (+0.00) |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 0.87 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 1.37 (+0.00) |
| GPT-6.1 Sol (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.00 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.47 (+0.00) | 1.45 (+0.00) |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (low) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (low) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| Gemini 4 Carbon (high) on API-cost fallback | 0.00 (+0.00) | 0.00 (+0.00) | 1.05 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 1.34 (+0.00) |
| Gemini 4 Neon (high) on API-cost fallback | 0.00 (+0.00) | 0.00 (+0.00) | 0.96 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 1.38 (+0.00) |
| Gemini 4 Neon (medium) on API-cost fallback | 0.00 (+0.00) | 0.00 (+0.00) | 1.02 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 1.35 (+0.00) |
| Gemini 4 Neon (xhigh) on API-cost fallback | 0.00 (+0.00) | 0.00 (+0.00) | 1.04 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.41 (+0.00) | 1.41 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Common-leaf ranking (diagnostic): diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** defined; 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 0.65 (interval 0.41 to 0.84), uncertain agreement; panel (42): Claude Fable 5.2 (max), Claude Fable 5.2 (high), Claude Fable 5.2 (xhigh), Claude Haiku 5.5 (xhigh), Claude Haiku 5.5 (high), Claude Haiku 5.5 (low), Claude Haiku 5.5 (medium), Claude Opus 5.5 (max), Claude Opus 5.5 (high), Claude Opus 5.5 (xhigh), Claude Sonnet 5.5 (max), Gemini 4 Carbon (high), Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6 Astra (max), GPT-6 Astra (high), GPT-6 Astra (xhigh), GPT-6 Luna (max), GPT-6 Luna (high), GPT-6 Luna (low), GPT-6 Luna (medium), GPT-6 Luna (xhigh), GPT-6.1 Sol (max), GPT-6.1 Sol (high), GPT-6.1 Sol (low), GPT-6.1 Sol (medium), GPT-6.1 Sol (xhigh), GPT-6.1 Terra (max), GPT-6.1 Terra (high), GPT-6.1 Terra (low), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh).
- **Rank separability (O39, independent-task approximation):** median separation 3.82 value points (API) and 3.78 (Plan); separable adjacent ranks: API 0 of 41, Plan 2 of 41. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; Vals Vibe Code Bench: Vals' published standard error per record, read as the leaf's SD; AI Coding Daily: judged points over its seven graded projects read as a binomial share of 80 points (an assumption; the board publishes no error).
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.91 (interval 0.81 to 0.98) on 22 rows. Cognition minus AA: mean +0.2 points, largest 3.9.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset +0.2 points (third party minus AA) — API quality 53.6: GPT-6.2 Sol (medium) in all three; API quality 35.6: GPT-6.1 Terra (medium) in all three; API quality 57.3: GPT-6.2 Sol (max) in all three; Plan quality 53.6: GPT-6.2 Sol (medium) in all three; Plan quality 35.6: GPT-6.1 Terra (medium) in all three; Plan quality 57.3: GPT-6.2 Sol (max) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Claude Code -0.08, Codex -0.03, DeepSeek Harness +0.36, Devin CLI -0.10, GitHub Copilot -0.25, Grok Build +0.15, Kimi Code CLI +0.22, Mistral Vibe -0.17, Muse Code +0.70, OpenCode -0.11, Pi -0.48, Qwen Code -0.14, mini-swe-agent -0.08); API ranks with each agent's effect removed: GPT-6.2 Astra (xhigh) 1; GPT-6.2 Astra (high) 2; GPT-6.2 Sol (max) 3; GPT-6.2 Astra (max) 4; GPT-6.2 Sol (high) 5; GPT-6.2 Astra (medium) 6; GPT-6.2 Sol (xhigh) 7; GPT-6.2 Sol (medium) 8; GPT-6.1 Sol (max) 9; GPT-6.1 Sol (xhigh) 10; Gemini 4 Neon (high) 11; Gemini 4 Neon (xhigh) 12; GPT-6.1 Terra (max) 13; GPT-6.1 Sol (high) 14; GPT-6 Astra (xhigh) 15; Gemini 4 Neon (medium) 16; Gemini 4 Carbon (high) 17; GPT-6 Astra (max) 18; GPT-6.1 Sol (medium) 19; Claude Fable 5.2 (max) 20; GPT-6.2 Sol (low) 21; Claude Fable 5.2 (high) 22; GPT-6 Astra (high) 23; Claude Fable 5.2 (xhigh) 24; Claude Sonnet 5.5 (max) 25; GPT-6.1 Terra (xhigh) 26; Claude Opus 5.5 (xhigh) 27; GPT-6.1 Terra (high) 28; Claude Opus 5.5 (max) 29; Claude Opus 5.5 (high) 30; GPT-6.1 Terra (medium) 31; GPT-6.1 Sol (low) 32; Claude Haiku 5.5 (xhigh) 33; GPT-6 Luna (max) 34; GPT-6.1 Terra (low) 35; Claude Haiku 5.5 (high) 36; GPT-6 Luna (xhigh) 37; GPT-6 Luna (high) 38; Claude Haiku 5.5 (medium) 39; GPT-6 Luna (medium) 40; Claude Haiku 5.5 (low) 41; GPT-6 Luna (low) 42. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): GPT-6.2 Astra (high): Codex; GPT-6.2 Astra (max): Codex; GPT-6.2 Sol (max): Codex; Gemini 4 Carbon (high): Antigravity CLI; Gemini 4 Neon (xhigh): Antigravity CLI; GPT-6.2 Astra (medium): Codex; GPT-6.2 Sol (high): Codex; GPT-6.2 Sol (medium): Codex; GPT-6.1 Sol (max): Codex; Claude Opus 5.5 (max): Claude Code; GPT-6 Astra (max): Codex; Claude Sonnet 5.5 (max): Claude Code; GPT-6.1 Terra (max): Codex; GPT-6.2 Sol (low): Codex; GPT-6 Luna (max): Codex; Claude Fable 5.2 (high): Claude Code; Claude Fable 5.2 (max): Claude Code; Claude Fable 5.2 (xhigh): Claude Code; GPT-6.2 Astra (xhigh): Codex; GPT-6.2 Sol (xhigh): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.75 (interval 0.66 to 0.84) on 42 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.78 (interval 0.68 to 0.87) on 42 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.59 (interval 0.44 to 0.72) on 42 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.61 (interval 0.45 to 0.74) on 42 rows.
- **Quality source shares:** AA-run 85%, independent 15%.
- **Non-discriminating leaves:** none.
- **Group drift:** estimated; flagged: none.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): 16 rows move; largest move 3 (GPT-6.2 Sol (low)).
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $43.90 to $9,336.68; 35 rows move; largest move 8 (GPT-6.1 Terra (high)).

- **Basket readiness (E22):** priced leaves cover 68% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: Coding Agent Index, ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 20 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 85% priced quality weight; basket/matched cost-order reversals with separated intervals: 14; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 26 frontier and near-frontier references move API no rank changes (value points per cost doubling 2.12 vs 2.12 frozen); Plan 34 rows move; largest move 12 (GPT-6.1 Terra (medium)) (value points per cost doubling 6.51 vs 4.17 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 55.2 over 29 configurations; cheapest at or above it on the API main workload: not unique; possibly GPT-6.2 Sol (high), GPT-6.2 Sol (medium) (compares 15 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315)).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (10 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 53.9 / 40.1 / 60.0 against 53.6 / 35.6 / 57.3 frozen; anchors rebuilt from its 9 references move API 31 rows move; largest move 5 (GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh)) (value points per cost doubling 2.79 vs 2.12 frozen); Plan 34 rows move; largest move 12 (GPT-6.1 Terra (medium)) (value points per cost doubling 6.51 vs 4.17 frozen).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 53.6: 22 of 42; quality 35.6: 32 of 42; quality 57.3: 12 of 42; the current population would freeze 53.6 / 35.6 / 57.3; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag. Spacing flag: adjacent bars 3.7 quality points apart at the closest, under the 5.1-point noise margin (O44): the ladder's levels are not statistically distinct, so read the noise-margin companions.
- **Token mix (E208):** 38 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 53.6: 19 can qualify, 18 confirmed; GPT-6.2 Sol (medium) confirmed cheapest; quality 35.6: 29 can qualify, 28 confirmed; GPT-6.1 Terra (medium) confirmed cheapest; quality 57.3: 10 can qualify, 9 confirmed; GPT-6.2 Sol (max) confirmed cheapest.
- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 53.6, with the mean score their missing leaves would need: GPT-6.1 Terra (max) (no missing leaf; reporting precision only).
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 53.6: 22 → 22; quality 35.6: 32 → 32; quality 57.3: 12 → 12; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 42; Bug Hunt: Codex CLI 27, Claude Code 11, Antigravity CLI 4.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** GPT-6.2 Astra (high) (6 blocked of 966 attempts); GPT-6.2 Astra (max) (8 blocked of 966 attempts); GPT-6.2 Sol (max) (25 blocked of 966 attempts); GPT-6.2 Astra (medium) (6 blocked of 966 attempts); GPT-6.2 Sol (high) (14 blocked of 966 attempts); GPT-6.2 Sol (medium) (13 blocked of 966 attempts); GPT-6.1 Sol (max) (15 blocked of 966 attempts); Claude Opus 5.5 (max) (77 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6 Astra (max) (13 blocked of 966 attempts); Claude Sonnet 5.5 (45 finished by Claude Opus 4.8 of 966 attempts); GPT-6.2 Sol (low) (6 blocked of 966 attempts); Claude Fable 5.2 (high) (51 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); Claude Fable 5.2 (max) (63 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); Claude Fable 5.2 (xhigh) (55 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Astra (xhigh) (6 blocked of 966 attempts); GPT-6.2 Sol (xhigh) (22 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| AA-Briefcase | 10 rows move; largest move 1 (Claude Fable 5.2 (high), Claude Opus 5.5 (max), Gemini 4 Carbon (high), GPT-6 Astra (max), GPT-6.1 Terra (high), GPT-6.2 Astra (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (xhigh)) | 22 rows move; largest move 3 (Claude Opus 5.5 (xhigh), GPT-6.1 Sol (medium)) | 2.19 |
| GDP.pdf | 5 rows move; largest move 2 (GPT-6.1 Terra (low)) | 12 rows move; largest move 1 (GPT-6 Astra (max), GPT-6 Luna (max), GPT-6.1 Sol (high), GPT-6.1 Sol (low), GPT-6.1 Sol (xhigh), GPT-6.1 Terra (max), GPT-6.1 Terra (low), GPT-6.2 Astra (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (max), GPT-6.2 Sol (low), GPT-6.2 Sol (xhigh)) | 2.07 |
| AutomationBench-AA | 6 rows move; largest move 2 (Claude Haiku 5.5 (xhigh), GPT-6.1 Terra (low)) | 21 rows move; largest move 4 (GPT-6 Astra (xhigh)) | 1.99 |
| Terminal-Bench 4.1 (AA Index run) | 6 rows move; largest move 1 (Claude Haiku 5.5 (low), GPT-6 Luna (medium), GPT-6.2 Astra (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (xhigh)) | 7 rows move; largest move 2 (Claude Fable 5.2 (high)) | 2.14 |
| FrontierCode 2.0 | no rank changes | 14 rows move; largest move 1 (Claude Fable 5.2 (high), Claude Opus 5.5 (high), Claude Sonnet 5.5 (max), Gemini 4 Neon (xhigh), GPT-6 Astra (high), GPT-6 Astra (xhigh), GPT-6 Luna (max), GPT-6.1 Sol (high), GPT-6.1 Sol (low), GPT-6.1 Terra (medium), GPT-6.2 Astra (max), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium)) | 2.16 |
| Terminal-Bench-Science | 6 rows move; largest move 2 (GPT-6.2 Astra (max), GPT-6.2 Astra (medium)) | 18 rows move; largest move 2 (Claude Fable 5.2 (high), Claude Opus 5.5 (max), Claude Opus 5.5 (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (max)) | 2.16 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 75% | evaluated | 21 rows move; largest move 3 (GPT-6.1 Terra (high)) | 31 rows move; largest move 6 (Claude Haiku 5.5 (xhigh)) |
| leave-out:terminalBench | 80% | evaluated | 31 rows move; largest move 4 (Gemini 4 Carbon (high)) | 23 rows move; largest move 6 (GPT-6 Luna (max), GPT-6.1 Terra (medium)) |
| leave-out:bugHunt | 85% | evaluated | 31 rows move; largest move 8 (GPT-6.1 Terra (high)) | 30 rows move; largest move 13 (GPT-6.1 Terra (high)) |
| leave-out:gdpPdf | 93% | evaluated | 17 rows move; largest move 3 (GPT-6.2 Sol (low)) | 28 rows move; largest move 2 (Claude Fable 5.2 (max), Claude Fable 5.2 (high), Claude Haiku 5.5 (xhigh), Gemini 4 Neon (medium), GPT-6 Astra (high), GPT-6.1 Sol (high), GPT-6.1 Sol (low), GPT-6.1 Terra (high)) |
| leave-out:automationBench | 87% | evaluated | 19 rows move; largest move 2 (Claude Haiku 5.5 (medium), Gemini 4 Neon (medium), GPT-6 Astra (max), GPT-6 Astra (high), GPT-6 Luna (medium), GPT-6.1 Terra (max), GPT-6.2 Sol (low)) | 20 rows move; largest move 2 (Claude Haiku 5.5 (high), Claude Haiku 5.5 (medium)) |
| leave-out:omniscience | 90% | evaluated | 10 rows move; largest move 2 (Gemini 4 Neon (medium), GPT-6 Astra (max)) | 24 rows move; largest move 3 (Claude Sonnet 5.5 (max), GPT-6.1 Sol (low)) |
| leave-out:hle | 97% | evaluated | 13 rows move; largest move 2 (GPT-6.2 Astra (max)) | 12 rows move; largest move 2 (Claude Fable 5.2 (max), Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), GPT-6.1 Terra (medium)) |
| leave-out:tbScience | 97% | evaluated | 9 rows move; largest move 2 (Claude Haiku 5.5 (xhigh)) | 16 rows move; largest move 2 (Claude Fable 5.2 (max), Gemini 4 Neon (xhigh), GPT-6.1 Sol (low), GPT-6.1 Terra (medium)) |
| leave-out:critpt | 97% | evaluated | 8 rows move; largest move 1 (Claude Haiku 5.5 (xhigh), Claude Haiku 5.5 (low), Claude Opus 5.5 (max), GPT-6 Luna (max), GPT-6 Luna (medium), GPT-6.1 Terra (high), GPT-6.2 Astra (max), GPT-6.2 Sol (high)) | 8 rows move; largest move 1 (Claude Haiku 5.5 (xhigh), Claude Haiku 5.5 (low), GPT-6 Astra (max), GPT-6 Astra (high), GPT-6 Luna (medium), GPT-6.1 Sol (low), GPT-6.2 Sol (high), GPT-6.2 Sol (medium)) |
| leave-source-out:Artificial Analysis | 15% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | 12 rows move; largest move 3 (Claude Sonnet 5.5 (max)) | 26 rows move; largest move 4 (Claude Sonnet 5.5 (max)) |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | 4 rows move; largest move 1 (Claude Fable 5.2 (high), Claude Haiku 5.5 (low), GPT-6 Luna (medium), GPT-6.2 Sol (low)) |
| api | alternative workload, recalibrated anchors | 6 rows move; largest move 1 (Claude Haiku 5.5 (low), GPT-6 Luna (medium), GPT-6.2 Astra (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (xhigh)) |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 11 rows move; largest move 3 (Claude Haiku 5.5 (xhigh)) |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 7 rows move; largest move 2 (Claude Fable 5.2 (high)) |

### Common-leaf ranking (diagnostic): release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no basis exceeds the clipping allowance |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: cost term offsetting (-48% of value variance); Plan: cost term offsetting (-37% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 38 of 42 plan rows carry a possibly-superseded or expired route: claude-fable-5-2-high@claude-max-5x, claude-fable-5-2-xhigh@claude-max-5x, claude-fable-5-2@claude-max-5x, claude-haiku-5-5-high@claude-pro, claude-haiku-5-5-low@claude-pro, claude-haiku-5-5-medium@claude-pro, claude-haiku-5-5@claude-pro, claude-opus-5-5-high@claude-pro, claude-opus-5-5-xhigh@claude-pro, claude-opus-5-5@claude-pro, claude-sonnet-5-5@claude-pro, gpt-6-astra-high@chatgpt-pro-200, gpt-6-astra-xhigh@chatgpt-pro-200, gpt-6-astra@chatgpt-pro-200, gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6-luna@chatgpt-pro-500, gpt-6.1-sol-high@chatgpt-pro-500, gpt-6.1-sol-low@chatgpt-pro-500, gpt-6.1-sol-medium@chatgpt-pro-500, gpt-6.1-sol-xhigh@chatgpt-pro-500, gpt-6.1-sol@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-low@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.1-terra@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500, gpt-6.2-astra-xhigh@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500, gpt-6.2-sol-high@chatgpt-pro-500, gpt-6.2-sol-low@chatgpt-pro-500, gpt-6.2-sol-medium@chatgpt-pro-500, gpt-6.2-sol-xhigh@chatgpt-pro-500, gpt-6.2-sol@chatgpt-pro-500 |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 24 of 42 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6-luna@chatgpt-pro-500, gpt-6.1-sol-high@chatgpt-pro-500, gpt-6.1-sol-low@chatgpt-pro-500, gpt-6.1-sol-medium@chatgpt-pro-500, gpt-6.1-sol-xhigh@chatgpt-pro-500, gpt-6.1-sol@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-low@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.1-terra@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500, gpt-6.2-astra-xhigh@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500, gpt-6.2-sol-high@chatgpt-pro-500, gpt-6.2-sol-low@chatgpt-pro-500, gpt-6.2-sol-medium@chatgpt-pro-500, gpt-6.2-sol-xhigh@chatgpt-pro-500, gpt-6.2-sol@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | fired | ranked at the published cost; compete in interval outputs and the scenario labels' BlockerSafe test over [C, factor × C] ([C, ∞) without a stated factor, O98) without a label (scenario frequencies draw them at the published cost, O114), and leave the anchor population at the next freeze: claude-haiku-5-5 (up to 5×), claude-haiku-5-5-high (up to 5×), claude-haiku-5-5-low (up to 5×), claude-haiku-5-5-medium (up to 5×) |
| valuation-basis gate (E170) | fired | rows outside the scored valuation outcomes: claude-fable-5-2, claude-fable-5-2-high, claude-fable-5-2-xhigh |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), the three-stage all-provider plan search (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | first v3 release: no previous v3 release to compare |
| ranking coverage (O166) | vacuous | ranks 42 of 45 cohort configurations; first v3 release: no previous v3 release to compare |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: mimo-v2-6-flash, muse-ember, muse-ember-xhigh |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |
| diagnostic ranking (O121) | fired | no label is issued and the gates are disclosed without holding the release |


## Basket cost by component

USD at API rates for the exact configuration; "—" marks a component without an exact cost.

| Configuration | Coding Agent Index | ITBench-AA | AA-Briefcase | GDP.pdf | AutomationBench-AA | Terminal-Bench 4.1 (AA Index run) | FrontierCode 2.0 | Terminal-Bench-Science | Basket cost | Missing admitted components |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (max) | $391.46 | — | $142.46 | $39.64 | $177.83 | $85.37 | $171.30 | $171.73 | $1,179.81 | none |
| GPT-6.1 Sol (max) | $485.12 | — | $210.45 | $41.99 | $195.01 | $120.30 | $149.21 | $233.73 | $1,435.80 | none |
| GPT-6.1 Terra (max) | $492.93 | — | $73.51 | $23.52 | $121.73 | $98.03 | $170.61 | $200.87 | $1,181.20 | none |
| Claude Opus 5.5 (max) | $4,061.44 | $146.00 | $1,915.18 | $155.23 | $938.69 | $865.21 | $1,776.08 | $1,397.97 | $11,109.82 | none |
| Claude Sonnet 5.5 (max) | $3,670.34 | — | $1,863.13 | $79.43 | $678.32 | $834.67 | $1,525.59 | $1,663.25 | $10,314.72 | none |
| GPT-6.2 Astra (max) | $1,647.65 | — | $499.50 | $167.16 | $623.10 | $307.43 | $774.27 | $684.29 | $4,703.39 | none |
| GPT-6 Astra (max) | $2,455.41 | $133.00 | $864.69 | $207.58 | $1,048.30 | $560.88 | $863.12 | $1,223.34 | $7,223.31 | none |
| GPT-6 Luna (max) | $61.88 | — | $15.47 | $2.85 | $23.91 | $15.59 | $23.22 | $31.79 | $174.72 | none |
| Gemini 4 Neon (xhigh) | $2,209.03 | — | $608.91 | $87.50 | $952.12 | $441.97 | $1,141.55 | $1,286.94 | $6,728.02 | none |
| Gemini 4 Carbon (high) | $3,139.52 | — | $742.68 | $84.70 | $1,241.41 | $663.50 | $1,586.41 | $1,398.17 | $8,856.38 | none |

### Valuation basis

Valuation-basis gate (E170): 10 compatible as captured. AA's Index category costs reconcile exactly with the prices AA displays for each configuration at capture, so its applied prices are the prices in force at the release cutoff. Token metering (E176): 10 not published per configuration; AA values cached input at live measurements of each model's typical cache-hit rate. Source intervals (E174): terminalBench: captured, level 95% (tbench.ai: "The whiskers span the 95% confidence interval").

## Plan route selection

The Plan amount is the selected multiple times the cash paid for the fee period (E166), typed by what the measurement establishes; it is not capacity unless it says so. The multiple values only the measured workload's API-equivalent consumption; other plan features are not valued.

| Configuration | Selected route | Plan amount | Basket runs per fee period | Identification | Plan cost (USD per basket run) | Flags | Selection reason |
|---|---|---|---|---|---:|---|---|
| GPT-6.2 Sol (max) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 4.57 per month | unidentified | $109.53 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Sol (max) | ChatGPT Pro 500 $500 · GPT-6.1 Sol (10.772×, measured) | $5,386 per month: measured-workload capacity | 3.75 per month | unidentified | $133.29 | workload-unmatched; possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Terra (max) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 4.56 per month | unidentified | $109.65 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Opus 5.5 (max) | Claude Pro $20 · Opus 5.5 (58.9×, measured) | $1,178 per month: measured-workload capacity | 0.11 per month | unidentified | $188.62 | workload-unmatched; possibly-superseded; valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Sonnet 5.5 (max) | Claude Pro $20 · common Claude assumption (58.9×, assumption) | $1,178 per month: assumed API-equivalent consumption (owner-named transfer) from claude-pro-opus55-semianalysis | 0.11 per month | unidentified | $175.12 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.2 Astra (max) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 1.15 per month | unidentified | $436.63 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Astra (max) | ChatGPT Pro 200 $200 · GPT-6 Astra (14.485×, measured) | $2,897 per month: measured-workload capacity | 0.40 per month | unidentified | $498.68 | workload-unmatched; possibly-superseded; valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (max) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 30.83 per month | unidentified | $16.22 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Gemini 4 Neon (xhigh) | — | — | — | — | $6,728.02 | API-cost fallback: no admitted Plan route; cross-estimand ordering not identified | no eligible route |
| Gemini 4 Carbon (high) | — | — | — | — | $8,856.38 | API-cost fallback: no admitted Plan route; cross-estimand ordering not identified | no eligible route |

### Route alternatives

Every admissible route-measurement pair in comparator order (E171) and the comparator's pick with the selected pair removed (E179). A larger displayed multiple is arithmetic on the measured workload, never a claim that the route is cheaper on the scored workload. Workday-feasible multiple (E15), for the 8 routed rows: not evaluated: no evidenced quota schema for this route.

| Configuration | Admissible pairs | Unidentified | Pairs (multiple, status) | Leave-selected-out choice |
|---|---:|---:|---|---|
| GPT-6.2 Sol (max) | 4 | 4 | chatgpt-pro500-gpt-6.2-sol-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-sol-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.2-sol-common-gpt-assumption (10.55×, value 68.67) |
| GPT-6.1 Sol (max) | 4 | 4 | chatgpt-pro500-gpt61sol-semianalysis (10.772×, selected); chatgpt-plus-gpt61sol-semianalysis (10.55×, not selected by the comparator); chatgpt-pro100-gpt61sol-semianalysis (10.55×, not selected by the comparator); chatgpt-pro200-gpt61sol-semianalysis (10.42×, not selected by the comparator) | chatgpt-plus-gpt61sol-semianalysis (10.55×, value 65.21) |
| GPT-6.1 Terra (max) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-common-gpt-assumption (10.55×, value 64.50) |
| Claude Opus 5.5 (max) | 4 | 4 | claude-pro-opus55-semianalysis (58.9×, selected); claude-max20x-opus55-semianalysis (58.63×, not selected by the comparator); claude-max5x-opus55-semianalysis (57.25×, not selected by the comparator); claude-max20x-opus55-user-reports#m1 (54.2148×, not selected by the comparator) | claude-max5x-opus55-semianalysis (57.25×, value 61.23) |
| Claude Sonnet 5.5 (max) | 3 | 3 | claude-pro-claude-sonnet-5-5-common-opus55-assumption (58.9×, selected); claude-max5x-claude-sonnet-5-5-common-opus55-assumption (57.25×, not selected by the comparator); claude-max20x-claude-sonnet-5-5-common-opus55-assumption (54.2148×, not selected by the comparator) | claude-max5x-claude-sonnet-5-5-common-opus55-assumption (57.25×, value 61.21) |
| GPT-6.2 Astra (max) | 4 | 4 | chatgpt-pro500-gpt-6.2-astra-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.2-astra-common-gpt-assumption (10.55×, value 59.18) |
| GPT-6 Astra (max) | 4 | 4 | chatgpt-pro200-gpt6astra-semianalysis (14.485×, selected); chatgpt-pro500-gpt6astra-semianalysis (13.91×, not selected by the comparator); chatgpt-pro100-gpt6astra-semianalysis (13.22×, not selected by the comparator); chatgpt-plus-gpt6astra-semianalysis (8.1×, not selected by the comparator) | chatgpt-pro500-gpt6astra-semianalysis (13.91×, value 53.98) |
| GPT-6 Luna (max) | 5 | 5 | chatgpt-pro500-gpt-6-luna-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-common-gpt-assumption (10.55×, value 53.27) |

### Route brackets (O144, O146)

A plan meter counts tokens (O126), so a multiple measured on one model or effort is worth the target's price per metered token over the donor's: a Claude transfer (O144) is bracketed by the two models' list prices over the registry's shared token mix, and a same-model cross-effort route (O146) by the two configurations' own Intelligence Index token mixes. Each row is rescored at M × min(1, r) and M × max(1, r) with every other row at its displayed value. ChatGPT transfers are not bracketed (Codex credits are priced per model at API parity, O144). Scores and ranks are unchanged.

1 rows bracketed; 1 change Plan rank within their bracket.

| Plan row | Rule | Price ratio r | Multiple range | Plan value range | Plan rank range |
|---|---|---:|---|---|---|
| Claude Sonnet 5.5 (max) on claude-pro | O144 | 0.500 | 29.45–58.90 | 55.07–61.47 | 5–6 |

### Plan allowance report cells (O71, O81)

72 cells; 1 passes. A cell on a plan the Plan ranking does not list is evidence only (O85).

| Provider | Plan | Model | Unit | Region | Eligible reports | Verdict |
|---|---|---|---|---|---|---|
| Anthropic | Claude (plan redacted) (not listed) | Claude Opus 5.5 | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max (tier not stated; "a Max plan") (not listed) | Claude Opus 5.5 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max (tier unstated) (not listed) | Claude Opus 5.5 | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | Claude Fable 5.2 | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | Claude Fable 5.2 | week | global | 1 of 3 | fails: 1 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | Claude Opus 5.5 | 5h | global | 0 of 2 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max 20x | Claude Opus 5.5 | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | Claude Opus 5.5 | week | global | 2 of 16 | passes |
| Anthropic | Claude Max 20x | Claude Sonnet 5.5 | week | global | 0 of 2 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | — | week | global | 0 of 6 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x / Ultra (not listed) | Claude Opus 5.5 | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | Claude Fable 5.2 | month | global | 1 of 1 | fails: 1 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | Claude Haiku 5.5 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max 5x | Claude Opus 5.5 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max 5x | Claude Opus 5.5 | month | global | 1 of 2 | fails: 1 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | Claude Opus 5.5 | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | Claude Sonnet 5.5 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max 5x | — | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Pro | Claude Fable 5.2 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Pro | Claude Opus 5.5 | 5h | global | 0 of 9 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Pro | Claude Opus 5.5 | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Pro | Claude Opus 5.5 | week | global | 0 of 9 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Pro | — | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Team Premium (not listed) | Claude Opus 5.5 | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Google | Google AI (tier unstated) (not listed) | gemini-4-argon | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Google | Google AI Pro | Gemini 4 Neon | week | global | 1 of 1 | fails: 1 non-provisional report(s) in the current partition |
| Google | Google AI Pro | gemini-4-argon | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| Google | Google AI Pro | gemini-4-hydrogen | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Google | Google AI Ultra 20x | Gemini 4 Carbon | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Google | Google AI Ultra 20x | Gemini 4 Carbon | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Google | Google AI Ultra 5x | Gemini 4 Carbon | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Google | Google AI Ultra 5x | Gemini 4 Neon | month | global | 1 of 1 | fails: 1 non-provisional report(s) in the current partition |
| Google | Google AI Ultra 5x | gemini-4-argon | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Google | Google AI Ultra 5x | gemini-4-argon | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Kimi | Kimi Allegretto (legacy, CN) (not listed) | kimi-k3-1-pro | 5h | CN | 0 of 4 | fails: a 5-hour figure never converts to a billing period (O82) |
| Kimi | Kimi Allegretto (legacy, CN) (not listed) | kimi-k3-1-pro | month | CN | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| Kimi | Kimi Allegretto (legacy, CN) (not listed) | kimi-k3-1-pro | week | CN | 0 of 2 | fails: 0 non-provisional report(s) in the current partition |
| Kimi | Kimi Allegro (legacy, CN) (not listed) | kimi-k3-1-pro | 5h | CN | 0 of 5 | fails: a 5-hour figure never converts to a billing period (O82) |
| Kimi | Kimi Allegro (legacy, CN) (not listed) | kimi-k3-1-pro | month | CN | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Kimi | Kimi Allegro (legacy, CN) (not listed) | kimi-k3-1-pro | week | CN | 0 of 2 | fails: 0 non-provisional report(s) in the current partition |
| Kimi | Kimi Max (new, CN) (not listed) | kimi-k3-1-pro | 5h | CN | 0 of 2 | fails: a 5-hour figure never converts to a billing period (O82) |
| Kimi | Kimi Max (new, CN) (not listed) | kimi-k3-1-pro | month | CN | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Kimi | Kimi Plus | kimi-k3-1-pro | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Kimi | Kimi Plus (new, CN) (not listed) | kimi-k3-1-pro | 5h | CN | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Kimi | Kimi Pro (new, CN) (not listed) | kimi-k3-1-pro | 5h | CN | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Kimi | Kimi Ultra (new, CN) (not listed) | kimi-k3-1-pro | 5h | CN | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Kimi | Kimi legacy plan (tier not stated, CN) (not listed) | kimi-k3-1-pro | 5h | CN | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Kimi | Kimi ¥199 plan (legacy or new not stated, CN) (not listed) | kimi-k3-1-pro | 5h | CN | 0 of 2 | fails: a 5-hour figure never converts to a billing period (O82) |
| MiniMax | MiniMax M Plan (tier unstated) (not listed) | minimax-m3-1-flash | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| MiniMax | MiniMax Token Plan Max (legacy) (not listed) | minimax-m3-1-flash | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| MiniMax | MiniMax Token Plan Max (legacy) (not listed) | minimax-m3-1-flash | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| MiniMax | MiniMax Token Plan lowest tier (legacy) (not listed) | minimax-m3-1-flash | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| MiniMax | MiniMax lowest tier ("lite") (not listed) | — | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT (legacy account, tier unstated) (not listed) | GPT-6.1 Sol | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Plus | GPT-6 Astra | 5h | global | 0 of 2 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | GPT-6 Luna | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | GPT-6 Luna | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Plus | GPT-6.1 Sol | 5h | global | 0 of 4 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | GPT-6.1 Sol | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Plus | GPT-6.1 Terra | 5h | global | 3 of 3 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | GPT-6.2 Sol | 5h | global | 1 of 2 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | gpt-5.6-luna-low | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | gpt-5.6-luna-low | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro (tier unstated) (not listed) | GPT-6 Astra | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro 100 | GPT-6 Astra | week | global | 0 of 4 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro 100 | GPT-6.1 Sol | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro 200 (grandfathered 20x) | GPT-6 Astra | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro 200 (grandfathered 20x) | GPT-6.1 Sol | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro 500 | GPT-6 Astra | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro 500 | GPT-6.1 Sol | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Xiaomi | MiMo Token Plan Lite | mimo-v2-6-pro | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Xiaomi | MiMo Token Plan Max | mimo-v2-6-pro | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |

### Measured-only Plan view

Admission: measurement candidates of grade controlled (exact effort, or the same model at another effort, O90) or concordant reports (no owner assumption of any kind, no diagnostics). Selection: the official selector (E111, E88, E85, then the most favorable plan, O219) rerun among the admitted candidates. Panel: rows with an admitted measured candidate; others listed as 'no measured route' (no API fallback).

| Configuration | Status | Route | Plan cost | Value | Rank |
|---|---|---|---:|---:|---:|
| GPT-6.1 Sol (max) | measured, target-workload unmatched | chatgpt-pro500-gpt61sol-semianalysis | $133.29 | 65.41 | 1 |
| Claude Opus 5.5 (max) | measured, target-workload unmatched | claude-pro-opus55-semianalysis | $188.62 | 61.49 | 2 |
| GPT-6 Astra (max) | measured, target-workload unmatched | chatgpt-pro200-gpt6astra-semianalysis | $498.68 | 54.35 | 3 |
| Claude Sonnet 5.5 (max) | no measured route | — | — | — | — |
| GPT-6 Luna (max) | no measured route | — | — | — | — |
| GPT-6.1 Terra (max) | no measured route | — | — | — | — |
| GPT-6.2 Astra (max) | no measured route | — | — | — | — |
| GPT-6.2 Sol (max) | no measured route | — | — | — | — |
| Gemini 4 Carbon (high) | no measured route | — | — | — | — |
| Gemini 4 Neon (xhigh) | no measured route | — | — | — | — |

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `2774ca1a24867d8c`: measured anchors $66.65 to $997.35 from Claude Opus 5.5 (max), GPT-6 Astra (max), GPT-6.1 Sol (max); anchor ratio 15.0 against the official 15.0. Official Plan anchors are set by GPT-6.1 Sol (max) on ChatGPT Pro 500 (controlled measurement) at the low end and GPT-6 Astra (max) on ChatGPT Pro 200 (controlled measurement) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| Claude Opus 5.5 (max) | 61.49 | 61.49 | 0 |
| GPT-6 Astra (max) | 54.35 | 54.35 | 0 |
| GPT-6.1 Sol (max) | 65.41 | 65.41 | 0 |

Pairwise reversals: none. Largest value change: 0.00 points.

## Interval outputs

**API basis, main workload: frontier.** Not evaluable: none.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| GPT-6.2 Astra (max) | certified | certified | — | — |
| GPT-6.2 Sol (max) | certified | certified | — | — |
| Gemini 4 Carbon (high) | disproved | disproved | GPT-6.2 Astra (max) | GPT-6.2 Astra (max), Gemini 4 Neon (xhigh) |
| Gemini 4 Neon (xhigh) | disproved | disproved | GPT-6.2 Astra (max) | GPT-6.2 Astra (max) |
| GPT-6.1 Sol (max) | disproved | disproved | GPT-6.2 Sol (max) | GPT-6.2 Sol (max) |
| Claude Opus 5.5 (max) | disproved | disproved | GPT-6.2 Astra (max) | GPT-6.2 Astra (max), GPT-6.2 Sol (max), Gemini 4 Carbon (high), Gemini 4 Neon (xhigh), GPT-6.1 Sol (max), GPT-6 Astra (max) |
| GPT-6 Astra (max) | disproved | disproved | GPT-6.2 Astra (max) | GPT-6.2 Astra (max), GPT-6.2 Sol (max), Gemini 4 Neon (xhigh) |
| Claude Sonnet 5.5 (max) | disproved | disproved | GPT-6.2 Astra (max) | GPT-6.2 Astra (max), GPT-6.2 Sol (max), Gemini 4 Carbon (high), Gemini 4 Neon (xhigh), GPT-6.1 Sol (max), GPT-6 Astra (max) |
| GPT-6.1 Terra (max) | disproved | disproved | GPT-6.2 Sol (max) | GPT-6.2 Sol (max) |
| GPT-6 Luna (max) | certified | certified | — | — | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (max) (8 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966).

**API basis, main workload: cheapest at or above quality 62.4** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: GPT-6.2 Sol (max).

Configurations that can be confirmed to qualify: 5 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).

Bar comparison: compares 6 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (max) | 6.6 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 2.2 | certified | certified | certified |
| Gemini 4 Carbon (high) | 2.5 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 5.5 | certified | certified | disproved |
| GPT-6.1 Sol (max) | 0.0 | disproved | certified | disproved |
| Claude Opus 5.5 (max) | -0.9 | disproved | disproved | disproved |
| GPT-6 Astra (max) | 1.5 | certified | certified | disproved |
| Claude Sonnet 5.5 (max) | -1.9 | disproved | disproved | disproved |
| GPT-6.1 Terra (max) | -3.4 | disproved | disproved | disproved |
| GPT-6 Luna (max) | -24.7 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 60.5** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: GPT-6.2 Sol (max).

Configurations that can be confirmed to qualify: 7 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).

Bar comparison: compares 8 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (max) | 8.5 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 4.1 | certified | certified | certified |
| Gemini 4 Carbon (high) | 4.4 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 7.3 | certified | certified | disproved |
| GPT-6.1 Sol (max) | 1.9 | certified | certified | disproved |
| Claude Opus 5.5 (max) | 0.9 | certified | certified | disproved |
| GPT-6 Astra (max) | 3.4 | certified | certified | disproved |
| Claude Sonnet 5.5 (max) | 0.0 | disproved | certified | disproved |
| GPT-6.1 Terra (max) | -1.5 | disproved | disproved | disproved |
| GPT-6 Luna (max) | -22.8 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 64.6** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 3 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Astra (max): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (low); GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).

Bar comparison: compares 4 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (max) | 4.4 | certified | certified | certified |
| GPT-6.2 Sol (max) | 0.0 | disproved | certified | certified |
| Gemini 4 Carbon (high) | 0.3 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 3.3 | certified | certified | disproved |
| GPT-6.1 Sol (max) | -2.2 | disproved | disproved | disproved |
| Claude Opus 5.5 (max) | -3.1 | disproved | disproved | disproved |
| GPT-6 Astra (max) | -0.7 | disproved | disproved | disproved |
| Claude Sonnet 5.5 (max) | -4.1 | disproved | disproved | disproved |
| GPT-6.1 Terra (max) | -5.6 | disproved | disproved | disproved |
| GPT-6 Luna (max) | -26.9 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

## Scenario shares

The scenario panel is the 10 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261126); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

### API basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Sonnet 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 5.7% | 5.5% |
| GPT-6.1 Terra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 0.2% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.2% | 2.6% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 91.8% | 91.7% |
| Gemini 4 Carbon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### API basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Sonnet 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 88.3% | 87.5% |
| GPT-6.1 Terra (max) | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 28.2% | 29.0% |
| GPT-6.2 Astra (max) | 100.0% | 100.0% | 99.4% | 100.0% | 100.0% | 78.8% | 78.6% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.9% | 99.9% |
| Gemini 4 Carbon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.8% | 5.0% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Sonnet 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.2% |
| GPT-6 Luna (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 15.6% | 15.9% |
| GPT-6.1 Terra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.4% |
| GPT-6.2 Astra (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 97.7% | 98.1% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Carbon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.9% | 0.8% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% | 30.2% | 29.8% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 5.5 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.08 (+0.00) | 1.08 (+0.00) |
| Claude Sonnet 5.5 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.06 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.10 (+0.00) | 1.12 (+0.00) |
| GPT-6 Astra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 1.12 (+0.00) |
| GPT-6 Luna (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.02 (+0.00) | 1.01 (+0.00) |
| GPT-6.1 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.14 (+0.00) |
| GPT-6.1 Terra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.05 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 1.13 (+0.00) |
| GPT-6.2 Astra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.10 (+0.00) | 1.10 (+0.00) |
| GPT-6.2 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.10 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.13 (+0.00) |
| Gemini 4 Carbon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.08 (+0.00) | 1.07 (+0.00) |
| Gemini 4 Neon (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.07 (+0.00) | 1.09 (+0.00) |

Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings and O198 published dollar limits; E167): Claude Sonnet 5.5 (max) on Claude Pro, GPT-6 Luna (max) on ChatGPT Pro 500, GPT-6.1 Terra (max) on ChatGPT Pro 500, GPT-6.2 Astra (max) on ChatGPT Pro 500, GPT-6.2 Sol (max) on ChatGPT Pro 500 depend on an owner assumption and are unevaluable there (—), never reselected or replaced by API cost.

### Plan basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 0.5% |
| Claude Sonnet 5.5 (max) on Claude Pro | 0.0% | — | — | — | — | — | — |
| GPT-6 Astra (max) on ChatGPT Pro 200 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.3% | 99.5% |
| GPT-6.1 Terra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| Gemini 4 Carbon (high) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Plan basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Claude Sonnet 5.5 (max) on Claude Pro | 0.0% | — | — | — | — | — | — |
| GPT-6 Astra (max) on ChatGPT Pro 200 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.7% | 98.7% |
| GPT-6 Luna (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Terra (max) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| Gemini 4 Carbon (high) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.3% | 1.3% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 27.6% | 0.0% | 0.0% | 32.1% | 32.4% |
| Claude Sonnet 5.5 (max) on Claude Pro | 0.0% | — | — | — | — | — | — |
| GPT-6 Astra (max) on ChatGPT Pro 200 | 0.0% | 100.0% | 99.7% | 100.0% | 100.0% | 70.7% | 71.2% |
| GPT-6 Luna (max) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Terra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| Gemini 4 Carbon (high) on API-cost fallback | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.5% | 6.6% |
| Gemini 4 Neon (xhigh) on API-cost fallback | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 96.5% | 96.7% |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Opus 5.5 (max) on Claude Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.08 (+0.00) | 1.08 (+0.00) |
| Claude Sonnet 5.5 (max) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Astra (max) on ChatGPT Pro 200 | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.12 (+0.00) | 1.12 (+0.00) |
| GPT-6 Luna (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 1.15 (+0.00) |
| GPT-6.1 Terra (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| Gemini 4 Carbon (high) on API-cost fallback | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.07 (+0.00) | 1.08 (+0.00) |
| Gemini 4 Neon (xhigh) on API-cost fallback | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.08 (+0.00) | 1.08 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 62.4 | GPT-6.2 Sol (max) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes |
| quality 60.5 | GPT-6.2 Sol (max) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes |
| quality 64.6 | GPT-6.2 Astra (max) | not scenario-supported | 49.4% to 50.6% | UU not met, UH not met, HU not met, HH not met | no |
| quality 64.6 | GPT-6.2 Sol (max) | not scenario-supported | 49.1% to 49.5% | UU not met, UH not met, HU not met, HH not met | no | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966).

## Diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** defined; 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 1.00 (interval 1.00 to 1.00); panel (10): Claude Opus 5.5 (max), Claude Sonnet 5.5 (max), Gemini 4 Carbon (high), Gemini 4 Neon (xhigh), GPT-6 Astra (max), GPT-6 Luna (max), GPT-6.1 Sol (max), GPT-6.1 Terra (max), GPT-6.2 Astra (max), GPT-6.2 Sol (max).
- **Rank separability (O39, independent-task approximation):** median separation 3.09 value points (API) and 3.10 (Plan); separable adjacent ranks: API 1 of 9, Plan 3 of 9. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; Vals Vibe Code Bench: Vals' published standard error per record, read as the leaf's SD; AI Coding Daily: judged points over its seven graded projects read as a binomial share of 80 points (an assumption; the board publishes no error).
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.91 (interval 0.81 to 0.98) on 22 rows. Cognition minus AA: mean +0.2 points, largest 3.9.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset +0.2 points (third party minus AA) — API quality 62.4: GPT-6.2 Sol (max) in all three; API quality 60.5: GPT-6.2 Sol (max) in all three; API quality 64.6: GPT-6.2 Sol (max) in all three; Plan quality 62.4: GPT-6.2 Sol (max) in all three; Plan quality 60.5: GPT-6.2 Sol (max) in all three; Plan quality 64.6: GPT-6.2 Sol (max) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Claude Code -0.08, Codex -0.03, DeepSeek Harness +0.36, Devin CLI -0.10, GitHub Copilot -0.25, Grok Build +0.15, Kimi Code CLI +0.22, Mistral Vibe -0.17, Muse Code +0.70, OpenCode -0.11, Pi -0.48, Qwen Code -0.14, mini-swe-agent -0.08); API ranks with each agent's effect removed: GPT-6.2 Sol (max) 1; GPT-6.1 Sol (max) 2; GPT-6.2 Astra (max) 3; GPT-6.1 Terra (max) 4; Gemini 4 Neon (xhigh) 5; GPT-6 Astra (max) 6; Gemini 4 Carbon (high) 7; GPT-6 Luna (max) 8; Claude Opus 5.5 (max) 9; Claude Sonnet 5.5 (max) 10. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): GPT-6.2 Astra (max): Codex; GPT-6.2 Sol (max): Codex; Gemini 4 Carbon (high): Antigravity CLI; Gemini 4 Neon (xhigh): Antigravity CLI; GPT-6.1 Sol (max): Codex; Claude Opus 5.5 (max): Claude Code; GPT-6 Astra (max): Codex; Claude Sonnet 5.5 (max): Claude Code; GPT-6.1 Terra (max): Codex; GPT-6 Luna (max): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.69 (interval 0.28 to 1.00) on 10 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.91 (interval 0.68 to 1.00) on 10 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.87 (interval 0.45 to 1.00) on 10 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.51 (interval -0.07 to 0.90) on 10 rows.
- **Quality source shares:** AA-run 69%, independent 31%.
- **Non-discriminating leaves:** gdpPdf.
- **Group drift:** estimated; flagged: none.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): 4 rows move; largest move 1 (Claude Opus 5.5 (max), Gemini 4 Carbon (high), GPT-6 Astra (max), GPT-6 Luna (max)).
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $539.65 to $20,788.46; 2 rows move; largest move 1 (GPT-6.1 Terra (max), GPT-6.2 Astra (max)).

- **Basket readiness (E22):** priced leaves cover 52% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 10 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 69% priced quality weight; basket/matched cost-order reversals with separated intervals: 6; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 6 frontier and near-frontier references move API 2 rows move; largest move 1 (GPT-6.1 Terra (max), GPT-6.2 Astra (max)) (value points per cost doubling 4.78 vs 3.13 frozen); Plan 9 rows move; largest move 3 (GPT-6 Astra (max)) (value points per cost doubling 10.00 vs 6.40 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 64.6 over 6 configurations; cheapest at or above it on the API main workload: not unique; possibly GPT-6.2 Astra (max), GPT-6.2 Sol (max) (compares 4 configurations that can qualify).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (5 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 64.9 / 64.6 / 67.9 against 62.4 / 60.5 / 64.6 frozen; anchors rebuilt from its 5 references move API 2 rows move; largest move 1 (GPT-6.1 Terra (max), GPT-6.2 Astra (max)) (value points per cost doubling 4.78 vs 3.13 frozen); Plan anchors unavailable: fewer than 2 measured references (O157).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 62.4: 6 of 10; quality 60.5: 8 of 10; quality 64.6: 4 of 10; the current population would freeze 62.4 / 60.5 / 64.6; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag. Spacing flag: adjacent bars 1.9 quality points apart at the closest, under the 4.2-point noise margin (O44): the ladder's levels are not statistically distinct, so read the noise-margin companions.
- **Token mix (E208):** 8 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 62.4: 6 can qualify, 5 confirmed; GPT-6.2 Sol (max) confirmed cheapest; quality 60.5: 8 can qualify, 7 confirmed; GPT-6.2 Sol (max) confirmed cheapest; quality 64.6: 4 can qualify, 3 confirmed; possibly cheapest GPT-6.2 Astra (max), GPT-6.2 Sol (max).
- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 62.4, with the mean score their missing leaves would need: GPT-6.1 Sol (max) (no missing leaf; reporting precision only).
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 62.4: 6 → 6; quality 60.5: 8 → 8; quality 64.6: 4 → 4; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 10; Bug Hunt: Codex CLI 6, Antigravity CLI 2, Claude Code 2.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** GPT-6.2 Astra (max) (8 blocked of 966 attempts); GPT-6.2 Sol (max) (25 blocked of 966 attempts); GPT-6.1 Sol (max) (15 blocked of 966 attempts); Claude Opus 5.5 (max) (77 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6 Astra (max) (13 blocked of 966 attempts); Claude Sonnet 5.5 (45 finished by Claude Opus 4.8 of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| Coding Agent Index | no rank changes | 2 rows move; largest move 1 (GPT-6.1 Sol (max), GPT-6.1 Terra (max)) | 3.14 |
| AA-Briefcase | no rank changes | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) | 3.18 |
| GDP.pdf | no rank changes | no rank changes | 3.13 |
| AutomationBench-AA | no rank changes | no rank changes | 3.10 |
| Terminal-Bench 4.1 (AA Index run) | no rank changes | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) | 3.12 |
| FrontierCode 2.0 | 2 rows move; largest move 1 (Gemini 4 Carbon (high), GPT-6 Astra (max)) | no rank changes | 3.15 |
| Terminal-Bench-Science | no rank changes | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) | 3.09 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 83% | evaluated | 4 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max), Gemini 4 Carbon (high), GPT-6 Astra (max)) | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) |
| leave-out:terminalBench | 88% | evaluated | 2 rows move; largest move 1 (Gemini 4 Carbon (high), GPT-6 Luna (max)) | 2 rows move; largest move 1 (GPT-6 Astra (max), GPT-6 Luna (max)) |
| leave-out:bugHunt | 91% | evaluated | 4 rows move; largest move 1 (Claude Opus 5.5 (max), Gemini 4 Carbon (high), GPT-6 Astra (max), GPT-6 Luna (max)) | 4 rows move; largest move 1 (GPT-6 Astra (max), GPT-6 Luna (max), GPT-6.1 Sol (max), GPT-6.1 Terra (max)) |
| leave-out:vibeCode | 94% | evaluated | no rank changes | no rank changes |
| leave-out:livebench2Overall | 83% | evaluated | 6 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max), Gemini 4 Carbon (high), GPT-6 Astra (max), GPT-6.1 Sol (max), GPT-6.2 Astra (max)) | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) |
| leave-out:gdpPdf | 93% | evaluated | 4 rows move; largest move 1 (Claude Opus 5.5 (max), Gemini 4 Carbon (high), GPT-6 Astra (max), GPT-6 Luna (max)) | no rank changes |
| leave-out:automationBench | 87% | evaluated | no rank changes | no rank changes |
| leave-out:omniscience | 90% | evaluated | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) |
| leave-out:hle | 97% | evaluated | no rank changes | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) |
| leave-out:tbScience | 97% | evaluated | no rank changes | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) |
| leave-out:critpt | 97% | evaluated | no rank changes | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) |
| leave-source-out:Artificial Analysis | 31% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | no rank changes |
| api | alternative workload, recalibrated anchors | no rank changes |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Claude Sonnet 5.5 (max)) |

## Release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no basis exceeds the clipping allowance |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | passed | cost's value-variance allocation lies within 0-100% on both bases |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 8 of 10 plan rows carry a possibly-superseded or expired route: claude-opus-5-5@claude-pro, claude-sonnet-5-5@claude-pro, gpt-6-astra@chatgpt-pro-200, gpt-6-luna@chatgpt-pro-500, gpt-6.1-sol@chatgpt-pro-500, gpt-6.1-terra@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500, gpt-6.2-sol@chatgpt-pro-500 |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 5 of 10 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6-luna@chatgpt-pro-500, gpt-6.1-sol@chatgpt-pro-500, gpt-6.1-terra@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500, gpt-6.2-sol@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | passed | no AA cost note names an omitted pricing term |
| valuation-basis gate (E170) | passed | every ranked row is compatible as captured or after evidenced revaluation |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), the three-stage all-provider plan search (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | first v3 release: no previous v3 release to compare |
| ranking coverage (O166) | vacuous | ranks 10 of 45 cohort configurations; first v3 release: no previous v3 release to compare |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: gpt-6.2-astra-high, gemini-4-neon-high, gpt-6.2-astra-medium, gpt-6.2-sol-high, gemini-4-neon-medium, gpt-6.2-sol-medium, gpt-6.1-sol-high, gpt-6.1-sol-medium, gpt-6.2-sol-low, gpt-6-astra-high, gpt-6.1-sol-low, claude-opus-5-5-high, gpt-6.1-terra-xhigh, gpt-6.1-terra-high, claude-haiku-5-5-high, gpt-6.1-terra-medium, claude-haiku-5-5-medium, gpt-6-luna-xhigh, gpt-6-luna-high, gpt-6-luna-medium, claude-fable-5-2-high, claude-fable-5-2, claude-fable-5-2-xhigh, claude-haiku-5-5-low, claude-haiku-5-5, claude-opus-5-5-xhigh, gpt-6-astra-xhigh, gpt-6-luna-low, gpt-6.1-sol-xhigh, gpt-6.1-terra-low, gpt-6.2-astra-xhigh, gpt-6.2-sol-xhigh, mimo-v2-6-flash, muse-ember, muse-ember-xhigh |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |
