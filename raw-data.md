# ValueRank v3.12.0 Raw Data

**Updated:** December 17, 2026 · methodology 3.11.0

Every input behind the published scores, with the artifact and locator that holds it. Generated from the committed snapshots in [data/](data/); nothing here is edited by hand.

## Quality leaf inputs

| Configuration | Leaf | Raw value | Unit | Score z | Evaluated configuration / agent | Evidence |
|---|---|---:|---|---:|---|---|
| GPT-6.2 Sol (medium) | FrontierCode 2.0 | 0.413984848484848 | fraction | 41.40 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-medium].model.frontierCode20` |
| GPT-6.2 Sol (medium) | Terminal-Bench 4.1 (AA run) | 53.5353535353535 | percent | 53.54 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-medium].model.terminalBench41` |
| GPT-6.2 Sol (medium) | Bug Hunt Bench | 95.0 | bugs fixed, planted plus unplanted (O163, O170) | 68.25 | GPT-6.2 Sol (medium effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=gpt-6.2-sol-medium].fixedOf105 + models[modelId=gpt-6.2-sol-medium].extras` |
| GPT-6.2 Sol (medium) | VulcanBench Frontier v4 (archived) | 88.9414 | percent | 88.94 | GPT-6.2 Sol (medium) | `data/swe_tracks.json` `records[modelId=gpt-6.2-sol-medium, leaf=vulcanBench].value` |
| GPT-6.2 Sol (medium) | GDP.pdf (AA) | 0.292 | fraction | 29.20 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-medium].model.gdpPdfAllPass` |
| GPT-6.2 Sol (medium) | AutomationBench-AA | 0.7028139746749251 | fraction | 70.28 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-medium].model.automationBenchPartialScore` |
| GPT-6.2 Sol (medium) | AA-Omniscience v1.1 | 34.2 | AA Omniscience Index | 67.10 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-medium].model.omniscience` |
| GPT-6.2 Sol (medium) | HLE-Diamond | 0.507 | fraction | 50.70 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-medium].model.hleDiamond` |
| GPT-6.2 Sol (medium) | Terminal-Bench-Science 0.1 | 0.604761904761905 | fraction | 60.48 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-medium].model.terminalBenchScience` |
| GPT-6.2 Sol (medium) | CritPt v2 (hard subset) | 0.64 | fraction | 64.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-medium].model.critptAgenticHard` |
| GPT-6.2 Sol (high) | FrontierCode 2.0 | 0.40224898989899 | fraction | 40.22 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-high].model.frontierCode20` |
| GPT-6.2 Sol (high) | Terminal-Bench 4.1 (AA run) | 58.0808080808081 | percent | 58.08 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-high].model.terminalBench41` |
| GPT-6.2 Sol (high) | Bug Hunt Bench | 102.4 | bugs fixed, planted plus unplanted (O163, O170) | 73.56 | GPT-6.2 Sol (high effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=gpt-6.2-sol-high].fixedOf105 + models[modelId=gpt-6.2-sol-high].extras` |
| GPT-6.2 Sol (high) | VulcanBench Frontier v4 (archived) | 88.8619 | percent | 88.86 | GPT-6.2 Sol (high) | `data/swe_tracks.json` `records[modelId=gpt-6.2-sol-high, leaf=vulcanBench].value` |
| GPT-6.2 Sol (high) | GDP.pdf (AA) | 0.288 | fraction | 28.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-high].model.gdpPdfAllPass` |
| GPT-6.2 Sol (high) | AutomationBench-AA | 0.6985330673395808 | fraction | 69.85 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-high].model.automationBenchPartialScore` |
| GPT-6.2 Sol (high) | AA-Omniscience v1.1 | 38.3 | AA Omniscience Index | 69.15 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-high].model.omniscience` |
| GPT-6.2 Sol (high) | HLE-Diamond | 0.583 | fraction | 58.30 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-high].model.hleDiamond` |
| GPT-6.2 Sol (high) | Terminal-Bench-Science 0.1 | 0.676190476190476 | fraction | 67.62 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-high].model.terminalBenchScience` |
| GPT-6.2 Sol (high) | CritPt v2 (hard subset) | 0.615 | fraction | 61.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-high].model.critptAgenticHard` |
| GPT-6.2 Sol (xhigh) | FrontierCode 2.0 | 0.427523484848485 | fraction | 42.75 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-xhigh].model.frontierCode20` |
| GPT-6.2 Sol (xhigh) | Terminal-Bench 4.1 (AA run) | 55.050505050505 | percent | 55.05 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-xhigh].model.terminalBench41` |
| GPT-6.2 Sol (xhigh) | Bug Hunt Bench | 101.3 | bugs fixed, planted plus unplanted (O163, O170) | 72.77 | GPT-6.2 Sol (xhigh effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=gpt-6.2-sol-xhigh].fixedOf105 + models[modelId=gpt-6.2-sol-xhigh].extras` |
| GPT-6.2 Sol (xhigh) | VulcanBench Frontier v4 (archived) | 89.0059 | percent | 89.01 | GPT-6.2 Sol (extra-high) | `data/swe_tracks.json` `records[modelId=gpt-6.2-sol-xhigh, leaf=vulcanBench].value` |
| GPT-6.2 Sol (xhigh) | GDP.pdf (AA) | 0.284 | fraction | 28.40 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-xhigh].model.gdpPdfAllPass` |
| GPT-6.2 Sol (xhigh) | AutomationBench-AA | 0.705524736092306 | fraction | 70.55 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-xhigh].model.automationBenchPartialScore` |
| GPT-6.2 Sol (xhigh) | AA-Omniscience v1.1 | 38.6 | AA Omniscience Index | 69.30 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-xhigh].model.omniscience` |
| GPT-6.2 Sol (xhigh) | HLE-Diamond | 0.618 | fraction | 61.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-xhigh].model.hleDiamond` |
| GPT-6.2 Sol (xhigh) | Terminal-Bench-Science 0.1 | 0.666666666666667 | fraction | 66.67 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-xhigh].model.terminalBenchScience` |
| GPT-6.2 Sol (xhigh) | CritPt v2 (hard subset) | 0.625 | fraction | 62.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-xhigh].model.critptAgenticHard` |
| GPT-6.2 Sol (max) | FrontierCode 2.0 | 0.443797727272727 | fraction | 44.38 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol].model.frontierCode20` |
| GPT-6.2 Sol (max) | Terminal-Bench 4.1 (AA run) | 60.1010101010101 | percent | 60.10 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol].model.terminalBench41` |
| GPT-6.2 Sol (max) | Bug Hunt Bench | 110.7 | bugs fixed, planted plus unplanted (O163, O170) | 79.53 | GPT-6.2 Sol (max effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=gpt-6.2-sol].fixedOf105 + models[modelId=gpt-6.2-sol].extras` |
| GPT-6.2 Sol (max) | VulcanBench Frontier v4 (archived) | 88.7438 | percent | 88.74 | GPT-6.2 Sol (max) | `data/swe_tracks.json` `records[modelId=gpt-6.2-sol, leaf=vulcanBench].value` |
| GPT-6.2 Sol (max) | GDP.pdf (AA) | 0.3 | fraction | 30.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol].model.gdpPdfAllPass` |
| GPT-6.2 Sol (max) | AutomationBench-AA | 0.7127833267998683 | fraction | 71.28 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol].model.automationBenchPartialScore` |
| GPT-6.2 Sol (max) | AA-Omniscience v1.1 | 40.36666666666667 | AA Omniscience Index | 70.18 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol].model.omniscience` |
| GPT-6.2 Sol (max) | HLE-Diamond | 0.64 | fraction | 64.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol].model.hleDiamond` |
| GPT-6.2 Sol (max) | Terminal-Bench-Science 0.1 | 0.676190476190476 | fraction | 67.62 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol].model.terminalBenchScience` |
| GPT-6.2 Sol (max) | CritPt v2 (hard subset) | 0.625 | fraction | 62.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol].model.critptAgenticHard` |
| Gemini 4 Neon (high) | FrontierCode 2.0 | 0.432772727272727 | fraction | 43.28 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-high].model.frontierCode20` |
| Gemini 4 Neon (high) | Terminal-Bench 4.1 (AA run) | 63.636363636363605 | percent | 63.64 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-high].model.terminalBench41` |
| Gemini 4 Neon (high) | Bug Hunt Bench | 100.80000000000001 | bugs fixed, planted plus unplanted (O163, O170) | 72.41 | Gemini 4 Neon (high effort, Antigravity CLI 1.5.20) - mean of 5 | `data/bug_hunt.json` `models[modelId=gemini-4-neon-high].fixedOf105 + models[modelId=gemini-4-neon-high].extras` |
| Gemini 4 Neon (high) | VulcanBench Frontier v4 (archived) | 87.8685 | percent | 87.87 | Gemini 4 Neon (high) | `data/swe_tracks.json` `records[modelId=gemini-4-neon-high, leaf=vulcanBench].value` |
| Gemini 4 Neon (high) | GDP.pdf (AA) | 0.334 | fraction | 33.40 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-high].model.gdpPdfAllPass` |
| Gemini 4 Neon (high) | AutomationBench-AA | 0.792440904479822 | fraction | 79.24 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-high].model.automationBenchPartialScore` |
| Gemini 4 Neon (high) | AA-Omniscience v1.1 | 53.766666666666666 | AA Omniscience Index | 76.88 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-high].model.omniscience` |
| Gemini 4 Neon (high) | HLE-Diamond | 0.684 | fraction | 68.40 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-high].model.hleDiamond` |
| Gemini 4 Neon (high) | Terminal-Bench-Science 0.1 | 0.657142857142857 | fraction | 65.71 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-high].model.terminalBenchScience` |
| Gemini 4 Neon (high) | CritPt v2 (hard subset) | 0.59 | fraction | 59.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-high].model.critptAgenticHard` |
| GPT-6.2 Sol (low) | FrontierCode 2.0 | 0.313682323232323 | fraction | 31.37 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-low].model.frontierCode20` |
| GPT-6.2 Sol (low) | Terminal-Bench 4.1 (AA run) | 37.878787878787904 | percent | 37.88 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-low].model.terminalBench41` |
| GPT-6.2 Sol (low) | Bug Hunt Bench | 64.7 | bugs fixed, planted plus unplanted (O163, O170) | 46.48 | GPT-6.2 Sol (low effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=gpt-6.2-sol-low].fixedOf105 + models[modelId=gpt-6.2-sol-low].extras` |
| GPT-6.2 Sol (low) | VulcanBench Frontier v4 (archived) | 88.436 | percent | 88.44 | GPT-6.2 Sol (low) | `data/swe_tracks.json` `records[modelId=gpt-6.2-sol-low, leaf=vulcanBench].value` |
| GPT-6.2 Sol (low) | GDP.pdf (AA) | 0.286 | fraction | 28.60 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-low].model.gdpPdfAllPass` |
| GPT-6.2 Sol (low) | AutomationBench-AA | 0.6323411367140339 | fraction | 63.23 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-low].model.automationBenchPartialScore` |
| GPT-6.2 Sol (low) | AA-Omniscience v1.1 | 24.766666666666666 | AA Omniscience Index | 62.38 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-low].model.omniscience` |
| GPT-6.2 Sol (low) | HLE-Diamond | 0.345 | fraction | 34.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-low].model.hleDiamond` |
| GPT-6.2 Sol (low) | Terminal-Bench-Science 0.1 | 0.371428571428571 | fraction | 37.14 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-low].model.terminalBenchScience` |
| GPT-6.2 Sol (low) | CritPt v2 (hard subset) | 0.58 | fraction | 58.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-sol-low].model.critptAgenticHard` |
| Gemini 4 Neon (medium) | FrontierCode 2.0 | 0.369268434343434 | fraction | 36.93 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-medium].model.frontierCode20` |
| Gemini 4 Neon (medium) | Terminal-Bench 4.1 (AA run) | 55.050505050505 | percent | 55.05 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-medium].model.terminalBench41` |
| Gemini 4 Neon (medium) | Bug Hunt Bench | 68.3 | bugs fixed, planted plus unplanted (O163, O170) | 49.07 | Gemini 4 Neon (medium effort, Antigravity CLI 1.5.20) - mean of 3 | `data/bug_hunt.json` `models[modelId=gemini-4-neon-medium].fixedOf105 + models[modelId=gemini-4-neon-medium].extras` |
| Gemini 4 Neon (medium) | VulcanBench Frontier v4 (archived) | 87.4833 | percent | 87.48 | Gemini 4 Neon (medium) | `data/swe_tracks.json` `records[modelId=gemini-4-neon-medium, leaf=vulcanBench].value` |
| Gemini 4 Neon (medium) | GDP.pdf (AA) | 0.328 | fraction | 32.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-medium].model.gdpPdfAllPass` |
| Gemini 4 Neon (medium) | AutomationBench-AA | 0.7780512672067629 | fraction | 77.81 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-medium].model.automationBenchPartialScore` |
| Gemini 4 Neon (medium) | AA-Omniscience v1.1 | 51.1 | AA Omniscience Index | 75.55 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-medium].model.omniscience` |
| Gemini 4 Neon (medium) | HLE-Diamond | 0.636 | fraction | 63.60 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-medium].model.hleDiamond` |
| Gemini 4 Neon (medium) | Terminal-Bench-Science 0.1 | 0.547619047619048 | fraction | 54.76 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-medium].model.terminalBenchScience` |
| Gemini 4 Neon (medium) | CritPt v2 (hard subset) | 0.615 | fraction | 61.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon-medium].model.critptAgenticHard` |
| GPT-6.2 Astra (high) | FrontierCode 2.0 | 0.471319444444444 | fraction | 47.13 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-high].model.frontierCode20` |
| GPT-6.2 Astra (high) | Terminal-Bench 4.1 (AA run) | 62.121212121212096 | percent | 62.12 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-high].model.terminalBench41` |
| GPT-6.2 Astra (high) | Bug Hunt Bench | 135.8 | bugs fixed, planted plus unplanted (O163, O170) | 97.56 | GPT-6.2 Astra (high effort) - mean of 5 | `data/bug_hunt.json` `models[modelId=gpt-6.2-astra-high].fixedOf105 + models[modelId=gpt-6.2-astra-high].extras` |
| GPT-6.2 Astra (high) | VulcanBench Frontier v4 (archived) | 89.2617 | percent | 89.26 | GPT-6.2 Astra (high) | `data/swe_tracks.json` `records[modelId=gpt-6.2-astra-high, leaf=vulcanBench].value` |
| GPT-6.2 Astra (high) | GDP.pdf (AA) | 0.286 | fraction | 28.60 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-high].model.gdpPdfAllPass` |
| GPT-6.2 Astra (high) | AutomationBench-AA | 0.7601806664137661 | fraction | 76.02 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-high].model.automationBenchPartialScore` |
| GPT-6.2 Astra (high) | AA-Omniscience v1.1 | 46.766666666666666 | AA Omniscience Index | 73.38 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-high].model.omniscience` |
| GPT-6.2 Astra (high) | HLE-Diamond | 0.659 | fraction | 65.90 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-high].model.hleDiamond` |
| GPT-6.2 Astra (high) | Terminal-Bench-Science 0.1 | 0.752380952380952 | fraction | 75.24 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-high].model.terminalBenchScience` |
| GPT-6.2 Astra (high) | CritPt v2 (hard subset) | 0.715 | fraction | 71.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-high].model.critptAgenticHard` |
| GPT-6.2 Astra (xhigh) | FrontierCode 2.0 | 0.489513383838384 | fraction | 48.95 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-xhigh].model.frontierCode20` |
| GPT-6.2 Astra (xhigh) | Terminal-Bench 4.1 (AA run) | 66.1616161616162 | percent | 66.16 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-xhigh].model.terminalBench41` |
| GPT-6.2 Astra (xhigh) | Bug Hunt Bench | 132.2 | bugs fixed, planted plus unplanted (O163, O170) | 94.97 | GPT-6.2 Astra (xhigh effort) - mean of 5 | `data/bug_hunt.json` `models[modelId=gpt-6.2-astra-xhigh].fixedOf105 + models[modelId=gpt-6.2-astra-xhigh].extras` |
| GPT-6.2 Astra (xhigh) | VulcanBench Frontier v4 (archived) | 89.0531 | percent | 89.05 | GPT-6.2 Astra (extra-high) | `data/swe_tracks.json` `records[modelId=gpt-6.2-astra-xhigh, leaf=vulcanBench].value` |
| GPT-6.2 Astra (xhigh) | GDP.pdf (AA) | 0.28 | fraction | 28.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-xhigh].model.gdpPdfAllPass` |
| GPT-6.2 Astra (xhigh) | AutomationBench-AA | 0.7605659882991926 | fraction | 76.06 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-xhigh].model.automationBenchPartialScore` |
| GPT-6.2 Astra (xhigh) | AA-Omniscience v1.1 | 48.266666666666666 | AA Omniscience Index | 74.13 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-xhigh].model.omniscience` |
| GPT-6.2 Astra (xhigh) | HLE-Diamond | 0.673 | fraction | 67.30 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-xhigh].model.hleDiamond` |
| GPT-6.2 Astra (xhigh) | Terminal-Bench-Science 0.1 | 0.785714285714286 | fraction | 78.57 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-xhigh].model.terminalBenchScience` |
| GPT-6.2 Astra (xhigh) | CritPt v2 (hard subset) | 0.705 | fraction | 70.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-xhigh].model.critptAgenticHard` |
| GPT-6.1 Sol (max) | FrontierCode 2.0 | 0.406262878787879 | fraction | 40.63 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol].model.frontierCode20` |
| GPT-6.1 Sol (max) | Terminal-Bench 4.1 (AA run) | 56.565656565656596 | percent | 56.57 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol].model.terminalBench41` |
| GPT-6.1 Sol (max) | Bug Hunt Bench | 109.6 | bugs fixed, planted plus unplanted (O163, O170) | 78.74 | GPT-6.1 Sol (max effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=gpt-6.1-sol].fixedOf105 + models[modelId=gpt-6.1-sol].extras` |
| GPT-6.1 Sol (max) | VulcanBench Frontier v4 (archived) | 88.3478 | percent | 88.35 | GPT-6.1 Sol (max) | `data/swe_tracks.json` `records[modelId=gpt-6.1-sol, leaf=vulcanBench].value` |
| GPT-6.1 Sol (max) | GDP.pdf (AA) | 0.31 | fraction | 31.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol].model.gdpPdfAllPass` |
| GPT-6.1 Sol (max) | AutomationBench-AA | 0.6486844882398171 | fraction | 64.87 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol].model.automationBenchPartialScore` |
| GPT-6.1 Sol (max) | AA-Omniscience v1.1 | 42.03333333333333 | AA Omniscience Index | 71.02 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol].model.omniscience` |
| GPT-6.1 Sol (max) | HLE-Diamond | 0.588 | fraction | 58.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol].model.hleDiamond` |
| GPT-6.1 Sol (max) | Terminal-Bench-Science 0.1 | 0.580952380952381 | fraction | 58.10 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol].model.terminalBenchScience` |
| GPT-6.1 Sol (max) | CritPt v2 (hard subset) | 0.695 | fraction | 69.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol].model.critptAgenticHard` |
| GPT-6.2 Astra (medium) | FrontierCode 2.0 | 0.46559797979798 | fraction | 46.56 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-medium].model.frontierCode20` |
| GPT-6.2 Astra (medium) | Terminal-Bench 4.1 (AA run) | 59.09090909090911 | percent | 59.09 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-medium].model.terminalBench41` |
| GPT-6.2 Astra (medium) | Bug Hunt Bench | 113.0 | bugs fixed, planted plus unplanted (O163, O170) | 81.18 | GPT-6.2 Astra (medium effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=gpt-6.2-astra-medium].fixedOf105 + models[modelId=gpt-6.2-astra-medium].extras` |
| GPT-6.2 Astra (medium) | VulcanBench Frontier v4 (archived) | 88.8873 | percent | 88.89 | GPT-6.2 Astra (medium) | `data/swe_tracks.json` `records[modelId=gpt-6.2-astra-medium, leaf=vulcanBench].value` |
| GPT-6.2 Astra (medium) | GDP.pdf (AA) | 0.284 | fraction | 28.40 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-medium].model.gdpPdfAllPass` |
| GPT-6.2 Astra (medium) | AutomationBench-AA | 0.7283488043087559 | fraction | 72.83 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-medium].model.automationBenchPartialScore` |
| GPT-6.2 Astra (medium) | AA-Omniscience v1.1 | 44.766666666666666 | AA Omniscience Index | 72.38 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-medium].model.omniscience` |
| GPT-6.2 Astra (medium) | HLE-Diamond | 0.56 | fraction | 56.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-medium].model.hleDiamond` |
| GPT-6.2 Astra (medium) | Terminal-Bench-Science 0.1 | 0.747619047619048 | fraction | 74.76 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-medium].model.terminalBenchScience` |
| GPT-6.2 Astra (medium) | CritPt v2 (hard subset) | 0.675 | fraction | 67.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra-medium].model.critptAgenticHard` |
| GPT-6.1 Sol (medium) | FrontierCode 2.0 | 0.333875757575758 | fraction | 33.39 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol-medium].model.frontierCode20` |
| GPT-6.1 Sol (medium) | Terminal-Bench 4.1 (AA run) | 47.979797979798 | percent | 47.98 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol-medium].model.terminalBench41` |
| GPT-6.1 Sol (medium) | Bug Hunt Bench | 59.5 | bugs fixed, planted plus unplanted (O163, O170) | 42.74 | GPT-6.1 Sol (medium effort) - mean of 2 | `data/bug_hunt.json` `models[modelId=gpt-6.1-sol-medium].fixedOf105 + models[modelId=gpt-6.1-sol-medium].extras` |
| GPT-6.1 Sol (medium) | VulcanBench Frontier v4 (archived) | 86.441 | percent | 86.44 | GPT-6.1 Sol (medium) | `data/swe_tracks.json` `records[modelId=gpt-6.1-sol-medium, leaf=vulcanBench].value` |
| GPT-6.1 Sol (medium) | GDP.pdf (AA) | 0.3 | fraction | 30.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol-medium].model.gdpPdfAllPass` |
| GPT-6.1 Sol (medium) | AutomationBench-AA | 0.6257350970435687 | fraction | 62.57 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol-medium].model.automationBenchPartialScore` |
| GPT-6.1 Sol (medium) | AA-Omniscience v1.1 | 40.166666666666664 | AA Omniscience Index | 70.08 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol-medium].model.omniscience` |
| GPT-6.1 Sol (medium) | HLE-Diamond | 0.46 | fraction | 46.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol-medium].model.hleDiamond` |
| GPT-6.1 Sol (medium) | Terminal-Bench-Science 0.1 | 0.371428571428571 | fraction | 37.14 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol-medium].model.terminalBenchScience` |
| GPT-6.1 Sol (medium) | CritPt v2 (hard subset) | 0.67 | fraction | 67.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-sol-medium].model.critptAgenticHard` |
| Gemini 4 Neon (xhigh) | FrontierCode 2.0 | 0.444105303030303 | fraction | 44.41 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon].model.frontierCode20` |
| Gemini 4 Neon (xhigh) | Terminal-Bench 4.1 (AA run) | 65.1515151515151 | percent | 65.15 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon].model.terminalBench41` |
| Gemini 4 Neon (xhigh) | Bug Hunt Bench | 109.0 | bugs fixed, planted plus unplanted (O163, O170) | 78.30 | Gemini 4 Neon (xhigh effort, Antigravity CLI 1.5.20) - mean of 5 | `data/bug_hunt.json` `models[modelId=gemini-4-neon].fixedOf105 + models[modelId=gemini-4-neon].extras` |
| Gemini 4 Neon (xhigh) | VulcanBench Frontier v4 (archived) | 87.7024 | percent | 87.70 | Gemini 4 Neon (extra-high) | `data/swe_tracks.json` `records[modelId=gemini-4-neon, leaf=vulcanBench].value` |
| Gemini 4 Neon (xhigh) | GDP.pdf (AA) | 0.28 | fraction | 28.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon].model.gdpPdfAllPass` |
| Gemini 4 Neon (xhigh) | AutomationBench-AA | 0.7933804374911678 | fraction | 79.34 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon].model.automationBenchPartialScore` |
| Gemini 4 Neon (xhigh) | AA-Omniscience v1.1 | 54.766666666666666 | AA Omniscience Index | 77.38 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon].model.omniscience` |
| Gemini 4 Neon (xhigh) | HLE-Diamond | 0.713 | fraction | 71.30 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon].model.hleDiamond` |
| Gemini 4 Neon (xhigh) | Terminal-Bench-Science 0.1 | 0.7 | fraction | 70.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon].model.terminalBenchScience` |
| Gemini 4 Neon (xhigh) | CritPt v2 (hard subset) | 0.605 | fraction | 60.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gemini-4-neon].model.critptAgenticHard` |
| Claude Haiku 5.5 (xhigh) | FrontierCode 2.0 | 0.299334090909091 | fraction | 29.93 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-xhigh].model.frontierCode20` |
| Claude Haiku 5.5 (xhigh) | Terminal-Bench 4.1 (AA run) | 28.7878787878788 | percent | 28.79 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-xhigh].model.terminalBench41` |
| Claude Haiku 5.5 (xhigh) | Bug Hunt Bench | 25.0 | bugs fixed, planted plus unplanted (O163, O170) | 17.96 | Haiku 5.5 (xhigh effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=claude-haiku-5-5].fixedOf105 + models[modelId=claude-haiku-5-5].extras` |
| Claude Haiku 5.5 (xhigh) | VulcanBench Frontier v4 (archived) | 91.8273 | percent | 91.83 | Haiku 5.5 (extra-high) | `data/swe_tracks.json` `records[modelId=claude-haiku-5-5, leaf=vulcanBench].value` |
| Claude Haiku 5.5 (xhigh) | GDP.pdf (AA) | 0.182 | fraction | 18.20 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-xhigh].model.gdpPdfAllPass` |
| Claude Haiku 5.5 (xhigh) | AutomationBench-AA | 0.35953889773428194 | fraction | 35.95 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-xhigh].model.automationBenchPartialScore` |
| Claude Haiku 5.5 (xhigh) | AA-Omniscience v1.1 | 7.833333333333333 | AA Omniscience Index | 53.92 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-xhigh].model.omniscience` |
| Claude Haiku 5.5 (xhigh) | HLE-Diamond | 0.288 | fraction | 28.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-xhigh].model.hleDiamond` |
| Claude Haiku 5.5 (xhigh) | Terminal-Bench-Science 0.1 | 0.180952380952381 | fraction | 18.10 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-xhigh].model.terminalBenchScience` |
| Claude Haiku 5.5 (xhigh) | CritPt v2 (hard subset) | 0.475 | fraction | 47.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-xhigh].model.critptAgenticHard` |
| GPT-6.1 Terra (high) | FrontierCode 2.0 | 0.37457904040404 | fraction | 37.46 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-high].model.frontierCode20` |
| GPT-6.1 Terra (high) | Terminal-Bench 4.1 (AA run) | 42.9292929292929 | percent | 42.93 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-high].model.terminalBench41` |
| GPT-6.1 Terra (high) | Bug Hunt Bench | 16.4 | bugs fixed, planted plus unplanted (O163, O170) | 11.78 | GPT-6.1 Terra (high effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=gpt-6.1-terra-high].fixedOf105 + models[modelId=gpt-6.1-terra-high].extras` |
| GPT-6.1 Terra (high) | VulcanBench Frontier v4 (archived) | 79.1898 | percent | 79.19 | GPT-6.1 Terra (high) | `data/swe_tracks.json` `records[modelId=gpt-6.1-terra-high, leaf=vulcanBench].value` |
| GPT-6.1 Terra (high) | GDP.pdf (AA) | 0.28 | fraction | 28.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-high].model.gdpPdfAllPass` |
| GPT-6.1 Terra (high) | AutomationBench-AA | 0.584605963496433 | fraction | 58.46 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-high].model.automationBenchPartialScore` |
| GPT-6.1 Terra (high) | AA-Omniscience v1.1 | 27.766666666666666 | AA Omniscience Index | 63.88 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-high].model.omniscience` |
| GPT-6.1 Terra (high) | HLE-Diamond | 0.354 | fraction | 35.40 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-high].model.hleDiamond` |
| GPT-6.1 Terra (high) | Terminal-Bench-Science 0.1 | 0.333333333333333 | fraction | 33.33 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-high].model.terminalBenchScience` |
| GPT-6.1 Terra (high) | CritPt v2 (hard subset) | 0.615 | fraction | 61.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-high].model.critptAgenticHard` |
| GPT-6.1 Terra (medium) | FrontierCode 2.0 | 0.345359343434343 | fraction | 34.54 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-medium].model.frontierCode20` |
| GPT-6.1 Terra (medium) | Terminal-Bench 4.1 (AA run) | 31.818181818181802 | percent | 31.82 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-medium].model.terminalBench41` |
| GPT-6.1 Terra (medium) | Bug Hunt Bench | 14.6 | bugs fixed, planted plus unplanted (O163, O170) | 10.49 | GPT-6.1 Terra (medium effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=gpt-6.1-terra-medium].fixedOf105 + models[modelId=gpt-6.1-terra-medium].extras` |
| GPT-6.1 Terra (medium) | VulcanBench Frontier v4 (archived) | 80.0953 | percent | 80.10 | GPT-6.1 Terra (medium) | `data/swe_tracks.json` `records[modelId=gpt-6.1-terra-medium, leaf=vulcanBench].value` |
| GPT-6.1 Terra (medium) | GDP.pdf (AA) | 0.284 | fraction | 28.40 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-medium].model.gdpPdfAllPass` |
| GPT-6.1 Terra (medium) | AutomationBench-AA | 0.5780171778957812 | fraction | 57.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-medium].model.automationBenchPartialScore` |
| GPT-6.1 Terra (medium) | AA-Omniscience v1.1 | 26.6 | AA Omniscience Index | 63.30 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-medium].model.omniscience` |
| GPT-6.1 Terra (medium) | HLE-Diamond | 0.313 | fraction | 31.30 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-medium].model.hleDiamond` |
| GPT-6.1 Terra (medium) | Terminal-Bench-Science 0.1 | 0.247619047619048 | fraction | 24.76 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-medium].model.terminalBenchScience` |
| GPT-6.1 Terra (medium) | CritPt v2 (hard subset) | 0.565 | fraction | 56.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-medium].model.critptAgenticHard` |
| GPT-6.1 Terra (xhigh) | FrontierCode 2.0 | 0.368595202020202 | fraction | 36.86 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-xhigh].model.frontierCode20` |
| GPT-6.1 Terra (xhigh) | Terminal-Bench 4.1 (AA run) | 46.4646464646465 | percent | 46.46 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-xhigh].model.terminalBench41` |
| GPT-6.1 Terra (xhigh) | Bug Hunt Bench | 28.3 | bugs fixed, planted plus unplanted (O163, O170) | 20.33 | GPT-6.1 Terra (xhigh effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=gpt-6.1-terra-xhigh].fixedOf105 + models[modelId=gpt-6.1-terra-xhigh].extras` |
| GPT-6.1 Terra (xhigh) | VulcanBench Frontier v4 (archived) | 83.6751 | percent | 83.68 | GPT-6.1 Terra (extra-high) | `data/swe_tracks.json` `records[modelId=gpt-6.1-terra-xhigh, leaf=vulcanBench].value` |
| GPT-6.1 Terra (xhigh) | GDP.pdf (AA) | 0.266 | fraction | 26.60 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-xhigh].model.gdpPdfAllPass` |
| GPT-6.1 Terra (xhigh) | AutomationBench-AA | 0.5992855956353923 | fraction | 59.93 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-xhigh].model.automationBenchPartialScore` |
| GPT-6.1 Terra (xhigh) | AA-Omniscience v1.1 | 28.933333333333334 | AA Omniscience Index | 64.47 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-xhigh].model.omniscience` |
| GPT-6.1 Terra (xhigh) | HLE-Diamond | 0.423 | fraction | 42.30 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-xhigh].model.hleDiamond` |
| GPT-6.1 Terra (xhigh) | Terminal-Bench-Science 0.1 | 0.419047619047619 | fraction | 41.90 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-xhigh].model.terminalBenchScience` |
| GPT-6.1 Terra (xhigh) | CritPt v2 (hard subset) | 0.605 | fraction | 60.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-1-terra-xhigh].model.critptAgenticHard` |
| GPT-6.2 Astra (max) | FrontierCode 2.0 | 0.453801767676768 | fraction | 45.38 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra].model.frontierCode20` |
| GPT-6.2 Astra (max) | Terminal-Bench 4.1 (AA run) | 64.6464646464647 | percent | 64.65 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra].model.terminalBench41` |
| GPT-6.2 Astra (max) | Bug Hunt Bench | 122.7 | bugs fixed, planted plus unplanted (O163, O170) | 88.15 | GPT-6.2 Astra (max effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=gpt-6.2-astra].fixedOf105 + models[modelId=gpt-6.2-astra].extras` |
| GPT-6.2 Astra (max) | VulcanBench Frontier v4 (archived) | 89.4201 | percent | 89.42 | GPT-6.2 Astra (max) | `data/swe_tracks.json` `records[modelId=gpt-6.2-astra, leaf=vulcanBench].value` |
| GPT-6.2 Astra (max) | GDP.pdf (AA) | 0.298 | fraction | 29.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra].model.gdpPdfAllPass` |
| GPT-6.2 Astra (max) | AutomationBench-AA | 0.7724838304241671 | fraction | 77.25 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra].model.automationBenchPartialScore` |
| GPT-6.2 Astra (max) | AA-Omniscience v1.1 | 50 | AA Omniscience Index | 75.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra].model.omniscience` |
| GPT-6.2 Astra (max) | HLE-Diamond | 0.722 | fraction | 72.20 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra].model.hleDiamond` |
| GPT-6.2 Astra (max) | Terminal-Bench-Science 0.1 | 0.780952380952381 | fraction | 78.10 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra].model.terminalBenchScience` |
| GPT-6.2 Astra (max) | CritPt v2 (hard subset) | 0.715 | fraction | 71.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-2-astra].model.critptAgenticHard` |
| Claude Fable 5.2 (high) | FrontierCode 2.0 | 0.491275757575758 | fraction | 49.13 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-high].model.frontierCode20` |
| Claude Fable 5.2 (high) | Terminal-Bench 4.1 (AA run) | 60.1010101010101 | percent | 60.10 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-high].model.terminalBench41` |
| Claude Fable 5.2 (high) | Bug Hunt Bench | 59.5 | bugs fixed, planted plus unplanted (O163, O170) | 42.74 | Fable 5.2 (high effort) - mean of 2 | `data/bug_hunt.json` `models[modelId=claude-fable-5-2-high].fixedOf105 + models[modelId=claude-fable-5-2-high].extras` |
| Claude Fable 5.2 (high) | VulcanBench Frontier v4 (archived) | 92.7612 | percent | 92.76 | Fable 5.2 (high) | `data/swe_tracks.json` `records[modelId=claude-fable-5-2-high, leaf=vulcanBench].value` |
| Claude Fable 5.2 (high) | GDP.pdf (AA) | 0.218 | fraction | 21.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-high].model.gdpPdfAllPass` |
| Claude Fable 5.2 (high) | AutomationBench-AA | 0.7135975994544773 | fraction | 71.36 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-high].model.automationBenchPartialScore` |
| Claude Fable 5.2 (high) | AA-Omniscience v1.1 | 64.03333333333333 | AA Omniscience Index | 82.02 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-high].model.omniscience` |
| Claude Fable 5.2 (high) | HLE-Diamond | 0.738 | fraction | 73.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-high].model.hleDiamond` |
| Claude Fable 5.2 (high) | Terminal-Bench-Science 0.1 | 0.7 | fraction | 70.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-high].model.terminalBenchScience` |
| Claude Fable 5.2 (high) | CritPt v2 (hard subset) | 0.73 | fraction | 73.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-high].model.critptAgenticHard` |
| Claude Fable 5.2 (max) | FrontierCode 2.0 | 0.487597222222222 | fraction | 48.76 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2].model.frontierCode20` |
| Claude Fable 5.2 (max) | Terminal-Bench 4.1 (AA run) | 61.616161616161605 | percent | 61.62 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2].model.terminalBench41` |
| Claude Fable 5.2 (max) | Bug Hunt Bench | 82.7 | bugs fixed, planted plus unplanted (O163, O170) | 59.41 | Fable 5.2 (max effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=claude-fable-5-2].fixedOf105 + models[modelId=claude-fable-5-2].extras` |
| Claude Fable 5.2 (max) | VulcanBench Frontier v4 (archived) | 93.846 | percent | 93.85 | Fable 5.2 (max) | `data/swe_tracks.json` `records[modelId=claude-fable-5-2, leaf=vulcanBench].value` |
| Claude Fable 5.2 (max) | GDP.pdf (AA) | 0.242 | fraction | 24.20 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2].model.gdpPdfAllPass` |
| Claude Fable 5.2 (max) | AutomationBench-AA | 0.7642233832611831 | fraction | 76.42 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2].model.automationBenchPartialScore` |
| Claude Fable 5.2 (max) | AA-Omniscience v1.1 | 66.76666666666667 | AA Omniscience Index | 83.38 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2].model.omniscience` |
| Claude Fable 5.2 (max) | HLE-Diamond | 0.802 | fraction | 80.20 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2].model.hleDiamond` |
| Claude Fable 5.2 (max) | Terminal-Bench-Science 0.1 | 0.733333333333333 | fraction | 73.33 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2].model.terminalBenchScience` |
| Claude Fable 5.2 (max) | CritPt v2 (hard subset) | 0.765 | fraction | 76.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2].model.critptAgenticHard` |
| Claude Opus 5.5 (max) | FrontierCode 2.0 | 0.468989141414141 | fraction | 46.90 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-opus-5-5].model.frontierCode20` |
| Claude Opus 5.5 (max) | Terminal-Bench 4.1 (AA run) | 59.09090909090911 | percent | 59.09 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-opus-5-5].model.terminalBench41` |
| Claude Opus 5.5 (max) | Bug Hunt Bench | 50.7 | bugs fixed, planted plus unplanted (O163, O170) | 36.42 | Opus 5.5 (max effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=claude-opus-5-5].fixedOf105 + models[modelId=claude-opus-5-5].extras` |
| Claude Opus 5.5 (max) | VulcanBench Frontier v4 (archived) | 90.2197 | percent | 90.22 | Opus 5.5 (max) | `data/swe_tracks.json` `records[modelId=claude-opus-5-5, leaf=vulcanBench].value` |
| Claude Opus 5.5 (max) | GDP.pdf (AA) | 0.262 | fraction | 26.20 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-opus-5-5].model.gdpPdfAllPass` |
| Claude Opus 5.5 (max) | AutomationBench-AA | 0.6953868128636069 | fraction | 69.54 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-opus-5-5].model.automationBenchPartialScore` |
| Claude Opus 5.5 (max) | AA-Omniscience v1.1 | 48.13333333333333 | AA Omniscience Index | 74.07 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-opus-5-5].model.omniscience` |
| Claude Opus 5.5 (max) | HLE-Diamond | 0.679 | fraction | 67.90 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-opus-5-5].model.hleDiamond` |
| Claude Opus 5.5 (max) | Terminal-Bench-Science 0.1 | 0.59047619047619 | fraction | 59.05 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-opus-5-5].model.terminalBenchScience` |
| Claude Opus 5.5 (max) | CritPt v2 (hard subset) | 0.68 | fraction | 68.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-opus-5-5].model.critptAgenticHard` |
| Claude Fable 5.2 (xhigh) | FrontierCode 2.0 | 0.475810858585859 | fraction | 47.58 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-xhigh].model.frontierCode20` |
| Claude Fable 5.2 (xhigh) | Terminal-Bench 4.1 (AA run) | 61.616161616161605 | percent | 61.62 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-xhigh].model.terminalBench41` |
| Claude Fable 5.2 (xhigh) | Bug Hunt Bench | 65.7 | bugs fixed, planted plus unplanted (O163, O170) | 47.20 | Fable 5.2 (xhigh effort) - mean of 3 | `data/bug_hunt.json` `models[modelId=claude-fable-5-2-xhigh].fixedOf105 + models[modelId=claude-fable-5-2-xhigh].extras` |
| Claude Fable 5.2 (xhigh) | VulcanBench Frontier v4 (archived) | 93.246 | percent | 93.25 | Fable 5.2 (extra-high) | `data/swe_tracks.json` `records[modelId=claude-fable-5-2-xhigh, leaf=vulcanBench].value` |
| Claude Fable 5.2 (xhigh) | GDP.pdf (AA) | 0.214 | fraction | 21.40 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-xhigh].model.gdpPdfAllPass` |
| Claude Fable 5.2 (xhigh) | AutomationBench-AA | 0.7416293165236524 | fraction | 74.16 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-xhigh].model.automationBenchPartialScore` |
| Claude Fable 5.2 (xhigh) | AA-Omniscience v1.1 | 64.76666666666667 | AA Omniscience Index | 82.38 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-xhigh].model.omniscience` |
| Claude Fable 5.2 (xhigh) | HLE-Diamond | 0.758 | fraction | 75.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-xhigh].model.hleDiamond` |
| Claude Fable 5.2 (xhigh) | Terminal-Bench-Science 0.1 | 0.676190476190476 | fraction | 67.62 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-xhigh].model.terminalBenchScience` |
| Claude Fable 5.2 (xhigh) | CritPt v2 (hard subset) | 0.735 | fraction | 73.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-fable-5-2-xhigh].model.critptAgenticHard` |
| GPT-6 Luna (xhigh) | FrontierCode 2.0 | 0.184238888888889 | fraction | 18.42 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-xhigh].model.frontierCode20` |
| GPT-6 Luna (xhigh) | Terminal-Bench 4.1 (AA run) | 8.08080808080808 | percent | 8.08 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-xhigh].model.terminalBench41` |
| GPT-6 Luna (xhigh) | Bug Hunt Bench | 26.0 | bugs fixed, planted plus unplanted (O163, O170) | 18.68 | GPT-6 Luna (xhigh effort) | `data/bug_hunt.json` `models[modelId=gpt-6-luna-xhigh].fixedOf105 + models[modelId=gpt-6-luna-xhigh].extras` |
| GPT-6 Luna (xhigh) | VulcanBench Frontier v4 (archived) | 78.7864 | percent | 78.79 | GPT-6 Luna (extra-high) | `data/swe_tracks.json` `records[modelId=gpt-6-luna-xhigh, leaf=vulcanBench].value` |
| GPT-6 Luna (xhigh) | GDP.pdf (AA) | 0.186 | fraction | 18.60 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-xhigh].model.gdpPdfAllPass` |
| GPT-6 Luna (xhigh) | AutomationBench-AA | 0.47800686767566575 | fraction | 47.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-xhigh].model.automationBenchPartialScore` |
| GPT-6 Luna (xhigh) | AA-Omniscience v1.1 | -12.966666666666667 | AA Omniscience Index | 43.52 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-xhigh].model.omniscience` |
| GPT-6 Luna (xhigh) | HLE-Diamond | 0.189 | fraction | 18.90 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-xhigh].model.hleDiamond` |
| GPT-6 Luna (xhigh) | Terminal-Bench-Science 0.1 | 0.0523809523809524 | fraction | 5.24 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-xhigh].model.terminalBenchScience` |
| GPT-6 Luna (xhigh) | CritPt v2 (hard subset) | 0.37 | fraction | 37.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-xhigh].model.critptAgenticHard` |
| Claude Haiku 5.5 (medium) | FrontierCode 2.0 | 0.16091994949495 | fraction | 16.09 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-medium].model.frontierCode20` |
| Claude Haiku 5.5 (medium) | Terminal-Bench 4.1 (AA run) | 15.151515151515198 | percent | 15.15 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-medium].model.terminalBench41` |
| Claude Haiku 5.5 (medium) | Bug Hunt Bench | 16.0 | bugs fixed, planted plus unplanted (O163, O170) | 11.49 | Haiku 5.5 (medium effort) | `data/bug_hunt.json` `models[modelId=claude-haiku-5-5-medium].fixedOf105 + models[modelId=claude-haiku-5-5-medium].extras` |
| Claude Haiku 5.5 (medium) | VulcanBench Frontier v4 (archived) | 84.03 | percent | 84.03 | Haiku 5.5 (medium) | `data/swe_tracks.json` `records[modelId=claude-haiku-5-5-medium, leaf=vulcanBench].value` |
| Claude Haiku 5.5 (medium) | GDP.pdf (AA) | 0.152 | fraction | 15.20 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-medium].model.gdpPdfAllPass` |
| Claude Haiku 5.5 (medium) | AutomationBench-AA | 0.2858961481429316 | fraction | 28.59 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-medium].model.automationBenchPartialScore` |
| Claude Haiku 5.5 (medium) | AA-Omniscience v1.1 | 4.166666666666667 | AA Omniscience Index | 52.08 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-medium].model.omniscience` |
| Claude Haiku 5.5 (medium) | HLE-Diamond | 0.168 | fraction | 16.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-medium].model.hleDiamond` |
| Claude Haiku 5.5 (medium) | Terminal-Bench-Science 0.1 | 0.0714285714285714 | fraction | 7.14 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-medium].model.terminalBenchScience` |
| Claude Haiku 5.5 (medium) | CritPt v2 (hard subset) | 0.305 | fraction | 30.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-medium].model.critptAgenticHard` |
| GPT-6 Luna (high) | FrontierCode 2.0 | 0.186015151515152 | fraction | 18.60 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-high].model.frontierCode20` |
| GPT-6 Luna (high) | Terminal-Bench 4.1 (AA run) | 5.05050505050505 | percent | 5.05 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-high].model.terminalBench41` |
| GPT-6 Luna (high) | Bug Hunt Bench | 18.0 | bugs fixed, planted plus unplanted (O163, O170) | 12.93 | GPT-6 Luna (high effort) | `data/bug_hunt.json` `models[modelId=gpt-6-luna-high].fixedOf105 + models[modelId=gpt-6-luna-high].extras` |
| GPT-6 Luna (high) | VulcanBench Frontier v4 (archived) | 57.3514 | percent | 57.35 | GPT-6 Luna (high) | `data/swe_tracks.json` `records[modelId=gpt-6-luna-high, leaf=vulcanBench].value` |
| GPT-6 Luna (high) | GDP.pdf (AA) | 0.182 | fraction | 18.20 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-high].model.gdpPdfAllPass` |
| GPT-6 Luna (high) | AutomationBench-AA | 0.4782449139916615 | fraction | 47.82 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-high].model.automationBenchPartialScore` |
| GPT-6 Luna (high) | AA-Omniscience v1.1 | -12.8 | AA Omniscience Index | 43.60 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-high].model.omniscience` |
| GPT-6 Luna (high) | HLE-Diamond | 0.156 | fraction | 15.60 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-high].model.hleDiamond` |
| GPT-6 Luna (high) | Terminal-Bench-Science 0.1 | 0.0285714285714286 | fraction | 2.86 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-high].model.terminalBenchScience` |
| GPT-6 Luna (high) | CritPt v2 (hard subset) | 0.31 | fraction | 31.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-high].model.critptAgenticHard` |
| Claude Haiku 5.5 (low) | FrontierCode 2.0 | 0.0803666666666667 | fraction | 8.04 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-low].model.frontierCode20` |
| Claude Haiku 5.5 (low) | Terminal-Bench 4.1 (AA run) | 12.6262626262626 | percent | 12.63 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-low].model.terminalBench41` |
| Claude Haiku 5.5 (low) | Bug Hunt Bench | 13.0 | bugs fixed, planted plus unplanted (O163, O170) | 9.34 | Haiku 5.5 (low effort) | `data/bug_hunt.json` `models[modelId=claude-haiku-5-5-low].fixedOf105 + models[modelId=claude-haiku-5-5-low].extras` |
| Claude Haiku 5.5 (low) | VulcanBench Frontier v4 (archived) | 84.4242 | percent | 84.42 | Haiku 5.5 (low) | `data/swe_tracks.json` `records[modelId=claude-haiku-5-5-low, leaf=vulcanBench].value` |
| Claude Haiku 5.5 (low) | GDP.pdf (AA) | 0.112 | fraction | 11.20 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-low].model.gdpPdfAllPass` |
| Claude Haiku 5.5 (low) | AutomationBench-AA | 0.22910812181110643 | fraction | 22.91 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-low].model.automationBenchPartialScore` |
| Claude Haiku 5.5 (low) | AA-Omniscience v1.1 | 2.1666666666666665 | AA Omniscience Index | 51.08 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-low].model.omniscience` |
| Claude Haiku 5.5 (low) | HLE-Diamond | 0.141 | fraction | 14.10 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-low].model.hleDiamond` |
| Claude Haiku 5.5 (low) | Terminal-Bench-Science 0.1 | 0.019047619047619 | fraction | 1.90 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-low].model.terminalBenchScience` |
| Claude Haiku 5.5 (low) | CritPt v2 (hard subset) | 0.215 | fraction | 21.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=claude-haiku-5-5-low].model.critptAgenticHard` |
| GPT-6 Luna (medium) | FrontierCode 2.0 | 0.127693181818182 | fraction | 12.77 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-medium].model.frontierCode20` |
| GPT-6 Luna (medium) | Terminal-Bench 4.1 (AA run) | 2.52525252525253 | percent | 2.53 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-medium].model.terminalBench41` |
| GPT-6 Luna (medium) | Bug Hunt Bench | 4.0 | bugs fixed, planted plus unplanted (O163, O170) | 2.87 | GPT-6 Luna (medium effort) | `data/bug_hunt.json` `models[modelId=gpt-6-luna-medium].fixedOf105 + models[modelId=gpt-6-luna-medium].extras` |
| GPT-6 Luna (medium) | VulcanBench Frontier v4 (archived) | 45.7192 | percent | 45.72 | GPT-6 Luna (medium) | `data/swe_tracks.json` `records[modelId=gpt-6-luna-medium, leaf=vulcanBench].value` |
| GPT-6 Luna (medium) | GDP.pdf (AA) | 0.138 | fraction | 13.80 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-medium].model.gdpPdfAllPass` |
| GPT-6 Luna (medium) | AutomationBench-AA | 0.4046136879135791 | fraction | 40.46 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-medium].model.automationBenchPartialScore` |
| GPT-6 Luna (medium) | AA-Omniscience v1.1 | -13.566666666666666 | AA Omniscience Index | 43.22 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-medium].model.omniscience` |
| GPT-6 Luna (medium) | HLE-Diamond | 0.151 | fraction | 15.10 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-medium].model.hleDiamond` |
| GPT-6 Luna (medium) | Terminal-Bench-Science 0.1 | 0.0142857142857143 | fraction | 1.43 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-medium].model.terminalBenchScience` |
| GPT-6 Luna (medium) | CritPt v2 (hard subset) | 0.275 | fraction | 27.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-medium].model.critptAgenticHard` |
| GPT-6 Luna (low) | FrontierCode 2.0 | 0.0219545454545455 | fraction | 2.20 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-low].model.frontierCode20` |
| GPT-6 Luna (low) | Terminal-Bench 4.1 (AA run) | 0.0 | percent | 0.00 | mini-SWE-agent | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-low].model.terminalBench41` |
| GPT-6 Luna (low) | Bug Hunt Bench | 13.0 | bugs fixed, planted plus unplanted (O163, O170) | 9.34 | GPT-6 Luna (low effort) | `data/bug_hunt.json` `models[modelId=gpt-6-luna-low].fixedOf105 + models[modelId=gpt-6-luna-low].extras` |
| GPT-6 Luna (low) | VulcanBench Frontier v4 (archived) | 40.831 | percent | 40.83 | GPT-6 Luna (low) | `data/swe_tracks.json` `records[modelId=gpt-6-luna-low, leaf=vulcanBench].value` |
| GPT-6 Luna (low) | GDP.pdf (AA) | 0.09 | fraction | 9.00 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-low].model.gdpPdfAllPass` |
| GPT-6 Luna (low) | AutomationBench-AA | 0.12049187272690505 | fraction | 12.05 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-low].model.automationBenchPartialScore` |
| GPT-6 Luna (low) | AA-Omniscience v1.1 | -18.1 | AA Omniscience Index | 40.95 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-low].model.omniscience` |
| GPT-6 Luna (low) | HLE-Diamond | 0.102 | fraction | 10.20 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-low].model.hleDiamond` |
| GPT-6 Luna (low) | Terminal-Bench-Science 0.1 | 0.00952380952380952 | fraction | 0.95 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-low].model.terminalBenchScience` |
| GPT-6 Luna (low) | CritPt v2 (hard subset) | 0.095 | fraction | 9.50 | — | `data/aa/aa_v432_snapshot.json` `pages[model.slug=gpt-6-luna-low].model.critptAgenticHard` |
| GPT-6.2 Sol (max) | LiveBench 2.0 Overall | 80.31 | percent | 80.31 | gpt-6.2-sol | `data/swe_tracks.json` `records[modelId=gpt-6.2-sol, leaf=livebench2Overall].value` |
| GPT-6.1 Sol (max) | LiveBench 2.0 Overall | 81.17 | percent | 81.17 | gpt-6.1-sol | `data/swe_tracks.json` `records[modelId=gpt-6.1-sol, leaf=livebench2Overall].value` |
| Gemini 4 Neon (xhigh) | LiveBench 2.0 Overall | 87.44 | percent | 87.44 | gemini-4-neon | `data/swe_tracks.json` `records[modelId=gemini-4-neon, leaf=livebench2Overall].value` |
| Claude Opus 5.5 (max) | LiveBench 2.0 Overall | 83.44 | percent | 83.44 | claude-opus-5.5 | `data/swe_tracks.json` `records[modelId=claude-opus-5-5, leaf=livebench2Overall].value` |
| GPT-6.2 Astra (max) | LiveBench 2.0 Overall | 84.87 | percent | 84.87 | gpt-6.2-astra | `data/swe_tracks.json` `records[modelId=gpt-6.2-astra, leaf=livebench2Overall].value` |
| Claude Fable 5.2 (xhigh) | LiveBench 2.0 Overall | 84.88 | percent | 84.88 | claude-fable-5.2 | `data/swe_tracks.json` `records[modelId=claude-fable-5-2-xhigh, leaf=livebench2Overall].value` |
| Claude Fable 5.2 (max) | LiveBench 2.0 Overall | 84.2 | percent | 84.20 | notes.json (Claude Fable 5.2, max) | `data/swe_tracks.json` `records[modelId=claude-fable-5-2, leaf=livebench2Overall].value` |
| GPT-6.2 Sol (medium) | AI Coding Daily (excl. bug finding) | 81.82 | points of 90 | 90.91 | GPT-6.2-Sol (Medium) | `data/swe_tracks.json` `records[modelId=gpt-6.2-sol-medium, leaf=aiCodingDaily].value` |
| GPT-6.2 Sol (medium) | Argo-Bench v1.4.3 (TextQL) | 49.4149 | percent | 49.41 | GPT-6.2 Sol Medium | `data/swe_tracks.json` `records[modelId=gpt-6.2-sol-medium, leaf=argoBench].value` |
| GPT-6.2 Sol (high) | AI Coding Daily (excl. bug finding) | 81.82 | points of 90 | 90.91 | GPT-6.2-Sol (High) | `data/swe_tracks.json` `records[modelId=gpt-6.2-sol-high, leaf=aiCodingDaily].value` |
| GPT-6.2 Sol (high) | Argo-Bench v1.4.3 (TextQL) | 52.8465 | percent | 52.85 | GPT-6.2 Sol High | `data/swe_tracks.json` `records[modelId=gpt-6.2-sol-high, leaf=argoBench].value` |
| GPT-6.2 Sol (low) | AI Coding Daily (excl. bug finding) | 80.9 | points of 90 | 89.89 | GPT-6.2-Sol (Low) | `data/swe_tracks.json` `records[modelId=gpt-6.2-sol-low, leaf=aiCodingDaily].value` |
| GPT-6.2 Sol (low) | Argo-Bench v1.4.3 (TextQL) | 24.0983 | percent | 24.10 | GPT-6.2 Sol Low | `data/swe_tracks.json` `records[modelId=gpt-6.2-sol-low, leaf=argoBench].value` |
| Gemini 4 Neon (medium) | AI Coding Daily (excl. bug finding) | 76.1 | points of 90 | 84.56 | Gemini 4 Neon (Medium) | `data/swe_tracks.json` `records[modelId=gemini-4-neon-medium, leaf=aiCodingDaily].value` |
| Gemini 4 Neon (medium) | Argo-Bench v1.4.3 (TextQL) | 60.7171 | percent | 60.72 | Gemini 4 Neon Medium | `data/swe_tracks.json` `records[modelId=gemini-4-neon-medium, leaf=argoBench].value` |
| Gemini 4 Neon (high) | AI Coding Daily (excl. bug finding) | 76.28 | points of 90 | 84.76 | Gemini 4 Neon (High) | `data/swe_tracks.json` `records[modelId=gemini-4-neon-high, leaf=aiCodingDaily].value` |
| Gemini 4 Neon (high) | Argo-Bench v1.4.3 (TextQL) | 64.3894 | percent | 64.39 | Gemini 4 Neon High | `data/swe_tracks.json` `records[modelId=gemini-4-neon-high, leaf=argoBench].value` |
| GPT-6.2 Astra (high) | AI Coding Daily (excl. bug finding) | 83.59 | points of 90 | 92.88 | GPT-6.2-Astra (High) | `data/swe_tracks.json` `records[modelId=gpt-6.2-astra-high, leaf=aiCodingDaily].value` |
| GPT-6.2 Astra (high) | Argo-Bench v1.4.3 (TextQL) | 63.9006 | percent | 63.90 | GPT-6.2 Astra High | `data/swe_tracks.json` `records[modelId=gpt-6.2-astra-high, leaf=argoBench].value` |
| GPT-6.1 Terra (medium) | AI Coding Daily (excl. bug finding) | 66.95 | points of 90 | 74.39 | GPT-6.1-Terra (Medium) | `data/swe_tracks.json` `records[modelId=gpt-6.1-terra-medium, leaf=aiCodingDaily].value` |
| GPT-6.1 Terra (medium) | Argo-Bench v1.4.3 (TextQL) | 32.8742 | percent | 32.87 | GPT-6.1 Terra Medium | `data/swe_tracks.json` `records[modelId=gpt-6.1-terra-medium, leaf=argoBench].value` |
| GPT-6.1 Terra (high) | AI Coding Daily (excl. bug finding) | 65.27 | points of 90 | 72.52 | GPT-6.1-Terra (High) | `data/swe_tracks.json` `records[modelId=gpt-6.1-terra-high, leaf=aiCodingDaily].value` |
| GPT-6.1 Terra (high) | Argo-Bench v1.4.3 (TextQL) | 41.4944 | percent | 41.49 | GPT-6.1 Terra High | `data/swe_tracks.json` `records[modelId=gpt-6.1-terra-high, leaf=argoBench].value` |
| GPT-6.2 Astra (medium) | AI Coding Daily (excl. bug finding) | 82.82 | points of 90 | 92.02 | GPT-6.2-Astra (Medium) | `data/swe_tracks.json` `records[modelId=gpt-6.2-astra-medium, leaf=aiCodingDaily].value` |
| GPT-6.2 Astra (medium) | Argo-Bench v1.4.3 (TextQL) | 55.4064 | percent | 55.41 | GPT-6.2 Astra Medium | `data/swe_tracks.json` `records[modelId=gpt-6.2-astra-medium, leaf=argoBench].value` |
| GPT-6.1 Terra (xhigh) | AI Coding Daily (excl. bug finding) | 68.93 | points of 90 | 76.59 | GPT-6.1-Terra (Xhigh) | `data/swe_tracks.json` `records[modelId=gpt-6.1-terra-xhigh, leaf=aiCodingDaily].value` |
| GPT-6.1 Terra (xhigh) | Argo-Bench v1.4.3 (TextQL) | 44.0251 | percent | 44.03 | GPT-6.1 Terra Extra high | `data/swe_tracks.json` `records[modelId=gpt-6.1-terra-xhigh, leaf=argoBench].value` |
| GPT-6 Luna (xhigh) | AI Coding Daily (excl. bug finding) | 71.19 | points of 90 | 79.10 | GPT-6-Luna (Xhigh) | `data/swe_tracks.json` `records[modelId=gpt-6-luna-xhigh, leaf=aiCodingDaily].value` |
| GPT-6 Luna (xhigh) | Argo-Bench v1.4.3 (TextQL) | 12.8048 | percent | 12.80 | GPT-6 Luna Extra high | `data/swe_tracks.json` `records[modelId=gpt-6-luna-xhigh, leaf=argoBench].value` |
| Claude Haiku 5.5 (medium) | AI Coding Daily (excl. bug finding) | 71.94 | points of 90 | 79.93 | Haiku 5.5 (Medium) | `data/swe_tracks.json` `records[modelId=claude-haiku-5-5-medium, leaf=aiCodingDaily].value` |
| Claude Haiku 5.5 (medium) | Argo-Bench v1.4.3 (TextQL) | 15.4447 | percent | 15.44 | Claude Haiku 5.5 Medium | `data/swe_tracks.json` `records[modelId=claude-haiku-5-5-medium, leaf=argoBench].value` |
| GPT-6 Luna (high) | AI Coding Daily (excl. bug finding) | 68.15 | points of 90 | 75.72 | GPT-6-Luna (High) | `data/swe_tracks.json` `records[modelId=gpt-6-luna-high, leaf=aiCodingDaily].value` |
| GPT-6 Luna (high) | Argo-Bench v1.4.3 (TextQL) | 10.3732 | percent | 10.37 | GPT-6 Luna High | `data/swe_tracks.json` `records[modelId=gpt-6-luna-high, leaf=argoBench].value` |
| GPT-6 Luna (medium) | AI Coding Daily (excl. bug finding) | 57.87 | points of 90 | 64.30 | GPT-6-Luna (Medium) | `data/swe_tracks.json` `records[modelId=gpt-6-luna-medium, leaf=aiCodingDaily].value` |
| GPT-6 Luna (medium) | Argo-Bench v1.4.3 (TextQL) | 10.4613 | percent | 10.46 | GPT-6 Luna Medium | `data/swe_tracks.json` `records[modelId=gpt-6-luna-medium, leaf=argoBench].value` |

## Leaf gap fills and searches (O36)

Leaves a ranked configuration takes from beyond its primary source, in the order a newer AA capture, another party's run of the same benchmark on the exact configuration, then the model provider's published result (O36/O37). Tbench.ai Terminal-Bench rows used as gap fills are in the leaf inputs above with their agent.

| Configuration | Leaf | Value | Unit | Source type | Publisher | Evaluated configuration | Benchmark version | Metric (E237) | Source |
|---|---|---:|---|---|---|---|---|---|---|

Exhaustive searches for the leaves a cohort configuration still lacks (each within 7 days of the cutoff; the configuration is listed, not ranked). The sources searched are in [data/leaf_evidence.json](data/leaf_evidence.json).

| Configuration | Leaf | Searched | Result | Sources checked | Open-web discovery (E240) | Notes |
|---|---|---|---|---:|---|---|
| Muse Ember (xhigh) | Bug Hunt Bench | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No Muse Ember row, and no mention of the name, in benchmark.json, the combined scoreboard, runs, coverage or run notes at 3be9acd. The board's Meta rows are Muse Spark 1.2/1.3 and Muse Wonder (Full) 1.0, other models; none is transferred (O36). |
| Muse Ember (max) | Bug Hunt Bench | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No Muse Ember row, and no mention of the name, in benchmark.json, the combined scoreboard, runs, coverage or run notes at 3be9acd. The board's Meta rows are Muse Spark 1.2/1.3 and Muse Wonder (Full) 1.0, other models; none is transferred (O36). |
| mimo-v2-6-flash | Bug Hunt Bench | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 1 candidates (0 registered, 1 rejected) | Owner decision O135 (2026-10-30): AA plots MiMo-V2.6-Flash without an effort; Xiaomi's API documents a single thinking mode (thinking.type enabled/disabled, default enabled; on the Responses API every reasoning.effort other than none enables the same, undifferentiated reasoning), so the configuration is thinking enabled, the default (../../2026-10-30-v5-recapture/third-party/mimo-flash-effort.md; Xiaomi docs last read 2026-11-01, ../../2026-11-01-recapture/third-party/mimo/; not re-read on 2026-11-26). Bug Hunt ran the provider default through OpenRouter without asserting a reasoning state ('effort is `default` ... for this model the dial is untested rather than known-inert', run notes). The board does not show that this route's default is Xiaomi's documented default (thinking enabled), so the run stays unmatched (owner decision O140, 2026-10-30). |
| GPT-6 Luna (low) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (65.315), not low; not transferred. |
| GPT-6 Luna (medium) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (65.315), not medium; not transferred. |
| Claude Haiku 5.5 (low) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (76.586), not low; not transferred. |
| GPT-6 Luna (high) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (65.315), not high; not transferred. |
| Claude Haiku 5.5 (medium) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (76.586), not medium; not transferred. |
| Muse Ember (xhigh) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (63.962), not xhigh; not transferred. |
| GPT-6.1 Terra (medium) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (75.52), not medium; not transferred. |
| GPT-6.2 Sol (low) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (79.483), not low; not transferred. |
| GPT-6.1 Terra (high) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (75.52), not high; not transferred. |
| GPT-6.1 Sol (medium) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (75.101), not medium; not transferred. |
| GPT-6.2 Sol (medium) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (79.483), not medium; not transferred. |
| GPT-6.2 Sol (high) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (79.483), not high; not transferred. |
| GPT-6.2 Sol (xhigh) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (79.483), not xhigh; not transferred. |
| GPT-6.2 Astra (high) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (78.567), not high; not transferred. |
| GPT-6.2 Astra (xhigh) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (78.567), not xhigh; not transferred. |
| Claude Fable 5.2 (xhigh) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at high (83.519), not xhigh; not transferred. |
| Claude Fable 5.2 (max) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at high (83.519), not max; not transferred. |
| Gemini 4 Neon (high) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at xhigh (80.228), not high; not transferred. |
| GPT-6.2 Astra (medium) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (78.567), not medium; not transferred. |
| Gemini 4 Neon (medium) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at xhigh (80.228), not medium; not transferred. |
| GPT-6.1 Terra (xhigh) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (75.52), not xhigh; not transferred. |
| Claude Haiku 5.5 (xhigh) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (76.586), not xhigh; not transferred. |
| GPT-6 Luna (xhigh) | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (65.315), not xhigh; not transferred. |
| gpt-6.1-terra-low | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (75.52), not low; not transferred. |
| claude-haiku-5-5-high | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (76.586), not high; not transferred. |
| gpt-6.1-sol-high | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (75.101), not high; not transferred. |
| gpt-6.1-sol-xhigh | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (75.101), not xhigh; not transferred. |
| gpt-6-astra-high | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (77.535), not high; not transferred. |
| gpt-6-astra-xhigh | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (77.535), not xhigh; not transferred. |
| claude-opus-5-5-xhigh | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (78.49), not xhigh; not transferred. |
| gpt-6.1-sol-low | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (75.101), not low; not transferred. |
| claude-opus-5-5-high | Vibe Code Bench v1.1 (Vals) (excluded, O225) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (78.49), not high; not transferred. |
| GPT-6 Luna (low) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (46.669), not low; not transferred. |
| GPT-6 Luna (medium) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (46.669), not medium; not transferred. |
| Claude Haiku 5.5 (low) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (52.36), not low; not transferred. |
| GPT-6 Luna (high) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (46.669), not high; not transferred. |
| Claude Haiku 5.5 (medium) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (52.36), not medium; not transferred. |
| Muse Ember (xhigh) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No meta/muse-ember row on this board. |
| Muse Ember (max) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No meta/muse-ember row on this board. |
| GPT-6.1 Terra (medium) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.1-terra row on this board. |
| GPT-6.2 Sol (low) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.2-sol row on this board. |
| GPT-6.1 Terra (high) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.1-terra row on this board. |
| GPT-6.1 Sol (medium) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (77.324), not medium; not transferred. |
| GPT-6.2 Sol (medium) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.2-sol row on this board. |
| GPT-6.2 Sol (high) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.2-sol row on this board. |
| GPT-6.2 Sol (xhigh) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.2-sol row on this board. |
| GPT-6.2 Sol (max) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.2-sol row on this board. |
| GPT-6.2 Astra (high) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.2-astra row on this board. |
| GPT-6.2 Astra (xhigh) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.2-astra row on this board. |
| GPT-6.2 Astra (max) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.2-astra row on this board. |
| Claude Fable 5.2 (xhigh) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at high (83.265), not xhigh; not transferred. |
| Claude Fable 5.2 (max) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at high (83.265), not max; not transferred. |
| Gemini 4 Neon (xhigh) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No google/cobalt-c-high-1p00 row on this board. The board lists no Gemini 4 Neon row. |
| Gemini 4 Carbon | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No google/gemini-4-carbon row on this board. |
| Gemini 4 Neon (high) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No google/cobalt-c-high-1p00 row on this board. The board lists no Gemini 4 Neon row. |
| GPT-6.2 Astra (medium) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.2-astra row on this board. |
| Gemini 4 Neon (medium) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No google/cobalt-c-high-1p00 row on this board. The board lists no Gemini 4 Neon row. |
| GPT-6.1 Terra (xhigh) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.1-terra row on this board. |
| Claude Haiku 5.5 (xhigh) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (52.36), not xhigh; not transferred. |
| GPT-6 Luna (xhigh) | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (46.669), not xhigh; not transferred. |
| gpt-6.1-terra-low | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.1-terra row on this board. |
| claude-haiku-5-5-high | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (52.36), not high; not transferred. |
| gpt-6.1-sol-high | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (77.324), not high; not transferred. |
| gpt-6.1-sol-xhigh | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (77.324), not xhigh; not transferred. |
| gpt-6-astra-high | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (80.579), not high; not transferred. |
| gpt-6-astra-xhigh | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (80.579), not xhigh; not transferred. |
| claude-opus-5-5-xhigh | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (81.012), not xhigh; not transferred. |
| gpt-6.1-sol-low | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (77.324), not low; not transferred. |
| gpt-6.1-terra | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No openai/gpt-6.1-terra row on this board. |
| claude-opus-5-5-high | Code Migration v1.1 (Vals) (excluded, O221) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Vals ran this model only at max (81.012), not high; not transferred. |
| GPT-6 Luna (low) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6-luna at max only (Overall 60.42); not transferred. |
| GPT-6 Luna (medium) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6-luna at max only (Overall 60.42); not transferred. |
| Claude Haiku 5.5 (low) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has claude-haiku-5.5 at max only (Overall 68.94); not transferred. |
| GPT-6 Luna (high) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6-luna at max only (Overall 60.42); not transferred. |
| Claude Haiku 5.5 (medium) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has claude-haiku-5.5 at max only (Overall 68.94); not transferred. |
| Muse Ember (xhigh) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No muse-ember row in release 20261106 (nor in the site's model metadata). |
| Muse Ember (max) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No muse-ember row in release 20261106 (nor in the site's model metadata). |
| GPT-6.1 Terra (medium) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.1-terra at max only (Overall 78.57); not transferred. |
| GPT-6.2 Sol (low) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.2-sol at max only (Overall 80.31); not transferred. |
| GPT-6.1 Terra (high) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.1-terra at max only (Overall 78.57); not transferred. |
| GPT-6.1 Sol (medium) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.1-sol at max only (Overall 81.17); not transferred. |
| GPT-6.2 Sol (medium) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.2-sol at max only (Overall 80.31); not transferred. |
| GPT-6.2 Sol (high) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.2-sol at max only (Overall 80.31); not transferred. |
| GPT-6.2 Sol (xhigh) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.2-sol at max only (Overall 80.31); not transferred. |
| GPT-6.2 Astra (high) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.2-astra at max only (Overall 84.87); not transferred. |
| GPT-6.2 Astra (xhigh) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.2-astra at max only (Overall 84.87); not transferred. |
| Claude Fable 5.2 (max) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench has Claude Fable 5.2 at xhigh only (Overall 84.88). Its notes.json states that the max-effort run scored 84.2 overall (against 84.9 at xhigh) but publishes no row or category scores for that run, so the weighted Overall cannot be rebuilt and no value is entered; the stated figure is carried as siteNoteOverallAtMax for the owner's decision (it is the same Overall metric at the same effort, but it is a note, not a table row). Superseded on 2026-12-04 by owner decision O227: the note's 84.2 is entered as a site note (E361; data/swe_tracks.json, provenance siteNote), so this search no longer leaves the leaf missing. |
| Claude Fable 5.2 (high) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has claude-fable-5.2 at xhigh only (Overall 84.88); not transferred. |
| Gemini 4 Neon (high) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gemini-4-neon at xhigh only (Overall 87.44); not transferred. |
| GPT-6.2 Astra (medium) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.2-astra at max only (Overall 84.87); not transferred. |
| Gemini 4 Neon (medium) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gemini-4-neon at xhigh only (Overall 87.44); not transferred. |
| GPT-6.1 Terra (xhigh) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.1-terra at max only (Overall 78.57); not transferred. |
| Claude Haiku 5.5 (xhigh) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has claude-haiku-5.5 at max only (Overall 68.94); not transferred. |
| GPT-6 Luna (xhigh) | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6-luna at max only (Overall 60.42); not transferred. |
| mimo-v2-6-flash | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | No mimo-v2.6-flash row in release 20261106 (nor in the site's model metadata). |
| gpt-6.1-terra-low | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.1-terra at max only (Overall 78.57); not transferred. |
| claude-haiku-5-5-high | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has claude-haiku-5.5 at max only (Overall 68.94); not transferred. |
| gpt-6.1-sol-high | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.1-sol at max only (Overall 81.17); not transferred. |
| gpt-6.1-sol-xhigh | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.1-sol at max only (Overall 81.17); not transferred. |
| gpt-6-astra-high | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6-astra at max only (Overall 84.25); not transferred. |
| gpt-6-astra-xhigh | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6-astra at max only (Overall 84.25); not transferred. |
| claude-opus-5-5-xhigh | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has claude-opus-5.5 at max only (Overall 83.44); not transferred. |
| gpt-6.1-sol-low | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has gpt-6.1-sol at max only (Overall 81.17); not transferred. |
| claude-opus-5-5-high | LiveBench 2.0 Overall | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | LiveBench 2.0 has claude-opus-5.5 at max only (Overall 83.44); not transferred. |
| GPT-6 Luna (low) | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: GPT-6-Luna (Max) [Codex CLI, 2026-11-14] = 73.06; GPT-6-Luna (Xhigh) [Codex CLI, 2026-11-14] = 70.75; GPT-6-Luna (High) [Codex CLI, 2026-11-14] = 67.33; GPT-6-Luna (Medium) [Codex CLI, 2026-11-14] = 56.7. |
| Claude Haiku 5.5 (low) | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: Haiku 5.5 (High) [Claude Code, 2026-11-13] = 76.3; Haiku 5.5 (Medium) [Claude Code, 2026-11-14] = 75.84. |
| Muse Ember (xhigh) | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: Muse Ember 1.0 (Max) [OpenCode, 2026-11-14] = 64.52. |
| GPT-6.2 Sol (xhigh) | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: GPT-6.2-Sol (High) [Codex CLI, 2026-11-20] = 83.53; GPT-6.2-Sol (Medium) [Codex CLI, 2026-11-18] = 83.1; GPT-6.2-Sol (Low) [Codex CLI, 2026-11-18] = 83.08. |
| GPT-6.2 Sol (max) | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: GPT-6.2-Sol (High) [Codex CLI, 2026-11-20] = 83.53; GPT-6.2-Sol (Medium) [Codex CLI, 2026-11-18] = 83.1; GPT-6.2-Sol (Low) [Codex CLI, 2026-11-18] = 83.08. |
| GPT-6.2 Astra (xhigh) | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: GPT-6.2-Astra (High) [Codex CLI, 2026-11-18] = 84.48; GPT-6.2-Astra (Medium) [Codex CLI, 2026-11-18] = 84.06. |
| GPT-6.2 Astra (max) | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: GPT-6.2-Astra (High) [Codex CLI, 2026-11-18] = 84.48; GPT-6.2-Astra (Medium) [Codex CLI, 2026-11-18] = 84.06. |
| Claude Fable 5.2 (xhigh) | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: Fable 5.2 (Medium) [Claude Code, 2026-11-13] = 84.7. |
| Claude Fable 5.2 (max) | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: Fable 5.2 (Medium) [Claude Code, 2026-11-13] = 84.7. |
| Claude Fable 5.2 (high) | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: Fable 5.2 (Medium) [Claude Code, 2026-11-13] = 84.7. |
| Gemini 4 Carbon | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: Gemini 4 Carbon (Medium) [Antigravity, 2026-11-25] = 80.49. |
| Claude Opus 5.5 | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: Opus 5.5 (High) [Claude Code, 2026-11-13] = 84.95; Opus 5.5 (Medium) [Claude Code, 2026-11-13] = 83.15; Opus 5.5 (Low) [Claude Code, 2026-11-13] = 78.19. |
| GPT-6.1 Sol (max) | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: GPT-6.1-Sol (High) [Codex CLI, 2026-11-13] = 83.86; GPT-6.1-Sol (Medium) [Codex CLI, 2026-11-13] = 83.04; GPT-6.1-Sol (Low) [Codex CLI, 2026-11-13] = 78.8. |
| Claude Haiku 5.5 (xhigh) | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: Haiku 5.5 (High) [Claude Code, 2026-11-13] = 76.3; Haiku 5.5 (Medium) [Claude Code, 2026-11-14] = 75.84. |
| gpt-6.1-terra-low | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: GPT-6.1-Terra (Max) [Codex CLI, 2026-11-13] = 77.67; GPT-6.1-Terra (Xhigh) [Codex CLI, 2026-11-13] = 71.99; GPT-6.1-Terra (High) [Codex CLI, 2026-11-13] = 69.31; GPT-6.1-Terra (Medium) [Codex CLI, 2026-11-14] = 68.22. |
| gpt-6.1-sol-xhigh | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: GPT-6.1-Sol (High) [Codex CLI, 2026-11-13] = 83.86; GPT-6.1-Sol (Medium) [Codex CLI, 2026-11-13] = 83.04; GPT-6.1-Sol (Low) [Codex CLI, 2026-11-13] = 78.8. |
| gpt-6-astra-xhigh | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: GPT-6-Astra (High) [Codex CLI, 2026-11-13] = 84.25; GPT-6-Astra (Medium) [Codex CLI, 2026-11-13] = 83.89. |
| claude-opus-5-5-xhigh | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: Opus 5.5 (High) [Claude Code, 2026-11-13] = 84.95; Opus 5.5 (Medium) [Claude Code, 2026-11-13] = 83.15; Opus 5.5 (Low) [Claude Code, 2026-11-13] = 78.19. |
| gpt-6-astra | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: GPT-6-Astra (High) [Codex CLI, 2026-11-13] = 84.25; GPT-6-Astra (Medium) [Codex CLI, 2026-11-13] = 83.89. |
| claude-sonnet-5-5 | AI Coding Daily (excl. bug finding) | 2026-11-26 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | Non-matching rows at other efforts: Sonnet 5.5 (High) [Claude Code, 2026-11-13] = 80.58; Sonnet 5.5 (Medium) [Claude Code, 2026-11-13] = 75.44. |
| Muse Ember (xhigh) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| Muse Ember (max) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Sol (low) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Sol (medium) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Sol (high) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Sol (xhigh) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Sol (max) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Astra (high) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Astra (xhigh) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Astra (max) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| Gemini 4 Neon (xhigh) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| Gemini 4 Carbon | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| Gemini 4 Neon (high) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Astra (medium) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| Gemini 4 Neon (medium) | AA-LCR v1.1 (excluded, O220) | 2026-11-26 | not found | 1 | 2026-11-26: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| Muse Ember (xhigh) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| Muse Ember (max) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Sol (low) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Sol (medium) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Sol (high) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Sol (xhigh) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Sol (max) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Astra (high) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Astra (xhigh) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Astra (max) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| Gemini 4 Neon (xhigh) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| Gemini 4 Neon (high) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.2 Astra (medium) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| Gemini 4 Neon (medium) | GDPval-AA v2.1 (excluded, O220) | 2026-12-03 | not found | 1 | 2026-12-03: 4 queries, 3 candidates (0 registered, 3 rejected) | AA's Intelligence Index v5.0.2 no longer runs this evaluation; its page carries it only for models evaluated before the change. |
| GPT-6.1 Sol (medium) | AI Coding Daily (excl. bug finding) | 2026-12-03 | not found | 1 | 2026-11-26: 7 queries, 0 candidates (0 registered, 0 rejected) | O228: the leaf is 90 points with Improve-Speed. GPT-6.1-Sol (Medium) [Codex CLI, 2026-11-13] has 80 quality points (73.94) and no Improve-Speed score (one of the board's 7 rows without it), so it has no 90-point value; nothing is imputed. No other GPT-6.1-Sol medium row exists. |
| Muse Ember (xhigh) | VulcanBench Frontier v4 (archived) | 2026-12-08 | not found | 2 | 2026-12-04: 2 queries, 0 candidates (0 registered, 0 rejected) | No Muse Ember row at any effort on the v4 board (Meta's only rows are Muse Wonder Full). |
| Muse Ember (max) | VulcanBench Frontier v4 (archived) | 2026-12-08 | not found | 2 | 2026-12-04: 2 queries, 0 candidates (0 registered, 0 rejected) | No Muse Ember row at any effort on the v4 board (Meta's only rows are Muse Wonder Full). |
| Gemini 4 Carbon | VulcanBench Frontier v4 (archived) | 2026-12-08 | not found | 2 | 2026-12-04: 2 queries, 0 candidates (0 registered, 0 rejected) | No Gemini 4 Carbon row at any effort on the v4 board (Gemini 4 Neon only); the v5 board publishes draft data at top effort only, not results. |
| Muse Ember (xhigh) | Argo-Bench v1.4.3 (TextQL) | 2026-12-08 | not found | 2 | 2026-12-04: 2 queries, 0 candidates (0 registered, 0 rejected) | Argo-Bench runs every model at low to extra high only (no max setting) and Gemini 4 Neon only up to high; this configuration has no row at its effort. Nothing is transferred across efforts (O36). |
| Muse Ember (max) | Argo-Bench v1.4.3 (TextQL) | 2026-12-08 | not found | 2 | 2026-12-04: 2 queries, 0 candidates (0 registered, 0 rejected) | Argo-Bench runs every model at low to extra high only (no max setting) and Gemini 4 Neon only up to high; this configuration has no row at its effort. Nothing is transferred across efforts (O36). |
| GPT-6.2 Sol (max) | Argo-Bench v1.4.3 (TextQL) | 2026-12-08 | not found | 2 | 2026-12-04: 2 queries, 0 candidates (0 registered, 0 rejected) | Argo-Bench runs every model at low to extra high only (no max setting) and Gemini 4 Neon only up to high; this configuration has no row at its effort. Nothing is transferred across efforts (O36). |
| GPT-6.2 Astra (max) | Argo-Bench v1.4.3 (TextQL) | 2026-12-08 | not found | 2 | 2026-12-04: 2 queries, 0 candidates (0 registered, 0 rejected) | Argo-Bench runs every model at low to extra high only (no max setting) and Gemini 4 Neon only up to high; this configuration has no row at its effort. Nothing is transferred across efforts (O36). |
| Claude Fable 5.2 (max) | Argo-Bench v1.4.3 (TextQL) | 2026-12-08 | not found | 2 | 2026-12-04: 2 queries, 0 candidates (0 registered, 0 rejected) | Argo-Bench runs every model at low to extra high only (no max setting) and Gemini 4 Neon only up to high; this configuration has no row at its effort. Nothing is transferred across efforts (O36). |
| Gemini 4 Neon (xhigh) | Argo-Bench v1.4.3 (TextQL) | 2026-12-08 | not found | 2 | 2026-12-04: 2 queries, 0 candidates (0 registered, 0 rejected) | Argo-Bench runs every model at low to extra high only (no max setting) and Gemini 4 Neon only up to high; this configuration has no row at its effort. Nothing is transferred across efforts (O36). |
| Claude Opus 5.5 | Argo-Bench v1.4.3 (TextQL) | 2026-12-08 | not found | 2 | 2026-12-04: 2 queries, 0 candidates (0 registered, 0 rejected) | Argo-Bench runs every model at low to extra high only (no max setting) and Gemini 4 Neon only up to high; this configuration has no row at its effort. Nothing is transferred across efforts (O36). |
| GPT-6.1 Sol (max) | Argo-Bench v1.4.3 (TextQL) | 2026-12-08 | not found | 2 | 2026-12-04: 2 queries, 0 candidates (0 registered, 0 rejected) | Argo-Bench runs every model at low to extra high only (no max setting) and Gemini 4 Neon only up to high; this configuration has no row at its effort. Nothing is transferred across efforts (O36). |

## Basket cost components

| Configuration | Component | Cost (USD) | Completeness | Tasks | USD per task | Source |
|---|---|---:|---|---:|---:|---|
| GPT-6.2 Sol (medium) | AA-Briefcase | $47.75 | confirmed-complete | 91 | $0.5248 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (medium) | GDP.pdf | $33.44 | confirmed-complete | 100 | $0.3344 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (medium) | AutomationBench-AA | $118.25 | confirmed-complete | 657 | $0.1800 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (medium) | Terminal-Bench 4.1 (AA Index run) | $44.71 | confirmed-complete | 66 | $0.6775 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (medium) | FrontierCode 2.0 | $60.42 | confirmed-complete | 132 | $0.4577 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (medium) | Terminal-Bench-Science | $72.10 | confirmed-complete | 70 | $1.0300 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (medium) | Coding Agent Index | $184.12 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| GPT-6.2 Sol (high) | AA-Briefcase | $72.17 | confirmed-complete | 91 | $0.7931 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (high) | GDP.pdf | $34.11 | confirmed-complete | 100 | $0.3411 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (high) | AutomationBench-AA | $137.38 | confirmed-complete | 657 | $0.2091 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (high) | Terminal-Bench 4.1 (AA Index run) | $50.86 | confirmed-complete | 66 | $0.7706 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (high) | FrontierCode 2.0 | $86.85 | confirmed-complete | 132 | $0.6579 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (high) | Terminal-Bench-Science | $103.48 | confirmed-complete | 70 | $1.4783 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (high) | Coding Agent Index | $245.96 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| GPT-6.2 Sol (xhigh) | AA-Briefcase | $91.75 | confirmed-complete | 91 | $1.0082 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (xhigh) | GDP.pdf | $35.88 | confirmed-complete | 100 | $0.3588 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (xhigh) | AutomationBench-AA | $155.90 | confirmed-complete | 657 | $0.2373 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (xhigh) | Terminal-Bench 4.1 (AA Index run) | $61.64 | confirmed-complete | 66 | $0.9339 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (xhigh) | FrontierCode 2.0 | $105.79 | confirmed-complete | 132 | $0.8015 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (xhigh) | Terminal-Bench-Science | $104.14 | confirmed-complete | 70 | $1.4877 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (xhigh) | Coding Agent Index | $289.16 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| GPT-6.2 Sol (max) | AA-Briefcase | $142.46 | confirmed-complete | 91 | $1.5655 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (max) | GDP.pdf | $39.64 | confirmed-complete | 100 | $0.3964 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (max) | AutomationBench-AA | $177.83 | confirmed-complete | 657 | $0.2707 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (max) | Terminal-Bench 4.1 (AA Index run) | $85.37 | confirmed-complete | 66 | $1.2935 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (max) | FrontierCode 2.0 | $171.30 | confirmed-complete | 132 | $1.2978 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (max) | Terminal-Bench-Science | $171.73 | confirmed-complete | 70 | $2.4533 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (max) | Coding Agent Index | $391.46 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| Gemini 4 Neon (high) | AA-Briefcase | $384.57 | confirmed-complete | 91 | $4.2261 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (high) | GDP.pdf | $46.56 | confirmed-complete | 100 | $0.4656 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (high) | AutomationBench-AA | $614.66 | confirmed-complete | 657 | $0.9356 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (high) | Terminal-Bench 4.1 (AA Index run) | $324.70 | confirmed-complete | 66 | $4.9197 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (high) | FrontierCode 2.0 | $648.39 | confirmed-complete | 132 | $4.9121 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (high) | Terminal-Bench-Science | $710.47 | confirmed-complete | 70 | $10.1496 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (low) | AA-Briefcase | $16.44 | confirmed-complete | 91 | $0.1806 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (low) | GDP.pdf | $33.12 | confirmed-complete | 100 | $0.3312 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (low) | AutomationBench-AA | $86.12 | confirmed-complete | 657 | $0.1311 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (low) | Terminal-Bench 4.1 (AA Index run) | $23.10 | confirmed-complete | 66 | $0.3500 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (low) | FrontierCode 2.0 | $29.51 | confirmed-complete | 132 | $0.2236 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (low) | Terminal-Bench-Science | $28.58 | confirmed-complete | 70 | $0.4083 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Sol (low) | Coding Agent Index | $104.73 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| Gemini 4 Neon (medium) | AA-Briefcase | $197.27 | confirmed-complete | 91 | $2.1678 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (medium) | GDP.pdf | $37.15 | confirmed-complete | 100 | $0.3715 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (medium) | AutomationBench-AA | $395.07 | confirmed-complete | 657 | $0.6013 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (medium) | Terminal-Bench 4.1 (AA Index run) | $192.99 | confirmed-complete | 66 | $2.9242 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (medium) | FrontierCode 2.0 | $319.95 | confirmed-complete | 132 | $2.4239 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (medium) | Terminal-Bench-Science | $344.82 | confirmed-complete | 70 | $4.9260 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (high) | AA-Briefcase | $254.07 | confirmed-complete | 91 | $2.7920 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (high) | GDP.pdf | $135.62 | confirmed-complete | 100 | $1.3562 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (high) | AutomationBench-AA | $444.40 | confirmed-complete | 657 | $0.6764 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (high) | Terminal-Bench 4.1 (AA Index run) | $164.96 | confirmed-complete | 66 | $2.4994 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (high) | FrontierCode 2.0 | $406.34 | confirmed-complete | 132 | $3.0783 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (high) | Terminal-Bench-Science | $363.40 | confirmed-complete | 70 | $5.1915 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (high) | Coding Agent Index | $763.72 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| GPT-6.2 Astra (xhigh) | AA-Briefcase | $322.35 | confirmed-complete | 91 | $3.5423 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (xhigh) | GDP.pdf | $140.48 | confirmed-complete | 100 | $1.4048 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (xhigh) | AutomationBench-AA | $498.64 | confirmed-complete | 657 | $0.7590 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (xhigh) | Terminal-Bench 4.1 (AA Index run) | $190.13 | confirmed-complete | 66 | $2.8808 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (xhigh) | FrontierCode 2.0 | $494.77 | confirmed-complete | 132 | $3.7483 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (xhigh) | Terminal-Bench-Science | $438.73 | confirmed-complete | 70 | $6.2676 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (xhigh) | Coding Agent Index | $1,029.73 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| GPT-6.1 Sol (max) | AA-Briefcase | $210.45 | confirmed-complete | 91 | $2.3126 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Sol (max) | GDP.pdf | $41.99 | confirmed-complete | 100 | $0.4199 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Sol (max) | AutomationBench-AA | $195.01 | confirmed-complete | 657 | $0.2968 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Sol (max) | Terminal-Bench 4.1 (AA Index run) | $120.30 | confirmed-complete | 66 | $1.8228 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Sol (max) | FrontierCode 2.0 | $149.21 | confirmed-complete | 132 | $1.1304 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Sol (max) | Terminal-Bench-Science | $233.73 | confirmed-complete | 70 | $3.3389 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Sol (max) | Coding Agent Index | $485.12 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| GPT-6.2 Astra (medium) | AA-Briefcase | $114.89 | confirmed-complete | 91 | $1.2625 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (medium) | GDP.pdf | $132.97 | confirmed-complete | 100 | $1.3297 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (medium) | AutomationBench-AA | $374.55 | confirmed-complete | 657 | $0.5701 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (medium) | Terminal-Bench 4.1 (AA Index run) | $115.82 | confirmed-complete | 66 | $1.7549 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (medium) | FrontierCode 2.0 | $252.28 | confirmed-complete | 132 | $1.9112 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (medium) | Terminal-Bench-Science | $395.04 | confirmed-complete | 70 | $5.6435 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (medium) | Coding Agent Index | $387.12 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| GPT-6.1 Sol (medium) | AA-Briefcase | $42.26 | confirmed-complete | 91 | $0.4644 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Sol (medium) | GDP.pdf | $33.75 | confirmed-complete | 100 | $0.3375 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Sol (medium) | AutomationBench-AA | $128.97 | confirmed-complete | 657 | $0.1963 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Sol (medium) | Terminal-Bench 4.1 (AA Index run) | $40.51 | confirmed-complete | 66 | $0.6138 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Sol (medium) | FrontierCode 2.0 | $54.21 | confirmed-complete | 132 | $0.4107 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Sol (medium) | Terminal-Bench-Science | $61.02 | confirmed-complete | 70 | $0.8717 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (xhigh) | AA-Briefcase | $608.91 | confirmed-complete | 91 | $6.6913 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (xhigh) | GDP.pdf | $87.50 | confirmed-complete | 100 | $0.8750 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (xhigh) | AutomationBench-AA | $952.12 | confirmed-complete | 657 | $1.4492 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (xhigh) | Terminal-Bench 4.1 (AA Index run) | $441.97 | confirmed-complete | 66 | $6.6965 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (xhigh) | FrontierCode 2.0 | $1,141.55 | confirmed-complete | 132 | $8.6481 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (xhigh) | Terminal-Bench-Science | $1,286.94 | confirmed-complete | 70 | $18.3848 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Gemini 4 Neon (xhigh) | Coding Agent Index | $2,209.03 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| Claude Haiku 5.5 (xhigh) | AA-Briefcase | $33.29 | confirmed-complete | 91 | $0.3658 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (xhigh) | GDP.pdf | $2.73 | confirmed-complete | 100 | $0.0273 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (xhigh) | AutomationBench-AA | $18.14 | confirmed-complete | 657 | $0.0276 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (xhigh) | Terminal-Bench 4.1 (AA Index run) | $30.38 | confirmed-complete | 66 | $0.4603 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (xhigh) | FrontierCode 2.0 | $33.84 | confirmed-complete | 132 | $0.2563 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (xhigh) | Terminal-Bench-Science | $45.64 | confirmed-complete | 70 | $0.6520 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (high) | AA-Briefcase | $25.08 | confirmed-complete | 91 | $0.2756 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (high) | GDP.pdf | $17.12 | confirmed-complete | 100 | $0.1712 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (high) | AutomationBench-AA | $71.06 | confirmed-complete | 657 | $0.1082 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (high) | Terminal-Bench 4.1 (AA Index run) | $28.88 | confirmed-complete | 66 | $0.4375 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (high) | FrontierCode 2.0 | $51.72 | confirmed-complete | 132 | $0.3919 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (high) | Terminal-Bench-Science | $43.06 | confirmed-complete | 70 | $0.6151 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (medium) | AA-Briefcase | $16.72 | confirmed-complete | 91 | $0.1837 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (medium) | GDP.pdf | $16.67 | confirmed-complete | 100 | $0.1667 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (medium) | AutomationBench-AA | $62.86 | confirmed-complete | 657 | $0.0957 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (medium) | Terminal-Bench 4.1 (AA Index run) | $18.19 | confirmed-complete | 66 | $0.2757 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (medium) | FrontierCode 2.0 | $33.99 | confirmed-complete | 132 | $0.2575 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (medium) | Terminal-Bench-Science | $26.48 | confirmed-complete | 70 | $0.3783 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (xhigh) | AA-Briefcase | $36.93 | confirmed-complete | 91 | $0.4059 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (xhigh) | GDP.pdf | $18.23 | confirmed-complete | 100 | $0.1823 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (xhigh) | AutomationBench-AA | $83.83 | confirmed-complete | 657 | $0.1276 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (xhigh) | Terminal-Bench 4.1 (AA Index run) | $43.36 | confirmed-complete | 66 | $0.6570 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (xhigh) | FrontierCode 2.0 | $75.27 | confirmed-complete | 132 | $0.5702 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.1 Terra (xhigh) | Terminal-Bench-Science | $72.80 | confirmed-complete | 70 | $1.0400 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (max) | AA-Briefcase | $499.50 | confirmed-complete | 91 | $5.4890 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (max) | GDP.pdf | $167.16 | confirmed-complete | 100 | $1.6716 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (max) | AutomationBench-AA | $623.10 | confirmed-complete | 657 | $0.9484 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (max) | Terminal-Bench 4.1 (AA Index run) | $307.43 | confirmed-complete | 66 | $4.6580 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (max) | FrontierCode 2.0 | $774.27 | confirmed-complete | 132 | $5.8657 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (max) | Terminal-Bench-Science | $684.29 | confirmed-complete | 70 | $9.7756 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6.2 Astra (max) | Coding Agent Index | $1,647.65 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| Claude Fable 5.2 (high) | AA-Briefcase | $1,409.28 | confirmed-complete | 91 | $15.4866 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (high) | GDP.pdf | $164.43 | confirmed-complete | 100 | $1.6443 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (high) | AutomationBench-AA | $1,111.12 | confirmed-complete | 657 | $1.6912 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (high) | Terminal-Bench 4.1 (AA Index run) | $888.94 | confirmed-complete | 66 | $13.4688 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (high) | FrontierCode 2.0 | $1,271.86 | confirmed-complete | 132 | $9.6353 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (high) | Terminal-Bench-Science | $1,699.67 | confirmed-complete | 70 | $24.2811 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (high) | Coding Agent Index | $2,417.20 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| Claude Fable 5.2 (max) | AA-Briefcase | $5,400.99 | confirmed-complete | 91 | $59.3515 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (max) | GDP.pdf | $251.79 | confirmed-complete | 100 | $2.5179 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (max) | AutomationBench-AA | $2,922.55 | confirmed-complete | 657 | $4.4483 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (max) | Terminal-Bench 4.1 (AA Index run) | $2,084.92 | confirmed-complete | 66 | $31.5898 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (max) | FrontierCode 2.0 | $5,725.38 | confirmed-complete | 132 | $43.3741 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (max) | Terminal-Bench-Science | $3,164.41 | confirmed-complete | 70 | $45.2059 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (max) | Coding Agent Index | $14,240.29 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| Claude Opus 5.5 (max) | AA-Briefcase | $1,915.18 | confirmed-complete | 91 | $21.0460 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Opus 5.5 (max) | GDP.pdf | $155.23 | confirmed-complete | 100 | $1.5523 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Opus 5.5 (max) | AutomationBench-AA | $938.69 | confirmed-complete | 657 | $1.4288 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Opus 5.5 (max) | Terminal-Bench 4.1 (AA Index run) | $865.21 | confirmed-complete | 66 | $13.1093 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Opus 5.5 (max) | FrontierCode 2.0 | $1,776.08 | confirmed-complete | 132 | $13.4552 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Opus 5.5 (max) | Terminal-Bench-Science | $1,397.97 | confirmed-complete | 70 | $19.9710 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Opus 5.5 (max) | Coding Agent Index | $4,061.44 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| Claude Opus 5.5 (max) | ITBench-AA | $146.00 | confirmed-complete | — | — | AA ITBench-AA total cost chart (labels rounded to USD 1) |
| Claude Fable 5.2 (xhigh) | AA-Briefcase | $2,599.26 | confirmed-complete | 91 | $28.5633 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (xhigh) | GDP.pdf | $184.92 | confirmed-complete | 100 | $1.8492 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (xhigh) | AutomationBench-AA | $1,494.06 | confirmed-complete | 657 | $2.2741 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (xhigh) | Terminal-Bench 4.1 (AA Index run) | $1,373.60 | confirmed-complete | 66 | $20.8121 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (xhigh) | FrontierCode 2.0 | $2,826.64 | confirmed-complete | 132 | $21.4139 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (xhigh) | Terminal-Bench-Science | $2,195.65 | confirmed-complete | 70 | $31.3665 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Fable 5.2 (xhigh) | Coding Agent Index | $4,981.11 | confirmed-complete | — | — | AA Coding Agent Index v2.1 cost to run (mean API cost per task) x 322 tasks |
| GPT-6 Luna (xhigh) | AA-Briefcase | $7.51 | confirmed-complete | 91 | $0.0825 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (xhigh) | GDP.pdf | $2.07 | confirmed-complete | 100 | $0.0207 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (xhigh) | AutomationBench-AA | $15.31 | confirmed-complete | 657 | $0.0233 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (xhigh) | Terminal-Bench 4.1 (AA Index run) | $13.08 | confirmed-complete | 66 | $0.1982 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (xhigh) | FrontierCode 2.0 | $14.56 | confirmed-complete | 132 | $0.1103 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (xhigh) | Terminal-Bench-Science | $23.85 | confirmed-complete | 70 | $0.3408 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (medium) | AA-Briefcase | $12.10 | confirmed-complete | 91 | $0.1330 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (medium) | GDP.pdf | $2.06 | confirmed-complete | 100 | $0.0206 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (medium) | AutomationBench-AA | $12.57 | confirmed-complete | 657 | $0.0191 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (medium) | Terminal-Bench 4.1 (AA Index run) | $12.79 | confirmed-complete | 66 | $0.1938 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (medium) | FrontierCode 2.0 | $10.06 | confirmed-complete | 132 | $0.0762 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (medium) | Terminal-Bench-Science | $17.21 | confirmed-complete | 70 | $0.2458 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (high) | AA-Briefcase | $5.66 | confirmed-complete | 91 | $0.0622 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (high) | GDP.pdf | $1.88 | confirmed-complete | 100 | $0.0188 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (high) | AutomationBench-AA | $13.63 | confirmed-complete | 657 | $0.0207 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (high) | Terminal-Bench 4.1 (AA Index run) | $7.95 | confirmed-complete | 66 | $0.1204 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (high) | FrontierCode 2.0 | $11.15 | confirmed-complete | 132 | $0.0844 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (high) | Terminal-Bench-Science | $16.58 | confirmed-complete | 70 | $0.2368 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (low) | AA-Briefcase | $4.30 | confirmed-complete | 91 | $0.0472 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (low) | GDP.pdf | $1.93 | confirmed-complete | 100 | $0.0193 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (low) | AutomationBench-AA | $10.04 | confirmed-complete | 657 | $0.0153 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (low) | Terminal-Bench 4.1 (AA Index run) | $7.82 | confirmed-complete | 66 | $0.1186 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (low) | FrontierCode 2.0 | $5.13 | confirmed-complete | 132 | $0.0389 | AA Intelligence Index evaluation cost (cost per task x task count) |
| Claude Haiku 5.5 (low) | Terminal-Bench-Science | $7.57 | confirmed-complete | 70 | $0.1082 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (medium) | AA-Briefcase | $3.01 | confirmed-complete | 91 | $0.0331 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (medium) | GDP.pdf | $1.74 | confirmed-complete | 100 | $0.0174 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (medium) | AutomationBench-AA | $10.89 | confirmed-complete | 657 | $0.0166 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (medium) | Terminal-Bench 4.1 (AA Index run) | $4.72 | confirmed-complete | 66 | $0.0716 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (medium) | FrontierCode 2.0 | $6.97 | confirmed-complete | 132 | $0.0528 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (medium) | Terminal-Bench-Science | $9.18 | confirmed-complete | 70 | $0.1312 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (low) | AA-Briefcase | $0.55 | confirmed-complete | 91 | $0.0061 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (low) | GDP.pdf | $1.66 | confirmed-complete | 100 | $0.0166 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (low) | AutomationBench-AA | $3.86 | confirmed-complete | 657 | $0.0059 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (low) | Terminal-Bench 4.1 (AA Index run) | $0.36 | confirmed-complete | 66 | $0.0054 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (low) | FrontierCode 2.0 | $0.97 | confirmed-complete | 132 | $0.0073 | AA Intelligence Index evaluation cost (cost per task x task count) |
| GPT-6 Luna (low) | Terminal-Bench-Science | $0.54 | confirmed-complete | 70 | $0.0078 | AA Intelligence Index evaluation cost (cost per task x task count) |

### AA Index total reconciliation

The seven Index components plus AA's residual reproduce AA's published Intelligence Index total cost.

| Configuration | Index SDLC components | Residual | Reconstructed total | Published total | Reconciled |
|---|---:|---:|---:|---:|---|
| GPT-6.2 Sol (medium) | — | $28.49 | $405.17 | $405.17 | yes |
| GPT-6.2 Sol (high) | — | $67.83 | $552.68 | $552.68 | yes |
| GPT-6.2 Sol (xhigh) | — | $143.01 | $698.10 | $698.10 | yes |
| GPT-6.2 Sol (max) | — | $319.94 | $1,108.28 | $1,108.28 | yes |
| Gemini 4 Neon (high) | — | $965.26 | $3,694.62 | $3,694.62 | yes |
| GPT-6.2 Sol (low) | — | $7.35 | $224.22 | $224.22 | yes |
| Gemini 4 Neon (medium) | — | $378.28 | $1,865.54 | $1,865.54 | yes |
| GPT-6.2 Astra (high) | — | $237.99 | $2,006.78 | $2,006.78 | yes |
| GPT-6.2 Astra (xhigh) | — | $398.52 | $2,483.62 | $2,483.62 | yes |
| GPT-6.1 Sol (max) | — | $173.29 | $1,123.97 | $1,123.97 | yes |
| GPT-6.2 Astra (medium) | — | $71.24 | $1,456.80 | $1,456.80 | yes |
| GPT-6.1 Sol (medium) | — | $27.86 | $388.57 | $388.57 | yes |
| Gemini 4 Neon (xhigh) | — | $3,268.91 | $7,787.91 | $7,787.91 | yes |
| Claude Haiku 5.5 (xhigh) | — | $28.68 | $192.70 | $192.70 | yes |
| GPT-6.1 Terra (high) | — | $29.87 | $266.79 | $266.79 | yes |
| GPT-6.1 Terra (medium) | — | $15.45 | $190.36 | $190.36 | yes |
| GPT-6.1 Terra (xhigh) | — | $69.75 | $400.18 | $400.18 | yes |
| GPT-6.2 Astra (max) | — | $1,474.73 | $4,530.46 | $4,530.46 | yes |
| Claude Fable 5.2 (high) | — | $565.13 | $7,110.43 | $7,105.77 | yes |
| Claude Fable 5.2 (max) | — | $2,644.96 | $22,195.00 | $22,191.42 | yes |
| Claude Opus 5.5 (max) | — | $1,863.54 | $8,911.91 | $8,909.67 | yes |
| Claude Fable 5.2 (xhigh) | — | $1,072.23 | $11,746.35 | $11,741.62 | yes |
| GPT-6 Luna (xhigh) | — | $9.37 | $85.74 | $85.74 | yes |
| Claude Haiku 5.5 (medium) | — | $5.91 | $72.70 | $72.70 | yes |
| GPT-6 Luna (high) | — | $5.73 | $62.58 | $62.58 | yes |
| Claude Haiku 5.5 (low) | — | $2.81 | $39.60 | $39.60 | yes |
| GPT-6 Luna (medium) | — | $3.03 | $39.55 | $39.55 | yes |
| GPT-6 Luna (low) | — | $1.14 | $9.09 | $9.09 | yes |

## DeepSWE v1.1 AA chart configurations (withdrawn by AA, not scored)

AA withdrew DeepSWE v1.1 from its Coding Agent Index (v2.0, October 2026) and the owner dropped it as a quality leaf in favour of FrontierCode (O49); this is AA's last capture, kept for the record. The AA chart published 42 DeepSWE v1.1 configurations across 113 tasks, observed 2026-10-17T19:26:26Z. Each keeps its displayed agent, model and effort; only exact matches enter a score.

| # | Agent | Evaluated model variant | Effort | pass@1 | ValueRank match | Note |
|---:|---|---|---|---:|---|---|
| 1 | Antigravity CLI | Gemini 4 Argon | high | 78.8% | Exact: gemini-4-argon | Exact variant: chart model Gemini 4 Argon (high) matches the roster display name 'Gemini 4 Argon' at effort high. |
| 2 | Muse Code | Muse Wonder Full | max | 77.0% | Exact: muse-wonder-full | Exact variant: chart model Muse Wonder Full (max) matches the roster display name 'Muse Wonder Full' at effort max. |
| 3 | Muse Code | Muse Wonder | max | 75.8% | Exact: muse-wonder | Exact variant: chart model Muse Wonder (max) matches the roster display name 'Muse Wonder' at effort max. |
| 4 | Codex | GPT-6.1 Sol | xhigh | 73.2% | Exact: gpt-6.1-sol-xhigh | Exact variant: chart model GPT-6.1 Sol (xhigh) matches the roster AA short name 'GPT-6.1 Sol' at effort xhigh. |
| 5 | Muse Code | Muse Spark 1.3 | xhigh | 73.2% | Exact: muse-spark-1-3-xhigh | Exact variant: chart model Muse Spark 1.3 (xhigh) matches the roster AA short name 'Muse Spark 1.3' at effort xhigh. |
| 6 | Devin Fusion CLI | Claude Opus 5.5 Max + GPT-6 Luna High | not shown | 72.6% | not in roster | No ValueRank roster model has this chart model name. It is a composite agent configuration. |
| 7 | Grok Build | Grok 4.7 | xhigh | 72.6% | Exact: grok-4.7 | Exact variant: chart model Grok 4.7 (xhigh) matches the roster display name 'Grok 4.7' at effort xhigh. |
| 8 | Codex | GPT-5.6 Sol | max | 72.3% | Exact: gpt-5.6-sol | Exact variant: chart model GPT-5.6 Sol (max) matches the roster display name 'GPT-5.6 Sol' at effort max. |
| 9 | Claude Code | Sonnet 5.5 | max | 72.0% | Exact: claude-sonnet-5-5 | Exact variant: chart model Sonnet 5.5 (max) matches the roster display name 'Claude Sonnet 5.5' at effort max. |
| 10 | Codex | GPT-6.1 Sol | medium | 72.0% | Exact: gpt-6.1-sol-medium | Exact variant: chart model GPT-6.1 Sol (medium) matches the roster AA short name 'GPT-6.1 Sol' at effort medium. |
| 11 | Muse Code | Muse Spark 1.3 | max | 71.7% | Exact: muse-spark-1-3 | Exact variant: chart model Muse Spark 1.3 (max) matches the roster display name 'Muse Spark 1.3' at effort max. |
| 12 | Codex | GPT-6.1 Sol | high | 70.5% | Exact: gpt-6.1-sol-high | Exact variant: chart model GPT-6.1 Sol (high) matches the roster AA short name 'GPT-6.1 Sol' at effort high. |
| 13 | Codex | GPT-6.1 Sol | max | 69.6% | Exact: gpt-6.1-sol | Exact variant: chart model GPT-6.1 Sol (max) matches the roster display name 'GPT-6.1 Sol' at effort max. |
| 14 | Codex | GPT-6 Sol | max | 69.0% | Exact: gpt-6-sol | Exact variant: chart model GPT-6 Sol (max) matches the roster display name 'GPT-6 Sol' at effort max. |
| 15 | Claude Code | Opus 5.5 | max | 68.4% | Exact: claude-opus-5-5 | Exact variant: chart model Opus 5.5 (max) matches the roster display name 'Claude Opus 5.5' at effort max. |
| 16 | Claude Code | Sonnet 5.5 | xhigh | 68.4% | Exact: claude-sonnet-5-5-xhigh | Exact variant: chart model Sonnet 5.5 (xhigh) matches the roster AA short name 'Claude Sonnet 5.5' at effort xhigh. |
| 17 | Kimi Code CLI | Kimi K3 | not shown | 68.4% | effort unconfirmed | The chart row shows no effort; the roster's selected configuration is max, so the variant cannot be confirmed and no result is transferred. |
| 18 | Codex | GPT-6 Astra | max | 67.6% | Exact: gpt-6-astra | Exact variant: chart model GPT-6 Astra (max) matches the roster display name 'GPT-6 Astra' at effort max. |
| 19 | Codex | GPT-6.1 Sol | low | 67.6% | Exact: gpt-6.1-sol-low | Exact variant: chart model GPT-6.1 Sol (low) matches the roster AA short name 'GPT-6.1 Sol' at effort low. |
| 20 | Devin Fusion CLI | GPT-6 Astra XHigh + SWE-2 Medium | not shown | 67.3% | not in roster | No ValueRank roster model has this chart model name. It is a composite agent configuration. |
| 21 | Claude Code | Sonnet 5.5 | high | 66.7% | Exact: claude-sonnet-5-5-high | Exact variant: chart model Sonnet 5.5 (high) matches the roster AA short name 'Claude Sonnet 5.5' at effort high. |
| 22 | Codex | GPT-5.6 Luna | max | 66.4% | Exact: gpt-5.6-luna | Exact variant: chart model GPT-5.6 Luna (max) matches the roster display name 'GPT-5.6 Luna' at effort max. |
| 23 | Antigravity SDK | Gemini 3.8 Flash | high | 65.8% | Exact: gemini-3.8-flash | Exact variant: chart model Gemini 3.8 Flash (high) matches the roster display name 'Gemini 3.8 Flash' at effort high. |
| 24 | Claude Code | Sonnet 5.5 | medium | 65.5% | Exact: claude-sonnet-5-5-medium | Exact variant: chart model Sonnet 5.5 (medium) matches the roster AA short name 'Claude Sonnet 5.5' at effort medium. |
| 25 | Grok Build | Grok 4.6 | xhigh | 64.9% | Exact: grok-4.6-xhigh | Exact variant: chart model Grok 4.6 (xhigh) matches the roster AA short name 'Grok 4.6' at effort xhigh. |
| 26 | Claude Code | Fable 5.1 | max | 64.3% | Exact: claude-fable-5-1 | Exact variant: chart model Fable 5.1 (max) matches the roster display name 'Claude Fable 5.1' at effort max. AA labels this configuration 'with fallback'; the marker is recorded but does not affect matching. |
| 27 | Codex | GPT-6 Luna | max | 63.7% | Exact: gpt-6-luna | Exact variant: chart model GPT-6 Luna (max) matches the roster display name 'GPT-6 Luna' at effort max. |
| 28 | Devin Fusion CLI | Claude Fable 5.1 XHigh + SWE-2 Medium | not shown | 63.1% | not in roster | No ValueRank roster model has this chart model name. It is a composite agent configuration. |
| 29 | Claude Code | Opus 5 | max | 62.5% | Exact: claude-opus-5 | Exact variant: chart model Opus 5 (max) matches the roster display name 'Claude Opus 5' at effort max. |
| 30 | Claude Code | Sonnet 5.5 | low | 61.9% | Exact: claude-sonnet-5-5-low | Exact variant: chart model Sonnet 5.5 (low) matches the roster AA short name 'Claude Sonnet 5.5' at effort low. |
| 31 | Claude Code | Step 5 Preview | not shown | 61.9% | not in roster | No ValueRank roster model has this chart model name. |
| 32 | Opencode | GLM-5.3 | max | 61.4% | Exact: glm-5.3 | Exact variant: chart model GLM-5.3 (max) matches the roster display name 'GLM-5.3' at effort max. |
| 33 | Muse Code | Muse Spark Open | xhigh | 60.2% | not in roster | No ValueRank roster model has this chart model name. |
| 34 | Codex | DeepSeek V4 Pro 0813 | max | 57.2% | Exact: deepseek-v4-pro | Exact variant: chart model DeepSeek V4 Pro 0813 (max) matches the roster AA short name 'DeepSeek V4 Pro 0813' at effort max. |
| 35 | Codex | DeepSeek V4 Flash 0731 | max | 54.3% | Exact: deepseek-v4-flash | Exact variant: chart model DeepSeek V4 Flash 0731 (max) matches the roster AA short name 'DeepSeek V4 Flash 0731' at effort max. |
| 36 | Claude Code | Qwen3.8 Max | not shown | 51.0% | Exact: qwen3.8-max | Exact variant: chart model Qwen3.8 Max (no effort) matches the roster display name 'Qwen3.8 Max' at effort no effort. |
| 37 | Claude Code | Haiku 5.5 | xhigh | 49.0% | Exact: claude-haiku-5-5 | Exact variant: chart model Haiku 5.5 (xhigh) matches the roster display name 'Claude Haiku 5.5' at effort xhigh. |
| 38 | Claude Code | Haiku 5.5 | medium | 47.5% | Exact: claude-haiku-5-5-medium | Exact variant: chart model Haiku 5.5 (medium) matches the roster AA short name 'Claude Haiku 5.5' at effort medium. |
| 39 | Claude Code | Haiku 5.5 | high | 46.3% | Exact: claude-haiku-5-5-high | Exact variant: chart model Haiku 5.5 (high) matches the roster AA short name 'Claude Haiku 5.5' at effort high. |
| 40 | Claude Code | Haiku 5.5 | max | 46.0% | Exact: claude-haiku-5-5-max | Exact variant: chart model Haiku 5.5 (max) matches the roster AA short name 'Claude Haiku 5.5' at effort max. |
| 41 | Claude Code | Haiku 5.5 | low | 45.4% | Exact: claude-haiku-5-5-low | Exact variant: chart model Haiku 5.5 (low) matches the roster AA short name 'Claude Haiku 5.5' at effort low. |
| 42 | Mirror | Beam 1.0 | not shown | 39.8% | not in roster | No ValueRank roster model has this chart model name. |

## Terminal-Bench 4.1 official rows

55 official rows (8 of 31 cohort matches), observed 2026-12-03T05:05:57Z. The published ± is the source's 95% confidence interval (used by stream S1M). Since O37 the Terminal-Bench leaf is AA's own run; these rows cross-check it and fill a gap. Matched agents for cohort rows, in the registered preference order (E225): Claude Code 1, Codex 1.

| Rank | Base model | Agent | Resolution rate | Tokens | Cost |
|---|---|---|---:|---|---:|
| 1 | Copilot Fusion | GitHub Copilot | 71.2% ± 2.9% | 3.3B | $2,000 |
| 2 | Opus 5.5 | Claude Code | 65.8% ± 3.1% | 8.0B | $4,700 |
| 2 | Fable 5.2 | Claude Code | 65.8% ± 2.8% | 15.7B | $16,500 |
| 4 | Gemini 4 Carbon | Antigravity CLI | 64.5% ± 3.2% | 3.8B | $1,400 |
| 5 | Sonnet 5.5 | Claude Code | 63.9% ± 3.0% | 19.4B | $7,300 |
| 6 | GPT-6.2 Astra | Codex | 62.1% ± 2.3% | 1.1B | $1,400 |
| 7 | GPT-6.2 Sol | Codex | 61.5% ± 2.8% | 1.1B | $300 |
| 8 | Gemini 4 Neon | Antigravity CLI | 61.2% ± 2.8% | 3.2B | $1,900 |
| 9 | GPT-6.1 Sol | Codex | 60.9% ± 3.0% | 1.5B | $600 |
| 10 | GPT-6 Astra | Codex | 60.3% ± 2.8% | 1.5B | $3,300 |
| 11 | Kimi K3.1 Pro | Claude Code | 59.7% ± 4.2% | 3.2B | $1,100 |
| 12 | Fable 5.1 | Claude Code | 57.6% ± 3.3% | 2.3B | $4,900 |
| 13 | Gemini 4 Hydrogen | Antigravity CLI | 56.4% ± 3.0% | 3.6B | $800 |
| 14 | Gemini 4 Argon | Antigravity CLI | 55.5% ± 2.8% | 2.8B | $1,100 |
| 15 | Opus 5 | Claude Code | 53.3% ± 3.1% | 6.9B | $6,100 |
| 15 | GPT-6.1 Terra | Codex | 53.3% ± 3.1% | 8.5B | $900 |
| 17 | GPT-6 Sol | Codex | 50.3% ± 3.2% | 5.0B | $1,500 |
| 18 | Muse Wonder | Muse Code | 47.0% ± 3.8% | 5.5B | $2,500 |
| 19 | Qwen4 Max | mini-swe-agent | 45.2% ± 3.5% | 11.6B | $1,300 |
| 20 | Fable 5 | Claude Code | 44.8% ± 3.8% | 3.8B | $7,300 |
| 21 | GLM-5.3 | Claude Code | 41.2% ± 3.3% | 8.7B | $2,700 |
| 22 | Haiku 5.5 | Claude Code | 40.0% ± 3.6% | 12.1B | $1,000 |
| 23 | Grok 4.7 | Grok Build | 38.8% ± 3.6% | 5.5B | $3,700 |
| 24 | GPT-5.6 Sol | Codex | 38.5% ± 3.8% | 4.4B | $2,500 |
| 24 | DeepSeek V4.1 Flash 1017 | Claude Code | 38.5% ± 3.8% | 8.2B | $200 |
| 26 | Hy4 | Claude Code | 37.9% ± 3.5% | 5.3B | $300 |
| 27 | GLM-5.3-Flash | Claude Code | 37.0% ± 3.6% | 8.2B | $400 |
| 28 | Muse Ember | Muse Code | 30.6% ± 3.8% | 8.1B | $200 |
| 29 | Mistral Large 4 | Claude Code | 27.6% ± 3.9% | 5.8B | $700 |
| 30 | Qwen3.8-Max-0902 | Claude Code | 27.0% ± 3.9% | 3.0B | $4,600 |
| 30 | MiMo V2.6 Pro | mini-swe-agent | 27.0% ± 3.6% | 7.8B | $300 |
| 32 | Opus 4.8 | Claude Code | 23.6% ± 3.6% | 6.4B | $6,500 |
| 33 | Kimi K3 | Claude Code | 23.0% ± 3.7% | 4.9B | $1,900 |
| 34 | Ember-1 | mini-swe-agent | 21.8% ± 3.5% | 11.9B | $4,700 |
| 35 | GPT-5.6 Terra | Codex | 21.5% ± 3.3% | 5.7B | $1,700 |
| 36 | Grok 4.6 | Grok Build | 19.7% ± 3.1% | 4.0B | $3,600 |
| 37 | Hy4 Preview | Claude Code | 19.1% ± 3.1% | 6.0B | $700 |
| 38 | Gemini 3.8 Flash | mini-SWE-agent | 18.2% ± 3.4% | 17.2B | $1,800 |
| 39 | GPT-5.6 Luna | Codex | 17.6% ± 2.9% | 11.6B | $300 |
| 40 | MiMo V2.6 Flash | mini-swe-agent | 16.1% ± 3.4% | 9.9B | $200 |
| 41 | GPT-6 Luna | Codex | 15.2% ± 2.7% | 3.9B | $100 |
| 42 | Muse Spark 1.3 | Muse Code | 14.8% ± 3.0% | 9.0B | — |
| 43 | Inkling Small 2 | mini-swe-agent | 13.0% ± 2.8% | 27.5B | $1,000 |
| 44 | Gemini 3.7 Flash | mini-SWE-agent | 12.4% ± 2.5% | 11.1B | $1,300 |
| 44 | Grok 4.5 | Grok Build | 12.4% ± 2.6% | 3.4B | $2,100 |
| 46 | Sonnet 5 | Claude Code | 12.1% ± 3.0% | 21.6B | $9,600 |
| 47 | Hy4 Flash | mini-swe-agent | 11.8% ± 2.8% | 4.5B | $0 |
| 48 | MiniMax M3 | mini-swe-agent | 7.6% ± 2.8% | 16.5B | $1,100 |
| 49 | DeepSeek V4 Pro 0813 | Claude Code | 6.7% ± 2.5% | 3.8B | $700 |
| 50 | Beam 1.0 | mini-swe-agent | 6.4% ± 1.7% | 4.1B | $200 |
| 51 | Gemini 3.1 Pro | Antigravity CLI | 2.7% ± 1.7% | 7.9B | $3,700 |
| 52 | GPT-5.4 Mini | Codex | 1.8% ± 1.3% | 4.2B | $700 |
| 53 | Inkling Small | mini-swe-agent | 0.9% ± 0.9% | 0.4B | $0 |
| 54 | Nemotron 3.5 Super VL | mini-swe-agent | 0.3% ± 0.6% | 3.3B | $200 |
| 55 | Inkling | mini-swe-agent | 0.0% ± 0.0% | 1.4B | $1,000 |

## Bug Hunt Bench matched runs

Owner-published runs at commit `d13ba73c108df1183a120223249d247a200639d3`; the record is the owner's largest-sample mean for the exact model and effort, and the leaf (owner decisions O163 and O170) is its planted bugs fixed (of 105, the board's own score) plus the genuine unplanted bugs it fixed, as a percentage of the live board's largest planted plus largest unplanted counts over every run, recomputed at every release, with the harness that result was run on (E206). No ranked configuration has Bug Hunt results on two harnesses at the same effort (E224).

| Model | Evaluated model | Planted bugs fixed of 105 | Unplanted bugs fixed | Leaf (sum, O163) | Runs | Effort | Harness |
|---|---|---:|---:|---:|---:|---|---|
| GPT-6 Luna (low) | GPT-6 Luna (low effort) | 4.0 | 9.0 | 13.0 | 1 | low | Codex CLI |
| GPT-6 Luna (medium) | GPT-6 Luna (medium effort) | 4.0 | 0.0 | 4.0 | 1 | medium | Codex CLI |
| Claude Haiku 5.5 (low) | Haiku 5.5 (low effort) | 11.0 | 2.0 | 13.0 | 1 | low | Claude Code |
| GPT-6 Luna (high) | GPT-6 Luna (high effort) | 9.0 | 9.0 | 18.0 | 1 | high | Codex CLI |
| Claude Haiku 5.5 (medium) | Haiku 5.5 (medium effort) | 12.0 | 4.0 | 16.0 | 1 | medium | Claude Code |
| GPT-6.1 Terra (medium) | GPT-6.1 Terra (medium effort) - mean of 3 | 7.3 | 7.3 | 14.6 | 3 | medium | Codex CLI |
| GPT-6.2 Sol (low) | GPT-6.2 Sol (low effort) - mean of 3 | 36.0 | 28.7 | 64.7 | 3 | low | Codex CLI |
| GPT-6.1 Terra (high) | GPT-6.1 Terra (high effort) - mean of 3 | 9.7 | 6.7 | 16.4 | 3 | high | Codex CLI |
| GPT-6.1 Sol (medium) | GPT-6.1 Sol (medium effort) - mean of 2 | 29.0 | 30.5 | 59.5 | 2 | medium | Codex CLI |
| GPT-6.2 Sol (medium) | GPT-6.2 Sol (medium effort) - mean of 3 | 45.7 | 49.3 | 95.0 | 3 | medium | Codex CLI |
| GPT-6.2 Sol (high) | GPT-6.2 Sol (high effort) - mean of 3 | 49.7 | 52.7 | 102.4 | 3 | high | Codex CLI |
| GPT-6.2 Sol (xhigh) | GPT-6.2 Sol (xhigh effort) - mean of 3 | 49.0 | 52.3 | 101.3 | 3 | xhigh | Codex CLI |
| GPT-6.2 Sol (max) | GPT-6.2 Sol (max effort) - mean of 3 | 54.7 | 56.0 | 110.7 | 3 | max | Codex CLI |
| GPT-6.2 Astra (high) | GPT-6.2 Astra (high effort) - mean of 5 | 59.6 | 76.2 | 135.8 | 5 | high | Codex CLI |
| GPT-6.2 Astra (xhigh) | GPT-6.2 Astra (xhigh effort) - mean of 5 | 60.2 | 72.0 | 132.2 | 5 | xhigh | Codex CLI |
| GPT-6.2 Astra (max) | GPT-6.2 Astra (max effort) - mean of 3 | 62.7 | 60.0 | 122.7 | 3 | max | Codex CLI |
| Claude Fable 5.2 (xhigh) | Fable 5.2 (xhigh effort) - mean of 3 | 49.0 | 16.7 | 65.7 | 3 | xhigh | Claude Code |
| Claude Fable 5.2 (max) | Fable 5.2 (max effort) - mean of 3 | 58.0 | 24.7 | 82.7 | 3 | max | Claude Code |
| Claude Fable 5.2 (high) | Fable 5.2 (high effort) - mean of 2 | 43.0 | 16.5 | 59.5 | 2 | high | Claude Code |
| Gemini 4 Neon (xhigh) | Gemini 4 Neon (xhigh effort, Antigravity CLI 1.5.20) - mean of 5 | 60.4 | 48.6 | 109.0 | 5 | xhigh | Antigravity CLI |
| Gemini 4 Carbon | Gemini 4 Carbon (high effort, Antigravity CLI) - mean of 3 | 57.3 | 25.0 | 82.3 | 3 | high | Antigravity CLI |
| Gemini 4 Neon (high) | Gemini 4 Neon (high effort, Antigravity CLI 1.5.20) - mean of 5 | 57.6 | 43.2 | 100.8 | 5 | high | Antigravity CLI |
| Claude Opus 5.5 | Opus 5.5 (max effort) - mean of 3 | 41.7 | 9.0 | 50.7 | 3 | max | Claude Code |
| GPT-6.2 Astra (medium) | GPT-6.2 Astra (medium effort) - mean of 3 | 50.3 | 62.7 | 113.0 | 3 | medium | Codex CLI |
| Gemini 4 Neon (medium) | Gemini 4 Neon (medium effort, Antigravity CLI 1.5.20) - mean of 3 | 44.0 | 24.3 | 68.3 | 3 | medium | Antigravity CLI |
| GPT-6.1 Sol (max) | GPT-6.1 Sol (max effort) - mean of 3 | 44.3 | 65.3 | 109.6 | 3 | max | Codex CLI |
| GPT-6.1 Terra (xhigh) | GPT-6.1 Terra (xhigh effort) - mean of 3 | 11.3 | 17.0 | 28.3 | 3 | xhigh | Codex CLI |
| Claude Haiku 5.5 (xhigh) | Haiku 5.5 (xhigh effort) - mean of 3 | 18.3 | 6.7 | 25.0 | 3 | xhigh | Claude Code |
| GPT-6 Luna (xhigh) | GPT-6 Luna (xhigh effort) | 14.0 | 12.0 | 26.0 | 1 | xhigh | Codex CLI |

## Plan routes

Route evidence as of 2026-12-03. Full allocation regimes, workloads and notes are in [data/plan_cost_routes.json](data/plan_cost_routes.json).

| Plan | Eligible configurations | Monthly fee | Value Multiple | Evidence | Source model | Source date | Source |
|---|---|---:|---:|---|---|---|---|
| ChatGPT Plus $20 · GPT-6.1 Sol | GPT-6.1 Sol (max) | $20.00 | 10.55× | Controlled account measurement / workload projection | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · GPT-6 Astra | gpt-6-astra | $20.00 | 8.1× | Controlled account measurement / workload projection | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | gpt-5.6-sol | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | gpt-5.6-luna | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | gpt-5.5 | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | gpt-6-sol | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | gpt-6-luna | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · same-model measurement, another effort (O88, O90) | gpt-6.1-sol-xhigh | $20.00 | 10.55× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · same-model measurement, another effort (O88, O90) | gpt-6.1-sol-high | $20.00 | 10.55× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · same-model measurement, another effort (O88, O90) | GPT-6.1 Sol (medium) | $20.00 | 10.55× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · same-model measurement, another effort (O88, O90) | gpt-6.1-sol-low | $20.00 | 10.55× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · GPT-6.1 Sol | GPT-6.1 Sol (max) | $100.00 | 10.55× | Controlled account measurement / workload projection | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · GPT-6 Astra | gpt-6-astra | $100.00 | 13.22× | Controlled account measurement / workload projection | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | gpt-5.6-sol | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | gpt-5.6-luna | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | gpt-5.5 | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | gpt-6-sol | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | gpt-6-luna | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · same-model measurement, another effort (O88, O90) | gpt-6.1-sol-xhigh | $100.00 | 10.55× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · same-model measurement, another effort (O88, O90) | gpt-6.1-sol-high | $100.00 | 10.55× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · same-model measurement, another effort (O88, O90) | GPT-6.1 Sol (medium) | $100.00 | 10.55× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · same-model measurement, another effort (O88, O90) | gpt-6.1-sol-low | $100.00 | 10.55× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · GPT-6.1 Sol | GPT-6.1 Sol (max) | $200.00 | 10.42× | Controlled account measurement / workload projection | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · GPT-6 Astra | gpt-6-astra | $200.00 | 14.485× | Controlled account measurement / workload projection | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | gpt-5.6-sol | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | gpt-5.6-luna | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | gpt-5.5 | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | gpt-6-sol | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | gpt-6-luna | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · same-model measurement, another effort (O88, O90) | gpt-6.1-sol-xhigh | $200.00 | 10.42× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · same-model measurement, another effort (O88, O90) | gpt-6.1-sol-high | $200.00 | 10.42× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · same-model measurement, another effort (O88, O90) | GPT-6.1 Sol (medium) | $200.00 | 10.42× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · same-model measurement, another effort (O88, O90) | gpt-6.1-sol-low | $200.00 | 10.42× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · GPT-6.1 Sol | GPT-6.1 Sol (max) | $500.00 | 10.772× | Controlled account measurement / workload projection | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · GPT-6 Astra | gpt-6-astra | $500.00 | 13.91× | Controlled account measurement / workload projection | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | gpt-5.6-sol | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | gpt-5.6-luna | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | gpt-5.5 | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | gpt-6-sol | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | gpt-6-luna | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · same-model measurement, another effort (O88, O90) | gpt-6.1-sol-xhigh | $500.00 | 10.772× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · same-model measurement, another effort (O88, O90) | gpt-6.1-sol-high | $500.00 | 10.772× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · same-model measurement, another effort (O88, O90) | GPT-6.1 Sol (medium) | $500.00 | 10.772× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · same-model measurement, another effort (O88, O90) | gpt-6.1-sol-low | $500.00 | 10.772× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| Claude Pro $20 · Opus 5.5 | Claude Opus 5.5 | $20.00 | 58.9× | Controlled account measurement / workload projection; outranked on this plan by claude-pro-wokey-o235 (O235, O78) | Opus 5.5 | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| Claude Max $100 · Opus 5.5 | Claude Opus 5.5 | $100.00 | 57.25× | Controlled account measurement / workload projection; outranked on this plan by claude-max5x-wokey-o235 (O235, O78) | Opus 5.5 | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| Claude Max $200 · Opus 5.5 | Claude Opus 5.5 | $200.00 | 58.63× | Controlled account measurement / workload projection; outranked on this plan by claude-max20x-wokey-o235 (O235, O78) | Opus 5.5 | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| Claude Pro $20 · Wokey gateway median (49 accounts, week 12-07 to 12-14), owner-admitted, no owner reading (O235) | Claude Opus 5.5, claude-opus-5-5-high, claude-opus-5-5-xhigh, claude-opus-5-5-medium | $20.00 | 44.4167× | Wokey gateway median admitted as a concordant report pair by the owner, corroborated by owner measurement where one exists (O235) | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Max $100 · Wokey gateway median (10 accounts, week 11-30 to 12-07), corroborated by owner measurement (O235) | Claude Opus 5.5, claude-opus-5-5-high, claude-opus-5-5-xhigh, claude-opus-5-5-medium | $100.00 | 34.0167× | Wokey gateway median admitted as a concordant report pair by the owner, corroborated by owner measurement where one exists (O235) | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · Wokey gateway median (25 accounts, week 12-07 to 12-14), corroborated by owner measurement (O235) | Claude Opus 5.5, claude-opus-5-5-high, claude-opus-5-5-xhigh, claude-opus-5-5-medium | $200.00 | 42.77× | Wokey gateway median admitted as a concordant report pair by the owner, corroborated by owner measurement where one exists (O235) | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · Fable 5.1 on Wokey, labelled assumption (O235) | claude-fable-5-1 | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · Fable 5.1 on Wokey, labelled assumption (O235) | claude-fable-5-1 | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| MiMo Token Plan Lite $6 · quota ceiling (provider-derived) | mimo-v2-6-pro | $6.00 | 0.984× | Provider quota ceiling (owner decision O46; not a measurement) | — | 2026-10-21 | [Source](https://mimo.mi.com/docs/en-US/price/token-plan) |
| MiMo Token Plan Standard $16 · quota ceiling (provider-derived) | mimo-v2-6-pro | $16.00 | 0.99× | Provider quota ceiling (owner decision O46; not a measurement) | — | 2026-10-21 | [Source](https://mimo.mi.com/docs/en-US/price/token-plan) |
| MiMo Token Plan Pro $50 · quota ceiling (provider-derived) | mimo-v2-6-pro | $50.00 | 1.0944× | Provider quota ceiling (owner decision O46; not a measurement) | — | 2026-10-21 | [Source](https://mimo.mi.com/docs/en-US/price/token-plan) |
| MiMo Token Plan Max $100 · quota ceiling (provider-derived) | mimo-v2-6-pro | $100.00 | 1.1808× | Provider quota ceiling (owner decision O46; not a measurement) | — | 2026-10-21 | [Source](https://mimo.mi.com/docs/en-US/price/token-plan) |
| MiMo Token Plan Lite $6 · quota ceiling (provider-derived) | mimo-v2-6-flash | $6.00 | 0.9567× | Provider quota ceiling (owner decision O46; not a measurement) | — | 2026-10-21 | [Source](https://mimo.mi.com/docs/en-US/price/token-plan) |
| MiMo Token Plan Standard $16 · quota ceiling (provider-derived) | mimo-v2-6-flash | $16.00 | 0.9625× | Provider quota ceiling (owner decision O46; not a measurement) | — | 2026-10-21 | [Source](https://mimo.mi.com/docs/en-US/price/token-plan) |
| MiMo Token Plan Pro $50 · quota ceiling (provider-derived) | mimo-v2-6-flash | $50.00 | 1.064× | Provider quota ceiling (owner decision O46; not a measurement) | — | 2026-10-21 | [Source](https://mimo.mi.com/docs/en-US/price/token-plan) |
| MiMo Token Plan Max $100 · quota ceiling (provider-derived) | mimo-v2-6-flash | $100.00 | 1.148× | Provider quota ceiling (owner decision O46; not a measurement) | — | 2026-10-21 | [Source](https://mimo.mi.com/docs/en-US/price/token-plan) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | claude-opus-5 | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | claude-fable-5 | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | claude-opus-4.8 | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | claude-sonnet-5 | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | Claude Haiku 5.5 (xhigh) | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5 | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | claude-haiku-5-5-max | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | claude-haiku-5-5-high | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | Claude Haiku 5.5 (medium) | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | Claude Haiku 5.5 (low) | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5-xhigh | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5-high | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5-medium | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Pro $20 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5-low | $20.00 | 44.4167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-pro-vs-max) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | claude-opus-5 | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | claude-fable-5 | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | claude-opus-4.8 | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | claude-sonnet-5 | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | Claude Haiku 5.5 (xhigh) | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5 | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | claude-haiku-5-5-max | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | claude-haiku-5-5-high | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | Claude Haiku 5.5 (medium) | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | Claude Haiku 5.5 (low) | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5-xhigh | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5-high | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5-medium | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5-low | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | claude-opus-5 | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | claude-fable-5 | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | claude-opus-4.8 | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | claude-sonnet-5 | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | Claude Haiku 5.5 (xhigh) | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5 | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | claude-haiku-5-5-max | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | claude-haiku-5-5-high | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | Claude Haiku 5.5 (medium) | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | Claude Haiku 5.5 (low) | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5-xhigh | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5-high | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5-medium | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | claude-sonnet-5-5-low | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Pro $20 · same-model measurement, another effort (O88, O90) | claude-opus-5-5-high | $20.00 | 58.9× | Same-model measurement from another effort (owner decisions O88, O90); outranked on this plan by claude-pro-wokey-o235 (O235, O78) | Opus 5.5 | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| Claude Max 5x $100 · same-model measurement, another effort (O88, O90) | claude-opus-5-5-high | $100.00 | 57.25× | Same-model measurement from another effort (owner decisions O88, O90); outranked on this plan by claude-max5x-wokey-o235 (O235, O78) | Opus 5.5 | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| Claude Max 20x $200 · same-model measurement, another effort (O88, O90) | claude-opus-5-5-high | $200.00 | 58.63× | Same-model measurement from another effort (owner decisions O88, O90); outranked on this plan by claude-max20x-wokey-o235 (O235, O78) | Opus 5.5 | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| Claude Pro $20 · same-model measurement, another effort (O88, O90) | claude-opus-5-5-xhigh | $20.00 | 58.9× | Same-model measurement from another effort (owner decisions O88, O90); outranked on this plan by claude-pro-wokey-o235 (O235, O78) | Opus 5.5 | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| Claude Max 5x $100 · same-model measurement, another effort (O88, O90) | claude-opus-5-5-xhigh | $100.00 | 57.25× | Same-model measurement from another effort (owner decisions O88, O90); outranked on this plan by claude-max5x-wokey-o235 (O235, O78) | Opus 5.5 | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| Claude Max 20x $200 · same-model measurement, another effort (O88, O90) | claude-opus-5-5-xhigh | $200.00 | 58.63× | Same-model measurement from another effort (owner decisions O88, O90); outranked on this plan by claude-max20x-wokey-o235 (O235, O78) | Opus 5.5 | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| Claude Pro $20 · same-model measurement, another effort (O88, O90) | claude-opus-5-5-medium | $20.00 | 58.9× | Same-model measurement from another effort (owner decisions O88, O90); outranked on this plan by claude-pro-wokey-o235 (O235, O78) | Opus 5.5 | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| Claude Max 5x $100 · same-model measurement, another effort (O88, O90) | claude-opus-5-5-medium | $100.00 | 57.25× | Same-model measurement from another effort (owner decisions O88, O90); outranked on this plan by claude-max5x-wokey-o235 (O235, O78) | Opus 5.5 | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| Claude Max 20x $200 · same-model measurement, another effort (O88, O90) | claude-opus-5-5-medium | $200.00 | 58.63× | Same-model measurement from another effort (owner decisions O88, O90); outranked on this plan by claude-max20x-wokey-o235 (O235, O78) | Opus 5.5 | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6 Luna (low) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6 Luna (low) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6 Luna (low) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6 Luna (low) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6 Luna (medium) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6 Luna (medium) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6 Luna (medium) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6 Luna (medium) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6 Luna (high) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6 Luna (high) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6 Luna (high) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6 Luna (high) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | gpt-6.1-terra-low | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | gpt-6.1-terra-low | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | gpt-6.1-terra-low | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | gpt-6.1-terra-low | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6.1 Terra (medium) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6.1 Terra (medium) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6.1 Terra (medium) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6.1 Terra (medium) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6.1 Terra (high) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6.1 Terra (high) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6.1 Terra (high) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6.1 Terra (high) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6.1 Terra (xhigh) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6.1 Terra (xhigh) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6.1 Terra (xhigh) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6.1 Terra (xhigh) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | gpt-6.1-terra | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | gpt-6.1-terra | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | gpt-6.1-terra | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | gpt-6.1-terra | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6 Luna (xhigh) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6 Luna (xhigh) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6 Luna (xhigh) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6 Luna (xhigh) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · same-model measurement, another effort (O88, O90) | gpt-6-astra-high | $20.00 | 8.1× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · same-model measurement, another effort (O88, O90) | gpt-6-astra-high | $100.00 | 13.22× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · same-model measurement, another effort (O88, O90) | gpt-6-astra-high | $200.00 | 14.485× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · same-model measurement, another effort (O88, O90) | gpt-6-astra-high | $500.00 | 13.91× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · same-model measurement, another effort (O88, O90) | gpt-6-astra-xhigh | $20.00 | 8.1× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · same-model measurement, another effort (O88, O90) | gpt-6-astra-xhigh | $100.00 | 13.22× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · same-model measurement, another effort (O88, O90) | gpt-6-astra-xhigh | $200.00 | 14.485× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · same-model measurement, another effort (O88, O90) | gpt-6-astra-xhigh | $500.00 | 13.91× | Same-model measurement from another effort (owner decisions O88, O90) | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | gpt-5.6-luna-low | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | gpt-5.6-luna-low | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | gpt-5.6-luna-low | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | gpt-5.6-luna-low | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| OpenCode Go $10 · DeepSeek V4.1 Flash · published dollar limit ($100 a month) | deepseek-v4-1-flash-1017 | $10.00 | 10× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · Gemini 4 Argon · published dollar limit ($30 a month) | gemini-4-argon | $10.00 | 3× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · Claude Haiku 5.5 (xhigh) · published dollar limit ($15 a month) | Claude Haiku 5.5 (xhigh) | $10.00 | 1.5× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · Claude Haiku 5.5 (high) · published dollar limit ($15 a month) | claude-haiku-5-5-high | $10.00 | 1.5× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · Claude Haiku 5.5 (low) · published dollar limit ($15 a month) | Claude Haiku 5.5 (low) | $10.00 | 1.5× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · Claude Haiku 5.5 (max) · published dollar limit ($15 a month) | claude-haiku-5-5-max | $10.00 | 1.5× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · Claude Haiku 5.5 (medium) · published dollar limit ($15 a month) | Claude Haiku 5.5 (medium) | $10.00 | 1.5× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · GPT-6 Luna (max) · published dollar limit ($15 a month) | gpt-6-luna | $10.00 | 1.5× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · GPT-6 Luna (high) · published dollar limit ($15 a month) | GPT-6 Luna (high) | $10.00 | 1.5× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · GPT-6 Luna (low) · published dollar limit ($15 a month) | GPT-6 Luna (low) | $10.00 | 1.5× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · GPT-6 Luna (medium) · published dollar limit ($15 a month) | GPT-6 Luna (medium) | $10.00 | 1.5× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · GPT-6 Luna (xhigh) · published dollar limit ($15 a month) | GPT-6 Luna (xhigh) | $10.00 | 1.5× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · Kimi K3.1 Pro · published dollar limit ($15 a month) | kimi-k3-1-pro | $10.00 | 1.5× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| OpenCode Go $10 · MiMo-V2.6-Pro · published dollar limit ($15 a month) | mimo-v2-6-pro | $10.00 | 1.5× | Published dollar limit (owner decisions O198 and O203; the plan's terms, read after the release cutoff, not a measurement) | — | 2026-11-11 | [Source](https://opencode.ai/docs/console/go/) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | Claude Fable 5.2 (max) | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | Claude Fable 5.2 (high) | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Max $100 · common Claude assumption (Wokey, O235) | Claude Fable 5.2 (xhigh) | $100.00 | 34.0167× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | Claude Fable 5.2 (max) | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | Claude Fable 5.2 (high) | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| Claude Ultra $200 · common Claude assumption (Wokey, O235) | Claude Fable 5.2 (xhigh) | $200.00 | 42.77× | Provisional assumption | — | 2026-12-14 | [Source](https://wokey.ai/claude-max-limits) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6.2 Sol (low) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6.2 Sol (low) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6.2 Sol (low) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6.2 Sol (low) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6.2 Sol (medium) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6.2 Sol (medium) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6.2 Sol (medium) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6.2 Sol (medium) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6.2 Sol (high) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6.2 Sol (high) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6.2 Sol (high) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6.2 Sol (high) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6.2 Sol (xhigh) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6.2 Sol (xhigh) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6.2 Sol (xhigh) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6.2 Sol (xhigh) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6.2 Sol (max) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6.2 Sol (max) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6.2 Sol (max) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6.2 Sol (max) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6.2 Astra (medium) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6.2 Astra (medium) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6.2 Astra (medium) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6.2 Astra (medium) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6.2 Astra (high) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6.2 Astra (high) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6.2 Astra (high) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6.2 Astra (high) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6.2 Astra (xhigh) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6.2 Astra (xhigh) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6.2 Astra (xhigh) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6.2 Astra (xhigh) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · common GPT assumption | GPT-6.2 Astra (max) | $20.00 | 8.1× | Provisional assumption | GPT-6 Astra | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 100 $100 · common GPT assumption | GPT-6.2 Astra (max) | $100.00 | 10.55× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 200 $200 · common GPT assumption | GPT-6.2 Astra (max) | $200.00 | 10.42× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Pro 500 $500 · common GPT assumption | GPT-6.2 Astra (max) | $500.00 | 10.772× | Provisional assumption | GPT-6.1 Sol | 2026-10-06 | [Source](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) |
| ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) | GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh) | $20.00 | 11.72× | end user report | — | 2026-11-27 | [Source](https://www.reddit.com/r/codex/comments/1y753sp/) |
| ChatGPT Plus $20 · GPT-6.2 Astra · two end-user reports (O223, O218 precedent) | GPT-6.2 Astra (max), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh) | $20.00 | 8.19× | end user report | — | 2026-11-29 | [Source](https://www.reddit.com/r/codex/comments/1y8h9ix/) |
| Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) | Gemini 4 Neon (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium) | $19.99 | 27.93× | end user report | — | 2026-11-30 | [Source](https://aicodingdaily.com/subscription-usage) |
| Muse Code Power $50 · Muse Ember 1.1 · owner measurement counted as a concordant report pair (O234) | muse-ember-1-1 | $50.00 | 11.48× | Owner measurement counted as a concordant report pair (O234) | — | 2026-12-17 | [Source](research/2026-12-17-muse-ember-1-1-plan-reading/2026-12-17-muse-power-value.md) |

### Plan amounts and their lineage

Each routed row's amount with what it measures, how it was derived and which objects it comes from (E166, E168); a configuration without an eligible route has no Plan row and none (O224).

| Configuration | Amount (USD per fee period) | Measures | Derivation | Workload | Cash object | Measurement object |
|---|---:|---|---|---|---|---|
| GPT-6.2 Astra (xhigh) | $5,386 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | chatgpt-pro500-gpt-6.2-astra-xhigh-common-gpt-assumption:month cash | chatgpt-pro500-gpt-6.2-astra-xhigh-common-gpt-assumption |
| GPT-6.2 Astra (max) | $5,386 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | chatgpt-pro500-gpt-6.2-astra-common-gpt-assumption:month cash | chatgpt-pro500-gpt-6.2-astra-common-gpt-assumption |
| GPT-6.2 Astra (high) | $5,386 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | chatgpt-pro500-gpt-6.2-astra-high-common-gpt-assumption:month cash | chatgpt-pro500-gpt-6.2-astra-high-common-gpt-assumption |
| Gemini 4 Neon (high) | $558 | measured-workload consumption | measurement record: its recorded numerator U_obs = M_obs x F_obs (end user api priced usage) | the route's measurement workload | google-ai-pro-gemini-4-neon-user-reports#m1:month cash | google-ai-pro-gemini-4-neon-user-reports#m1 |
| Gemini 4 Neon (xhigh) | $558 | measured-workload consumption | measurement record: its recorded numerator U_obs = M_obs x F_obs (end user api priced usage) | the route's measurement workload | google-ai-pro-gemini-4-neon-user-reports#m1:month cash | google-ai-pro-gemini-4-neon-user-reports#m1 |
| Claude Fable 5.2 (max) | $8,554 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | claude-max20x-claude-fable-5-2-common-opus55-assumption:month cash | claude-max20x-claude-fable-5-2-common-opus55-assumption |
| GPT-6.2 Astra (medium) | $5,386 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | chatgpt-pro500-gpt-6.2-astra-medium-common-gpt-assumption:month cash | chatgpt-pro500-gpt-6.2-astra-medium-common-gpt-assumption |
| GPT-6.2 Sol (max) | $234 | measured-workload consumption | measurement record: its recorded numerator U_obs = M_obs x F_obs (end user api priced usage) | the route's measurement workload | chatgpt-plus-gpt-6.2-sol-user-reports#m1:month cash | chatgpt-plus-gpt-6.2-sol-user-reports#m1 |
| GPT-6.2 Sol (xhigh) | $234 | measured-workload consumption | measurement record: its recorded numerator U_obs = M_obs x F_obs (end user api priced usage) | the route's measurement workload | chatgpt-plus-gpt-6.2-sol-user-reports#m1:month cash | chatgpt-plus-gpt-6.2-sol-user-reports#m1 |
| GPT-6.2 Sol (high) | $234 | measured-workload consumption | measurement record: its recorded numerator U_obs = M_obs x F_obs (end user api priced usage) | the route's measurement workload | chatgpt-plus-gpt-6.2-sol-user-reports#m1:month cash | chatgpt-plus-gpt-6.2-sol-user-reports#m1 |
| Claude Fable 5.2 (xhigh) | $8,554 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | claude-max20x-claude-fable-5-2-xhigh-common-opus55-assumption:month cash | claude-max20x-claude-fable-5-2-xhigh-common-opus55-assumption |
| Claude Fable 5.2 (high) | $8,554 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | claude-max20x-claude-fable-5-2-high-common-opus55-assumption:month cash | claude-max20x-claude-fable-5-2-high-common-opus55-assumption |
| Gemini 4 Neon (medium) | $558 | measured-workload consumption | measurement record: its recorded numerator U_obs = M_obs x F_obs (end user api priced usage) | the route's measurement workload | google-ai-pro-gemini-4-neon-user-reports#m1:month cash | google-ai-pro-gemini-4-neon-user-reports#m1 |
| GPT-6.2 Sol (medium) | $234 | measured-workload consumption | measurement record: its recorded numerator U_obs = M_obs x F_obs (end user api priced usage) | the route's measurement workload | chatgpt-plus-gpt-6.2-sol-user-reports#m1:month cash | chatgpt-plus-gpt-6.2-sol-user-reports#m1 |
| Claude Opus 5.5 (max) | $888 | measured-workload consumption | measurement record: its recorded numerator U_obs = M_obs x F_obs (gateway api priced usage) | the route's measurement workload | claude-pro-wokey-o235:month cash | claude-pro-wokey-o235 |
| GPT-6.1 Sol (max) | $5,386 | measured-workload capacity | measurement record: its recorded numerator U_obs = M_obs x F_obs (workload capacity projection) | the route's measurement workload | chatgpt-pro500-gpt61sol-semianalysis:month cash | chatgpt-pro500-gpt61sol-semianalysis |
| GPT-6.1 Sol (medium) | $5,386 | measured-workload consumption (another effort) | same-model measurement: the multiple measured at another effort times this route's cash (O88, O90) | the route's measurement workload | chatgpt-pro500-gpt-6.1-sol-medium-common-gpt-assumption:month cash | chatgpt-pro500-gpt-6.1-sol-medium-common-gpt-assumption |
| GPT-6.1 Terra (xhigh) | $5,386 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | chatgpt-pro500-gpt-6.1-terra-xhigh-common-gpt-assumption:month cash | chatgpt-pro500-gpt-6.1-terra-xhigh-common-gpt-assumption |
| GPT-6.2 Sol (low) | $234 | measured-workload consumption | measurement record: its recorded numerator U_obs = M_obs x F_obs (end user api priced usage) | the route's measurement workload | chatgpt-plus-gpt-6.2-sol-user-reports#m1:month cash | chatgpt-plus-gpt-6.2-sol-user-reports#m1 |
| Claude Haiku 5.5 (xhigh) | $888 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | claude-pro-claude-haiku-5-5-common-opus55-assumption:month cash | claude-pro-claude-haiku-5-5-common-opus55-assumption |
| GPT-6.1 Terra (high) | $5,386 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | chatgpt-pro500-gpt-6.1-terra-high-common-gpt-assumption:month cash | chatgpt-pro500-gpt-6.1-terra-high-common-gpt-assumption |
| Claude Haiku 5.5 (medium) | $888 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | claude-pro-claude-haiku-5-5-medium-common-opus55-assumption:month cash | claude-pro-claude-haiku-5-5-medium-common-opus55-assumption |
| GPT-6.1 Terra (medium) | $5,386 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | chatgpt-pro500-gpt-6.1-terra-medium-common-gpt-assumption:month cash | chatgpt-pro500-gpt-6.1-terra-medium-common-gpt-assumption |
| GPT-6 Luna (xhigh) | $5,386 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | chatgpt-pro500-gpt-6-luna-xhigh-common-gpt-assumption:month cash | chatgpt-pro500-gpt-6-luna-xhigh-common-gpt-assumption |
| Claude Haiku 5.5 (low) | $888 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | claude-pro-claude-haiku-5-5-low-common-opus55-assumption:month cash | claude-pro-claude-haiku-5-5-low-common-opus55-assumption |
| GPT-6 Luna (high) | $5,386 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | chatgpt-pro500-gpt-6-luna-high-common-gpt-assumption:month cash | chatgpt-pro500-gpt-6-luna-high-common-gpt-assumption |
| GPT-6 Luna (low) | $5,386 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | chatgpt-pro500-gpt-6-luna-low-common-gpt-assumption:month cash | chatgpt-pro500-gpt-6-luna-low-common-gpt-assumption |
| GPT-6 Luna (medium) | $5,386 | assumed consumption | authorised assumption: the donor's multiple times this route's cash | the route's measurement workload | chatgpt-pro500-gpt-6-luna-medium-common-gpt-assumption:month cash | chatgpt-pro500-gpt-6-luna-medium-common-gpt-assumption |

## Evidence bundle

Bundle hash `77d5fedd42b195ded85a2208da2ec0a6197c8b605ae443c7d84b82040a445853`: every published output is rebuilt from these artifacts at the pinned publication clock (npm run verify:docs), never from live pages.

| Key | Artifact | SHA-256 | Captured | Extractor |
|---|---|---|---|---|
| snapshot | `data/aa/aa_v432_snapshot.json` | `71306f6a2acb42e00d6441da67781e1fb09d986936e7ba454e2970a3322b6162` | 2026-12-03T04:51:13Z | valuerank.capture_aa |
| bugHunt | `data/bug_hunt.json` | `4318311539d845218a8bed544f1b25b91f46754deff28f368d3be11b3318b604` | 2026-12-03 | editorial capture of the owner's published results (source commit recorded) |
| tb4 | `data/tb4.json` | `370f994d30a607f5498ffa5e8589ba434bd2d6f81503cc2224da95928bb37874` | 2026-12-03T04:56:55.354Z | scripts/scrape-tb4.js, then valuerank.build_tb4 |
| codingAgents | `data/aa/coding_agents_capture.json` | `65d7535e40bba197f16c8f0cdcd17f2d5320b5870cec95942fbf926ba8494190` | 2026-12-03T04:51:33Z | valuerank.capture_coding_agents |
| costCharts | `data/aa/cost_charts_capture.json` | `affda9c5e7e1fbf0fa51bd57648c3014c02e78afc2113cee3244a731759fdcb0` | 2026-12-03T04:52:40.966Z | scripts/capture-aa-cost-charts.js |
| configurationMap | `data/v3_configuration_map.json` | `0df7476ca87e44661de7fba9405574ac301df64134d987ddbed920ed743f828c` | 2026-12-03 | editorial pinning from the research capture |
| codingAgentsManifest | `data/aa/coding_agents_manifest.json` | `99801280c6e25a804b3a8ae18a6cd2e0960693e2e286314378174d51dfe37603` | 2026-12-03 | editorial manifest of every AA Coding Agent Index row, reviewed at each capture (O64) |
| frontierCapture | `data/aa_frontier_capture.json` | `85fea902ba196ce8e6bbca5e7ee98513549e2e21ca4bbcb4a518044b42429e4a` | 2026-12-03T02:59:02Z | browser capture of AA's Intelligence Index vs cost chart from public tooltips (frontier membership, E195; unevaluated cheaper siblings, E201) |
| roster | `data/aa_mapping.json` | `3eb9a836aace30df39733cbd7c1a3676b6e16c6b72833c647be6ba4985339c4e` | 2026-12-03T02:59:02Z | editorial roster: every configuration AA plots on its rendered frontier or within 3 Index points of it (O51) |
| bugHuntScoreboard | `data/bug_hunt_scoreboard.json` | `29469ada173aa45c51c6bded01d69124e104273bbeab51212338fbcb517e8734` | 2026-12-03T04:54:02Z | the owner's combined scoreboard at the pinned commit (O31 roster check) |
| planRoutes | `data/plan_cost_routes.json` | `247a3ba64bc6d2e1fabd2feb37242cc2ee364c670ec3946fc4529b7dc7414d5d` | 2026-12-03 | editorial Plan evidence registry |
| priceRecords | `data/price_records.json` | `0c32e22ffec53a7ad9939927c8016a975c74e8b05d9ee05fe29f920cd1007ae5` | 2026-11-26T13:45:00Z | editorial E141 price-record registry (superseded and promotional tariffs) |
| leafEvidence | `data/leaf_evidence.json` | `68ec562160e903b8c420a4dda5e1849f4c31d8e147b9c830ff0ca2233e45d8b6` | 2026-12-08 | editorial supplementary leaf evidence and the exhaustive-search log (O36) |
| cognitionFrontierCode | `data/cognition_frontiercode.json` | `3cdaa39685b20a177424eab2d4cf300a98d128b0355082e232a67fa3edebdaac` | 2026-12-03 | Cognition's FrontierCode leaderboard data (https://cognition.com/data/frontiercode-leaderboard/data.json), captured unchanged (O37) |
| sweTracks | `data/swe_tracks.json` | `ce3b6b83466ed12c7883cc1a2d4fde0903eb6148932047cdd8b3f2706756b4a1` | 2026-12-03T04:55:23Z | research/2026-10-23-swe-benchmarks/build_swe_tracks.py from the verified coverage captures (O53-O55) |
| planReports | `data/plan_reports.json` | `ba54f85cff4528b0c50b9c1d67f384fb71af0fa3db4ec5954fc745ff6d47ef3e` | 2026-11-30 | editorial table of every O71 user report with the facts E270 needs; the build derives admission from it (O81) |
| aaPreviousCapture | `data/aa/aa_previous_capture.json` | `26c0419faed1ec96b77b8e28b700425f0f5da1a093dcddabd6f0e12963df66d4` | 2026-11-26T02:59:01Z | valuerank.capture_aa: digest of the model-page capture this one replaced (I60) |
| fallbackPrices | `data/fallback_prices.json` | `3ab915c9d8ad8a357d7dbcc326dd39a2af64e89b5ef312477d68ea3f3cf50ea9` | 2026-11-01T11:59:15Z | editorial capture of the list API prices of AA's named fallback models (O158 sensitivity only) |
| sourceRereads | `data/source_rereads.json` | `c982efc6c6080bd7b224d5b0e4dd7c92efbd0f6bad9f3630799273b096b4ab95` | 2026-11-26 | editorial record of the O68 re-reads, each 'unchanged' result verified against the re-read file |
| aaFootnotes | `data/aa/aa_footnote_register.json` | `ccc742e1cca305fa88b80b48d7f46e89392cee8225353f8daa88ec5e174d59a4` | 2026-12-03T02:59:02Z | editorial register of every AA note the captures record (the chart's footnotes, and from O103 the model pages, Coding Agent Index and cost charts), by exact text, each classified once (O100, O103) |
| anchors:common | `data/v3_frozen_common.json` | `329de25afda266ecce60593c1c025d7196d1184f755ab5017047ec55e8aa2eb2` | 2026-12-03 | valuerank.value_v3 freeze |
| anchors | `data/v3_frozen.json` | `605e16e0dac6b199d26792bd0ffe9a5eca92092cf0cade3813ab7a566be7b887` | 2026-12-03 | valuerank.value_v3 freeze |
| anchors:aicd | `data/v3_frozen_aicd.json` | `fa7d980cc12dcad11933755642827d893ea44768698e0382586bed7b36510a33` | 2026-12-03 | valuerank.value_v3 freeze |


## AA intelligence and total-cost comparison

Observed 2026-12-03T02:59:02Z; Artificial Analysis Intelligence Index v5.0. Scope: Complete displayed intelligence versus total evaluation cost Pareto line with all 161 catalog models selected; 141 eligible plotted points, every one read from its public tooltip. This is not ValueRank's composite-quality frontier.. Reconciliation: reconciled. This view compares AA intelligence index with AA total evaluation cost in USD. Primary composite-rank eligibility is shown separately. Membership is AA's directly observed displayed frontier; no frontier is recomputed from these rows. Source selected 161 models, plotted 141 eligible points, and displayed 20 frontier points. Public metric/export gaps are shown explicitly. All 8 distinct frontier model families are required in the main ranking using exact selected configurations; 7 are included. Other effort configurations remain separate comparison entries. 11 plotted configurations from 9 families lie within 3 Index points of the rendered frontier; 8 of those families are in the main ranking, 0 are deferred.

| Exact AA model | AA ID | Intelligence index | Total evaluation cost (USD) | Observed comparison | Primary rank status | Primary evidence gaps |
|---|---|---|---|---|---|---|
| [GPT-6 Luna (low)](https://artificialanalysis.ai/models/gpt-6-luna-low) | gpt-6-luna-low | 10 (rounded) | $9.09 | Observed AA frontier | Primary ranked | None |
| [GPT-6 Luna (medium)](https://artificialanalysis.ai/models/gpt-6-luna-medium) | gpt-6-luna-medium | 18 (rounded) | $39.55 | Observed AA frontier | Primary ranked | None |
| [Claude Haiku 5.5 (low)](https://artificialanalysis.ai/models/claude-haiku-5-5-low) | claude-haiku-5-5-low | 19 (rounded) | $39.60 | Observed AA frontier | Primary ranked | None |
| [GPT-6 Luna (high)](https://artificialanalysis.ai/models/gpt-6-luna-high) | gpt-6-luna-high | 21 (rounded) | $62.58 | Observed AA frontier | Primary ranked | None |
| [Claude Haiku 5.5 (medium)](https://artificialanalysis.ai/models/claude-haiku-5-5-medium) | claude-haiku-5-5-medium | 25 (rounded) | $72.70 | Observed AA frontier | Primary ranked | None |
| [Muse Ember (xhigh)](https://artificialanalysis.ai/models/muse-ember-xhigh) | muse-ember-xhigh | 34 (rounded) | $95.73 | Observed AA frontier | Unranked: incomplete benchmark evidence (O36) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no Bug Hunt Bench, AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |
| [Muse Ember (max)](https://artificialanalysis.ai/models/muse-ember) | muse-ember | 36 (rounded) | $117.12 | Observed AA frontier | Unranked: incomplete benchmark evidence (O36) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no Bug Hunt Bench, VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL) |
| [GPT-6.1 Terra (medium)](https://artificialanalysis.ai/models/gpt-6-1-terra-medium) | gpt-6-1-terra-medium | 38 (rounded) | $190.36 | Observed AA frontier | Primary ranked | None |
| [GPT-6.2 Sol (low)](https://artificialanalysis.ai/models/gpt-6-2-sol-low) | gpt-6-2-sol-low | 41 (rounded) | $224.22 | Observed AA frontier | Primary ranked | None |
| [GPT-6.1 Terra (high)](https://artificialanalysis.ai/models/gpt-6-1-terra-high) | gpt-6-1-terra-high | 43 (rounded) | $266.79 | Observed AA frontier | Primary ranked | None |
| [GPT-6.1 Sol (medium)](https://artificialanalysis.ai/models/gpt-6-1-sol-medium) | gpt-6-1-sol-medium | 46 (rounded) | $388.57 | Observed AA frontier | Primary ranked | None |
| [GPT-6.2 Sol (medium)](https://artificialanalysis.ai/models/gpt-6-2-sol-medium) | gpt-6-2-sol-medium | 52 (rounded) | $405.17 | Observed AA frontier | Primary ranked | None |
| [GPT-6.2 Sol (high)](https://artificialanalysis.ai/models/gpt-6-2-sol-high) | gpt-6-2-sol-high | 55 (rounded) | $552.68 | Observed AA frontier | Primary ranked | None |
| [GPT-6.2 Sol (xhigh)](https://artificialanalysis.ai/models/gpt-6-2-sol-xhigh) | gpt-6-2-sol-xhigh | 56 (rounded) | $698.10 | Observed AA frontier | Primary ranked | None |
| [GPT-6.2 Sol (max)](https://artificialanalysis.ai/models/gpt-6-2-sol) | gpt-6-2-sol | 57 (rounded) | $1,108.28 | Observed AA frontier | Primary ranked | None |
| [GPT-6.2 Astra (high)](https://artificialanalysis.ai/models/gpt-6-2-astra-high) | gpt-6-2-astra-high | 60 (rounded) | $2,006.78 | Observed AA frontier | Primary ranked | None |
| [GPT-6.2 Astra (xhigh)](https://artificialanalysis.ai/models/gpt-6-2-astra-xhigh) | gpt-6-2-astra-xhigh | 62 (rounded) | $2,483.62 | Observed AA frontier | Primary ranked | None |
| [GPT-6.2 Astra (max)](https://artificialanalysis.ai/models/gpt-6-2-astra) | gpt-6-2-astra | 62 (rounded) | $4,530.46 | Observed AA frontier | Primary ranked | None |
| [Claude Fable 5.2 (xhigh)](https://artificialanalysis.ai/models/claude-fable-5-2-xhigh) | claude-fable-5-2-xhigh | 62 (rounded) | $11,741.62 | Observed AA frontier | Primary ranked | None |
| [Claude Fable 5.2 (max)](https://artificialanalysis.ai/models/claude-fable-5-2) | claude-fable-5-2 | 65 (rounded) | $22,191.42 | Observed AA frontier | Primary ranked | None |
| [GPT-6 Luna (xhigh)](https://artificialanalysis.ai/models/gpt-6-luna-xhigh) | gpt-6-luna-xhigh | 23 (rounded) | $85.74 | Near AA frontier (within 3 Index points) | Primary ranked | None |
| [Claude Haiku 5.5 (xhigh)](https://artificialanalysis.ai/models/claude-haiku-5-5-xhigh) | claude-haiku-5-5-xhigh | 35 (rounded) | $192.70 | Near AA frontier (within 3 Index points) | Primary ranked | None |
| [GPT-6.1 Terra (xhigh)](https://artificialanalysis.ai/models/gpt-6-1-terra-xhigh) | gpt-6-1-terra-xhigh | 45 (rounded) | $400.18 | Near AA frontier (within 3 Index points) | Primary ranked | None |
| [GPT-6.1 Sol (max)](https://artificialanalysis.ai/models/gpt-6-1-sol) | gpt-6-1-sol | 55 (rounded) | $1,123.97 | Near AA frontier (within 3 Index points) | Primary ranked | None |
| [GPT-6.2 Astra (medium)](https://artificialanalysis.ai/models/gpt-6-2-astra-medium) | gpt-6-2-astra-medium | 57 (rounded) | $1,456.80 | Near AA frontier (within 3 Index points) | Primary ranked | None |
| [Gemini 4 Neon (medium)](https://artificialanalysis.ai/models/gemini-4-neon-medium) | gemini-4-neon-medium | 55 (rounded) | $1,865.54 | Near AA frontier (within 3 Index points) | Primary ranked | None |
| [Gemini 4 Neon (high)](https://artificialanalysis.ai/models/gemini-4-neon-high) | gemini-4-neon-high | 60 (rounded) | $3,694.62 | Near AA frontier (within 3 Index points) | Primary ranked | None |
| [Claude Fable 5.2 (high)](https://artificialanalysis.ai/models/claude-fable-5-2-high) | claude-fable-5-2-high | 62 (rounded) | $7,105.77 | Near AA frontier (within 3 Index points) | Primary ranked | None |
| [Gemini 4 Neon (xhigh)](https://artificialanalysis.ai/models/gemini-4-neon) | gemini-4-neon | 62 (rounded) | $7,787.91 | Near AA frontier (within 3 Index points) | Primary ranked | None |
| [Gemini 4 Carbon (high)](https://artificialanalysis.ai/models/gemini-4-carbon) | gemini-4-carbon | 60 (rounded) | $8,239.69 | Near AA frontier (within 3 Index points) | Unranked: incomplete benchmark evidence (O36) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); Frontier Leaders ranking: no VulcanBench Frontier v4 (archived); AI Coding Daily ranking: no AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived) |
| [Claude Opus 5.5 (max)](https://artificialanalysis.ai/models/claude-opus-5-5) | claude-opus-5-5 | 59 (rounded) | $8,909.67 | Near AA frontier (within 3 Index points) | Primary ranked | None |
