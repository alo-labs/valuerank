# ValueRank v3.14.0 Scores

**Updated:** December 28, 2026 · methodology 3.12.0 · SDLC basket v1 · anchor version `v3-2026-12-28-a15-common`

Value = 25% × cost score + 75% × quality. Costs are USD per basket run; the cost score is log-scaled against the frozen anchors of the row's workload (see [methodology.md](methodology.md)).

## Ranking

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [Muse Ember 1.1 (max)](https://valuerank.alolabs.dev/models/muse-ember-1-1/) | 1 | 57.76 | 85.75 | 3 | 51.47 | 60.60 | 48.43 | 100% | main |
| [Muse Ember 1.1 (xhigh)](https://valuerank.alolabs.dev/models/muse-ember-1-1-xhigh/) | 2 | 57.16 | 88.82 | 6 | 50.55 | 62.37 | 46.61 | 100% | main |
| [Muse Ember 1.1 (high)](https://valuerank.alolabs.dev/models/muse-ember-1-1-high/) | 3 | 56.23 | 92.58 | 9 | 49.22 | 64.53 | 44.11 | 100% | main |
| [GPT-6.2 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-high/) | 4 | 53.83 | 45.88 | 2 | 51.56 | 36.76 | 56.49 | 100% | main |
| [GPT-6.2 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-medium/) | 5 | 53.83 | 52.40 | 5 | 50.86 | 40.53 | 54.31 | 100% | main |
| [GPT-6.2 Sol (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-xhigh/) | 6 | 53.32 | 42.80 | 4 | 51.37 | 34.99 | 56.83 | 100% | main |
| [GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/) | 7 | 52.68 | 33.99 | 1 | 51.66 | 29.90 | 58.91 | 100% | main |
| [Gemini 4 Neon (high)](https://valuerank.alolabs.dev/models/gemini-4-neon-high/) | 8 | 52.45 | 25.01 | 7 | 49.80 | 14.43 | 61.59 | 100% | main |
| [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 9 | 50.98 | 14.25 | 8 | 49.47 | 8.22 | 63.22 | 100% | main |
| [Gemini 4 Neon (medium)](https://valuerank.alolabs.dev/models/gemini-4-neon-medium/) | 10 | 50.76 | 38.52 | 11 | 46.69 | 22.22 | 54.84 | 100% | main |
| [GPT-6.2 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-low/) | 11 | 50.26 | 68.50 | 12 | 45.59 | 49.81 | 44.18 | 100% | main |
| [Claude Fable 5.2 (high)](https://valuerank.alolabs.dev/models/claude-fable-5-2-high/) | 12 | 47.90 | 15.20 | 13 | 45.02 | 3.71 | 58.79 | 100% | main |
| [GPT-6.1 Terra (high)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-high/) | 13 | 47.47 | 59.07 | 16 | 44.04 | 45.37 | 43.60 | 100% | main |
| [Claude Fable 5.2 (max)](https://valuerank.alolabs.dev/models/claude-fable-5-2/) | 14 | 47.31 | 0.00 | 10 | 47.31 | 0.00 | 63.08 | 100% | main |
| [GPT-6.1 Terra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-xhigh/) | 15 | 47.24 | 50.65 | 15 | 44.71 | 40.51 | 46.10 | 100% | main |
| [GPT-6.1 Terra (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-medium/) | 16 | 46.97 | 67.50 | 17 | 42.65 | 50.23 | 40.13 | 100% | main |
| [Claude Fable 5.2 (xhigh)](https://valuerank.alolabs.dev/models/claude-fable-5-2-xhigh/) | 17 | 46.02 | 4.50 | 14 | 44.89 | 0.00 | 59.86 | 100% | main |
| [GPT-6 Luna (medium)](https://valuerank.alolabs.dev/models/gpt-6-luna-medium/) | 18 | 38.52 | 95.80 | 20 | 31.21 | 66.55 | 19.43 | 100% | main |
| [GPT-6 Luna (high)](https://valuerank.alolabs.dev/models/gpt-6-luna-high/) | 19 | 38.46 | 83.80 | 18 | 32.42 | 59.63 | 23.35 | 100% | main |
| [GPT-6 Luna (low)](https://valuerank.alolabs.dev/models/gpt-6-luna-low/) | 20 | 34.09 | 100.00 | 19 | 32.03 | 91.78 | 12.12 | 100% | main |

## Not ranked

| Model | Reasons |
|---|---|
| Claude Opus 5.6 (high) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no VulcanBench Frontier v4 (archived) |
| Claude Opus 5.6 (low) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no VulcanBench Frontier v4 (archived) |
| Claude Opus 5.6 (max) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |
| Claude Opus 5.6 (medium) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no VulcanBench Frontier v4 (archived) |
| Claude Opus 5.6 (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived) |
| Claude Sonnet 5.6 (high) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no VulcanBench Frontier v4 (archived) |
| Claude Sonnet 5.6 (low) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no VulcanBench Frontier v4 (archived) |
| Claude Sonnet 5.6 (max) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |
| Claude Sonnet 5.6 (medium) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no VulcanBench Frontier v4 (archived) |
| GPT-6.1 Sol | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics; Frontier Leaders ranking: no GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics; AI Coding Daily ranking: no AI Coding Daily (excl. bug finding), GDP.pdf (AA), AutomationBench-AA, Argo-Bench v1.4.3 (TextQL), AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics |
| GPT-6.2 Astra (high) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics; Frontier Leaders ranking: no Terminal-Bench 4.1 (AA run), LiveBench 2.0 Overall, GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics; AI Coding Daily ranking: no Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics |
| GPT-6.2 Astra (max) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics; Frontier Leaders ranking: no Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics; AI Coding Daily ranking: no Terminal-Bench 4.1 (AA run), AI Coding Daily (excl. bug finding), GDP.pdf (AA), AutomationBench-AA, Argo-Bench v1.4.3 (TextQL), AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics |
| GPT-6.2 Astra (medium) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics; Frontier Leaders ranking: no Terminal-Bench 4.1 (AA run), LiveBench 2.0 Overall, GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics; AI Coding Daily ranking: no Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics |
| GPT-6.2 Astra (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics; Frontier Leaders ranking: no Terminal-Bench 4.1 (AA run), LiveBench 2.0 Overall, GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics; AI Coding Daily ranking: no Terminal-Bench 4.1 (AA run), AI Coding Daily (excl. bug finding), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics |
| GPT-6.3 Astra (high) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no VulcanBench Frontier v4 (archived) |
| GPT-6.3 Astra (low) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no VulcanBench Frontier v4 (archived) |
| GPT-6.3 Astra (max) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |
| GPT-6.3 Astra (medium) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no VulcanBench Frontier v4 (archived) |
| GPT-6.3 Astra (persistent) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no Bug Hunt Bench, AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |
| GPT-6.3 Astra (xhigh) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived) |
| Tencent Hy4 Flash | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |

## Quality leaf scores

Each leaf's score z on its fixed 0–100 anchors; "—" marks a leaf with no eligible exact-configuration result.

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | VulcanBench Frontier v4 (archived) | GDP.pdf (AA) | AutomationBench-AA | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | FrontierPhysics | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Muse Ember 1.1 (max) | 29.7 | 54.0 | 49.6 | 84.6 | 43.0 | 61.4 | 53.4 | 29.0 | 29.0 | 7.0 | 48.43 | no |
| Muse Ember 1.1 (xhigh) | 27.0 | 45.5 | 50.7 | 85.4 | 44.8 | 58.7 | 54.7 | 30.0 | 30.0 | 7.5 | 46.61 | no |
| Muse Ember 1.1 (high) | 25.9 | 41.9 | 41.2 | 85.6 | 43.8 | 57.6 | 54.2 | 27.6 | 25.7 | 6.5 | 44.11 | no |
| GPT-6.2 Sol (high) | 40.2 | 58.1 | 47.9 | 88.9 | 42.8 | 67.4 | 69.2 | 58.3 | 67.6 | 17.9 | 56.49 | no |
| GPT-6.2 Sol (medium) | 41.4 | 53.5 | 44.5 | 88.9 | 41.2 | 64.7 | 67.1 | 50.7 | 60.5 | 15.5 | 54.31 | no |
| GPT-6.2 Sol (xhigh) | 42.8 | 55.1 | 47.4 | 89.0 | 45.2 | 68.6 | 69.3 | 61.8 | 66.7 | 16.7 | 56.83 | no |
| GPT-6.2 Sol (max) | 44.4 | 60.1 | 51.8 | 88.7 | 44.8 | 68.9 | 70.2 | 64.0 | 67.6 | 21.8 | 58.91 | no |
| Gemini 4 Neon (high) | 43.3 | 63.6 | 47.2 | 87.9 | 42.0 | 87.3 | 76.9 | 68.4 | 65.7 | 20.8 | 61.59 | no |
| Gemini 4 Neon (xhigh) | 44.4 | 65.2 | 51.0 | 87.7 | 41.0 | 89.3 | 77.4 | 71.3 | 71.9 | 24.6 | 63.22 | no |
| Gemini 4 Neon (medium) | 36.9 | 55.1 | 32.0 | 87.5 | 43.2 | 78.4 | 75.5 | 63.6 | 54.8 | 12.0 | 54.84 | no |
| GPT-6.2 Sol (low) | 31.4 | 37.9 | 30.3 | 88.4 | 40.0 | 52.8 | 62.4 | 34.5 | 37.1 | 11.1 | 44.18 | no |
| Claude Fable 5.2 (high) | 49.1 | 60.1 | 27.8 | 92.8 | 41.6 | 68.6 | 82.0 | 73.8 | 70.0 | 26.3 | 58.79 | no |
| GPT-6.1 Terra (high) | 37.5 | 42.9 | 7.7 | 79.2 | 42.0 | 60.3 | 63.9 | 35.4 | 33.3 | 7.6 | 43.60 | no |
| Claude Fable 5.2 (max) | 48.8 | 62.1 | 38.7 | 93.8 | 43.6 | 81.3 | 83.4 | 80.2 | 74.8 | 32.9 | 63.08 | no |
| GPT-6.1 Terra (xhigh) | 36.9 | 46.5 | 13.2 | 83.7 | 41.0 | 62.5 | 64.5 | 42.3 | 41.9 | 10.2 | 46.10 | no |
| GPT-6.1 Terra (medium) | 34.5 | 31.8 | 6.8 | 80.1 | 41.8 | 56.8 | 63.3 | 31.3 | 24.8 | 6.1 | 40.13 | no |
| Claude Fable 5.2 (xhigh) | 47.6 | 62.1 | 30.7 | 93.2 | 42.8 | 71.1 | 82.4 | 75.8 | 67.6 | 32.0 | 59.86 | no |
| GPT-6 Luna (medium) | 12.8 | 2.5 | 2.8 | 45.7 | 26.6 | 35.4 | 43.2 | 15.1 | 1.4 | 1.9 | 19.43 | no |
| GPT-6 Luna (high) | 18.6 | 5.1 | 5.5 | 57.4 | 29.8 | 38.6 | 43.6 | 15.6 | 2.9 | 2.7 | 23.35 | no |
| GPT-6 Luna (low) | 2.2 | 0.0 | 3.9 | 40.8 | 11.2 | 14.0 | 41.0 | 10.2 | 1.0 | 0.0 | 12.12 | no |

## Frontier Leaders ranking

The configurations LiveBench 2.0 has run, normally one per model family at its top effort (Claude Fable 5.2 twice: its xhigh board row and its max-effort value from LiveBench's notes, O227), scored on the shared benchmarks (Artificial Analysis' leaves, Bug Hunt and VulcanBench) plus LiveBench 2.0 Overall. Anchor version `v3-2026-12-28-a15`; leaves: FrontierCode 2.0 15%, Terminal-Bench 4.1 (AA run) 11%, Bug Hunt Bench 8%, LiveBench 2.0 Overall 15%, VulcanBench Frontier v4 (archived) 10% (software engineering 60%, of which 51% is coding-specific: LiveBench 2.0 Overall counts as SDLC work (O61), but only its Coding and Long Agentic categories are coding tasks (O122)), plus the 6 leaves outside software engineering every ranking shares.

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [Muse Ember 1.1 (max)](https://valuerank.alolabs.dev/models/muse-ember-1-1/) | 1 | 60.75 | 85.82 | 1 | 61.32 | 88.11 | 52.39 | 100% | main |
| [GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/) | 2 | 55.69 | 33.06 | 2 | 58.09 | 42.64 | 63.24 | 100% | main |
| [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 3 | 54.84 | 14.18 | 3 | 54.27 | 11.89 | 68.39 | 100% | main |
| [Claude Fable 5.2 (max)](https://valuerank.alolabs.dev/models/claude-fable-5-2/) | 4 | 51.16 | 0.00 | 4 | 51.16 | 0.00 | 68.22 | 100% | main |
| [Claude Fable 5.2 (xhigh)](https://valuerank.alolabs.dev/models/claude-fable-5-2-xhigh/) | 5 | 50.41 | 5.12 | 5 | 49.13 | 0.00 | 65.50 | 100% | main |

### Frontier Leaders ranking: quality leaf scores

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | LiveBench 2.0 Overall | VulcanBench Frontier v4 (archived) | GDP.pdf (AA) | AutomationBench-AA | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | FrontierPhysics | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Muse Ember 1.1 (max) | 29.7 | 54.0 | 49.6 | 69.9 | 84.6 | 43.0 | 61.4 | 53.4 | 29.0 | 29.0 | 7.0 | 52.39 | no |
| GPT-6.2 Sol (max) | 44.4 | 60.1 | 51.8 | 80.3 | 88.7 | 44.8 | 68.9 | 70.2 | 64.0 | 67.6 | 21.8 | 63.24 | no |
| Gemini 4 Neon (xhigh) | 44.4 | 65.2 | 51.0 | 87.4 | 87.7 | 41.0 | 89.3 | 77.4 | 71.3 | 71.9 | 24.6 | 68.39 | no |
| Claude Fable 5.2 (max) | 48.8 | 62.1 | 38.7 | 84.2 (site note) | 93.8 | 43.6 | 81.3 | 83.4 | 80.2 | 74.8 | 32.9 | 68.22 | no |
| Claude Fable 5.2 (xhigh) | 47.6 | 62.1 | 30.7 | 84.9 | 93.2 | 42.8 | 71.1 | 82.4 | 75.8 | 67.6 | 32.0 | 65.50 | no |

(site note): not a board row; the benchmark's owner published this value in a note, with no category scores (O227, E361).

### Frontier Leaders ranking: displayed record and noise

- API basis, displayed record (not a claim; E203): cheapest at or above quality 65.5: Gemini 4 Neon (xhigh) ($6,040.77 per basket run; 3 reach it); at or above quality 63.2: GPT-6.2 Sol (max) ($1,006.46 per basket run; 4 reach it); at or above quality 68.2: Gemini 4 Neon (xhigh) ($6,040.77 per basket run; 2 reach it).
- API basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below Gemini 4 Neon (xhigh): Gemini 4 Neon (high), Gemini 4 Neon (medium), Gemini 4 Neon (low); below GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).
- API basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 48.4: Muse Ember 1.1 (max); at or above quality 43.6: Muse Ember 1.1 (high); at or above quality 58.8: GPT-6.2 Sol (max).
- API basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 65.5: rounding-stable only (contested by GPT-6.2 Sol (max)), 2 cheaper rows compared; at or above quality 63.2: rounding-stable only, 1 cheaper rows compared; at or above quality 68.2: rounding-stable only, 2 cheaper rows compared.
- API basis, noise-margin companion (O44; each bar plus 3.9 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 69.4: none; at or above quality 67.2: Gemini 4 Neon (xhigh) ($6,040.77 per basket run); at or above quality 72.1: none.
- Plan basis, displayed record (not a claim; E203): cheapest at or above quality 65.5: Gemini 4 Neon (xhigh) on Google AI Pro ($216.28 per basket run; 3 reach it); at or above quality 63.2: GPT-6.2 Sol (max) on ChatGPT Plus ($85.91 per basket run; 4 reach it); at or above quality 68.2: Gemini 4 Neon (xhigh) on Google AI Pro ($216.28 per basket run; 2 reach it).
- Plan basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below Gemini 4 Neon (xhigh): Gemini 4 Neon (high), Gemini 4 Neon (medium), Gemini 4 Neon (low); below GPT-6.2 Sol (max): GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).
- Plan basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 48.4: Muse Ember 1.1 (max) on Muse Code Power; at or above quality 43.6: Muse Ember 1.1 (high) on Muse Code Power; at or above quality 58.8: GPT-6.2 Sol (max) on ChatGPT Plus.
- Plan basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 65.5: rounding-stable only (contested by GPT-6.2 Sol (max) on ChatGPT Plus), 2 cheaper rows compared; at or above quality 63.2: rounding-stable only, 1 cheaper rows compared; at or above quality 68.2: rounding-stable only, 2 cheaper rows compared.
- Plan basis, noise-margin companion (O44; each bar plus 3.9 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 69.4: none; at or above quality 67.2: Gemini 4 Neon (xhigh) on Google AI Pro ($216.28 per basket run); at or above quality 72.1: none.
- Safety-refusal flags (O63; costs and scores unchanged) on these bars' cheapest rows: GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966).
- Plan route flags on these bars' cheapest plan rows: Gemini 4 Neon (xhigh) on Google AI Pro (possibly-superseded); GPT-6.2 Sol (max) on ChatGPT Plus (possibly-superseded).
- These outputs compare ranked configurations only; listed families shown with an indicative value (O41) are outside them (O43): Gemini 4 Neon (high), GPT-6.2 Sol (high), GPT-6.2 Sol (xhigh), Gemini 4 Neon (medium), Claude Fable 5.2 (high), GPT-6.2 Sol (medium), GPT-6.1 Terra (xhigh), Muse Ember 1.1 (high), GPT-6.2 Sol (low), Muse Ember 1.1 (xhigh), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6 Luna (high), GPT-6 Luna (low), GPT-6 Luna (medium), Claude Opus 5.6 (high), Claude Opus 5.6 (low), Claude Opus 5.6 (max), Claude Opus 5.6 (medium), Claude Opus 5.6 (xhigh), Claude Sonnet 5.6 (high), Claude Sonnet 5.6 (low), Claude Sonnet 5.6 (max), Claude Sonnet 5.6 (medium), GPT-6.1 Sol, GPT-6.2 Astra (high), GPT-6.2 Astra (max), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh), GPT-6.3 Astra (high), GPT-6.3 Astra (low), GPT-6.3 Astra (max), GPT-6.3 Astra (medium), GPT-6.3 Astra (persistent), GPT-6.3 Astra (xhigh), Tencent Hy4 Flash.

Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 2.9 value points (median, 95%) to separate, and 3 of 4 adjacent API ranks and 2 of 4 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 3 at correlation 0.3, 4 at correlation 0.6; Plan 2 at correlation 0.3, 2 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 2 Plan rows on an owner assumption (2 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.8 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise.


**Listed frontier families: indicative value, not ranked and not comparable (O41).** Quality is the mean over the leaves the configuration has, renormalised, with no imputation, so these values cannot be compared with the ranking above.

| Configuration | Missing | Quality (remaining leaves) | Quality coverage | Plan value (indicative) | API value (indicative) | API cost (USD per basket run) | Plan cost (USD per basket run) |
|---|---|---:|---:|---:|---:|---:|---:|
| Gemini 4 Neon (high) | LiveBench 2.0 Overall | 63.4 | 85% | 53.8 | 52.8 | $3,588.38 | $128.48 |
| GPT-6.2 Sol (high) | LiveBench 2.0 Overall | 57.9 | 85% | 54.4 | 56.4 | $590.84 | $50.43 |
| GPT-6.2 Sol (xhigh) | LiveBench 2.0 Overall | 58.3 | 85% | 54.0 | 56.0 | $689.75 | $58.88 |
| Gemini 4 Neon (medium) | LiveBench 2.0 Overall | 57.2 | 85% | — | — | $1,176.05 | $42.11 |
| Claude Fable 5.2 (high) | LiveBench 2.0 Overall | 60.9 | 85% | 50.0 | 47.5 | $8,017.21 | $187.45 |
| GPT-6.2 Sol (medium) | LiveBench 2.0 Overall | 55.7 | 85% | 54.3 | 56.0 | $435.17 | $37.14 |
| GPT-6.1 Terra (xhigh) | LiveBench 2.0 Overall | 48.4 | 85% | — | — | $251.33 | $23.33 |
| Muse Ember 1.1 (high) | LiveBench 2.0 Overall | 45.6 | 85% | — | — | $33.15 | $3.04 |
| GPT-6.2 Sol (low) | LiveBench 2.0 Overall | 46.1 | 85% | 50.7 | 51.8 | $219.48 | $18.73 |
| Muse Ember 1.1 (xhigh) | LiveBench 2.0 Overall | 47.8 | 85% | — | — | $39.79 | $3.64 |
| GPT-6.1 Terra (high) | LiveBench 2.0 Overall | 45.9 | 85% | — | — | $166.92 | $15.50 |
| GPT-6.1 Terra (medium) | LiveBench 2.0 Overall | 42.7 | 85% | — | — | $110.75 | $10.28 |
| GPT-6 Luna (high) | LiveBench 2.0 Overall | 25.7 | 85% | — | — | $50.12 | $4.65 |
| GPT-6 Luna (low) | LiveBench 2.0 Overall | 14.0 | 85% | — | — | $3.33 | $0.31 |
| GPT-6 Luna (medium) | LiveBench 2.0 Overall | 21.8 | 85% | — | — | $27.95 | $2.59 |
| Claude Opus 5.6 (high) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 63.7 | 75% | 59.8 | 55.9 | $1,826.48 | $41.12 |
| Claude Opus 5.6 (low) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 62.7 | 75% | 60.8 | 56.6 | $1,299.68 | $29.26 |
| Claude Opus 5.6 (max) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 72.3 | 75% | 57.7 | 55.2 | $9,719.15 | $218.82 |
| Claude Opus 5.6 (medium) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 63.1 | 75% | 60.7 | 56.6 | $1,402.99 | $31.59 |
| Claude Opus 5.6 (xhigh) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 65.6 | 75% | 59.1 | 55.5 | $2,800.53 | $63.05 |
| Claude Sonnet 5.6 (high) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 59.2 | 75% | 59.4 | 55.0 | $1,026.31 | $23.11 |
| Claude Sonnet 5.6 (low) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 52.0 | 75% | 58.0 | 53.0 | $466.10 | $10.49 |
| Claude Sonnet 5.6 (max) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 63.5 | 75% | 54.4 | 51.3 | $5,079.94 | $114.37 |
| Claude Sonnet 5.6 (medium) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 54.5 | 75% | 58.6 | 53.8 | $595.44 | $13.41 |
| GPT-6.1 Sol | GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics | 63.9 | 60% | — | — | $485.12 | $45.04 |
| GPT-6.2 Astra (high) | Terminal-Bench 4.1 (AA run), LiveBench 2.0 Overall, GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics | 62.1 | 33% | — | — | $763.72 | $70.90 |
| GPT-6.2 Astra (max) | Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics | 68.4 | 49% | — | — | $1,647.65 | $152.96 |
| GPT-6.2 Astra (medium) | Terminal-Bench 4.1 (AA run), LiveBench 2.0 Overall, GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics | 58.8 | 33% | — | — | $387.12 | $35.94 |
| GPT-6.2 Astra (xhigh) | Terminal-Bench 4.1 (AA run), LiveBench 2.0 Overall, GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics | 61.9 | 33% | — | — | $1,029.73 | $95.59 |
| GPT-6.3 Astra (high) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 60.3 | 75% | 49.8 | 53.1 | $1,932.90 | $179.44 |
| GPT-6.3 Astra (low) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 45.2 | 75% | 46.3 | 48.4 | $411.05 | $38.16 |
| GPT-6.3 Astra (max) | VulcanBench Frontier v4 (archived) | 67.3 | 90% | 50.5 | 53.4 | $6,112.83 | $567.47 |
| GPT-6.3 Astra (medium) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 56.4 | 75% | 50.3 | 53.1 | $968.28 | $89.89 |
| GPT-6.3 Astra (persistent) | Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 63.8 | 67% | — | — | $13,983.71 | $1,298.15 |
| GPT-6.3 Astra (xhigh) | LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 61.5 | 75% | 48.7 | 52.4 | $2,834.04 | $263.09 |
| Tencent Hy4 Flash | Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived) | 30.1 | 67% | — | — | $33.91 | — |

### Frontier Leaders ranking: Plan routes and calibration

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `2774ca1a24867d8c`: measured anchors $3.26 to $432.56 from Gemini 4 Neon (xhigh), GPT-6.2 Sol (max), Muse Ember 1.1 (max); anchor ratio 132.8 against the official 132.8. Official Plan anchors are set by Muse Ember 1.1 (max) on Muse Code Power (concordant reports) at the low end and Gemini 4 Neon (xhigh) on Google AI Pro (concordant reports) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| GPT-6.2 Sol (max) | 55.69 | 55.69 | 0 |
| Gemini 4 Neon (xhigh) | 54.84 | 54.84 | 0 |
| Muse Ember 1.1 (max) | 60.75 | 60.75 | 0 |

Pairwise reversals: none. Largest value change: 0.00 points.

### Frontier Leaders ranking: interval outputs

**API basis, main workload: frontier.** Not evaluable: none. Competing without a label of its own (E183): Claude Fable 5.2 (max): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (xhigh): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| Gemini 4 Neon (xhigh) | certified | certified | — | — |
| GPT-6.2 Sol (max) | certified | certified | — | — |
| Muse Ember 1.1 (max) | certified | certified | — | — | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966).

**API basis, main workload: cheapest at or above quality 65.5** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187).

**API basis, main workload: cheapest at or above quality 63.2** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187).

**API basis, main workload: cheapest at or above quality 68.2** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187).

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

### Frontier Leaders ranking: scenario shares

The scenario panel is the 5 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261228); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

### API basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.7% | 1.7% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Muse Ember 1.1 (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.3% | 98.3% |

### API basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.5% | 1.5% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 98.5% | 98.5% |
| Muse Ember 1.1 (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 39.4% | 0.0% | 0.0% | 45.2% | 45.5% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.9% | 6.6% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.5% | 99.6% |
| Muse Ember 1.1 (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.39 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.04 (+0.00) | 1.03 (+0.00) |
| Claude Fable 5.2 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.49 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.07 (+0.00) | 1.05 (+0.00) |
| GPT-6.2 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.09 (+0.00) | 1.09 (+0.00) |
| Gemini 4 Neon (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.35 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| Muse Ember 1.1 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.12 (+0.00) | 1.11 (+0.00) |

Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings and O198 published dollar limits; E167): Claude Fable 5.2 (max) on Claude Max 20x, Claude Fable 5.2 (xhigh) on Claude Max 20x depend on an owner assumption and are unevaluable there (—), never reselected or replaced by API cost.

### Plan basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Muse Ember 1.1 (max) on Muse Code Power | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.9% | 100.0% |

### Plan basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Muse Ember 1.1 (max) on Muse Code Power | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.5% | 99.6% |
| Muse Ember 1.1 (max) on Muse Code Power | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (max) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.08 (+0.00) | 1.09 (+0.00) |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.35 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| Muse Ember 1.1 (max) on Muse Code Power | 0.00 (+0.00) | 0.00 (+0.00) | 1.44 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.11 (+0.00) | 1.13 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 65.5 | Gemini 4 Neon (xhigh) | labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187) | 100.0% to 100.0% | UU met, UH met, HU met, HH met | no |
| quality 63.2 | Gemini 4 Neon (xhigh) | not scenario-supported | 50.0% to 50.6% | UU not met, UH not met, HU not met, HH not met | no |
| quality 63.2 | GPT-6.2 Sol (max) | not scenario-supported | 49.4% to 50.6% | UU not met, UH not met, HU not met, HH not met | no |
| quality 68.2 | Gemini 4 Neon (xhigh) | labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187) | 100.0% to 100.0% | UU met, UH met, HU met, HH met | no |

### Frontier Leaders ranking: diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: suppressed: 5 rows, below the 8-row floor; panel (5): Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), Gemini 4 Neon (xhigh), GPT-6.2 Sol (max), Muse Ember 1.1 (max).
- **Rank separability (O39, independent-task approximation):** median separation 2.92 value points (API) and 2.92 (Plan); separable adjacent ranks: API 3 of 4, Plan 2 of 4. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; AI Coding Daily: judged points over its eight graded projects read as a binomial share of 80 points (an assumption; the board publishes no error) (O236); Argo-Bench: the mean task score over its 210 tasks read as a binomial share (an assumption; the board states one range for its 95% intervals, ±2 to 8 points, and no row's own error); VulcanBench's published standard error is read as it stands.
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.78 (interval 0.62 to 0.91) on 28 rows. Cognition minus AA: mean -0.4 points, largest 9.5.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset -0.4 points (third party minus AA) — API quality 65.5: Gemini 4 Neon (xhigh) in all three; API quality 63.2: GPT-6.2 Sol (max) in all three; API quality 68.2: Gemini 4 Neon (xhigh) in all three; Plan quality 65.5: Gemini 4 Neon (xhigh) in all three; Plan quality 63.2: GPT-6.2 Sol (max) in all three; Plan quality 68.2: Gemini 4 Neon (xhigh) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Bob Shell +0.03, Claude Code -0.13, Codex -0.09, DSH +0.31, Devin CLI -0.19, GitHub Copilot -0.30, Grok Build +0.10, Kimi Code CLI +0.16, Mistral Vibe -0.22, Muse Code +0.65, OpenCode -0.16, Pi -0.53, Qwen Code -0.19, ZCode +0.69, mini-swe-agent -0.13); API ranks with each agent's effect removed: Muse Ember 1.1 (max) 1; GPT-6.2 Sol (max) 2; Gemini 4 Neon (xhigh) 3; Claude Fable 5.2 (max) 4; Claude Fable 5.2 (xhigh) 5. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): Gemini 4 Neon (xhigh): Antigravity CLI; Claude Fable 5.2 (max): Claude Code; GPT-6.2 Sol (max): Codex; Claude Fable 5.2 (xhigh): Claude Code; Muse Ember 1.1 (max): Muse Code.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.60 (interval -0.71 to 1.00) on 5 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 1.00 (interval 1.00 to 1.00) on 5 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 1.00 (interval 1.00 to 1.00) on 5 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.40 (interval -1.00 to 1.00) on 5 rows.
- **Quality source shares:** AA-run 67%, independent 33%.
- **Non-discriminating leaves:** gdpPdf.
- **Group drift:** estimated; flagged: knowledge.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): no rank changes.
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $129.10 to $10,067.82; no rank changes.

- **Basket readiness (E22):** priced leaves cover 50% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 5 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 67% priced quality weight; basket/matched cost-order reversals with separated intervals: 0; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 3 frontier and near-frontier references move API no rank changes (value points per cost doubling 2.97 vs 2.97 frozen); Plan no rank changes (value points per cost doubling 3.54 vs 3.54 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 63.2 over 4 configurations; cheapest at or above it on the API main workload: not unique; possibly Gemini 4 Neon (xhigh), GPT-6.2 Sol (max) (compares 2 configurations that can qualify and 2 blocker(s) that can qualify but earn no label (E315)).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (3 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 68.2 against 65.5 / 63.2 / 68.2 frozen; anchors rebuilt from its 2 references move API no rank changes (value points per cost doubling 2.97 vs 2.97 frozen); Plan no rank changes (value points per cost doubling 3.54 vs 3.54 frozen).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 65.5: 3 of 5; quality 63.2: 4 of 5; quality 68.2: 2 of 5; the current population would freeze 65.5 / 63.2 / 68.2; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag. Spacing flag: adjacent bars 2.3 quality points apart at the closest, under the 3.9-point noise margin (O44): the ladder's levels are not statistically distinct, so read the noise-margin companions.
- **Token mix (E208):** 5 selected routes: mix not reported: the measurement publishes no token-category shares.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 65.5: 1 can qualify, 1 confirmed; Gemini 4 Neon (xhigh) confirmed cheapest; quality 63.2: 2 can qualify, 1 confirmed; possibly cheapest Gemini 4 Neon (xhigh), GPT-6.2 Sol (max); quality 68.2: 1 can qualify, 1 confirmed; Gemini 4 Neon (xhigh) confirmed cheapest.
- **What would settle the headline bar (E221, not a claim):** no row is open at quality 65.5.
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 65.5: 3 → 3; quality 63.2: 4 → 4; quality 68.2: 2 → 2; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 5; Bug Hunt: Claude Code 2, Antigravity CLI 1, Codex CLI 1, Muse Code / Meta API 1; VulcanBench: Claude Code 2, Antigravity 1, Codex 1, Muse Code 1.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** Claude Fable 5.2 (max) (63 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Sol (max) (25 blocked of 966 attempts); Claude Fable 5.2 (xhigh) (55 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| Coding Agent Index | no rank changes | no rank changes | 2.99 |
| AA-Briefcase | no rank changes | no rank changes | 2.98 |
| GDP.pdf | no rank changes | no rank changes | 2.97 |
| AutomationBench-AA | no rank changes | no rank changes | 2.98 |
| Terminal-Bench 4.1 (AA Index run) | no rank changes | no rank changes | 2.94 |
| FrontierCode 2.0 | no rank changes | no rank changes | 3.02 |
| Terminal-Bench-Science | no rank changes | no rank changes | 2.94 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 85% | evaluated | no rank changes | no rank changes |
| leave-out:terminalBench | 89% | evaluated | no rank changes | no rank changes |
| leave-out:bugHunt | 92% | evaluated | no rank changes | no rank changes |
| leave-out:livebench2Overall | 85% | evaluated | no rank changes | no rank changes |
| leave-out:vulcanBench | 90% | evaluated | no rank changes | no rank changes |
| leave-out:gdpPdf | 93% | evaluated | no rank changes | no rank changes |
| leave-out:automationBench | 87% | evaluated | no rank changes | 2 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh)) |
| leave-out:omniscience | 90% | evaluated | no rank changes | no rank changes |
| leave-out:hle | 97% | evaluated | no rank changes | no rank changes |
| leave-out:tbScience | 97% | evaluated | no rank changes | no rank changes |
| leave-out:frontierPhysics | 97% | evaluated | no rank changes | no rank changes |
| leave-source-out:Artificial Analysis | 33% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | no rank changes | no rank changes |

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
| clip gate (E20) | passed | no anchor-eligible row exceeds the clipping allowance (E380: valuation-outside rows are outside G and never hold; see valuationOutsideGate) |
| valuation outside gate (E380) | fired | valuation-outside rows beyond an anchor on api: claude-fable-5-2, claude-fable-5-2-xhigh (2 beyond; allowance max(1, 10% of 5 ranked rows on the basis) = 1); clipped and unclipped ranks differ for: claude-fable-5-2; informational review only (E380), never holds a release; valuation-outside rows beyond an anchor on plan: claude-fable-5-2@claude-max-20x (1 beyond; allowance max(1, 10% of 5 ranked rows on the basis) = 1); clipped and unclipped ranks differ for: claude-fable-5-2@claude-max-20x; informational review only (E380), never holds a release |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: quality term offsetting (cost 179% of value variance); Plan: quality term offsetting (cost 201% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 2 of 5 plan rows carry a possibly-superseded or expired route: gemini-4-neon@google-ai-pro, gpt-6.2-sol@chatgpt-plus |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | passed | no selected route rests on a measurement in a fault window |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | passed | no AA cost note names an omitted pricing term |
| valuation-basis gate (E170) | fired | rows outside the scored valuation outcomes: claude-fable-5-2, claude-fable-5-2-xhigh |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), a staged all-provider plan search (three O71 stages, four from O222, 2026-12-02) (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | not evaluated: no cross-release replay bridge is built (E177) |
| ranking coverage (O166) | fired | ranks 5 of 41 cohort configurations (12%) against 8 of 38 (21%) at v3.13.0; the cohort changed, so the shares are of different cohorts; ranks a smaller share of its cohort than the previous release (O166; informational, no hold) |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: gemini-4-neon-high, gpt-6.2-sol-high, gpt-6.2-sol-xhigh, gemini-4-neon-medium, claude-fable-5-2-high, gpt-6.2-sol-medium, gpt-6.1-terra-xhigh, muse-ember-1-1-high, gpt-6.2-sol-low, muse-ember-1-1-xhigh, gpt-6.1-terra-high, gpt-6.1-terra-medium, gpt-6-luna-high, gpt-6-luna-low, gpt-6-luna-medium, claude-opus-5-6-high, claude-opus-5-6-low, claude-opus-5-6, claude-opus-5-6-medium, claude-opus-5-6-xhigh, claude-sonnet-5-6-high, claude-sonnet-5-6-low, claude-sonnet-5-6, claude-sonnet-5-6-medium, gpt-6.1-sol, gpt-6.2-astra-high, gpt-6.2-astra, gpt-6.2-astra-medium, gpt-6.2-astra-xhigh, gpt-6.3-astra-high, gpt-6.3-astra-low, gpt-6.3-astra, gpt-6.3-astra-medium, gpt-6.3-astra-persistent, gpt-6.3-astra-xhigh, tencent-hy4-flash |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |

## AI Coding Daily ranking

The configurations AI Coding Daily has tested, mostly at high and medium effort, scored on the shared benchmarks plus AI Coding Daily and Argo-Bench. Anchor version `v3-2026-12-28-a15-aicd`; leaves: FrontierCode 2.0 18%, Terminal-Bench 4.1 (AA run) 14%, Bug Hunt Bench 10%, AI Coding Daily (excl. bug finding) 8%, VulcanBench Frontier v4 (archived) 10% (software engineering 60%), plus the 6 leaves outside software engineering every ranking shares, and Argo-Bench.

| Configuration | Plan rank | Plan value | Plan cost score | API rank | API value | API cost score | Quality | Quality coverage | Workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.2 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-medium/) | 1 | 57.47 | 57.85 | 2 | 55.52 | 50.05 | 57.34 | 100% | main |
| [GPT-6.2 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-high/) | 2 | 56.79 | 48.78 | 1 | 55.73 | 44.56 | 59.46 | 100% | main |
| [GPT-6.2 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-low/) | 3 | 55.57 | 80.21 | 3 | 51.42 | 63.59 | 47.36 | 100% | main |
| [Gemini 4 Neon (medium)](https://valuerank.alolabs.dev/models/gemini-4-neon-medium/) | 4 | 53.10 | 38.56 | 5 | 49.30 | 23.35 | 57.95 | 100% | main |
| [Gemini 4 Neon (high)](https://valuerank.alolabs.dev/models/gemini-4-neon-high/) | 5 | 52.78 | 19.79 | 4 | 50.82 | 11.99 | 63.77 | 100% | main |
| [GPT-6.1 Terra (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-medium/) | 6 | 51.63 | 78.82 | 8 | 47.98 | 64.21 | 42.57 | 100% | main |
| [GPT-6.1 Terra (high)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-high/) | 7 | 51.06 | 67.11 | 7 | 48.56 | 57.11 | 45.71 | 100% | main |
| [GPT-6.1 Terra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-xhigh/) | 8 | 50.41 | 55.42 | 6 | 49.06 | 50.04 | 48.73 | 100% | main |
| [GPT-6 Luna (high)](https://valuerank.alolabs.dev/models/gpt-6-luna-high/) | 9 | 45.32 | 100.00 | 9 | 39.80 | 77.92 | 27.10 | 100% | main |
| [GPT-6 Luna (medium)](https://valuerank.alolabs.dev/models/gpt-6-luna-medium/) | 10 | 41.95 | 100.00 | 10 | 38.95 | 88.01 | 22.59 | 100% | main |

### AI Coding Daily ranking: quality leaf scores

| Configuration | FrontierCode 2.0 | Terminal-Bench 4.1 (AA run) | Bug Hunt Bench | AI Coding Daily (excl. bug finding) | VulcanBench Frontier v4 (archived) | GDP.pdf (AA) | AutomationBench-AA | Argo-Bench v1.4.3 (TextQL) | AA-Omniscience v1.1 | HLE-Diamond | Terminal-Bench-Science 0.1 | FrontierPhysics | Quality | Provisional |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol (medium) | 41.4 | 53.5 | 44.5 | 86.9 | 88.9 | 41.2 | 64.7 | 49.4 | 67.1 | 50.7 | 60.5 | 15.5 | 57.34 | no |
| GPT-6.2 Sol (high) | 40.2 | 58.1 | 47.9 | 87.3 | 88.9 | 42.8 | 67.4 | 52.8 | 69.2 | 58.3 | 67.6 | 17.9 | 59.46 | no |
| GPT-6.2 Sol (low) | 31.4 | 37.9 | 30.3 | 85.8 | 88.4 | 40.0 | 52.8 | 24.1 | 62.4 | 34.5 | 37.1 | 11.1 | 47.36 | no |
| Gemini 4 Neon (medium) | 36.9 | 55.1 | 32.0 | 81.8 | 87.5 | 43.2 | 78.4 | 60.7 | 75.5 | 63.6 | 54.8 | 12.0 | 57.95 | no |
| Gemini 4 Neon (high) | 43.3 | 63.6 | 47.2 | 81.3 | 87.9 | 42.0 | 87.3 | 64.4 | 76.9 | 68.4 | 65.7 | 20.8 | 63.77 | no |
| GPT-6.1 Terra (medium) | 34.5 | 31.8 | 6.8 | 66.1 | 80.1 | 41.8 | 56.8 | 32.9 | 63.3 | 31.3 | 24.8 | 6.1 | 42.57 | no |
| GPT-6.1 Terra (high) | 37.5 | 42.9 | 7.7 | 63.0 | 79.2 | 42.0 | 60.3 | 41.5 | 63.9 | 35.4 | 33.3 | 7.6 | 45.71 | no |
| GPT-6.1 Terra (xhigh) | 36.9 | 46.5 | 13.2 | 71.0 | 83.7 | 41.0 | 62.5 | 44.0 | 64.5 | 42.3 | 41.9 | 10.2 | 48.73 | no |
| GPT-6 Luna (high) | 18.6 | 5.1 | 5.5 | 70.8 | 57.4 | 29.8 | 38.6 | 10.4 | 43.6 | 15.6 | 2.9 | 2.7 | 27.10 | no |
| GPT-6 Luna (medium) | 12.8 | 2.5 | 2.8 | 57.8 | 45.7 | 26.6 | 35.4 | 10.5 | 43.2 | 15.1 | 1.4 | 1.9 | 22.59 | no |

### AI Coding Daily ranking: displayed record and noise

- API basis, displayed record (not a claim; E203): cheapest at or above quality 47.4: GPT-6.2 Sol (low) ($114.75 per basket run; 6 reach it); at or above quality 42.6: GPT-6.1 Terra (medium) ($110.75 per basket run; 8 reach it); at or above quality 57.3: GPT-6.2 Sol (medium) ($251.05 per basket run; 4 reach it).
- API basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6.1 Terra (medium): GPT-6.1 Terra (low).
- API basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 48.4: Muse Ember 1.1 (max); at or above quality 43.6: Muse Ember 1.1 (high); at or above quality 58.8: GPT-6.2 Sol (max).
- API basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 47.4: rounding-stable only (contested by GPT-6.1 Terra (medium)), 3 cheaper rows compared; at or above quality 42.6: rounding-stable only, 2 cheaper rows compared; at or above quality 57.3: rounding-stable only, 5 cheaper rows compared.
- API basis, noise-margin companion (O44; each bar plus 4.9 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 52.3: GPT-6.2 Sol (medium) ($251.05 per basket run); at or above quality 47.5: GPT-6.2 Sol (medium) ($251.05 per basket run); at or above quality 62.3: Gemini 4 Neon (high) ($2,269.16 per basket run).
- Plan basis, displayed record (not a claim; E203): cheapest at or above quality 47.4: GPT-6.2 Sol (low) on ChatGPT Plus ($9.79 per basket run; 6 reach it); at or above quality 42.6: GPT-6.2 Sol (low) on ChatGPT Plus ($9.79 per basket run; 8 reach it); at or above quality 57.3: GPT-6.2 Sol (medium) on ChatGPT Plus ($21.43 per basket run; 4 reach it).
- Plan basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 48.4: Muse Ember 1.1 (max) on Muse Code Power; at or above quality 43.6: Muse Ember 1.1 (high) on Muse Code Power; at or above quality 58.8: GPT-6.2 Sol (max) on ChatGPT Plus.
- Plan basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 47.4: rounding-stable only, 2 cheaper rows compared; at or above quality 42.6: rounding-stable only, 2 cheaper rows compared; at or above quality 57.3: rounding-stable only, 5 cheaper rows compared.
- Plan basis, noise-margin companion (O44; each bar plus 4.9 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 52.3: GPT-6.2 Sol (medium) on ChatGPT Plus ($21.43 per basket run); at or above quality 47.5: GPT-6.2 Sol (medium) on ChatGPT Plus ($21.43 per basket run); at or above quality 62.3: Gemini 4 Neon (high) on Google AI Pro ($81.24 per basket run).
- Safety-refusal flags (O63; costs and scores unchanged) on these bars' cheapest rows: Gemini 4 Neon (high) (5 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966).
- Plan route flags on these bars' cheapest plan rows: Gemini 4 Neon (high) on Google AI Pro (possibly-superseded); GPT-6.2 Sol (low) on ChatGPT Plus (possibly-superseded); GPT-6.2 Sol (medium) on ChatGPT Plus (possibly-superseded).
- These outputs compare ranked configurations only; listed families shown with an indicative value (O41) are outside them (O43): Gemini 4 Neon (xhigh), Claude Fable 5.2 (max), GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), Claude Fable 5.2 (xhigh), Claude Fable 5.2 (high), Muse Ember 1.1 (max), Muse Ember 1.1 (high), Muse Ember 1.1 (xhigh), GPT-6 Luna (low), Claude Opus 5.6 (high), Claude Opus 5.6 (low), Claude Opus 5.6 (max), Claude Opus 5.6 (medium), Claude Opus 5.6 (xhigh), Claude Sonnet 5.6 (high), Claude Sonnet 5.6 (low), Claude Sonnet 5.6 (max), Claude Sonnet 5.6 (medium), GPT-6.1 Sol, GPT-6.2 Astra (high), GPT-6.2 Astra (max), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh), GPT-6.3 Astra (high), GPT-6.3 Astra (low), GPT-6.3 Astra (max), GPT-6.3 Astra (medium), GPT-6.3 Astra (persistent), GPT-6.3 Astra (xhigh), Tencent Hy4 Flash.

Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 3.7 value points (median, 95%) to separate, and 2 of 9 adjacent API ranks and 1 of 9 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 2 at correlation 0.3, 2 at correlation 0.6; Plan 2 at correlation 0.3, 3 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 5 Plan rows on an owner assumption (5 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.7 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise. AI Coding Daily's noise treats its eight graded projects as eight trials of the share of 80 points (n = 8, the wide reading, E263, O228; O236); read as 80 trials, the median threshold would be 2.9 (API) and 2.8 (Plan), with 2 and 2 adjacent ranks separable.


**Listed frontier families: indicative value, not ranked and not comparable (O41).** Quality is the mean over the leaves the configuration has, renormalised, with no imputation, so these values cannot be compared with the ranking above.

| Configuration | Missing | Quality (remaining leaves) | Quality coverage | Plan value (indicative) | API value (indicative) | API cost (USD per basket run) | Plan cost (USD per basket run) |
|---|---|---:|---:|---:|---:|---:|---:|
| Gemini 4 Neon (xhigh) | Argo-Bench v1.4.3 (TextQL) | 65.4 | 95% | 50.3 | 49.8 | $3,830.28 | $137.14 |
| Claude Fable 5.2 (max) | AI Coding Daily (excl. bug finding), Argo-Bench v1.4.3 (TextQL) | 64.0 | 87% | 48.0 | 48.0 | $17,359.50 | $405.88 |
| GPT-6.2 Sol (max) | AI Coding Daily (excl. bug finding), Argo-Bench v1.4.3 (TextQL) | 59.5 | 87% | 52.7 | 53.3 | $615.00 | $52.49 |
| GPT-6.2 Sol (xhigh) | AI Coding Daily (excl. bug finding) | 57.5 | 92% | 54.3 | 53.6 | $400.59 | $34.19 |
| Claude Fable 5.2 (xhigh) | AI Coding Daily (excl. bug finding) | 61.5 | 92% | 46.1 | 46.1 | $9,423.64 | $220.33 |
| Claude Fable 5.2 (high) | AI Coding Daily (excl. bug finding) | 60.2 | 92% | 46.7 | 45.2 | $5,600.01 | $130.93 |
| Muse Ember 1.1 (max) | Argo-Bench v1.4.3 (TextQL) | 51.3 | 95% | 63.5 | 58.3 | $46.20 | $4.23 |
| Muse Ember 1.1 (high) | AI Coding Daily (excl. bug finding) | 43.8 | 92% | 57.9 | 54.1 | $33.15 | $3.04 |
| Muse Ember 1.1 (xhigh) | AI Coding Daily (excl. bug finding) | 46.4 | 92% | 59.8 | 55.3 | $39.79 | $3.64 |
| GPT-6 Luna (low) | AI Coding Daily (excl. bug finding) | 12.6 | 92% | 34.4 | 34.4 | $3.33 | $0.31 |
| Claude Opus 5.6 (high) | VulcanBench Frontier v4 (archived) | 65.4 | 90% | 62.1 | 54.9 | $1,161.66 | $26.15 |
| Claude Opus 5.6 (low) | VulcanBench Frontier v4 (archived) | 64.6 | 90% | 64.2 | 56.0 | $797.05 | $17.94 |
| Claude Opus 5.6 (max) | AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) | 72.2 | 77% | 55.3 | 54.2 | $6,201.76 | $139.63 |
| Claude Opus 5.6 (medium) | VulcanBench Frontier v4 (archived) | 65.1 | 90% | 63.9 | 55.9 | $875.23 | $19.71 |
| Claude Opus 5.6 (xhigh) | AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived) | 65.1 | 82% | 58.8 | 52.9 | $1,799.04 | $40.50 |
| Claude Sonnet 5.6 (high) | VulcanBench Frontier v4 (archived) | 60.6 | 90% | 62.0 | 53.5 | $704.80 | $15.87 |
| Claude Sonnet 5.6 (low) | VulcanBench Frontier v4 (archived) | 53.3 | 90% | 62.7 | 51.7 | $300.68 | $6.77 |
| Claude Sonnet 5.6 (max) | AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) | 62.8 | 77% | 51.7 | 47.8 | $3,815.37 | $85.90 |
| Claude Sonnet 5.6 (medium) | VulcanBench Frontier v4 (archived) | 55.7 | 90% | 62.7 | 52.4 | $383.95 | $8.64 |
| GPT-6.1 Sol | AI Coding Daily (excl. bug finding), GDP.pdf (AA), AutomationBench-AA, Argo-Bench v1.4.3 (TextQL), AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics | 57.2 | 52% | — | — | — | — |
| GPT-6.2 Astra (high) | Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics | 66.0 | 51% | — | — | — | — |
| GPT-6.2 Astra (max) | Terminal-Bench 4.1 (AA run), AI Coding Daily (excl. bug finding), GDP.pdf (AA), AutomationBench-AA, Argo-Bench v1.4.3 (TextQL), AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics | 59.8 | 38% | — | — | — | — |
| GPT-6.2 Astra (medium) | Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics | 62.4 | 51% | — | — | — | — |
| GPT-6.2 Astra (xhigh) | Terminal-Bench 4.1 (AA run), AI Coding Daily (excl. bug finding), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics | 61.0 | 42% | — | — | — | — |
| GPT-6.3 Astra (high) | VulcanBench Frontier v4 (archived) | 62.8 | 90% | 49.6 | 52.7 | $1,241.11 | $115.22 |
| GPT-6.3 Astra (low) | VulcanBench Frontier v4 (archived) | 48.1 | 90% | 50.1 | 48.7 | $243.51 | $22.61 |
| GPT-6.3 Astra (max) | AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) | 62.8 | 77% | 47.1 | 47.5 | $4,117.33 | $382.23 |
| GPT-6.3 Astra (medium) | VulcanBench Frontier v4 (archived) | 59.1 | 90% | 51.7 | 52.9 | $628.78 | $58.37 |
| GPT-6.3 Astra (persistent) | Bug Hunt Bench, AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) | 62.7 | 67% | 47.0 | 47.0 | $13,983.71 | $1,298.15 |
| GPT-6.3 Astra (xhigh) | AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived) | 61.1 | 82% | 45.8 | 49.9 | $1,756.06 | $163.02 |
| Tencent Hy4 Flash | Bug Hunt Bench, VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) | 32.1 | 75% | — | 45.2 | $33.91 | — |

### AI Coding Daily ranking: Plan routes and calibration

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `9c122a3ecb672aae`: measured anchors $4.90 to $162.49 from Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium); anchor ratio 33.2 against the official 33.2. Official Plan anchors are set by GPT-6.2 Sol (low) on ChatGPT Plus (concordant reports) at the low end and Gemini 4 Neon (high) on Google AI Pro (concordant reports) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| GPT-6.2 Sol (high) | 56.79 | 56.79 | 0 |
| GPT-6.2 Sol (low) | 55.57 | 55.57 | 0 |
| GPT-6.2 Sol (medium) | 57.47 | 57.47 | 0 |
| Gemini 4 Neon (high) | 52.78 | 52.78 | 0 |
| Gemini 4 Neon (medium) | 53.10 | 53.10 | 0 |

Pairwise reversals: none. Largest value change: 0.00 points.

### AI Coding Daily ranking: interval outputs

**API basis, main workload: frontier.** Not evaluable: none.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| Gemini 4 Neon (high) | certified | certified | — | — |
| GPT-6.2 Sol (high) | certified | certified | — | — |
| Gemini 4 Neon (medium) | disproved | disproved | GPT-6.2 Sol (high) | GPT-6.2 Sol (high) |
| GPT-6.2 Sol (medium) | certified | certified | — | — |
| GPT-6.1 Terra (xhigh) | disproved | disproved | GPT-6.2 Sol (medium) | GPT-6.2 Sol (medium) |
| GPT-6.2 Sol (low) | certified | certified | — | — |
| GPT-6.1 Terra (high) | disproved | disproved | GPT-6.2 Sol (low) | GPT-6.2 Sol (low) |
| GPT-6.1 Terra (medium) | certified | certified | — | — |
| GPT-6 Luna (high) | certified | certified | — | — |
| GPT-6 Luna (medium) | certified | certified | — | — | Safety-refusal flags (O63; costs and scores unchanged) on these rows: Gemini 4 Neon (high) (5 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (high) (14 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.38 on 10 configurations, low agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

**API basis, main workload: cheapest at or above quality 47.4** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 5 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 6 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| Gemini 4 Neon (high) | 16.4 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 12.1 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 10.6 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 10.0 | certified | certified | certified |
| GPT-6.1 Terra (xhigh) | 1.4 | certified | certified | disproved |
| GPT-6.2 Sol (low) | 0.0 | disproved | certified | certified |
| GPT-6.1 Terra (high) | -1.7 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -4.8 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -20.3 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -24.8 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 42.6** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 7 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): GPT-6.1 Terra (medium): GPT-6.1 Terra (low).

Bar comparison: compares 8 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| Gemini 4 Neon (high) | 21.2 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 16.9 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 15.4 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 14.8 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | 6.2 | certified | certified | disproved |
| GPT-6.2 Sol (low) | 4.8 | certified | certified | certified |
| GPT-6.1 Terra (high) | 3.1 | certified | certified | disproved |
| GPT-6.1 Terra (medium) | 0.0 | disproved | certified | certified |
| GPT-6 Luna (high) | -15.5 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -20.0 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 57.3** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 3 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 4 configurations that can qualify. The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| Gemini 4 Neon (high) | 6.4 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 2.1 | certified | certified | certified |
| Gemini 4 Neon (medium) | 0.6 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 0.0 | disproved | certified | certified |
| GPT-6.1 Terra (xhigh) | -8.6 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -10.0 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -11.6 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -14.8 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -30.2 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -34.8 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

### AI Coding Daily ranking: scenario shares

The scenario panel is the 10 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261228); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

### API basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 88.2% | 100.0% | 100.0% | 54.5% | 54.3% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 11.8% | 0.0% | 0.0% | 45.4% | 45.7% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### API basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.5% | 1.9% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 0.6% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.7% | 4.2% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.9% | 100.0% |
| GPT-6.2 Sol (low) | 100.0% | 100.0% | 73.7% | 100.0% | 100.0% | 57.2% | 58.1% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.8% | 99.9% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 26.3% | 0.0% | 0.0% | 30.8% | 31.1% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.4% | 4.2% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 97.4% | 97.8% |
| GPT-6 Luna (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 8.5% | 0.0% | 0.0% | 27.7% | 24.5% |
| GPT-6.1 Terra (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 81.1% | 81.5% |
| GPT-6.2 Sol (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 97.1% | 97.8% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 96.2% | 96.1% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 1.6% | 0.0% | 0.0% | 22.9% | 21.9% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.72 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 1.18 (+0.00) |
| GPT-6 Luna (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.50 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.16 (+0.00) | 1.16 (+0.00) |
| GPT-6.1 Terra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.57 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.38 (+0.00) | 1.38 (+0.00) |
| GPT-6.1 Terra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.69 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.34 (+0.00) | 1.35 (+0.00) |
| GPT-6.1 Terra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.58 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.34 (+0.00) | 1.36 (+0.00) |
| GPT-6.2 Sol (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.32 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.24 (+0.00) | 1.25 (+0.00) |
| GPT-6.2 Sol (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.72 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 1.23 (+0.00) |
| GPT-6.2 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 1.26 (+0.00) |
| Gemini 4 Neon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 1.26 (+0.00) |
| Gemini 4 Neon (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.54 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 1.25 (+0.00) |

Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings and O198 published dollar limits; E167): GPT-6 Luna (high) on ChatGPT Pro 500, GPT-6 Luna (medium) on ChatGPT Pro 500, GPT-6.1 Terra (high) on ChatGPT Pro 500, GPT-6.1 Terra (medium) on ChatGPT Pro 500, GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 depend on an owner assumption and are unevaluable there (—), never reselected or replaced by API cost.

### Plan basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 31.2% | 32.4% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 7.7% | 7.1% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 61.0% | 60.3% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |

### Plan basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 97.5% | 98.0% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 100.0% | 100.0% | 99.9% | 100.0% | 100.0% | 89.8% | 88.6% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.2% | 99.2% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 5.4% | 5.2% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 8.1% | 9.1% |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (high) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 81.2% | 82.9% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Gemini 4 Neon (high) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 95.9% | 95.6% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 1.6% | 0.0% | 0.0% | 22.5% | 22.3% |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.33 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 1.25 (+0.00) |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.73 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.24 (+0.00) |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 1.24 (+0.00) |
| Gemini 4 Neon (high) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.29 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.27 (+0.00) | 1.27 (+0.00) |
| Gemini 4 Neon (medium) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.54 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.26 (+0.00) | 1.27 (+0.00) |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 47.4 | GPT-6.2 Sol (medium) | not scenario-supported | 49.6% to 50.8% | UU not met, UH not met, HU not met, HH not met | no |
| quality 47.4 | GPT-6.2 Sol (low) | not scenario-supported | 49.2% to 50.1% | UU not met, UH not met, HU not met, HH not met | no |
| quality 42.6 | GPT-6.2 Sol (low) | not scenario-supported | 48.9% to 50.5% | UU not met, UH not met, HU not met, HH not met | no |
| quality 42.6 | GPT-6.1 Terra (medium) | not scenario-supported | 49.7% to 51.1% | UU not met, UH not met, HU not met, HH not met | no |
| quality 57.3 | GPT-6.2 Sol (high) | not scenario-supported | 49.5% to 50.6% | UU not met, UH not met, HU not met, HH not met | no |
| quality 57.3 | GPT-6.2 Sol (medium) | not scenario-supported | 49.4% to 50.1% | UU not met, UH not met, HU not met, HH not met | no |

### AI Coding Daily ranking: diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 0.38 (interval -0.37 to 1.00), low agreement; panel (10): Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6 Luna (high), GPT-6 Luna (medium), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium).
- **Rank separability (O39, independent-task approximation):** median separation 3.72 value points (API) and 3.72 (Plan); separable adjacent ranks: API 2 of 9, Plan 1 of 9. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; AI Coding Daily: judged points over its eight graded projects read as a binomial share of 80 points (an assumption; the board publishes no error) (O236); Argo-Bench: the mean task score over its 210 tasks read as a binomial share (an assumption; the board states one range for its 95% intervals, ±2 to 8 points, and no row's own error); VulcanBench's published standard error is read as it stands.
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.78 (interval 0.62 to 0.91) on 28 rows. Cognition minus AA: mean -0.4 points, largest 9.5.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset -0.4 points (third party minus AA) — API quality 47.4: GPT-6.2 Sol (low) in all three; API quality 42.6: GPT-6.1 Terra (medium) in all three; API quality 57.3: GPT-6.2 Sol (medium) in all three; Plan quality 47.4: GPT-6.2 Sol (low) in all three; Plan quality 42.6: GPT-6.2 Sol (low) in all three; Plan quality 57.3: GPT-6.2 Sol (medium) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Bob Shell +0.03, Claude Code -0.13, Codex -0.09, DSH +0.31, Devin CLI -0.19, GitHub Copilot -0.30, Grok Build +0.10, Kimi Code CLI +0.16, Mistral Vibe -0.22, Muse Code +0.65, OpenCode -0.16, Pi -0.53, Qwen Code -0.19, ZCode +0.69, mini-swe-agent -0.13); API ranks with each agent's effect removed: GPT-6.2 Sol (high) 1; GPT-6.2 Sol (medium) 2; GPT-6.2 Sol (low) 3; Gemini 4 Neon (high) 4; Gemini 4 Neon (medium) 5; GPT-6.1 Terra (xhigh) 6; GPT-6.1 Terra (high) 7; GPT-6.1 Terra (medium) 8; GPT-6 Luna (high) 9; GPT-6 Luna (medium) 10. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): Gemini 4 Neon (high): Antigravity CLI; GPT-6.2 Sol (high): Codex; GPT-6.2 Sol (medium): Codex; GPT-6.2 Sol (low): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.91 (interval 0.68 to 1.00) on 10 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.91 (interval 0.66 to 1.00) on 10 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.96 (interval 0.78 to 1.00) on 10 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.82 (interval 0.51 to 1.00) on 10 rows.
- **Quality source shares:** AA-run 67%, independent 33%.
- **Non-discriminating leaves:** none.
- **Group drift:** estimated; flagged: none.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)).
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $23.95 to $2,570.72; 7 rows move; largest move 3 (Gemini 4 Neon (high), Gemini 4 Neon (medium)).

- **Basket readiness (E22):** priced leaves cover 50% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: Coding Agent Index, ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 4 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 67% priced quality weight; basket/matched cost-order reversals with separated intervals: 1; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 6 frontier and near-frontier references move API 9 rows move; largest move 3 (GPT-6.1 Terra (medium)) (value points per cost doubling 4.44 vs 3.00 frozen); Plan 6 rows move; largest move 3 (Gemini 4 Neon (medium)) (value points per cost doubling 6.97 vs 4.95 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 45.7 over 6 configurations; cheapest at or above it on the API main workload: GPT-6.2 Sol (low) (confirmed) (compares 7 configurations that can qualify).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (2 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 22.6 against 47.4 / 42.6 / 57.3 frozen; anchors rebuilt from its 2 references move API 7 rows move; largest move 3 (Gemini 4 Neon (high)) (value points per cost doubling 5.46 vs 3.00 frozen); Plan anchors unavailable: fewer than 2 measured references (O157).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 47.4: 6 of 10; quality 42.6: 8 of 10; quality 57.3: 4 of 10; the current population would freeze 47.4 / 42.6 / 57.3; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag. Spacing flag: adjacent bars 4.8 quality points apart at the closest, under the 4.9-point noise margin (O44): the ladder's levels are not statistically distinct, so read the noise-margin companions.
- **Token mix (E208):** 5 selected routes: mix not reported: the measurement publishes no token-category shares; 5 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 47.4: 6 can qualify, 5 confirmed; possibly cheapest GPT-6.2 Sol (medium), GPT-6.2 Sol (low); quality 42.6: 8 can qualify, 7 confirmed; possibly cheapest GPT-6.2 Sol (low), GPT-6.1 Terra (medium); quality 57.3: 4 can qualify, 3 confirmed; possibly cheapest GPT-6.2 Sol (high), GPT-6.2 Sol (medium).
- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 47.4, with the mean score their missing leaves would need: GPT-6.2 Sol (low) (no missing leaf; reporting precision only).
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 47.4: 6 → 6; quality 42.6: 8 → 8; quality 57.3: 4 → 4; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 10; Bug Hunt: Codex CLI 8, Antigravity CLI 2; AI Coding Daily: Codex CLI 8, Antigravity 2; VulcanBench: Codex 8, Antigravity 2.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** Gemini 4 Neon (high) (5 blocked of 966 attempts); GPT-6.2 Sol (high) (14 blocked of 966 attempts); GPT-6.2 Sol (medium) (13 blocked of 966 attempts); GPT-6.2 Sol (low) (6 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| AA-Briefcase | no rank changes | no rank changes | 3.03 |
| GDP.pdf | no rank changes | no rank changes | 3.00 |
| AutomationBench-AA | no rank changes | no rank changes | 3.00 |
| Terminal-Bench 4.1 (AA Index run) | no rank changes | no rank changes | 2.97 |
| FrontierCode 2.0 | no rank changes | no rank changes | 3.01 |
| Terminal-Bench-Science | no rank changes | no rank changes | 2.95 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 82% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) | no rank changes |
| leave-out:terminalBench | 86% | evaluated | 4 rows move; largest move 1 (GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.2 Sol (high), GPT-6.2 Sol (medium)) | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.1 Terra (medium)) |
| leave-out:bugHunt | 90% | evaluated | 3 rows move; largest move 2 (Gemini 4 Neon (medium)) | 3 rows move; largest move 2 (Gemini 4 Neon (high)) |
| leave-out:aiCodingDaily | 92% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) | 2 rows move; largest move 1 (Gemini 4 Neon (high), Gemini 4 Neon (medium)) |
| leave-out:vulcanBench | 90% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (high), GPT-6.2 Sol (low)) | 2 rows move; largest move 1 (Gemini 4 Neon (high), Gemini 4 Neon (medium)) |
| leave-out:gdpPdf | 95% | evaluated | no rank changes | no rank changes |
| leave-out:automationBench | 90% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (medium), GPT-6.1 Terra (xhigh)) | no rank changes |
| leave-out:argoBench | 95% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (medium), GPT-6.1 Terra (xhigh)) | no rank changes |
| leave-out:omniscience | 90% | evaluated | no rank changes | 2 rows move; largest move 1 (Gemini 4 Neon (high), Gemini 4 Neon (medium)) |
| leave-out:hle | 97% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (medium), GPT-6.1 Terra (xhigh)) | no rank changes |
| leave-out:tbScience | 97% | evaluated | no rank changes | no rank changes |
| leave-out:frontierPhysics | 97% | evaluated | no rank changes | no rank changes |
| leave-source-out:Artificial Analysis | 33% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | 2 rows move; largest move 1 (Gemini 4 Neon (medium), GPT-6.1 Terra (xhigh)) | 2 rows move; largest move 1 (Gemini 4 Neon (high), Gemini 4 Neon (medium)) |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | no rank changes |
| api | alternative workload, recalibrated anchors | no rank changes |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | no rank changes |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | no rank changes |

### AI Coding Daily ranking: release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no anchor-eligible row exceeds the clipping allowance (E380: valuation-outside rows are outside G and never hold; see valuationOutsideGate) |
| valuation outside gate (E380) | vacuous | no valuation-outside ranked row beyond an anchor and no rank changed by clipping, on either basis (E380) |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: cost term offsetting (-64% of value variance); Plan: cost term offsetting (-82% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 10 of 10 plan rows carry a possibly-superseded or expired route: gemini-4-neon-high@google-ai-pro, gemini-4-neon-medium@google-ai-pro, gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-sol-high@chatgpt-plus, gpt-6.2-sol-low@chatgpt-plus, gpt-6.2-sol-medium@chatgpt-plus |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 5 of 10 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | passed | no AA cost note names an omitted pricing term |
| valuation-basis gate (E170) | passed | every ranked row is compatible as captured or after evidenced revaluation |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), a staged all-provider plan search (three O71 stages, four from O222, 2026-12-02) (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | not evaluated: no cross-release replay bridge is built (E177) |
| ranking coverage (O166) | fired | ranks 10 of 41 cohort configurations (24%) against 14 of 38 (37%) at v3.13.0; the cohort changed, so the shares are of different cohorts; ranks a smaller share of its cohort than the previous release (O166; informational, no hold) |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: gemini-4-neon, claude-fable-5-2, gpt-6.2-sol, gpt-6.2-sol-xhigh, claude-fable-5-2-xhigh, claude-fable-5-2-high, muse-ember-1-1, muse-ember-1-1-high, muse-ember-1-1-xhigh, gpt-6-luna-low, claude-opus-5-6-high, claude-opus-5-6-low, claude-opus-5-6, claude-opus-5-6-medium, claude-opus-5-6-xhigh, claude-sonnet-5-6-high, claude-sonnet-5-6-low, claude-sonnet-5-6, claude-sonnet-5-6-medium, gpt-6.1-sol, gpt-6.2-astra-high, gpt-6.2-astra, gpt-6.2-astra-medium, gpt-6.2-astra-xhigh, gpt-6.3-astra-high, gpt-6.3-astra-low, gpt-6.3-astra, gpt-6.3-astra-medium, gpt-6.3-astra-persistent, gpt-6.3-astra-xhigh, tencent-hy4-flash |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |


## Basket cost by component

USD at API rates for the exact configuration; "—" marks a component without an exact cost.

| Configuration | Coding Agent Index | ITBench-AA | AA-Briefcase | GDP.pdf | AutomationBench-AA | Terminal-Bench 4.1 (AA Index run) | FrontierCode 2.0 | Terminal-Bench-Science | Basket cost | Missing admitted components |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Muse Ember 1.1 (max) | $24.93 | — | $6.88 | $1.27 | $1.37 | $9.32 | $8.35 | $19.01 | $46.20 | none |
| Muse Ember 1.1 (xhigh) | — | — | $7.06 | $1.14 | $1.25 | $7.91 | $6.84 | $15.61 | $39.79 | none |
| Muse Ember 1.1 (high) | — | — | $7.38 | $0.81 | $1.15 | $6.88 | $5.15 | $11.77 | $33.15 | none |
| GPT-6.2 Sol (high) | $245.96 | — | $72.17 | $9.01 | $22.53 | $50.86 | $86.85 | $103.48 | $344.89 | none |
| GPT-6.2 Sol (medium) | $184.12 | — | $47.75 | $6.32 | $19.75 | $44.71 | $60.42 | $72.10 | $251.05 | none |
| GPT-6.2 Sol (xhigh) | $289.16 | — | $91.75 | $11.94 | $25.34 | $61.64 | $105.79 | $104.14 | $400.59 | none |
| GPT-6.2 Sol (max) | $391.46 | — | $142.46 | $15.52 | $28.60 | $85.37 | $171.30 | $171.73 | $615.00 | none |
| Gemini 4 Neon (high) | $1,319.22 | — | $384.57 | $63.13 | $149.56 | $324.70 | $648.39 | $698.81 | $2,269.16 | none |
| Gemini 4 Neon (xhigh) | $2,210.49 | — | $608.91 | $106.90 | $233.23 | $441.97 | $1,141.55 | $1,297.72 | $3,830.28 | none |
| Gemini 4 Neon (medium) | — | — | $197.27 | $34.70 | $86.32 | $192.99 | $319.95 | $344.82 | $1,176.05 | none |
| GPT-6.2 Sol (low) | $104.73 | — | $16.44 | $3.33 | $13.79 | $23.10 | $29.51 | $28.58 | $114.75 | none |
| Claude Fable 5.2 (high) | $2,417.20 | — | $1,409.28 | $87.20 | $243.06 | $888.94 | $1,271.86 | $1,699.67 | $5,600.01 | none |
| GPT-6.1 Terra (high) | — | — | $25.08 | $5.08 | $13.10 | $28.88 | $51.72 | $43.06 | $166.92 | none |
| Claude Fable 5.2 (max) | $14,240.29 | — | $5,400.99 | $428.62 | $529.88 | $2,105.76 | $5,725.38 | $3,168.87 | $17,359.50 | none |
| GPT-6.1 Terra (xhigh) | — | — | $36.93 | $7.66 | $15.31 | $43.36 | $75.27 | $72.80 | $251.33 | none |
| GPT-6.1 Terra (medium) | — | — | $16.72 | $3.66 | $11.70 | $18.19 | $33.99 | $26.48 | $110.75 | none |
| Claude Fable 5.2 (xhigh) | $4,981.11 | — | $2,599.26 | $145.59 | $300.24 | $1,373.60 | $2,826.64 | $2,178.31 | $9,423.64 | none |
| GPT-6 Luna (medium) | — | — | $3.01 | $0.60 | $1.61 | $5.16 | $7.43 | $10.13 | $27.95 | none |
| GPT-6 Luna (high) | — | — | $5.66 | $0.99 | $1.95 | $8.74 | $12.10 | $20.68 | $50.12 | none |
| GPT-6 Luna (low) | — | — | $0.55 | $0.23 | $0.67 | $0.36 | $0.97 | $0.54 | $3.33 | none |

### Valuation basis

Valuation-basis gate (E170): 17 compatible as captured, 3 valuation basis unverified (flagged: Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), Claude Fable 5.2 (high)). AA's Index category costs reconcile exactly with the prices AA displays for each configuration at capture, so its applied prices are the prices in force at the release cutoff. Token metering (E176): 20 not published per configuration; AA values cached input at live measurements of each model's typical cache-hit rate. Source intervals (E174): terminalBench: captured, level 95% (tbench.ai: "The whiskers span the 95% confidence interval").

## Plan route selection

The Plan amount is the selected multiple times the cash paid for the fee period (E166), typed by what the measurement establishes; it is not capacity unless it says so. The multiple values only the measured workload's API-equivalent consumption; other plan features are not valued.

| Configuration | Selected route | Plan amount | Basket runs per fee period | Identification | Plan cost (USD per basket run) | Flags | Selection reason |
|---|---|---|---|---|---:|---|---|
| Muse Ember 1.1 (max) | Muse Code Power $50 · Muse Ember 1.1 · owner measurement counted as a concordant report pair (O234) (11.48×, estimate) | fee not established: identified target-workload capacity | — | set-identified | $4.23 | valuation basis unverified; observed-usage multiple; full utilisation not established | higher identification class |
| Muse Ember 1.1 (xhigh) | Muse Code Power $50 · Muse Ember 1.1 (xhigh) · labelled assumption (donor muse-code-power-muse-ember-1-1-owner-reading, E372) (10.92×, assumption) | $546 per month: assumed API-equivalent consumption (owner-named transfer) from muse-code-power-muse-ember-1-1-owner-reading | 13.72 per month | unidentified | $3.64 | workload-unmatched; owner-named transfer (assumption); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Muse Ember 1.1 (high) | Muse Code Power $50 · Muse Ember 1.1 (high) · labelled assumption (donor muse-code-power-muse-ember-1-1-owner-reading, E372) (10.92×, assumption) | $546 per month: assumed API-equivalent consumption (owner-named transfer) from muse-code-power-muse-ember-1-1-owner-reading | 16.47 per month | unidentified | $3.04 | workload-unmatched; owner-named transfer (assumption); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.2 Sol (high) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.68 per month | unidentified | $29.44 | workload-unmatched; possibly-superseded; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Sol (medium) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.93 per month | unidentified | $21.43 | workload-unmatched; possibly-superseded; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Sol (xhigh) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.58 per month | unidentified | $34.19 | workload-unmatched; possibly-superseded; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| GPT-6.2 Sol (max) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 0.38 per month | unidentified | $52.49 | workload-unmatched; possibly-superseded; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| Gemini 4 Neon (high) | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | $558 per month: observed eligible consumption (capacity not established) | 0.25 per month | unidentified | $81.24 | workload-unmatched; possibly-superseded; valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| Gemini 4 Neon (xhigh) | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | $558 per month: observed eligible consumption (capacity not established) | 0.15 per month | unidentified | $137.14 | workload-unmatched; possibly-superseded; valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| Gemini 4 Neon (medium) | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | $558 per month: observed eligible consumption (capacity not established) | 0.47 per month | unidentified | $42.11 | workload-unmatched; possibly-superseded; valuation basis unverified; observed-usage multiple; full utilisation not established | only remaining eligible route |
| GPT-6.2 Sol (low) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) | 2.04 per month | unidentified | $9.79 | workload-unmatched; possibly-superseded; valuation basis unverified; observed-usage multiple; full utilisation not established | higher evidence grade |
| Claude Fable 5.2 (high) | Claude Ultra $200 · common Claude assumption (Wokey, O235) (42.77×, assumption) | $8,554 per month: assumed API-equivalent consumption (owner-named transfer) from claude-max20x-wokey-o235 | 1.53 per month | unidentified | $130.93 | workload-unmatched; owner-named transfer (assumption); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Terra (high) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 32.27 per month | unidentified | $15.50 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Fable 5.2 (max) | Claude Ultra $200 · common Claude assumption (Wokey, O235) (42.77×, assumption) | $8,554 per month: assumed API-equivalent consumption (owner-named transfer) from claude-max20x-wokey-o235 | 0.49 per month | unidentified | $405.88 | workload-unmatched; owner-named transfer (assumption); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Terra (xhigh) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 21.43 per month | unidentified | $23.33 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6.1 Terra (medium) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 48.63 per month | unidentified | $10.28 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| Claude Fable 5.2 (xhigh) | Claude Ultra $200 · common Claude assumption (Wokey, O235) (42.77×, assumption) | $8,554 per month: assumed API-equivalent consumption (owner-named transfer) from claude-max20x-wokey-o235 | 0.91 per month | unidentified | $220.33 | workload-unmatched; owner-named transfer (assumption); valuation basis unverified; observed-usage multiple; full utilisation not established | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (medium) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 192.68 per month | unidentified | $2.59 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (high) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 107.47 per month | unidentified | $4.65 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |
| GPT-6 Luna (low) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis | 1617.83 per month | unidentified | $0.31 | workload-unmatched; owner-named transfer (assumption); possibly-superseded; measured inside an acknowledged accounting-fault window (O91, O92); valuation basis unverified | larger observed multiple (observed-workload multiple — target-workload ordering not identified) |

### Route alternatives

Every admissible route-measurement pair in comparator order (E171) and the comparator's pick with the selected pair removed (E179). A larger displayed multiple is arithmetic on the measured workload, never a claim that the route is cheaper on the scored workload. Workday-feasible multiple (E15), for the 20 routed rows: not evaluated: no evidenced quota schema for this route.

| Configuration | Admissible pairs | Unidentified | Pairs (multiple, status) | Leave-selected-out choice |
|---|---:|---:|---|---|
| Muse Ember 1.1 (max) | 2 | 1 | muse-code-power-muse-ember-1-1-owner-reading (10.92×, selected); opencode-go-muse-ember-1-1-dollar-limit (6×, not selected by the comparator) | opencode-go-muse-ember-1-1-dollar-limit (6×, value 54.68) |
| Muse Ember 1.1 (xhigh) | 2 | 2 | muse-code-power-muse-ember-1-1-xhigh-assumption (10.92×, selected); opencode-go-muse-ember-1-1-xhigh-dollar-limit (6×, not selected by the comparator) | opencode-go-muse-ember-1-1-xhigh-dollar-limit (6×, value 54.09) |
| Muse Ember 1.1 (high) | 2 | 2 | muse-code-power-muse-ember-1-1-high-assumption (10.92×, selected); opencode-go-muse-ember-1-1-high-dollar-limit (6×, not selected by the comparator) | opencode-go-muse-ember-1-1-high-dollar-limit (6×, value 53.15) |
| GPT-6.2 Sol (high) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-high-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-high-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-high-common-gpt-assumption (10.772×, value 53.40) |
| GPT-6.2 Sol (medium) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-medium-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-medium-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-medium-common-gpt-assumption (10.772×, value 53.40) |
| GPT-6.2 Sol (xhigh) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-xhigh-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-xhigh-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-xhigh-common-gpt-assumption (10.772×, value 52.89) |
| GPT-6.2 Sol (max) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-common-gpt-assumption (10.772×, value 52.25) |
| Gemini 4 Neon (high) | 1 | 1 | google-ai-pro-gemini-4-neon-user-reports#m1 (27.9304×, selected) | none: the configuration would leave the Plan ranking (O224) |
| Gemini 4 Neon (xhigh) | 1 | 1 | google-ai-pro-gemini-4-neon-user-reports#m1 (27.9304×, selected) | none: the configuration would leave the Plan ranking (O224) |
| Gemini 4 Neon (medium) | 1 | 1 | google-ai-pro-gemini-4-neon-user-reports#m1 (27.9304×, selected) | none: the configuration would leave the Plan ranking (O224) |
| GPT-6.2 Sol (low) | 5 | 5 | chatgpt-plus-gpt-6.2-sol-user-reports#m1 (11.7155×, selected); chatgpt-pro500-gpt-6.2-sol-low-common-gpt-assumption (10.772×, not selected by the comparator); chatgpt-pro100-gpt-6.2-sol-low-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.2-sol-low-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.2-sol-low-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro500-gpt-6.2-sol-low-common-gpt-assumption (10.772×, value 49.83) |
| Claude Fable 5.2 (high) | 2 | 2 | claude-max20x-claude-fable-5-2-high-common-opus55-assumption (42.77×, selected); claude-max5x-claude-fable-5-2-high-common-opus55-assumption (34.0167×, not selected by the comparator) | claude-max5x-claude-fable-5-2-high-common-opus55-assumption (34.0167×, value 46.72) |
| GPT-6.1 Terra (high) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-high-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-high-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-high-common-gpt-assumption (10.55×, value 47.36) |
| Claude Fable 5.2 (max) | 2 | 2 | claude-max20x-claude-fable-5-2-common-opus55-assumption (42.77×, selected); claude-max5x-claude-fable-5-2-common-opus55-assumption (34.0167×, not selected by the comparator) | claude-max5x-claude-fable-5-2-common-opus55-assumption (34.0167×, value 47.31) |
| GPT-6.1 Terra (xhigh) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-xhigh-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-xhigh-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-xhigh-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-xhigh-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-xhigh-common-gpt-assumption (10.55×, value 47.13) |
| GPT-6.1 Terra (medium) | 4 | 4 | chatgpt-pro500-gpt-6.1-terra-medium-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6.1-terra-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6.1-terra-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6.1-terra-medium-common-gpt-assumption (8.1×, not selected by the comparator) | chatgpt-pro100-gpt-6.1-terra-medium-common-gpt-assumption (10.55×, value 46.86) |
| Claude Fable 5.2 (xhigh) | 2 | 2 | claude-max20x-claude-fable-5-2-xhigh-common-opus55-assumption (42.77×, selected); claude-max5x-claude-fable-5-2-xhigh-common-opus55-assumption (34.0167×, not selected by the comparator) | claude-max5x-claude-fable-5-2-xhigh-common-opus55-assumption (34.0167×, value 44.89) |
| GPT-6 Luna (medium) | 5 | 5 | chatgpt-pro500-gpt-6-luna-medium-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-medium-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-medium-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-medium-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-medium-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-medium-common-gpt-assumption (10.55×, value 38.42) |
| GPT-6 Luna (high) | 5 | 5 | chatgpt-pro500-gpt-6-luna-high-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-high-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-high-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-high-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-high-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-high-common-gpt-assumption (10.55×, value 38.35) |
| GPT-6 Luna (low) | 5 | 5 | chatgpt-pro500-gpt-6-luna-low-common-gpt-assumption (10.772×, selected); chatgpt-pro100-gpt-6-luna-low-common-gpt-assumption (10.55×, not selected by the comparator); chatgpt-pro200-gpt-6-luna-low-common-gpt-assumption (10.42×, not selected by the comparator); chatgpt-plus-gpt-6-luna-low-common-gpt-assumption (8.1×, not selected by the comparator); opencode-go-gpt-6-luna-low-dollar-limit (1.5×, not selected by the comparator) | chatgpt-pro100-gpt-6-luna-low-common-gpt-assumption (10.55×, value 34.09) |

### Route brackets (O144, O146)

A plan meter counts tokens (O126), so a multiple measured on one model or effort is worth the target's price per metered token over the donor's: a Claude transfer (O144) is bracketed by the two models' list prices over the registry's shared token mix, and a same-model cross-effort route (O146) by the two configurations' own Intelligence Index token mixes. Each row is rescored at M × min(1, r) and M × max(1, r) with every other row at its displayed value. ChatGPT transfers are not bracketed (Codex credits are priced per model at API parity, O144). Scores and ranks are unchanged.

0 rows bracketed; 0 change Plan rank within their bracket. Not computable: Claude Fable 5.2 (high), Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh).

| Plan row | Rule | Price ratio r | Multiple range | Plan value range | Plan rank range |
|---|---|---:|---|---|---|

### Plan allowance report cells (O71, O81)

80 cells; 0 pass. A cell on a plan the Plan ranking does not list is evidence only (O85).

Routes that keep counting after the 30-day window because their reports were admitted at an earlier release (O127): chatgpt-plus-gpt-6.2-sol-user-reports (admitted 2026-12-03), chatgpt-plus-gpt-6.2-astra-user-reports (admitted 2026-12-03) and google-ai-pro-gemini-4-neon-user-reports (admitted 2026-12-03).

| Provider | Plan | Model | Unit | Region | Eligible reports | Verdict |
|---|---|---|---|---|---|---|
| Anthropic | Claude (plan redacted) (not listed) | claude-opus-5-5 | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max (tier not stated; "a Max plan") (not listed) | claude-opus-5-5 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max (tier unstated) (not listed) | claude-opus-5-5 | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | Claude Fable 5.2 | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | Claude Fable 5.2 | week | global | 0 of 5 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | — | week | global | 0 of 6 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | claude-opus-5-5 | 5h | global | 0 of 2 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max 20x | claude-opus-5-5 | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | claude-opus-5-5 | week | global | 0 of 17 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x | claude-sonnet-5-5 | week | global | 0 of 2 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 20x / Ultra (not listed) | claude-opus-5-5 | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | Claude Fable 5.2 | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | — | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | claude-haiku-5-5 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max 5x | claude-opus-5-5 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Max 5x | claude-opus-5-5 | month | global | 0 of 2 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | claude-opus-5-5 | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Max 5x | claude-sonnet-5-5 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Pro | Claude Fable 5.2 | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Pro | — | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Pro | claude-opus-5-5 | 5h | global | 0 of 9 | fails: a 5-hour figure never converts to a billing period (O82) |
| Anthropic | Claude Pro | claude-opus-5-5 | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Pro | claude-opus-5-5 | week | global | 0 of 9 | fails: 0 non-provisional report(s) in the current partition |
| Anthropic | Claude Team Premium (not listed) | claude-opus-5-5 | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Google | Google AI (tier unstated) (not listed) | gemini-4-argon | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Google | Google AI Pro | Gemini 4 Neon | week | global | 1 of 5 | fails: 1 non-provisional report(s) in the current partition |
| Google | Google AI Pro | gemini-4-argon | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| Google | Google AI Pro | gemini-4-hydrogen | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Google | Google AI Ultra 20x | gemini-4-carbon | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Google | Google AI Ultra 20x | gemini-4-carbon | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Google | Google AI Ultra 5x | Gemini 4 Neon | month | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Google | Google AI Ultra 5x | gemini-4-argon | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Google | Google AI Ultra 5x | gemini-4-argon | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| Google | Google AI Ultra 5x | gemini-4-carbon | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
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
| Meta | Muse Code Everyday | Muse Ember 1.1 | week | global | 1 of 1 | fails: 1 non-provisional report(s) in the current partition |
| Meta | Muse Code Everyday | muse-ember | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| Meta | Muse Code Power | Muse Ember 1.1 | week | global | 1 of 1 | fails: 1 non-provisional report(s) in the current partition |
| MiniMax | MiniMax M Plan (tier unstated) (not listed) | minimax-m3-1-flash | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| MiniMax | MiniMax Token Plan Max (legacy) (not listed) | minimax-m3-1-flash | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| MiniMax | MiniMax Token Plan Max (legacy) (not listed) | minimax-m3-1-flash | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| MiniMax | MiniMax Token Plan lowest tier (legacy) (not listed) | minimax-m3-1-flash | 5h | global | 0 of 1 | fails: a 5-hour figure never converts to a billing period (O82) |
| MiniMax | MiniMax lowest tier ("lite") (not listed) | — | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT (legacy account, tier unstated) (not listed) | GPT-6.1 Sol | week | global | 0 of 1 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Plus | GPT-6.1 Sol | 5h | global | 0 of 4 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | GPT-6.1 Sol | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Plus | GPT-6.2 Astra | 5h | global | 0 of 2 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | GPT-6.2 Astra | week | global | 1 of 3 | fails: 1 non-provisional report(s) in the current partition |
| OpenAI | ChatGPT Plus | GPT-6.2 Sol | 5h | global | 0 of 5 | fails: a 5-hour figure never converts to a billing period (O82) |
| OpenAI | ChatGPT Plus | GPT-6.2 Sol | week | global | 0 of 3 | fails: 0 non-provisional report(s) in the current partition |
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
| Muse Ember 1.1 (max) | measured, target-workload identified | muse-code-power-muse-ember-1-1-owner-reading | $4.23 | 57.76 | 1 |
| GPT-6.2 Sol (high) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $29.44 | 53.83 | 2 |
| GPT-6.2 Sol (medium) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $21.43 | 53.83 | 3 |
| GPT-6.2 Sol (xhigh) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $34.19 | 53.32 | 4 |
| GPT-6.2 Sol (max) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $52.49 | 52.68 | 5 |
| Gemini 4 Neon (high) | measured, target-workload unmatched | google-ai-pro-gemini-4-neon-user-reports#m1 | $81.24 | 52.45 | 6 |
| Gemini 4 Neon (xhigh) | measured, target-workload unmatched | google-ai-pro-gemini-4-neon-user-reports#m1 | $137.14 | 50.98 | 7 |
| Gemini 4 Neon (medium) | measured, target-workload unmatched | google-ai-pro-gemini-4-neon-user-reports#m1 | $42.11 | 50.76 | 8 |
| GPT-6.2 Sol (low) | measured, target-workload unmatched | chatgpt-plus-gpt-6.2-sol-user-reports#m1 | $9.79 | 50.26 | 9 |
| Claude Fable 5.2 (high) | no measured route | — | — | — | — |
| Claude Fable 5.2 (max) | no measured route | — | — | — | — |
| Claude Fable 5.2 (xhigh) | no measured route | — | — | — | — |
| GPT-6 Luna (high) | no measured route | — | — | — | — |
| GPT-6 Luna (low) | no measured route | — | — | — | — |
| GPT-6 Luna (medium) | no measured route | — | — | — | — |
| GPT-6.1 Terra (high) | no measured route | — | — | — | — |
| GPT-6.1 Terra (medium) | no measured route | — | — | — | — |
| GPT-6.1 Terra (xhigh) | no measured route | — | — | — | — |
| Muse Ember 1.1 (high) | no measured route | — | — | — | — |
| Muse Ember 1.1 (xhigh) | no measured route | — | — | — | — |

#### Measured-evidence calibration (diagnostic)

References: each workload's measured-only rows with complete cost evidence are the references: c_L = cheapest / 2, c_H = dearest x 2 (diagnostic only; the official anchors are unchanged). Status: evaluated.

- Workload `9c122a3ecb672aae`: measured anchors $2.12 to $274.27 from Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh), Muse Ember 1.1 (max); anchor ratio 129.7 against the official 129.7. Official Plan anchors are set by Muse Ember 1.1 (max) on Muse Code Power (concordant reports) at the low end and Gemini 4 Neon (xhigh) on Google AI Pro (concordant reports) at the high end.

| Configuration | Value on official Plan anchors | Value on measured anchors | Rank change |
|---|---:|---:|---:|
| GPT-6.2 Sol (high) | 53.83 | 53.83 | 0 |
| GPT-6.2 Sol (low) | 50.26 | 50.26 | 0 |
| GPT-6.2 Sol (max) | 52.68 | 52.68 | 0 |
| GPT-6.2 Sol (medium) | 53.83 | 53.83 | 0 |
| GPT-6.2 Sol (xhigh) | 53.32 | 53.32 | 0 |
| Gemini 4 Neon (high) | 52.45 | 52.45 | 0 |
| Gemini 4 Neon (medium) | 50.76 | 50.76 | 0 |
| Gemini 4 Neon (xhigh) | 50.98 | 50.98 | 0 |
| Muse Ember 1.1 (max) | 57.76 | 57.76 | 0 |

Pairwise reversals: none. Largest value change: 0.00 points.

## Interval outputs

**API basis, main workload: frontier.** Not evaluable: none. Competing without a label of its own (E183): Claude Fable 5.2 (max): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (high): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (xhigh): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record.

| Configuration | Possible frontier | Definite frontier | Definite counterexample | Possible frontier blocked by |
|---|---|---|---|---|
| Gemini 4 Neon (high) | certified | certified | — | — |
| Gemini 4 Neon (xhigh) | certified | certified | — | — |
| GPT-6.2 Sol (max) | certified | certified | — | — |
| GPT-6.2 Sol (high) | certified | certified | — | — |
| GPT-6.2 Sol (xhigh) | certified | certified | — | — |
| Gemini 4 Neon (medium) | disproved | disproved | GPT-6.2 Sol (max) | GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (xhigh) |
| GPT-6.2 Sol (medium) | certified | certified | — | — |
| Muse Ember 1.1 (max) | certified | certified | — | — |
| GPT-6.1 Terra (xhigh) | disproved | disproved | GPT-6.2 Sol (medium) | GPT-6.2 Sol (medium), Muse Ember 1.1 (max), Muse Ember 1.1 (xhigh) |
| Muse Ember 1.1 (high) | certified | certified | — | — |
| GPT-6.2 Sol (low) | disproved | disproved | Muse Ember 1.1 (max) | Muse Ember 1.1 (max), Muse Ember 1.1 (xhigh) |
| Muse Ember 1.1 (xhigh) | certified | certified | — | — |
| GPT-6.1 Terra (high) | disproved | disproved | Muse Ember 1.1 (max) | Muse Ember 1.1 (max), Muse Ember 1.1 (high), GPT-6.2 Sol (low), Muse Ember 1.1 (xhigh) |
| GPT-6.1 Terra (medium) | disproved | disproved | Muse Ember 1.1 (max) | Muse Ember 1.1 (max), Muse Ember 1.1 (high), Muse Ember 1.1 (xhigh) |
| GPT-6 Luna (high) | disproved | disproved | Muse Ember 1.1 (max) | Muse Ember 1.1 (max), Muse Ember 1.1 (high), Muse Ember 1.1 (xhigh) |
| GPT-6 Luna (low) | certified | certified | — | — |
| GPT-6 Luna (medium) | certified | certified | — | — | Safety-refusal flags (O63; costs and scores unchanged) on these rows: Gemini 4 Neon (high) (5 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (high) (14 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (xhigh) (22 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.57 on 20 configurations, uncertain agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

**API basis, main workload: cheapest at or above quality 48.4** (lower-median displayed quality of the non-provisional cohort configurations at freeze (E192; headline bar)). Status certified; confirmed cheapest: none.

Configurations that can be confirmed to qualify: 7 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 8 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| Gemini 4 Neon (high) | 13.2 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 14.8 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 10.5 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 8.1 | certified | certified | disproved |
| GPT-6.2 Sol (xhigh) | 8.4 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 6.4 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 5.9 | certified | certified | certified |
| Muse Ember 1.1 (max) | 0.0 | disproved | certified | certified |
| GPT-6.1 Terra (xhigh) | -2.3 | disproved | disproved | disproved |
| Muse Ember 1.1 (high) | -4.3 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -4.2 | disproved | disproved | disproved |
| Muse Ember 1.1 (xhigh) | -1.8 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -4.8 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -8.3 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -25.1 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -36.3 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -29.0 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 43.6** (lower-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: Muse Ember 1.1 (high).

Configurations that can be confirmed to qualify: 12 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 13 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| Gemini 4 Neon (high) | 18.0 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 19.6 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 15.3 | certified | certified | disproved |
| GPT-6.2 Sol (high) | 12.9 | certified | certified | disproved |
| GPT-6.2 Sol (xhigh) | 13.2 | certified | certified | disproved |
| Gemini 4 Neon (medium) | 11.2 | certified | certified | disproved |
| GPT-6.2 Sol (medium) | 10.7 | certified | certified | disproved |
| Muse Ember 1.1 (max) | 4.8 | certified | certified | disproved |
| GPT-6.1 Terra (xhigh) | 2.5 | certified | certified | disproved |
| Muse Ember 1.1 (high) | 0.5 | certified | certified | certified |
| GPT-6.2 Sol (low) | 0.6 | certified | certified | disproved |
| Muse Ember 1.1 (xhigh) | 3.0 | certified | certified | disproved |
| GPT-6.1 Terra (high) | 0.0 | disproved | certified | disproved |
| GPT-6.1 Terra (medium) | -3.5 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -20.3 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -31.5 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -24.2 | disproved | disproved | disproved |

**API basis, main workload: cheapest at or above quality 58.8** (upper-quartile displayed quality of the non-provisional cohort configurations at freeze (O34)). Status certified; confirmed cheapest: GPT-6.2 Sol (max).

Configurations that can be confirmed to qualify: 3 (confirmation needs the full-composite lower bound, with missing leaves at 0, to clear the bar; O25). Cheaper same-family configurations on AA's chart that were not evaluated (not ranked in this ranking: lacking its full benchmark set, or not plotted on or near the frontier; E201c, O51): none.

Bar comparison: compares 3 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315). The bar is a displayed-quality level; qualification tests each row's full-composite bounds, so a row above the bar on displayed quality can still fail to qualify confirmed when leaves are missing (E198).

| Configuration | Displayed quality − bar | Confirmed qualifies | Possibly qualifies | Possibly cheapest |
|---|---:|---|---|---|
| Gemini 4 Neon (high) | 2.8 | certified | certified | disproved |
| Gemini 4 Neon (xhigh) | 4.4 | certified | certified | disproved |
| GPT-6.2 Sol (max) | 0.1 | certified | certified | certified |
| GPT-6.2 Sol (high) | -2.3 | disproved | disproved | disproved |
| GPT-6.2 Sol (xhigh) | -2.0 | disproved | disproved | disproved |
| Gemini 4 Neon (medium) | -4.0 | disproved | disproved | disproved |
| GPT-6.2 Sol (medium) | -4.5 | disproved | disproved | disproved |
| Muse Ember 1.1 (max) | -10.4 | disproved | disproved | disproved |
| GPT-6.1 Terra (xhigh) | -12.7 | disproved | disproved | disproved |
| Muse Ember 1.1 (high) | -14.7 | disproved | disproved | disproved |
| GPT-6.2 Sol (low) | -14.6 | disproved | disproved | disproved |
| Muse Ember 1.1 (xhigh) | -12.2 | disproved | disproved | disproved |
| GPT-6.1 Terra (high) | -15.2 | disproved | disproved | disproved |
| GPT-6.1 Terra (medium) | -18.7 | disproved | disproved | disproved |
| GPT-6 Luna (high) | -35.4 | disproved | disproved | disproved |
| GPT-6 Luna (low) | -46.7 | disproved | disproved | disproved |
| GPT-6 Luna (medium) | -39.4 | disproved | disproved | disproved |

**Plan basis, main workload:** not evaluated (no row has FullCost and an identified M_W (E61/E67)).

## Scenario shares

The scenario panel is the 20 rows scored on the main workload (E96, E266).

Frequencies over 10,000 scenarios per run (seed 20261228); streams are defined in [methodology.md](methodology.md#uncertainty-outputs). S1T adds benchmark sampling noise under an independent-task approximation (O39); the other streams exclude it, and every stream excludes correlated-task, harness and attempt effects (E155).

### API basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (high) | 0.0% | 0.0% | 8.0% | 0.0% | 0.0% | 21.5% | 21.3% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 50.9% | 100.0% | 100.0% | 24.3% | 25.2% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.0% | 9.0% |
| GPT-6.2 Sol (xhigh) | 0.0% | 0.0% | 1.1% | 0.0% | 0.0% | 16.9% | 17.6% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.1% | 1.1% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.5% | 0.6% |
| Muse Ember 1.1 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.5% |
| Muse Ember 1.1 (max) | 0.0% | 0.0% | 40.0% | 0.0% | 0.0% | 20.0% | 19.6% |
| Muse Ember 1.1 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.1% | 5.1% |

### API basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 93.3% | 100.0% | 100.0% | 56.9% | 57.1% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 97.9% | 100.0% | 100.0% | 59.8% | 61.3% |
| GPT-6.2 Sol (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 34.6% | 34.4% |
| GPT-6.2 Sol (xhigh) | 0.0% | 0.0% | 44.9% | 0.0% | 0.0% | 49.9% | 51.7% |
| Gemini 4 Neon (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 8.0% | 8.7% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.5% | 5.0% |
| Muse Ember 1.1 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.3% | 3.9% |
| Muse Ember 1.1 (max) | 100.0% | 100.0% | 58.3% | 100.0% | 100.0% | 55.7% | 53.8% |
| Muse Ember 1.1 (xhigh) | 0.0% | 0.0% | 5.6% | 0.0% | 0.0% | 26.4% | 24.0% |

### API basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.0% | 1.1% |
| Claude Fable 5.2 (max) | 0.0% | 0.0% | 41.5% | 0.0% | 0.0% | 40.8% | 41.3% |
| Claude Fable 5.2 (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.2% | 3.6% |
| GPT-6 Luna (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6 Luna (low) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6 Luna (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GPT-6.1 Terra (high) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.7% |
| GPT-6.1 Terra (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.1 Terra (xhigh) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 82.6% | 82.7% |
| GPT-6.2 Sol (low) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.4% | 1.6% |
| GPT-6.2 Sol (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 73.2% | 73.7% |
| GPT-6.2 Sol (medium) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.5% | 99.4% |
| GPT-6.2 Sol (xhigh) | 100.0% | 100.0% | 95.5% | 100.0% | 100.0% | 52.8% | 53.0% |
| Gemini 4 Neon (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 87.6% | 87.3% |
| Gemini 4 Neon (medium) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.4% | 1.2% |
| Gemini 4 Neon (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 75.5% | 76.2% |
| Muse Ember 1.1 (high) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Muse Ember 1.1 (max) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 76.4% | 78.1% |
| Muse Ember 1.1 (xhigh) | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 86.5% | 86.4% |

### API basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 1.19 (+0.00) |
| Claude Fable 5.2 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.36 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.18 (+0.00) |
| Claude Fable 5.2 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.44 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.19 (+0.00) |
| GPT-6 Luna (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.40 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.90 (+0.00) | 0.89 (+0.00) |
| GPT-6 Luna (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.51 (+0.00) | 0.50 (+0.00) |
| GPT-6 Luna (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.28 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 0.75 (+0.00) | 0.76 (+0.00) |
| GPT-6.1 Terra (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.60 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 1.19 (+0.00) |
| GPT-6.1 Terra (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.67 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.14 (+0.00) |
| GPT-6.1 Terra (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.56 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.19 (+0.00) | 1.17 (+0.00) |
| GPT-6.2 Sol (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 1.21 (+0.00) |
| GPT-6.2 Sol (low) | 0.00 (+0.00) | 0.00 (+0.00) | 1.45 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.18 (+0.00) |
| GPT-6.2 Sol (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.07 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 1.23 (+0.00) |
| GPT-6.2 Sol (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 1.21 (+0.00) |
| GPT-6.2 Sol (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 1.22 (+0.00) |
| Gemini 4 Neon (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.29 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.14 (+0.00) |
| Gemini 4 Neon (medium) | 0.00 (+0.00) | 0.00 (+0.00) | 1.49 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.16 (+0.00) |
| Gemini 4 Neon (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.25 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 1.14 (+0.00) |
| Muse Ember 1.1 (high) | 0.00 (+0.00) | 0.00 (+0.00) | 1.45 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 1.20 (+0.00) |
| Muse Ember 1.1 (max) | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.23 (+0.00) |
| Muse Ember 1.1 (xhigh) | 0.00 (+0.00) | 0.00 (+0.00) | 1.41 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.22 (+0.00) | 1.20 (+0.00) |

Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings and O198 published dollar limits; E167): Claude Fable 5.2 (high) on Claude Max 20x, Claude Fable 5.2 (max) on Claude Max 20x, Claude Fable 5.2 (xhigh) on Claude Max 20x, GPT-6 Luna (high) on ChatGPT Pro 500, GPT-6 Luna (low) on ChatGPT Pro 500, GPT-6 Luna (medium) on ChatGPT Pro 500, GPT-6.1 Terra (high) on ChatGPT Pro 500, GPT-6.1 Terra (medium) on ChatGPT Pro 500, GPT-6.1 Terra (xhigh) on ChatGPT Pro 500, Muse Ember 1.1 (high) on Muse Code Power, Muse Ember 1.1 (xhigh) on Muse Code Power depend on an owner assumption and are unevaluable there (—), never reselected or replaced by API cost.

### Plan basis: rank 1

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.9% | 0.9% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.9% | 1.1% |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 0.4% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Muse Ember 1.1 (high) on Muse Code Power | 0.0% | — | — | — | — | — | — |
| Muse Ember 1.1 (max) on Muse Code Power | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 97.8% | 97.5% |
| Muse Ember 1.1 (xhigh) on Muse Code Power | 0.0% | — | — | — | — | — | — |

### Plan basis: rank 3 or better

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 59.4% | 59.1% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.4% |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 21.4% | 21.8% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 0.0% | 100.0% | 99.7% | 100.0% | 100.0% | 59.9% | 59.5% |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 41.6% | 41.5% |
| Gemini 4 Neon (high) on Google AI Pro | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 14.8% | 15.6% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.1% | 0.9% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.2% | 1.2% |
| Muse Ember 1.1 (high) on Muse Code Power | 100.0% | — | — | — | — | — | — |
| Muse Ember 1.1 (max) on Muse Code Power | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.9% |
| Muse Ember 1.1 (xhigh) on Muse Code Power | 100.0% | — | — | — | — | — | — |

### Plan basis: on the frontier

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 100.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.0% | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 82.3% | 83.3% |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.0% | 2.8% |
| GPT-6.2 Sol (max) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 72.9% | 72.1% |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 99.5% | 99.3% |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 100.0% | 100.0% | 95.2% | 100.0% | 100.0% | 53.1% | 53.5% |
| Gemini 4 Neon (high) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 87.0% | 87.0% |
| Gemini 4 Neon (medium) on Google AI Pro | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 8.6% | 8.3% |
| Gemini 4 Neon (xhigh) on Google AI Pro | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 76.4% | 76.4% |
| Muse Ember 1.1 (high) on Muse Code Power | 100.0% | — | — | — | — | — | — |
| Muse Ember 1.1 (max) on Muse Code Power | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Muse Ember 1.1 (xhigh) on Muse Code Power | 100.0% | — | — | — | — | — | — |

### Plan basis: value-score dispersion (SD; covariance term)

| Configuration | S0 | S1 | S2 | S1 endpoint-heavy | S1M | S1T | S1T recentred |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (high) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (max) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| Claude Fable 5.2 (xhigh) on Claude Max 20x | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (low) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6 Luna (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (high) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (medium) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.1 Terra (xhigh) on ChatGPT Pro 500 | 0.00 (+0.00) | — | — | — | — | — | — |
| GPT-6.2 Sol (high) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 1.20 (+0.00) |
| GPT-6.2 Sol (low) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.46 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.17 (+0.00) |
| GPT-6.2 Sol (max) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.07 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.20 (+0.00) | 1.22 (+0.00) |
| GPT-6.2 Sol (medium) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.18 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 1.22 (+0.00) |
| GPT-6.2 Sol (xhigh) on ChatGPT Plus | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.23 (+0.00) | 1.21 (+0.00) |
| Gemini 4 Neon (high) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.29 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.15 (+0.00) | 1.14 (+0.00) |
| Gemini 4 Neon (medium) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.49 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.17 (+0.00) | 1.16 (+0.00) |
| Gemini 4 Neon (xhigh) on Google AI Pro | 0.00 (+0.00) | 0.00 (+0.00) | 1.24 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.14 (+0.00) | 1.14 (+0.00) |
| Muse Ember 1.1 (high) on Muse Code Power | 0.00 (+0.00) | — | — | — | — | — | — |
| Muse Ember 1.1 (max) on Muse Code Power | 0.00 (+0.00) | 0.00 (+0.00) | 1.37 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) | 1.21 (+0.00) | 1.22 (+0.00) |
| Muse Ember 1.1 (xhigh) on Muse Code Power | 0.00 (+0.00) | — | — | — | — | — | — |

### Named S2 specification branches

- **Bug Hunt harness band (E19)** (S2): unevaluable; the captured tbench.ai leaderboard lists no configuration under two or more agents, so no cross-agent spread exists
- **cache-hit variation (E34)** (S2): unevaluable; AA's published cost embeds its cache-pricing protocol; varying the cache-hit rate needs each basket component's cache-read and uncached-input demand, which AA publishes only for the whole Index (E157)
- **first-party list versus cross-provider median price rule (E122)** (S2): unevaluable; AA publishes one price per configuration under its own rule; the alternative rule's prices are not captured

### Cheapest-above-the-bar labels (API basis)

The 90% rule's error bound holds per published event (candidate and kernel assignment); it is not corrected across the listed candidates (E198). Each kernel assignment code gives the kernel used for the candidate and the competitors, in that order (U uniform, H endpoint-heavy; a quality-level bar has no reference rows, so it takes no letter); the label needs every assignment met.

| Bar | Candidate | Reading | Frequency range | Kernel assignments | Label |
|---|---|---|---|---|---|
| quality 48.4 | GPT-6.2 Sol (medium) | not scenario-supported | 48.9% to 50.3% | UU not met, UH not met, HU not met, HH not met | no |
| quality 48.4 | Muse Ember 1.1 (max) | not scenario-supported | 49.6% to 50.1% | UU not met, UH not met, HU not met, HH not met | no |
| quality 43.6 | Muse Ember 1.1 (high) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes |
| quality 58.8 | GPT-6.2 Sol (max) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes | Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.57 on 20 configurations, uncertain agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.

## Diagnostics

- **Terminal-Bench cross-source agreement (AA's mini-SWE-agent run against tbench.ai):** undefined (panel too small); 0 rows take the leaf from tbench.ai (gap fill).
- **Workload cross-check (E41, mandatory diagnostic):** Terminal-Bench 4.1 cost per solved task on AA's own execution against basket cost: τ_b 0.57 (interval 0.11 to 0.98), uncertain agreement; panel (20): Claude Fable 5.2 (max), Claude Fable 5.2 (high), Claude Fable 5.2 (xhigh), Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), GPT-6 Luna (high), GPT-6 Luna (low), GPT-6 Luna (medium), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh), Muse Ember 1.1 (max), Muse Ember 1.1 (high), Muse Ember 1.1 (xhigh).
- **Rank separability (O39, independent-task approximation):** median separation 3.30 value points (API) and 3.29 (Plan); separable adjacent ranks: API 1 of 19, Plan 2 of 19. Assumptions: tasks are independent and each leaf's score is a mean over its published task count (a binomial leaf drawn from its Jeffreys posterior Beta(k + 1/2, n - k + 1/2), O142; plug-in SDs with the proportion (k + 1/2) / (n + 1), I28); attempts averaged within a task and tasks shared across models are ignored, so the noise is approximate; AA-Omniscience: each of 3,000 questions scores +1, 0 or -1, with the shares from AA's accuracy and hallucination rate; AI Coding Daily: judged points over its eight graded projects read as a binomial share of 80 points (an assumption; the board publishes no error) (O236); Argo-Bench: the mean task score over its 210 tasks read as a binomial share (an assumption; the board states one range for its 95% intervals, ±2 to 8 points, and no row's own error); VulcanBench's published standard error is read as it stands.
- **FrontierCode against Cognition:** FrontierCode 2.0 cross-source agreement (AA against Cognition, exact model and effort; E234, O153): Kendall tau 0.78 (interval 0.62 to 0.91) on 28 rows. Cognition minus AA: mean -0.4 points, largest 9.5.
- **Gap-fill removal (E234, diagnostic):** no ranked row has a leaf from another party or the provider.
- **Bar results without the gap fills (E234, sensitivity; labels unchanged):** cheapest displayed row as published, with fills removed, and with third-party fills third-party fills minus the signed mean offset -0.4 points (third party minus AA) — API quality 48.4: Muse Ember 1.1 (max) in all three; API quality 43.6: Muse Ember 1.1 (high) in all three; API quality 58.8: GPT-6.2 Sol (max) in all three; Plan quality 48.4: Muse Ember 1.1 (max) in all three; Plan quality 43.6: Muse Ember 1.1 (high) in all three; Plan quality 58.8: GPT-6.2 Sol (max) in all three.
- **Harness cost (O123, S2 stress):** agent effects on log cost (Bob Shell +0.03, Claude Code -0.13, Codex -0.09, DSH +0.31, Devin CLI -0.19, GitHub Copilot -0.30, Grok Build +0.10, Kimi Code CLI +0.16, Mistral Vibe -0.22, Muse Code +0.65, OpenCode -0.16, Pi -0.53, Qwen Code -0.19, ZCode +0.69, mini-swe-agent -0.13); API ranks with each agent's effect removed: GPT-6.2 Sol (max) 1; GPT-6.2 Sol (high) 2; Muse Ember 1.1 (max) 3; GPT-6.2 Sol (xhigh) 4; GPT-6.2 Sol (medium) 5; Muse Ember 1.1 (xhigh) 6; Gemini 4 Neon (high) 7; Gemini 4 Neon (xhigh) 8; Muse Ember 1.1 (high) 9; Claude Fable 5.2 (max) 10; Gemini 4 Neon (medium) 11; GPT-6.2 Sol (low) 12; Claude Fable 5.2 (high) 13; Claude Fable 5.2 (xhigh) 14; GPT-6.1 Terra (xhigh) 15; GPT-6.1 Terra (high) 16; GPT-6.1 Terra (medium) 17; GPT-6 Luna (high) 18; GPT-6 Luna (low) 19; GPT-6 Luna (medium) 20. Coding Agent Index agents (each part of its costed configuration; none is the run behind the FrontierCode or Terminal-Bench leaf): Gemini 4 Neon (high): Antigravity CLI; Gemini 4 Neon (xhigh): Antigravity CLI; Claude Fable 5.2 (max): Claude Code; GPT-6.2 Sol (max): Codex; GPT-6.2 Sol (high): Codex; GPT-6.2 Sol (xhigh): Codex; Claude Fable 5.2 (xhigh): Claude Code; Claude Fable 5.2 (high): Claude Code; GPT-6.2 Sol (medium): Codex; Muse Ember 1.1 (max): Muse Code; GPT-6.2 Sol (low): Codex.
- **Quality agreement:** quality agreement (matched-panel sensitivity): Kendall tau 0.61 (interval 0.31 to 0.82) on 20 rows.
- **Quality-substitution value agreement (API):** quality-substitution value agreement, api basis (matched-panel sensitivity): Kendall tau 0.75 (interval 0.56 to 0.89) on 20 rows.
- **Quality-substitution value agreement (Plan):** quality-substitution value agreement, plan basis (matched-panel sensitivity): Kendall tau 0.85 (interval 0.71 to 0.97) on 20 rows.
- **Disjoint-evidence agreement:** disjoint-evidence agreement (restricted evidence comparison, not an eligible ranking): Kendall tau 0.49 (interval 0.19 to 0.74) on 20 rows.
- **Quality source shares:** AA-run 77%, independent 22%.
- **Non-discriminating leaves:** none.
- **Group drift:** estimated; flagged: none.
- **Omniscience abstention sensitivity** (z_pen = max(0, I)): 11 rows move; largest move 3 (Muse Ember 1.1 (max)).
- **Anchor stability:** trimmed anchors (P10 / 2 and P90 x 2 (diagnostic only)) give $15.53 to $3,226.59; 18 rows move; largest move 6 (GPT-6.2 Sol (max), Muse Ember 1.1 (high)).

- **Basket readiness (E22):** priced leaves cover 61% of nominal quality weight (AutomationBench-AA, FrontierCode 2.0, GDP.pdf (AA), Terminal-Bench-Science 0.1, Terminal-Bench 4.1 (AA run)); pending components: Coding Agent Index, ITBench-AA.
- **SWE cost companion (O14, diagnostic):** 11 rows evaluated; flagged far from the median ratio: none.
- **Matched-cost diagnostic (E55):** evaluated at 78% priced quality weight; basket/matched cost-order reversals with separated intervals: 2; rank-gap warnings: 0.
- **Frontier-families anchors (E187, diagnostic):** anchors rebuilt from the 13 frontier and near-frontier references move API no rank changes (value points per cost doubling 2.05 vs 2.05 frozen); Plan no rank changes (value points per cost doubling 3.56 vs 3.56 frozen).
- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 46.6 over 14 configurations; cheapest at or above it on the API main workload: not unique; possibly Muse Ember 1.1 (max), Muse Ember 1.1 (xhigh) (compares 9 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315)).
- **One row per family (E205, diagnostic; the frozen ladder and anchors stay primary):** with each family's primary configuration only (6 rows in the one-row-per-family bar population), the ladder (headline, lower quartile, upper quartile) would be 48.4 / 43.6 / 56.8 against 48.4 / 43.6 / 58.8 frozen; anchors rebuilt from its 5 references move API 18 rows move; largest move 6 (GPT-6.2 Sol (max), Muse Ember 1.1 (high)) (value points per cost doubling 2.75 vs 2.05 frozen); Plan no rank changes (value points per cost doubling 3.56 vs 3.56 frozen).
- **Ladder over scored rows (I28, sensitivity; the frozen ladder stays primary):** the bar population keeps full-benchmark rows that have no cost; today every such row has a cost, so the ladder is unchanged.
- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 48.4: 11 of 20; quality 43.6: 16 of 20; quality 58.8: 6 of 20; the current population would freeze 48.4 / 43.6 / 58.8; lifetime until the next anchor re-freeze or methodology version, whichever comes first; no staleness flag.
- **Token mix (E208):** 14 selected routes: mix not reported: the measurement publishes no token-category shares; 6 selected routes: mix unidentified: the basket's token-category shares are set-identified only (E124), so the L1 test (above 0.30 flags mix-unmatched) is not computed.
- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, quality 48.4: 8 can qualify, 7 confirmed; possibly cheapest GPT-6.2 Sol (medium), Muse Ember 1.1 (max); quality 43.6: 13 can qualify, 12 confirmed; Muse Ember 1.1 (high) confirmed cheapest; quality 58.8: 3 can qualify, 3 confirmed; GPT-6.2 Sol (max) confirmed cheapest.
- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 48.4, with the mean score their missing leaves would need: Muse Ember 1.1 (max) (no missing leaf; reporting precision only).
- **Common leaf set (E226, diagnostic; scores unchanged):** without the leaves fewer than 90% of the ranking's ranked rows have (none), API no rank changes; Plan no rank changes; rows reaching each bar: quality 48.4: 11 → 11; quality 43.6: 16 → 16; quality 58.8: 6 → 6; rows whose displayed quality differs from common-leaf quality by more than one cost doubling's worth: none.
- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 20; Bug Hunt: Codex CLI 11, Antigravity CLI 3, Claude Code 3, Muse Code / Meta API 3; VulcanBench: Codex 11, Antigravity 3, Claude Code 3, Muse Code 3.
- **Coding Agent Index safety refusals (O63, flagged; costs and scores unchanged):** Gemini 4 Neon (high) (5 blocked of 966 attempts); Claude Fable 5.2 (max) (63 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Sol (max) (25 blocked of 966 attempts); GPT-6.2 Sol (high) (14 blocked of 966 attempts); GPT-6.2 Sol (xhigh) (22 blocked of 966 attempts); Claude Fable 5.2 (xhigh) (55 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); Claude Fable 5.2 (high) (51 finished by Claude Opus 4.8 or Claude Opus 5 of 966 attempts); GPT-6.2 Sol (medium) (13 blocked of 966 attempts); GPT-6.2 Sol (low) (6 blocked of 966 attempts).

### Leave-one-component-out cost family (E172)

Each admitted basket unit removed in turn, scored on anchors rebuilt by the freeze rule (rank changes against the primary ranking; quality held fixed).

| Removed component | API rank changes | Plan rank changes | API value points per cost doubling |
|---|---|---|---:|
| AA-Briefcase | 2 rows move; largest move 1 (GPT-6.2 Sol (xhigh), Muse Ember 1.1 (max)) | no rank changes | 2.05 |
| GDP.pdf | no rank changes | no rank changes | 2.04 |
| AutomationBench-AA | 4 rows move; largest move 1 (GPT-6 Luna (high), GPT-6 Luna (low), GPT-6.2 Sol (xhigh), Muse Ember 1.1 (max)) | 4 rows move; largest move 2 (Claude Fable 5.2 (max), GPT-6.1 Terra (medium)) | 2.02 |
| Terminal-Bench 4.1 (AA Index run) | 7 rows move; largest move 2 (Muse Ember 1.1 (max)) | 4 rows move; largest move 1 (Claude Fable 5.2 (max), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium)) | 2.06 |
| FrontierCode 2.0 | 4 rows move; largest move 1 (Claude Fable 5.2 (high), Claude Fable 5.2 (xhigh), GPT-6.2 Sol (xhigh), Muse Ember 1.1 (max)) | 5 rows move; largest move 3 (Claude Fable 5.2 (high)) | 2.06 |
| Terminal-Bench-Science | 6 rows move; largest move 2 (GPT-6.2 Sol (max), Muse Ember 1.1 (max)) | 7 rows move; largest move 2 (GPT-6.1 Terra (high)) | 2.11 |

### Subset rows: paired bridge and missing spend (E10, E173)

No row is scored on a subset workload.

### Deletion sensitivity

| Branch | Retained nominal weight | Status | API rank changes | Plan rank changes |
|---|---:|---|---|---|
| leave-out:frontierCode | 79% | evaluated | 12 rows move; largest move 2 (GPT-6.2 Sol (max), GPT-6.2 Sol (medium), Muse Ember 1.1 (max), Muse Ember 1.1 (xhigh)) | 8 rows move; largest move 2 (Claude Fable 5.2 (max), GPT-6.1 Terra (high)) |
| leave-out:terminalBench | 83% | evaluated | 11 rows move; largest move 3 (GPT-6.2 Sol (xhigh), Muse Ember 1.1 (max)) | 13 rows move; largest move 4 (GPT-6.1 Terra (medium)) |
| leave-out:bugHunt | 88% | evaluated | 16 rows move; largest move 4 (GPT-6.2 Sol (low)) | 13 rows move; largest move 2 (Claude Fable 5.2 (max)) |
| leave-out:vulcanBench | 90% | evaluated | 10 rows move; largest move 2 (GPT-6.2 Sol (low), Muse Ember 1.1 (xhigh)) | 4 rows move; largest move 1 (Claude Fable 5.2 (max), Gemini 4 Neon (high), GPT-6.1 Terra (high), GPT-6.2 Sol (max)) |
| leave-out:gdpPdf | 93% | evaluated | 9 rows move; largest move 2 (Muse Ember 1.1 (xhigh)) | 6 rows move; largest move 1 (Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), Gemini 4 Neon (high), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.2 Sol (max)) |
| leave-out:automationBench | 87% | evaluated | 9 rows move; largest move 2 (Muse Ember 1.1 (high)) | 8 rows move; largest move 2 (Gemini 4 Neon (xhigh), GPT-6.2 Sol (low)) |
| leave-out:omniscience | 90% | evaluated | 10 rows move; largest move 2 (GPT-6.1 Terra (xhigh), Muse Ember 1.1 (max)) | 4 rows move; largest move 1 (Claude Fable 5.2 (max), GPT-6 Luna (high), GPT-6 Luna (medium), GPT-6.1 Terra (xhigh)) |
| leave-out:hle | 97% | evaluated | 11 rows move; largest move 2 (GPT-6.1 Terra (xhigh), Muse Ember 1.1 (max), Muse Ember 1.1 (high)) | 9 rows move; largest move 2 (Claude Fable 5.2 (max)) |
| leave-out:tbScience | 97% | evaluated | 10 rows move; largest move 2 (GPT-6.1 Terra (xhigh), Muse Ember 1.1 (max)) | 10 rows move; largest move 2 (Claude Fable 5.2 (max), GPT-6.1 Terra (medium)) |
| leave-out:frontierPhysics | 97% | evaluated | 2 rows move; largest move 1 (Claude Fable 5.2 (xhigh), GPT-6.1 Terra (xhigh)) | 6 rows move; largest move 1 (Claude Fable 5.2 (max), GPT-6 Luna (high), GPT-6 Luna (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium)) |
| leave-source-out:Artificial Analysis | 22% | not identifiable under the coverage rule | — | — |
| basket-scope | 83% | evaluated | 13 rows move; largest move 2 (Claude Fable 5.2 (high), Claude Fable 5.2 (xhigh), GPT-6.1 Terra (high), GPT-6.1 Terra (xhigh), Muse Ember 1.1 (max), Muse Ember 1.1 (high), Muse Ember 1.1 (xhigh)) | 9 rows move; largest move 2 (Claude Fable 5.2 (max), Claude Fable 5.2 (high), GPT-6.1 Terra (xhigh)) |

### Cost-component removal (Terminal-Bench 4.1 (AA Index run): evaluated)

| Basis | Run | Rank changes |
|---|---|---|
| api | cost-component removal, original anchors | 7 rows move; largest move 2 (Muse Ember 1.1 (max)) |
| api | alternative workload, recalibrated anchors | 7 rows move; largest move 2 (Muse Ember 1.1 (max)) |
| plan | cost-component removal, original anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 7 rows move; largest move 2 (Claude Fable 5.2 (max)) |
| plan | alternative workload, recalibrated anchors; fixed-multiple arithmetic stress (not identified Plan economics for the altered workload) | 4 rows move; largest move 1 (Claude Fable 5.2 (max), GPT-6.1 Terra (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium)) |

## Release gates

| Rule | Status | Detail |
|---|---|---|
| clip gate (E20) | passed | no anchor-eligible row exceeds the clipping allowance (E380: valuation-outside rows are outside G and never hold; see valuationOutsideGate) |
| valuation outside gate (E380) | fired | valuation-outside rows beyond an anchor on api: claude-fable-5-2, claude-fable-5-2-xhigh (2 beyond; allowance max(1, 10% of 20 ranked rows on the basis) = 2); clipped and unclipped ranks differ for: claude-fable-5-2, claude-fable-5-2-xhigh; informational review only (E380), never holds a release; valuation-outside rows beyond an anchor on plan: claude-fable-5-2@claude-max-20x (1 beyond; allowance max(1, 10% of 20 ranked rows on the basis) = 2); clipped and unclipped ranks differ for: claude-fable-5-2@claude-max-20x; informational review only (E380), never holds a release |
| cost influence flag (E91) | passed | cost not discriminating (< 10%); informational only; beta never changes (O2) |
| realised influence (E272) | fired | API: cost term offsetting (-44% of value variance); Plan: cost term offsetting (-23% of value variance); informational only, beta never changes (O2) |
| quality influence flag (E126) | passed | quality not discriminating (cost share > 90%); informational only |
| subset scoring (O17) | vacuous | subset rows scored on their own workload and anchors |
| partial component flag (E37) | vacuous | AA declined- or missing-task markers, or an Index reconstruction that misses AA's total (E209) |
| route dominance filter (E88) | vacuous | certifiably dearer routes set aside |
| Plan exploratory label (E61) | fired | fewer than half of Plan rows have an identified M_W |
| Plan evidence lifecycle and change detection (E18, E151, E269, O77, O79) | fired | 14 of 20 plan rows carry a possibly-superseded or expired route: gemini-4-neon-high@google-ai-pro, gemini-4-neon-medium@google-ai-pro, gemini-4-neon@google-ai-pro, gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-sol-high@chatgpt-plus, gpt-6.2-sol-low@chatgpt-plus, gpt-6.2-sol-medium@chatgpt-plus, gpt-6.2-sol-xhigh@chatgpt-plus, gpt-6.2-sol@chatgpt-plus |
| acknowledged accounting-fault windows (O91, O92, O93, O95, O96) | fired | 6 of 20 plan rows rest on a measurement inside an acknowledged fault window; they stay selected and yield to two concordant user reports for their own model and plan, and the transfers resting on them follow: gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500 |
| AA cost omits a pricing term (O94, O98, O100, O106, O108, O109, O114) | passed | no AA cost note names an omitted pricing term |
| valuation-basis gate (E170) | fired | rows outside the scored valuation outcomes: claude-fable-5-2, claude-fable-5-2-high, claude-fable-5-2-xhigh |
| source clocks and evidence freshness (O59, O60, O65, E211, E216, E217, E218) | passed | every capture is within its age gate and none after the cutoff unless its source predates the cutoff's day; the build stops otherwise |
| build-stopping evidence gates (O64, O69, O71, O75, O99, O100, O101, O103, O105-O111, E195, E204, E225) | passed | the Coding Agent Index manifest (O64), the Terminal-Bench agent list (E225), cutoff-day row dates (O69), a staged all-provider plan search (three O71 stages, four from O222, 2026-12-02) (O71, O75), the typed change records behind every route flag and partition split, which also produce each route's label and blocking dates within its launch- and schedule-bounded span (O99, O101, O105, O107, O110, O111), the register of AA notes covering every captured one, with the chart's inventory and duplicate-entry checks, the post-O103 capture notes, the basket-chart labels and chart-level notes' named rows (O100, O103, O106, O108) and the frontier path checks (E195, E204) hold; the build stops otherwise |
| score swing gate (E177) | vacuous | not evaluated: no cross-release replay bridge is built (E177) |
| ranking coverage (O166) | fired | ranks 20 of 41 cohort configurations (49%) against 29 of 38 (76%) at v3.13.0; the cohort changed, so the shares are of different cohorts; ranks a smaller share of its cohort than the previous release (O166; informational, no hold) |
| anchor migration (E184) | vacuous | no main-workload migration deferred |
| frozen admission (O169) | vacuous | every frozen component still meets the admission threshold |
| configuration map coverage | passed | every cohort row has a configuration-map entry |
| quality clipping audit (E110) | passed | saturation disclosed; domain violations block the build |
| full benchmark set (O36, O38) | fired | listed, not ranked: claude-opus-5-6-high, claude-opus-5-6-low, claude-opus-5-6, claude-opus-5-6-medium, claude-opus-5-6-xhigh, claude-sonnet-5-6-high, claude-sonnet-5-6-low, claude-sonnet-5-6, claude-sonnet-5-6-medium, gpt-6.1-sol, gpt-6.2-astra-high, gpt-6.2-astra, gpt-6.2-astra-medium, gpt-6.2-astra-xhigh, gpt-6.3-astra-high, gpt-6.3-astra-low, gpt-6.3-astra, gpt-6.3-astra-medium, gpt-6.3-astra-persistent, gpt-6.3-astra-xhigh, tencent-hy4-flash |
| missing-leaf rules (O8 provisional, E198b, E201b, E219, E221, E226) | vacuous | no ranked row has a missing leaf (O36) |
| S1M interval stream (E145) | vacuous | dormant: no ranked leaf carries a published confidence interval since O37, so S1M equals S1 (E236) |
| provider-claim label denial (E233) | vacuous | no row has a provider-claimed leaf |
| scenario outputs current (E72) | passed | scenario input hash matches the scored inputs |
