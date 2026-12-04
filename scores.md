# ValueRank v3.10.0 Scores

**Updated:** December 4, 2026 · methodology 3.10.0 · SDLC basket v1 · anchor version `v3-2026-12-03-a12-common`

Value = 25% × cost score + 75% × quality. Costs are USD per basket run; the cost score is log-scaled against the frozen anchors of the row's workload (see [methodology.md](methodology.md)).

## Ranking

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.2 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-medium/) | 1 | 57.61 | 64.97 | 8 | 52.45 | 44.31 | 55.16 | 100% | main |
| [GPT-6.2 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-high/) | 2 | 57.29 | 57.86 | 5 | 53.13 | 41.23 | 57.10 | 100% | main |
| [GPT-6.2 Sol (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-xhigh/) | 3 | 56.42 | 54.06 | 7 | 52.80 | 39.57 | 57.21 | 100% | main |
| [GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/) | 4 | 56.07 | 44.19 | 3 | 53.85 | 35.28 | 60.04 | 100% | main |
| [Gemini 4 Neon (high)](https://valuerank.alolabs.dev/models/gemini-4-neon-high/) | 5 | 54.42 | 33.69 | 10 | 51.02 | 20.09 | 61.33 | 100% | main |
| [GPT-6.2 Astra (high)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-high/) | 6 | 53.75 | 19.09 | 2 | 55.33 | 25.39 | 65.31 | 100% | main |
| [GPT-6.2 Astra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-xhigh/) | 7 | 53.38 | 14.46 | 1 | 55.61 | 23.38 | 66.35 | 100% | main |
| [Gemini 4 Neon (medium)](https://valuerank.alolabs.dev/models/gemini-4-neon-medium/) | 8 | 52.98 | 50.77 | 12 | 47.16 | 27.51 | 53.71 | 100% | main |
| [GPT-6.2 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-low/) | 9 | 52.59 | 80.50 | 16 | 45.23 | 51.07 | 43.29 | 100% | main |
| [GPT-6.2 Astra (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-medium/) | 10 | 52.30 | 25.96 | 6 | 52.91 | 28.38 | 61.09 | 100% | main |
| [GPT-6.1 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-1-sol/) | 11 | 52.12 | 36.56 | 9 | 51.23 | 32.99 | 57.31 | 100% | main |
| [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 12 | 51.97 | 19.50 | 11 | 50.57 | 13.92 | 62.79 | 100% | main |
| [GPT-6.1 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-sol-medium/) | 13 | 50.99 | 63.82 | 14 | 46.24 | 44.84 | 46.71 | 100% | main |
| [Claude Fable 5.2 (high)](https://valuerank.alolabs.dev/models/claude-fable-5-2-high/) | 14 | 50.15 | 29.27 | 17 | 45.18 | 9.39 | 57.11 | 100% | main |
| [GPT-6.2 Astra (max)](https://valuerank.alolabs.dev/models/gpt-6-2-astra/) | 15 | 49.43 | 3.70 | 4 | 53.18 | 18.70 | 64.68 | 100% | main |
| [GPT-6.1 Terra (high)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-high/) | 16 | 48.99 | 75.65 | 20 | 42.58 | 49.99 | 40.11 | 100% | main |
| [GPT-6.1 Terra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-xhigh/) | 17 | 48.52 | 66.29 | 19 | 43.42 | 45.92 | 42.59 | 100% | main |
| [GPT-6.1 Terra (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-medium/) | 18 | 48.24 | 84.19 | 22 | 40.61 | 53.70 | 36.25 | 100% | main |
| [Claude Haiku 5.5 (xhigh)](https://valuerank.alolabs.dev/models/claude-haiku-5-5/) | 19 | 47.86 | 100.00 | 23 | 36.48 | 54.49 | 30.48 | 100% | main |
| [Claude Opus 5.5 (max)](https://valuerank.alolabs.dev/models/claude-opus-5-5/) | 20 | 47.44 | 27.99 | 21 | 42.57 | 8.48 | 53.93 | 100% | main |
| [Claude Fable 5.2 (xhigh)](https://valuerank.alolabs.dev/models/claude-fable-5-2-xhigh/) | 21 | 47.44 | 15.51 | 18 | 44.41 | 3.40 | 58.08 | 100% | main |
| [Claude Fable 5.2 (max)](https://valuerank.alolabs.dev/models/claude-fable-5-2/) | 22 | 45.93 | 0.00 | 15 | 45.93 | 0.00 | 61.23 | 100% | main |
| [GPT-6 Luna (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-luna-xhigh/) | 23 | 42.27 | 100.00 | 24 | 33.23 | 63.84 | 23.03 | 100% | main |
| [GPT-6 Luna (high)](https://valuerank.alolabs.dev/models/gpt-6-luna-high/) | 24 | 40.90 | 100.00 | 25 | 32.76 | 67.45 | 21.20 | 100% | main |
| [Claude Haiku 5.5 (medium)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-medium/) | 25 | 40.47 | 100.00 | 26 | 31.84 | 65.48 | 20.63 | 100% | main |
| [GPT-6 Luna (medium)](https://valuerank.alolabs.dev/models/gpt-6-luna-medium/) | 26 | 37.17 | 100.00 | 27 | 30.39 | 72.86 | 16.23 | 100% | main |
| [Claude Haiku 5.5 (low)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-low/) | 27 | 37.07 | 100.00 | 28 | 30.26 | 72.77 | 16.10 | 100% | main |
| [GPT-6 Luna (low)](https://valuerank.alolabs.dev/models/gpt-6-luna-low/) | 28 | 31.70 | 100.00 | 29 | 29.58 | 91.52 | 8.94 | 100% | main |
| [Gemini 4 Carbon (high)](https://valuerank.alolabs.dev/models/gemini-4-carbon/) | — | — | — | 13 | 46.97 | 11.04 | 58.95 | 100% | main |

## Not ranked

| Model | Reasons |
|---|---|
| Muse Ember (max) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench; Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall; AI Coding Daily ranking: no Bug Hunt Bench |
| Muse Ember (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench; Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall; AI Coding Daily ranking: no Bug Hunt Bench, AI Coding Daily (excl. bug finding) |

## Quality leaf scores

Each leaf's score z on its fixed 0–100 anchors; "—" marks a leaf with no eligible exact-configuration result.

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | GDP.pdf (AA) | AutomationBench-AA | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | CritPt v2 (hard subset) | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (medium) | 41.4 | 53.5 | 68.2 | 29.2 | 70.3 | 67.1 | 50.7 | 60.5 | 64.0 | 55.16 | no |
| GPT-6.2 Sol (high) | 40.2 | 58.1 | 73.6 | 28.8 | 69.9 | 69.2 | 58.3 | 67.6 | 61.5 | 57.10 | no |
| GPT-6.2 Sol (xhigh) | 42.8 | 55.1 | 72.8 | 28.4 | 70.6 | 69.3 | 61.8 | 66.7 | 62.5 | 57.21 | no |
| GPT-6.2 Sol (max) | 44.4 | 60.1 | 79.5 | 30.0 | 71.3 | 70.2 | 64.0 | 67.6 | 62.5 | 60.04 | no |
| Gemini 4 Neon (high) | 43.3 | 63.6 | 72.4 | 33.4 | 79.2 | 76.9 | 68.4 | 65.7 | 59.0 | 61.33 | no |
| GPT-6.2 Astra (high) | 47.1 | 62.1 | 97.6 | 28.6 | 76.0 | 73.4 | 65.9 | 75.2 | 71.5 | 65.31 | no |
| GPT-6.2 Astra (xhigh) | 49.0 | 66.2 | 95.0 | 28.0 | 76.1 | 74.1 | 67.3 | 78.6 | 70.5 | 66.35 | no |
| Gemini 4 Neon (medium) | 36.9 | 55.1 | 49.1 | 32.8 | 77.8 | 75.5 | 63.6 | 54.8 | 61.5 | 53.71 | no |
| GPT-6.2 Sol (low) | 31.4 | 37.9 | 46.5 | 28.6 | 63.2 | 62.4 | 34.5 | 37.1 | 58.0 | 43.29 | no |
| GPT-6.2 Astra (medium) | 46.6 | 59.1 | 81.2 | 28.4 | 72.8 | 72.4 | 56.0 | 74.8 | 67.5 | 61.09 | no |
| GPT-6.1 Sol (max) | 40.6 | 56.6 | 78.7 | 31.0 | 64.9 | 71.0 | 58.8 | 58.1 | 69.5 | 57.31 | no |
| Gemini 4 Neon (xhigh) | 44.4 | 65.2 | 78.3 | 28.0 | 79.3 | 77.4 | 71.3 | 70.0 | 60.5 | 62.79 | no |
| GPT-6.1 Sol (medium) | 33.4 | 48.0 | 42.7 | 30.0 | 62.6 | 70.1 | 46.0 | 37.1 | 67.0 | 46.71 | no |
| Claude Fable 5.2 (high) | 49.1 | 60.1 | 42.7 | 21.8 | 71.4 | 82.0 | 73.8 | 70.0 | 73.0 | 57.11 | no |
| GPT-6.2 Astra (max) | 45.4 | 64.6 | 88.1 | 29.8 | 77.2 | 75.0 | 72.2 | 78.1 | 71.5 | 64.68 | no |
| GPT-6.1 Terra (high) | 37.5 | 42.9 | 11.8 | 28.0 | 58.5 | 63.9 | 35.4 | 33.3 | 61.5 | 40.11 | no |
| GPT-6.1 Terra (xhigh) | 36.9 | 46.5 | 20.3 | 26.6 | 59.9 | 64.5 | 42.3 | 41.9 | 60.5 | 42.59 | no |
| GPT-6.1 Terra (medium) | 34.5 | 31.8 | 10.5 | 28.4 | 57.8 | 63.3 | 31.3 | 24.8 | 56.5 | 36.25 | no |
| Claude Haiku 5.5 (xhigh) | 29.9 | 28.8 | 18.0 | 18.2 | 36.0 | 53.9 | 28.8 | 18.1 | 47.5 | 30.48 | no |
| Claude Opus 5.5 (max) | 46.9 | 59.1 | 36.4 | 26.2 | 69.5 | 74.1 | 67.9 | 59.0 | 68.0 | 53.93 | no |
| Claude Fable 5.2 (xhigh) | 47.6 | 61.6 | 47.2 | 21.4 | 74.2 | 82.4 | 75.8 | 67.6 | 73.5 | 58.08 | no |
| Claude Fable 5.2 (max) | 48.8 | 61.6 | 59.4 | 24.2 | 76.4 | 83.4 | 80.2 | 73.3 | 76.5 | 61.23 | no |
| GPT-6 Luna (xhigh) | 18.4 | 8.1 | 18.7 | 18.6 | 47.8 | 43.5 | 18.9 | 5.2 | 37.0 | 23.03 | no |
| GPT-6 Luna (high) | 18.6 | 5.1 | 12.9 | 18.2 | 47.8 | 43.6 | 15.6 | 2.9 | 31.0 | 21.20 | no |
| Claude Haiku 5.5 (medium) | 16.1 | 15.2 | 11.5 | 15.2 | 28.6 | 52.1 | 16.8 | 7.1 | 30.5 | 20.63 | no |
| GPT-6 Luna (medium) | 12.8 | 2.5 | 2.9 | 13.8 | 40.5 | 43.2 | 15.1 | 1.4 | 27.5 | 16.23 | no |
| Claude Haiku 5.5 (low) | 8.0 | 12.6 | 9.3 | 11.2 | 22.9 | 51.1 | 14.1 | 1.9 | 21.5 | 16.10 | no |
| GPT-6 Luna (low) | 2.2 | 0.0 | 9.3 | 9.0 | 12.0 | 41.0 | 10.2 | 1.0 | 9.5 | 8.94 | no |
| Gemini 4 Carbon (high) | 40.6 | 66.2 | 59.1 | 28.4 | 77.8 | 76.8 | 69.1 | 64.8 | 69.0 | 58.95 | no |

## Frontier Leaders ranking

The configurations LiveBench 2.0 has run, normally one per model family at its top effort (Claude Fable 5.2 twice: its xhigh board row and its max-effort value from LiveBench's notes, O227), scored on the shared benchmarks plus LiveBench 2.0 Overall. Anchor version `v3-2026-12-03-a12`; leaves: FrontierCode 2.0 18%, Terminal-Bench 4.1 (AA run) 13%, Bug Hunt Bench 10%, LiveBench 2.0 Overall 18% (software engineering 60%, of which 49% is coding-specific: LiveBench 2.0 Overall counts as SDLC work (O61), but only its Coding and Long Agentic categories are coding tasks (O122)), plus the 6 leaves outside software engineering every ranking shares.

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/) | 1 | 65.16 | 69.31 | 1 | 68.06 | 80.90 | 63.78 | 100% | main |
| [GPT-6.1 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-1-sol/) | 2 | 60.52 | 56.90 | 2 | 65.17 | 75.49 | 61.73 | 100% | main |
| [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 3 | 58.35 | 30.69 | 4 | 58.91 | 32.92 | 67.57 | 100% | main |
| [Claude Opus 5.5 (max)](https://valuerank.alolabs.dev/models/claude-opus-5-5/) | 4 | 55.67 | 41.52 | 7 | 50.07 | 19.10 | 60.39 | 100% | main |
| [Claude Fable 5.2 (xhigh)](https://valuerank.alolabs.dev/models/claude-fable-5-2-xhigh/) | 5 | 54.30 | 25.08 | 6 | 50.44 | 9.65 | 64.04 | 100% | main |
| [GPT-6.2 Astra (max)](https://valuerank.alolabs.dev/models/gpt-6-2-astra/) | 6 | 52.42 | 4.36 | 3 | 62.03 | 42.79 | 68.45 | 100% | main |
| [Claude Fable 5.2 (max)](https://valuerank.alolabs.dev/models/claude-fable-5-2/) | 7 | 49.76 | 0.00 | 8 | 49.76 | 0.00 | 66.35 | 100% | main |
| [Gemini 4 Carbon (high)](https://valuerank.alolabs.dev/models/gemini-4-carbon/) | — | — | — | 5 | 54.46 | 25.35 | 64.16 | 100% | main |

### Frontier Leaders ranking: quality leaf scores

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | LiveBench 2.0 Overall | GDP.pdf (AA) | AutomationBench-AA | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | CritPt v2 (hard subset) | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (max) | 44.4 | 60.1 | 79.5 | 80.3 | 30.0 | 71.3 | 70.2 | 64.0 | 67.6 | 62.5 | 63.78 | no |
| GPT-6.1 Sol (max) | 40.6 | 56.6 | 78.7 | 81.2 | 31.0 | 64.9 | 71.0 | 58.8 | 58.1 | 69.5 | 61.73 | no |
| Gemini 4 Neon (xhigh) | 44.4 | 65.2 | 78.3 | 87.4 | 28.0 | 79.3 | 77.4 | 71.3 | 70.0 | 60.5 | 67.57 | no |
| Claude Opus 5.5 (max) | 46.9 | 59.1 | 36.4 | 83.4 | 26.2 | 69.5 | 74.1 | 67.9 | 59.0 | 68.0 | 60.39 | no |
| Claude Fable 5.2 (xhigh) | 47.6 | 61.6 | 47.2 | 84.9 | 21.4 | 74.2 | 82.4 | 75.8 | 67.6 | 73.5 | 64.04 | no |
| GPT-6.2 Astra (max) | 45.4 | 64.6 | 88.1 | 84.9 | 29.8 | 77.2 | 75.0 | 72.2 | 78.1 | 71.5 | 68.45 | no |
| Claude Fable 5.2 (max) | 48.8 | 61.6 | 59.4 | 84.2 (site note) | 24.2 | 76.4 | 83.4 | 80.2 | 73.3 | 76.5 | 66.35 | no |
| Gemini 4 Carbon (high) | 40.6 | 66.2 | 59.1 | 83.3 | 28.4 | 77.8 | 76.8 | 69.1 | 64.8 | 69.0 | 64.16 | no |

(site note): not a board row; the benchmark's owner published this value in a note, with no category scores (O227, E361).

### Frontier Leaders ranking: displayed record and noise

- API basis, displayed record (not a claim; E203): cheapest at or above quality 64.0: GPT-6.2 Astra (max) ($4,703.39 per basket run; 5 reach it); at or above quality 61.7: GPT-6.2 Sol (max) ($1,179.81 per basket run; 7 reach it); at or above quality 66.3: GPT-6.2 Astra (max) ($4,703.39 per basket run; 3 reach it).
- API basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6.2 Astra (max): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (low); below GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).
- API basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 55.2: GPT-6.2 Sol (medium); at or above quality 36.3: GPT-6.1 Terra (medium); at or above quality 60.0: GPT-6.2 Sol (max).
- API basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 64.0: rounding-stable only (contested by GPT-6.1 Sol (max), GPT-6.2 Sol (max)), 2 cheaper rows compared; at or above quality 61.7: rounding-stable only, 0 cheaper rows compared; at or above quality 66.3: rounding-stable only (contested by GPT-6.2 Sol (max)), 2 cheaper rows compared.
- API basis, noise-margin companion (O44; each bar plus 4.4 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 68.4: GPT-6.2 Astra (max) ($4,703.39 per basket run); at or above quality 66.1: GPT-6.2 Astra (max) ($4,703.39 per basket run); at or above quality 70.7: none.
- Plan basis, displayed record (not a claim; E203): cheapest at or above quality 64.0: Gemini 4 Neon (xhigh) on Google AI Pro ($240.88 per basket run; 4 reach it); at or above quality 61.7: GPT-6.2 Sol (max) on ChatGPT Plus ($100.71 per basket run; 6 reach it); at or above quality 66.3: Gemini 4 Neon (xhigh) on Google AI Pro ($240.88 per basket run; 3 reach it).
- Plan basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below Gemini 4 Neon (xhigh): Gemini 4 Neon (high), Gemini 4 Neon (medium), Gemini 4 Neon (low); below GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).
- Plan basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 55.2: GPT-6.2 Sol (medium) on ChatGPT Plus; at or above quality 36.3: GPT-6.1 Terra (medium) on ChatGPT Pro 500; at or above quality 60.0: GPT-6.2 Sol (max) on ChatGPT Plus.
- Plan basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 64.0: rounding-stable only (contested by Claude Opus 5.5 (max) on Claude Pro, GPT-6.1 Sol (max) on ChatGPT Pro 500, GPT-6.2 Sol (max) on ChatGPT Plus), 3 cheaper rows compared; at or above quality 61.7: rounding-stable only, 0 cheaper rows compared; at or above quality 66.3: rounding-stable only (contested by GPT-6.2 Sol (max) on ChatGPT Plus), 3 cheaper rows compared.
- Plan basis, noise-margin companion (O44; each bar plus 4.4 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 68.4: GPT-6.2 Astra (max) on ChatGPT Pro 500 ($436.63 per basket run); at or above quality 66.1: Gemini 4 Neon (xhigh) on Google AI Pro ($240.88 per basket run); at or above quality 70.7: none.
- Safety-refusal flags (O63; costs and scores unchanged) on these bars' cheapest rows: GPT-6.2 Astra (max) (8 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966).
- Plan route flags on these bars' cheapest plan rows: GPT-6.2 Astra (max) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)).
- These outputs compare ranked configurations only; listed families shown with an indicative value (O41) are outside them (O43): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), Gemini 4 Neon (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), Claude Fable 5.2 (high), Gemini 4 Neon (medium), GPT-6.2 Sol (medium), GPT-6.1 Sol (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low), Claude Haiku 5.5 (xhigh), GPT-6.1 Terra (high), Claude Haiku 5.5 (medium), GPT-6.1 Terra (medium), GPT-6 Luna (xhigh), Claude Haiku 5.5 (low), GPT-6 Luna (high), GPT-6 Luna (low), GPT-6 Luna (medium), Muse Ember (max), Muse Ember (xhigh).

Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 3.3 value points (median, 95%) to separate, and 2 of 7 adjacent API ranks and 1 of 6 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 5 at correlation 0.3, 5 at correlation 0.6; Plan 1 at correlation 0.3, 4 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 3 Plan rows on an owner assumption (3 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.3 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise.


**Listed frontier families: indicative value, not ranked and not comparable (O41).** Quality is the mean over the leaves the configuration has, renormalised, with no imputation, so these values cannot be compared with the ranking above.

| Configuration | Missing | Quality (remaining leaves) | Quality coverage | Plan value (indicative) | API value (indicative) | API cost (USD per basket run) | Plan cost (USD per basket run) |
|---|---|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra (xhigh) | LiveBench 2.0 Overall | 66.0 | 82% | 55.1 | 63.0 | $3,114.83 | $289.16 |
| GPT-6.2 Astra (high) | LiveBench 2.0 Overall | 65.0 | 82% | 56.7 | 63.7 | $2,532.51 | $235.10 |
| Gemini 4 Neon (high) | LiveBench 2.0 Overall | 61.9 | 82% | — | — | $2,729.37 | $97.72 |
| GPT-6.2 Astra (medium) | LiveBench 2.0 Overall | 61.1 | 82% | 57.7 | 63.3 | $1,772.68 | $164.56 |
| GPT-6.2 Sol (xhigh) | LiveBench 2.0 Overall | 57.6 | 82% | 64.2 | 65.7 | $844.25 | $72.06 |
| GPT-6.2 Sol (high) | LiveBench 2.0 Overall | 57.3 | 82% | 65.6 | 66.5 | $730.80 | $62.38 |
| Claude Fable 5.2 (high) | LiveBench 2.0 Overall | 58.4 | 82% | 56.3 | 50.1 | $8,962.50 | $156.55 |
| Gemini 4 Neon (medium) | LiveBench 2.0 Overall | 55.3 | 82% | — | — | $1,487.26 | $53.25 |
| GPT-6.2 Sol (medium) | LiveBench 2.0 Overall | 55.6 | 82% | 66.7 | 66.7 | $560.79 | $47.87 |
| GPT-6.1 Sol (medium) | LiveBench 2.0 Overall | 47.9 | 82% | — | — | $360.71 | $33.49 |
| GPT-6.1 Terra (xhigh) | LiveBench 2.0 Overall | 44.2 | 82% | — | — | $330.42 | $30.67 |
| GPT-6.2 Sol (low) | LiveBench 2.0 Overall | 44.5 | 82% | 58.4 | 58.4 | $321.61 | $27.45 |
| Claude Haiku 5.5 (xhigh) | LiveBench 2.0 Overall | 31.5 | 82% | — | — | $164.01 | $2.78 |
| GPT-6.1 Terra (high) | LiveBench 2.0 Overall | 41.9 | 82% | — | — | $236.92 | $21.99 |
| Claude Haiku 5.5 (medium) | LiveBench 2.0 Overall | 22.0 | 82% | — | — | $66.79 | $1.13 |
| GPT-6.1 Terra (medium) | LiveBench 2.0 Overall | 38.4 | 82% | — | — | $174.91 | $16.24 |
| GPT-6 Luna (xhigh) | LiveBench 2.0 Overall | 24.9 | 82% | — | — | $76.38 | $7.09 |
| Claude Haiku 5.5 (low) | LiveBench 2.0 Overall | 17.5 | 82% | — | — | $36.79 | $0.62 |
| GPT-6 Luna (high) | LiveBench 2.0 Overall | 23.2 | 82% | — | — | $56.84 | $5.28 |
| GPT-6 Luna (low) | LiveBench 2.0 Overall | 10.2 | 82% | — | — | $7.95 | $0.74 |
| GPT-6 Luna (medium) | LiveBench 2.0 Overall | 18.5 | 82% | — | — | $36.52 | $3.39 |
| Muse Ember (max) | Bug Hunt Bench, LiveBench 2.0 Overall | 40.9 | 72% | — | 55.7 | $155.92 | — |
| Muse Ember (xhigh) | Bug Hunt Bench, LiveBench 2.0 Overall | 38.0 | 72% | — | — | $74.03 | — |

### Frontier Leaders ranking: Plan routes and calibration

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `2774ca1a24867d8c`: measured anchors $50.35 to $1,148.42 from Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), GPT-6.1 Sol (max), GPT-6.2 Astra (max), GPT-6.2 Sol (max); anchor ratio 22.8 against the official 9.6. Official Plan anchors are set by GPT-6.2 Sol (max) on ChatGPT Plus (concordant reports) at the low end and Gemini 4 Neon (xhigh) on Google AI Pro (concordant reports) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| Claude Opus 5.5 (max) | 55.67 | 59.73 | 0 |
| GPT-6.1 Sol (max) | 60.52 | 63.52 | 0 |
| GPT-6.2 Astra (max) | 51.33 | 56.88 | 0 |
| GPT-6.2 Sol (max) | 65.16 | 67.29 | 0 |
| Gemini 4 Neon (xhigh) | 58.35 | 63.17 | 0 |

Pairwise reversals: none. Largest value change: 5.54 points.

### Frontier Leaders ranking: interval outputs

**API basis, main workload: frontier.** Not evaluable: none. Competing without a label of its own (E183): Claude Fable 5.2 (max): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (xhigh): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| GPT-6.2 Astra (max) | certified | certified | — | — |
| Gemini 4 Neon (xhigh) | disproved | disproved | GPT-6.2 Astra (max) | GPT-6.2 Astra (max) |
| Gemini 4 Carbon (high) | disproved | disproved | GPT-6.2 Astra (max) | GPT-6.2 Astra (max), Gemini 4 Neon (xhigh) |
| GPT-6.2 Sol (max) | certified | certified | — | — |
| Claude Opus 5.5 (max) | disproved | disproved | GPT-6.2 Astra (max) | GPT-6.2 Astra (max), Gemini 4 Neon (xhigh), Gemini 4 Carbon (high), GPT-6.2 Sol (max), GPT-6.1 Sol (max) |
| GPT-6.1 Sol (max) | disproved | disproved | GPT-6.2 Sol (max) | GPT-6.2 Sol (max) | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (max) (8 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966).

**API basis, main workload: cheapest at or above quality 64.0** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: GPT-6.2 Astra (max).

Configurations that can be confirmed to qualify: 3 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Astra (max): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (low).

Bar comparison: compares 3 configurations that can qualify and 2 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (max) | 4.4 | certified | certified | certified |
| Gemini 4 Neon (xhigh) | 3.5 | certified | certified | disproved |
| Gemini 4 Carbon (high) | 0.1 | certified | certified | disproved |
| GPT-6.2 Sol (max) | -0.3 | disproved | disproved | disproved |
| Claude Opus 5.5 (max) | -3.6 | disproved | disproved | disproved |
| GPT-6.1 Sol (max) | -2.3 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 61.7** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: GPT-6.2 Sol (max).

Configurations that can be confirmed to qualify: 4 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).

Bar comparison: compares 5 configurations that can qualify and 2 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (max) | 6.7 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 5.8 | certified | certified | disproved |
| Gemini 4 Carbon (high) | 2.4 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 2.0 | certified | certified | certified |
| Claude Opus 5.5 (max) | -1.3 | disproved | disproved | disproved |
| GPT-6.1 Sol (max) | 0.0 | disproved | certified | disproved |

**API basis, main workload: cheapest at or above quality 66.3** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: GPT-6.2 Astra (max).

Configurations that can be confirmed to qualify: 2 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Astra (max): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (low).

Bar comparison: compares 2 configurations that can qualify and 1 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (max) | 2.1 | certified | certified | certified |
| Gemini 4 Neon (xhigh) | 1.2 | certified | certified | disproved |
| Gemini 4 Carbon (high) | -2.2 | disproved | disproved | disproved |
| GPT-6.2 Sol (max) | -2.6 | disproved | disproved | disproved |
| Claude Opus 5.5 (max) | -6.0 | disproved | disproved | disproved |
| GPT-6.1 Sol (max) | -4.6 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

### Frontier Leaders ranking: scenario shares

The scenario panel is the 8 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261203); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

### API basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 5.0% | 4.8% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 95.0% | 95.2% |
| Gemini 4 Carbon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### API basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.2 Astra (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 96.6% | 96.6% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Carbon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.4% | 3.4% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.7% | 0.0% | 0.0% | 10.2% | 9.6% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.7% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 19.1% | 18.4% |
| GPT-6.2 Astra (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 97.7% | 97.9% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Carbon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.0% | 1.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 1.2% | 0.0% | 0.0% | 35.2% | 34.2% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 1.18 (+0.00) |
| Claude Fable 5.2 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 1.17 (+0.00) |
| Claude Opus 5.5 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.16 (+0.00) |
| GPT-6.1 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.24 (+0.00) |
| GPT-6.2 Astra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 1.20 (+0.00) |
| GPT-6.2 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.10 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.24 (+0.00) |
| Gemini 4 Carbon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.16 (+0.00) |
| Gemini 4 Neon (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.19 (+0.00) |

Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings and O198 published dollar limits; E167): Claude Fable 5.2 (max) on Claude Max 5x, Claude Fable 5.2 (xhigh) on Claude Max 5x, GPT-6.2 Astra (max) on ChatGPT Pro 500 depend on an owner assumption and are unevaluable there (—), never reselected or replaced by API cost.

### Plan basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.3% |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.6% | 99.7% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Plan basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 5.3% | 5.3% |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.8% | 99.8% |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 94.9% | 94.9% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 4.3% | 4.2% |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 19.1% | 18.0% |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 94.7% | 94.9% |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 5x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 5x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.16 (+0.00) |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.24 (+0.00) | 1.24 (+0.00) |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.10 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 1.23 (+0.00) |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 1.18 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 64.0 | GPT-6.2 Astra (max) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes |
| quality 61.7 | GPT-6.2 Sol (max) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes |
| quality 66.3 | GPT-6.2 Astra (max) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (max) (8 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966).

### Frontier Leaders ranking: diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 1.00 (interval 1.00 to 1.00); panel (8): Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max), Gemini 4 Carbon (high), Gemini 4 Neon (xhigh), GPT-6.1 Sol (max), GPT-6.2 Astra (max), GPT-6.2 Sol (max).
- **Rank separability (O39, independent-task approximation):** median separation 3.28 value points (API) and 3.32 (Plan); separable adjacent ranks: API 2 of 7, Plan 1 of 6. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; AI Coding Daily: judged points over its eight graded projects read as a binomial share of 90 points (an assumption; the board publishes no error).
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.80 (interval 0.63 to 0.90) on 26 rows. Cognition minus AA: mean -0.8 points, largest 7.0.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset -0.8 points (third party minus AA) — API quality 64.0: GPT-6.2 Astra (max) in all three; API quality 61.7: GPT-6.2 Sol (max) in all three; API quality 66.3: GPT-6.2 Astra (max) in all three; Plan quality 64.0: Gemini 4 Neon (xhigh) in all three; Plan quality 61.7: GPT-6.2 Sol (max) in all three; Plan quality 66.3: Gemini 4 Neon (xhigh) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Claude Code -0.12, Codex -0.08, DeepSeek Harness +0.31, Devin CLI -0.20, GitHub Copilot -0.30, Grok Build +0.10, Kimi Code CLI +0.17, Mistral Vibe -0.22, Muse Code +0.65, OpenCode -0.15, Pi -0.53, Qwen Code -0.19, ZCode +0.69, mini-swe-agent -0.13); API ranks with each agent's effect removed: GPT-6.2 Sol (max) 1; GPT-6.1 Sol (max) 2; GPT-6.2 Astra (max) 3; Gemini 4 Neon (xhigh) 4; Gemini 4 Carbon (high) 5; Claude Fable 5.2 (xhigh) 6; Claude Fable 5.2 (max) 7; Claude Opus 5.5 (max) 8. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): GPT-6.2 Astra (max): Codex; Gemini 4 Neon (xhigh): Antigravity CLI; Claude Fable 5.2 (max): Claude Code; Gemini 4 Carbon (high): Antigravity CLI; GPT-6.2 Sol (max): Codex; Claude Fable 5.2 (xhigh): Claude Code; Claude Opus 5.5 (max): Claude Code; GPT-6.1 Sol (max): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.50 (interval -0.33 to 1.00) on 8 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.86 (interval 0.43 to 1.00) on 8 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.71 (interval -0.20 to 1.00) on 7 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.14 (interval -0.67 to 0.83) on 8 rows.
- **Quality source shares:** AA-run 72%, independent 28%.
- **Non-discriminating leaves:** frontierCode, livebench2Overall.
- **Group drift:** estimated; flagged: none.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Opus 5.5 (max)).
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $653.90 to $19,966.20; 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Opus 5.5 (max)).

- **Basket readiness (E22):** priced leaves cover 55% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 8 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 72% priced quality weight; basket/matched cost-order reversals with separated intervals: 2; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 6 frontier and near-frontier references move API no rank changes (value points per cost doubling 4.78 vs 4.78 frozen); Plan no rank changes (value points per cost doubling 7.67 vs 7.67 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 64.0 over 8 configurations; cheapest at or above it on the API main workload: GPT-6.2 Astra (max) (confirmed) (compares 3 configurations that can qualify and 2 blocker(s) that can qualify but earn no label (E315)).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (6 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 64.2 / 63.8 / 66.3 against 64.0 / 61.7 / 66.3 frozen; anchors rebuilt from its 5 references move API no rank changes (value points per cost doubling 4.78 vs 4.78 frozen); Plan no rank changes (value points per cost doubling 7.67 vs 7.67 frozen).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 64.0: 5 of 8; quality 61.7: 7 of 8; quality 66.3: 3 of 8; the current population would freeze 64.0 / 61.7 / 66.3; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag. Spacing flag: adjacent bars 2.3 quality points apart at the closest, under the 4.4-point noise margin (O44): the ladder's levels are not statistically distinct, so read the noise-margin companions.
- **Token mix (E208):** 2 selected routes: mix not reported: the measurement publishes no token-category shares; 5 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 64.0: 3 can qualify, 3 confirmed; GPT-6.2 Astra (max) confirmed cheapest; quality 61.7: 5 can qualify, 4 confirmed; GPT-6.2 Sol (max) confirmed cheapest; quality 66.3: 2 can qualify, 2 confirmed; GPT-6.2 Astra (max) confirmed cheapest.
- **What would settle the headline bar (E221, not a claim):** no row is open at quality 64.0.
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 64.0: 5 → 5; quality 61.7: 7 → 7; quality 66.3: 3 → 3; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 8; Bug Hunt: Claude Code 3, Codex CLI 3, Antigravity CLI 2.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** GPT-6.2 Astra (max) (8 blocked of 966 attempts); Claude Fable 5.2 (max) (63 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Sol (max) (25 blocked of 966 attempts); Claude Fable 5.2 (xhigh) (55 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); Claude Opus 5.5 (77 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.1 Sol (max) (15 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| Coding Agent Index | 2 rows move; largest move 1 (Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max)) | no rank changes | 4.84 |
| AA-Briefcase | no rank changes | no rank changes | 4.86 |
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
| leave-out:frontierCode | 82% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Opus 5.5 (max)) | no rank changes |
| leave-out:terminalBench | 87% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Opus 5.5 (max)) | no rank changes |
| leave-out:bugHunt | 90% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max)) | 2 rows move; largest move 1 (Claude Opus 5.5 (max), Gemini 4 Neon (xhigh)) |
| leave-out:livebench2Overall | 82% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Opus 5.5 (max)) | no rank changes |
| leave-out:gdpPdf | 93% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Opus 5.5 (max)) | no rank changes |
| leave-out:automationBench | 87% | evaluated | no rank changes | no rank changes |
| leave-out:omniscience | 90% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max)) | no rank changes |
| leave-out:hle | 97% | evaluated | no rank changes | no rank changes |
| leave-out:tbScience | 97% | evaluated | no rank changes | no rank changes |
| leave-out:critpt | 97% | evaluated | no rank changes | no rank changes |
| leave-source-out:Artificial Analysis | 28% | not identifiable under the coverage rule | — | — |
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
| realised influence (E272) | fired | Plan: quality term offsetting (cost 117% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 5 of 7 plan rows carry a possibly-superseded or expired route: claude-fable-5-2-xhigh@claude-max-5x, claude-fable-5-2@claude-max-5x, claude-opus-5-5@claude-pro, gpt-6.1-sol@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500 |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 2 of 7 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6.1-sol@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | passed | no AA cost note names an omitted pricing term |
| valuation-basis gate (E170) | fired | rows outside the scored valuation outcomes: claude-fable-5-2, claude-fable-5-2-xhigh |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), the three-stage all-provider plan search (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | not evaluated: no cross-release replay bridge is built (E177) |
| ranking coverage (O166) | passed | ranks 8 of 31 cohort configurations (26%) against 7 of 31 (23%) at v3.9.0 |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: gpt-6.2-astra-xhigh, gpt-6.2-astra-high, gemini-4-neon-high, gpt-6.2-astra-medium, gpt-6.2-sol-xhigh, gpt-6.2-sol-high, claude-fable-5-2-high, gemini-4-neon-medium, gpt-6.2-sol-medium, gpt-6.1-sol-medium, gpt-6.1-terra-xhigh, gpt-6.2-sol-low, claude-haiku-5-5, gpt-6.1-terra-high, claude-haiku-5-5-medium, gpt-6.1-terra-medium, gpt-6-luna-xhigh, claude-haiku-5-5-low, gpt-6-luna-high, gpt-6-luna-low, gpt-6-luna-medium, muse-ember, muse-ember-xhigh |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |

## AI Coding Daily ranking

The configurations AI Coding Daily has tested, mostly at high and medium effort, scored on the shared benchmarks plus AI Coding Daily. Anchor version `v3-2026-12-03-a12-aicd`; leaves: FrontierCode 2.0 21%, Terminal-Bench 4.1 (AA run) 17%, Bug Hunt Bench 12%, AI Coding Daily (excl. bug finding) 10% (software engineering 60%), plus the 6 leaves outside software engineering every ranking shares.

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.2 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-medium/) | 1 | 60.45 | 64.97 | 3 | 57.01 | 51.22 | 58.94 | 100% | main |
| [GPT-6.2 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-high/) | 2 | 59.94 | 57.86 | 2 | 57.26 | 47.15 | 60.64 | 100% | main |
| [GPT-6.2 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-low/) | 3 | 56.49 | 80.50 | 7 | 51.40 | 60.12 | 48.49 | 100% | main |
| [Gemini 4 Neon (high)](https://valuerank.alolabs.dev/models/gemini-4-neon-high/) | 4 | 56.41 | 33.69 | 5 | 52.82 | 19.30 | 63.99 | 100% | main |
| [Gemini 4 Neon (medium)](https://valuerank.alolabs.dev/models/gemini-4-neon-medium/) | 5 | 55.87 | 50.77 | 8 | 50.45 | 29.08 | 57.57 | 100% | main |
| [GPT-6.2 Astra (high)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-high/) | 6 | 55.71 | 19.09 | 1 | 57.51 | 26.29 | 67.92 | 100% | main |
| [GPT-6.2 Astra (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-medium/) | 7 | 54.65 | 25.96 | 4 | 55.72 | 30.23 | 64.22 | 100% | main |
| [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 8 | 53.85 | 19.50 | 6 | 51.77 | 11.17 | 65.30 | 100% | main |
| [GPT-6.1 Terra (high)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-high/) | 9 | 52.08 | 75.65 | 10 | 47.84 | 58.69 | 44.22 | 100% | main |
| [GPT-6.1 Terra (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-medium/) | 10 | 51.83 | 84.19 | 11 | 46.68 | 63.58 | 41.04 | 100% | main |
| [GPT-6.1 Terra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-xhigh/) | 11 | 51.65 | 66.29 | 9 | 48.41 | 53.33 | 46.77 | 100% | main |
| [GPT-6 Luna (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-luna-xhigh/) | 12 | 47.05 | 100.00 | 12 | 41.28 | 76.94 | 29.40 | 100% | main |
| [GPT-6 Luna (high)](https://valuerank.alolabs.dev/models/gpt-6-luna-high/) | 13 | 45.62 | 100.00 | 13 | 41.04 | 81.70 | 27.49 | 100% | main |
| [Claude Haiku 5.5 (medium)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-medium/) | 14 | 45.38 | 100.00 | 14 | 40.16 | 79.10 | 27.18 | 100% | main |
| [GPT-6 Luna (medium)](https://valuerank.alolabs.dev/models/gpt-6-luna-medium/) | 15 | 41.49 | 100.00 | 15 | 38.70 | 88.83 | 21.99 | 100% | main |

### AI Coding Daily ranking: quality leaf scores

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | AI Coding Daily (excl. bug finding) | GDP.pdf (AA) | AutomationBench-AA | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | CritPt v2 (hard subset) | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (medium) | 41.4 | 53.5 | 68.2 | 90.9 | 29.2 | 70.3 | 67.1 | 50.7 | 60.5 | 64.0 | 58.94 | no |
| GPT-6.2 Sol (high) | 40.2 | 58.1 | 73.6 | 90.9 | 28.8 | 69.9 | 69.2 | 58.3 | 67.6 | 61.5 | 60.64 | no |
| GPT-6.2 Sol (low) | 31.4 | 37.9 | 46.5 | 89.9 | 28.6 | 63.2 | 62.4 | 34.5 | 37.1 | 58.0 | 48.49 | no |
| Gemini 4 Neon (high) | 43.3 | 63.6 | 72.4 | 84.8 | 33.4 | 79.2 | 76.9 | 68.4 | 65.7 | 59.0 | 63.99 | no |
| Gemini 4 Neon (medium) | 36.9 | 55.1 | 49.1 | 84.6 | 32.8 | 77.8 | 75.5 | 63.6 | 54.8 | 61.5 | 57.57 | no |
| GPT-6.2 Astra (high) | 47.1 | 62.1 | 97.6 | 92.9 | 28.6 | 76.0 | 73.4 | 65.9 | 75.2 | 71.5 | 67.92 | no |
| GPT-6.2 Astra (medium) | 46.6 | 59.1 | 81.2 | 92.0 | 28.4 | 72.8 | 72.4 | 56.0 | 74.8 | 67.5 | 64.22 | no |
| Gemini 4 Neon (xhigh) | 44.4 | 65.2 | 78.3 | 85.9 | 28.0 | 79.3 | 77.4 | 71.3 | 70.0 | 60.5 | 65.30 | no |
| GPT-6.1 Terra (high) | 37.5 | 42.9 | 11.8 | 72.5 | 28.0 | 58.5 | 63.9 | 35.4 | 33.3 | 61.5 | 44.22 | no |
| GPT-6.1 Terra (medium) | 34.5 | 31.8 | 10.5 | 74.4 | 28.4 | 57.8 | 63.3 | 31.3 | 24.8 | 56.5 | 41.04 | no |
| GPT-6.1 Terra (xhigh) | 36.9 | 46.5 | 20.3 | 76.6 | 26.6 | 59.9 | 64.5 | 42.3 | 41.9 | 60.5 | 46.77 | no |
| GPT-6 Luna (xhigh) | 18.4 | 8.1 | 18.7 | 79.1 | 18.6 | 47.8 | 43.5 | 18.9 | 5.2 | 37.0 | 29.40 | no |
| GPT-6 Luna (high) | 18.6 | 5.1 | 12.9 | 75.7 | 18.2 | 47.8 | 43.6 | 15.6 | 2.9 | 31.0 | 27.49 | no |
| Claude Haiku 5.5 (medium) | 16.1 | 15.2 | 11.5 | 79.9 | 15.2 | 28.6 | 52.1 | 16.8 | 7.1 | 30.5 | 27.18 | no |
| GPT-6 Luna (medium) | 12.8 | 2.5 | 2.9 | 64.3 | 13.8 | 40.5 | 43.2 | 15.1 | 1.4 | 27.5 | 21.99 | no |

### AI Coding Daily ranking: displayed record and noise

- API basis, displayed record (not a claim; E203): cheapest at or above quality 48.5: GPT-6.2 Sol (low) ($216.88 per basket run; 8 reach it); at or above quality 29.4: GPT-6 Luna (xhigh) ($76.38 per basket run; 12 reach it); at or above quality 60.6: GPT-6.2 Sol (high) ($484.85 per basket run; 5 reach it).
- API basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6 Luna (xhigh): GPT-6 Luna (low), GPT-6 Luna (non-reasoning).
- API basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 55.2: GPT-6.2 Sol (medium); at or above quality 36.3: GPT-6.1 Terra (medium); at or above quality 60.0: GPT-6.2 Sol (max).
- API basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 48.5: rounding-stable only, 5 cheaper rows compared; at or above quality 29.4: rounding-stable only (contested by Claude Haiku 5.5 (medium), GPT-6 Luna (high)), 3 cheaper rows compared; at or above quality 60.6: rounding-stable only (contested by GPT-6.2 Sol (medium)), 9 cheaper rows compared.
- API basis, noise-margin companion (O44; each bar plus 5.7 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 54.2: GPT-6.2 Sol (medium) ($376.68 per basket run); at or above quality 35.1: GPT-6.1 Terra (medium) ($174.91 per basket run); at or above quality 66.3: GPT-6.2 Astra (high) ($1,768.79 per basket run).
- Plan basis, displayed record (not a claim; E203): cheapest at or above quality 48.5: GPT-6.2 Sol (low) on ChatGPT Plus ($18.51 per basket run; 8 reach it); at or above quality 29.4: GPT-6 Luna (xhigh) on ChatGPT Pro 500 ($7.09 per basket run; 12 reach it); at or above quality 60.6: GPT-6.2 Sol (high) on ChatGPT Plus ($41.39 per basket run; 5 reach it).
- Plan basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6 Luna (xhigh): GPT-6 Luna (low), GPT-6 Luna (non-reasoning).
- Plan basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 55.2: GPT-6.2 Sol (medium) on ChatGPT Plus; at or above quality 36.3: GPT-6.1 Terra (medium) on ChatGPT Pro 500; at or above quality 60.0: GPT-6.2 Sol (max) on ChatGPT Plus.
- Plan basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 48.5: rounding-stable only, 5 cheaper rows compared; at or above quality 29.4: rounding-stable only (contested by Claude Haiku 5.5 (medium) on Claude Pro, GPT-6 Luna (high) on ChatGPT Pro 500), 3 cheaper rows compared; at or above quality 60.6: rounding-stable only (contested by GPT-6.2 Sol (medium) on ChatGPT Plus), 9 cheaper rows compared.
- Plan basis, noise-margin companion (O44; each bar plus 5.7 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 54.2: GPT-6.2 Sol (medium) on ChatGPT Plus ($32.15 per basket run); at or above quality 35.1: GPT-6.1 Terra (medium) on ChatGPT Pro 500 ($16.24 per basket run); at or above quality 66.3: GPT-6.2 Astra (high) on ChatGPT Pro 500 ($164.20 per basket run).
- Safety-refusal flags (O63; costs and scores unchanged) on these bars' cheapest rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (high) (14 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966).
- Plan route flags on these bars' cheapest plan rows: GPT-6 Luna (xhigh) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.1 Terra (medium) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.2 Astra (high) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)).
- These outputs compare ranked configurations only; listed families shown with an indicative value (O41) are outside them (O43): GPT-6.2 Astra (xhigh), GPT-6.2 Astra (max), Claude Fable 5.2 (max), Gemini 4 Carbon, GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), Claude Fable 5.2 (xhigh), Claude Fable 5.2 (high), Claude Opus 5.5, GPT-6.1 Sol (max), GPT-6.1 Sol (medium), Claude Haiku 5.5 (xhigh), Claude Haiku 5.5 (low), GPT-6 Luna (low), Muse Ember (max), Muse Ember (xhigh).

Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 4.3 value points (median, 95%) to separate, and 1 of 14 adjacent API ranks and 1 of 14 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 1 at correlation 0.3, 2 at correlation 0.6; Plan 2 at correlation 0.3, 3 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 9 Plan rows on an owner assumption (9 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.8 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise. AI Coding Daily's noise treats its eight graded projects as eight trials of the share of 90 points (n = 8, the wide reading, E263, O228); read as 90 trials, the median threshold would be 3.3 (API) and 3.4 (Plan), with 1 and 3 adjacent ranks separable.


**Listed frontier families: indicative value, not ranked and not comparable (O41).** Quality is the mean over the leaves the configuration has, renormalised, with no imputation, so these values cannot be compared with the ranking above.

| Configuration | Missing | Quality (remaining leaves) | Quality coverage | Plan value (indicative) | API value (indicative) | API cost (USD per basket run) | Plan cost (USD per basket run) |
|---|---|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra (xhigh) | AI Coding Daily (excl. bug finding) | 66.2 | 90% | 53.2 | 55.5 | $2,085.11 | $193.57 |
| GPT-6.2 Astra (max) | AI Coding Daily (excl. bug finding) | 64.8 | 90% | 49.5 | 52.9 | $3,055.74 | $283.67 |
| Claude Fable 5.2 (max) | AI Coding Daily (excl. bug finding) | 61.8 | 90% | 46.4 | 46.4 | $19,550.04 | $341.49 |
| Gemini 4 Carbon | AI Coding Daily (excl. bug finding) | 59.5 | 90% | — | 46.5 | $5,716.87 | — |
| GPT-6.2 Sol (max) | AI Coding Daily (excl. bug finding) | 60.1 | 90% | 56.1 | 54.9 | $788.34 | $67.29 |
| GPT-6.2 Sol (xhigh) | AI Coding Daily (excl. bug finding) | 57.4 | 90% | 56.6 | 54.3 | $555.09 | $47.38 |
| Claude Fable 5.2 (xhigh) | AI Coding Daily (excl. bug finding) | 58.8 | 90% | 48.0 | 44.1 | $10,674.12 | $186.45 |
| Claude Fable 5.2 (high) | AI Coding Daily (excl. bug finding) | 57.8 | 90% | 50.7 | 44.7 | $6,545.30 | $114.33 |
| Claude Opus 5.5 | AI Coding Daily (excl. bug finding) | 54.7 | 90% | 48.0 | 42.0 | $7,048.37 | $119.67 |
| GPT-6.1 Sol (max) | AI Coding Daily (excl. bug finding) | 57.4 | 90% | 52.2 | 52.1 | $950.68 | $88.25 |
| GPT-6.1 Sol (medium) | AI Coding Daily (excl. bug finding) | 47.4 | 90% | 51.5 | 48.5 | $360.71 | $33.49 |
| Claude Haiku 5.5 (xhigh) | AI Coding Daily (excl. bug finding) | 31.0 | 90% | 48.2 | 39.4 | $164.01 | $2.78 |
| Claude Haiku 5.5 (low) | AI Coding Daily (excl. bug finding) | 16.8 | 90% | 37.6 | 34.8 | $36.79 | $0.62 |
| GPT-6 Luna (low) | AI Coding Daily (excl. bug finding) | 9.5 | 90% | 32.1 | 32.1 | $7.95 | $0.74 |
| Muse Ember (max) | Bug Hunt Bench | 44.1 | 88% | — | 51.8 | $86.22 | — |
| Muse Ember (xhigh) | Bug Hunt Bench, AI Coding Daily (excl. bug finding) | 37.4 | 78% | — | 47.4 | $74.03 | — |

### AI Coding Daily ranking: Plan routes and calibration

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `9c122a3ecb672aae`: measured anchors $9.26 to $431.89 from Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium); anchor ratio 46.7 against the official 35.0. Official Plan anchors are set by GPT-6.2 Sol (low) on ChatGPT Plus (concordant reports) at the low end and Gemini 4 Neon (xhigh) on Google AI Pro (concordant reports) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| GPT-6.2 Astra (high) | 53.79 | 55.45 | -1 |
| GPT-6.2 Astra (medium) | 52.73 | 54.26 | 0 |
| GPT-6.2 Sol (high) | 59.94 | 60.73 | 0 |
| GPT-6.2 Sol (low) | 56.49 | 56.86 | 1 |
| GPT-6.2 Sol (medium) | 60.45 | 61.11 | 0 |
| Gemini 4 Neon (high) | 56.41 | 57.66 | -1 |
| Gemini 4 Neon (medium) | 55.87 | 56.79 | 0 |
| Gemini 4 Neon (xhigh) | 53.85 | 55.36 | 1 |

Pairwise reversals: Gemini 4 Neon (xhigh) and GPT-6.2 Astra (high); Gemini 4 Neon (high) and GPT-6.2 Sol (low). Largest value change: 1.66 points.

### AI Coding Daily ranking: interval outputs

**API basis, main workload: frontier.** Not evaluable: none. Competing without a label of its own (E183): Claude Haiku 5.5 (medium): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| GPT-6.2 Astra (high) | certified | certified | — | — |
| Gemini 4 Neon (high) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high), GPT-6.2 Astra (medium) |
| Gemini 4 Neon (xhigh) | disproved | disproved | GPT-6.2 Astra (high) | GPT-6.2 Astra (high) |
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
| GPT-6 Luna (medium) | certified | certified | — | — | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (medium) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (high) (14 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.45 on 15 configurations, low agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

**API basis, main workload: cheapest at or above quality 48.5** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 7 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 8 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 19.4 | certified | certified | disproved |
| Gemini 4 Neon (high) | 15.5 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 16.8 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 15.7 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 12.1 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 9.1 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 10.5 | certified | certified | certified |
| GPT-6.1 Terra (xhigh) | -1.7 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | 0.0 | disproved | certified | certified |
| GPT-6.1 Terra (high) | -4.3 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -7.4 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -19.1 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -21.0 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -26.5 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 29.4** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 11 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.1 Terra (medium): GPT-6.1 Terra (low); GPT-6 Luna (xhigh): GPT-6 Luna (low), GPT-6 Luna (non-reasoning).

Bar comparison: compares 12 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 38.5 | certified | certified | disproved |
| Gemini 4 Neon (high) | 34.6 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 35.9 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 34.8 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 31.2 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 28.2 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 29.5 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | 17.4 | certified | certified | disproved |
| GPT-6.2 Sol (low) | 19.1 | certified | certified | disproved |
| GPT-6.1 Terra (high) | 14.8 | certified | certified | disproved |
| GPT-6.1 Terra (medium) | 11.6 | certified | certified | certified |
| GPT-6 Luna (xhigh) | 0.0 | disproved | certified | certified |
| GPT-6 Luna (high) | -1.9 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -7.4 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 60.6** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 4 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Astra (medium): GPT-6.2 Astra (low).

Bar comparison: compares 5 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (high) | 7.3 | certified | certified | disproved |
| Gemini 4 Neon (high) | 3.4 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 4.7 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 3.6 | certified | certified | certified |
| GPT-6.2 Sol (high) | 0.0 | disproved | certified | certified |
| Gemini 4 Neon (medium) | -3.1 | disproved | disproved | disproved |
| GPT-6.2 Sol (medium) | -1.7 | disproved | disproved | disproved |
| GPT-6.1 Terra (xhigh) | -13.9 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -12.1 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -16.4 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -19.6 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -31.2 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -33.1 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -38.6 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

### AI Coding Daily ranking: scenario shares

The scenario panel is the 15 rows scored on the main workload (E96, E266).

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
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 65.3% | 100.0% | 100.0% | 34.2% | 35.3% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 5.9% | 5.8% |
| GPT-6.2 Sol (high) | 0.0% | 0.0% | 26.4% | 0.0% | 0.0% | 32.9% | 32.7% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 8.3% | 0.0% | 0.0% | 27.0% | 26.2% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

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
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 87.1% | 87.5% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 43.4% | 43.2% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 85.6% | 85.6% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.2% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 81.4% | 81.2% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.0% | 1.9% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.3% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 36.5% | 0.0% | 0.0% | 43.2% | 43.8% |
| GPT-6 Luna (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.4% | 98.8% |
| GPT-6 Luna (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (xhigh) | 100.0% | 100.0% | 99.8% | 100.0% | 100.0% | 68.9% | 69.3% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.9% | 6.4% |
| GPT-6.1 Terra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 6.9% | 0.0% | 0.0% | 27.4% | 26.1% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 90.0% | 90.5% |
| GPT-6.2 Astra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 87.5% | 89.4% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 72.4% | 73.6% |
| GPT-6.2 Sol (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.5% | 99.5% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 7.5% | 7.6% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.5% | 0.4% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 16.5% | 16.2% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.68 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 1.31 (+0.00) |
| GPT-6 Luna (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.68 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.30 (+0.00) | 1.29 (+0.00) |
| GPT-6 Luna (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.57 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 1.34 (+0.00) |
| GPT-6 Luna (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.66 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 1.30 (+0.00) |
| GPT-6.1 Terra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.55 (+0.00) | 1.54 (+0.00) |
| GPT-6.1 Terra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.43 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.51 (+0.00) | 1.51 (+0.00) |
| GPT-6.1 Terra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.53 (+0.00) | 1.55 (+0.00) |
| GPT-6.2 Astra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.45 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 1.38 (+0.00) |
| GPT-6.2 Astra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.48 (+0.00) | 1.45 (+0.00) |
| GPT-6.2 Sol (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.48 (+0.00) | 1.44 (+0.00) |
| GPT-6.2 Sol (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.42 (+0.00) | 1.43 (+0.00) |
| GPT-6.2 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.49 (+0.00) | 1.44 (+0.00) |
| Gemini 4 Neon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.11 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.51 (+0.00) | 1.51 (+0.00) |
| Gemini 4 Neon (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.50 (+0.00) | 1.47 (+0.00) |
| Gemini 4 Neon (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.50 (+0.00) | 1.49 (+0.00) |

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
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.0% | 0.0% | 0.9% | 0.0% | 0.0% | 39.0% | 39.1% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.5% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 99.1% | 100.0% | 100.0% | 59.5% | 59.5% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.6% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 0.2% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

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
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 97.5% | 97.6% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 100.0% | 100.0% | 52.5% | 100.0% | 100.0% | 40.5% | 39.4% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.6% | 98.7% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 45.1% | 0.0% | 0.0% | 38.3% | 38.3% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 2.4% | 0.0% | 0.0% | 23.4% | 23.7% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.7% | 2.2% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Haiku 5.5 (medium) on Claude Pro | 100.0% | — | — | — | — | — | — |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 72.8% | 73.7% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (high) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 87.1% | 87.7% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.1% | 9.1% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 66.4% | 67.0% |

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
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.48 (+0.00) | 1.45 (+0.00) |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.43 (+0.00) | 1.41 (+0.00) |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.49 (+0.00) | 1.47 (+0.00) |
| Gemini 4 Neon (high) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.11 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.51 (+0.00) | 1.51 (+0.00) |
| Gemini 4 Neon (medium) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.24 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.49 (+0.00) | 1.51 (+0.00) |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.50 (+0.00) | 1.50 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 48.5 | GPT-6.2 Sol (medium) | not scenario-supported | 49.7% to 50.6% | UU not met, UH not met, HU not met, HH not met | no |
| quality 48.5 | GPT-6.2 Sol (low) | not scenario-supported | 49.4% to 50.3% | UU not met, UH not met, HU not met, HH not met | no |
| quality 29.4 | GPT-6.1 Terra (medium) | not scenario-supported | 49.8% to 50.5% | UU not met, UH not met, HU not met, HH not met | no |
| quality 29.4 | GPT-6 Luna (xhigh) | not scenario-supported | 49.9% to 50.3% | UU not met, UH not met, HU not met, HH not met | no |
| quality 60.6 | GPT-6.2 Astra (medium) | not scenario-supported | 49.6% to 50.4% | UU not met, UH not met, HU not met, HH not met | no |
| quality 60.6 | GPT-6.2 Sol (high) | not scenario-supported | 49.9% to 50.3% | UU not met, UH not met, HU not met, HH not met | no |

### AI Coding Daily ranking: diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 0.45 (interval -0.05 to 0.82), low agreement; panel (15): Claude Haiku 5.5 (medium), Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6 Luna (high), GPT-6 Luna (medium), GPT-6 Luna (xhigh), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium).
- **Rank separability (O39, independent-task approximation):** median separation 4.26 value points (API) and 4.27 (Plan); separable adjacent ranks: API 1 of 14, Plan 1 of 14. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; AI Coding Daily: judged points over its eight graded projects read as a binomial share of 90 points (an assumption; the board publishes no error).
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.80 (interval 0.63 to 0.90) on 26 rows. Cognition minus AA: mean -0.8 points, largest 7.0.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset -0.8 points (third party minus AA) — API quality 48.5: GPT-6.2 Sol (low) in all three; API quality 29.4: GPT-6 Luna (xhigh) in all three; API quality 60.6: GPT-6.2 Sol (high) in all three; Plan quality 48.5: GPT-6.2 Sol (low) in all three; Plan quality 29.4: GPT-6 Luna (xhigh) in all three; Plan quality 60.6: GPT-6.2 Sol (high) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Claude Code -0.12, Codex -0.08, DeepSeek Harness +0.31, Devin CLI -0.20, GitHub Copilot -0.30, Grok Build +0.10, Kimi Code CLI +0.17, Mistral Vibe -0.22, Muse Code +0.65, OpenCode -0.15, Pi -0.53, Qwen Code -0.19, ZCode +0.69, mini-swe-agent -0.13); API ranks with each agent's effect removed: GPT-6.2 Astra (high) 1; GPT-6.2 Sol (high) 2; GPT-6.2 Sol (medium) 3; GPT-6.2 Astra (medium) 4; Gemini 4 Neon (high) 5; Gemini 4 Neon (xhigh) 6; GPT-6.2 Sol (low) 7; Gemini 4 Neon (medium) 8; GPT-6.1 Terra (xhigh) 9; GPT-6.1 Terra (high) 10; GPT-6.1 Terra (medium) 11; GPT-6 Luna (xhigh) 12; GPT-6 Luna (high) 13; Claude Haiku 5.5 (medium) 14; GPT-6 Luna (medium) 15. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): GPT-6.2 Astra (high): Codex; Gemini 4 Neon (xhigh): Antigravity CLI; GPT-6.2 Astra (medium): Codex; GPT-6.2 Sol (high): Codex; GPT-6.2 Sol (medium): Codex; GPT-6.2 Sol (low): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.73 (interval 0.45 to 0.91) on 15 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.70 (interval 0.36 to 0.90) on 15 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.56 (interval 0.26 to 0.80) on 15 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.62 (interval 0.37 to 0.81) on 15 rows.
- **Quality source shares:** AA-run 78%, independent 22%.
- **Non-discriminating leaves:** none.
- **Group drift:** estimated; flagged: none.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): 2 rows move; largest move 1 (Gemini 4 Neon (medium), GPT-6.2 Sol (low)).
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $31.35 to $4,882.39; 8 rows move; largest move 2 (GPT-6.2 Astra (high), GPT-6.2 Sol (low)).

- **Basket readiness (E22):** priced leaves cover 61% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: Coding Agent Index, ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 6 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 78% priced quality weight; basket/matched cost-order reversals with separated intervals: 0; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 15 frontier and near-frontier references move API no rank changes (value points per cost doubling 2.79 vs 2.79 frozen); Plan no rank changes (value points per cost doubling 4.88 vs 4.88 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 48.5 over 15 configurations; cheapest at or above it on the API main workload: not unique; possibly GPT-6.2 Sol (medium), GPT-6.2 Sol (low) (compares 8 configurations that can qualify).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (4 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 27.5 / 27.2 / 44.2 against 48.5 / 29.4 / 60.6 frozen; anchors rebuilt from its 4 references move API 4 rows move; largest move 1 (Gemini 4 Neon (xhigh), GPT-6.2 Astra (high), GPT-6.2 Sol (high), GPT-6.2 Sol (low)) (value points per cost doubling 3.01 vs 2.79 frozen); Plan anchors unavailable: fewer than 2 measured references (O157).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 48.5: 8 of 15; quality 29.4: 12 of 15; quality 60.6: 5 of 15; the current population would freeze 48.5 / 29.4 / 60.6; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag.
- **Token mix (E208):** 6 selected routes: mix not reported: the measurement publishes no token-category shares; 9 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 48.5: 8 can qualify, 7 confirmed; possibly cheapest GPT-6.2 Sol (medium), GPT-6.2 Sol (low); quality 29.4: 12 can qualify, 11 confirmed; possibly cheapest GPT-6.1 Terra (medium), GPT-6 Luna (xhigh); quality 60.6: 5 can qualify, 4 confirmed; possibly cheapest GPT-6.2 Astra (medium), GPT-6.2 Sol (high).
- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 48.5, with the mean score their missing leaves would need: GPT-6.2 Sol (low) (no missing leaf; reporting precision only).
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 48.5: 8 → 8; quality 29.4: 12 → 12; quality 60.6: 5 → 5; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 15; Bug Hunt: Codex CLI 11, Antigravity CLI 3, Claude Code 1; AI Coding Daily: Codex CLI 11, Antigravity 3, Claude Code 1.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** GPT-6.2 Astra (high) (6 blocked of 966 attempts); GPT-6.2 Astra (medium) (6 blocked of 966 attempts); GPT-6.2 Sol (high) (14 blocked of 966 attempts); GPT-6.2 Sol (medium) (13 blocked of 966 attempts); GPT-6.2 Sol (low) (6 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| AA-Briefcase | no rank changes | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) | 2.82 |
| GDP.pdf | 2 rows move; largest move 1 (Gemini 4 Neon (xhigh), GPT-6.2 Sol (low)) | 2 rows move; largest move 1 (Gemini 4 Neon (medium), GPT-6.2 Astra (high)) | 2.78 |
| AutomationBench-AA | 2 rows move; largest move 1 (Gemini 4 Neon (xhigh), GPT-6.2 Sol (low)) | 4 rows move; largest move 1 (Gemini 4 Neon (medium), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.2 Astra (high)) | 2.74 |
| Terminal-Bench 4.1 (AA Index run) | no rank changes | 4 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low)) | 2.78 |
| FrontierCode 2.0 | no rank changes | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) | 2.83 |
| Terminal-Bench-Science | no rank changes | 4 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low)) | 2.81 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 79% | evaluated | no rank changes | 10 rows move; largest move 2 (GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low)) |
| leave-out:terminalBench | 83% | evaluated | 7 rows move; largest move 2 (GPT-6.2 Sol (low)) | 5 rows move; largest move 2 (GPT-6.2 Astra (high)) |
| leave-out:bugHunt | 88% | evaluated | 8 rows move; largest move 4 (Gemini 4 Neon (xhigh)) | 9 rows move; largest move 4 (GPT-6.2 Astra (high)) |
| leave-out:aiCodingDaily | 90% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (medium), GPT-6.2 Sol (low)) | 5 rows move; largest move 3 (GPT-6.2 Sol (low)) |
| leave-out:gdpPdf | 93% | evaluated | no rank changes | 6 rows move; largest move 2 (GPT-6.2 Astra (high), GPT-6.2 Sol (low)) |
| leave-out:automationBench | 87% | evaluated | 3 rows move; largest move 2 (Claude Haiku 5.5 (medium)) | 9 rows move; largest move 2 (Claude Haiku 5.5 (medium), Gemini 4 Neon (medium), GPT-6.2 Astra (high)) |
| leave-out:omniscience | 90% | evaluated | no rank changes | 6 rows move; largest move 1 (Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Sol (low)) |
| leave-out:hle | 97% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (xhigh), GPT-6.2 Sol (low)) | 2 rows move; largest move 1 (Gemini 4 Neon (medium), GPT-6.2 Astra (high)) |
| leave-out:tbScience | 97% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (xhigh), GPT-6.2 Sol (low)) | no rank changes |
| leave-out:critpt | 97% | evaluated | no rank changes | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) |
| leave-source-out:Artificial Analysis | 22% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | no rank changes | 5 rows move; largest move 2 (Gemini 4 Neon (medium)) |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | no rank changes |
| api | alternative workload, recalibrated anchors | no rank changes |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 4 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low)) |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 4 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low)) |

### AI Coding Daily ranking: release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no basis exceeds the clipping allowance |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: cost term offsetting (-73% of value variance); Plan: cost term offsetting (-90% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 9 of 15 plan rows carry a possibly-superseded or expired route: claude-haiku-5-5-medium@claude-pro, gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500 |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 8 of 15 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | fired | ranked at the published cost; compete in interval outputs and the scenario labels' BlockerSafe test over [C, factor × C] ([C, ∞) without a stated factor, O98) without a label (scenario frequencies draw them at the published cost, O114), and leave the anchor population at the next freeze: claude-haiku-5-5-medium (up to 5×) |
| valuation-basis gate (E170) | passed | every ranked row is compatible as captured or after evidenced revaluation |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), the three-stage all-provider plan search (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | not evaluated: no cross-release replay bridge is built (E177) |
| ranking coverage (O166) | fired | ranks 15 of 31 cohort configurations (48%) against 16 of 31 (52%) at v3.9.0; ranks a smaller share of its cohort than the previous release (O166; informational, no hold) |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: gpt-6.2-astra-xhigh, gpt-6.2-astra, claude-fable-5-2, gemini-4-carbon, gpt-6.2-sol, gpt-6.2-sol-xhigh, claude-fable-5-2-xhigh, claude-fable-5-2-high, claude-opus-5-5, gpt-6.1-sol, gpt-6.1-sol-medium, claude-haiku-5-5, claude-haiku-5-5-low, gpt-6-luna-low, muse-ember, muse-ember-xhigh |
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
| GPT-6.2 Astra (high) | $763.72 | — | $254.07 | $135.62 | $444.40 | $164.96 | $406.34 | $363.40 | $1,768.79 | none |
| GPT-6.2 Astra (xhigh) | $1,029.73 | — | $322.35 | $140.48 | $498.64 | $190.13 | $494.77 | $438.73 | $2,085.11 | none |
| Gemini 4 Neon (medium) | — | — | $197.27 | $37.15 | $395.07 | $192.99 | $319.95 | $344.82 | $1,487.26 | none |
| GPT-6.2 Sol (low) | $104.73 | — | $16.44 | $33.12 | $86.12 | $23.10 | $29.51 | $28.58 | $216.88 | none |
| GPT-6.2 Astra (medium) | $387.12 | — | $114.89 | $132.97 | $374.55 | $115.82 | $252.28 | $395.04 | $1,385.56 | none |
| GPT-6.1 Sol (max) | $485.12 | — | $210.45 | $41.99 | $195.01 | $120.30 | $149.21 | $233.73 | $950.68 | none |
| Gemini 4 Neon (xhigh) | $2,209.03 | — | $608.91 | $87.50 | $952.12 | $441.97 | $1,141.55 | $1,286.94 | $4,519.00 | none |
| GPT-6.1 Sol (medium) | — | — | $42.26 | $33.75 | $128.97 | $40.51 | $54.21 | $61.02 | $360.71 | none |
| Claude Fable 5.2 (high) | $2,417.20 | — | $1,409.28 | $164.43 | $1,111.12 | $888.94 | $1,271.86 | $1,699.67 | $6,545.30 | none |
| GPT-6.2 Astra (max) | $1,647.65 | — | $499.50 | $167.16 | $623.10 | $307.43 | $774.27 | $684.29 | $3,055.74 | none |
| GPT-6.1 Terra (high) | — | — | $25.08 | $17.12 | $71.06 | $28.88 | $51.72 | $43.06 | $236.92 | none |
| GPT-6.1 Terra (xhigh) | — | — | $36.93 | $18.23 | $83.83 | $43.36 | $75.27 | $72.80 | $330.42 | none |
| GPT-6.1 Terra (medium) | — | — | $16.72 | $16.67 | $62.86 | $18.19 | $33.99 | $26.48 | $174.91 | none |
| Claude Haiku 5.5 (xhigh) | — | — | $33.29 | $2.73 | $18.14 | $30.38 | $33.84 | $45.64 | $164.01 | none |
| Claude Opus 5.5 (max) | $4,061.44 | $146.00 | $1,915.18 | $155.23 | $938.69 | $865.21 | $1,776.08 | $1,397.97 | $7,048.37 | none |
| Claude Fable 5.2 (xhigh) | $4,981.11 | — | $2,599.26 | $184.92 | $1,494.06 | $1,373.60 | $2,826.64 | $2,195.65 | $10,674.12 | none |
| Claude Fable 5.2 (max) | $14,240.29 | — | $5,400.99 | $251.79 | $2,922.55 | $2,084.92 | $5,725.38 | $3,164.41 | $19,550.04 | none |
| GPT-6 Luna (xhigh) | — | — | $7.51 | $2.07 | $15.31 | $13.08 | $14.56 | $23.85 | $76.38 | none |
| GPT-6 Luna (high) | — | — | $5.66 | $1.88 | $13.63 | $7.95 | $11.15 | $16.58 | $56.84 | none |
| Claude Haiku 5.5 (medium) | — | — | $12.10 | $2.06 | $12.57 | $12.79 | $10.06 | $17.21 | $66.79 | none |
| GPT-6 Luna (medium) | — | — | $3.01 | $1.74 | $10.89 | $4.72 | $6.97 | $9.18 | $36.52 | none |
| Claude Haiku 5.5 (low) | — | — | $4.30 | $1.93 | $10.04 | $7.82 | $5.13 | $7.57 | $36.79 | none |
| GPT-6 Luna (low) | — | — | $0.55 | $1.66 | $3.86 | $0.36 | $0.97 | $0.54 | $7.95 | none |
| Gemini 4 Carbon (high) | $3,139.52 | — | $742.68 | $84.70 | $1,241.41 | $663.50 | $1,586.41 | $1,398.17 | $5,716.87 | none |

### Valuation basis

Valuation-basis gate (E170): 26 compatible as captured, 3 valuation basis unverified (flagged: Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), Claude Fable 5.2 (high)). AA's Index category costs reconcile exactly with the prices AA displays for each configuration at capture, so its applied prices are the prices in force at the release cutoff. Token metering (E176): 29 not published per configuration; AA values cached input at live measurements of each model's typical cache-hit rate. Source intervals (E174): terminalBench: captured, level 95% (tbench.ai: "The whiskers span the 95% confidence interval").

## Plan route selection

The Plan amount is the selected multiple times the cash paid for the fee period (E166), typed by what the measurement establishes; it is not capacity unless it says so. The multiple values only the measured workload's API-equivalent consumption; other plan features are not valued.

| Configuration | Selected route | Plan amount | Basket runs per fee period | Identification | Plan cost (USD per basket run) | Flags | Selection reason |
|---|---|---|---|---|---:|---|---|
| GPT-6.2 Sol (medium) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.62 per month | unidentified | $32.15 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Sol (high) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.48 per month | unidentified | $41.39 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Sol (xhigh) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.42 per month | unidentified | $47.38 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Sol (max) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.30 per month | unidentified | $67.29 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| Gemini 4 Neon (high) | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | $558 per month: observed eligible consumption (capacity not established) | 0.20 per month | unidentified | $97.72 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| GPT-6.2 Astra (high) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 3.05 per month | unidentified | $164.20 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | most favorable plan (O219): the plan whose selected route gives the lowest Plan cost |
| GPT-6.2 Astra (xhigh) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 2.58 per month | unidentified | $193.57 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | most favorable plan (O219): the plan whose selected route gives the lowest Plan cost |
| Gemini 4 Neon (medium) | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | $558 per month: observed eligible consumption (capacity not established) | 0.38 per month | unidentified | $53.25 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| GPT-6.2 Sol (low) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 1.08 per month | unidentified | $18.51 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Astra (medium) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 3.89 per month | unidentified | $128.63 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | most favorable plan (O219): the plan whose selected route gives the lowest Plan cost |
| GPT-6.1 Sol (max) | ChatGPT Pro 500 $500 · GPT-6.1 Sol (10.772×, measured) | $5,386 per month: measured-workload capacity | 5.67 per month | unidentified | $88.25 | workload-unmatched; possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Gemini 4 Neon (xhigh) | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | $558 per month: observed eligible consumption (capacity not established) | 0.12 per month | unidentified | $161.79 | workload-unmatched; valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| GPT-6.1 Sol (medium) | ChatGPT Pro 500 $500 · same-model measurement, another effort (O88, O90) (10.772×, measured) | $5,386 per month: API-equivalent consumption measured on the same model at another effort (O88, O90) from chatgpt-pro500-gpt61sol-semianalysis | 14.93 per month | unidentified | $33.49 | workload-unmatched; same-model measurement from another effort (O88, O90); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Fable 5.2 (high) | Claude Max 5x $100 · common Claude assumption (57.25×, assumption) | $5,725 per month: assumed API-equivalent consumption (owner-named transfer) from claude-max5x-opus55-semianalysis | 0.87 per month | unidentified | $114.33 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.2 Astra (max) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 1.76 per month | unidentified | $283.67 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | most favorable plan (O219): the plan whose selected route gives the lowest Plan cost |
| GPT-6.1 Terra (high) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 22.73 per month | unidentified | $21.99 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Terra (xhigh) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 16.30 per month | unidentified | $30.67 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Terra (medium) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 30.79 per month | unidentified | $16.24 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Haiku 5.5 (xhigh) | Claude Pro $20 · common Claude assumption (58.9×, assumption) | $1,178 per month: assumed API-equivalent consumption (owner-named transfer) from claude-pro-opus55-semianalysis | 7.18 per month | unidentified | $2.78 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Opus 5.5 (max) | Claude Pro $20 · Opus 5.5 (58.9×, measured) | $1,178 per month: measured-workload capacity | 0.17 per month | unidentified | $119.67 | workload-unmatched; possibly-superseded; valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Fable 5.2 (xhigh) | Claude Max 5x $100 · common Claude assumption (57.25×, assumption) | $5,725 per month: assumed API-equivalent consumption (owner-named transfer) from claude-max5x-opus55-semianalysis | 0.54 per month | unidentified | $186.45 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Fable 5.2 (max) | Claude Max 5x $100 · common Claude assumption (57.25×, assumption) | $5,725 per month: assumed API-equivalent consumption (owner-named transfer) from claude-max5x-opus55-semianalysis | 0.29 per month | unidentified | $341.49 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (xhigh) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 70.52 per month | unidentified | $7.09 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (high) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 94.75 per month | unidentified | $5.28 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Haiku 5.5 (medium) | Claude Pro $20 · common Claude assumption (58.9×, assumption) | $1,178 per month: assumed API-equivalent consumption (owner-named transfer) from claude-pro-opus55-semianalysis | 17.64 per month | unidentified | $1.13 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (medium) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 147.47 per month | unidentified | $3.39 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Haiku 5.5 (low) | Claude Pro $20 · common Claude assumption (58.9×, assumption) | $1,178 per month: assumed API-equivalent consumption (owner-named transfer) from claude-pro-opus55-semianalysis | 32.02 per month | unidentified | $0.62 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (low) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 677.72 per month | unidentified | $0.74 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Gemini 4 Carbon (high) | — | — | — | — | — | — | no eligible route |

### Route alternatives

Every admissible route-measurement pair in comparator order (E171) and the comparator's pick with the selected pair removed (E179). A larger displayed multiple is arithmetic on the measured workload, never a claim that the route is cheaper on the scored workload. Workday-feasible multiple (E15), for the 28 routed rows: not evaluated: no evidenced quota schema for this route.

| Configuration | Admissible pairs | Unidentified | Pairs (multiple, status) | Leave-selected-out choice |
|---|---:|---:|---|---|
| GPT-6.2 Sol (medium) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-medium-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-medium-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-medium-common-gpt-assumption (10.772×, value 57.02) |
| GPT-6.2 Sol (high) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-high-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-high-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-high-common-gpt-assumption (10.772×, value 56.70) |
| GPT-6.2 Sol (xhigh) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-xhigh-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-xhigh-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-xhigh-common-gpt-assumption (10.772×, value 55.83) |
| GPT-6.2 Sol (max) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-common-gpt-assumption (10.772×, value 55.48) |
| Gemini 4 Neon (high) | 1 | 1 | google-ai-pro-gemini-4-neon-user-reports#m1 (27.9304×, selected) | none: the configuration would leave the Plan ranking (O224) |
| GPT-6.2 Astra (high) | 5 | 5 | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, not selected by the comparator); chatgpt-pro500-gpt-6.2-astra-high-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-high-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, value 51.83) |
| GPT-6.2 Astra (xhigh) | 5 | 5 | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, not selected by the comparator); chatgpt-pro500-gpt-6.2-astra-xhigh-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-xhigh-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, value 51.45) |
| Gemini 4 Neon (medium) | 1 | 1 | google-ai-pro-gemini-4-neon-user-reports#m1 (27.9304×, selected) | none: the configuration would leave the Plan ranking (O224) |
| GPT-6.2 Sol (low) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-low-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-low-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-low-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-low-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-low-common-gpt-assumption (10.772×, value 52.00) |
| GPT-6.2 Astra (medium) | 5 | 5 | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, not selected by the comparator); chatgpt-pro500-gpt-6.2-astra-medium-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-medium-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, value 50.38) |
| GPT-6.1 Sol (max) | 4 | 4 | chatgpt-pro500-gpt61sol-semianalysis (10.772×, selected); chatgpt-plus-gpt61sol-semianalysis (10.55×, not selected by the comparator); chatgpt-pro100-gpt61sol-semianalysis (10.55×, not selected by the comparator); chatgpt-pro200-gpt61sol-semianalysis (10.42×, not selected by the comparator) | chatgpt-plus-gpt61sol-semianalysis (10.55×, value 51.98) |
| Gemini 4 Neon (xhigh) | 1 | 1 | google-ai-pro-gemini-4-neon-user-reports#m1 (27.9304×, selected) | none: the configuration would leave the Plan ranking (O224) |
| GPT-6.1 Sol (medium) | 4 | 4 | chatgpt-pro500-gpt-6.1-sol-medium-common-gpt-assumption (10.772×, selected); chatgpt-plus-gpt-6.1-sol-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro100-gpt-6.1-sol-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-sol-medium-common-gpt-assumption (10.42×, not selected by the comparator) | chatgpt-plus-gpt-6.1-sol-medium-common-gpt-assumption (10.55×, value 50.84) |
| Claude Fable 5.2 (high) | 2 | 2 | claude-max5x-claude-fable-5-2-high-common-opus55-assumption (57.25×, selected); claude-max20x-claude-fable-5-2-high-common-opus55-assumption (54.2148×, not selected by the comparator) | claude-max20x-claude-fable-5-2-high-common-opus55-assumption (54.2148×, value 49.77) |
| GPT-6.2 Astra (max) | 5 | 5 | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, not selected by the comparator); chatgpt-pro500-gpt-6.2-astra-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.2-astra-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-astra-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-astra-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-plus-gpt-6.2-astra-user-reports#m1 (8.19103×, value 48.51) |
| GPT-6.1 Terra (high) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-high-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-high-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-high-common-gpt-assumption (10.55×, value 48.85) |
| GPT-6.1 Terra (xhigh) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-xhigh-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-xhigh-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-xhigh-common-gpt-assumption (10.55×, value 48.37) |
| GPT-6.1 Terra (medium) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-medium-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-medium-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-medium-common-gpt-assumption (10.55×, value 48.09) |
| Claude Haiku 5.5 (xhigh) | 4 | 4 | claude-pro-claude-haiku-5-5-common-opus55-assumption (58.9×, selected); claude-max5x-claude-haiku-5-5-common-opus55-assumption (57.25×, not selected by the comparator); claude-max20x-claude-haiku-5-5-common-opus55-assumption (54.2148×, not selected by the comparator); opencode-go-claude-haiku-5-5-dollar-limit (1.5×, not selected by the comparator) | claude-max5x-claude-haiku-5-5-common-opus55-assumption (57.25×, value 47.86) |
| Claude Opus 5.5 (max) | 4 | 4 | claude-pro-opus55-semianalysis (58.9×, selected); claude-max20x-opus55-semianalysis (58.63×, not selected by the comparator); claude-max5x-opus55-semianalysis (57.25×, not selected by the comparator); claude-max20x-opus55-user-reports#m1 (54.2148×, not selected by the comparator) | claude-max5x-opus55-semianalysis (57.25×, value 47.24) |
| Claude Fable 5.2 (xhigh) | 2 | 2 | claude-max5x-claude-fable-5-2-xhigh-common-opus55-assumption (57.25×, selected); claude-max20x-claude-fable-5-2-xhigh-common-opus55-assumption (54.2148×, not selected by the comparator) | claude-max20x-claude-fable-5-2-xhigh-common-opus55-assumption (54.2148×, value 47.06) |
| Claude Fable 5.2 (max) | 2 | 2 | claude-max5x-claude-fable-5-2-common-opus55-assumption (57.25×, selected); claude-max20x-claude-fable-5-2-common-opus55-assumption (54.2148×, not selected by the comparator) | claude-max20x-claude-fable-5-2-common-opus55-assumption (54.2148×, value 45.93) |
| GPT-6 Luna (xhigh) | 5 | 5 | chatgpt-pro500-gpt-6-luna-xhigh-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-xhigh-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-xhigh-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-xhigh-common-gpt-assumption (10.55×, value 42.27) |
| GPT-6 Luna (high) | 5 | 5 | chatgpt-pro500-gpt-6-luna-high-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-high-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-high-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-high-common-gpt-assumption (10.55×, value 40.90) |
| Claude Haiku 5.5 (medium) | 4 | 4 | claude-pro-claude-haiku-5-5-medium-common-opus55-assumption (58.9×, selected); claude-max5x-claude-haiku-5-5-medium-common-opus55-assumption (57.25×, not selected by the comparator); claude-max20x-claude-haiku-5-5-medium-common-opus55-assumption (54.2148×, not selected by the comparator); opencode-go-claude-haiku-5-5-medium-dollar-limit (1.5×, not selected by the comparator) | claude-max5x-claude-haiku-5-5-medium-common-opus55-assumption (57.25×, value 40.47) |
| GPT-6 Luna (medium) | 5 | 5 | chatgpt-pro500-gpt-6-luna-medium-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-medium-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-medium-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-medium-common-gpt-assumption (10.55×, value 37.17) |
| Claude Haiku 5.5 (low) | 4 | 4 | claude-pro-claude-haiku-5-5-low-common-opus55-assumption (58.9×, selected); claude-max5x-claude-haiku-5-5-low-common-opus55-assumption (57.25×, not selected by the comparator); claude-max20x-claude-haiku-5-5-low-common-opus55-assumption (54.2148×, not selected by the comparator); opencode-go-claude-haiku-5-5-low-dollar-limit (1.5×, not selected by the comparator) | claude-max5x-claude-haiku-5-5-low-common-opus55-assumption (57.25×, value 37.07) |
| GPT-6 Luna (low) | 5 | 5 | chatgpt-pro500-gpt-6-luna-low-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-low-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-low-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-low-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-low-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-low-common-gpt-assumption (10.55×, value 31.70) |

### Route brackets (O144, O146)

A plan meter counts tokens (O126), so a multiple measured on one model or effort is worth the target's price per metered token over the donor's: a Claude transfer (O144) is bracketed by the two models' list prices over the registry's shared token mix, and a same-model cross-effort route (O146) by the two configurations' own Intelligence Index token mixes. Each row is rescored at M × min(1, r) and M × max(1, r) with every other row at its displayed value. ChatGPT transfers are not bracketed (Codex credits are priced per model at API parity, O144). Scores and ranks are unchanged.

7 rows bracketed; 7 change Plan rank within their bracket.

| Plan row | Rule | Price ratio r | Multiple range | Plan value range | Plan rank range |
|---|---|---:|---|---|---|
| Claude Fable 5.2 (max) on claude-max-5x | O144 | 1.750 | 57.25–100.20 | 45.93–49.48 | 15–22 |
| Claude Fable 5.2 (xhigh) on claude-max-5x | O144 | 1.750 | 57.25–100.20 | 47.44–51.38 | 13–21 |
| Claude Fable 5.2 (high) on claude-max-5x | O144 | 1.750 | 57.25–100.20 | 50.15–54.09 | 6–14 |
| GPT-6.1 Sol (medium) on chatgpt-pro-500 | O146 | 0.711 | 7.66–10.77 | 48.59–50.99 | 13–16 |
| Claude Haiku 5.5 (xhigh) on claude-pro | O144 | 0.031 | 1.84–58.90 | 31.93–47.86 | 19–27 |
| Claude Haiku 5.5 (medium) on claude-pro | O144 | 0.031 | 1.84–58.90 | 30.86–40.47 | 25–28 |
| Claude Haiku 5.5 (low) on claude-pro | O144 | 0.031 | 1.84–58.90 | 31.65–37.07 | 27–28 |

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
| GPT-6.2 Sol (medium) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $32.15 | 57.61 | 1 |
| GPT-6.2 Sol (high) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $41.39 | 57.29 | 2 |
| GPT-6.2 Sol (xhigh) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $47.38 | 56.42 | 3 |
| GPT-6.2 Sol (max) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $67.29 | 56.07 | 4 |
| Gemini 4 Neon (high) | measured, target-workload unmatched | google-ai-pro-gemini-4-neon-user-reports#m1 | $97.72 | 54.42 | 5 |
| Gemini 4 Neon (medium) | measured, target-workload unmatched | google-ai-pro-gemini-4-neon-user-reports#m1 | $53.25 | 52.98 | 6 |
| GPT-6.2 Sol (low) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $18.51 | 52.59 | 7 |
| GPT-6.1 Sol (max) | measured, target-workload unmatched | chatgpt-pro500-gpt61sol-semianalysis | $88.25 | 52.12 | 8 |
| Gemini 4 Neon (xhigh) | measured, target-workload unmatched | google-ai-pro-gemini-4-neon-user-reports#m1 | $161.79 | 51.97 | 9 |
| GPT-6.2 Astra (high) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-astra-user-reports#m1 | $215.94 | 51.83 | 10 |
| GPT-6.2 Astra (xhigh) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-astra-user-reports#m1 | $254.56 | 51.45 | 11 |
| GPT-6.1 Sol (medium) | measured, target-workload unmatched; measured at another effort (O88, O90) | chatgpt-pro500-gpt-6.1-sol-medium-common-gpt-assumption | $33.49 | 50.99 | 12 |
| GPT-6.2 Astra (medium) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-astra-user-reports#m1 | $169.16 | 50.38 | 13 |
| GPT-6.2 Astra (max) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-astra-user-reports#m1 | $373.06 | 48.51 | 14 |
| Claude Opus 5.5 (max) | measured, target-workload unmatched | claude-pro-opus55-semianalysis | $119.67 | 47.44 | 15 |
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
| Gemini 4 Carbon (high) | no measured route | — | — | — | — |

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `9c122a3ecb672aae`: measured anchors $9.26 to $746.12 from Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6.1 Sol (max), GPT-6.1 Sol (medium), GPT-6.2 Astra (max), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh); anchor ratio 80.6 against the official 35.0. Official Plan anchors are set by GPT-6.2 Sol (low) on ChatGPT Plus (concordant reports) at the low end and Gemini 4 Neon (xhigh) on Google AI Pro (concordant reports) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| Claude Opus 5.5 (max) | 47.44 | 50.87 | 0 |
| GPT-6.1 Sol (max) | 52.12 | 55.14 | 2 |
| GPT-6.1 Sol (medium) ‡ | 50.99 | 52.71 | 1 |
| GPT-6.2 Astra (high) | 51.83 | 56.04 | -4 |
| GPT-6.2 Astra (max) | 48.51 | 52.45 | 0 |
| GPT-6.2 Astra (medium) | 50.38 | 54.27 | -2 |
| GPT-6.2 Astra (xhigh) | 51.45 | 55.89 | -4 |
| GPT-6.2 Sol (high) | 57.29 | 59.30 | -1 |
| GPT-6.2 Sol (low) | 52.59 | 53.52 | 5 |
| GPT-6.2 Sol (max) | 56.07 | 58.73 | -1 |
| GPT-6.2 Sol (medium) | 57.61 | 59.28 | 1 |
| GPT-6.2 Sol (xhigh) | 56.42 | 58.61 | 1 |
| Gemini 4 Neon (high) | 54.42 | 57.57 | 0 |
| Gemini 4 Neon (medium) | 52.98 | 55.32 | 3 |
| Gemini 4 Neon (xhigh) | 51.97 | 55.80 | -1 |

Pairwise reversals: Gemini 4 Neon (xhigh) and Gemini 4 Neon (medium); Gemini 4 Neon (xhigh) and GPT-6.1 Sol (max); Gemini 4 Neon (xhigh) and GPT-6.2 Astra (high); Gemini 4 Neon (xhigh) and GPT-6.2 Astra (xhigh); Gemini 4 Neon (xhigh) and GPT-6.2 Sol (low); Gemini 4 Neon (medium) and GPT-6.2 Astra (high); Gemini 4 Neon (medium) and GPT-6.2 Astra (xhigh); GPT-6.1 Sol (max) and GPT-6.2 Astra (high); GPT-6.1 Sol (max) and GPT-6.2 Astra (xhigh); GPT-6.1 Sol (max) and GPT-6.2 Sol (low); GPT-6.1 Sol (medium) and GPT-6.2 Astra (medium); GPT-6.2 Astra (high) and GPT-6.2 Sol (low); GPT-6.2 Astra (medium) and GPT-6.2 Sol (low); GPT-6.2 Astra (xhigh) and GPT-6.2 Sol (low); GPT-6.2 Sol (max) and GPT-6.2 Sol (xhigh); GPT-6.2 Sol (high) and GPT-6.2 Sol (medium). Largest value change: 4.44 points.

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
| Gemini 4 Carbon (high) | disproved | disproved | GPT-6.2 Astra (xhigh) | GPT-6.2 Astra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (high), Gemini 4 Neon (high), Gemini 4 Neon (xhigh), GPT-6.2 Astra (medium), GPT-6.2 Sol (max) |
| GPT-6.2 Sol (max) | certified | certified | — | — |
| GPT-6.2 Sol (xhigh) | certified | certified | — | — |
| GPT-6.2 Sol (high) | certified | certified | — | — |
| Gemini 4 Neon (medium) | disproved | disproved | GPT-6.2 Astra (medium) | GPT-6.2 Astra (medium), GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.1 Sol (max) |
| GPT-6.2 Sol (medium) | certified | certified | — | — |
| Claude Opus 5.5 (max) | disproved | disproved | GPT-6.2 Astra (xhigh) | GPT-6.2 Astra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (high), Gemini 4 Neon (high), Gemini 4 Neon (xhigh), GPT-6.2 Astra (medium), Gemini 4 Carbon (high), GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), Claude Fable 5.2 (high), GPT-6.2 Sol (medium), GPT-6.1 Sol (max) |
| GPT-6.1 Sol (max) | disproved | disproved | GPT-6.2 Sol (max) | GPT-6.2 Sol (max) |
| GPT-6.1 Sol (medium) | certified | certified | — | — |
| GPT-6.1 Terra (xhigh) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low) |
| GPT-6.2 Sol (low) | certified | certified | — | — |
| GPT-6.1 Terra (high) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low) |
| GPT-6.1 Terra (medium) | certified | certified | — | — |
| GPT-6 Luna (xhigh) | certified | certified | — | — |
| GPT-6 Luna (high) | certified | certified | — | — |
| GPT-6 Luna (low) | certified | certified | — | — |
| GPT-6 Luna (medium) | certified | certified | — | — | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (medium) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (xhigh) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (high) (14 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (xhigh) (22 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.58 on 29 configurations, uncertain agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

**API basis, main workload: cheapest at or above quality 55.2** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 11 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 12 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (xhigh) | 11.2 | certified | certified | disproved |
| GPT-6.2 Astra (max) | 9.5 | certified | certified | disproved |
| GPT-6.2 Astra (high) | 10.1 | certified | certified | disproved |
| Gemini 4 Neon (high) | 6.2 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 7.6 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 5.9 | certified | certified | disproved |
| Gemini 4 Carbon (high) | 3.8 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 4.9 | certified | certified | disproved |
| GPT-6.2 Sol (xhigh) | 2.0 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 1.9 | certified | certified | certified |
| Gemini 4 Neon (medium) | -1.4 | disproved | disproved | disproved |
| GPT-6.2 Sol (medium) | 0.0 | disproved | certified | certified |
| Claude Opus 5.5 (max) | -1.2 | disproved | disproved | disproved |
| GPT-6.1 Sol (max) | 2.2 | certified | certified | disproved |
| GPT-6.1 Sol (medium) | -8.4 | disproved | disproved | disproved |
| GPT-6.1 Terra (xhigh) | -12.6 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -11.9 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -15.1 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -18.9 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -32.1 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -34.0 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -46.2 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -38.9 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 36.3** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 18 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.1 Terra (medium): GPT-6.1 Terra (low).

Bar comparison: compares 19 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (xhigh) | 30.1 | certified | certified | disproved |
| GPT-6.2 Astra (max) | 28.4 | certified | certified | disproved |
| GPT-6.2 Astra (high) | 29.1 | certified | certified | disproved |
| Gemini 4 Neon (high) | 25.1 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 26.5 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 24.8 | certified | certified | disproved |
| Gemini 4 Carbon (high) | 22.7 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 23.8 | certified | certified | disproved |
| GPT-6.2 Sol (xhigh) | 21.0 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 20.8 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 17.5 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 18.9 | certified | certified | disproved |
| Claude Opus 5.5 (max) | 17.7 | certified | certified | disproved |
| GPT-6.1 Sol (max) | 21.1 | certified | certified | disproved |
| GPT-6.1 Sol (medium) | 10.5 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | 6.3 | certified | certified | disproved |
| GPT-6.2 Sol (low) | 7.0 | certified | certified | certified |
| GPT-6.1 Terra (high) | 3.9 | certified | certified | disproved |
| GPT-6.1 Terra (medium) | 0.0 | disproved | certified | certified |
| GPT-6 Luna (xhigh) | -13.2 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -15.1 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -27.3 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -20.0 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 60.0** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 6 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.2 Astra (medium): GPT-6.2 Astra (low).

Bar comparison: compares 7 configurations that can qualify and 1 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| GPT-6.2 Astra (xhigh) | 6.3 | certified | certified | disproved |
| GPT-6.2 Astra (max) | 4.6 | certified | certified | disproved |
| GPT-6.2 Astra (high) | 5.3 | certified | certified | disproved |
| Gemini 4 Neon (high) | 1.3 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 2.8 | certified | certified | disproved |
| GPT-6.2 Astra (medium) | 1.0 | certified | certified | certified |
| Gemini 4 Carbon (high) | -1.1 | disproved | disproved | disproved |
| GPT-6.2 Sol (max) | 0.0 | disproved | certified | certified |
| GPT-6.2 Sol (xhigh) | -2.8 | disproved | disproved | disproved |
| GPT-6.2 Sol (high) | -2.9 | disproved | disproved | disproved |
| Gemini 4 Neon (medium) | -6.3 | disproved | disproved | disproved |
| GPT-6.2 Sol (medium) | -4.9 | disproved | disproved | disproved |
| Claude Opus 5.5 (max) | -6.1 | disproved | disproved | disproved |
| GPT-6.1 Sol (max) | -2.7 | disproved | disproved | disproved |
| GPT-6.1 Sol (medium) | -13.3 | disproved | disproved | disproved |
| GPT-6.1 Terra (xhigh) | -17.4 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -16.7 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -19.9 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -23.8 | disproved | disproved | disproved |
| GPT-6 Luna (xhigh) | -37.0 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -38.8 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -51.1 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -43.8 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

## Scenario shares

The scenario panel is the 29 rows scored on the main workload (E96, E266).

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
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.2% |
| GPT-6.1 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (high) | 0.0% | 0.0% | 4.8% | 0.0% | 0.0% | 32.2% | 31.9% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.5% | 3.6% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.9% | 2.6% |
| GPT-6.2 Astra (xhigh) | 100.0% | 100.0% | 95.2% | 100.0% | 100.0% | 44.5% | 45.3% |
| GPT-6.2 Sol (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.5% | 3.4% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.0% | 9.2% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.4% | 1.4% |
| GPT-6.2 Sol (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.6% | 2.4% |
| Gemini 4 Carbon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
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
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.6% | 2.3% |
| GPT-6.1 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 76.7% | 77.5% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 23.5% | 23.6% |
| GPT-6.2 Astra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 18.6% | 18.4% |
| GPT-6.2 Astra (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 83.2% | 84.5% |
| GPT-6.2 Sol (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 23.0% | 22.3% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 99.8% | 100.0% | 100.0% | 41.4% | 41.2% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 11.7% | 11.3% |
| GPT-6.2 Sol (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 17.3% | 16.7% |
| Gemini 4 Carbon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.4% | 1.4% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 0.6% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.5% | 0.4% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Haiku 5.5 (low) | 0.0% | 0.0% | 44.1% | 0.0% | 0.0% | 46.4% | 45.5% |
| Claude Haiku 5.5 (medium) | 0.0% | 0.0% | 25.4% | 0.0% | 0.0% | 36.2% | 36.9% |
| Claude Haiku 5.5 (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Claude Opus 5.5 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.8% | 99.8% |
| GPT-6 Luna (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (xhigh) | 100.0% | 100.0% | 99.9% | 100.0% | 100.0% | 79.1% | 79.0% |
| GPT-6.1 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 11.3% | 10.9% |
| GPT-6.1 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 87.4% | 87.1% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.7% | 0.0% | 0.0% | 10.1% | 9.8% |
| GPT-6.1 Terra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.4% | 99.5% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 30.2% | 0.0% | 0.0% | 36.8% | 37.7% |
| GPT-6.2 Astra (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 90.3% | 90.7% |
| GPT-6.2 Astra (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 19.7% | 19.3% |
| GPT-6.2 Astra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 58.6% | 59.2% |
| GPT-6.2 Astra (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 66.1% | 66.7% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 76.3% | 76.0% |
| GPT-6.2 Sol (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.8% | 99.7% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 75.2% | 75.3% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.9% | 99.9% |
| GPT-6.2 Sol (xhigh) | 100.0% | 100.0% | 69.3% | 100.0% | 100.0% | 46.2% | 46.4% |
| Gemini 4 Carbon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.1% | 1.1% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.5% | 3.3% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.01 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 1.37 (+0.00) |
| Claude Fable 5.2 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 0.96 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 1.39 (+0.00) |
| Claude Fable 5.2 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.01 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.35 (+0.00) | 1.35 (+0.00) |
| Claude Haiku 5.5 (low) | 0.00 (+0.00) | 0.00 (+0.00) | 0.93 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.87 (+0.00) | 0.86 (+0.00) |
| Claude Haiku 5.5 (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 0.85 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.00 (+0.00) | 0.99 (+0.00) |
| Claude Haiku 5.5 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 0.71 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.22 (+0.00) |
| Claude Opus 5.5 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 0.94 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.34 (+0.00) | 1.34 (+0.00) |
| GPT-6 Luna (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.03 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.89 (+0.00) | 0.90 (+0.00) |
| GPT-6 Luna (low) | 0.00 (+0.00) | 0.00 (+0.00) | 0.85 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.48 (+0.00) | 0.48 (+0.00) |
| GPT-6 Luna (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.06 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.73 (+0.00) | 0.73 (+0.00) |
| GPT-6 Luna (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 0.94 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.96 (+0.00) | 0.96 (+0.00) |
| GPT-6.1 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.08 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.48 (+0.00) | 1.47 (+0.00) |
| GPT-6.1 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 0.86 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 1.39 (+0.00) |
| GPT-6.1 Terra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.13 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.29 (+0.00) | 1.28 (+0.00) |
| GPT-6.1 Terra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 1.24 (+0.00) |
| GPT-6.1 Terra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 0.99 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 1.32 (+0.00) |
| GPT-6.2 Astra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.39 (+0.00) | 1.36 (+0.00) |
| GPT-6.2 Astra (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.43 (+0.00) | 1.42 (+0.00) |
| GPT-6.2 Astra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.03 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.50 (+0.00) | 1.47 (+0.00) |
| GPT-6.2 Astra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.39 (+0.00) | 1.37 (+0.00) |
| GPT-6.2 Sol (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.00 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.44 (+0.00) | 1.44 (+0.00) |
| GPT-6.2 Sol (low) | 0.00 (+0.00) | 0.00 (+0.00) | 0.81 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.33 (+0.00) | 1.34 (+0.00) |
| GPT-6.2 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.01 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 1.45 (+0.00) |
| GPT-6.2 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 0.86 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 1.46 (+0.00) |
| GPT-6.2 Sol (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 0.93 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.47 (+0.00) | 1.47 (+0.00) |
| Gemini 4 Carbon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.04 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 1.36 (+0.00) |
| Gemini 4 Neon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.01 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.42 (+0.00) | 1.41 (+0.00) |
| Gemini 4 Neon (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.01 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.39 (+0.00) | 1.39 (+0.00) |
| Gemini 4 Neon (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.09 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.43 (+0.00) | 1.41 (+0.00) |

Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings and O198 published dollar limits; E167): Claude Fable 5.2 (high) on Claude Max 5x, Claude Fable 5.2 (max) on Claude Max 5x, Claude Fable 5.2 (xhigh) on Claude Max 5x, Claude Haiku 5.5 (low) on Claude Pro, Claude Haiku 5.5 (medium) on Claude Pro, Claude Haiku 5.5 (xhigh) on Claude Pro, GPT-6 Luna (high) on ChatGPT Pro 500, GPT-6 Luna (low) on ChatGPT Pro 500, GPT-6 Luna (medium) on ChatGPT Pro 500, GPT-6 Luna (xhigh) on ChatGPT Pro 500, GPT-6.1 Terra (high) on ChatGPT Pro 500, GPT-6.1 Terra (medium) on ChatGPT Pro 500, GPT-6.1 Terra (xhigh) on ChatGPT Pro 500, GPT-6.2 Astra (high) on ChatGPT Pro 500, GPT-6.2 Astra (max) on ChatGPT Pro 500, GPT-6.2 Astra (medium) on ChatGPT Pro 500, GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 depend on an owner assumption and are unevaluable there (—), never reselected or replaced by API cost.

### Plan basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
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
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.0% | 0.0% | 7.3% | 0.0% | 0.0% | 33.0% | 32.0% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.0% | 10.0% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 92.7% | 100.0% | 100.0% | 42.6% | 43.8% |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 14.5% | 13.4% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.9% | 0.7% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Plan basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 0.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.5% | 0.5% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 82.9% | 83.0% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.9% | 0.8% |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.0% | 0.0% | 2.8% | 0.0% | 0.0% | 50.4% | 52.3% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 87.9% | 87.7% |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 100.0% | 100.0% | 97.2% | 100.0% | 100.0% | 63.4% | 62.3% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 12.0% | 11.7% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.6% | 1.5% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.2% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 5x | 0.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 100.0% | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 10.8% | 11.0% |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 75.9% | 75.8% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 73.9% | 75.6% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 100.0% | 100.0% | 69.6% | 100.0% | 100.0% | 46.2% | 45.7% |
| Gemini 4 Neon (high) on Google AI Pro | 100.0% | 100.0% | 99.4% | 100.0% | 100.0% | 63.2% | 62.6% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.1% | 2.3% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 62.9% | 63.5% |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 5x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 5x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 5x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (medium) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Haiku 5.5 (xhigh) on Claude Pro | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Opus 5.5 (max) on Claude Pro | 0.00 (+0.00) | 0.00 (+0.00) | 0.94 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.35 (+0.00) | 1.35 (+0.00) |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Sol (max) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 1.07 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 1.49 (+0.00) |
| GPT-6.1 Sol (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | 0.00 (+0.00) | 0.87 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 1.39 (+0.00) |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (max) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Astra (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.00 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.45 (+0.00) | 1.44 (+0.00) |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 0.82 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 1.35 (+0.00) |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.01 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.45 (+0.00) | 1.45 (+0.00) |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 0.86 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.45 (+0.00) | 1.45 (+0.00) |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 0.93 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.47 (+0.00) | 1.45 (+0.00) |
| Gemini 4 Neon (high) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.01 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.42 (+0.00) | 1.42 (+0.00) |
| Gemini 4 Neon (medium) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.02 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 1.37 (+0.00) |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.09 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.43 (+0.00) | 1.43 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 55.2 | GPT-6.2 Sol (high) | not scenario-supported | 49.2% to 50.2% | UU not met, UH not met, HU not met, HH not met | no |
| quality 55.2 | GPT-6.2 Sol (medium) | not scenario-supported | 49.3% to 50.4% | UU not met, UH not met, HU not met, HH not met | no |
| quality 36.3 | GPT-6.2 Sol (low) | not scenario-supported | 48.9% to 50.1% | UU not met, UH not met, HU not met, HH not met | no |
| quality 36.3 | GPT-6.1 Terra (medium) | not scenario-supported | 49.9% to 50.8% | UU not met, UH not met, HU not met, HH not met | no |
| quality 60.0 | GPT-6.2 Astra (medium) | not scenario-supported | 49.5% to 50.5% | UU not met, UH not met, HU not met, HH not met | no |
| quality 60.0 | GPT-6.2 Sol (max) | not scenario-supported | 49.3% to 50.4% | UU not met, UH not met, HU not met, HH not met | no |

## Diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 0.58 (interval 0.24 to 0.83), uncertain agreement; panel (29): Claude Fable 5.2 (max), Claude Fable 5.2 (high), Claude Fable 5.2 (xhigh), Claude Haiku 5.5 (xhigh), Claude Haiku 5.5 (low), Claude Haiku 5.5 (medium), Claude Opus 5.5 (max), Gemini 4 Carbon (high), Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6 Luna (high), GPT-6 Luna (low), GPT-6 Luna (medium), GPT-6 Luna (xhigh), GPT-6.1 Sol (max), GPT-6.1 Sol (medium), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh).
- **Rank separability (O39, independent-task approximation):** median separation 3.82 value points (API) and 3.83 (Plan); separable adjacent ranks: API 2 of 28, Plan 3 of 27. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; AI Coding Daily: judged points over its eight graded projects read as a binomial share of 90 points (an assumption; the board publishes no error).
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.80 (interval 0.63 to 0.90) on 26 rows. Cognition minus AA: mean -0.8 points, largest 7.0.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset -0.8 points (third party minus AA) — API quality 55.2: GPT-6.2 Sol (medium) in all three; API quality 36.3: GPT-6.1 Terra (medium) in all three; API quality 60.0: GPT-6.2 Sol (max) in all three; Plan quality 55.2: GPT-6.2 Sol (medium) in all three; Plan quality 36.3: GPT-6.1 Terra (medium) in all three; Plan quality 60.0: GPT-6.2 Sol (max) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Claude Code -0.12, Codex -0.08, DeepSeek Harness +0.31, Devin CLI -0.20, GitHub Copilot -0.30, Grok Build +0.10, Kimi Code CLI +0.17, Mistral Vibe -0.22, Muse Code +0.65, OpenCode -0.15, Pi -0.53, Qwen Code -0.19, ZCode +0.69, mini-swe-agent -0.13); API ranks with each agent's effect removed: GPT-6.2 Astra (xhigh) 1; GPT-6.2 Astra (high) 2; GPT-6.2 Sol (max) 3; GPT-6.2 Astra (max) 4; GPT-6.2 Sol (high) 5; GPT-6.2 Astra (medium) 6; GPT-6.2 Sol (xhigh) 7; GPT-6.2 Sol (medium) 8; GPT-6.1 Sol (max) 9; Gemini 4 Neon (high) 10; Gemini 4 Neon (xhigh) 11; Gemini 4 Neon (medium) 12; Gemini 4 Carbon (high) 13; GPT-6.1 Sol (medium) 14; Claude Fable 5.2 (max) 15; GPT-6.2 Sol (low) 16; Claude Fable 5.2 (high) 17; Claude Fable 5.2 (xhigh) 18; GPT-6.1 Terra (xhigh) 19; GPT-6.1 Terra (high) 20; Claude Opus 5.5 (max) 21; GPT-6.1 Terra (medium) 22; Claude Haiku 5.5 (xhigh) 23; GPT-6 Luna (xhigh) 24; GPT-6 Luna (high) 25; Claude Haiku 5.5 (medium) 26; GPT-6 Luna (medium) 27; Claude Haiku 5.5 (low) 28; GPT-6 Luna (low) 29. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): GPT-6.2 Astra (xhigh): Codex; GPT-6.2 Astra (max): Codex; GPT-6.2 Astra (high): Codex; Gemini 4 Neon (xhigh): Antigravity CLI; Claude Fable 5.2 (max): Claude Code; GPT-6.2 Astra (medium): Codex; Gemini 4 Carbon (high): Antigravity CLI; GPT-6.2 Sol (max): Codex; GPT-6.2 Sol (xhigh): Codex; GPT-6.2 Sol (high): Codex; Claude Fable 5.2 (xhigh): Claude Code; Claude Fable 5.2 (high): Claude Code; GPT-6.2 Sol (medium): Codex; Claude Opus 5.5 (max): Claude Code; GPT-6.1 Sol (max): Codex; GPT-6.2 Sol (low): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.79 (interval 0.67 to 0.88) on 29 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.79 (interval 0.64 to 0.89) on 29 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.61 (interval 0.44 to 0.74) on 28 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.62 (interval 0.41 to 0.77) on 29 rows.
- **Quality source shares:** AA-run 85%, independent 15%.
- **Non-discriminating leaves:** none.
- **Group drift:** estimated; flagged: none.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): 11 rows move; largest move 2 (GPT-6.2 Sol (low)).
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $30.38 to $8,452.69; 16 rows move; largest move 4 (Gemini 4 Carbon (high), GPT-6.1 Terra (high), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (max)).

- **Basket readiness (E22):** priced leaves cover 68% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: Coding Agent Index, ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 16 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 85% priced quality weight; basket/matched cost-order reversals with separated intervals: 6; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 26 frontier and near-frontier references move API no rank changes (value points per cost doubling 2.12 vs 2.12 frozen); Plan no rank changes (value points per cost doubling 4.88 vs 4.88 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 55.2 over 29 configurations; cheapest at or above it on the API main workload: not unique; possibly GPT-6.2 Sol (high), GPT-6.2 Sol (medium) (compares 12 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315)).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (10 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 53.9 / 40.1 / 60.0 against 55.2 / 36.3 / 60.0 frozen; anchors rebuilt from its 9 references move API 16 rows move; largest move 4 (GPT-6.2 Astra (max)) (value points per cost doubling 2.79 vs 2.12 frozen); Plan 16 rows move; largest move 4 (GPT-6.1 Sol (medium), GPT-6.2 Sol (low)) (value points per cost doubling 5.85 vs 4.88 frozen).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 55.2: 15 of 29; quality 36.3: 22 of 29; quality 60.0: 8 of 29; the current population would freeze 55.2 / 36.3 / 60.0; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag. Spacing flag: adjacent bars 4.9 quality points apart at the closest, under the 5.1-point noise margin (O44): the ladder's levels are not statistically distinct, so read the noise-margin companions.
- **Token mix (E208):** 8 selected routes: mix not reported: the measurement publishes no token-category shares; 20 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 55.2: 12 can qualify, 11 confirmed; possibly cheapest GPT-6.2 Sol (high), GPT-6.2 Sol (medium); quality 36.3: 19 can qualify, 18 confirmed; possibly cheapest GPT-6.2 Sol (low), GPT-6.1 Terra (medium); quality 60.0: 7 can qualify, 6 confirmed; possibly cheapest GPT-6.2 Astra (medium), GPT-6.2 Sol (max).
- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 55.2, with the mean score their missing leaves would need: GPT-6.2 Sol (medium) (no missing leaf; reporting precision only).
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 55.2: 15 → 15; quality 36.3: 22 → 22; quality 60.0: 8 → 8; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 29; Bug Hunt: Codex CLI 18, Claude Code 7, Antigravity CLI 4.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** GPT-6.2 Astra (xhigh) (6 blocked of 966 attempts); GPT-6.2 Astra (max) (8 blocked of 966 attempts); GPT-6.2 Astra (high) (6 blocked of 966 attempts); Claude Fable 5.2 (max) (63 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Astra (medium) (6 blocked of 966 attempts); GPT-6.2 Sol (max) (25 blocked of 966 attempts); GPT-6.2 Sol (xhigh) (22 blocked of 966 attempts); GPT-6.2 Sol (high) (14 blocked of 966 attempts); Claude Fable 5.2 (xhigh) (55 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); Claude Fable 5.2 (high) (51 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Sol (medium) (13 blocked of 966 attempts); Claude Opus 5.5 (77 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.1 Sol (max) (15 blocked of 966 attempts); GPT-6.2 Sol (low) (6 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| AA-Briefcase | 8 rows move; largest move 1 (Claude Fable 5.2 (high), Claude Opus 5.5 (max), GPT-6.1 Terra (high), GPT-6.2 Astra (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (xhigh)) | 9 rows move; largest move 3 (Claude Opus 5.5 (max)) | 2.19 |
| GDP.pdf | 2 rows move; largest move 1 (Claude Opus 5.5 (max), GPT-6.1 Terra (high)) | 5 rows move; largest move 2 (Gemini 4 Neon (medium)) | 2.07 |
| AutomationBench-AA | 4 rows move; largest move 1 (Claude Haiku 5.5 (low), Gemini 4 Neon (high), GPT-6 Luna (low), GPT-6.1 Sol (max)) | 11 rows move; largest move 2 (GPT-6.1 Terra (xhigh)) | 1.99 |
| Terminal-Bench 4.1 (AA Index run) | 6 rows move; largest move 1 (Claude Haiku 5.5 (low), GPT-6 Luna (medium), GPT-6.2 Astra (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (xhigh)) | 4 rows move; largest move 1 (Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max), GPT-6.1 Sol (max), GPT-6.2 Astra (medium)) | 2.14 |
| FrontierCode 2.0 | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.1 Sol (max)) | 3 rows move; largest move 2 (Gemini 4 Neon (xhigh)) | 2.16 |
| Terminal-Bench-Science | 4 rows move; largest move 2 (GPT-6.2 Astra (max), GPT-6.2 Astra (medium)) | 6 rows move; largest move 1 (Gemini 4 Neon (medium), GPT-6.1 Terra (high), GPT-6.2 Astra (max), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (low)) | 2.16 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 75% | evaluated | 11 rows move; largest move 2 (GPT-6 Luna (medium)) | 18 rows move; largest move 5 (Claude Fable 5.2 (xhigh)) |
| leave-out:terminalBench | 80% | evaluated | 12 rows move; largest move 3 (Gemini 4 Carbon (high), GPT-6.2 Sol (low)) | 11 rows move; largest move 2 (GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (low)) |
| leave-out:bugHunt | 85% | evaluated | 21 rows move; largest move 5 (GPT-6.2 Sol (low)) | 18 rows move; largest move 12 (GPT-6.2 Astra (high)) |
| leave-out:gdpPdf | 93% | evaluated | 13 rows move; largest move 2 (GPT-6.2 Sol (low)) | 12 rows move; largest move 4 (Claude Fable 5.2 (xhigh)) |
| leave-out:automationBench | 87% | evaluated | 13 rows move; largest move 2 (Claude Haiku 5.5 (medium), Gemini 4 Neon (medium), GPT-6 Luna (medium)) | 15 rows move; largest move 3 (Claude Haiku 5.5 (xhigh), Gemini 4 Neon (medium), GPT-6.1 Sol (max)) |
| leave-out:omniscience | 90% | evaluated | 4 rows move; largest move 1 (Claude Opus 5.5 (max), Gemini 4 Carbon (high), Gemini 4 Neon (medium), GPT-6.1 Terra (high)) | 5 rows move; largest move 2 (GPT-6.2 Astra (medium)) |
| leave-out:hle | 97% | evaluated | 5 rows move; largest move 2 (GPT-6.2 Astra (max)) | 2 rows move; largest move 1 (Gemini 4 Neon (medium), GPT-6.2 Sol (low)) |
| leave-out:tbScience | 97% | evaluated | 2 rows move; largest move 1 (GPT-6.2 Astra (max), GPT-6.2 Sol (high)) | 6 rows move; largest move 1 (GPT-6.1 Sol (max), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (max), GPT-6.2 Astra (medium)) |
| leave-out:critpt | 97% | evaluated | 8 rows move; largest move 1 (Claude Haiku 5.5 (low), Claude Opus 5.5 (max), Gemini 4 Neon (high), GPT-6 Luna (medium), GPT-6.1 Sol (max), GPT-6.1 Terra (high), GPT-6.2 Astra (max), GPT-6.2 Sol (high)) | 4 rows move; largest move 1 (Claude Haiku 5.5 (low), Gemini 4 Neon (xhigh), GPT-6 Luna (medium), GPT-6.1 Sol (max)) |
| leave-source-out:Artificial Analysis | 15% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | 7 rows move; largest move 2 (GPT-6.2 Astra (max)) | 4 rows move; largest move 2 (Gemini 4 Neon (medium), GPT-6.2 Astra (medium)) |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | 4 rows move; largest move 1 (Claude Fable 5.2 (high), Claude Haiku 5.5 (low), GPT-6 Luna (medium), GPT-6.2 Sol (low)) |
| api | alternative workload, recalibrated anchors | 6 rows move; largest move 1 (Claude Haiku 5.5 (low), GPT-6 Luna (medium), GPT-6.2 Astra (max), GPT-6.2 Astra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (xhigh)) |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 4 rows move; largest move 2 (Claude Fable 5.2 (xhigh), Claude Haiku 5.5 (xhigh)) |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 4 rows move; largest move 1 (Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max), GPT-6.1 Sol (max), GPT-6.2 Astra (medium)) |

## Release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no basis exceeds the clipping allowance |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: cost term offsetting (-49% of value variance); Plan: cost term offsetting (-72% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 20 of 28 plan rows carry a possibly-superseded or expired route: claude-fable-5-2-high@claude-max-5x, claude-fable-5-2-xhigh@claude-max-5x, claude-fable-5-2@claude-max-5x, claude-haiku-5-5-low@claude-pro, claude-haiku-5-5-medium@claude-pro, claude-haiku-5-5@claude-pro, claude-opus-5-5@claude-pro, gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6.1-sol-medium@chatgpt-pro-500, gpt-6.1-sol@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500, gpt-6.2-astra-xhigh@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500 |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 13 of 28 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6-luna-xhigh@chatgpt-pro-500, gpt-6.1-sol-medium@chatgpt-pro-500, gpt-6.1-sol@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-astra-high@chatgpt-pro-500, gpt-6.2-astra-medium@chatgpt-pro-500, gpt-6.2-astra-xhigh@chatgpt-pro-500, gpt-6.2-astra@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | fired | ranked at the published cost; compete in interval outputs and the scenario labels' BlockerSafe test over [C, factor × C] ([C, ∞) without a stated factor, O98) without a label (scenario frequencies draw them at the published cost, O114), and leave the anchor population at the next freeze: claude-haiku-5-5 (up to 5×), claude-haiku-5-5-low (up to 5×), claude-haiku-5-5-medium (up to 5×) |
| valuation-basis gate (E170) | fired | rows outside the scored valuation outcomes: claude-fable-5-2, claude-fable-5-2-high, claude-fable-5-2-xhigh |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), the three-stage all-provider plan search (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | not evaluated: no cross-release replay bridge is built (E177) |
| ranking coverage (O166) | passed | ranks 29 of 31 cohort configurations (94%) against 29 of 31 (94%) at v3.9.0 |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: muse-ember, muse-ember-xhigh |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |
