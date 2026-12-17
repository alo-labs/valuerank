# ValueRank v3.13.0 Scores

**Updated:** December 17, 2026 · methodology 3.11.0 · SDLC basket v1 · anchor version `v3-2026-12-17-a14-common`

Value = 25% × cost score + 75% × quality. Costs are USD per basket run; the cost score is log-scaled against the frozen anchors of the row's workload (see [methodology.md](methodology.md)).

## Ranking

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [Muse Ember 1.1 (max)](https://valuerank.alolabs.dev/models/muse-ember-1-1/) | 1 | 60.67 | 85.99 | 1 | 56.65 | 69.89 | 52.23 | 100% | main |
| [GPT-6.2 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-medium/) | 2 | 55.07 | 46.68 | 7 | 54.63 | 44.91 | 57.87 | 100% | main |
| [GPT-6.2 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-high/) | 3 | 55.01 | 41.57 | 5 | 55.07 | 41.78 | 59.50 | 100% | main |
| [GPT-6.2 Sol (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-xhigh/) | 4 | 54.44 | 38.84 | 6 | 54.76 | 40.10 | 59.64 | 100% | main |
| [GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/) | 5 | 54.39 | 31.75 | 4 | 55.40 | 35.75 | 61.94 | 100% | main |
| [Gemini 4 Neon (high)](https://valuerank.alolabs.dev/models/gemini-4-neon-high/) | 6 | 53.57 | 24.20 | 11 | 52.60 | 20.36 | 63.35 | 100% | main |
| [GPT-6.2 Astra (high)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-high/) | 7 | 53.21 | 13.71 | 3 | 56.22 | 25.73 | 66.38 | 100% | main |
| [GPT-6.2 Astra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-xhigh/) | 8 | 53.06 | 10.39 | 2 | 56.39 | 23.69 | 67.29 | 100% | main |
| [Gemini 4 Neon (medium)](https://valuerank.alolabs.dev/models/gemini-4-neon-medium/) | 9 | 51.99 | 36.48 | 13 | 49.85 | 27.88 | 57.17 | 100% | main |
| [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 10 | 51.85 | 14.01 | 12 | 51.88 | 14.10 | 64.47 | 100% | main |
| [GPT-6.2 Astra (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-medium/) | 11 | 51.83 | 18.65 | 8 | 54.35 | 28.76 | 62.89 | 100% | main |
| [GPT-6.1 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-1-sol/) | 12 | 50.61 | 23.97 | 10 | 52.62 | 32.03 | 59.48 | 100% | main |
| [GPT-6.2 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-low/) | 13 | 50.26 | 57.83 | 15 | 48.74 | 51.75 | 47.74 | 100% | main |
| [GPT-6.2 Astra (max)](https://valuerank.alolabs.dev/models/gpt-6-2-astra/) | 14 | 50.25 | 2.66 | 9 | 54.33 | 18.96 | 66.12 | 100% | main |
| [Claude Fable 5.2 (high)](https://valuerank.alolabs.dev/models/claude-fable-5-2-high/) | 15 | 49.28 | 15.14 | 17 | 47.87 | 9.51 | 60.66 | 100% | main |
| [GPT-6.1 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-sol-medium/) | 16 | 49.14 | 44.51 | 14 | 49.17 | 44.62 | 50.69 | 100% | main |
| [Claude Fable 5.2 (max)](https://valuerank.alolabs.dev/models/claude-fable-5-2/) | 17 | 48.15 | 0.00 | 16 | 48.15 | 0.00 | 64.21 | 100% | main |
| [Claude Fable 5.2 (xhigh)](https://valuerank.alolabs.dev/models/claude-fable-5-2-xhigh/) | 18 | 47.45 | 5.25 | 18 | 47.00 | 3.45 | 61.52 | 100% | main |
| [GPT-6.1 Terra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-xhigh/) | 19 | 47.21 | 47.63 | 19 | 46.94 | 46.53 | 47.08 | 100% | main |
| [GPT-6.1 Terra (high)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-high/) | 20 | 47.02 | 54.35 | 20 | 46.10 | 50.66 | 44.57 | 100% | main |
| [Claude Opus 5.5 (max)](https://valuerank.alolabs.dev/models/claude-opus-5-5/) | 21 | 46.80 | 14.40 | 21 | 45.35 | 8.59 | 57.60 | 100% | main |
| [GPT-6.1 Terra (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-medium/) | 22 | 46.14 | 60.48 | 22 | 44.62 | 54.42 | 41.35 | 100% | main |
| [Claude Haiku 5.5 (xhigh)](https://valuerank.alolabs.dev/models/claude-haiku-5-5/) | 23 | 42.98 | 61.66 | 24 | 36.96 | 37.58 | 36.75 | 100% | main |
| [Claude Haiku 5.5 (low)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-low/) | 24 | 42.56 | 100.00 | 28 | 33.23 | 62.66 | 23.42 | 100% | main |
| [Claude Haiku 5.5 (medium)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-medium/) | 25 | 41.67 | 84.47 | 26 | 33.44 | 51.57 | 27.40 | 100% | main |
| [GPT-6 Luna (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-luna-xhigh/) | 26 | 40.71 | 73.09 | 23 | 37.98 | 62.15 | 29.92 | 100% | main |
| [GPT-6 Luna (high)](https://valuerank.alolabs.dev/models/gpt-6-luna-high/) | 27 | 38.97 | 80.92 | 25 | 35.48 | 66.96 | 24.99 | 100% | main |
| [GPT-6 Luna (medium)](https://valuerank.alolabs.dev/models/gpt-6-luna-medium/) | 28 | 37.84 | 90.67 | 27 | 33.41 | 72.94 | 20.23 | 100% | main |
| [GPT-6 Luna (low)](https://valuerank.alolabs.dev/models/gpt-6-luna-low/) | 29 | 34.15 | 100.00 | 29 | 32.00 | 91.41 | 12.20 | 100% | main |

## Not ranked

| Model | Reasons |
|---|---|
| GPT-6.3 Astra (high) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no VulcanBench Frontier v4 (archived) |
| GPT-6.3 Astra (max) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |
| GPT-6.3 Astra (medium) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no VulcanBench Frontier v4 (archived) |
| GPT-6.3 Astra (persistent) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no Bug Hunt Bench, AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |
| GPT-6.3 Astra (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived) |
| Gemini 4 Carbon | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived) |
| Muse Ember (max) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |
| Muse Ember (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no Bug Hunt Bench, AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |
| Tencent Hy4 Flash | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |

## Quality leaf scores

Each leaf's score z on its fixed 0–100 anchors; "—" marks a leaf with no eligible exact-configuration result.

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | VulcanBench Frontier v4 (archived) | GDP.pdf (AA) | AutomationBench-AA | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | CritPt v2 (hard subset) | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Muse Ember 1.1 (max) | 29.7 | 54.0 | 67.5 | 84.6 | 27.4 | 71.6 | 53.4 | 29.0 | 27.1 | 46.5 | 52.23 | no |
| GPT-6.2 Sol (medium) | 41.4 | 53.5 | 60.5 | 88.9 | 29.2 | 70.3 | 67.1 | 50.7 | 60.5 | 64.0 | 57.87 | no |
| GPT-6.2 Sol (high) | 40.2 | 58.1 | 65.2 | 88.9 | 28.8 | 69.9 | 69.2 | 58.3 | 67.6 | 61.5 | 59.50 | no |
| GPT-6.2 Sol (xhigh) | 42.8 | 55.1 | 64.5 | 89.0 | 28.4 | 70.6 | 69.3 | 61.8 | 66.7 | 62.5 | 59.64 | no |
| GPT-6.2 Sol (max) | 44.4 | 60.1 | 70.5 | 88.7 | 30.0 | 71.3 | 70.2 | 64.0 | 67.6 | 62.5 | 61.94 | no |
| Gemini 4 Neon (high) | 43.3 | 63.6 | 64.2 | 87.9 | 33.4 | 79.2 | 76.9 | 68.4 | 65.7 | 59.0 | 63.35 | no |
| GPT-6.2 Astra (high) | 47.1 | 62.1 | 86.5 | 89.3 | 28.6 | 76.0 | 73.4 | 65.9 | 75.2 | 71.5 | 66.38 | no |
| GPT-6.2 Astra (xhigh) | 49.0 | 66.2 | 84.2 | 89.1 | 28.0 | 76.1 | 74.1 | 67.3 | 78.6 | 70.5 | 67.29 | no |
| Gemini 4 Neon (medium) | 36.9 | 55.1 | 43.5 | 87.5 | 32.8 | 77.8 | 75.5 | 63.6 | 54.8 | 61.5 | 57.17 | no |
| Gemini 4 Neon (xhigh) | 44.4 | 65.2 | 69.4 | 87.7 | 28.0 | 79.3 | 77.4 | 71.3 | 70.0 | 60.5 | 64.47 | no |
| GPT-6.2 Astra (medium) | 46.6 | 59.1 | 72.0 | 88.9 | 28.4 | 72.8 | 72.4 | 56.0 | 74.8 | 67.5 | 62.89 | no |
| GPT-6.1 Sol (max) | 40.6 | 56.6 | 69.8 | 88.3 | 31.0 | 64.9 | 71.0 | 58.8 | 58.1 | 69.5 | 59.48 | no |
| GPT-6.2 Sol (low) | 31.4 | 37.9 | 41.2 | 88.4 | 28.6 | 63.2 | 62.4 | 34.5 | 37.1 | 58.0 | 47.74 | no |
| GPT-6.2 Astra (max) | 45.4 | 64.6 | 78.2 | 89.4 | 29.8 | 77.2 | 75.0 | 72.2 | 78.1 | 71.5 | 66.12 | no |
| Claude Fable 5.2 (high) | 49.1 | 60.1 | 37.9 | 92.8 | 21.8 | 71.4 | 82.0 | 73.8 | 70.0 | 73.0 | 60.66 | no |
| GPT-6.1 Sol (medium) | 33.4 | 48.0 | 37.9 | 86.4 | 30.0 | 62.6 | 70.1 | 46.0 | 37.1 | 67.0 | 50.69 | no |
| Claude Fable 5.2 (max) | 48.8 | 61.6 | 52.7 | 93.8 | 24.2 | 76.4 | 83.4 | 80.2 | 73.3 | 76.5 | 64.21 | no |
| Claude Fable 5.2 (xhigh) | 47.6 | 61.6 | 41.8 | 93.2 | 21.4 | 74.2 | 82.4 | 75.8 | 67.6 | 73.5 | 61.52 | no |
| GPT-6.1 Terra (xhigh) | 36.9 | 46.5 | 18.0 | 83.7 | 26.6 | 59.9 | 64.5 | 42.3 | 41.9 | 60.5 | 47.08 | no |
| GPT-6.1 Terra (high) | 37.5 | 42.9 | 10.4 | 79.2 | 28.0 | 58.5 | 63.9 | 35.4 | 33.3 | 61.5 | 44.57 | no |
| Claude Opus 5.5 (max) | 46.9 | 59.1 | 32.3 | 90.2 | 26.2 | 69.5 | 74.1 | 67.9 | 59.0 | 68.0 | 57.60 | no |
| GPT-6.1 Terra (medium) | 34.5 | 31.8 | 9.3 | 80.1 | 28.4 | 57.8 | 63.3 | 31.3 | 24.8 | 56.5 | 41.35 | no |
| Claude Haiku 5.5 (xhigh) | 29.9 | 28.8 | 15.9 | 91.8 | 18.2 | 36.0 | 53.9 | 28.8 | 18.1 | 47.5 | 36.75 | no |
| Claude Haiku 5.5 (low) | 8.0 | 12.6 | 8.3 | 84.4 | 11.2 | 22.9 | 51.1 | 14.1 | 1.9 | 21.5 | 23.42 | no |
| Claude Haiku 5.5 (medium) | 16.1 | 15.2 | 10.2 | 84.0 | 15.2 | 28.6 | 52.1 | 16.8 | 7.1 | 30.5 | 27.40 | no |
| GPT-6 Luna (xhigh) | 18.4 | 8.1 | 22.8 | 78.8 | 18.6 | 47.8 | 43.5 | 18.9 | 5.2 | 37.0 | 29.92 | no |
| GPT-6 Luna (high) | 18.6 | 5.1 | 7.5 | 57.4 | 18.2 | 47.8 | 43.6 | 15.6 | 2.9 | 31.0 | 24.99 | no |
| GPT-6 Luna (medium) | 12.8 | 2.5 | 3.8 | 45.7 | 13.8 | 40.5 | 43.2 | 15.1 | 1.4 | 27.5 | 20.23 | no |
| GPT-6 Luna (low) | 2.2 | 0.0 | 5.4 | 40.8 | 9.0 | 12.0 | 41.0 | 10.2 | 1.0 | 9.5 | 12.20 | no |

## Frontier Leaders ranking

The configurations LiveBench 2.0 has run, normally one per model family at its top effort (Claude Fable 5.2 twice: its xhigh board row and its max-effort value from LiveBench's notes, O227), scored on the shared benchmarks plus LiveBench 2.0 Overall. Anchor version `v3-2026-12-17-a14`; leaves: FrontierCode 2.0 15%, Terminal-Bench 4.1 (AA run) 11%, Bug Hunt Bench 8%, LiveBench 2.0 Overall 15%, VulcanBench Frontier v4 (archived) 10% (software engineering 60%, of which 51% is coding-specific: LiveBench 2.0 Overall counts as SDLC work (O61), but only its Coding and Long Agentic categories are coding tasks (O122)), plus the 6 leaves outside software engineering every ranking shares.

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [Muse Ember 1.1 (max)](https://valuerank.alolabs.dev/models/muse-ember-1-1/) | 1 | 63.08 | 86.08 | 1 | 63.85 | 89.14 | 55.42 | 100% | main |
| [GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/) | 2 | 57.14 | 32.19 | 2 | 60.59 | 45.99 | 65.45 | 100% | main |
| [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 3 | 55.30 | 14.68 | 5 | 56.31 | 18.72 | 68.84 | 100% | main |
| [GPT-6.1 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-1-sol/) | 4 | 53.92 | 25.03 | 4 | 58.10 | 41.72 | 63.56 | 100% | main |
| [GPT-6.2 Astra (max)](https://valuerank.alolabs.dev/models/gpt-6-2-astra/) | 5 | 52.95 | 2.73 | 3 | 58.35 | 24.33 | 69.69 | 100% | main |
| [Claude Fable 5.2 (xhigh)](https://valuerank.alolabs.dev/models/claude-fable-5-2-xhigh/) | 6 | 51.60 | 6.27 | 7 | 51.41 | 5.49 | 66.72 | 100% | main |
| [Claude Fable 5.2 (max)](https://valuerank.alolabs.dev/models/claude-fable-5-2/) | 7 | 51.57 | 0.00 | 6 | 51.57 | 0.00 | 68.76 | 100% | main |
| [Claude Opus 5.5 (max)](https://valuerank.alolabs.dev/models/claude-opus-5-5/) | 8 | 50.85 | 13.92 | 8 | 50.09 | 10.86 | 63.16 | 100% | main |

### Frontier Leaders ranking: quality leaf scores

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | LiveBench 2.0 Overall | VulcanBench Frontier v4 (archived) | GDP.pdf (AA) | AutomationBench-AA | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | CritPt v2 (hard subset) | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Muse Ember 1.1 (max) | 29.7 | 54.0 | 67.5 | 69.9 | 84.6 | 27.4 | 71.6 | 53.4 | 29.0 | 27.1 | 46.5 | 55.42 | no |
| GPT-6.2 Sol (max) | 44.4 | 60.1 | 70.5 | 80.3 | 88.7 | 30.0 | 71.3 | 70.2 | 64.0 | 67.6 | 62.5 | 65.45 | no |
| Gemini 4 Neon (xhigh) | 44.4 | 65.2 | 69.4 | 87.4 | 87.7 | 28.0 | 79.3 | 77.4 | 71.3 | 70.0 | 60.5 | 68.84 | no |
| GPT-6.1 Sol (max) | 40.6 | 56.6 | 69.8 | 81.2 | 88.3 | 31.0 | 64.9 | 71.0 | 58.8 | 58.1 | 69.5 | 63.56 | no |
| GPT-6.2 Astra (max) | 45.4 | 64.6 | 78.2 | 84.9 | 89.4 | 29.8 | 77.2 | 75.0 | 72.2 | 78.1 | 71.5 | 69.69 | no |
| Claude Fable 5.2 (xhigh) | 47.6 | 61.6 | 41.8 | 84.9 | 93.2 | 21.4 | 74.2 | 82.4 | 75.8 | 67.6 | 73.5 | 66.72 | no |
| Claude Fable 5.2 (max) | 48.8 | 61.6 | 52.7 | 84.2 (site note) | 93.8 | 24.2 | 76.4 | 83.4 | 80.2 | 73.3 | 76.5 | 68.76 | no |
| Claude Opus 5.5 (max) | 46.9 | 59.1 | 32.3 | 83.4 | 90.2 | 26.2 | 69.5 | 74.1 | 67.9 | 59.0 | 68.0 | 63.16 | no |

(site note): not a board row; the benchmark's owner published this value in a note, with no category scores (O227, E361).

### Frontier Leaders ranking: displayed record and noise

- API basis, displayed record (not a claim; E203): cheapest at or above quality 65.5: GPT-6.2 Sol (max) ($1,179.81 per basket run; 5 reach it); at or above quality 63.2: GPT-6.2 Sol (max) ($1,179.81 per basket run; 7 reach it); at or above quality 68.8: GPT-6.2 Astra (max) ($4,703.39 per basket run; 3 reach it).
- API basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6.2 Astra (max): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (low); below GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).
- API basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 57.6: GPT-6.2 Sol (medium); at or above quality 41.4: Muse Ember 1.1 (max); at or above quality 61.9: GPT-6.2 Sol (max).
- API basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 65.5: rounding-stable only, 1 cheaper rows compared; at or above quality 63.2: rounding-stable only, 1 cheaper rows compared; at or above quality 68.8: rounding-stable only (contested by GPT-6.2 Sol (max)), 3 cheaper rows compared.
- API basis, noise-margin companion (O44; each bar plus 3.7 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 69.2: GPT-6.2 Astra (max) ($4,703.39 per basket run); at or above quality 66.9: GPT-6.2 Astra (max) ($4,703.39 per basket run); at or above quality 72.5: none.
- Plan basis, displayed record (not a claim; E203): cheapest at or above quality 65.5: GPT-6.2 Sol (max) on ChatGPT Plus ($100.71 per basket run; 5 reach it); at or above quality 63.2: GPT-6.2 Sol (max) on ChatGPT Plus ($100.71 per basket run; 7 reach it); at or above quality 68.8: Gemini 4 Neon (xhigh) on Google AI Pro ($240.88 per basket run; 3 reach it).
- Plan basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below Gemini 4 Neon (xhigh): Gemini 4 Neon (high), Gemini 4 Neon (medium), Gemini 4 Neon (low); below GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).
- Plan basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 57.6: GPT-6.2 Sol (medium) on ChatGPT Plus; at or above quality 41.4: Muse Ember 1.1 (max) on Muse Code Power; at or above quality 61.9: GPT-6.2 Sol (max) on ChatGPT Plus.
- Plan basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 65.5: rounding-stable only, 1 cheaper rows compared; at or above quality 63.2: rounding-stable only, 1 cheaper rows compared; at or above quality 68.8: rounding-stable only (contested by GPT-6.2 Sol (max) on ChatGPT Plus), 3 cheaper rows compared.
- Plan basis, noise-margin companion (O44; each bar plus 3.7 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 69.2: GPT-6.2 Astra (max) on ChatGPT Pro 500 ($436.63 per basket run); at or above quality 66.9: Gemini 4 Neon (xhigh) on Google AI Pro ($240.88 per basket run); at or above quality 72.5: none.
- Safety-refusal flags (O63; costs and scores unchanged) on these bars' cheapest rows: GPT-6.2 Astra (max) (8 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966).
- Plan route flags on these bars' cheapest plan rows: GPT-6.2 Astra (max) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)).
- These outputs compare ranked configurations only; listed families shown with an indicative value (O41) are outside them (O43): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), Gemini 4 Neon (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), Claude Fable 5.2 (high), Gemini 4 Neon (medium), GPT-6.2 Sol (medium), GPT-6.1 Sol (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6 Luna (xhigh), Claude Haiku 5.5 (xhigh), Claude Haiku 5.5 (medium), GPT-6 Luna (high), Claude Haiku 5.5 (low), GPT-6 Luna (low), GPT-6 Luna (medium), GPT-6.3 Astra (high), GPT-6.3 Astra (max), GPT-6.3 Astra (medium), GPT-6.3 Astra (persistent), GPT-6.3 Astra (xhigh), Gemini 4 Carbon, Muse Ember (max), Muse Ember (xhigh), Tencent Hy4 Flash.

Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 2.8 value points (median, 95%) to separate, and 2 of 7 adjacent API ranks and 1 of 7 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 2 at correlation 0.3, 3 at correlation 0.6; Plan 1 at correlation 0.3, 2 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 3 Plan rows on an owner assumption (3 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.8 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise.


**Listed frontier families: indicative value, not ranked and not comparable (O41).** Quality is the mean over the leaves the configuration has, renormalised, with no imputation, so these values cannot be compared with the ranking above.

| Configuration | Missing | Quality (remaining leaves) | Quality coverage | Plan value (indicative) | API value (indicative) | API cost (USD per basket run) | Plan cost (USD per basket run) |
|---|---|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra (xhigh) | LiveBench 2.0 Overall | 67.7 | 85% | 53.5 | 58.5 | $3,114.83 | $289.16 |
| GPT-6.2 Astra (high) | LiveBench 2.0 Overall | 66.9 | 85% | 54.0 | 58.7 | $2,532.51 | $235.10 |
| Gemini 4 Neon (high) | LiveBench 2.0 Overall | 64.6 | 85% | — | — | $2,729.37 | $97.72 |
| GPT-6.2 Astra (medium) | LiveBench 2.0 Overall | 63.7 | 85% | 53.4 | 57.7 | $1,772.68 | $164.56 |
| GPT-6.2 Sol (xhigh) | LiveBench 2.0 Overall | 60.8 | 85% | 55.3 | 58.4 | $844.25 | $72.06 |
| GPT-6.2 Sol (high) | LiveBench 2.0 Overall | 60.6 | 85% | 55.9 | 58.8 | $730.80 | $62.38 |
| Claude Fable 5.2 (high) | LiveBench 2.0 Overall | 62.6 | 85% | 51.3 | 50.5 | $8,962.50 | $209.55 |
| Gemini 4 Neon (medium) | LiveBench 2.0 Overall | 59.3 | 85% | — | — | $1,487.26 | $53.25 |
| GPT-6.2 Sol (medium) | LiveBench 2.0 Overall | 59.1 | 85% | 56.1 | 58.7 | $560.79 | $47.87 |
| GPT-6.1 Sol (medium) | LiveBench 2.0 Overall | 52.6 | 85% | — | — | $385.58 | $35.79 |
| GPT-6.1 Terra (xhigh) | LiveBench 2.0 Overall | 49.3 | 85% | — | — | $330.42 | $30.67 |
| GPT-6.2 Sol (low) | LiveBench 2.0 Overall | 49.8 | 85% | 51.9 | 53.9 | $321.61 | $27.45 |
| GPT-6.1 Terra (high) | LiveBench 2.0 Overall | 46.9 | 85% | — | — | $236.92 | $21.99 |
| GPT-6.1 Terra (medium) | LiveBench 2.0 Overall | 44.1 | 85% | — | — | $174.91 | $16.24 |
| GPT-6 Luna (xhigh) | LiveBench 2.0 Overall | 32.4 | 85% | — | — | $93.76 | $8.70 |
| Claude Haiku 5.5 (xhigh) | LiveBench 2.0 Overall | 38.8 | 85% | — | — | $680.51 | $15.32 |
| Claude Haiku 5.5 (medium) | LiveBench 2.0 Overall | 29.8 | 85% | — | — | $220.22 | $4.96 |
| GPT-6 Luna (high) | LiveBench 2.0 Overall | 27.6 | 85% | — | — | $63.63 | $5.91 |
| Claude Haiku 5.5 (low) | LiveBench 2.0 Overall | 25.9 | 85% | — | — | $89.99 | $2.03 |
| GPT-6 Luna (low) | LiveBench 2.0 Overall | 14.0 | 85% | — | — | $8.86 | $0.82 |
| GPT-6 Luna (medium) | LiveBench 2.0 Overall | 22.7 | 85% | — | — | $39.29 | $3.65 |
| GPT-6.3 Astra (high) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 62.6 | 75% | 50.9 | 55.6 | $2,450.20 | $227.46 |
| GPT-6.3 Astra (max) | VulcanBench Frontier v4 (archived) | 68.5 | 90% | 51.4 | 56.2 | $6,548.12 | $607.88 |
| GPT-6.3 Astra (medium) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 59.1 | 75% | 51.0 | 55.1 | $1,418.06 | $131.64 |
| GPT-6.3 Astra (persistent) | Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 62.1 | 67% | — | — | $11,269.52 | $1,046.19 |
| GPT-6.3 Astra (xhigh) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 63.5 | 75% | 49.9 | 55.0 | $3,425.04 | $317.96 |
| Gemini 4 Carbon | VulcanBench Frontier v4 (archived) | 63.7 | 90% | — | 51.4 | $8,856.38 | — |
| Muse Ember (max) | Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 41.5 | 67% | — | 49.9 | $184.24 | — |
| Muse Ember (xhigh) | Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 38.8 | 67% | — | — | $94.54 | — |
| Tencent Hy4 Flash | Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 29.8 | 67% | — | — | $40.18 | — |

### Frontier Leaders ranking: Plan routes and calibration

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `2774ca1a24867d8c`: measured anchors $3.44 to $1,148.42 from Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), GPT-6.1 Sol (max), GPT-6.2 Astra (max), GPT-6.2 Sol (max), Muse Ember 1.1 (max); anchor ratio 333.8 against the official 145.4. Official Plan anchors are set by Muse Ember 1.1 (max) on Muse Code Power (concordant reports) at the low end and Claude Opus 5.5 (max) on Claude Pro (concordant reports) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| Claude Opus 5.5 (max) | 50.85 | 53.93 | 0 |
| GPT-6.1 Sol (max) | 53.92 | 56.60 | 0 |
| GPT-6.2 Astra (max) | 52.27 | 55.25 | 0 |
| GPT-6.2 Sol (max) | 57.14 | 59.56 | 0 |
| Gemini 4 Neon (xhigh) | 55.30 | 58.35 | 0 |
| Muse Ember 1.1 (max) | 63.08 | 63.58 | 0 |

Pairwise reversals: none. Largest value change: 3.08 points.

### Frontier Leaders ranking: interval outputs

**API basis, main workload: frontier.** Not evaluable: none. Competing without a label of its own (E183): Claude Fable 5.2 (max): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (xhigh): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| GPT-6.2 Astra (max) | certified | certified | — | — |
| Gemini 4 Neon (xhigh) | disproved | disproved | GPT-6.2 Astra (max) | GPT-6.2 Astra (max) |
| GPT-6.2 Sol (max) | certified | certified | — | — |
| Claude Opus 5.5 (max) | disproved | disproved | GPT-6.2 Astra (max) | GPT-6.2 Astra (max), Gemini 4 Neon (xhigh), GPT-6.2 Sol (max), GPT-6.1 Sol (max) |
| Muse Ember 1.1 (max) | certified | certified | — | — |
| GPT-6.1 Sol (max) | disproved | disproved | GPT-6.2 Sol (max) | GPT-6.2 Sol (max) | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (max) (8 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966).

**API basis, main workload: cheapest at or above quality 65.5** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 2 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Astra (max): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (low); GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).

Bar comparison: compares 3 configurations that can qualify and 2 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (max) | 4.2 | certified | certified | certified |
| Gemini 4 Neon (xhigh) | 3.4 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 0.0 | disproved | certified | certified |
| Claude Opus 5.5 (max) | -2.3 | disproved | disproved | disproved |
| Muse Ember 1.1 (max) | -10.0 | disproved | disproved | disproved |
| GPT-6.1 Sol (max) | -1.9 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 63.2** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: GPT-6.2 Sol (max).

Configurations that can be confirmed to qualify: 4 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).

Bar comparison: compares 5 configurations that can qualify and 2 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (max) | 6.5 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 5.7 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 2.3 | certified | certified | certified |
| Claude Opus 5.5 (max) | 0.0 | disproved | certified | disproved |
| Muse Ember 1.1 (max) | -7.7 | disproved | disproved | disproved |
| GPT-6.1 Sol (max) | 0.4 | certified | certified | disproved |

**API basis, main workload: cheapest at or above quality 68.8** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: GPT-6.2 Astra (max).

Configurations that can be confirmed to qualify: 2 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Astra (max): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (low).

Bar comparison: compares 2 configurations that can qualify and 1 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (max) | 0.9 | certified | certified | certified |
| Gemini 4 Neon (xhigh) | 0.1 | certified | certified | disproved |
| GPT-6.2 Sol (max) | -3.3 | disproved | disproved | disproved |
| Claude Opus 5.5 (max) | -5.6 | disproved | disproved | disproved |
| Muse Ember 1.1 (max) | -13.3 | disproved | disproved | disproved |
| GPT-6.1 Sol (max) | -5.2 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

### Frontier Leaders ranking: scenario shares

The scenario panel is the 8 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261217); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

### API basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.4% | 1.3% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Muse Ember 1.1 (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.6% | 98.7% |

### API basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 18.3% | 0.0% | 0.0% | 42.8% | 42.4% |
| GPT-6.2 Astra (max) | 100.0% | 100.0% | 81.7% | 100.0% | 100.0% | 55.8% | 56.3% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.7% | 98.6% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.7% | 2.7% |
| Muse Ember 1.1 (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 13.6% | 0.0% | 0.0% | 22.2% | 21.7% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.4% | 2.1% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 16.4% | 16.2% |
| GPT-6.2 Astra (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.6% | 98.5% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 32.1% | 32.5% |
| Muse Ember 1.1 (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.35 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.99 (+0.00) | 0.98 (+0.00) |
| Claude Fable 5.2 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.98 (+0.00) | 0.97 (+0.00) |
| Claude Opus 5.5 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.44 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.00 (+0.00) | 0.99 (+0.00) |
| GPT-6.1 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.03 (+0.00) | 1.04 (+0.00) |
| GPT-6.2 Astra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.01 (+0.00) | 1.00 (+0.00) |
| GPT-6.2 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.04 (+0.00) | 1.03 (+0.00) |
| Gemini 4 Neon (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.99 (+0.00) | 0.98 (+0.00) |
| Muse Ember 1.1 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.41 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.06 (+0.00) | 1.04 (+0.00) |

Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings and O198 published dollar limits; E167): Claude Fable 5.2 (max) on Claude Max 20x, Claude Fable 5.2 (xhigh) on Claude Max 20x, GPT-6.2 Astra (max) on ChatGPT Pro 500 depend on an owner assumption and are unevaluable there (—), never reselected or replaced by API cost.

### Plan basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Muse Ember 1.1 (max) on Muse Code Power | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### Plan basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 17.8% | 17.4% |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.2% | 99.3% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 83.0% | 83.4% |
| Muse Ember 1.1 (max) on Muse Code Power | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 16.5% | 16.4% |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 95.8% | 95.8% |
| Muse Ember 1.1 (max) on Muse Code Power | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.42 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.99 (+0.00) | 0.99 (+0.00) |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.04 (+0.00) | 1.03 (+0.00) |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.03 (+0.00) | 1.02 (+0.00) |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.00 (+0.00) | 0.99 (+0.00) |
| Muse Ember 1.1 (max) on Muse Code Power | 0.00 (+0.00) | 0.00 (+0.00) | 1.41 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.06 (+0.00) | 1.04 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 65.5 | GPT-6.2 Astra (max) | not scenario-supported | 49.7% to 50.7% | UU not met, UH not met, HU not met, HH not met | no |
| quality 65.5 | GPT-6.2 Sol (max) | not scenario-supported | 49.3% to 50.7% | UU not met, UH not met, HU not met, HH not met | no |
| quality 63.2 | GPT-6.2 Sol (max) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes |
| quality 68.8 | GPT-6.2 Astra (max) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (max) (8 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966).

### Frontier Leaders ranking: diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 1.00 (interval 1.00 to 1.00); panel (8): Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), GPT-6.1 Sol (max), GPT-6.2 Astra (max), GPT-6.2 Sol (max), Muse Ember 1.1 (max).
- **Rank separability (O39, independent-task approximation):** median separation 2.83 value points (API) and 2.83 (Plan); separable adjacent ranks: API 2 of 7, Plan 1 of 7. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; AI Coding Daily: judged points over its eight graded projects read as a binomial share of 80 points (an assumption; the board publishes no error) (O236); Argo-Bench: the mean task score over its 210 tasks read as a binomial share (an assumption; the board states one range for its 95% intervals, ±2 to 8 points, and no row's own error); VulcanBench's published standard error is read as it stands.
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.80 (interval 0.63 to 0.90) on 26 rows. Cognition minus AA: mean -0.8 points, largest 7.0.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset -0.8 points (third party minus AA) — API quality 65.5: GPT-6.2 Sol (max) in all three; API quality 63.2: GPT-6.2 Sol (max) in all three; API quality 68.8: GPT-6.2 Astra (max) in all three; Plan quality 65.5: GPT-6.2 Sol (max) in all three; Plan quality 63.2: GPT-6.2 Sol (max) in all three; Plan quality 68.8: Gemini 4 Neon (xhigh) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Claude Code -0.12, Codex -0.08, DSH +0.31, Devin CLI -0.20, GitHub Copilot -0.30, Grok Build +0.10, Kimi Code CLI +0.17, Mistral Vibe -0.22, Muse Code +0.65, OpenCode -0.15, Pi -0.52, Qwen Code -0.19, ZCode +0.69, mini-swe-agent -0.13); API ranks with each agent's effect removed: Muse Ember 1.1 (max) 1; GPT-6.2 Sol (max) 2; GPT-6.2 Astra (max) 3; GPT-6.1 Sol (max) 4; Gemini 4 Neon (xhigh) 5; Claude Fable 5.2 (max) 6; Claude Fable 5.2 (xhigh) 7; Claude Opus 5.5 (max) 8. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): GPT-6.2 Astra (max): Codex; Gemini 4 Neon (xhigh): Antigravity CLI; Claude Fable 5.2 (max): Claude Code; GPT-6.2 Sol (max): Codex; Claude Fable 5.2 (xhigh): Claude Code; Claude Opus 5.5 (max): Claude Code; Muse Ember 1.1 (max): Muse Code; GPT-6.1 Sol (max): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.57 (interval -0.04 to 1.00) on 8 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.93 (interval 0.50 to 1.00) on 8 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.86 (interval 0.50 to 1.00) on 8 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.29 (interval -0.28 to 1.00) on 8 rows.
- **Quality source shares:** AA-run 67%, independent 33%.
- **Non-discriminating leaves:** vulcanBench.
- **Group drift:** estimated; flagged: knowledge.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): no rank changes.
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $313.74 to $17,837.84; 2 rows move; largest move 1 (GPT-6.1 Sol (max), GPT-6.2 Astra (max)).

- **Basket readiness (E22):** priced leaves cover 50% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 8 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 67% priced quality weight; basket/matched cost-order reversals with separated intervals: 1; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 5 frontier and near-frontier references move API 2 rows move; largest move 1 (GPT-6.1 Sol (max), GPT-6.2 Astra (max)) (value points per cost doubling 2.95 vs 2.72 frozen); Plan 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh)) (value points per cost doubling 3.51 vs 3.48 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 66.7 over 7 configurations; cheapest at or above it on the API main workload: GPT-6.2 Astra (max) (confirmed) (compares 2 configurations that can qualify and 2 blocker(s) that can qualify but earn no label (E315)).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (5 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 65.5 / 63.6 / 68.8 against 65.5 / 63.2 / 68.8 frozen; anchors rebuilt from its 4 references move API 2 rows move; largest move 1 (GPT-6.1 Sol (max), GPT-6.2 Astra (max)) (value points per cost doubling 3.14 vs 2.72 frozen); Plan 4 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), GPT-6.1 Sol (max), GPT-6.2 Astra (max)) (value points per cost doubling 3.91 vs 3.48 frozen).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 65.5: 5 of 8; quality 63.2: 7 of 8; quality 68.8: 3 of 8; the current population would freeze 65.5 / 63.2 / 68.8; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag. Spacing flag: adjacent bars 2.3 quality points apart at the closest, under the 3.7-point noise margin (O44): the ladder's levels are not statistically distinct, so read the noise-margin companions.
- **Token mix (E208):** 6 selected routes: mix not reported: the measurement publishes no token-category shares; 2 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 65.5: 3 can qualify, 2 confirmed; possibly cheapest GPT-6.2 Astra (max), GPT-6.2 Sol (max); quality 63.2: 5 can qualify, 4 confirmed; GPT-6.2 Sol (max) confirmed cheapest; quality 68.8: 2 can qualify, 2 confirmed; GPT-6.2 Astra (max) confirmed cheapest.
- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 65.5, with the mean score their missing leaves would need: GPT-6.2 Sol (max) (no missing leaf; reporting precision only).
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 65.5: 5 → 5; quality 63.2: 7 → 7; quality 68.8: 3 → 3; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 8; Bug Hunt: Claude Code 3, Codex CLI 3, Antigravity CLI 1, Muse Code / Meta API 1.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** GPT-6.2 Astra (max) (8 blocked of 966 attempts); Claude Fable 5.2 (max) (63 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Sol (max) (25 blocked of 966 attempts); Claude Fable 5.2 (xhigh) (55 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); Claude Opus 5.5 (77 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.1 Sol (max) (15 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| Coding Agent Index | no rank changes | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh)) | 2.74 |
| AA-Briefcase | no rank changes | no rank changes | 2.76 |
| GDP.pdf | no rank changes | no rank changes | 2.71 |
| AutomationBench-AA | no rank changes | no rank changes | 2.71 |
| Terminal-Bench 4.1 (AA Index run) | no rank changes | no rank changes | 2.69 |
| FrontierCode 2.0 | no rank changes | no rank changes | 2.74 |
| Terminal-Bench-Science | no rank changes | no rank changes | 2.67 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 85% | evaluated | no rank changes | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh)) |
| leave-out:terminalBench | 89% | evaluated | no rank changes | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh)) |
| leave-out:bugHunt | 92% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh)) | 3 rows move; largest move 3 (GPT-6.2 Astra (max)) |
| leave-out:livebench2Overall | 85% | evaluated | no rank changes | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh)) |
| leave-out:vulcanBench | 90% | evaluated | no rank changes | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh)) |
| leave-out:gdpPdf | 93% | evaluated | no rank changes | no rank changes |
| leave-out:automationBench | 87% | evaluated | 2 rows move; largest move 1 (GPT-6.1 Sol (max), GPT-6.2 Astra (max)) | no rank changes |
| leave-out:omniscience | 90% | evaluated | no rank changes | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh)) |
| leave-out:hle | 97% | evaluated | no rank changes | no rank changes |
| leave-out:tbScience | 97% | evaluated | 2 rows move; largest move 1 (GPT-6.1 Sol (max), GPT-6.2 Astra (max)) | no rank changes |
| leave-out:critpt | 97% | evaluated | no rank changes | no rank changes |
| leave-source-out:Artificial Analysis | 33% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | no rank changes | no rank changes |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh)) |
| api | alternative workload, recalibrated anchors | no rank changes |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | no rank changes |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | no rank changes |

### Frontier Leaders ranking: release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no basis exceeds the clipping allowance |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: quality term offsetting (cost 135% of value variance); Plan: quality term offsetting (cost 162% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 2 of 8 plan rows carry a possibly-superseded or expired route: gpt-6.1-sol@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500 |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 2 of 8 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6.1-sol@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | passed | no AA cost note names an omitted pricing term |
| valuation-basis gate (E170) | fired | rows outside the scored valuation outcomes: claude-fable-5-2, claude-fable-5-2-xhigh |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), the three-stage all-provider plan search (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | not evaluated: no cross-release replay bridge is built (E177) |
| ranking coverage (O166) | fired | ranks 8 of 38 cohort configurations (21%) against 7 of 31 (23%) at v3.12.0; the cohort changed, so the shares are of different cohorts; ranks a smaller share of its cohort than the previous release (O166; informational, no hold) |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: gpt-6.2-astra-xhigh, gpt-6.2-astra-high, gemini-4-neon-high, gpt-6.2-astra-medium, gpt-6.2-sol-xhigh, gpt-6.2-sol-high, claude-fable-5-2-high, gemini-4-neon-medium, gpt-6.2-sol-medium, gpt-6.1-sol-medium, gpt-6.1-terra-xhigh, gpt-6.2-sol-low, gpt-6.1-terra-high, gpt-6.1-terra-medium, gpt-6-luna-xhigh, claude-haiku-5-5, claude-haiku-5-5-medium, gpt-6-luna-high, claude-haiku-5-5-low, gpt-6-luna-low, gpt-6-luna-medium, gpt-6.3-astra-high, gpt-6.3-astra, gpt-6.3-astra-medium, gpt-6.3-astra-persistent, gpt-6.3-astra-xhigh, gemini-4-carbon, muse-ember, muse-ember-xhigh, tencent-hy4-flash |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |

## AI Coding Daily ranking

The configurations AI Coding Daily has tested, mostly at high and medium effort, scored on the shared benchmarks plus AI Coding Daily. Anchor version `v3-2026-12-17-a14-aicd`; leaves: FrontierCode 2.0 18%, Terminal-Bench 4.1 (AA run) 14%, Bug Hunt Bench 10%, AI Coding Daily (excl. bug finding) 8%, VulcanBench Frontier v4 (archived) 10% (software engineering 60%), plus the 7 leaves outside software engineering every ranking shares.

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.2 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-medium/) | 1 | 60.19 | 59.17 | 2 | 57.27 | 47.51 | 60.52 | 100% | main |
| [GPT-6.2 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-high/) | 2 | 59.36 | 50.90 | 1 | 57.39 | 43.03 | 62.18 | 100% | main |
| [GPT-6.2 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-low/) | 3 | 57.18 | 77.27 | 6 | 52.20 | 57.32 | 50.49 | 100% | main |
| [Gemini 4 Neon (medium)](https://valuerank.alolabs.dev/models/gemini-4-neon-medium/) | 4 | 55.79 | 42.63 | 7 | 50.91 | 23.11 | 60.18 | 100% | main |
| [Gemini 4 Neon (high)](https://valuerank.alolabs.dev/models/gemini-4-neon-high/) | 5 | 54.82 | 22.73 | 5 | 52.21 | 12.32 | 65.51 | 100% | main |
| [GPT-6.1 Terra (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-medium/) | 6 | 53.34 | 81.57 | 10 | 48.23 | 61.14 | 43.92 | 100% | main |
| [GPT-6.1 Terra (high)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-high/) | 7 | 53.08 | 71.62 | 9 | 49.12 | 55.75 | 46.90 | 100% | main |
| [GPT-6.2 Astra (high)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-high/) | 8 | 52.98 | 5.71 | 3 | 56.56 | 20.03 | 68.73 | 100% | main |
| [GPT-6.1 Terra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-xhigh/) | 9 | 52.61 | 60.72 | 8 | 49.90 | 49.84 | 49.91 | 100% | main |
| [GPT-6.2 Astra (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-medium/) | 10 | 52.42 | 13.72 | 4 | 55.09 | 24.37 | 65.33 | 100% | main |
| [GPT-6 Luna (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-luna-xhigh/) | 11 | 50.11 | 100.00 | 11 | 43.16 | 72.23 | 33.48 | 100% | main |
| [Claude Haiku 5.5 (medium)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-medium/) | 12 | 48.86 | 100.00 | 14 | 38.12 | 57.05 | 31.81 | 100% | main |
| [GPT-6 Luna (high)](https://valuerank.alolabs.dev/models/gpt-6-luna-high/) | 13 | 46.43 | 100.00 | 12 | 41.21 | 79.11 | 28.58 | 100% | main |
| [GPT-6 Luna (medium)](https://valuerank.alolabs.dev/models/gpt-6-luna-medium/) | 14 | 42.56 | 100.00 | 13 | 39.48 | 87.68 | 23.41 | 100% | main |

### AI Coding Daily ranking: quality leaf scores

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | AI Coding Daily (excl. bug finding) | VulcanBench Frontier v4 (archived) | GDP.pdf (AA) | AutomationBench-AA | Argo-Bench v1.4.3 (TextQL) | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | CritPt v2 (hard subset) | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (medium) | 41.4 | 53.5 | 60.5 | 86.9 | 88.9 | 29.2 | 70.3 | 49.4 | 67.1 | 50.7 | 60.5 | 64.0 | 60.52 | no |
| GPT-6.2 Sol (high) | 40.2 | 58.1 | 65.2 | 87.3 | 88.9 | 28.8 | 69.9 | 52.8 | 69.2 | 58.3 | 67.6 | 61.5 | 62.18 | no |
| GPT-6.2 Sol (low) | 31.4 | 37.9 | 41.2 | 85.8 | 88.4 | 28.6 | 63.2 | 24.1 | 62.4 | 34.5 | 37.1 | 58.0 | 50.49 | no |
| Gemini 4 Neon (medium) | 36.9 | 55.1 | 43.5 | 81.8 | 87.5 | 32.8 | 77.8 | 60.7 | 75.5 | 63.6 | 54.8 | 61.5 | 60.18 | no |
| Gemini 4 Neon (high) | 43.3 | 63.6 | 64.2 | 81.3 | 87.9 | 33.4 | 79.2 | 64.4 | 76.9 | 68.4 | 65.7 | 59.0 | 65.51 | no |
| GPT-6.1 Terra (medium) | 34.5 | 31.8 | 9.3 | 66.1 | 80.1 | 28.4 | 57.8 | 32.9 | 63.3 | 31.3 | 24.8 | 56.5 | 43.92 | no |
| GPT-6.1 Terra (high) | 37.5 | 42.9 | 10.4 | 63.0 | 79.2 | 28.0 | 58.5 | 41.5 | 63.9 | 35.4 | 33.3 | 61.5 | 46.90 | no |
| GPT-6.2 Astra (high) | 47.1 | 62.1 | 86.5 | 89.5 | 89.3 | 28.6 | 76.0 | 63.9 | 73.4 | 65.9 | 75.2 | 71.5 | 68.73 | no |
| GPT-6.1 Terra (xhigh) | 36.9 | 46.5 | 18.0 | 71.0 | 83.7 | 26.6 | 59.9 | 44.0 | 64.5 | 42.3 | 41.9 | 60.5 | 49.91 | no |
| GPT-6.2 Astra (medium) | 46.6 | 59.1 | 72.0 | 88.8 | 88.9 | 28.4 | 72.8 | 55.4 | 72.4 | 56.0 | 74.8 | 67.5 | 65.33 | no |
| GPT-6 Luna (xhigh) | 18.4 | 8.1 | 22.8 | 74.5 | 78.8 | 18.6 | 47.8 | 12.8 | 43.5 | 18.9 | 5.2 | 37.0 | 33.48 | no |
| Claude Haiku 5.5 (medium) | 16.1 | 15.2 | 10.2 | 72.2 | 84.0 | 15.2 | 28.6 | 15.4 | 52.1 | 16.8 | 7.1 | 30.5 | 31.81 | no |
| GPT-6 Luna (high) | 18.6 | 5.1 | 7.5 | 70.8 | 57.4 | 18.2 | 47.8 | 10.4 | 43.6 | 15.6 | 2.9 | 31.0 | 28.58 | no |
| GPT-6 Luna (medium) | 12.8 | 2.5 | 3.8 | 57.8 | 45.7 | 13.8 | 40.5 | 10.5 | 43.2 | 15.1 | 1.4 | 27.5 | 23.41 | no |

### AI Coding Daily ranking: displayed record and noise

- API basis, displayed record (not a claim; E203): cheapest at or above quality 49.9: GPT-6.2 Sol (low) ($216.88 per basket run; 8 reach it); at or above quality 33.5: GPT-6 Luna (xhigh) ($93.76 per basket run; 11 reach it); at or above quality 60.5: GPT-6.2 Sol (medium) ($376.68 per basket run; 5 reach it).
- API basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6 Luna (xhigh): GPT-6 Luna (low), GPT-6 Luna (non-reasoning).
- API basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 57.6: GPT-6.2 Sol (medium); at or above quality 41.4: Muse Ember 1.1; at or above quality 61.9: GPT-6.2 Sol (max).
- API basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 49.9: rounding-stable only, 4 cheaper rows compared; at or above quality 33.5: rounding-stable only, 2 cheaper rows compared; at or above quality 60.5: rounding-stable only, 8 cheaper rows compared.
- API basis, noise-margin companion (O44; each bar plus 4.8 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 54.7: GPT-6.2 Sol (medium) ($376.68 per basket run); at or above quality 38.3: GPT-6.1 Terra (medium) ($174.91 per basket run); at or above quality 65.4: GPT-6.2 Astra (high) ($1,768.79 per basket run).
- Plan basis, displayed record (not a claim; E203): cheapest at or above quality 49.9: GPT-6.2 Sol (low) on ChatGPT Plus ($18.51 per basket run; 8 reach it); at or above quality 33.5: GPT-6 Luna (xhigh) on ChatGPT Pro 500 ($8.70 per basket run; 11 reach it); at or above quality 60.5: GPT-6.2 Sol (medium) on ChatGPT Plus ($32.15 per basket run; 5 reach it).
- Plan basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6 Luna (xhigh): GPT-6 Luna (low), GPT-6 Luna (non-reasoning).
- Plan basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 57.6: GPT-6.2 Sol (medium) on ChatGPT Plus; at or above quality 41.4: Muse Ember 1.1 on Muse Code Power; at or above quality 61.9: GPT-6.2 Sol (max) on ChatGPT Plus.
- Plan basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 49.9: rounding-stable only, 5 cheaper rows compared; at or above quality 33.5: rounding-stable only (contested by Claude Haiku 5.5 (medium) on Claude Pro), 3 cheaper rows compared; at or above quality 60.5: rounding-stable only, 8 cheaper rows compared.
- Plan basis, noise-margin companion (O44; each bar plus 4.8 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 54.7: GPT-6.2 Sol (medium) on ChatGPT Plus ($32.15 per basket run); at or above quality 38.3: GPT-6.1 Terra (medium) on ChatGPT Pro 500 ($16.24 per basket run); at or above quality 65.4: Gemini 4 Neon (high) on Google AI Pro ($97.72 per basket run).
- Safety-refusal flags (O63; costs and scores unchanged) on these bars' cheapest rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966).
- Plan route flags on these bars' cheapest plan rows: GPT-6 Luna (xhigh) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.1 Terra (medium) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)).
- These outputs compare ranked configurations only; listed families shown with an indicative value (O41) are outside them (O43): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (max), Gemini 4 Neon (xhigh), Claude Fable 5.2 (max), GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), Claude Fable 5.2 (xhigh), Claude Fable 5.2 (high), Claude Opus 5.5, Muse Ember 1.1, GPT-6.1 Sol (max), GPT-6.1 Sol (medium), Claude Haiku 5.5 (xhigh), Claude Haiku 5.5 (low), GPT-6 Luna (low), GPT-6.3 Astra (high), GPT-6.3 Astra (max), GPT-6.3 Astra (medium), GPT-6.3 Astra (persistent), GPT-6.3 Astra (xhigh), Gemini 4 Carbon, Muse Ember (max), Muse Ember (xhigh), Tencent Hy4 Flash.

Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 3.6 value points (median, 95%) to separate, and 1 of 13 adjacent API ranks and 1 of 13 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 1 at correlation 0.3, 2 at correlation 0.6; Plan 1 at correlation 0.3, 3 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 9 Plan rows on an owner assumption (9 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.6 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise. AI Coding Daily's noise treats its eight graded projects as eight trials of the share of 80 points (n = 8, the wide reading, E263, O228; O236); read as 80 trials, the median threshold would be 2.8 (API) and 2.8 (Plan), with 1 and 2 adjacent ranks separable.


**Listed frontier families: indicative value, not ranked and not comparable (O41).** Quality is the mean over the leaves the configuration has, renormalised, with no imputation, so these values cannot be compared with the ranking above.

| Configuration | Missing | Quality (remaining leaves) | Quality coverage | Plan value (indicative) | API value (indicative) | API cost (USD per basket run) | Plan cost (USD per basket run) |
|---|---|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra (xhigh) | AI Coding Daily (excl. bug finding) | 67.7 | 92% | 50.8 | 55.0 | $2,085.11 | $193.57 |
| GPT-6.2 Astra (max) | AI Coding Daily (excl. bug finding), Argo-Bench v1.4.3 (TextQL) | 66.9 | 87% | 50.2 | 52.7 | $3,055.74 | $283.67 |
| Gemini 4 Neon (xhigh) | Argo-Bench v1.4.3 (TextQL) | 66.8 | 95% | 51.6 | 50.9 | $4,519.00 | $161.79 |
| Claude Fable 5.2 (max) | AI Coding Daily (excl. bug finding), Argo-Bench v1.4.3 (TextQL) | 65.5 | 87% | 49.1 | 49.1 | $19,550.04 | $457.10 |
| GPT-6.2 Sol (max) | AI Coding Daily (excl. bug finding), Argo-Bench v1.4.3 (TextQL) | 62.7 | 87% | 55.7 | 55.6 | $788.34 | $67.29 |
| GPT-6.2 Sol (xhigh) | AI Coding Daily (excl. bug finding) | 60.4 | 92% | 56.9 | 55.4 | $555.09 | $47.38 |
| Claude Fable 5.2 (xhigh) | AI Coding Daily (excl. bug finding) | 63.3 | 92% | 47.5 | 47.5 | $10,674.12 | $249.57 |
| Claude Fable 5.2 (high) | AI Coding Daily (excl. bug finding) | 62.2 | 92% | 48.7 | 46.7 | $6,545.30 | $153.03 |
| Claude Opus 5.5 | AI Coding Daily (excl. bug finding), Argo-Bench v1.4.3 (TextQL) | 58.8 | 87% | 45.8 | 44.1 | $7,048.37 | $158.69 |
| Muse Ember 1.1 | Argo-Bench v1.4.3 (TextQL) | 54.7 | 95% | 66.1 | 61.9 | $50.21 | $4.60 |
| GPT-6.1 Sol (max) | AI Coding Daily (excl. bug finding), Argo-Bench v1.4.3 (TextQL) | 60.3 | 87% | 50.8 | 52.5 | $1,064.66 | $98.84 |
| GPT-6.1 Sol (medium) | AI Coding Daily (excl. bug finding) | 50.8 | 92% | 52.0 | 49.9 | $385.58 | $35.79 |
| Claude Haiku 5.5 (xhigh) | AI Coding Daily (excl. bug finding) | 37.4 | 92% | 48.9 | 37.3 | $680.51 | $15.32 |
| Claude Haiku 5.5 (low) | AI Coding Daily (excl. bug finding) | 24.3 | 92% | 43.2 | 36.5 | $89.99 | $2.03 |
| GPT-6 Luna (low) | AI Coding Daily (excl. bug finding) | 12.8 | 92% | 34.6 | 34.6 | $8.86 | $0.82 |
| GPT-6.3 Astra (high) | VulcanBench Frontier v4 (archived) | 65.5 | 90% | 50.6 | 54.2 | $1,758.41 | $163.24 |
| GPT-6.3 Astra (max) | AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) | 65.4 | 77% | 49.1 | 49.9 | $4,552.62 | $422.63 |
| GPT-6.3 Astra (medium) | VulcanBench Frontier v4 (archived) | 61.9 | 90% | 51.9 | 53.6 | $1,078.57 | $100.13 |
| GPT-6.3 Astra (persistent) | Bug Hunt Bench, AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) | 61.8 | 67% | 46.4 | 46.4 | $11,269.52 | $1,046.19 |
| GPT-6.3 Astra (xhigh) | AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived) | 63.8 | 82% | 47.9 | 51.6 | $2,347.06 | $217.88 |
| Gemini 4 Carbon | AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived) | 59.3 | 82% | — | 44.5 | $5,716.87 | — |
| Muse Ember (max) | Bug Hunt Bench, VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) | 42.9 | 75% | — | 49.4 | $114.55 | — |
| Muse Ember (xhigh) | Bug Hunt Bench, AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) | 37.1 | 67% | — | 45.9 | $94.54 | — |
| Tencent Hy4 Flash | Bug Hunt Bench, VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) | 32.2 | 75% | — | 46.0 | $40.18 | — |

### AI Coding Daily ranking: Plan routes and calibration

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `9c122a3ecb672aae`: measured anchors $9.26 to $431.89 from Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium); anchor ratio 46.7 against the official 21.1. Official Plan anchors are set by GPT-6.2 Sol (low) on ChatGPT Plus (concordant reports) at the low end and Gemini 4 Neon (high) on Google AI Pro (concordant reports) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| GPT-6.2 Astra (high) | 51.55 | 56.06 | 0 |
| GPT-6.2 Astra (medium) | 50.18 | 55.09 | 0 |
| GPT-6.2 Sol (high) | 59.36 | 61.90 | 0 |
| GPT-6.2 Sol (low) | 57.18 | 58.36 | 2 |
| GPT-6.2 Sol (medium) | 60.19 | 62.29 | 0 |
| Gemini 4 Neon (high) | 54.82 | 58.80 | -2 |
| Gemini 4 Neon (medium) | 55.79 | 58.75 | 0 |

Pairwise reversals: Gemini 4 Neon (high) and Gemini 4 Neon (medium); Gemini 4 Neon (high) and GPT-6.2 Sol (low); Gemini 4 Neon (medium) and GPT-6.2 Sol (low). Largest value change: 4.91 points.

### AI Coding Daily ranking: interval outputs

**API basis, main workload: frontier.** Not evaluable: none.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| GPT-6.2 Astra (high) | certified | certified | — | — |
| Gemini 4 Neon (high) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high) |
| GPT-6.2 Astra (medium) | certified | certified | — | — |
| GPT-6.2 Sol (high) | certified | certified | — | — |
| Gemini 4 Neon (medium) | disproved | disproved | GPT-6.2 Astra (medium) | GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (medium) |
| GPT-6.2 Sol (medium) | certified | certified | — | — |
| GPT-6.1 Terra (xhigh) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low) |
| GPT-6.2 Sol (low) | certified | certified | — | — |
| GPT-6.1 Terra (high) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low) |
| GPT-6.1 Terra (medium) | certified | certified | — | — |
| GPT-6 Luna (xhigh) | certified | certified | — | — |
| Claude Haiku 5.5 (medium) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low), GPT-6.1 Terra (medium), GPT-6 Luna (xhigh) |
| GPT-6 Luna (high) | certified | certified | — | — |
| GPT-6 Luna (medium) | certified | certified | — | — | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (medium) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (high) (14 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.34 on 14 configurations, low agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

**API basis, main workload: cheapest at or above quality 49.9** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: GPT-6.2 Sol (low).

Configurations that can be confirmed to qualify: 7 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 8 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 18.8 | certified | certified | disproved |
| Gemini 4 Neon (high) | 15.6 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 15.4 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 12.3 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 10.3 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 10.6 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | 0.0 | disproved | certified | disproved |
| GPT-6.2 Sol (low) | 0.6 | certified | certified | certified |
| GPT-6.1 Terra (high) | -3.0 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -6.0 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -16.4 | disproved | disproved | disproved |
| Claude Haiku 5.5 (medium) | -18.1 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -21.3 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -26.5 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 33.5** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 10 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.1 Terra (medium): GPT-6.1 Terra (low); GPT-6 Luna (xhigh): GPT-6 Luna (low), GPT-6 Luna (non-reasoning).

Bar comparison: compares 11 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 35.3 | certified | certified | disproved |
| Gemini 4 Neon (high) | 32.0 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 31.8 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 28.7 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 26.7 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 27.0 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | 16.4 | certified | certified | disproved |
| GPT-6.2 Sol (low) | 17.0 | certified | certified | disproved |
| GPT-6.1 Terra (high) | 13.4 | certified | certified | disproved |
| GPT-6.1 Terra (medium) | 10.4 | certified | certified | certified |
| GPT-6 Luna (xhigh) | 0.0 | disproved | certified | certified |
| Claude Haiku 5.5 (medium) | -1.7 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -4.9 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -10.1 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 60.5** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 4 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 5 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 8.2 | certified | certified | disproved |
| Gemini 4 Neon (high) | 5.0 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 4.8 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 1.7 | certified | certified | certified |
| Gemini 4 Neon (medium) | -0.3 | disproved | disproved | disproved |
| GPT-6.2 Sol (medium) | 0.0 | disproved | certified | certified |
| GPT-6.1 Terra (xhigh) | -10.6 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -10.0 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -13.6 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -16.6 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -27.0 | disproved | disproved | disproved |
| Claude Haiku 5.5 (medium) | -28.7 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -31.9 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -37.1 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

### AI Coding Daily ranking: scenario shares

The scenario panel is the 14 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261217); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

### API basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (high) | 0.0% | 0.0% | 4.1% | 0.0% | 0.0% | 15.8% | 17.1% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.8% | 1.8% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 70.2% | 100.0% | 100.0% | 43.4% | 43.3% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 25.6% | 0.0% | 0.0% | 39.1% | 37.8% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### API basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 82.8% | 84.2% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 29.2% | 28.0% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 93.9% | 94.2% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.2% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 93.2% | 93.2% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.5% | 0.3% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.1% | 99.3% |
| GPT-6 Luna (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.8% | 98.9% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 8.3% | 7.1% |
| GPT-6.1 Terra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 31.2% | 0.0% | 0.0% | 40.0% | 41.5% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 91.9% | 92.8% |
| GPT-6.2 Astra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 89.4% | 90.8% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 75.3% | 76.6% |
| GPT-6.2 Sol (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.6% | 99.7% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 7.9% | 6.9% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.8% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 2.01 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.16 (+0.00) |
| GPT-6 Luna (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.68 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 1.14 (+0.00) |
| GPT-6 Luna (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.47 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 1.12 (+0.00) |
| GPT-6 Luna (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.88 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 1.16 (+0.00) |
| GPT-6.1 Terra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.35 (+0.00) | 1.37 (+0.00) |
| GPT-6.1 Terra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.60 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 1.32 (+0.00) |
| GPT-6.1 Terra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 1.32 (+0.00) |
| GPT-6.2 Astra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 1.21 (+0.00) |
| GPT-6.2 Astra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.24 (+0.00) | 1.24 (+0.00) |
| GPT-6.2 Sol (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 1.23 (+0.00) |
| GPT-6.2 Sol (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.61 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 1.21 (+0.00) |
| GPT-6.2 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 1.24 (+0.00) |
| Gemini 4 Neon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 1.28 (+0.00) |
| Gemini 4 Neon (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 1.26 (+0.00) |

Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings and O198 published dollar limits; E167): Claude Haiku 5.5 (medium) on Claude Pro, GPT-6 Luna (high) on ChatGPT Pro 500, GPT-6 Luna (medium) on ChatGPT Pro 500, GPT-6 Luna (xhigh) on ChatGPT Pro 500, GPT-6.1 Terra (high) on ChatGPT Pro 500, GPT-6.1 Terra (medium) on ChatGPT Pro 500, GPT-6.1 Terra (xhigh) on ChatGPT Pro 500, GPT-6.2 Astra (high) on ChatGPT Pro 500, GPT-6.2 Astra (medium) on ChatGPT Pro 500 depend on an owner assumption and are unevaluable there (—), never reselected or replaced by API cost.

### Plan basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) on Claude Pro | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 31.7% | 30.7% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.6% | 1.3% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 66.7% | 67.8% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |

### Plan basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) on Claude Pro | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.5% | 98.4% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 100.0% | 100.0% | 97.6% | 100.0% | 100.0% | 75.7% | 75.4% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.5% | 99.6% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 5.6% | 6.0% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 2.4% | 0.0% | 0.0% | 20.8% | 20.6% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) on Claude Pro | 100.0% | — | — | — | — | — | — |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 76.1% | 76.6% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (high) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 89.8% | 90.3% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.5% | 0.0% | 0.0% | 15.1% | 14.3% |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 1.24 (+0.00) |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.61 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 1.21 (+0.00) |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 1.23 (+0.00) |
| Gemini 4 Neon (high) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.30 (+0.00) | 1.28 (+0.00) |
| Gemini 4 Neon (medium) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 1.27 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 49.9 | GPT-6.2 Sol (low) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes |
| quality 33.5 | GPT-6.1 Terra (medium) | not scenario-supported | 48.7% to 50.2% | UU not met, UH not met, HU not met, HH not met | no |
| quality 33.5 | GPT-6 Luna (xhigh) | not scenario-supported | 49.4% to 51.3% | UU not met, UH not met, HU not met, HH not met | no |
| quality 60.5 | GPT-6.2 Sol (high) | not scenario-supported | 49.4% to 50.5% | UU not met, UH not met, HU not met, HH not met | no |
| quality 60.5 | GPT-6.2 Sol (medium) | not scenario-supported | 49.4% to 50.1% | UU not met, UH not met, HU not met, HH not met | no | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.34 on 14 configurations, low agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

### AI Coding Daily ranking: diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 0.34 (interval -0.08 to 0.73), low agreement; panel (14): Claude Haiku 5.5 (medium), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6 Luna (high), GPT-6 Luna (medium), GPT-6 Luna (xhigh), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium).
- **Rank separability (O39, independent-task approximation):** median separation 3.64 value points (API) and 3.64 (Plan); separable adjacent ranks: API 1 of 13, Plan 1 of 13. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; AI Coding Daily: judged points over its eight graded projects read as a binomial share of 80 points (an assumption; the board publishes no error) (O236); Argo-Bench: the mean task score over its 210 tasks read as a binomial share (an assumption; the board states one range for its 95% intervals, ±2 to 8 points, and no row's own error); VulcanBench's published standard error is read as it stands.
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.80 (interval 0.63 to 0.90) on 26 rows. Cognition minus AA: mean -0.8 points, largest 7.0.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset -0.8 points (third party minus AA) — API quality 49.9: GPT-6.2 Sol (low) in all three; API quality 33.5: GPT-6 Luna (xhigh) in all three; API quality 60.5: GPT-6.2 Sol (medium) in all three; Plan quality 49.9: GPT-6.2 Sol (low) in all three; Plan quality 33.5: GPT-6 Luna (xhigh) in all three; Plan quality 60.5: GPT-6.2 Sol (medium) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Claude Code -0.12, Codex -0.08, DSH +0.31, Devin CLI -0.20, GitHub Copilot -0.30, Grok Build +0.10, Kimi Code CLI +0.17, Mistral Vibe -0.22, Muse Code +0.65, OpenCode -0.15, Pi -0.52, Qwen Code -0.19, ZCode +0.69, mini-swe-agent -0.13); API ranks with each agent's effect removed: GPT-6.2 Sol (high) 1; GPT-6.2 Sol (medium) 2; GPT-6.2 Astra (high) 3; GPT-6.2 Astra (medium) 4; Gemini 4 Neon (high) 5; GPT-6.2 Sol (low) 6; Gemini 4 Neon (medium) 7; GPT-6.1 Terra (xhigh) 8; GPT-6.1 Terra (high) 9; GPT-6.1 Terra (medium) 10; GPT-6 Luna (xhigh) 11; GPT-6 Luna (high) 12; GPT-6 Luna (medium) 13; Claude Haiku 5.5 (medium) 14. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): GPT-6.2 Astra (high): Codex; GPT-6.2 Astra (medium): Codex; GPT-6.2 Sol (high): Codex; GPT-6.2 Sol (medium): Codex; GPT-6.2 Sol (low): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.96 (interval 0.84 to 1.00) on 14 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.80 (interval 0.59 to 0.95) on 14 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.67 (interval 0.24 to 0.93) on 14 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.85 (interval 0.68 to 0.98) on 14 rows.
- **Quality source shares:** AA-run 67%, independent 33%.
- **Non-discriminating leaves:** none.
- **Group drift:** estimated; flagged: none.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): no rank changes.
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $36.33 to $3,368.67; 7 rows move; largest move 2 (Gemini 4 Neon (medium)).

- **Basket readiness (E22):** priced leaves cover 50% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: Coding Agent Index, ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 5 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 67% priced quality weight; basket/matched cost-order reversals with separated intervals: 3; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 12 frontier and near-frontier references move API no rank changes (value points per cost doubling 3.08 vs 3.08 frozen); Plan no rank changes (value points per cost doubling 5.68 vs 5.68 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 50.5 over 12 configurations; cheapest at or above it on the API main workload: not unique; possibly GPT-6.2 Sol (medium), GPT-6.2 Sol (low) (compares 7 configurations that can qualify).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (3 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 49.9 against 49.9 / 33.5 / 60.5 frozen; anchors rebuilt from its 3 references move API 4 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium)) (value points per cost doubling 3.45 vs 3.08 frozen); Plan anchors unavailable: fewer than 2 measured references (O157).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 49.9: 8 of 14; quality 33.5: 11 of 14; quality 60.5: 5 of 14; the current population would freeze 49.9 / 33.5 / 60.5; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag.
- **Token mix (E208):** 6 selected routes: mix not reported: the measurement publishes no token-category shares; 8 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 49.9: 8 can qualify, 7 confirmed; GPT-6.2 Sol (low) confirmed cheapest; quality 33.5: 11 can qualify, 10 confirmed; possibly cheapest GPT-6.1 Terra (medium), GPT-6 Luna (xhigh); quality 60.5: 5 can qualify, 4 confirmed; possibly cheapest GPT-6.2 Sol (high), GPT-6.2 Sol (medium).
- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 49.9, with the mean score their missing leaves would need: GPT-6.1 Terra (xhigh) (no missing leaf; reporting precision only).
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 49.9: 8 → 8; quality 33.5: 11 → 11; quality 60.5: 5 → 5; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 14; Bug Hunt: Codex CLI 11, Antigravity CLI 2, Claude Code 1; AI Coding Daily: Codex CLI 11, Antigravity 2, Claude Code 1.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** GPT-6.2 Astra (high) (6 blocked of 966 attempts); GPT-6.2 Astra (medium) (6 blocked of 966 attempts); GPT-6.2 Sol (high) (14 blocked of 966 attempts); GPT-6.2 Sol (medium) (13 blocked of 966 attempts); GPT-6.2 Sol (low) (6 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| AA-Briefcase | no rank changes | no rank changes | 3.12 |
| GDP.pdf | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) | 5 rows move; largest move 2 (GPT-6.1 Terra (high), GPT-6.2 Astra (high), GPT-6.2 Astra (medium)) | 3.05 |
| AutomationBench-AA | 4 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium)) | 6 rows move; largest move 2 (GPT-6.1 Terra (high), GPT-6.2 Astra (medium)) | 3.04 |
| Terminal-Bench 4.1 (AA Index run) | no rank changes | 2 rows move; largest move 1 (GPT-6.1 Terra (xhigh), GPT-6.2 Astra (high)) | 3.07 |
| FrontierCode 2.0 | no rank changes | 2 rows move; largest move 1 (GPT-6.1 Terra (xhigh), GPT-6.2 Astra (high)) | 3.11 |
| Terminal-Bench-Science | no rank changes | 3 rows move; largest move 2 (GPT-6.2 Astra (high)) | 3.08 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 82% | evaluated | no rank changes | 4 rows move; largest move 3 (GPT-6.1 Terra (high), GPT-6.2 Astra (medium)) |
| leave-out:terminalBench | 86% | evaluated | 6 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium)) | 4 rows move; largest move 2 (GPT-6 Luna (xhigh), GPT-6.1 Terra (xhigh)) |
| leave-out:bugHunt | 90% | evaluated | 6 rows move; largest move 2 (Gemini 4 Neon (high), GPT-6.1 Terra (xhigh)) | 6 rows move; largest move 3 (Gemini 4 Neon (high)) |
| leave-out:aiCodingDaily | 92% | evaluated | no rank changes | 2 rows move; largest move 1 (GPT-6.1 Terra (high), GPT-6.1 Terra (medium)) |
| leave-out:vulcanBench | 90% | evaluated | no rank changes | 5 rows move; largest move 3 (GPT-6.1 Terra (medium), GPT-6.2 Astra (medium)) |
| leave-out:gdpPdf | 95% | evaluated | no rank changes | 5 rows move; largest move 2 (GPT-6.1 Terra (high), GPT-6.2 Astra (high), GPT-6.2 Astra (medium)) |
| leave-out:automationBench | 90% | evaluated | 4 rows move; largest move 1 (Claude Haiku 5.5 (medium), Gemini 4 Neon (high), GPT-6 Luna (medium), GPT-6.2 Sol (low)) | 7 rows move; largest move 2 (GPT-6.2 Astra (high)) |
| leave-out:argoBench | 95% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) | no rank changes |
| leave-out:omniscience | 90% | evaluated | no rank changes | 5 rows move; largest move 3 (GPT-6.2 Astra (medium)) |
| leave-out:hle | 97% | evaluated | 4 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium)) | no rank changes |
| leave-out:tbScience | 97% | evaluated | 4 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium)) | 2 rows move; largest move 1 (GPT-6.1 Terra (xhigh), GPT-6.2 Astra (high)) |
| leave-out:critpt | 97% | evaluated | no rank changes | 4 rows move; largest move 1 (GPT-6.1 Terra (high), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium)) |
| leave-source-out:Artificial Analysis | 33% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) | 5 rows move; largest move 3 (GPT-6.2 Astra (medium)) |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | no rank changes |
| api | alternative workload, recalibrated anchors | no rank changes |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | no rank changes |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 2 rows move; largest move 1 (GPT-6.1 Terra (xhigh), GPT-6.2 Astra (high)) |

### AI Coding Daily ranking: release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no basis exceeds the clipping allowance |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: cost term offsetting (-63% of value variance); Plan: cost term offsetting (-86% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 8 of 14 plan rows carry a possibly-superseded or expired route: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500 |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 8 of 14 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | passed | no AA cost note names an omitted pricing term |
| valuation-basis gate (E170) | passed | every ranked row is compatible as captured or after evidenced revaluation |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), the three-stage all-provider plan search (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | not evaluated: no cross-release replay bridge is built (E177) |
| ranking coverage (O166) | fired | ranks 14 of 38 cohort configurations (37%) against 14 of 31 (45%) at v3.12.0; the cohort changed, so the shares are of different cohorts; ranks a smaller share of its cohort than the previous release (O166; informational, no hold) |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: gpt-6.2-astra-xhigh, gpt-6.2-astra, gemini-4-neon, claude-fable-5-2, gpt-6.2-sol, gpt-6.2-sol-xhigh, claude-fable-5-2-xhigh, claude-fable-5-2-high, claude-opus-5-5, muse-ember-1-1, gpt-6.1-sol, gpt-6.1-sol-medium, claude-haiku-5-5, claude-haiku-5-5-low, gpt-6-luna-low, gpt-6.3-astra-high, gpt-6.3-astra, gpt-6.3-astra-medium, gpt-6.3-astra-persistent, gpt-6.3-astra-xhigh, gemini-4-carbon, muse-ember, muse-ember-xhigh, tencent-hy4-flash |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |


## Basket cost by component

USD at API rates for the exact configuration; "—" marks a component without an exact cost.

| Configuration | Coding Agent Index | ITBench-AA | AA-Briefcase | GDP.pdf | AutomationBench-AA | Terminal-Bench 4.1 (AA Index run) | FrontierCode 2.0 | Terminal-Bench-Science | Basket cost | Missing admitted components |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Muse Ember 1.1 (max) | $24.93 | — | $6.88 | $1.27 | $7.76 | $9.18 | $8.35 | $16.76 | $50.21 | none |
| GPT-6.2 Sol (medium) | $184.12 | — | $47.75 | $33.44 | $118.25 | $44.71 | $60.42 | $72.10 | $376.68 | none |
| GPT-6.2 Sol (high) | $245.96 | — | $72.17 | $34.11 | $137.38 | $50.86 | $86.85 | $103.48 | $484.85 | none |
| GPT-6.2 Sol (xhigh) | $289.16 | — | $91.75 | $35.88 | $155.90 | $61.64 | $105.79 | $104.14 | $555.09 | none |
| GPT-6.2 Sol (max) | $391.46 | — | $142.46 | $39.64 | $177.83 | $85.37 | $171.30 | $171.73 | $788.34 | none |
| Gemini 4 Neon (high) | — | — | $384.57 | $46.56 | $614.66 | $324.70 | $648.39 | $710.47 | $2,729.37 | none |
| GPT-6.2 Astra (high) | $763.72 | — | $254.07 | $135.62 | $444.40 | $164.96 | $406.34 | $363.40 | $1,768.79 | none |
| GPT-6.2 Astra (xhigh) | $1,029.73 | — | $322.35 | $140.48 | $498.64 | $190.13 | $494.77 | $438.73 | $2,085.11 | none |
| Gemini 4 Neon (medium) | — | — | $197.27 | $37.15 | $395.07 | $192.99 | $319.95 | $344.82 | $1,487.26 | none |
| Gemini 4 Neon (xhigh) | $2,209.03 | — | $608.91 | $87.50 | $952.12 | $441.97 | $1,141.55 | $1,286.94 | $4,519.00 | none |
| GPT-6.2 Astra (medium) | $387.12 | — | $114.89 | $132.97 | $374.55 | $115.82 | $252.28 | $395.04 | $1,385.56 | none |
| GPT-6.1 Sol (max) | $485.12 | — | $225.74 | $61.16 | $195.01 | $136.78 | $157.92 | $288.05 | $1,064.66 | none |
| GPT-6.2 Sol (low) | $104.73 | — | $16.44 | $33.12 | $86.12 | $23.10 | $29.51 | $28.58 | $216.88 | none |
| GPT-6.2 Astra (max) | $1,647.65 | — | $499.50 | $167.16 | $623.10 | $307.43 | $774.27 | $684.29 | $3,055.74 | none |
| Claude Fable 5.2 (high) | $2,417.20 | — | $1,409.28 | $164.43 | $1,111.12 | $888.94 | $1,271.86 | $1,699.67 | $6,545.30 | none |
| GPT-6.1 Sol (medium) | — | — | $42.26 | $51.97 | $128.97 | $44.60 | $54.33 | $63.45 | $385.58 | none |
| Claude Fable 5.2 (max) | $14,240.29 | — | $5,400.99 | $251.79 | $2,922.55 | $2,084.92 | $5,725.38 | $3,164.41 | $19,550.04 | none |
| Claude Fable 5.2 (xhigh) | $4,981.11 | — | $2,599.26 | $184.92 | $1,494.06 | $1,373.60 | $2,826.64 | $2,195.65 | $10,674.12 | none |
| GPT-6.1 Terra (xhigh) | — | — | $36.93 | $18.23 | $83.83 | $43.36 | $75.27 | $72.80 | $330.42 | none |
| GPT-6.1 Terra (high) | — | — | $25.08 | $17.12 | $71.06 | $28.88 | $51.72 | $43.06 | $236.92 | none |
| Claude Opus 5.5 (max) | $4,061.44 | $146.00 | $1,915.18 | $155.23 | $938.69 | $865.21 | $1,776.08 | $1,397.97 | $7,048.37 | none |
| GPT-6.1 Terra (medium) | — | — | $16.72 | $16.67 | $62.86 | $18.19 | $33.99 | $26.48 | $174.91 | none |
| Claude Haiku 5.5 (xhigh) | — | — | $155.44 | $11.04 | $23.84 | $136.09 | $143.71 | $210.39 | $680.51 | none |
| Claude Haiku 5.5 (low) | — | — | $9.51 | $8.47 | $10.26 | $27.16 | $12.19 | $22.40 | $89.99 | none |
| Claude Haiku 5.5 (medium) | — | — | $48.86 | $8.83 | $13.64 | $50.57 | $30.89 | $67.42 | $220.22 | none |
| GPT-6 Luna (xhigh) | — | — | $7.51 | $3.02 | $15.31 | $16.58 | $17.07 | $34.27 | $93.76 | none |
| GPT-6 Luna (high) | — | — | $5.66 | $2.82 | $13.63 | $8.74 | $12.10 | $20.68 | $63.63 | none |
| GPT-6 Luna (medium) | — | — | $3.01 | $2.66 | $10.89 | $5.16 | $7.43 | $10.13 | $39.29 | none |
| GPT-6 Luna (low) | — | — | $0.55 | $2.57 | $3.86 | $0.36 | $0.97 | $0.54 | $8.86 | none |

### Valuation basis

Valuation-basis gate (E170): 26 compatible as captured, 3 valuation basis unverified (flagged: Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), Claude Fable 5.2 (high)). AA's Index category costs reconcile exactly with the prices AA displays for each configuration at capture, so its applied prices are the prices in force at the release cutoff. Token metering (E176): 29 not published per configuration; AA values cached input at live measurements of each model's typical cache-hit rate. Source intervals (E174): terminalBench: captured, level 95% (tbench.ai: "The whiskers span the 95% confidence interval").

## Plan route selection

The Plan amount is the selected multiple times the cash paid for the fee period (E166), typed by what the measurement establishes; it is not capacity unless it says so. The multiple values only the measured workload's API-equivalent consumption; other plan features are not valued.

| Configuration | Selected route | Plan amount | Basket runs per fee period | Identification | Plan cost (USD per basket run) | Flags | Selection reason |
|---|---|---|---|---|---:|---|---|
| Muse Ember 1.1 (max) | Muse Code Power $50 · Muse Ember 1.1 · owner measurement counted as a concordant report pair (O234) (11.48×, estimate) | fee not established: identified target-workload capacity | — | set-identified | $4.60 | valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| GPT-6.2 Sol (medium) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.62 per month | unidentified | $32.15 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Sol (high) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.48 per month | unidentified | $41.39 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Sol (xhigh) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.42 per month | unidentified | $47.38 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Sol (max) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.30 per month | unidentified | $67.29 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| Gemini 4 Neon (high) | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | $558 per month: observed eligible consumption (capacity not established) | 0.20 per month | unidentified | $97.72 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| GPT-6.2 Astra (high) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 3.05 per month | unidentified | $164.20 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | most favorable plan (O219): the plan whose selected route gives the lowest Plan cost |
| GPT-6.2 Astra (xhigh) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 2.58 per month | unidentified | $193.57 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | most favorable plan (O219): the plan whose selected route gives the lowest Plan cost |
| Gemini 4 Neon (medium) | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | $558 per month: observed eligible consumption (capacity not established) | 0.38 per month | unidentified | $53.25 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| Gemini 4 Neon (xhigh) | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | $558 per month: observed eligible consumption (capacity not established) | 0.12 per month | unidentified | $161.79 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| GPT-6.2 Astra (medium) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 3.89 per month | unidentified | $128.63 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | most favorable plan (O219): the plan whose selected route gives the lowest Plan cost |
| GPT-6.1 Sol (max) | ChatGPT Pro 500 $500 · GPT-6.1 Sol (10.772×, measured) | $5,386 per month: measured-workload capacity | 5.06 per month | unidentified | $98.84 | workload-unmatched; possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.2 Sol (low) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 1.08 per month | unidentified | $18.51 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Astra (max) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 1.76 per month | unidentified | $283.67 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | most favorable plan (O219): the plan whose selected route gives the lowest Plan cost |
| Claude Fable 5.2 (high) | Claude Ultra $200 · common Claude assumption (Wokey, O235) (42.77×, assumption) | $8,554 per month: assumed API-equivalent consumption (owner-named transfer) from claude-max20x-wokey-o235 | 1.31 per month | unidentified | $153.03 | workload-unmatched; owner-named transfer (assumption); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Sol (medium) | ChatGPT Pro 500 $500 · same-model measurement, another effort (O88, O90) (10.772×, measured) | $5,386 per month: API-equivalent consumption measured on the same model at another effort (O88, O90) from chatgpt-pro500-gpt61sol-semianalysis | 13.97 per month | unidentified | $35.79 | workload-unmatched; same-model measurement from another effort (O88, O90); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Fable 5.2 (max) | Claude Ultra $200 · common Claude assumption (Wokey, O235) (42.77×, assumption) | $8,554 per month: assumed API-equivalent consumption (owner-named transfer) from claude-max20x-wokey-o235 | 0.44 per month | unidentified | $457.10 | workload-unmatched; owner-named transfer (assumption); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Fable 5.2 (xhigh) | Claude Ultra $200 · common Claude assumption (Wokey, O235) (42.77×, assumption) | $8,554 per month: assumed API-equivalent consumption (owner-named transfer) from claude-max20x-wokey-o235 | 0.80 per month | unidentified | $249.57 | workload-unmatched; owner-named transfer (assumption); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Terra (xhigh) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 16.30 per month | unidentified | $30.67 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Terra (high) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 22.73 per month | unidentified | $21.99 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Opus 5.5 (max) | Claude Pro $20 · Wokey gateway median (49 accounts, week 12-07 to 12-14), owner-admitted, no owner reading (O235) (44.4167×, estimate) | $888 per month: observed eligible consumption (capacity not established) | 0.13 per month | unidentified | $158.69 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Terra (medium) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 30.79 per month | unidentified | $16.24 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Haiku 5.5 (xhigh) | Claude Pro $20 · common Claude assumption (Wokey, O235) (44.4167×, assumption) | $888 per month: assumed API-equivalent consumption (owner-named transfer) from claude-pro-wokey-o235 | 1.31 per month | unidentified | $15.32 | workload-unmatched; owner-named transfer (assumption); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Haiku 5.5 (low) | Claude Pro $20 · common Claude assumption (Wokey, O235) (44.4167×, assumption) | $888 per month: assumed API-equivalent consumption (owner-named transfer) from claude-pro-wokey-o235 | 9.87 per month | unidentified | $2.03 | workload-unmatched; owner-named transfer (assumption); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Haiku 5.5 (medium) | Claude Pro $20 · common Claude assumption (Wokey, O235) (44.4167×, assumption) | $888 per month: assumed API-equivalent consumption (owner-named transfer) from claude-pro-wokey-o235 | 4.03 per month | unidentified | $4.96 | workload-unmatched; owner-named transfer (assumption); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (xhigh) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 57.45 per month | unidentified | $8.70 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (high) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 84.64 per month | unidentified | $5.91 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (medium) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 137.09 per month | unidentified | $3.65 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (low) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 608.11 per month | unidentified | $0.82 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |

### Route alternatives

Every admissible route-measurement pair in comparator order (E171) and the comparator's pick with the selected pair removed (E179). A larger displayed multiple is arithmetic on the measured workload, never a claim that the route is cheaper on the scored workload. Workday-feasible multiple (E15), for the 29 routed rows: not evaluated: no evidenced quota schema for this route.

| Configuration | Admissible pairs | Unidentified | Pairs (multiple, status) | Leave-selected-out choice |
|---|---:|---:|---|---|
| Muse Ember 1.1 (max) | 1 | 0 | muse-code-power-muse-ember-1-1-owner-reading (10.92×, selected) | none: the configuration would leave the Plan ranking (O224) |
| GPT-6.2 Sol (medium) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-medium-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-medium-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-medium-common-gpt-assumption (10.772×, value 54.65) |
| GPT-6.2 Sol (high) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-high-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-high-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-high-common-gpt-assumption (10.772×, value 54.59) |
| GPT-6.2 Sol (xhigh) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-xhigh-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-xhigh-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-xhigh-common-gpt-assumption (10.772×, value 54.02) |
| GPT-6.2 Sol (max) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-common-gpt-assumption (10.772×, value 53.97) |
| Gemini 4 Neon (high) | 1 | 1 | google-ai-pro-gemini-4-neon-user-reports#m1 (27.9304×, selected) | none: the configuration would leave the Plan ranking (O224) |
| GPT-6.2 Astra (high) | 5 | 5 | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, not selected by the comparator); chatgpt-pro500-gpt-6.2-astra-high-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-high-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, value 51.83) |
| GPT-6.2 Astra (xhigh) | 5 | 5 | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, not selected by the comparator); chatgpt-pro500-gpt-6.2-astra-xhigh-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-xhigh-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, value 51.68) |
| Gemini 4 Neon (medium) | 1 | 1 | google-ai-pro-gemini-4-neon-user-reports#m1 (27.9304×, selected) | none: the configuration would leave the Plan ranking (O224) |
| Gemini 4 Neon (xhigh) | 1 | 1 | google-ai-pro-gemini-4-neon-user-reports#m1 (27.9304×, selected) | none: the configuration would leave the Plan ranking (O224) |
| GPT-6.2 Astra (medium) | 5 | 5 | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, not selected by the comparator); chatgpt-pro500-gpt-6.2-astra-medium-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-medium-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, value 50.44) |
| GPT-6.1 Sol (max) | 4 | 4 | chatgpt-pro500-gpt61sol-semianalysis (10.772×, selected); chatgpt-plus-gpt61sol-semianalysis (10.55×, not selected by the comparator); chatgpt-pro100-gpt61sol-semianalysis (10.55×, not selected by the comparator); chatgpt-pro200-gpt61sol-semianalysis (10.42×, not selected by the comparator) | chatgpt-plus-gpt61sol-semianalysis (10.55×, value 50.50) |
| GPT-6.2 Sol (low) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-low-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-low-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-low-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-low-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-low-common-gpt-assumption (10.772×, value 49.84) |
| GPT-6.2 Astra (max) | 5 | 5 | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, not selected by the comparator); chatgpt-pro500-gpt-6.2-astra-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, value 49.59) |
| Claude Fable 5.2 (high) | 2 | 2 | claude-max20x-claude-fable-5-2-high-common-opus55-assumption (42.77×, selected); claude-max5x-claude-fable-5-2-high-common-opus55-assumption (34.0167×, not selected by the comparator) | claude-max5x-claude-fable-5-2-high-common-opus55-assumption (34.0167×, value 48.12) |
| GPT-6.1 Sol (medium) | 4 | 4 | chatgpt-pro500-gpt-6.1-sol-medium-common-gpt-assumption (10.772×, selected); chatgpt-plus-gpt-6.1-sol-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro100-gpt-6.1-sol-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-sol-medium-common-gpt-assumption (10.42×, not selected by the comparator) | chatgpt-plus-gpt-6.1-sol-medium-common-gpt-assumption (10.55×, value 49.04) |
| Claude Fable 5.2 (max) | 2 | 2 | claude-max20x-claude-fable-5-2-common-opus55-assumption (42.77×, selected); claude-max5x-claude-fable-5-2-common-opus55-assumption (34.0167×, not selected by the comparator) | claude-max5x-claude-fable-5-2-common-opus55-assumption (34.0167×, value 48.15) |
| Claude Fable 5.2 (xhigh) | 2 | 2 | claude-max20x-claude-fable-5-2-xhigh-common-opus55-assumption (42.77×, selected); claude-max5x-claude-fable-5-2-xhigh-common-opus55-assumption (34.0167×, not selected by the comparator) | claude-max5x-claude-fable-5-2-xhigh-common-opus55-assumption (34.0167×, value 46.30) |
| GPT-6.1 Terra (xhigh) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-xhigh-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-xhigh-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-xhigh-common-gpt-assumption (10.55×, value 47.11) |
| GPT-6.1 Terra (high) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-high-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-high-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-high-common-gpt-assumption (10.55×, value 46.91) |
| Claude Opus 5.5 (max) | 6 | 6 | claude-pro-opus55-semianalysis (58.9×, not selected by the comparator); claude-max20x-opus55-semianalysis (58.63×, not selected by the comparator); claude-max5x-opus55-semianalysis (57.25×, not selected by the comparator); claude-pro-wokey-o235 (44.4167×, selected); claude-max20x-wokey-o235 (42.77×, not selected by the comparator); claude-max5x-wokey-o235 (34.0167×, not selected by the comparator) | claude-pro-opus55-semianalysis (58.9×, value 48.23) |
| GPT-6.1 Terra (medium) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-medium-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-medium-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-medium-common-gpt-assumption (10.55×, value 46.03) |
| Claude Haiku 5.5 (xhigh) | 4 | 4 | claude-pro-claude-haiku-5-5-common-opus55-assumption (44.4167×, selected); claude-max20x-claude-haiku-5-5-common-opus55-assumption (42.77×, not selected by the comparator); claude-max5x-claude-haiku-5-5-common-opus55-assumption (34.0167×, not selected by the comparator); opencode-go-claude-haiku-5-5-dollar-limit (1.5×, not selected by the comparator) | claude-max20x-claude-haiku-5-5-common-opus55-assumption (42.77×, value 42.79) |
| Claude Haiku 5.5 (low) | 4 | 4 | claude-pro-claude-haiku-5-5-low-common-opus55-assumption (44.4167×, selected); claude-max20x-claude-haiku-5-5-low-common-opus55-assumption (42.77×, not selected by the comparator); claude-max5x-claude-haiku-5-5-low-common-opus55-assumption (34.0167×, not selected by the comparator); opencode-go-claude-haiku-5-5-low-dollar-limit (1.5×, not selected by the comparator) | claude-max20x-claude-haiku-5-5-low-common-opus55-assumption (42.77×, value 42.56) |
| Claude Haiku 5.5 (medium) | 4 | 4 | claude-pro-claude-haiku-5-5-medium-common-opus55-assumption (44.4167×, selected); claude-max20x-claude-haiku-5-5-medium-common-opus55-assumption (42.77×, not selected by the comparator); claude-max5x-claude-haiku-5-5-medium-common-opus55-assumption (34.0167×, not selected by the comparator); opencode-go-claude-haiku-5-5-medium-dollar-limit (1.5×, not selected by the comparator) | claude-max20x-claude-haiku-5-5-medium-common-opus55-assumption (42.77×, value 41.48) |
| GPT-6 Luna (xhigh) | 5 | 5 | chatgpt-pro500-gpt-6-luna-xhigh-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-xhigh-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-xhigh-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-xhigh-common-gpt-assumption (10.55×, value 40.61) |
| GPT-6 Luna (high) | 5 | 5 | chatgpt-pro500-gpt-6-luna-high-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-high-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-high-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-high-common-gpt-assumption (10.55×, value 38.87) |
| GPT-6 Luna (medium) | 5 | 5 | chatgpt-pro500-gpt-6-luna-medium-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-medium-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-medium-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-medium-common-gpt-assumption (10.55×, value 37.74) |
| GPT-6 Luna (low) | 5 | 5 | chatgpt-pro500-gpt-6-luna-low-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-low-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-low-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-low-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-low-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-low-common-gpt-assumption (10.55×, value 34.15) |

### Route brackets (O144, O146)

A plan meter counts tokens (O126), so a multiple measured on one model or effort is worth the target's price per metered token over the donor's: a Claude transfer (O144) is bracketed by the two models' list prices over the registry's shared token mix, and a same-model cross-effort route (O146) by the two configurations' own Intelligence Index token mixes. Each row is rescored at M × min(1, r) and M × max(1, r) with every other row at its displayed value. ChatGPT transfers are not bracketed (Codex credits are priced per model at API parity, O144). Scores and ranks are unchanged.

7 rows bracketed; 7 change Plan rank within their bracket.

| Plan row | Rule | Price ratio r | Multiple range | Plan value range | Plan rank range |
|---|---|---:|---|---|---|
| Claude Fable 5.2 (max) on claude-max-20x | O144 | 1.750 | 42.77–74.86 | 48.15–49.24 | 16–17 |
| Claude Fable 5.2 (xhigh) on claude-max-20x | O144 | 1.750 | 42.77–74.86 | 47.45–50.28 | 13–18 |
| Claude Fable 5.2 (high) on claude-max-20x | O144 | 1.750 | 42.77–74.86 | 49.28–52.11 | 9–15 |
| GPT-6.1 Sol (medium) on chatgpt-pro-500 | O146 | 0.818 | 8.81–10.77 | 48.13–49.14 | 16–17 |
| Claude Haiku 5.5 (xhigh) on claude-pro | O144 | 0.031 | 1.39–44.42 | 27.56–42.98 | 23–29 |
| Claude Haiku 5.5 (medium) on claude-pro | O144 | 0.031 | 1.39–44.42 | 24.15–41.67 | 25–29 |
| Claude Haiku 5.5 (low) on claude-pro | O144 | 0.031 | 1.39–44.42 | 25.69–42.56 | 24–29 |

### Plan allowance report cells (O71, O81)

80 cells; 3 pass. A cell on a plan the Plan ranking does not list is evidence only (O85).

| Provider | Plan | Model | Unit | Region | Eligible reports | Verdict |
|---|---|---|---|---|---|---|
| Anthropic | Claude (plan redacted) (not listed) | Claude Opus 5.5 | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max (tier not stated; "a Max plan") (not listed) | Claude Opus 5.5 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max (tier unstated) (not listed) | Claude Opus 5.5 | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | Claude Fable 5.2 | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | Claude Fable 5.2 | week | global | 0 of 5 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | Claude Opus 5.5 | 5h | global | 0 of 2 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max 20x | Claude Opus 5.5 | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | Claude Opus 5.5 | week | global | 0 of 17 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | — | week | global | 0 of 6 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | claude-sonnet-5-5 | week | global | 0 of 2 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x / Ultra (not listed) | Claude Opus 5.5 | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | Claude Fable 5.2 | month | global | 1 of 1 | fails: 1 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | Claude Haiku 5.5 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max 5x | Claude Opus 5.5 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max 5x | Claude Opus 5.5 | month | global | 1 of 2 | fails: 1 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | Claude Opus 5.5 | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | — | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | claude-sonnet-5-5 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Pro | Claude Fable 5.2 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Pro | Claude Opus 5.5 | 5h | global | 0 of 9 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Pro | Claude Opus 5.5 | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Pro | Claude Opus 5.5 | week | global | 0 of 9 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Pro | — | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Team Premium (not listed) | Claude Opus 5.5 | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Google | Google AI (tier unstated) (not listed) | gemini-4-argon | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Google | Google AI Pro | Gemini 4 Neon | week | global | 3 of 5 | passes |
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
| Meta | Muse Code Everyday | Muse Ember | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Meta | Muse Code Everyday | Muse Ember 1.1 | week | global | 1 of 1 | fails: 1 non-provisional report(s) in the current partition |
| Meta | Muse Code Power | Muse Ember 1.1 | week | global | 1 of 1 | fails: 1 non-provisional report(s) in the current partition |
| MiniMax | MiniMax M Plan (tier unstated) (not listed) | minimax-m3-1-flash | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| MiniMax | MiniMax Token Plan Max (legacy) (not listed) | minimax-m3-1-flash | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| MiniMax | MiniMax Token Plan Max (legacy) (not listed) | minimax-m3-1-flash | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| MiniMax | MiniMax Token Plan lowest tier (legacy) (not listed) | minimax-m3-1-flash | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| MiniMax | MiniMax lowest tier ("lite") (not listed) | — | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT (legacy account, tier unstated) (not listed) | GPT-6.1 Sol | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Plus | GPT-6.1 Sol | 5h | global | 0 of 4 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | GPT-6.1 Sol | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Plus | GPT-6.2 Astra | 5h | global | 1 of 2 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | GPT-6.2 Astra | week | global | 2 of 3 | passes |
| OpenAI | ChatGPT Plus | GPT-6.2 Sol | 5h | global | 2 of 5 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | GPT-6.2 Sol | week | global | 2 of 3 | passes |
| OpenAI | ChatGPT Plus | GPT-6.3 Astra | week | global | 1 of 2 | fails: 1 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Plus | — | week | global | 0 of 2 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Plus | gpt-5.6-luna-low | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | gpt-5.6-luna-low | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Plus | gpt-6-astra | 5h | global | 0 of 2 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | gpt-6-luna | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | gpt-6-luna | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Plus | gpt-6.1-terra | 5h | global | 0 of 3 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Pro (tier unstated) (not listed) | gpt-6-astra | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro 100 | GPT-6.1 Sol | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro 100 | gpt-6-astra | week | global | 0 of 4 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro 200 (grandfathered 20x) | GPT-6.1 Sol | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro 200 (grandfathered 20x) | gpt-6-astra | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro 500 | GPT-6.1 Sol | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Pro 500 | gpt-6-astra | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Xiaomi | MiMo Token Plan Lite | mimo-v2-6-pro | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Xiaomi | MiMo Token Plan Max | mimo-v2-6-pro | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |

### Measured-only Plan view

Admission: measurement candidates of grade controlled (exact effort, or the same model at another effort, O90) or concordant reports (no owner assumption of any kind, no diagnostics). Selection: the official selector (E111, E88, E85, then the most favorable plan, O219) rerun among the admitted candidates. Panel: rows with an admitted measured candidate; others listed as 'no measured route' (O224: no API-cost row).

| Configuration | Status | Route | Plan cost | Value | Rank |
|---|---|---|---:|---:|---:|
| Muse Ember 1.1 (max) | measured, target-workload identified | muse-code-power-muse-ember-1-1-owner-reading | $4.60 | 60.67 | 1 |
| GPT-6.2 Sol (medium) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $32.15 | 55.07 | 2 |
| GPT-6.2 Sol (high) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $41.39 | 55.01 | 3 |
| GPT-6.2 Sol (xhigh) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $47.38 | 54.44 | 4 |
| GPT-6.2 Sol (max) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $67.29 | 54.39 | 5 |
| Gemini 4 Neon (high) | measured, target-workload unmatched | google-ai-pro-gemini-4-neon-user-reports#m1 | $97.72 | 53.57 | 6 |
| Gemini 4 Neon (medium) | measured, target-workload unmatched | google-ai-pro-gemini-4-neon-user-reports#m1 | $53.25 | 51.99 | 7 |
| Gemini 4 Neon (xhigh) | measured, target-workload unmatched | google-ai-pro-gemini-4-neon-user-reports#m1 | $161.79 | 51.85 | 8 |
| GPT-6.2 Astra (high) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-astra-user-reports#m1 | $215.94 | 51.83 | 9 |
| GPT-6.2 Astra (xhigh) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-astra-user-reports#m1 | $254.56 | 51.68 | 10 |
| GPT-6.1 Sol (max) | measured, target-workload unmatched | chatgpt-pro500-gpt61sol-semianalysis | $98.84 | 50.61 | 11 |
| GPT-6.2 Astra (medium) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-astra-user-reports#m1 | $169.16 | 50.44 | 12 |
| GPT-6.2 Sol (low) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $18.51 | 50.26 | 13 |
| GPT-6.2 Astra (max) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-astra-user-reports#m1 | $373.06 | 49.59 | 14 |
| GPT-6.1 Sol (medium) | measured, target-workload unmatched; measured at another effort (O88, O90) | chatgpt-pro500-gpt-6.1-sol-medium-common-gpt-assumption | $35.79 | 49.14 | 15 |
| Claude Opus 5.5 (max) | measured, target-workload unmatched | claude-pro-wokey-o235 | $158.69 | 46.80 | 16 |
| Claude Fable 5.2 (high) | no measured route | — | — | — | — |
| Claude Fable 5.2 (max) | no measured route | — | — | — | — |
| Claude Fable 5.2 (xhigh) | no measured route | — | — | — | — |
| Claude Haiku 5.5 (low) | no measured route | — | — | — | — |
| Claude Haiku 5.5 (medium) | no measured route | — | — | — | — |
| Claude Haiku 5.5 (xhigh) | no measured route | — | — | — | — |
| GPT-6 Luna (high) | no measured route | — | — | — | — |
| GPT-6 Luna (low) | no measured route | — | — | — | — |
| GPT-6 Luna (medium) | no measured route | — | — | — | — |
| GPT-6 Luna (xhigh) | no measured route | — | — | — | — |
| GPT-6.1 Terra (high) | no measured route | — | — | — | — |
| GPT-6.1 Terra (medium) | no measured route | — | — | — | — |
| GPT-6.1 Terra (xhigh) | no measured route | — | — | — | — |

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `9c122a3ecb672aae`: measured anchors $2.30 to $746.12 from Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6.1 Sol (max), GPT-6.1 Sol (medium), GPT-6.2 Astra (max), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh), Muse Ember 1.1 (max); anchor ratio 324.5 against the official 140.7. Official Plan anchors are set by Muse Ember 1.1 (max) on Muse Code Power (concordant reports) at the low end and Gemini 4 Neon (xhigh) on Google AI Pro (concordant reports) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| Claude Opus 5.5 (max) | 46.80 | 49.89 | 0 |
| GPT-6.1 Sol (max) | 50.61 | 53.35 | 1 |
| GPT-6.1 Sol (medium) ‡ | 49.14 | 51.15 | 0 |
| GPT-6.2 Astra (high) | 51.83 | 55.15 | -2 |
| GPT-6.2 Astra (max) | 49.59 | 52.59 | -1 |
| GPT-6.2 Astra (medium) | 50.44 | 53.58 | -1 |
| GPT-6.2 Astra (xhigh) | 51.68 | 55.12 | -2 |
| GPT-6.2 Sol (high) | 55.01 | 57.12 | -1 |
| GPT-6.2 Sol (low) | 50.26 | 51.79 | 1 |
| GPT-6.2 Sol (max) | 54.39 | 56.86 | -1 |
| GPT-6.2 Sol (medium) | 55.07 | 57.00 | 1 |
| GPT-6.2 Sol (xhigh) | 54.44 | 56.65 | 1 |
| Gemini 4 Neon (high) | 53.57 | 56.30 | 0 |
| Gemini 4 Neon (medium) | 51.99 | 54.29 | 3 |
| Gemini 4 Neon (xhigh) | 51.85 | 54.96 | 1 |
| Muse Ember 1.1 (max) | 60.67 | 61.18 | 0 |

Pairwise reversals: Gemini 4 Neon (xhigh) and Gemini 4 Neon (medium); Gemini 4 Neon (xhigh) and GPT-6.2 Astra (high); Gemini 4 Neon (xhigh) and GPT-6.2 Astra (xhigh); Gemini 4 Neon (medium) and GPT-6.2 Astra (high); Gemini 4 Neon (medium) and GPT-6.2 Astra (xhigh); GPT-6.1 Sol (max) and GPT-6.2 Astra (medium); GPT-6.2 Astra (max) and GPT-6.2 Sol (low); GPT-6.2 Sol (max) and GPT-6.2 Sol (xhigh); GPT-6.2 Sol (high) and GPT-6.2 Sol (medium). Largest value change: 3.44 points.

‡ measured on the same model at another effort (an O88 route; measured evidence under O90).

## Interval outputs

**API basis, main workload: frontier.** Not evaluable: none. Competing without a label of its own (E183): Claude Fable 5.2 (max): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (high): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (xhigh): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| GPT-6.2 Astra (xhigh) | certified | certified | — | — |
| GPT-6.2 Astra (high) | certified | certified | — | — |
| GPT-6.2 Astra (max) | disproved | disproved | GPT-6.2 Astra (xhigh) | GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high) |
| Gemini 4 Neon (high) | disproved | disproved | GPT-6.2 Astra (xhigh) | GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high) |
| Gemini 4 Neon (xhigh) | disproved | disproved | GPT-6.2 Astra (xhigh) | GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (max) |
| GPT-6.2 Astra (medium) | certified | certified | — | — |
| GPT-6.2 Sol (max) | certified | certified | — | — |
| GPT-6.2 Sol (xhigh) | certified | certified | — | — |
| GPT-6.2 Sol (high) | certified | certified | — | — |
| Gemini 4 Neon (medium) | disproved | disproved | GPT-6.2 Astra (medium) | GPT-6.2 Astra (medium), GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.1 Sol (max) |
| GPT-6.2 Sol (medium) | certified | certified | — | — |
| Claude Opus 5.5 (max) | disproved | disproved | GPT-6.2 Astra (xhigh) | GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (max), Gemini 4 Neon (high), Gemini 4 Neon (xhigh), GPT-6.2 Astra (medium), GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), Claude Fable 5.2 (high), GPT-6.2 Sol (medium), GPT-6.1 Sol (max) |
| Muse Ember 1.1 (max) | certified | certified | — | — |
| GPT-6.1 Sol (max) | disproved | disproved | GPT-6.2 Sol (max) | GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high) |
| GPT-6.1 Sol (medium) | disproved | disproved | GPT-6.2 Sol (medium) | GPT-6.2 Sol (medium), Muse Ember 1.1 (max) |
| GPT-6.1 Terra (xhigh) | disproved | disproved | Muse Ember 1.1 (max) | Muse Ember 1.1 (max), GPT-6.2 Sol (low) |
| GPT-6.2 Sol (low) | disproved | disproved | Muse Ember 1.1 (max) | Muse Ember 1.1 (max) |
| GPT-6.1 Terra (high) | disproved | disproved | Muse Ember 1.1 (max) | Muse Ember 1.1 (max), GPT-6.2 Sol (low) |
| GPT-6.1 Terra (medium) | disproved | disproved | Muse Ember 1.1 (max) | Muse Ember 1.1 (max) |
| GPT-6 Luna (xhigh) | disproved | disproved | Muse Ember 1.1 (max) | Muse Ember 1.1 (max) |
| Claude Haiku 5.5 (xhigh) | disproved | disproved | GPT-6.2 Sol (xhigh) | GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), Muse Ember 1.1 (max), GPT-6.1 Sol (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low), GPT-6.1 Terra (high), GPT-6.1 Terra (medium) |
| Claude Haiku 5.5 (medium) | disproved | disproved | Muse Ember 1.1 (max) | Muse Ember 1.1 (max), GPT-6.2 Sol (low), GPT-6.1 Terra (medium), GPT-6 Luna (xhigh) |
| GPT-6 Luna (high) | disproved | disproved | Muse Ember 1.1 (max) | Muse Ember 1.1 (max) |
| Claude Haiku 5.5 (low) | disproved | disproved | Muse Ember 1.1 (max) | Muse Ember 1.1 (max), GPT-6 Luna (high) |
| GPT-6 Luna (low) | certified | certified | — | — |
| GPT-6 Luna (medium) | certified | certified | — | — | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (medium) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (xhigh) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (high) (14 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (xhigh) (22 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.53 on 29 configurations, uncertain agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

**API basis, main workload: cheapest at or above quality 57.6** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: GPT-6.2 Sol (medium).

Configurations that can be confirmed to qualify: 11 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 12 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (xhigh) | 9.7 | certified | certified | disproved |
| GPT-6.2 Astra (high) | 8.8 | certified | certified | disproved |
| GPT-6.2 Astra (max) | 8.5 | certified | certified | disproved |
| Gemini 4 Neon (high) | 5.8 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 6.9 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 5.3 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 4.3 | certified | certified | disproved |
| GPT-6.2 Sol (xhigh) | 2.0 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 1.9 | certified | certified | disproved |
| Gemini 4 Neon (medium) | -0.4 | disproved | disproved | disproved |
| GPT-6.2 Sol (medium) | 0.3 | certified | certified | certified |
| Claude Opus 5.5 (max) | 0.0 | disproved | certified | disproved |
| Muse Ember 1.1 (max) | -5.4 | disproved | disproved | disproved |
| GPT-6.1 Sol (max) | 1.9 | certified | certified | disproved |
| GPT-6.1 Sol (medium) | -6.9 | disproved | disproved | disproved |
| GPT-6.1 Terra (xhigh) | -10.5 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -9.9 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -13.0 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -16.2 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -27.7 | disproved | disproved | disproved |
| Claude Haiku 5.5 (xhigh) | -20.8 | disproved | disproved | disproved |
| Claude Haiku 5.5 (medium) | -30.2 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -32.6 | disproved | disproved | disproved |
| Claude Haiku 5.5 (low) | -34.2 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -45.4 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -37.4 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 41.4** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: Muse Ember 1.1 (max).

Configurations that can be confirmed to qualify: 18 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 19 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (xhigh) | 25.9 | certified | certified | disproved |
| GPT-6.2 Astra (high) | 25.0 | certified | certified | disproved |
| GPT-6.2 Astra (max) | 24.8 | certified | certified | disproved |
| Gemini 4 Neon (high) | 22.0 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 23.1 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 21.5 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 20.6 | certified | certified | disproved |
| GPT-6.2 Sol (xhigh) | 18.3 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 18.1 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 15.8 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 16.5 | certified | certified | disproved |
| Claude Opus 5.5 (max) | 16.2 | certified | certified | disproved |
| Muse Ember 1.1 (max) | 10.9 | certified | certified | certified |
| GPT-6.1 Sol (max) | 18.1 | certified | certified | disproved |
| GPT-6.1 Sol (medium) | 9.3 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | 5.7 | certified | certified | disproved |
| GPT-6.2 Sol (low) | 6.4 | certified | certified | disproved |
| GPT-6.1 Terra (high) | 3.2 | certified | certified | disproved |
| GPT-6.1 Terra (medium) | 0.0 | disproved | certified | disproved |
| GPT-6 Luna (xhigh) | -11.4 | disproved | disproved | disproved |
| Claude Haiku 5.5 (xhigh) | -4.6 | disproved | disproved | disproved |
| Claude Haiku 5.5 (medium) | -13.9 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -16.4 | disproved | disproved | disproved |
| Claude Haiku 5.5 (low) | -17.9 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -29.2 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -21.1 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 61.9** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 6 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Astra (medium): GPT-6.2 Astra (low).

Bar comparison: compares 7 configurations that can qualify and 1 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (xhigh) | 5.3 | certified | certified | disproved |
| GPT-6.2 Astra (high) | 4.4 | certified | certified | disproved |
| GPT-6.2 Astra (max) | 4.2 | certified | certified | disproved |
| Gemini 4 Neon (high) | 1.4 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 2.5 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 0.9 | certified | certified | certified |
| GPT-6.2 Sol (max) | 0.0 | disproved | certified | certified |
| GPT-6.2 Sol (xhigh) | -2.3 | disproved | disproved | disproved |
| GPT-6.2 Sol (high) | -2.4 | disproved | disproved | disproved |
| Gemini 4 Neon (medium) | -4.8 | disproved | disproved | disproved |
| GPT-6.2 Sol (medium) | -4.1 | disproved | disproved | disproved |
| Claude Opus 5.5 (max) | -4.3 | disproved | disproved | disproved |
| Muse Ember 1.1 (max) | -9.7 | disproved | disproved | disproved |
| GPT-6.1 Sol (max) | -2.5 | disproved | disproved | disproved |
| GPT-6.1 Sol (medium) | -11.3 | disproved | disproved | disproved |
| GPT-6.1 Terra (xhigh) | -14.9 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -14.2 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -17.4 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -20.6 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -32.0 | disproved | disproved | disproved |
| Claude Haiku 5.5 (xhigh) | -25.2 | disproved | disproved | disproved |
| Claude Haiku 5.5 (medium) | -34.5 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -37.0 | disproved | disproved | disproved |
| Claude Haiku 5.5 (low) | -38.5 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -49.7 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -41.7 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

## Scenario shares

The scenario panel is the 29 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261217); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

### API basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (high) | 0.0% | 0.0% | 3.9% | 0.0% | 0.0% | 20.5% | 22.1% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.1% | 1.1% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.1% | 1.3% |
| GPT-6.2 Astra (xhigh) | 0.0% | 0.0% | 32.9% | 0.0% | 0.0% | 24.9% | 25.8% |
| GPT-6.2 Sol (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.9% | 4.2% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.4% | 7.0% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.4% | 1.7% |
| GPT-6.2 Sol (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.4% | 2.5% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Muse Ember 1.1 (max) | 100.0% | 100.0% | 63.3% | 100.0% | 100.0% | 37.3% | 34.2% |

### API basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.4% |
| GPT-6.1 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 99.4% | 100.0% | 100.0% | 59.1% | 60.4% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 8.1% | 8.2% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.2% | 9.0% |
| GPT-6.2 Astra (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 65.6% | 65.8% |
| GPT-6.2 Sol (high) | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 21.7% | 22.4% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 0.0% | 0.0% | 4.8% | 0.0% | 0.0% | 30.8% | 32.0% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 14.2% | 12.9% |
| GPT-6.2 Sol (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 15.3% | 15.6% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 0.2% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| Muse Ember 1.1 (max) | 100.0% | 100.0% | 95.6% | 100.0% | 100.0% | 75.3% | 72.9% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 2.1% | 1.9% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.2% | 8.8% |
| GPT-6.1 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.7% | 0.8% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 91.8% | 91.8% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 20.1% | 20.0% |
| GPT-6.2 Astra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 60.8% | 60.6% |
| GPT-6.2 Astra (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 64.7% | 64.8% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 75.2% | 76.9% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.1% | 2.3% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 75.5% | 75.2% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.3% | 99.3% |
| GPT-6.2 Sol (xhigh) | 100.0% | 100.0% | 78.2% | 100.0% | 100.0% | 47.0% | 47.1% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.6% | 1.3% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.4% | 3.4% |
| Muse Ember 1.1 (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 1.12 (+0.00) |
| Claude Fable 5.2 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.14 (+0.00) |
| Claude Fable 5.2 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 1.13 (+0.00) |
| Claude Haiku 5.5 (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.90 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.74 (+0.00) | 0.74 (+0.00) |
| Claude Haiku 5.5 (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.76 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.87 (+0.00) | 0.86 (+0.00) |
| Claude Haiku 5.5 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.66 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.04 (+0.00) | 1.04 (+0.00) |
| Claude Opus 5.5 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 1.13 (+0.00) |
| GPT-6 Luna (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.39 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.80 (+0.00) | 0.80 (+0.00) |
| GPT-6 Luna (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.42 (+0.00) | 0.40 (+0.00) |
| GPT-6 Luna (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.64 (+0.00) | 0.64 (+0.00) |
| GPT-6 Luna (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.63 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.86 (+0.00) | 0.85 (+0.00) |
| GPT-6.1 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.21 (+0.00) |
| GPT-6.1 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.15 (+0.00) |
| GPT-6.1 Terra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 1.11 (+0.00) |
| GPT-6.1 Terra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.55 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.06 (+0.00) | 1.07 (+0.00) |
| GPT-6.1 Terra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.41 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 1.11 (+0.00) |
| GPT-6.2 Astra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 1.22 (+0.00) |
| GPT-6.2 Astra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 1.18 (+0.00) |
| GPT-6.2 Astra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.09 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 1.21 (+0.00) |
| GPT-6.2 Astra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 1.20 (+0.00) |
| GPT-6.2 Sol (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 1.19 (+0.00) |
| GPT-6.2 Sol (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 1.14 (+0.00) |
| GPT-6.2 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.10 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 1.20 (+0.00) |
| GPT-6.2 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.12 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 1.19 (+0.00) |
| GPT-6.2 Sol (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.12 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 1.21 (+0.00) |
| Gemini 4 Neon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 1.17 (+0.00) |
| Gemini 4 Neon (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.14 (+0.00) |
| Gemini 4 Neon (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.18 (+0.00) |
| Muse Ember 1.1 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.43 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 1.21 (+0.00) |

Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings and O198 published dollar limits; E167): Claude Fable 5.2 (high) on Claude Max 20x, Claude Fable 5.2 (max) on Claude Max 20x, Claude Fable 5.2 (xhigh) on Claude Max 20x, Claude Haiku 5.5 (low) on Claude Pro, Claude Haiku 5.5 (medium) on Claude Pro, Claude Haiku 5.5 (xhigh) on Claude Pro, GPT-6 Luna (high) on ChatGPT Pro 500, GPT-6 Luna (low) on ChatGPT Pro 500, GPT-6 Luna (medium) on ChatGPT Pro 500, GPT-6 Luna (xhigh) on ChatGPT Pro 500, GPT-6.1 Terra (high) on ChatGPT Pro 500, GPT-6.1 Terra (medium) on ChatGPT Pro 500, GPT-6.1 Terra (xhigh) on ChatGPT Pro 500, GPT-6.2 Astra (high) on ChatGPT Pro 500, GPT-6.2 Astra (max) on ChatGPT Pro 500, GPT-6.2 Astra (medium) on ChatGPT Pro 500, GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 depend on an owner assumption and are unevaluable there (—), never reselected or replaced by API cost.

### Plan basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Muse Ember 1.1 (max) on Muse Code Power | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.9% | 99.9% |

### Plan basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 56.1% | 57.1% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 34.5% | 35.0% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 99.4% | 100.0% | 100.0% | 58.8% | 58.3% |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 36.4% | 35.6% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 12.6% | 12.4% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.8% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 0.6% |
| Muse Ember 1.1 (max) on Muse Code Power | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.8% | 1.9% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 76.7% | 76.5% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.3% | 2.1% |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 74.9% | 75.0% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.3% | 99.2% |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 100.0% | 100.0% | 78.0% | 100.0% | 100.0% | 47.8% | 47.1% |
| Gemini 4 Neon (high) on Google AI Pro | 100.0% | 100.0% | 99.9% | 100.0% | 100.0% | 69.9% | 70.5% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 3.9% | 3.9% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 64.0% | 63.9% |
| Muse Ember 1.1 (max) on Muse Code Power | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 1.13 (+0.00) |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 1.20 (+0.00) |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 1.13 (+0.00) |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 1.20 (+0.00) |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.14 (+0.00) |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.10 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 1.20 (+0.00) |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.12 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 1.19 (+0.00) |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.12 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 1.19 (+0.00) |
| Gemini 4 Neon (high) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.12 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 1.17 (+0.00) |
| Gemini 4 Neon (medium) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.16 (+0.00) |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 1.18 (+0.00) |
| Muse Ember 1.1 (max) on Muse Code Power | 0.00 (+0.00) | 0.00 (+0.00) | 1.42 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 1.22 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 57.6 | GPT-6.2 Sol (medium) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes |
| quality 41.4 | Muse Ember 1.1 (max) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes |
| quality 61.9 | GPT-6.2 Astra (medium) | not scenario-supported | 49.0% to 50.3% | UU not met, UH not met, HU not met, HH not met | no |
| quality 61.9 | GPT-6.2 Sol (max) | not scenario-supported | 49.7% to 50.4% | UU not met, UH not met, HU not met, HH not met | no | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.53 on 29 configurations, uncertain agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

## Diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 0.53 (interval 0.21 to 0.78), uncertain agreement; panel (29): Claude Fable 5.2 (max), Claude Fable 5.2 (high), Claude Fable 5.2 (xhigh), Claude Haiku 5.5 (xhigh), Claude Haiku 5.5 (low), Claude Haiku 5.5 (medium), Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6 Luna (high), GPT-6 Luna (low), GPT-6 Luna (medium), GPT-6 Luna (xhigh), GPT-6.1 Sol (max), GPT-6.1 Sol (medium), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh), Muse Ember 1.1 (max).
- **Rank separability (O39, independent-task approximation):** median separation 3.18 value points (API) and 3.22 (Plan); separable adjacent ranks: API 1 of 28, Plan 3 of 28. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; AI Coding Daily: judged points over its eight graded projects read as a binomial share of 80 points (an assumption; the board publishes no error) (O236); Argo-Bench: the mean task score over its 210 tasks read as a binomial share (an assumption; the board states one range for its 95% intervals, ±2 to 8 points, and no row's own error); VulcanBench's published standard error is read as it stands.
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.80 (interval 0.63 to 0.90) on 26 rows. Cognition minus AA: mean -0.8 points, largest 7.0.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset -0.8 points (third party minus AA) — API quality 57.6: GPT-6.2 Sol (medium) in all three; API quality 41.4: Muse Ember 1.1 (max) in all three; API quality 61.9: GPT-6.2 Sol (max) in all three; Plan quality 57.6: GPT-6.2 Sol (medium) in all three; Plan quality 41.4: Muse Ember 1.1 (max) in all three; Plan quality 61.9: GPT-6.2 Sol (max) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Claude Code -0.12, Codex -0.08, DSH +0.31, Devin CLI -0.20, GitHub Copilot -0.30, Grok Build +0.10, Kimi Code CLI +0.17, Mistral Vibe -0.22, Muse Code +0.65, OpenCode -0.15, Pi -0.52, Qwen Code -0.19, ZCode +0.69, mini-swe-agent -0.13); API ranks with each agent's effect removed: Muse Ember 1.1 (max) 1; GPT-6.2 Astra (xhigh) 2; GPT-6.2 Astra (high) 3; GPT-6.2 Sol (max) 4; GPT-6.2 Sol (high) 5; GPT-6.2 Sol (xhigh) 6; GPT-6.2 Sol (medium) 7; GPT-6.2 Astra (medium) 8; GPT-6.2 Astra (max) 9; GPT-6.1 Sol (max) 10; Gemini 4 Neon (high) 11; Gemini 4 Neon (xhigh) 12; Gemini 4 Neon (medium) 13; GPT-6.1 Sol (medium) 14; GPT-6.2 Sol (low) 15; Claude Fable 5.2 (max) 16; Claude Fable 5.2 (high) 17; Claude Fable 5.2 (xhigh) 18; GPT-6.1 Terra (xhigh) 19; GPT-6.1 Terra (high) 20; Claude Opus 5.5 (max) 21; GPT-6.1 Terra (medium) 22; GPT-6 Luna (xhigh) 23; Claude Haiku 5.5 (xhigh) 24; GPT-6 Luna (high) 25; Claude Haiku 5.5 (medium) 26; GPT-6 Luna (medium) 27; Claude Haiku 5.5 (low) 28; GPT-6 Luna (low) 29. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): GPT-6.2 Astra (xhigh): Codex; GPT-6.2 Astra (high): Codex; GPT-6.2 Astra (max): Codex; Gemini 4 Neon (xhigh): Antigravity CLI; Claude Fable 5.2 (max): Claude Code; GPT-6.2 Astra (medium): Codex; GPT-6.2 Sol (max): Codex; GPT-6.2 Sol (xhigh): Codex; GPT-6.2 Sol (high): Codex; Claude Fable 5.2 (xhigh): Claude Code; Claude Fable 5.2 (high): Claude Code; GPT-6.2 Sol (medium): Codex; Claude Opus 5.5 (max): Claude Code; Muse Ember 1.1 (max): Muse Code; GPT-6.1 Sol (max): Codex; GPT-6.2 Sol (low): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.76 (interval 0.61 to 0.87) on 29 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.83 (interval 0.68 to 0.92) on 29 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.70 (interval 0.53 to 0.83) on 29 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.61 (interval 0.42 to 0.77) on 29 rows.
- **Quality source shares:** AA-run 77%, independent 22%.
- **Non-discriminating leaves:** none.
- **Group drift:** estimated; flagged: none.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): 15 rows move; largest move 3 (Muse Ember 1.1 (max)).
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $28.46 to $5,785.10; 22 rows move; largest move 5 (GPT-6.2 Astra (xhigh)).

- **Basket readiness (E22):** priced leaves cover 61% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: Coding Agent Index, ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 16 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 78% priced quality weight; basket/matched cost-order reversals with separated intervals: 4; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 20 frontier and near-frontier references move API 6 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), Claude Haiku 5.5 (medium), GPT-6 Luna (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low)) (value points per cost doubling 2.27 vs 2.15 frozen); Plan no rank changes (value points per cost doubling 3.50 vs 3.50 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 59.5 over 23 configurations; cheapest at or above it on the API main workload: not unique; possibly GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high) (compares 9 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315)).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (8 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 57.2 / 47.1 / 61.9 against 57.6 / 41.4 / 61.9 frozen; anchors rebuilt from its 7 references move API 19 rows move; largest move 5 (GPT-6.2 Astra (xhigh)) (value points per cost doubling 3.02 vs 2.15 frozen); Plan 9 rows move; largest move 4 (GPT-6.2 Astra (max)) (value points per cost doubling 3.89 vs 3.50 frozen).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 57.6: 15 of 29; quality 41.4: 22 of 29; quality 61.9: 8 of 29; the current population would freeze 57.6 / 41.4 / 61.9; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag.
- **Token mix (E208):** 16 selected routes: mix not reported: the measurement publishes no token-category shares; 13 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 57.6: 12 can qualify, 11 confirmed; GPT-6.2 Sol (medium) confirmed cheapest; quality 41.4: 19 can qualify, 18 confirmed; Muse Ember 1.1 (max) confirmed cheapest; quality 61.9: 7 can qualify, 6 confirmed; possibly cheapest GPT-6.2 Astra (medium), GPT-6.2 Sol (max).
- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 57.6, with the mean score their missing leaves would need: Claude Opus 5.5 (max) (no missing leaf; reporting precision only).
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 57.6: 15 → 15; quality 41.4: 22 → 22; quality 61.9: 8 → 8; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 29; Bug Hunt: Codex CLI 18, Claude Code 7, Antigravity CLI 3, Muse Code / Meta API 1.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** GPT-6.2 Astra (xhigh) (6 blocked of 966 attempts); GPT-6.2 Astra (high) (6 blocked of 966 attempts); GPT-6.2 Astra (max) (8 blocked of 966 attempts); Claude Fable 5.2 (max) (63 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Astra (medium) (6 blocked of 966 attempts); GPT-6.2 Sol (max) (25 blocked of 966 attempts); GPT-6.2 Sol (xhigh) (22 blocked of 966 attempts); GPT-6.2 Sol (high) (14 blocked of 966 attempts); Claude Fable 5.2 (xhigh) (55 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); Claude Fable 5.2 (high) (51 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Sol (medium) (13 blocked of 966 attempts); Claude Opus 5.5 (77 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.1 Sol (max) (15 blocked of 966 attempts); GPT-6.2 Sol (low) (6 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| AA-Briefcase | 2 rows move; largest move 1 (GPT-6.2 Astra (max), GPT-6.2 Astra (medium)) | 9 rows move; largest move 2 (Claude Opus 5.5 (max)) | 2.22 |
| GDP.pdf | 5 rows move; largest move 2 (Muse Ember 1.1 (max)) | 7 rows move; largest move 2 (GPT-6.2 Astra (medium)) | 2.07 |
| AutomationBench-AA | 7 rows move; largest move 2 (Muse Ember 1.1 (max)) | 12 rows move; largest move 3 (Claude Fable 5.2 (xhigh)) | 2.04 |
| Terminal-Bench 4.1 (AA Index run) | 7 rows move; largest move 2 (Claude Haiku 5.5 (low)) | 2 rows move; largest move 1 (GPT-6.2 Astra (max), GPT-6.2 Sol (low)) | 2.17 |
| FrontierCode 2.0 | 8 rows move; largest move 1 (Claude Fable 5.2 (xhigh), Claude Haiku 5.5 (medium), Gemini 4 Neon (high), GPT-6 Luna (medium), GPT-6.1 Sol (max), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (medium)) | 7 rows move; largest move 2 (GPT-6.2 Astra (max)) | 2.20 |
| Terminal-Bench-Science | 6 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (high), Claude Fable 5.2 (xhigh), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (medium), GPT-6.2 Sol (medium)) | 12 rows move; largest move 2 (Gemini 4 Neon (medium), GPT-6.2 Sol (low)) | 2.19 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 79% | evaluated | 13 rows move; largest move 3 (GPT-6.2 Astra (max)) | 13 rows move; largest move 2 (GPT-6.2 Astra (max)) |
| leave-out:terminalBench | 83% | evaluated | 16 rows move; largest move 2 (GPT-6.2 Astra (high), GPT-6.2 Sol (high), GPT-6.2 Sol (low), Muse Ember 1.1 (max)) | 18 rows move; largest move 4 (GPT-6.1 Terra (medium)) |
| leave-out:bugHunt | 88% | evaluated | 14 rows move; largest move 4 (GPT-6.2 Astra (high)) | 15 rows move; largest move 8 (GPT-6.1 Sol (max), GPT-6.2 Astra (max)) |
| leave-out:vulcanBench | 90% | evaluated | 16 rows move; largest move 3 (GPT-6.2 Astra (max)) | 10 rows move; largest move 2 (Gemini 4 Neon (medium), GPT-6.2 Astra (max)) |
| leave-out:gdpPdf | 93% | evaluated | 15 rows move; largest move 2 (Claude Fable 5.2 (max), GPT-6.2 Astra (max), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), Muse Ember 1.1 (max)) | 16 rows move; largest move 2 (Claude Opus 5.5 (max), Gemini 4 Neon (medium), GPT-6.2 Astra (max), GPT-6.2 Sol (low)) |
| leave-out:automationBench | 87% | evaluated | 14 rows move; largest move 2 (Claude Haiku 5.5 (low), GPT-6 Luna (high), GPT-6 Luna (medium), Muse Ember 1.1 (max)) | 14 rows move; largest move 3 (Gemini 4 Neon (medium)) |
| leave-out:omniscience | 90% | evaluated | 6 rows move; largest move 1 (Claude Fable 5.2 (xhigh), Claude Haiku 5.5 (medium), GPT-6 Luna (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (medium)) | 15 rows move; largest move 2 (Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6.2 Astra (medium)) |
| leave-out:hle | 97% | evaluated | 4 rows move; largest move 1 (Claude Fable 5.2 (xhigh), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh)) | 8 rows move; largest move 2 (Claude Fable 5.2 (xhigh), GPT-6.2 Astra (medium)) |
| leave-out:tbScience | 97% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (xhigh), GPT-6.1 Terra (xhigh)) | 5 rows move; largest move 2 (Claude Fable 5.2 (xhigh)) |
| leave-out:critpt | 97% | evaluated | 4 rows move; largest move 1 (Claude Haiku 5.5 (low), Gemini 4 Neon (high), GPT-6 Luna (medium), GPT-6.1 Sol (max)) | 8 rows move; largest move 1 (Gemini 4 Neon (xhigh), Gemini 4 Neon (medium), GPT-6.2 Astra (max), GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh)) |
| leave-source-out:Artificial Analysis | 22% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | 8 rows move; largest move 1 (Claude Fable 5.2 (xhigh), Gemini 4 Neon (high), GPT-6.1 Sol (max), GPT-6.1 Sol (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh)) | 14 rows move; largest move 2 (Claude Fable 5.2 (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6.2 Astra (medium)) |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | 7 rows move; largest move 2 (Claude Haiku 5.5 (low)) |
| api | alternative workload, recalibrated anchors | 7 rows move; largest move 2 (Claude Haiku 5.5 (low)) |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 2 rows move; largest move 1 (Claude Haiku 5.5 (low), Claude Haiku 5.5 (medium)) |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 2 rows move; largest move 1 (GPT-6.2 Astra (max), GPT-6.2 Sol (low)) |

## Release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no basis exceeds the clipping allowance |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: cost term offsetting (-37% of value variance); Plan: cost term offsetting (-70% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 13 of 29 plan rows carry a possibly-superseded or expired route: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6.1-sol-medium@chatgpt-pro-500, gpt-6.1-sol@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500, gpt-6.2-astra-xhigh@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500 |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 13 of 29 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6.1-sol-medium@chatgpt-pro-500, gpt-6.1-sol@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500, gpt-6.2-astra-xhigh@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | passed | no AA cost note names an omitted pricing term |
| valuation-basis gate (E170) | fired | rows outside the scored valuation outcomes: claude-fable-5-2, claude-fable-5-2-high, claude-fable-5-2-xhigh |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), the three-stage all-provider plan search (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | not evaluated: no cross-release replay bridge is built (E177) |
| ranking coverage (O166) | fired | ranks 29 of 38 cohort configurations (76%) against 28 of 31 (90%) at v3.12.0; the cohort changed, so the shares are of different cohorts; ranks a smaller share of its cohort than the previous release (O166; informational, no hold) |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: gpt-6.3-astra-high, gpt-6.3-astra, gpt-6.3-astra-medium, gpt-6.3-astra-persistent, gpt-6.3-astra-xhigh, gemini-4-carbon, muse-ember, muse-ember-xhigh, tencent-hy4-flash |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |
