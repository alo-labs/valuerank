# ValueRank v3.12.0 Scores

**Updated:** December 17, 2026 · methodology 3.11.0 · SDLC basket v1 · anchor version `v3-2026-12-03-a13-common`

Value = 25% × cost score + 75% × quality. Costs are USD per basket run; the cost score is log-scaled against the frozen anchors of the row's workload (see [methodology.md](methodology.md)).

## Ranking

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.2 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-medium/) | 1 | 60.37 | 64.97 | 6 | 55.21 | 44.31 | 58.84 | 100% | main |
| [GPT-6.2 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-high/) | 2 | 59.87 | 57.86 | 4 | 55.71 | 41.23 | 60.54 | 100% | main |
| [GPT-6.2 Sol (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-xhigh/) | 3 | 59.02 | 54.06 | 5 | 55.40 | 39.57 | 60.67 | 100% | main |
| [GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/) | 4 | 58.35 | 44.19 | 3 | 56.12 | 35.28 | 63.07 | 100% | main |
| [Gemini 4 Neon (high)](https://valuerank.alolabs.dev/models/gemini-4-neon-high/) | 5 | 56.71 | 33.69 | 10 | 53.31 | 20.09 | 64.38 | 100% | main |
| [GPT-6.2 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-low/) | 6 | 56.42 | 80.50 | 14 | 49.07 | 51.07 | 48.40 | 100% | main |
| [Gemini 4 Neon (medium)](https://valuerank.alolabs.dev/models/gemini-4-neon-medium/) | 7 | 56.09 | 50.77 | 12 | 50.27 | 27.51 | 57.86 | 100% | main |
| [GPT-6.2 Astra (high)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-high/) | 8 | 55.59 | 19.09 | 2 | 57.17 | 25.39 | 67.76 | 100% | main |
| [GPT-6.2 Astra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-xhigh/) | 9 | 55.09 | 14.46 | 1 | 57.32 | 23.38 | 68.64 | 100% | main |
| [GPT-6.1 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-1-sol/) | 10 | 54.59 | 36.56 | 9 | 53.70 | 32.99 | 60.60 | 100% | main |
| [GPT-6.2 Astra (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-medium/) | 11 | 54.52 | 25.96 | 8 | 55.12 | 28.38 | 64.04 | 100% | main |
| [GPT-6.1 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-sol-medium/) | 12 | 54.43 | 63.82 | 13 | 49.68 | 44.84 | 51.30 | 100% | main |
| [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 13 | 54.06 | 19.50 | 11 | 52.66 | 13.92 | 65.58 | 100% | main |
| [Claude Haiku 5.5 (xhigh)](https://valuerank.alolabs.dev/models/claude-haiku-5-5/) | 14 | 52.76 | 100.00 | 22 | 41.38 | 54.49 | 37.01 | 100% | main |
| [GPT-6.1 Terra (high)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-high/) | 15 | 52.47 | 75.65 | 19 | 46.05 | 49.99 | 44.74 | 100% | main |
| [GPT-6.1 Terra (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-medium/) | 16 | 52.17 | 84.19 | 21 | 44.55 | 53.70 | 41.50 | 100% | main |
| [GPT-6.1 Terra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-xhigh/) | 17 | 52.10 | 66.29 | 18 | 47.00 | 45.92 | 47.37 | 100% | main |
| [GPT-6.2 Astra (max)](https://valuerank.alolabs.dev/models/gpt-6-2-astra/) | 18 | 51.45 | 3.70 | 7 | 55.20 | 18.70 | 67.37 | 100% | main |
| [Claude Fable 5.2 (high)](https://valuerank.alolabs.dev/models/claude-fable-5-2-high/) | 19 | 51.22 | 21.07 | 16 | 48.30 | 9.39 | 61.27 | 100% | main |
| [Claude Fable 5.2 (max)](https://valuerank.alolabs.dev/models/claude-fable-5-2/) | 20 | 48.79 | 0.00 | 15 | 48.79 | 0.00 | 65.05 | 100% | main |
| [Claude Opus 5.5 (max)](https://valuerank.alolabs.dev/models/claude-opus-5-5/) | 21 | 48.60 | 20.05 | 20 | 45.71 | 8.48 | 58.12 | 100% | main |
| [Claude Fable 5.2 (xhigh)](https://valuerank.alolabs.dev/models/claude-fable-5-2-xhigh/) | 22 | 48.47 | 7.31 | 17 | 47.49 | 3.40 | 62.19 | 100% | main |
| [GPT-6 Luna (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-luna-xhigh/) | 23 | 47.05 | 100.00 | 23 | 38.01 | 63.84 | 29.40 | 100% | main |
| [Claude Haiku 5.5 (medium)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-medium/) | 24 | 45.67 | 100.00 | 24 | 37.04 | 65.48 | 27.57 | 100% | main |
| [GPT-6 Luna (high)](https://valuerank.alolabs.dev/models/gpt-6-luna-high/) | 25 | 44.25 | 100.00 | 25 | 36.11 | 67.45 | 25.67 | 100% | main |
| [Claude Haiku 5.5 (low)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-low/) | 26 | 42.66 | 100.00 | 26 | 35.85 | 72.77 | 23.55 | 100% | main |
| [GPT-6 Luna (medium)](https://valuerank.alolabs.dev/models/gpt-6-luna-medium/) | 27 | 40.09 | 100.00 | 27 | 33.30 | 72.86 | 20.12 | 100% | main |
| [GPT-6 Luna (low)](https://valuerank.alolabs.dev/models/gpt-6-luna-low/) | 28 | 34.52 | 100.00 | 28 | 32.40 | 91.52 | 12.70 | 100% | main |

## Not ranked

| Model | Reasons |
|---|---|
| Gemini 4 Carbon | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived) |
| Muse Ember (max) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |
| Muse Ember (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no Bug Hunt Bench, AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |

## Quality leaf scores

Each leaf's score z on its fixed 0–100 anchors; "—" marks a leaf with no eligible exact-configuration result.

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | VulcanBench Frontier v4 (archived) | GDP.pdf (AA) | AutomationBench-AA | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | CritPt v2 (hard subset) | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (medium) | 41.4 | 53.5 | 68.2 | 88.9 | 29.2 | 70.3 | 67.1 | 50.7 | 60.5 | 64.0 | 58.84 | no |
| GPT-6.2 Sol (high) | 40.2 | 58.1 | 73.6 | 88.9 | 28.8 | 69.9 | 69.2 | 58.3 | 67.6 | 61.5 | 60.54 | no |
| GPT-6.2 Sol (xhigh) | 42.8 | 55.1 | 72.8 | 89.0 | 28.4 | 70.6 | 69.3 | 61.8 | 66.7 | 62.5 | 60.67 | no |
| GPT-6.2 Sol (max) | 44.4 | 60.1 | 79.5 | 88.7 | 30.0 | 71.3 | 70.2 | 64.0 | 67.6 | 62.5 | 63.07 | no |
| Gemini 4 Neon (high) | 43.3 | 63.6 | 72.4 | 87.9 | 33.4 | 79.2 | 76.9 | 68.4 | 65.7 | 59.0 | 64.38 | no |
| GPT-6.2 Sol (low) | 31.4 | 37.9 | 46.5 | 88.4 | 28.6 | 63.2 | 62.4 | 34.5 | 37.1 | 58.0 | 48.40 | no |
| Gemini 4 Neon (medium) | 36.9 | 55.1 | 49.1 | 87.5 | 32.8 | 77.8 | 75.5 | 63.6 | 54.8 | 61.5 | 57.86 | no |
| GPT-6.2 Astra (high) | 47.1 | 62.1 | 97.6 | 89.3 | 28.6 | 76.0 | 73.4 | 65.9 | 75.2 | 71.5 | 67.76 | no |
| GPT-6.2 Astra (xhigh) | 49.0 | 66.2 | 95.0 | 89.1 | 28.0 | 76.1 | 74.1 | 67.3 | 78.6 | 70.5 | 68.64 | no |
| GPT-6.1 Sol (max) | 40.6 | 56.6 | 78.7 | 88.3 | 31.0 | 64.9 | 71.0 | 58.8 | 58.1 | 69.5 | 60.60 | no |
| GPT-6.2 Astra (medium) | 46.6 | 59.1 | 81.2 | 88.9 | 28.4 | 72.8 | 72.4 | 56.0 | 74.8 | 67.5 | 64.04 | no |
| GPT-6.1 Sol (medium) | 33.4 | 48.0 | 42.7 | 86.4 | 30.0 | 62.6 | 70.1 | 46.0 | 37.1 | 67.0 | 51.30 | no |
| Gemini 4 Neon (xhigh) | 44.4 | 65.2 | 78.3 | 87.7 | 28.0 | 79.3 | 77.4 | 71.3 | 70.0 | 60.5 | 65.58 | no |
| Claude Haiku 5.5 (xhigh) | 29.9 | 28.8 | 18.0 | 91.8 | 18.2 | 36.0 | 53.9 | 28.8 | 18.1 | 47.5 | 37.01 | no |
| GPT-6.1 Terra (high) | 37.5 | 42.9 | 11.8 | 79.2 | 28.0 | 58.5 | 63.9 | 35.4 | 33.3 | 61.5 | 44.74 | no |
| GPT-6.1 Terra (medium) | 34.5 | 31.8 | 10.5 | 80.1 | 28.4 | 57.8 | 63.3 | 31.3 | 24.8 | 56.5 | 41.50 | no |
| GPT-6.1 Terra (xhigh) | 36.9 | 46.5 | 20.3 | 83.7 | 26.6 | 59.9 | 64.5 | 42.3 | 41.9 | 60.5 | 47.37 | no |
| GPT-6.2 Astra (max) | 45.4 | 64.6 | 88.1 | 89.4 | 29.8 | 77.2 | 75.0 | 72.2 | 78.1 | 71.5 | 67.37 | no |
| Claude Fable 5.2 (high) | 49.1 | 60.1 | 42.7 | 92.8 | 21.8 | 71.4 | 82.0 | 73.8 | 70.0 | 73.0 | 61.27 | no |
| Claude Fable 5.2 (max) | 48.8 | 61.6 | 59.4 | 93.8 | 24.2 | 76.4 | 83.4 | 80.2 | 73.3 | 76.5 | 65.05 | no |
| Claude Opus 5.5 (max) | 46.9 | 59.1 | 36.4 | 90.2 | 26.2 | 69.5 | 74.1 | 67.9 | 59.0 | 68.0 | 58.12 | no |
| Claude Fable 5.2 (xhigh) | 47.6 | 61.6 | 47.2 | 93.2 | 21.4 | 74.2 | 82.4 | 75.8 | 67.6 | 73.5 | 62.19 | no |
| GPT-6 Luna (xhigh) | 18.4 | 8.1 | 18.7 | 78.8 | 18.6 | 47.8 | 43.5 | 18.9 | 5.2 | 37.0 | 29.40 | no |
| Claude Haiku 5.5 (medium) | 16.1 | 15.2 | 11.5 | 84.0 | 15.2 | 28.6 | 52.1 | 16.8 | 7.1 | 30.5 | 27.57 | no |
| GPT-6 Luna (high) | 18.6 | 5.1 | 12.9 | 57.4 | 18.2 | 47.8 | 43.6 | 15.6 | 2.9 | 31.0 | 25.67 | no |
| Claude Haiku 5.5 (low) | 8.0 | 12.6 | 9.3 | 84.4 | 11.2 | 22.9 | 51.1 | 14.1 | 1.9 | 21.5 | 23.55 | no |
| GPT-6 Luna (medium) | 12.8 | 2.5 | 2.9 | 45.7 | 13.8 | 40.5 | 43.2 | 15.1 | 1.4 | 27.5 | 20.12 | no |
| GPT-6 Luna (low) | 2.2 | 0.0 | 9.3 | 40.8 | 9.0 | 12.0 | 41.0 | 10.2 | 1.0 | 9.5 | 12.70 | no |

## Frontier Leaders ranking

The configurations LiveBench 2.0 has run, normally one per model family at its top effort (Claude Fable 5.2 twice: its xhigh board row and its max-effort value from LiveBench's notes, O227), scored on the shared benchmarks plus LiveBench 2.0 Overall. Anchor version `v3-2026-12-03-a13`; leaves: FrontierCode 2.0 15%, Terminal-Bench 4.1 (AA run) 11%, Bug Hunt Bench 8%, LiveBench 2.0 Overall 15%, VulcanBench Frontier v4 (archived) 10% (software engineering 60%, of which 51% is coding-specific: LiveBench 2.0 Overall counts as SDLC work (O61), but only its Coding and Long Agentic categories are coding tasks (O122)), plus the 6 leaves outside software engineering every ranking shares.

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/) | 1 | 66.97 | 69.31 | 1 | 69.87 | 80.90 | 66.19 | 100% | main |
| [GPT-6.1 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-1-sol/) | 2 | 62.44 | 56.90 | 2 | 67.08 | 75.49 | 64.28 | 100% | main |
| [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 3 | 59.85 | 30.69 | 4 | 60.41 | 32.92 | 69.57 | 100% | main |
| [Claude Opus 5.5 (max)](https://valuerank.alolabs.dev/models/claude-opus-5-5/) | 4 | 54.88 | 29.02 | 6 | 52.40 | 19.10 | 63.50 | 100% | main |
| [GPT-6.2 Astra (max)](https://valuerank.alolabs.dev/models/gpt-6-2-astra/) | 5 | 53.97 | 4.36 | 3 | 63.58 | 42.79 | 70.51 | 100% | main |
| [Claude Fable 5.2 (xhigh)](https://valuerank.alolabs.dev/models/claude-fable-5-2-xhigh/) | 6 | 53.41 | 12.17 | 5 | 52.78 | 9.65 | 67.15 | 100% | main |
| [Claude Fable 5.2 (max)](https://valuerank.alolabs.dev/models/claude-fable-5-2/) | 7 | 51.98 | 0.00 | 7 | 51.98 | 0.00 | 69.31 | 100% | main |

### Frontier Leaders ranking: quality leaf scores

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | LiveBench 2.0 Overall | VulcanBench Frontier v4 (archived) | GDP.pdf (AA) | AutomationBench-AA | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | CritPt v2 (hard subset) | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (max) | 44.4 | 60.1 | 79.5 | 80.3 | 88.7 | 30.0 | 71.3 | 70.2 | 64.0 | 67.6 | 62.5 | 66.19 | no |
| GPT-6.1 Sol (max) | 40.6 | 56.6 | 78.7 | 81.2 | 88.3 | 31.0 | 64.9 | 71.0 | 58.8 | 58.1 | 69.5 | 64.28 | no |
| Gemini 4 Neon (xhigh) | 44.4 | 65.2 | 78.3 | 87.4 | 87.7 | 28.0 | 79.3 | 77.4 | 71.3 | 70.0 | 60.5 | 69.57 | no |
| Claude Opus 5.5 (max) | 46.9 | 59.1 | 36.4 | 83.4 | 90.2 | 26.2 | 69.5 | 74.1 | 67.9 | 59.0 | 68.0 | 63.50 | no |
| GPT-6.2 Astra (max) | 45.4 | 64.6 | 88.1 | 84.9 | 89.4 | 29.8 | 77.2 | 75.0 | 72.2 | 78.1 | 71.5 | 70.51 | no |
| Claude Fable 5.2 (xhigh) | 47.6 | 61.6 | 47.2 | 84.9 | 93.2 | 21.4 | 74.2 | 82.4 | 75.8 | 67.6 | 73.5 | 67.15 | no |
| Claude Fable 5.2 (max) | 48.8 | 61.6 | 59.4 | 84.2 (site note) | 93.8 | 24.2 | 76.4 | 83.4 | 80.2 | 73.3 | 76.5 | 69.31 | no |

(site note): not a board row; the benchmark's owner published this value in a note, with no category scores (O227, E361).

### Frontier Leaders ranking: displayed record and noise

- API basis, displayed record (not a claim; E203): cheapest at or above quality 67.2: GPT-6.2 Astra (max) ($4,703.39 per basket run; 4 reach it); at or above quality 64.3: GPT-6.2 Sol (max) ($1,179.81 per basket run; 6 reach it); at or above quality 69.3: GPT-6.2 Astra (max) ($4,703.39 per basket run; 3 reach it).
- API basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6.2 Astra (max): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (low); below GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).
- API basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 58.1: GPT-6.2 Sol (medium); at or above quality 37.0: Claude Haiku 5.5 (xhigh); at or above quality 63.1: GPT-6.2 Sol (max).
- API basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 67.2: rounding-stable only (contested by GPT-6.1 Sol (max), GPT-6.2 Sol (max)), 2 cheaper rows compared; at or above quality 64.3: rounding-stable only, 0 cheaper rows compared; at or above quality 69.3: rounding-stable only (contested by GPT-6.2 Sol (max)), 2 cheaper rows compared.
- API basis, noise-margin companion (O44; each bar plus 3.8 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 70.9: none; at or above quality 68.0: GPT-6.2 Astra (max) ($4,703.39 per basket run); at or above quality 73.1: none.
- Plan basis, displayed record (not a claim; E203): cheapest at or above quality 67.2: Gemini 4 Neon (xhigh) on Google AI Pro ($240.88 per basket run; 4 reach it); at or above quality 64.3: GPT-6.2 Sol (max) on ChatGPT Plus ($100.71 per basket run; 6 reach it); at or above quality 69.3: Gemini 4 Neon (xhigh) on Google AI Pro ($240.88 per basket run; 3 reach it).
- Plan basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below Gemini 4 Neon (xhigh): Gemini 4 Neon (high), Gemini 4 Neon (medium), Gemini 4 Neon (low); below GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).
- Plan basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 58.1: GPT-6.2 Sol (medium) on ChatGPT Plus; at or above quality 37.0: Claude Haiku 5.5 (xhigh) on Claude Pro; at or above quality 63.1: GPT-6.2 Sol (max) on ChatGPT Plus.
- Plan basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 67.2: rounding-stable only (contested by GPT-6.1 Sol (max) on ChatGPT Pro 500, GPT-6.2 Sol (max) on ChatGPT Plus), 2 cheaper rows compared; at or above quality 64.3: rounding-stable only, 0 cheaper rows compared; at or above quality 69.3: rounding-stable only (contested by GPT-6.2 Sol (max) on ChatGPT Plus), 2 cheaper rows compared.
- Plan basis, noise-margin companion (O44; each bar plus 3.8 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 70.9: none; at or above quality 68.0: Gemini 4 Neon (xhigh) on Google AI Pro ($240.88 per basket run); at or above quality 73.1: none.
- Safety-refusal flags (O63; costs and scores unchanged) on these bars' cheapest rows: GPT-6.2 Astra (max) (8 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966).
- These outputs compare ranked configurations only; listed families shown with an indicative value (O41) are outside them (O43): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), Gemini 4 Neon (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), Claude Fable 5.2 (high), Gemini 4 Neon (medium), GPT-6.2 Sol (medium), GPT-6.1 Sol (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low), Claude Haiku 5.5 (xhigh), GPT-6.1 Terra (high), Claude Haiku 5.5 (medium), GPT-6.1 Terra (medium), GPT-6 Luna (xhigh), Claude Haiku 5.5 (low), GPT-6 Luna (high), GPT-6 Luna (low), GPT-6 Luna (medium), Gemini 4 Carbon, Muse Ember (max), Muse Ember (xhigh).

Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 2.8 value points (median, 95%) to separate, and 3 of 6 adjacent API ranks and 2 of 6 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 4 at correlation 0.3, 4 at correlation 0.6; Plan 3 at correlation 0.3, 3 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 3 Plan rows on an owner assumption (3 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.3 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise.


**Listed frontier families: indicative value, not ranked and not comparable (O41).** Quality is the mean over the leaves the configuration has, renormalised, with no imputation, so these values cannot be compared with the ranking above.

| Configuration | Missing | Quality (remaining leaves) | Quality coverage | Plan value (indicative) | API value (indicative) | API cost (USD per basket run) | Plan cost (USD per basket run) |
|---|---|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra (xhigh) | LiveBench 2.0 Overall | 68.7 | 85% | 57.2 | 65.1 | $3,114.83 | $289.16 |
| GPT-6.2 Astra (high) | LiveBench 2.0 Overall | 67.9 | 85% | 58.9 | 65.9 | $2,532.51 | $235.10 |
| Gemini 4 Neon (high) | LiveBench 2.0 Overall | 65.4 | 85% | — | — | $2,729.37 | $97.72 |
| GPT-6.2 Astra (medium) | LiveBench 2.0 Overall | 64.6 | 85% | 60.4 | 65.9 | $1,772.68 | $164.56 |
| GPT-6.2 Sol (xhigh) | LiveBench 2.0 Overall | 61.6 | 85% | 67.2 | 68.7 | $844.25 | $72.06 |
| GPT-6.2 Sol (high) | LiveBench 2.0 Overall | 61.4 | 85% | 68.6 | 69.5 | $730.80 | $62.38 |
| Claude Fable 5.2 (high) | LiveBench 2.0 Overall | 63.1 | 85% | 56.5 | 53.6 | $8,962.50 | $209.55 |
| Gemini 4 Neon (medium) | LiveBench 2.0 Overall | 59.9 | 85% | — | — | $1,487.26 | $53.25 |
| GPT-6.2 Sol (medium) | LiveBench 2.0 Overall | 59.8 | 85% | 69.9 | 69.9 | $560.79 | $47.87 |
| GPT-6.1 Sol (medium) | LiveBench 2.0 Overall | 53.1 | 85% | — | — | $360.71 | $33.49 |
| GPT-6.1 Terra (xhigh) | LiveBench 2.0 Overall | 49.5 | 85% | — | — | $330.42 | $30.67 |
| GPT-6.2 Sol (low) | LiveBench 2.0 Overall | 50.3 | 85% | 62.7 | 62.7 | $321.61 | $27.45 |
| Claude Haiku 5.5 (xhigh) | LiveBench 2.0 Overall | 39.0 | 85% | — | — | $164.01 | $3.69 |
| GPT-6.1 Terra (high) | LiveBench 2.0 Overall | 47.0 | 85% | — | — | $236.92 | $21.99 |
| Claude Haiku 5.5 (medium) | LiveBench 2.0 Overall | 29.9 | 85% | — | — | $66.79 | $1.50 |
| GPT-6.1 Terra (medium) | LiveBench 2.0 Overall | 44.2 | 85% | — | — | $174.91 | $16.24 |
| GPT-6 Luna (xhigh) | LiveBench 2.0 Overall | 32.0 | 85% | — | — | $76.38 | $7.09 |
| Claude Haiku 5.5 (low) | LiveBench 2.0 Overall | 26.0 | 85% | — | — | $36.79 | $0.83 |
| GPT-6 Luna (high) | LiveBench 2.0 Overall | 28.1 | 85% | — | — | $56.84 | $5.28 |
| GPT-6 Luna (low) | LiveBench 2.0 Overall | 14.4 | 85% | — | — | $7.95 | $0.74 |
| GPT-6 Luna (medium) | LiveBench 2.0 Overall | 22.6 | 85% | — | — | $36.52 | $3.39 |
| Gemini 4 Carbon | VulcanBench Frontier v4 (archived) | 64.4 | 90% | — | 54.6 | $8,856.38 | — |
| Muse Ember (max) | Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 41.5 | 67% | — | 56.1 | $155.92 | — |
| Muse Ember (xhigh) | Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 38.8 | 67% | — | — | $74.03 | — |

### Frontier Leaders ranking: Plan routes and calibration

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `2774ca1a24867d8c`: measured anchors $50.35 to $1,148.42 from Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), GPT-6.1 Sol (max), GPT-6.2 Astra (max), GPT-6.2 Sol (max); anchor ratio 22.8 against the official 9.6. Official Plan anchors are set by GPT-6.2 Sol (max) on ChatGPT Plus (concordant reports) at the low end and Gemini 4 Neon (xhigh) on Google AI Pro (concordant reports) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| Claude Opus 5.5 (max) | 54.88 | 59.81 | 0 |
| GPT-6.1 Sol (max) | 62.44 | 65.43 | 0 |
| GPT-6.2 Astra (max) | 52.88 | 58.42 | 0 |
| GPT-6.2 Sol (max) | 66.97 | 69.10 | 0 |
| Gemini 4 Neon (xhigh) | 59.85 | 64.66 | 0 |

Pairwise reversals: none. Largest value change: 5.54 points.

### Frontier Leaders ranking: interval outputs

**API basis, main workload: frontier.** Not evaluable: none. Competing without a label of its own (E183): Claude Fable 5.2 (max): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (xhigh): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| GPT-6.2 Astra (max) | certified | certified | — | — |
| Gemini 4 Neon (xhigh) | disproved | disproved | GPT-6.2 Astra (max) | GPT-6.2 Astra (max) |
| GPT-6.2 Sol (max) | certified | certified | — | — |
| Claude Opus 5.5 (max) | disproved | disproved | GPT-6.2 Astra (max) | GPT-6.2 Astra (max), Gemini 4 Neon (xhigh), GPT-6.2 Sol (max), GPT-6.1 Sol (max) |
| GPT-6.1 Sol (max) | disproved | disproved | GPT-6.2 Sol (max) | GPT-6.2 Sol (max) | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (max) (8 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966).

**API basis, main workload: cheapest at or above quality 67.2** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187).

**API basis, main workload: cheapest at or above quality 64.3** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187).

**API basis, main workload: cheapest at or above quality 69.3** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187).

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

### Frontier Leaders ranking: scenario shares

The scenario panel is the 7 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261203); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

### API basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.9% | 3.1% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 97.0% | 96.9% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### API basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.2 Astra (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.5% | 98.8% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.5% | 1.2% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 9.7% | 0.0% | 0.0% | 17.9% | 18.5% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.3% | 1.6% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 16.8% | 17.2% |
| GPT-6.2 Astra (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.5% | 98.6% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 30.9% | 31.0% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.30 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.99 (+0.00) | 0.99 (+0.00) |
| Claude Fable 5.2 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.99 (+0.00) | 0.99 (+0.00) |
| Claude Opus 5.5 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.00 (+0.00) | 0.99 (+0.00) |
| GPT-6.1 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.29 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.05 (+0.00) | 1.05 (+0.00) |
| GPT-6.2 Astra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.03 (+0.00) | 1.01 (+0.00) |
| GPT-6.2 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.05 (+0.00) | 1.06 (+0.00) |
| Gemini 4 Neon (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.02 (+0.00) | 1.02 (+0.00) |

Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings and O198 published dollar limits; E167): Claude Fable 5.2 (max) on Claude Max 20x, Claude Fable 5.2 (xhigh) on Claude Max 20x, GPT-6.2 Astra (max) on ChatGPT Pro 500 depend on an owner assumption and are unevaluable there (—), never reselected or replaced by API cost.

### Plan basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.2% |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.9% | 99.8% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Plan basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 17.1% | 16.5% |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 95.5% | 96.0% |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.00 (+0.00) | 0.99 (+0.00) |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.30 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.05 (+0.00) | 1.04 (+0.00) |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.04 (+0.00) | 1.04 (+0.00) |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.01 (+0.00) | 1.00 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 67.2 | GPT-6.2 Astra (max) | labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187) | 100.0% to 100.0% | UU met, UH met, HU met, HH met | no |
| quality 64.3 | GPT-6.2 Sol (max) | labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187) | 100.0% to 100.0% | UU met, UH met, HU met, HH met | no |
| quality 69.3 | GPT-6.2 Astra (max) | labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187) | 100.0% to 100.0% | UU met, UH met, HU met, HH met | no |

### Frontier Leaders ranking: diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: suppressed: 7 rows, below the 8-row floor; panel (7): Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), GPT-6.1 Sol (max), GPT-6.2 Astra (max), GPT-6.2 Sol (max).
- **Rank separability (O39, independent-task approximation):** median separation 2.81 value points (API) and 2.82 (Plan); separable adjacent ranks: API 3 of 6, Plan 2 of 6. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; AI Coding Daily: judged points over its eight graded projects read as a binomial share of 90 points (an assumption; the board publishes no error); Argo-Bench: the mean task score over its 210 tasks read as a binomial share (an assumption; the board states one range for its 95% intervals, ±2 to 8 points, and no row's own error); VulcanBench's published standard error is read as it stands.
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.80 (interval 0.63 to 0.90) on 26 rows. Cognition minus AA: mean -0.8 points, largest 7.0.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset -0.8 points (third party minus AA) — API quality 67.2: GPT-6.2 Astra (max) in all three; API quality 64.3: GPT-6.2 Sol (max) in all three; API quality 69.3: GPT-6.2 Astra (max) in all three; Plan quality 67.2: Gemini 4 Neon (xhigh) in all three; Plan quality 64.3: GPT-6.2 Sol (max) in all three; Plan quality 69.3: Gemini 4 Neon (xhigh) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Claude Code -0.12, Codex -0.08, DeepSeek Harness +0.31, Devin CLI -0.20, GitHub Copilot -0.30, Grok Build +0.10, Kimi Code CLI +0.17, Mistral Vibe -0.22, Muse Code +0.65, OpenCode -0.15, Pi -0.53, Qwen Code -0.19, ZCode +0.69, mini-swe-agent -0.13); API ranks with each agent's effect removed: GPT-6.2 Sol (max) 1; GPT-6.1 Sol (max) 2; GPT-6.2 Astra (max) 3; Gemini 4 Neon (xhigh) 4; Claude Fable 5.2 (xhigh) 5; Claude Opus 5.5 (max) 6; Claude Fable 5.2 (max) 7. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): GPT-6.2 Astra (max): Codex; Gemini 4 Neon (xhigh): Antigravity CLI; Claude Fable 5.2 (max): Claude Code; GPT-6.2 Sol (max): Codex; Claude Fable 5.2 (xhigh): Claude Code; Claude Opus 5.5 (max): Claude Code; GPT-6.1 Sol (max): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.62 (interval -0.07 to 1.00) on 7 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.81 (interval 0.29 to 1.00) on 7 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.90 (interval 0.56 to 1.00) on 7 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.24 (interval -0.41 to 1.00) on 7 rows.
- **Quality source shares:** AA-run 67%, independent 33%.
- **Non-discriminating leaves:** frontierCode, livebench2Overall, terminalBench, vulcanBench.
- **Group drift:** estimated; flagged: swe.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Opus 5.5 (max)).
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $641.10 to $18,714.20; 3 rows move; largest move 2 (Claude Fable 5.2 (max)).

- **Basket readiness (E22):** priced leaves cover 50% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 7 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 67% priced quality weight; basket/matched cost-order reversals with separated intervals: 1; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 5 frontier and near-frontier references move API no rank changes (value points per cost doubling 4.78 vs 4.78 frozen); Plan no rank changes (value points per cost doubling 7.55 vs 7.67 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 67.2 over 7 configurations; cheapest at or above it on the API main workload: GPT-6.2 Astra (max) (confirmed) (compares 2 configurations that can qualify and 2 blocker(s) that can qualify but earn no label (E315)).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (5 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 69.3 / 66.2 / 69.6 against 67.2 / 64.3 / 69.3 frozen; anchors rebuilt from its 4 references move API no rank changes (value points per cost doubling 4.78 vs 4.78 frozen); Plan no rank changes (value points per cost doubling 7.55 vs 7.67 frozen).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 67.2: 4 of 7; quality 64.3: 6 of 7; quality 69.3: 3 of 7; the current population would freeze 67.2 / 64.3 / 69.3; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag. Spacing flag: adjacent bars 2.2 quality points apart at the closest, under the 3.8-point noise margin (O44): the ladder's levels are not statistically distinct, so read the noise-margin companions.
- **Token mix (E208):** 5 selected routes: mix not reported: the measurement publishes no token-category shares; 2 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 67.2: 2 can qualify, 2 confirmed; GPT-6.2 Astra (max) confirmed cheapest; quality 64.3: 4 can qualify, 3 confirmed; GPT-6.2 Sol (max) confirmed cheapest; quality 69.3: 2 can qualify, 2 confirmed; GPT-6.2 Astra (max) confirmed cheapest.
- **What would settle the headline bar (E221, not a claim):** no row is open at quality 67.2.
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 67.2: 4 → 4; quality 64.3: 6 → 6; quality 69.3: 3 → 3; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 7; Bug Hunt: Claude Code 3, Codex CLI 3, Antigravity CLI 1.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** GPT-6.2 Astra (max) (8 blocked of 966 attempts); Claude Fable 5.2 (max) (63 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Sol (max) (25 blocked of 966 attempts); Claude Fable 5.2 (xhigh) (55 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); Claude Opus 5.5 (77 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.1 Sol (max) (15 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| Coding Agent Index | 2 rows move; largest move 1 (Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max)) | no rank changes | 4.84 |
| AA-Briefcase | no rank changes | 2 rows move; largest move 1 (Claude Fable 5.2 (xhigh), GPT-6.2 Astra (max)) | 4.86 |
| GDP.pdf | no rank changes | no rank changes | 4.75 |
| AutomationBench-AA | no rank changes | no rank changes | 4.68 |
| Terminal-Bench 4.1 (AA Index run) | no rank changes | no rank changes | 4.78 |
| FrontierCode 2.0 | no rank changes | no rank changes | 4.80 |
| Terminal-Bench-Science | no rank changes | no rank changes | 4.75 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 85% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Opus 5.5 (max)) | 2 rows move; largest move 1 (Claude Opus 5.5 (max), GPT-6.2 Astra (max)) |
| leave-out:terminalBench | 89% | evaluated | no rank changes | no rank changes |
| leave-out:bugHunt | 92% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max)) | 2 rows move; largest move 1 (Claude Fable 5.2 (xhigh), GPT-6.2 Astra (max)) |
| leave-out:livebench2Overall | 85% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Opus 5.5 (max)) | no rank changes |
| leave-out:vulcanBench | 90% | evaluated | no rank changes | no rank changes |
| leave-out:gdpPdf | 93% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Opus 5.5 (max)) | no rank changes |
| leave-out:automationBench | 87% | evaluated | no rank changes | no rank changes |
| leave-out:omniscience | 90% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max)) | no rank changes |
| leave-out:hle | 97% | evaluated | no rank changes | no rank changes |
| leave-out:tbScience | 97% | evaluated | no rank changes | no rank changes |
| leave-out:critpt | 97% | evaluated | no rank changes | no rank changes |
| leave-source-out:Artificial Analysis | 33% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max)) | no rank changes |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | no rank changes |
| api | alternative workload, recalibrated anchors | no rank changes |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | no rank changes |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | no rank changes |

### Frontier Leaders ranking: release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no basis exceeds the clipping allowance |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: quality term offsetting (cost 101% of value variance); Plan: quality term offsetting (cost 113% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 2 of 7 plan rows carry a possibly-superseded or expired route: gpt-6.1-sol@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500 |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 2 of 7 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6.1-sol@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | passed | no AA cost note names an omitted pricing term |
| valuation-basis gate (E170) | fired | rows outside the scored valuation outcomes: claude-fable-5-2, claude-fable-5-2-xhigh |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), the three-stage all-provider plan search (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | not evaluated: no cross-release replay bridge is built (E177) |
| ranking coverage (O166) | passed | ranks 7 of 31 cohort configurations (23%) against 7 of 31 (23%) at v3.9.0 |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: gpt-6.2-astra-xhigh, gpt-6.2-astra-high, gemini-4-neon-high, gpt-6.2-astra-medium, gpt-6.2-sol-xhigh, gpt-6.2-sol-high, claude-fable-5-2-high, gemini-4-neon-medium, gpt-6.2-sol-medium, gpt-6.1-sol-medium, gpt-6.1-terra-xhigh, gpt-6.2-sol-low, claude-haiku-5-5, gpt-6.1-terra-high, claude-haiku-5-5-medium, gpt-6.1-terra-medium, gpt-6-luna-xhigh, claude-haiku-5-5-low, gpt-6-luna-high, gpt-6-luna-low, gpt-6-luna-medium, gemini-4-carbon, muse-ember, muse-ember-xhigh |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |

## AI Coding Daily ranking

The configurations AI Coding Daily has tested, mostly at high and medium effort, scored on the shared benchmarks plus AI Coding Daily. Anchor version `v3-2026-12-03-a13-aicd`; leaves: FrontierCode 2.0 18%, Terminal-Bench 4.1 (AA run) 14%, Bug Hunt Bench 10%, AI Coding Daily (excl. bug finding) 8%, VulcanBench Frontier v4 (archived) 10% (software engineering 60%), plus the 7 leaves outside software engineering every ranking shares.

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.2 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-medium/) | 1 | 61.02 | 59.17 | 2 | 57.95 | 46.90 | 61.63 | 100% | main |
| [GPT-6.2 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-high/) | 2 | 60.21 | 50.90 | 1 | 58.11 | 42.47 | 63.32 | 100% | main |
| [GPT-6.2 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-low/) | 3 | 57.84 | 77.27 | 6 | 52.66 | 56.59 | 51.36 | 100% | main |
| [Gemini 4 Neon (medium)](https://valuerank.alolabs.dev/models/gemini-4-neon-medium/) | 4 | 56.38 | 42.63 | 7 | 51.43 | 22.81 | 60.97 | 100% | main |
| [Gemini 4 Neon (high)](https://valuerank.alolabs.dev/models/gemini-4-neon-high/) | 5 | 55.65 | 22.73 | 5 | 53.00 | 12.16 | 66.62 | 100% | main |
| [GPT-6.2 Astra (high)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-high/) | 6 | 54.02 | 5.71 | 3 | 57.54 | 19.77 | 70.12 | 100% | main |
| [GPT-6.1 Terra (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-medium/) | 7 | 53.94 | 81.57 | 10 | 48.64 | 60.36 | 44.73 | 100% | main |
| [GPT-6.1 Terra (high)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-high/) | 8 | 53.78 | 71.62 | 9 | 49.63 | 55.04 | 47.83 | 100% | main |
| [GPT-6.2 Astra (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-medium/) | 9 | 53.32 | 13.72 | 4 | 55.90 | 24.05 | 66.52 | 100% | main |
| [GPT-6.1 Terra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-xhigh/) | 10 | 53.14 | 60.72 | 8 | 50.26 | 49.20 | 50.61 | 100% | main |
| [GPT-6 Luna (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-luna-xhigh/) | 11 | 50.09 | 100.00 | 11 | 43.81 | 74.90 | 33.45 | 100% | main |
| [Claude Haiku 5.5 (medium)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-medium/) | 12 | 49.44 | 100.00 | 12 | 43.76 | 77.25 | 32.59 | 100% | main |
| [GPT-6 Luna (high)](https://valuerank.alolabs.dev/models/gpt-6-luna-high/) | 13 | 47.15 | 100.00 | 13 | 42.17 | 80.08 | 29.53 | 100% | main |
| [GPT-6 Luna (medium)](https://valuerank.alolabs.dev/models/gpt-6-luna-medium/) | 14 | 42.89 | 100.00 | 14 | 39.85 | 87.84 | 23.86 | 100% | main |

### AI Coding Daily ranking: quality leaf scores

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | AI Coding Daily (excl. bug finding) | VulcanBench Frontier v4 (archived) | GDP.pdf (AA) | AutomationBench-AA | Argo-Bench v1.4.3 (TextQL) | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | CritPt v2 (hard subset) | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (medium) | 41.4 | 53.5 | 68.2 | 90.9 | 88.9 | 29.2 | 70.3 | 49.4 | 67.1 | 50.7 | 60.5 | 64.0 | 61.63 | no |
| GPT-6.2 Sol (high) | 40.2 | 58.1 | 73.6 | 90.9 | 88.9 | 28.8 | 69.9 | 52.8 | 69.2 | 58.3 | 67.6 | 61.5 | 63.32 | no |
| GPT-6.2 Sol (low) | 31.4 | 37.9 | 46.5 | 89.9 | 88.4 | 28.6 | 63.2 | 24.1 | 62.4 | 34.5 | 37.1 | 58.0 | 51.36 | no |
| Gemini 4 Neon (medium) | 36.9 | 55.1 | 49.1 | 84.6 | 87.5 | 32.8 | 77.8 | 60.7 | 75.5 | 63.6 | 54.8 | 61.5 | 60.97 | no |
| Gemini 4 Neon (high) | 43.3 | 63.6 | 72.4 | 84.8 | 87.9 | 33.4 | 79.2 | 64.4 | 76.9 | 68.4 | 65.7 | 59.0 | 66.62 | no |
| GPT-6.2 Astra (high) | 47.1 | 62.1 | 97.6 | 92.9 | 89.3 | 28.6 | 76.0 | 63.9 | 73.4 | 65.9 | 75.2 | 71.5 | 70.12 | no |
| GPT-6.1 Terra (medium) | 34.5 | 31.8 | 10.5 | 74.4 | 80.1 | 28.4 | 57.8 | 32.9 | 63.3 | 31.3 | 24.8 | 56.5 | 44.73 | no |
| GPT-6.1 Terra (high) | 37.5 | 42.9 | 11.8 | 72.5 | 79.2 | 28.0 | 58.5 | 41.5 | 63.9 | 35.4 | 33.3 | 61.5 | 47.83 | no |
| GPT-6.2 Astra (medium) | 46.6 | 59.1 | 81.2 | 92.0 | 88.9 | 28.4 | 72.8 | 55.4 | 72.4 | 56.0 | 74.8 | 67.5 | 66.52 | no |
| GPT-6.1 Terra (xhigh) | 36.9 | 46.5 | 20.3 | 76.6 | 83.7 | 26.6 | 59.9 | 44.0 | 64.5 | 42.3 | 41.9 | 60.5 | 50.61 | no |
| GPT-6 Luna (xhigh) | 18.4 | 8.1 | 18.7 | 79.1 | 78.8 | 18.6 | 47.8 | 12.8 | 43.5 | 18.9 | 5.2 | 37.0 | 33.45 | no |
| Claude Haiku 5.5 (medium) | 16.1 | 15.2 | 11.5 | 79.9 | 84.0 | 15.2 | 28.6 | 15.4 | 52.1 | 16.8 | 7.1 | 30.5 | 32.59 | no |
| GPT-6 Luna (high) | 18.6 | 5.1 | 12.9 | 75.7 | 57.4 | 18.2 | 47.8 | 10.4 | 43.6 | 15.6 | 2.9 | 31.0 | 29.53 | no |
| GPT-6 Luna (medium) | 12.8 | 2.5 | 2.9 | 64.3 | 45.7 | 13.8 | 40.5 | 10.5 | 43.2 | 15.1 | 1.4 | 27.5 | 23.86 | no |

### AI Coding Daily ranking: displayed record and noise

- API basis, displayed record (not a claim; E203): cheapest at or above quality 50.6: GPT-6.2 Sol (low) ($216.88 per basket run; 8 reach it); at or above quality 33.4: GPT-6 Luna (xhigh) ($76.38 per basket run; 11 reach it); at or above quality 61.6: GPT-6.2 Sol (medium) ($376.68 per basket run; 5 reach it).
- API basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6 Luna (xhigh): GPT-6 Luna (low), GPT-6 Luna (non-reasoning).
- API basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 58.1: GPT-6.2 Sol (medium); at or above quality 37.0: Claude Haiku 5.5 (xhigh); at or above quality 63.1: GPT-6.2 Sol (max).
- API basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 50.6: rounding-stable only, 5 cheaper rows compared; at or above quality 33.4: rounding-stable only (contested by Claude Haiku 5.5 (medium), GPT-6 Luna (high)), 3 cheaper rows compared; at or above quality 61.6: rounding-stable only, 8 cheaper rows compared.
- API basis, noise-margin companion (O44; each bar plus 4.8 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 55.4: GPT-6.2 Sol (medium) ($376.68 per basket run); at or above quality 38.2: GPT-6.1 Terra (medium) ($174.91 per basket run); at or above quality 66.4: GPT-6.2 Astra (medium) ($1,385.56 per basket run).
- Plan basis, displayed record (not a claim; E203): cheapest at or above quality 50.6: GPT-6.2 Sol (low) on ChatGPT Plus ($18.51 per basket run; 8 reach it); at or above quality 33.4: GPT-6 Luna (xhigh) on ChatGPT Pro 500 ($7.09 per basket run; 11 reach it); at or above quality 61.6: GPT-6.2 Sol (medium) on ChatGPT Plus ($32.15 per basket run; 5 reach it).
- Plan basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6 Luna (xhigh): GPT-6 Luna (low), GPT-6 Luna (non-reasoning).
- Plan basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 58.1: GPT-6.2 Sol (medium) on ChatGPT Plus; at or above quality 37.0: Claude Haiku 5.5 (xhigh) on Claude Pro; at or above quality 63.1: GPT-6.2 Sol (max) on ChatGPT Plus.
- Plan basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 50.6: rounding-stable only, 5 cheaper rows compared; at or above quality 33.4: rounding-stable only (contested by Claude Haiku 5.5 (medium) on Claude Pro, GPT-6 Luna (high) on ChatGPT Pro 500), 3 cheaper rows compared; at or above quality 61.6: rounding-stable only, 8 cheaper rows compared.
- Plan basis, noise-margin companion (O44; each bar plus 4.8 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 55.4: GPT-6.2 Sol (medium) on ChatGPT Plus ($32.15 per basket run); at or above quality 38.2: GPT-6.1 Terra (medium) on ChatGPT Pro 500 ($16.24 per basket run); at or above quality 66.4: Gemini 4 Neon (high) on Google AI Pro ($97.72 per basket run).
- Safety-refusal flags (O63; costs and scores unchanged) on these bars' cheapest rows: GPT-6.2 Astra (medium) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966).
- Plan route flags on these bars' cheapest plan rows: GPT-6 Luna (xhigh) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.1 Terra (medium) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)).
- These outputs compare ranked configurations only; listed families shown with an indicative value (O41) are outside them (O43): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (max), Gemini 4 Neon (xhigh), Claude Fable 5.2 (max), GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), Claude Fable 5.2 (xhigh), Claude Fable 5.2 (high), Claude Opus 5.5, GPT-6.1 Sol (max), GPT-6.1 Sol (medium), Claude Haiku 5.5 (xhigh), Claude Haiku 5.5 (low), GPT-6 Luna (low), Gemini 4 Carbon, Muse Ember (max), Muse Ember (xhigh).

Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 3.6 value points (median, 95%) to separate, and 1 of 13 adjacent API ranks and 1 of 13 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 1 at correlation 0.3, 3 at correlation 0.6; Plan 2 at correlation 0.3, 4 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 9 Plan rows on an owner assumption (9 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.5 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise. AI Coding Daily's noise treats its eight graded projects as eight trials of the share of 90 points (n = 8, the wide reading, E263, O228); read as 90 trials, the median threshold would be 2.8 (API) and 2.9 (Plan), with 2 and 3 adjacent ranks separable.


**Listed frontier families: indicative value, not ranked and not comparable (O41).** Quality is the mean over the leaves the configuration has, renormalised, with no imputation, so these values cannot be compared with the ranking above.

| Configuration | Missing | Quality (remaining leaves) | Quality coverage | Plan value (indicative) | API value (indicative) | API cost (USD per basket run) | Plan cost (USD per basket run) |
|---|---|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra (xhigh) | AI Coding Daily (excl. bug finding) | 68.8 | 92% | 51.7 | 55.9 | $2,085.11 | $193.57 |
| GPT-6.2 Astra (max) | AI Coding Daily (excl. bug finding), Argo-Bench v1.4.3 (TextQL) | 68.0 | 87% | 51.0 | 53.6 | $3,055.74 | $283.67 |
| Gemini 4 Neon (xhigh) | Argo-Bench v1.4.3 (TextQL) | 68.0 | 95% | 52.5 | 51.8 | $4,519.00 | $161.79 |
| Claude Fable 5.2 (max) | AI Coding Daily (excl. bug finding), Argo-Bench v1.4.3 (TextQL) | 66.3 | 87% | 49.7 | 49.7 | $19,550.04 | $457.10 |
| GPT-6.2 Sol (max) | AI Coding Daily (excl. bug finding), Argo-Bench v1.4.3 (TextQL) | 63.7 | 87% | 56.5 | 56.3 | $788.34 | $67.29 |
| GPT-6.2 Sol (xhigh) | AI Coding Daily (excl. bug finding) | 61.3 | 92% | 57.6 | 56.0 | $555.09 | $47.38 |
| Claude Fable 5.2 (xhigh) | AI Coding Daily (excl. bug finding) | 63.9 | 92% | 47.9 | 47.9 | $10,674.12 | $249.57 |
| Claude Fable 5.2 (high) | AI Coding Daily (excl. bug finding) | 62.8 | 92% | 49.1 | 47.1 | $6,545.30 | $153.03 |
| Claude Opus 5.5 | AI Coding Daily (excl. bug finding), Argo-Bench v1.4.3 (TextQL) | 59.3 | 87% | 46.2 | 44.5 | $7,048.37 | $158.69 |
| GPT-6.1 Sol (max) | AI Coding Daily (excl. bug finding), Argo-Bench v1.4.3 (TextQL) | 61.4 | 87% | 52.5 | 53.7 | $950.68 | $88.25 |
| GPT-6.1 Sol (medium) | AI Coding Daily (excl. bug finding) | 51.3 | 92% | 53.0 | 50.4 | $360.71 | $33.49 |
| Claude Haiku 5.5 (xhigh) | AI Coding Daily (excl. bug finding) | 37.6 | 92% | 53.2 | 43.6 | $164.01 | $3.69 |
| Claude Haiku 5.5 (low) | AI Coding Daily (excl. bug finding) | 24.4 | 92% | 43.3 | 40.3 | $36.79 | $0.83 |
| GPT-6 Luna (low) | AI Coding Daily (excl. bug finding) | 13.2 | 92% | 34.9 | 34.9 | $7.95 | $0.74 |
| Gemini 4 Carbon | AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived) | 60.2 | 82% | — | 45.1 | $5,716.87 | — |
| Muse Ember (max) | Bug Hunt Bench, VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) | 43.8 | 75% | — | 51.0 | $86.22 | — |
| Muse Ember (xhigh) | Bug Hunt Bench, AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) | 37.1 | 67% | — | 46.7 | $74.03 | — |

### AI Coding Daily ranking: Plan routes and calibration

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `9c122a3ecb672aae`: measured anchors $9.26 to $431.89 from Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium); anchor ratio 46.7 against the official 21.1. Official Plan anchors are set by GPT-6.2 Sol (low) on ChatGPT Plus (concordant reports) at the low end and Gemini 4 Neon (high) on Google AI Pro (concordant reports) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| GPT-6.2 Astra (high) | 52.59 | 57.10 | 0 |
| GPT-6.2 Astra (medium) | 51.07 | 55.98 | 0 |
| GPT-6.2 Sol (high) | 60.21 | 62.74 | 0 |
| GPT-6.2 Sol (low) | 57.84 | 59.01 | 2 |
| GPT-6.2 Sol (medium) | 61.02 | 63.12 | 0 |
| Gemini 4 Neon (high) | 55.65 | 59.63 | -2 |
| Gemini 4 Neon (medium) | 56.38 | 59.34 | 0 |

Pairwise reversals: Gemini 4 Neon (high) and Gemini 4 Neon (medium); Gemini 4 Neon (high) and GPT-6.2 Sol (low); Gemini 4 Neon (medium) and GPT-6.2 Sol (low). Largest value change: 4.91 points.

### AI Coding Daily ranking: interval outputs

**API basis, main workload: frontier.** Not evaluable: none. Competing without a label of its own (E183): Claude Haiku 5.5 (medium): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor.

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
| GPT-6 Luna (high) | certified | certified | — | — |
| GPT-6 Luna (medium) | certified | certified | — | — | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (medium) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (high) (14 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.36 on 14 configurations, low agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

**API basis, main workload: cheapest at or above quality 50.6** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: GPT-6.2 Sol (low).

Configurations that can be confirmed to qualify: 7 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 8 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 19.5 | certified | certified | disproved |
| Gemini 4 Neon (high) | 16.0 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 15.9 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 12.7 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 10.4 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 11.0 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | 0.0 | disproved | certified | disproved |
| GPT-6.2 Sol (low) | 0.7 | certified | certified | certified |
| GPT-6.1 Terra (high) | -2.8 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -5.9 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -17.2 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -21.1 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -26.8 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 33.4** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 10 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.1 Terra (medium): GPT-6.1 Terra (low); GPT-6 Luna (xhigh): GPT-6 Luna (low), GPT-6 Luna (non-reasoning).

Bar comparison: compares 11 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 36.7 | certified | certified | disproved |
| Gemini 4 Neon (high) | 33.2 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 33.1 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 29.9 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 27.5 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 28.2 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | 17.2 | certified | certified | disproved |
| GPT-6.2 Sol (low) | 17.9 | certified | certified | disproved |
| GPT-6.1 Terra (high) | 14.4 | certified | certified | disproved |
| GPT-6.1 Terra (medium) | 11.3 | certified | certified | certified |
| GPT-6 Luna (xhigh) | 0.0 | disproved | certified | certified |
| GPT-6 Luna (high) | -3.9 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -9.6 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 61.6** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 4 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 5 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 8.5 | certified | certified | disproved |
| Gemini 4 Neon (high) | 5.0 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 4.9 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 1.7 | certified | certified | certified |
| Gemini 4 Neon (medium) | -0.7 | disproved | disproved | disproved |
| GPT-6.2 Sol (medium) | 0.0 | disproved | certified | certified |
| GPT-6.1 Terra (xhigh) | -11.0 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -10.3 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -13.8 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -16.9 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -28.2 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -32.1 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -37.8 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

### AI Coding Daily ranking: scenario shares

The scenario panel is the 14 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261203); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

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
| GPT-6.2 Astra (high) | 0.0% | 0.0% | 13.1% | 0.0% | 0.0% | 17.5% | 17.1% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.3% | 2.0% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 65.6% | 100.0% | 100.0% | 43.6% | 42.9% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 21.3% | 0.0% | 0.0% | 36.6% | 38.0% |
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
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 84.9% | 84.8% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 29.2% | 29.0% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 93.5% | 93.1% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.1% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 91.8% | 92.7% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.3% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) | 100.0% | 100.0% | 99.8% | 100.0% | 100.0% | 91.9% | 92.4% |
| GPT-6 Luna (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.5% | 99.6% |
| GPT-6 Luna (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (xhigh) | 100.0% | 100.0% | 88.4% | 100.0% | 100.0% | 65.0% | 65.9% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 7.2% | 7.1% |
| GPT-6.1 Terra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 26.4% | 0.0% | 0.0% | 37.3% | 37.0% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 93.5% | 93.7% |
| GPT-6.2 Astra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 90.3% | 91.2% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 76.6% | 75.8% |
| GPT-6.2 Sol (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.6% | 99.8% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 7.0% | 6.9% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.5% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 2.06 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.12 (+0.00) | 1.12 (+0.00) |
| GPT-6 Luna (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.69 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.14 (+0.00) |
| GPT-6 Luna (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.54 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.09 (+0.00) | 1.10 (+0.00) |
| GPT-6 Luna (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.93 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.11 (+0.00) | 1.12 (+0.00) |
| GPT-6.1 Terra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.49 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 1.32 (+0.00) |
| GPT-6.1 Terra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.63 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 1.29 (+0.00) |
| GPT-6.1 Terra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 1.30 (+0.00) |
| GPT-6.2 Astra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.39 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 1.14 (+0.00) |
| GPT-6.2 Astra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 1.22 (+0.00) |
| GPT-6.2 Sol (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.24 (+0.00) | 1.21 (+0.00) |
| GPT-6.2 Sol (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.62 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 1.16 (+0.00) |
| GPT-6.2 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.30 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.22 (+0.00) |
| Gemini 4 Neon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.29 (+0.00) | 1.28 (+0.00) |
| Gemini 4 Neon (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.34 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 1.25 (+0.00) |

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
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 32.2% | 30.7% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.2% | 0.9% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 66.5% | 68.3% |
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
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.7% | 99.1% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 100.0% | 100.0% | 98.1% | 100.0% | 100.0% | 76.0% | 75.3% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.8% | 99.8% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 7.0% | 7.1% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 1.8% | 0.0% | 0.0% | 18.6% | 18.9% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) on Claude Pro | 100.0% | — | — | — | — | — | — |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 76.7% | 76.4% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (high) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 90.9% | 91.1% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 11.3% | 10.9% |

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
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.33 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.22 (+0.00) |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.65 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 1.18 (+0.00) |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 1.23 (+0.00) |
| Gemini 4 Neon (high) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 1.26 (+0.00) |
| Gemini 4 Neon (medium) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 1.26 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 50.6 | GPT-6.2 Sol (low) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes |
| quality 33.4 | GPT-6.1 Terra (medium) | not scenario-supported | 48.7% to 50.7% | UU not met, UH not met, HU not met, HH not met | no |
| quality 33.4 | GPT-6 Luna (xhigh) | not scenario-supported | 49.8% to 50.9% | UU not met, UH not met, HU not met, HH not met | no |
| quality 61.6 | GPT-6.2 Sol (high) | not scenario-supported | 49.5% to 50.0% | UU not met, UH not met, HU not met, HH not met | no |
| quality 61.6 | GPT-6.2 Sol (medium) | not scenario-supported | 50.1% to 50.2% | UU not met, UH not met, HU not met, HH not met | no | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.36 on 14 configurations, low agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

### AI Coding Daily ranking: diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 0.36 (interval -0.13 to 0.78), low agreement; panel (14): Claude Haiku 5.5 (medium), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6 Luna (high), GPT-6 Luna (medium), GPT-6 Luna (xhigh), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium).
- **Rank separability (O39, independent-task approximation):** median separation 3.57 value points (API) and 3.59 (Plan); separable adjacent ranks: API 1 of 13, Plan 1 of 13. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; AI Coding Daily: judged points over its eight graded projects read as a binomial share of 90 points (an assumption; the board publishes no error); Argo-Bench: the mean task score over its 210 tasks read as a binomial share (an assumption; the board states one range for its 95% intervals, ±2 to 8 points, and no row's own error); VulcanBench's published standard error is read as it stands.
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.80 (interval 0.63 to 0.90) on 26 rows. Cognition minus AA: mean -0.8 points, largest 7.0.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset -0.8 points (third party minus AA) — API quality 50.6: GPT-6.2 Sol (low) in all three; API quality 33.4: GPT-6 Luna (xhigh) in all three; API quality 61.6: GPT-6.2 Sol (medium) in all three; Plan quality 50.6: GPT-6.2 Sol (low) in all three; Plan quality 33.4: GPT-6 Luna (xhigh) in all three; Plan quality 61.6: GPT-6.2 Sol (medium) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Claude Code -0.12, Codex -0.08, DeepSeek Harness +0.31, Devin CLI -0.20, GitHub Copilot -0.30, Grok Build +0.10, Kimi Code CLI +0.17, Mistral Vibe -0.22, Muse Code +0.65, OpenCode -0.15, Pi -0.53, Qwen Code -0.19, ZCode +0.69, mini-swe-agent -0.13); API ranks with each agent's effect removed: GPT-6.2 Sol (high) 1; GPT-6.2 Sol (medium) 2; GPT-6.2 Astra (high) 3; GPT-6.2 Astra (medium) 4; Gemini 4 Neon (high) 5; GPT-6.2 Sol (low) 6; Gemini 4 Neon (medium) 7; GPT-6.1 Terra (xhigh) 8; GPT-6.1 Terra (high) 9; GPT-6.1 Terra (medium) 10; GPT-6 Luna (xhigh) 11; Claude Haiku 5.5 (medium) 12; GPT-6 Luna (high) 13; GPT-6 Luna (medium) 14. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): GPT-6.2 Astra (high): Codex; GPT-6.2 Astra (medium): Codex; GPT-6.2 Sol (high): Codex; GPT-6.2 Sol (medium): Codex; GPT-6.2 Sol (low): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.96 (interval 0.84 to 1.00) on 14 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.82 (interval 0.55 to 1.00) on 14 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.71 (interval 0.39 to 0.93) on 14 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.85 (interval 0.67 to 1.00) on 14 rows.
- **Quality source shares:** AA-run 67%, independent 33%.
- **Non-discriminating leaves:** none.
- **Group drift:** estimated; flagged: none.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): 2 rows move; largest move 1 (GPT-6.2 Astra (high), GPT-6.2 Sol (medium)).
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $30.38 to $3,424.97; 8 rows move; largest move 1 (Claude Haiku 5.5 (medium), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6 Luna (xhigh), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium)).

- **Basket readiness (E22):** priced leaves cover 50% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: Coding Agent Index, ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 5 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 67% priced quality weight; basket/matched cost-order reversals with separated intervals: 1; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 14 frontier and near-frontier references move API no rank changes (value points per cost doubling 3.04 vs 3.04 frozen); Plan no rank changes (value points per cost doubling 5.68 vs 5.68 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 50.6 over 14 configurations; cheapest at or above it on the API main workload: GPT-6.2 Sol (low) (confirmed) (compares 8 configurations that can qualify).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (3 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 32.6 against 50.6 / 33.4 / 61.6 frozen; anchors rebuilt from its 3 references move API 10 rows move; largest move 4 (GPT-6.1 Terra (xhigh), GPT-6.2 Sol (high)) (value points per cost doubling 6.16 vs 3.04 frozen); Plan anchors unavailable: fewer than 2 measured references (O157).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 50.6: 8 of 14; quality 33.4: 11 of 14; quality 61.6: 5 of 14; the current population would freeze 50.6 / 33.4 / 61.6; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag.
- **Token mix (E208):** 6 selected routes: mix not reported: the measurement publishes no token-category shares; 8 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 50.6: 8 can qualify, 7 confirmed; GPT-6.2 Sol (low) confirmed cheapest; quality 33.4: 11 can qualify, 10 confirmed; possibly cheapest GPT-6.1 Terra (medium), GPT-6 Luna (xhigh); quality 61.6: 5 can qualify, 4 confirmed; possibly cheapest GPT-6.2 Sol (high), GPT-6.2 Sol (medium).
- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 50.6, with the mean score their missing leaves would need: GPT-6.1 Terra (xhigh) (no missing leaf; reporting precision only).
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 50.6: 8 → 8; quality 33.4: 11 → 11; quality 61.6: 5 → 5; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 14; Bug Hunt: Codex CLI 11, Antigravity CLI 2, Claude Code 1; AI Coding Daily: Codex CLI 11, Antigravity 2, Claude Code 1.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** GPT-6.2 Astra (high) (6 blocked of 966 attempts); GPT-6.2 Astra (medium) (6 blocked of 966 attempts); GPT-6.2 Sol (high) (14 blocked of 966 attempts); GPT-6.2 Sol (medium) (13 blocked of 966 attempts); GPT-6.2 Sol (low) (6 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| AA-Briefcase | 2 rows move; largest move 1 (Claude Haiku 5.5 (medium), GPT-6 Luna (xhigh)) | 2 rows move; largest move 1 (GPT-6.1 Terra (xhigh), GPT-6.2 Astra (medium)) | 3.08 |
| GDP.pdf | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) | 3 rows move; largest move 2 (GPT-6.2 Astra (medium)) | 3.02 |
| AutomationBench-AA | 4 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium)) | 2 rows move; largest move 1 (GPT-6.1 Terra (high), GPT-6.2 Astra (medium)) | 2.99 |
| Terminal-Bench 4.1 (AA Index run) | 2 rows move; largest move 1 (Claude Haiku 5.5 (medium), GPT-6 Luna (xhigh)) | 5 rows move; largest move 2 (GPT-6.2 Astra (high)) | 3.03 |
| FrontierCode 2.0 | no rank changes | 5 rows move; largest move 2 (GPT-6.2 Astra (high)) | 3.07 |
| Terminal-Bench-Science | no rank changes | 4 rows move; largest move 4 (GPT-6.2 Astra (high)) | 3.05 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 82% | evaluated | 4 rows move; largest move 1 (Claude Haiku 5.5 (medium), GPT-6 Luna (xhigh), GPT-6.2 Astra (high), GPT-6.2 Sol (medium)) | 3 rows move; largest move 2 (GPT-6.2 Astra (medium)) |
| leave-out:terminalBench | 86% | evaluated | 6 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium)) | 2 rows move; largest move 1 (GPT-6.1 Terra (medium), GPT-6.2 Astra (high)) |
| leave-out:bugHunt | 90% | evaluated | 9 rows move; largest move 3 (Gemini 4 Neon (high)) | 5 rows move; largest move 4 (GPT-6.2 Astra (high)) |
| leave-out:aiCodingDaily | 92% | evaluated | 2 rows move; largest move 1 (GPT-6.2 Astra (high), GPT-6.2 Sol (medium)) | 2 rows move; largest move 1 (GPT-6.1 Terra (high), GPT-6.1 Terra (medium)) |
| leave-out:vulcanBench | 90% | evaluated | 4 rows move; largest move 1 (Claude Haiku 5.5 (medium), GPT-6 Luna (high), GPT-6.2 Astra (high), GPT-6.2 Sol (medium)) | 2 rows move; largest move 2 (GPT-6.1 Terra (medium), GPT-6.2 Astra (medium)) |
| leave-out:gdpPdf | 95% | evaluated | 2 rows move; largest move 1 (Claude Haiku 5.5 (medium), GPT-6 Luna (xhigh)) | 3 rows move; largest move 2 (GPT-6.2 Astra (medium)) |
| leave-out:automationBench | 90% | evaluated | 2 rows move; largest move 1 (Claude Haiku 5.5 (medium), GPT-6 Luna (xhigh)) | 4 rows move; largest move 1 (Claude Haiku 5.5 (medium), GPT-6 Luna (xhigh), GPT-6.1 Terra (high), GPT-6.1 Terra (medium)) |
| leave-out:argoBench | 95% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) | 2 rows move; largest move 1 (GPT-6.1 Terra (medium), GPT-6.2 Astra (high)) |
| leave-out:omniscience | 90% | evaluated | no rank changes | 2 rows move; largest move 2 (GPT-6.1 Terra (medium), GPT-6.2 Astra (medium)) |
| leave-out:hle | 97% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) | 2 rows move; largest move 1 (GPT-6.1 Terra (medium), GPT-6.2 Astra (high)) |
| leave-out:tbScience | 97% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) | 5 rows move; largest move 2 (GPT-6.2 Astra (high)) |
| leave-out:critpt | 97% | evaluated | 2 rows move; largest move 1 (Claude Haiku 5.5 (medium), GPT-6 Luna (xhigh)) | no rank changes |
| leave-source-out:Artificial Analysis | 33% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | no rank changes | 3 rows move; largest move 2 (GPT-6.2 Astra (medium)) |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | 2 rows move; largest move 1 (Claude Haiku 5.5 (medium), GPT-6 Luna (xhigh)) |
| api | alternative workload, recalibrated anchors | 2 rows move; largest move 1 (Claude Haiku 5.5 (medium), GPT-6 Luna (xhigh)) |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 5 rows move; largest move 2 (GPT-6.2 Astra (high)) |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 5 rows move; largest move 2 (GPT-6.2 Astra (high)) |

### AI Coding Daily ranking: release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no basis exceeds the clipping allowance |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: cost term offsetting (-81% of value variance); Plan: cost term offsetting (-88% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 8 of 14 plan rows carry a possibly-superseded or expired route: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500 |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 8 of 14 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | fired | ranked at the published cost; compete in interval outputs and the scenario labels' BlockerSafe test over [C, factor × C] ([C, ∞) without a stated factor, O98) without a label (scenario frequencies draw them at the published cost, O114), and leave the anchor population at the next freeze: claude-haiku-5-5-medium (up to 5×) |
| valuation-basis gate (E170) | passed | every ranked row is compatible as captured or after evidenced revaluation |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), the three-stage all-provider plan search (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | not evaluated: no cross-release replay bridge is built (E177) |
| ranking coverage (O166) | fired | ranks 14 of 31 cohort configurations (45%) against 16 of 31 (52%) at v3.9.0; ranks a smaller share of its cohort than the previous release (O166; informational, no hold) |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: gpt-6.2-astra-xhigh, gpt-6.2-astra, gemini-4-neon, claude-fable-5-2, gpt-6.2-sol, gpt-6.2-sol-xhigh, claude-fable-5-2-xhigh, claude-fable-5-2-high, claude-opus-5-5, gpt-6.1-sol, gpt-6.1-sol-medium, claude-haiku-5-5, claude-haiku-5-5-low, gpt-6-luna-low, gemini-4-carbon, muse-ember, muse-ember-xhigh |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |


## Basket cost by component

USD at API rates for the exact configuration; "—" marks a component without an exact cost.

| Configuration | Coding Agent Index | ITBench-AA | AA-Briefcase | GDP.pdf | AutomationBench-AA | Terminal-Bench 4.1 (AA Index run) | FrontierCode 2.0 | Terminal-Bench-Science | Basket cost | Missing admitted components |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (medium) | $184.12 | — | $47.75 | $33.44 | $118.25 | $44.71 | $60.42 | $72.10 | $376.68 | none |
| GPT-6.2 Sol (high) | $245.96 | — | $72.17 | $34.11 | $137.38 | $50.86 | $86.85 | $103.48 | $484.85 | none |
| GPT-6.2 Sol (xhigh) | $289.16 | — | $91.75 | $35.88 | $155.90 | $61.64 | $105.79 | $104.14 | $555.09 | none |
| GPT-6.2 Sol (max) | $391.46 | — | $142.46 | $39.64 | $177.83 | $85.37 | $171.30 | $171.73 | $788.34 | none |
| Gemini 4 Neon (high) | — | — | $384.57 | $46.56 | $614.66 | $324.70 | $648.39 | $710.47 | $2,729.37 | none |
| GPT-6.2 Sol (low) | $104.73 | — | $16.44 | $33.12 | $86.12 | $23.10 | $29.51 | $28.58 | $216.88 | none |
| Gemini 4 Neon (medium) | — | — | $197.27 | $37.15 | $395.07 | $192.99 | $319.95 | $344.82 | $1,487.26 | none |
| GPT-6.2 Astra (high) | $763.72 | — | $254.07 | $135.62 | $444.40 | $164.96 | $406.34 | $363.40 | $1,768.79 | none |
| GPT-6.2 Astra (xhigh) | $1,029.73 | — | $322.35 | $140.48 | $498.64 | $190.13 | $494.77 | $438.73 | $2,085.11 | none |
| GPT-6.1 Sol (max) | $485.12 | — | $210.45 | $41.99 | $195.01 | $120.30 | $149.21 | $233.73 | $950.68 | none |
| GPT-6.2 Astra (medium) | $387.12 | — | $114.89 | $132.97 | $374.55 | $115.82 | $252.28 | $395.04 | $1,385.56 | none |
| GPT-6.1 Sol (medium) | — | — | $42.26 | $33.75 | $128.97 | $40.51 | $54.21 | $61.02 | $360.71 | none |
| Gemini 4 Neon (xhigh) | $2,209.03 | — | $608.91 | $87.50 | $952.12 | $441.97 | $1,141.55 | $1,286.94 | $4,519.00 | none |
| Claude Haiku 5.5 (xhigh) | — | — | $33.29 | $2.73 | $18.14 | $30.38 | $33.84 | $45.64 | $164.01 | none |
| GPT-6.1 Terra (high) | — | — | $25.08 | $17.12 | $71.06 | $28.88 | $51.72 | $43.06 | $236.92 | none |
| GPT-6.1 Terra (medium) | — | — | $16.72 | $16.67 | $62.86 | $18.19 | $33.99 | $26.48 | $174.91 | none |
| GPT-6.1 Terra (xhigh) | — | — | $36.93 | $18.23 | $83.83 | $43.36 | $75.27 | $72.80 | $330.42 | none |
| GPT-6.2 Astra (max) | $1,647.65 | — | $499.50 | $167.16 | $623.10 | $307.43 | $774.27 | $684.29 | $3,055.74 | none |
| Claude Fable 5.2 (high) | $2,417.20 | — | $1,409.28 | $164.43 | $1,111.12 | $888.94 | $1,271.86 | $1,699.67 | $6,545.30 | none |
| Claude Fable 5.2 (max) | $14,240.29 | — | $5,400.99 | $251.79 | $2,922.55 | $2,084.92 | $5,725.38 | $3,164.41 | $19,550.04 | none |
| Claude Opus 5.5 (max) | $4,061.44 | $146.00 | $1,915.18 | $155.23 | $938.69 | $865.21 | $1,776.08 | $1,397.97 | $7,048.37 | none |
| Claude Fable 5.2 (xhigh) | $4,981.11 | — | $2,599.26 | $184.92 | $1,494.06 | $1,373.60 | $2,826.64 | $2,195.65 | $10,674.12 | none |
| GPT-6 Luna (xhigh) | — | — | $7.51 | $2.07 | $15.31 | $13.08 | $14.56 | $23.85 | $76.38 | none |
| Claude Haiku 5.5 (medium) | — | — | $12.10 | $2.06 | $12.57 | $12.79 | $10.06 | $17.21 | $66.79 | none |
| GPT-6 Luna (high) | — | — | $5.66 | $1.88 | $13.63 | $7.95 | $11.15 | $16.58 | $56.84 | none |
| Claude Haiku 5.5 (low) | — | — | $4.30 | $1.93 | $10.04 | $7.82 | $5.13 | $7.57 | $36.79 | none |
| GPT-6 Luna (medium) | — | — | $3.01 | $1.74 | $10.89 | $4.72 | $6.97 | $9.18 | $36.52 | none |
| GPT-6 Luna (low) | — | — | $0.55 | $1.66 | $3.86 | $0.36 | $0.97 | $0.54 | $7.95 | none |

### Valuation basis

Valuation-basis gate (E170): 25 compatible as captured, 3 valuation basis unverified (flagged: Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), Claude Fable 5.2 (high)). AA's Index category costs reconcile exactly with the prices AA displays for each configuration at capture, so its applied prices are the prices in force at the release cutoff. Token metering (E176): 28 not published per configuration; AA values cached input at live measurements of each model's typical cache-hit rate. Source intervals (E174): terminalBench: captured, level 95% (tbench.ai: "The whiskers span the 95% confidence interval").

## Plan route selection

The Plan amount is the selected multiple times the cash paid for the fee period (E166), typed by what the measurement establishes; it is not capacity unless it says so. The multiple values only the measured workload's API-equivalent consumption; other plan features are not valued.

| Configuration | Selected route | Plan amount | Basket runs per fee period | Identification | Plan cost (USD per basket run) | Flags | Selection reason |
|---|---|---|---|---|---:|---|---|
| GPT-6.2 Sol (medium) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.62 per month | unidentified | $32.15 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Sol (high) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.48 per month | unidentified | $41.39 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Sol (xhigh) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.42 per month | unidentified | $47.38 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Sol (max) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.30 per month | unidentified | $67.29 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| Gemini 4 Neon (high) | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | $558 per month: observed eligible consumption (capacity not established) | 0.20 per month | unidentified | $97.72 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| GPT-6.2 Sol (low) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 1.08 per month | unidentified | $18.51 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| Gemini 4 Neon (medium) | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | $558 per month: observed eligible consumption (capacity not established) | 0.38 per month | unidentified | $53.25 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| GPT-6.2 Astra (high) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 3.05 per month | unidentified | $164.20 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | most favorable plan (O219): the plan whose selected route gives the lowest Plan cost |
| GPT-6.2 Astra (xhigh) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 2.58 per month | unidentified | $193.57 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | most favorable plan (O219): the plan whose selected route gives the lowest Plan cost |
| GPT-6.1 Sol (max) | ChatGPT Pro 500 $500 · GPT-6.1 Sol (10.772×, measured) | $5,386 per month: measured-workload capacity | 5.67 per month | unidentified | $88.25 | workload-unmatched; possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.2 Astra (medium) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 3.89 per month | unidentified | $128.63 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | most favorable plan (O219): the plan whose selected route gives the lowest Plan cost |
| GPT-6.1 Sol (medium) | ChatGPT Pro 500 $500 · same-model measurement, another effort (O88, O90) (10.772×, measured) | $5,386 per month: API-equivalent consumption measured on the same model at another effort (O88, O90) from chatgpt-pro500-gpt61sol-semianalysis | 14.93 per month | unidentified | $33.49 | workload-unmatched; same-model measurement from another effort (O88, O90); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Gemini 4 Neon (xhigh) | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | $558 per month: observed eligible consumption (capacity not established) | 0.12 per month | unidentified | $161.79 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| Claude Haiku 5.5 (xhigh) | Claude Pro $20 · common Claude assumption (Wokey, O235) (44.4167×, assumption) | $888 per month: assumed API-equivalent consumption (owner-named transfer) from claude-pro-wokey-o235 | 5.42 per month | unidentified | $3.69 | workload-unmatched; owner-named transfer (assumption); owner-admitted evidence dated after the 2026-12-03 cutoff (O235); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Terra (high) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 22.73 per month | unidentified | $21.99 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Terra (medium) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 30.79 per month | unidentified | $16.24 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Terra (xhigh) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 16.30 per month | unidentified | $30.67 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.2 Astra (max) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 1.76 per month | unidentified | $283.67 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | most favorable plan (O219): the plan whose selected route gives the lowest Plan cost |
| Claude Fable 5.2 (high) | Claude Ultra $200 · common Claude assumption (Wokey, O235) (42.77×, assumption) | $8,554 per month: assumed API-equivalent consumption (owner-named transfer) from claude-max20x-wokey-o235 | 1.31 per month | unidentified | $153.03 | workload-unmatched; owner-named transfer (assumption); owner-admitted evidence dated after the 2026-12-03 cutoff (O235); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Fable 5.2 (max) | Claude Ultra $200 · common Claude assumption (Wokey, O235) (42.77×, assumption) | $8,554 per month: assumed API-equivalent consumption (owner-named transfer) from claude-max20x-wokey-o235 | 0.44 per month | unidentified | $457.10 | workload-unmatched; owner-named transfer (assumption); owner-admitted evidence dated after the 2026-12-03 cutoff (O235); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Opus 5.5 (max) | Claude Pro $20 · Wokey gateway median (49 accounts, week 12-07 to 12-14), owner-admitted, no owner reading (O235) (44.4167×, estimate) | $888 per month: observed eligible consumption (capacity not established) | 0.13 per month | unidentified | $158.69 | workload-unmatched; owner-admitted evidence dated after the 2026-12-03 cutoff (O235); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Fable 5.2 (xhigh) | Claude Ultra $200 · common Claude assumption (Wokey, O235) (42.77×, assumption) | $8,554 per month: assumed API-equivalent consumption (owner-named transfer) from claude-max20x-wokey-o235 | 0.80 per month | unidentified | $249.57 | workload-unmatched; owner-named transfer (assumption); owner-admitted evidence dated after the 2026-12-03 cutoff (O235); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (xhigh) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 70.52 per month | unidentified | $7.09 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Haiku 5.5 (medium) | Claude Pro $20 · common Claude assumption (Wokey, O235) (44.4167×, assumption) | $888 per month: assumed API-equivalent consumption (owner-named transfer) from claude-pro-wokey-o235 | 13.30 per month | unidentified | $1.50 | workload-unmatched; owner-named transfer (assumption); owner-admitted evidence dated after the 2026-12-03 cutoff (O235); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (high) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 94.75 per month | unidentified | $5.28 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Haiku 5.5 (low) | Claude Pro $20 · common Claude assumption (Wokey, O235) (44.4167×, assumption) | $888 per month: assumed API-equivalent consumption (owner-named transfer) from claude-pro-wokey-o235 | 24.15 per month | unidentified | $0.83 | workload-unmatched; owner-named transfer (assumption); owner-admitted evidence dated after the 2026-12-03 cutoff (O235); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (medium) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 147.47 per month | unidentified | $3.39 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (low) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 677.72 per month | unidentified | $0.74 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |

### Route alternatives

Every admissible route-measurement pair in comparator order (E171) and the comparator's pick with the selected pair removed (E179). A larger displayed multiple is arithmetic on the measured workload, never a claim that the route is cheaper on the scored workload. Workday-feasible multiple (E15), for the 28 routed rows: not evaluated: no evidenced quota schema for this route.

| Configuration | Admissible pairs | Unidentified | Pairs (multiple, status) | Leave-selected-out choice |
|---|---:|---:|---|---|
| GPT-6.2 Sol (medium) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-medium-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-medium-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-medium-common-gpt-assumption (10.772×, value 59.78) |
| GPT-6.2 Sol (high) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-high-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-high-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-high-common-gpt-assumption (10.772×, value 59.28) |
| GPT-6.2 Sol (xhigh) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-xhigh-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-xhigh-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-xhigh-common-gpt-assumption (10.772×, value 58.43) |
| GPT-6.2 Sol (max) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-common-gpt-assumption (10.772×, value 57.76) |
| Gemini 4 Neon (high) | 1 | 1 | google-ai-pro-gemini-4-neon-user-reports#m1 (27.9304×, selected) | none: the configuration would leave the Plan ranking (O224) |
| GPT-6.2 Sol (low) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-low-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-low-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-low-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-low-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-low-common-gpt-assumption (10.772×, value 55.83) |
| Gemini 4 Neon (medium) | 1 | 1 | google-ai-pro-gemini-4-neon-user-reports#m1 (27.9304×, selected) | none: the configuration would leave the Plan ranking (O224) |
| GPT-6.2 Astra (high) | 5 | 5 | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, not selected by the comparator); chatgpt-pro500-gpt-6.2-astra-high-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-high-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, value 53.67) |
| GPT-6.2 Astra (xhigh) | 5 | 5 | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, not selected by the comparator); chatgpt-pro500-gpt-6.2-astra-xhigh-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-xhigh-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, value 53.16) |
| GPT-6.1 Sol (max) | 4 | 4 | chatgpt-pro500-gpt61sol-semianalysis (10.772×, selected); chatgpt-plus-gpt61sol-semianalysis (10.55×, not selected by the comparator); chatgpt-pro100-gpt61sol-semianalysis (10.55×, not selected by the comparator); chatgpt-pro200-gpt61sol-semianalysis (10.42×, not selected by the comparator) | chatgpt-plus-gpt61sol-semianalysis (10.55×, value 54.44) |
| GPT-6.2 Astra (medium) | 5 | 5 | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, not selected by the comparator); chatgpt-pro500-gpt-6.2-astra-medium-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-medium-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, value 52.59) |
| GPT-6.1 Sol (medium) | 4 | 4 | chatgpt-pro500-gpt-6.1-sol-medium-common-gpt-assumption (10.772×, selected); chatgpt-plus-gpt-6.1-sol-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro100-gpt-6.1-sol-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-sol-medium-common-gpt-assumption (10.42×, not selected by the comparator) | chatgpt-plus-gpt-6.1-sol-medium-common-gpt-assumption (10.55×, value 54.28) |
| Gemini 4 Neon (xhigh) | 1 | 1 | google-ai-pro-gemini-4-neon-user-reports#m1 (27.9304×, selected) | none: the configuration would leave the Plan ranking (O224) |
| Claude Haiku 5.5 (xhigh) | 4 | 4 | claude-pro-claude-haiku-5-5-common-opus55-assumption (44.4167×, selected); claude-max20x-claude-haiku-5-5-common-opus55-assumption (42.77×, not selected by the comparator); claude-max5x-claude-haiku-5-5-common-opus55-assumption (34.0167×, not selected by the comparator); opencode-go-claude-haiku-5-5-dollar-limit (1.5×, not selected by the comparator) | claude-max20x-claude-haiku-5-5-common-opus55-assumption (42.77×, value 52.76) |
| GPT-6.1 Terra (high) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-high-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-high-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-high-common-gpt-assumption (10.55×, value 52.32) |
| GPT-6.1 Terra (medium) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-medium-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-medium-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-medium-common-gpt-assumption (10.55×, value 52.03) |
| GPT-6.1 Terra (xhigh) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-xhigh-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-xhigh-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-xhigh-common-gpt-assumption (10.55×, value 51.95) |
| GPT-6.2 Astra (max) | 5 | 5 | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, not selected by the comparator); chatgpt-pro500-gpt-6.2-astra-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, value 50.53) |
| Claude Fable 5.2 (high) | 2 | 2 | claude-max20x-claude-fable-5-2-high-common-opus55-assumption (42.77×, selected); claude-max5x-claude-fable-5-2-high-common-opus55-assumption (34.0167×, not selected by the comparator) | claude-max5x-claude-fable-5-2-high-common-opus55-assumption (34.0167×, value 49.61) |
| Claude Fable 5.2 (max) | 2 | 2 | claude-max20x-claude-fable-5-2-common-opus55-assumption (42.77×, selected); claude-max5x-claude-fable-5-2-common-opus55-assumption (34.0167×, not selected by the comparator) | claude-max5x-claude-fable-5-2-common-opus55-assumption (34.0167×, value 48.79) |
| Claude Opus 5.5 (max) | 6 | 6 | claude-pro-opus55-semianalysis (58.9×, not selected by the comparator); claude-max20x-opus55-semianalysis (58.63×, not selected by the comparator); claude-max5x-opus55-semianalysis (57.25×, not selected by the comparator); claude-pro-wokey-o235 (44.4167×, selected); claude-max20x-wokey-o235 (42.77×, not selected by the comparator); claude-max5x-wokey-o235 (34.0167×, not selected by the comparator) | claude-pro-opus55-semianalysis (58.9×, value 50.59) |
| Claude Fable 5.2 (xhigh) | 2 | 2 | claude-max20x-claude-fable-5-2-xhigh-common-opus55-assumption (42.77×, selected); claude-max5x-claude-fable-5-2-xhigh-common-opus55-assumption (34.0167×, not selected by the comparator) | claude-max5x-claude-fable-5-2-xhigh-common-opus55-assumption (34.0167×, value 46.86) |
| GPT-6 Luna (xhigh) | 5 | 5 | chatgpt-pro500-gpt-6-luna-xhigh-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-xhigh-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-xhigh-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-xhigh-common-gpt-assumption (10.55×, value 47.05) |
| Claude Haiku 5.5 (medium) | 4 | 4 | claude-pro-claude-haiku-5-5-medium-common-opus55-assumption (44.4167×, selected); claude-max20x-claude-haiku-5-5-medium-common-opus55-assumption (42.77×, not selected by the comparator); claude-max5x-claude-haiku-5-5-medium-common-opus55-assumption (34.0167×, not selected by the comparator); opencode-go-claude-haiku-5-5-medium-dollar-limit (1.5×, not selected by the comparator) | claude-max20x-claude-haiku-5-5-medium-common-opus55-assumption (42.77×, value 45.67) |
| GPT-6 Luna (high) | 5 | 5 | chatgpt-pro500-gpt-6-luna-high-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-high-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-high-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-high-common-gpt-assumption (10.55×, value 44.25) |
| Claude Haiku 5.5 (low) | 4 | 4 | claude-pro-claude-haiku-5-5-low-common-opus55-assumption (44.4167×, selected); claude-max20x-claude-haiku-5-5-low-common-opus55-assumption (42.77×, not selected by the comparator); claude-max5x-claude-haiku-5-5-low-common-opus55-assumption (34.0167×, not selected by the comparator); opencode-go-claude-haiku-5-5-low-dollar-limit (1.5×, not selected by the comparator) | claude-max20x-claude-haiku-5-5-low-common-opus55-assumption (42.77×, value 42.66) |
| GPT-6 Luna (medium) | 5 | 5 | chatgpt-pro500-gpt-6-luna-medium-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-medium-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-medium-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-medium-common-gpt-assumption (10.55×, value 40.09) |
| GPT-6 Luna (low) | 5 | 5 | chatgpt-pro500-gpt-6-luna-low-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-low-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-low-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-low-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-low-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-low-common-gpt-assumption (10.55×, value 34.52) |

### Route brackets (O144, O146)

A plan meter counts tokens (O126), so a multiple measured on one model or effort is worth the target's price per metered token over the donor's: a Claude transfer (O144) is bracketed by the two models' list prices over the registry's shared token mix, and a same-model cross-effort route (O146) by the two configurations' own Intelligence Index token mixes. Each row is rescored at M × min(1, r) and M × max(1, r) with every other row at its displayed value. ChatGPT transfers are not bracketed (Codex credits are priced per model at API parity, O144). Scores and ranks are unchanged.

7 rows bracketed; 6 change Plan rank within their bracket.

| Plan row | Rule | Price ratio r | Multiple range | Plan value range | Plan rank range |
|---|---|---:|---|---|---|
| Claude Fable 5.2 (max) on claude-max-20x | O144 | 1.750 | 42.77–74.86 | 48.79–50.29 | 20 |
| Claude Fable 5.2 (xhigh) on claude-max-20x | O144 | 1.750 | 42.77–74.86 | 48.47–52.41 | 16–22 |
| Claude Fable 5.2 (high) on claude-max-20x | O144 | 1.750 | 42.77–74.86 | 51.22–55.15 | 9–19 |
| GPT-6.1 Sol (medium) on chatgpt-pro-500 | O146 | 0.711 | 7.66–10.77 | 52.03–54.43 | 12–17 |
| Claude Haiku 5.5 (xhigh) on claude-pro | O144 | 0.031 | 1.39–44.42 | 34.84–52.76 | 14–27 |
| Claude Haiku 5.5 (medium) on claude-pro | O144 | 0.031 | 1.39–44.42 | 34.08–45.67 | 24–28 |
| Claude Haiku 5.5 (low) on claude-pro | O144 | 0.031 | 1.39–44.42 | 35.26–42.66 | 26–27 |

### Plan allowance report cells (O71, O81)

76 cells; 4 pass. A cell on a plan the Plan ranking does not list is evidence only (O85).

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
| GPT-6.2 Sol (medium) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $32.15 | 60.37 | 1 |
| GPT-6.2 Sol (high) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $41.39 | 59.87 | 2 |
| GPT-6.2 Sol (xhigh) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $47.38 | 59.02 | 3 |
| GPT-6.2 Sol (max) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $67.29 | 58.35 | 4 |
| Gemini 4 Neon (high) | measured, target-workload unmatched | google-ai-pro-gemini-4-neon-user-reports#m1 | $97.72 | 56.71 | 5 |
| GPT-6.2 Sol (low) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $18.51 | 56.42 | 6 |
| Gemini 4 Neon (medium) | measured, target-workload unmatched | google-ai-pro-gemini-4-neon-user-reports#m1 | $53.25 | 56.09 | 7 |
| GPT-6.1 Sol (max) | measured, target-workload unmatched | chatgpt-pro500-gpt61sol-semianalysis | $88.25 | 54.59 | 8 |
| GPT-6.1 Sol (medium) | measured, target-workload unmatched; measured at another effort (O88, O90) | chatgpt-pro500-gpt-6.1-sol-medium-common-gpt-assumption | $33.49 | 54.43 | 9 |
| Gemini 4 Neon (xhigh) | measured, target-workload unmatched | google-ai-pro-gemini-4-neon-user-reports#m1 | $161.79 | 54.06 | 10 |
| GPT-6.2 Astra (high) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-astra-user-reports#m1 | $215.94 | 53.67 | 11 |
| GPT-6.2 Astra (xhigh) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-astra-user-reports#m1 | $254.56 | 53.16 | 12 |
| GPT-6.2 Astra (medium) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-astra-user-reports#m1 | $169.16 | 52.59 | 13 |
| GPT-6.2 Astra (max) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-astra-user-reports#m1 | $373.06 | 50.53 | 14 |
| Claude Opus 5.5 (max) | measured, target-workload unmatched | claude-pro-wokey-o235 | $158.69 | 48.60 | 15 |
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

- Workload `9c122a3ecb672aae`: measured anchors $9.26 to $746.12 from Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6.1 Sol (max), GPT-6.1 Sol (medium), GPT-6.2 Astra (max), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh); anchor ratio 80.6 against the official 35.0. Official Plan anchors are set by GPT-6.2 Sol (low) on ChatGPT Plus (concordant reports) at the low end and Gemini 4 Neon (xhigh) on Google AI Pro (concordant reports) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| Claude Opus 5.5 (max) | 48.60 | 52.40 | 0 |
| GPT-6.1 Sol (max) | 54.59 | 57.61 | 1 |
| GPT-6.1 Sol (medium) ‡ | 54.43 | 56.15 | 4 |
| GPT-6.2 Astra (high) | 53.67 | 57.88 | -3 |
| GPT-6.2 Astra (max) | 50.53 | 54.47 | 0 |
| GPT-6.2 Astra (medium) | 52.59 | 56.48 | -1 |
| GPT-6.2 Astra (xhigh) | 53.16 | 57.60 | -2 |
| GPT-6.2 Sol (high) | 59.87 | 61.87 | 0 |
| GPT-6.2 Sol (low) | 56.42 | 57.35 | 5 |
| GPT-6.2 Sol (max) | 58.35 | 61.00 | 0 |
| GPT-6.2 Sol (medium) | 60.37 | 62.04 | 0 |
| GPT-6.2 Sol (xhigh) | 59.02 | 61.21 | 0 |
| Gemini 4 Neon (high) | 56.71 | 59.86 | 0 |
| Gemini 4 Neon (medium) | 56.09 | 58.43 | -1 |
| Gemini 4 Neon (xhigh) | 54.06 | 57.89 | -3 |

Pairwise reversals: Gemini 4 Neon (xhigh) and GPT-6.1 Sol (max); Gemini 4 Neon (xhigh) and GPT-6.1 Sol (medium); Gemini 4 Neon (xhigh) and GPT-6.2 Sol (low); Gemini 4 Neon (medium) and GPT-6.2 Sol (low); GPT-6.1 Sol (max) and GPT-6.2 Astra (high); GPT-6.1 Sol (max) and GPT-6.2 Sol (low); GPT-6.1 Sol (medium) and GPT-6.2 Astra (high); GPT-6.1 Sol (medium) and GPT-6.2 Astra (medium); GPT-6.1 Sol (medium) and GPT-6.2 Astra (xhigh); GPT-6.2 Astra (high) and GPT-6.2 Sol (low); GPT-6.2 Astra (xhigh) and GPT-6.2 Sol (low). Largest value change: 4.44 points.

‡ measured on the same model at another effort (an O88 route; measured evidence under O90).

## Interval outputs

**API basis, main workload: frontier.** Not evaluable: none. Competing without a label of its own (E183): Claude Fable 5.2 (max): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (high): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (xhigh): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Haiku 5.5 (xhigh): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor; Claude Haiku 5.5 (low): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor; Claude Haiku 5.5 (medium): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| GPT-6.2 Astra (xhigh) | certified | certified | — | — |
| GPT-6.2 Astra (max) | disproved | disproved | GPT-6.2 Astra (xhigh) | GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high) |
| GPT-6.2 Astra (high) | certified | certified | — | — |
| Gemini 4 Neon (high) | disproved | disproved | GPT-6.2 Astra (xhigh) | GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high) |
| Gemini 4 Neon (xhigh) | disproved | disproved | GPT-6.2 Astra (xhigh) | GPT-6.2 Astra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (high) |
| GPT-6.2 Astra (medium) | certified | certified | — | — |
| GPT-6.2 Sol (max) | certified | certified | — | — |
| GPT-6.2 Sol (xhigh) | certified | certified | — | — |
| GPT-6.2 Sol (high) | certified | certified | — | — |
| Gemini 4 Neon (medium) | disproved | disproved | GPT-6.2 Astra (medium) | GPT-6.2 Astra (medium), GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.1 Sol (max) |
| GPT-6.2 Sol (medium) | certified | certified | — | — |
| Claude Opus 5.5 (max) | disproved | disproved | GPT-6.2 Astra (xhigh) | GPT-6.2 Astra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (high), Gemini 4 Neon (high), Gemini 4 Neon (xhigh), GPT-6.2 Astra (medium), GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), Claude Fable 5.2 (high), GPT-6.2 Sol (medium), GPT-6.1 Sol (max) |
| GPT-6.1 Sol (max) | disproved | disproved | GPT-6.2 Sol (max) | GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh) |
| GPT-6.1 Sol (medium) | certified | certified | — | — |
| GPT-6.1 Terra (xhigh) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low) |
| GPT-6.2 Sol (low) | certified | certified | — | — |
| GPT-6.1 Terra (high) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low) |
| GPT-6.1 Terra (medium) | certified | certified | — | — |
| GPT-6 Luna (xhigh) | certified | certified | — | — |
| GPT-6 Luna (high) | certified | certified | — | — |
| GPT-6 Luna (low) | certified | certified | — | — |
| GPT-6 Luna (medium) | certified | certified | — | — | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (medium) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (xhigh) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (high) (14 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (xhigh) (22 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.56 on 28 configurations, uncertain agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

**API basis, main workload: cheapest at or above quality 58.1** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: GPT-6.2 Sol (medium).

Configurations that can be confirmed to qualify: 11 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 12 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (xhigh) | 10.5 | certified | certified | disproved |
| GPT-6.2 Astra (max) | 9.3 | certified | certified | disproved |
| GPT-6.2 Astra (high) | 9.6 | certified | certified | disproved |
| Gemini 4 Neon (high) | 6.3 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 7.5 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 5.9 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 5.0 | certified | certified | disproved |
| GPT-6.2 Sol (xhigh) | 2.6 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 2.4 | certified | certified | disproved |
| Gemini 4 Neon (medium) | -0.3 | disproved | disproved | disproved |
| GPT-6.2 Sol (medium) | 0.7 | certified | certified | certified |
| Claude Opus 5.5 (max) | 0.0 | disproved | certified | disproved |
| GPT-6.1 Sol (max) | 2.5 | certified | certified | disproved |
| GPT-6.1 Sol (medium) | -6.8 | disproved | disproved | disproved |
| GPT-6.1 Terra (xhigh) | -10.8 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -9.7 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -13.4 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -16.6 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -28.7 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -32.5 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -45.4 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -38.0 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 37.0** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 18 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.1 Terra (medium): GPT-6.1 Terra (low).

Bar comparison: compares 18 configurations that can qualify and 4 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (xhigh) | 31.6 | certified | certified | disproved |
| GPT-6.2 Astra (max) | 30.4 | certified | certified | disproved |
| GPT-6.2 Astra (high) | 30.8 | certified | certified | disproved |
| Gemini 4 Neon (high) | 27.4 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 28.6 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 27.0 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 26.1 | certified | certified | disproved |
| GPT-6.2 Sol (xhigh) | 23.7 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 23.5 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 20.9 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 21.8 | certified | certified | disproved |
| Claude Opus 5.5 (max) | 21.1 | certified | certified | disproved |
| GPT-6.1 Sol (max) | 23.6 | certified | certified | disproved |
| GPT-6.1 Sol (medium) | 14.3 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | 10.4 | certified | certified | disproved |
| GPT-6.2 Sol (low) | 11.4 | certified | certified | disproved |
| GPT-6.1 Terra (high) | 7.7 | certified | certified | disproved |
| GPT-6.1 Terra (medium) | 4.5 | certified | certified | certified |
| GPT-6 Luna (xhigh) | -7.6 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -11.3 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -24.3 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -16.9 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 63.1** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 6 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Astra (medium): GPT-6.2 Astra (low).

Bar comparison: compares 7 configurations that can qualify and 1 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (xhigh) | 5.6 | certified | certified | disproved |
| GPT-6.2 Astra (max) | 4.3 | certified | certified | disproved |
| GPT-6.2 Astra (high) | 4.7 | certified | certified | disproved |
| Gemini 4 Neon (high) | 1.3 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 2.5 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 1.0 | certified | certified | certified |
| GPT-6.2 Sol (max) | 0.0 | disproved | certified | certified |
| GPT-6.2 Sol (xhigh) | -2.4 | disproved | disproved | disproved |
| GPT-6.2 Sol (high) | -2.5 | disproved | disproved | disproved |
| Gemini 4 Neon (medium) | -5.2 | disproved | disproved | disproved |
| GPT-6.2 Sol (medium) | -4.2 | disproved | disproved | disproved |
| Claude Opus 5.5 (max) | -5.0 | disproved | disproved | disproved |
| GPT-6.1 Sol (max) | -2.5 | disproved | disproved | disproved |
| GPT-6.1 Sol (medium) | -11.8 | disproved | disproved | disproved |
| GPT-6.1 Terra (xhigh) | -15.7 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -14.7 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -18.3 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -21.6 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -33.7 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -37.4 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -50.4 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -43.0 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

## Scenario shares

The scenario panel is the 28 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261203); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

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
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.1 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (high) | 0.0% | 0.0% | 16.6% | 0.0% | 0.0% | 30.0% | 31.2% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.6% | 2.2% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.6% | 2.5% |
| GPT-6.2 Astra (xhigh) | 100.0% | 100.0% | 83.4% | 100.0% | 100.0% | 40.5% | 40.0% |
| GPT-6.2 Sol (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.3% | 6.2% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 11.2% | 11.1% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.8% | 2.9% |
| GPT-6.2 Sol (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.9% | 3.8% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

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
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.0% | 1.8% |
| GPT-6.1 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 99.9% | 100.0% | 100.0% | 72.1% | 73.4% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 17.1% | 16.4% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 15.7% | 16.5% |
| GPT-6.2 Astra (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 79.5% | 79.4% |
| GPT-6.2 Sol (high) | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 30.0% | 29.2% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 99.8% | 100.0% | 100.0% | 43.9% | 43.2% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 17.4% | 17.7% |
| GPT-6.2 Sol (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 21.4% | 21.6% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 0.8% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 1.1% | 1.4% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (low) | 100.0% | 100.0% | 99.4% | 100.0% | 100.0% | 99.6% | 99.6% |
| Claude Haiku 5.5 (medium) | 100.0% | 100.0% | 94.2% | 100.0% | 100.0% | 88.0% | 88.1% |
| Claude Haiku 5.5 (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 100.0% | 100.0% | 92.5% | 100.0% | 100.0% | 92.0% | 92.4% |
| GPT-6 Luna (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (xhigh) | 100.0% | 100.0% | 98.7% | 100.0% | 100.0% | 86.5% | 86.3% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 10.1% | 9.6% |
| GPT-6.1 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 88.5% | 88.8% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 4.1% | 4.2% |
| GPT-6.1 Terra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.9% | 98.7% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 18.6% | 0.0% | 0.0% | 30.5% | 30.5% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 91.8% | 92.2% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 21.4% | 21.6% |
| GPT-6.2 Astra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 60.9% | 60.9% |
| GPT-6.2 Astra (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 67.5% | 67.2% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 76.9% | 76.6% |
| GPT-6.2 Sol (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.9% | 99.9% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 75.3% | 75.8% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.2 Sol (xhigh) | 100.0% | 100.0% | 76.4% | 100.0% | 100.0% | 47.6% | 46.5% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.3% | 1.3% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.2% | 2.7% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.35 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 1.14 (+0.00) |
| Claude Fable 5.2 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 1.18 (+0.00) |
| Claude Fable 5.2 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.34 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.13 (+0.00) |
| Claude Haiku 5.5 (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.93 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.76 (+0.00) | 0.74 (+0.00) |
| Claude Haiku 5.5 (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.78 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.87 (+0.00) | 0.87 (+0.00) |
| Claude Haiku 5.5 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.67 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.04 (+0.00) | 1.05 (+0.00) |
| Claude Opus 5.5 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.29 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 1.13 (+0.00) |
| GPT-6 Luna (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.35 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.81 (+0.00) | 0.83 (+0.00) |
| GPT-6 Luna (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.46 (+0.00) | 0.45 (+0.00) |
| GPT-6 Luna (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.64 (+0.00) | 0.65 (+0.00) |
| GPT-6 Luna (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.66 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.85 (+0.00) | 0.85 (+0.00) |
| GPT-6.1 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 1.24 (+0.00) |
| GPT-6.1 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 1.16 (+0.00) |
| GPT-6.1 Terra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.47 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.12 (+0.00) | 1.13 (+0.00) |
| GPT-6.1 Terra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.56 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.07 (+0.00) | 1.08 (+0.00) |
| GPT-6.1 Terra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.41 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 1.14 (+0.00) |
| GPT-6.2 Astra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.42 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.16 (+0.00) |
| GPT-6.2 Astra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 1.22 (+0.00) |
| GPT-6.2 Astra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.24 (+0.00) |
| GPT-6.2 Astra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.33 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.16 (+0.00) |
| GPT-6.2 Sol (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.24 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.24 (+0.00) | 1.22 (+0.00) |
| GPT-6.2 Sol (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 1.14 (+0.00) |
| GPT-6.2 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.23 (+0.00) |
| GPT-6.2 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.22 (+0.00) |
| GPT-6.2 Sol (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 1.22 (+0.00) |
| Gemini 4 Neon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 1.22 (+0.00) |
| Gemini 4 Neon (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.31 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.18 (+0.00) |
| Gemini 4 Neon (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 1.21 (+0.00) |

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
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.0% | 0.0% | 1.0% | 0.0% | 0.0% | 30.9% | 31.9% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.6% | 4.7% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 99.0% | 100.0% | 100.0% | 52.7% | 52.0% |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 11.4% | 11.1% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.2% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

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
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 87.3% | 87.3% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.5% | 3.1% |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 40.8% | 41.0% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 93.9% | 94.0% |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 66.8% | 67.2% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 5.8% | 5.4% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.8% | 1.8% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.7% | 9.6% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 76.5% | 76.4% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 75.9% | 76.2% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 100.0% | 100.0% | 77.1% | 100.0% | 100.0% | 47.3% | 46.9% |
| Gemini 4 Neon (high) on Google AI Pro | 100.0% | 100.0% | 99.7% | 100.0% | 100.0% | 66.5% | 67.1% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 2.9% | 2.8% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 64.9% | 64.8% |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 1.14 (+0.00) |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 1.25 (+0.00) |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 1.17 (+0.00) |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 1.24 (+0.00) |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.14 (+0.00) |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.24 (+0.00) | 1.23 (+0.00) |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 1.22 (+0.00) |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.23 (+0.00) |
| Gemini 4 Neon (high) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 1.19 (+0.00) |
| Gemini 4 Neon (medium) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 1.18 (+0.00) |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 1.20 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 58.1 | GPT-6.2 Sol (medium) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes |
| quality 37.0 | GPT-6.1 Terra (medium) | not scenario-supported | 49.5% to 51.0% | UU not met, UH not met, HU not met, HH not met | no |
| quality 63.1 | GPT-6.2 Astra (medium) | not scenario-supported | 49.9% to 50.5% | UU not met, UH not met, HU not met, HH not met | no |
| quality 63.1 | GPT-6.2 Sol (max) | not scenario-supported | 49.6% to 50.1% | UU not met, UH not met, HU not met, HH not met | no | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.56 on 28 configurations, uncertain agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

## Diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 0.56 (interval 0.21 to 0.83), uncertain agreement; panel (28): Claude Fable 5.2 (max), Claude Fable 5.2 (high), Claude Fable 5.2 (xhigh), Claude Haiku 5.5 (xhigh), Claude Haiku 5.5 (low), Claude Haiku 5.5 (medium), Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6 Luna (high), GPT-6 Luna (low), GPT-6 Luna (medium), GPT-6 Luna (xhigh), GPT-6.1 Sol (max), GPT-6.1 Sol (medium), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh).
- **Rank separability (O39, independent-task approximation):** median separation 3.24 value points (API) and 3.24 (Plan); separable adjacent ranks: API 3 of 27, Plan 2 of 27. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; AI Coding Daily: judged points over its eight graded projects read as a binomial share of 90 points (an assumption; the board publishes no error); Argo-Bench: the mean task score over its 210 tasks read as a binomial share (an assumption; the board states one range for its 95% intervals, ±2 to 8 points, and no row's own error); VulcanBench's published standard error is read as it stands.
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.80 (interval 0.63 to 0.90) on 26 rows. Cognition minus AA: mean -0.8 points, largest 7.0.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset -0.8 points (third party minus AA) — API quality 58.1: GPT-6.2 Sol (medium) in all three; API quality 37.0: Claude Haiku 5.5 (xhigh) in all three; API quality 63.1: GPT-6.2 Sol (max) in all three; Plan quality 58.1: GPT-6.2 Sol (medium) in all three; Plan quality 37.0: Claude Haiku 5.5 (xhigh) in all three; Plan quality 63.1: GPT-6.2 Sol (max) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Claude Code -0.12, Codex -0.08, DeepSeek Harness +0.31, Devin CLI -0.20, GitHub Copilot -0.30, Grok Build +0.10, Kimi Code CLI +0.17, Mistral Vibe -0.22, Muse Code +0.65, OpenCode -0.15, Pi -0.53, Qwen Code -0.19, ZCode +0.69, mini-swe-agent -0.13); API ranks with each agent's effect removed: GPT-6.2 Astra (xhigh) 1; GPT-6.2 Astra (high) 2; GPT-6.2 Sol (max) 3; GPT-6.2 Sol (high) 4; GPT-6.2 Sol (xhigh) 5; GPT-6.2 Sol (medium) 6; GPT-6.2 Astra (max) 7; GPT-6.2 Astra (medium) 8; GPT-6.1 Sol (max) 9; Gemini 4 Neon (high) 10; Gemini 4 Neon (xhigh) 11; Gemini 4 Neon (medium) 12; GPT-6.1 Sol (medium) 13; GPT-6.2 Sol (low) 14; Claude Fable 5.2 (max) 15; Claude Fable 5.2 (high) 16; Claude Fable 5.2 (xhigh) 17; GPT-6.1 Terra (xhigh) 18; GPT-6.1 Terra (high) 19; Claude Opus 5.5 (max) 20; GPT-6.1 Terra (medium) 21; Claude Haiku 5.5 (xhigh) 22; GPT-6 Luna (xhigh) 23; Claude Haiku 5.5 (medium) 24; GPT-6 Luna (high) 25; Claude Haiku 5.5 (low) 26; GPT-6 Luna (medium) 27; GPT-6 Luna (low) 28. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): GPT-6.2 Astra (xhigh): Codex; GPT-6.2 Astra (max): Codex; GPT-6.2 Astra (high): Codex; Gemini 4 Neon (xhigh): Antigravity CLI; Claude Fable 5.2 (max): Claude Code; GPT-6.2 Astra (medium): Codex; GPT-6.2 Sol (max): Codex; GPT-6.2 Sol (xhigh): Codex; GPT-6.2 Sol (high): Codex; Claude Fable 5.2 (xhigh): Claude Code; Claude Fable 5.2 (high): Claude Code; GPT-6.2 Sol (medium): Codex; Claude Opus 5.5 (max): Claude Code; GPT-6.1 Sol (max): Codex; GPT-6.2 Sol (low): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.78 (interval 0.64 to 0.88) on 28 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.79 (interval 0.64 to 0.89) on 28 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.67 (interval 0.49 to 0.81) on 28 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.63 (interval 0.45 to 0.77) on 28 rows.
- **Quality source shares:** AA-run 77%, independent 22%.
- **Non-discriminating leaves:** none.
- **Group drift:** estimated; flagged: none.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): 12 rows move; largest move 2 (Claude Fable 5.2 (max), GPT-6.2 Astra (max), GPT-6.2 Sol (low), GPT-6.2 Sol (medium)).
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $29.40 to $6,046.20; 22 rows move; largest move 5 (GPT-6.2 Astra (xhigh)).

- **Basket readiness (E22):** priced leaves cover 61% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: Coding Agent Index, ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 15 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 78% priced quality weight; basket/matched cost-order reversals with separated intervals: 4; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 25 frontier and near-frontier references move API no rank changes (value points per cost doubling 2.12 vs 2.12 frozen); Plan no rank changes (value points per cost doubling 4.88 vs 4.88 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 58.1 over 28 configurations; cheapest at or above it on the API main workload: GPT-6.2 Sol (medium) (confirmed) (compares 12 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315)).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (9 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 58.1 / 44.7 / 65.0 against 58.1 / 37.0 / 63.1 frozen; anchors rebuilt from its 8 references move API 20 rows move; largest move 4 (Claude Fable 5.2 (max)) (value points per cost doubling 2.79 vs 2.12 frozen); Plan 17 rows move; largest move 5 (GPT-6.2 Astra (xhigh)) (value points per cost doubling 5.85 vs 4.88 frozen).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 58.1: 15 of 28; quality 37.0: 22 of 28; quality 63.1: 8 of 28; the current population would freeze 58.1 / 37.0 / 63.1; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag.
- **Token mix (E208):** 15 selected routes: mix not reported: the measurement publishes no token-category shares; 13 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 58.1: 12 can qualify, 11 confirmed; GPT-6.2 Sol (medium) confirmed cheapest; quality 37.0: 18 can qualify, 18 confirmed; possibly cheapest GPT-6.1 Terra (medium); quality 63.1: 7 can qualify, 6 confirmed; possibly cheapest GPT-6.2 Astra (medium), GPT-6.2 Sol (max).
- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 58.1, with the mean score their missing leaves would need: Claude Opus 5.5 (max) (no missing leaf; reporting precision only).
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 58.1: 15 → 15; quality 37.0: 22 → 22; quality 63.1: 8 → 8; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 28; Bug Hunt: Codex CLI 18, Claude Code 7, Antigravity CLI 3.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** GPT-6.2 Astra (xhigh) (6 blocked of 966 attempts); GPT-6.2 Astra (max) (8 blocked of 966 attempts); GPT-6.2 Astra (high) (6 blocked of 966 attempts); Claude Fable 5.2 (max) (63 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Astra (medium) (6 blocked of 966 attempts); GPT-6.2 Sol (max) (25 blocked of 966 attempts); GPT-6.2 Sol (xhigh) (22 blocked of 966 attempts); GPT-6.2 Sol (high) (14 blocked of 966 attempts); Claude Fable 5.2 (xhigh) (55 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); Claude Fable 5.2 (high) (51 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Sol (medium) (13 blocked of 966 attempts); Claude Opus 5.5 (77 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.1 Sol (max) (15 blocked of 966 attempts); GPT-6.2 Sol (low) (6 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| AA-Briefcase | 2 rows move; largest move 1 (Claude Fable 5.2 (max), GPT-6.2 Sol (low)) | 9 rows move; largest move 2 (Claude Fable 5.2 (max)) | 2.19 |
| GDP.pdf | 3 rows move; largest move 2 (GPT-6.2 Sol (medium)) | 6 rows move; largest move 1 (Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6.1 Sol (max), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (low)) | 2.07 |
| AutomationBench-AA | 2 rows move; largest move 1 (GPT-6.2 Astra (max), GPT-6.2 Astra (medium)) | 13 rows move; largest move 2 (GPT-6.1 Sol (max)) | 1.99 |
| Terminal-Bench 4.1 (AA Index run) | 2 rows move; largest move 1 (Claude Haiku 5.5 (low), GPT-6 Luna (high)) | 6 rows move; largest move 1 (Claude Fable 5.2 (high), GPT-6.1 Sol (medium), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (medium)) | 2.14 |
| FrontierCode 2.0 | 2 rows move; largest move 1 (GPT-6.2 Astra (max), GPT-6.2 Sol (medium)) | 12 rows move; largest move 3 (Gemini 4 Neon (xhigh), GPT-6.1 Sol (max)) | 2.16 |
| Terminal-Bench-Science | 3 rows move; largest move 3 (GPT-6.2 Astra (medium)) | 11 rows move; largest move 2 (GPT-6.2 Astra (medium)) | 2.16 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 79% | evaluated | 9 rows move; largest move 2 (GPT-6.2 Astra (max)) | 17 rows move; largest move 4 (GPT-6.2 Astra (max)) |
| leave-out:terminalBench | 83% | evaluated | 12 rows move; largest move 1 (Claude Haiku 5.5 (medium), Claude Opus 5.5 (max), GPT-6 Luna (high), GPT-6.1 Sol (medium), GPT-6.1 Terra (medium), GPT-6.2 Astra (max), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (xhigh)) | 9 rows move; largest move 3 (GPT-6 Luna (xhigh)) |
| leave-out:bugHunt | 88% | evaluated | 14 rows move; largest move 4 (GPT-6.2 Astra (high), GPT-6.2 Sol (low)) | 19 rows move; largest move 9 (GPT-6.2 Astra (high), GPT-6.2 Astra (xhigh)) |
| leave-out:vulcanBench | 90% | evaluated | 11 rows move; largest move 3 (GPT-6.2 Astra (max)) | 16 rows move; largest move 5 (Claude Haiku 5.5 (xhigh)) |
| leave-out:gdpPdf | 93% | evaluated | 12 rows move; largest move 2 (Claude Fable 5.2 (max), GPT-6.2 Astra (max), GPT-6.2 Sol (low), GPT-6.2 Sol (medium)) | 14 rows move; largest move 3 (GPT-6.1 Terra (medium), GPT-6.2 Astra (max)) |
| leave-out:automationBench | 87% | evaluated | 12 rows move; largest move 2 (Claude Haiku 5.5 (low), GPT-6 Luna (xhigh), GPT-6.2 Astra (medium), GPT-6.2 Sol (medium)) | 13 rows move; largest move 3 (Gemini 4 Neon (medium)) |
| leave-out:omniscience | 90% | evaluated | 2 rows move; largest move 1 (GPT-6.2 Astra (max), GPT-6.2 Sol (medium)) | 11 rows move; largest move 2 (Gemini 4 Neon (medium), GPT-6.1 Terra (medium), GPT-6.2 Astra (max)) |
| leave-out:hle | 97% | evaluated | 4 rows move; largest move 1 (GPT-6.2 Astra (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh)) | 4 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.1 Sol (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (low)) |
| leave-out:tbScience | 97% | evaluated | no rank changes | 7 rows move; largest move 2 (GPT-6.1 Sol (medium)) |
| leave-out:critpt | 97% | evaluated | 2 rows move; largest move 1 (GPT-6.2 Astra (max), GPT-6.2 Sol (medium)) | 4 rows move; largest move 1 (Gemini 4 Neon (xhigh), GPT-6.1 Sol (max), GPT-6.1 Sol (medium), GPT-6.2 Astra (medium)) |
| leave-source-out:Artificial Analysis | 22% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | 8 rows move; largest move 1 (Claude Fable 5.2 (xhigh), GPT-6.1 Sol (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh)) | 11 rows move; largest move 2 (Gemini 4 Neon (medium), GPT-6.1 Terra (medium), GPT-6.2 Astra (max)) |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | 2 rows move; largest move 1 (Claude Haiku 5.5 (low), GPT-6 Luna (high)) |
| api | alternative workload, recalibrated anchors | 2 rows move; largest move 1 (Claude Haiku 5.5 (low), GPT-6 Luna (high)) |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 10 rows move; largest move 3 (Claude Haiku 5.5 (xhigh)) |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 6 rows move; largest move 1 (Claude Fable 5.2 (high), GPT-6.1 Sol (medium), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (medium)) |

## Release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no basis exceeds the clipping allowance |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: cost term offsetting (-53% of value variance); Plan: cost term offsetting (-60% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 13 of 28 plan rows carry a possibly-superseded or expired route: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6.1-sol-medium@chatgpt-pro-500, gpt-6.1-sol@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500, gpt-6.2-astra-xhigh@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500 |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 13 of 28 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6.1-sol-medium@chatgpt-pro-500, gpt-6.1-sol@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500, gpt-6.2-astra-xhigh@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | fired | ranked at the published cost; compete in interval outputs and the scenario labels' BlockerSafe test over [C, factor × C] ([C, ∞) without a stated factor, O98) without a label (scenario frequencies draw them at the published cost, O114), and leave the anchor population at the next freeze: claude-haiku-5-5 (up to 5×), claude-haiku-5-5-low (up to 5×), claude-haiku-5-5-medium (up to 5×) |
| valuation-basis gate (E170) | fired | rows outside the scored valuation outcomes: claude-fable-5-2, claude-fable-5-2-high, claude-fable-5-2-xhigh |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), the three-stage all-provider plan search (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | not evaluated: no cross-release replay bridge is built (E177) |
| ranking coverage (O166) | fired | ranks 28 of 31 cohort configurations (90%) against 29 of 31 (94%) at v3.9.0; ranks a smaller share of its cohort than the previous release (O166; informational, no hold) |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: gemini-4-carbon, muse-ember, muse-ember-xhigh |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |
