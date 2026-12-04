# ValueRank
**Frontier AI configurations ranked by value for software engineering and DevOps: benchmark quality against what the work costs**

**Version:** v3.9.0
**Updated:** December 4, 2026
**Methodology:** 3.9.0 · SDLC basket v1 · anchor version v3-2026-12-03-a11-common
**Scope:** 29 ranked configurations (29 with a value score) of a 31-configuration AA-mapped roster; value is a 25% cost score (nominal weight; -49% of API and -72% of Plan value variance) plus 75% quality over 9 benchmark leaves

## Current result

ValueRank ranks frontier AI model configurations (see Model inclusion) by value for software engineering and DevOps work, separately for API buyers and for subscription (Plan) buyers. It publishes 3 rankings (owner decision O53), each over the configurations that have its complete benchmark set: the **ValueRank ranking** below (every configuration with Artificial Analysis' leaves and Bug Hunt, at any effort, scored on the benchmarks the other two rankings share, so cheap efforts are ranked beside top ones) and the Frontier Leaders ranking, the AI Coding Daily ranking after it. The ValueRank ranking's leaves: FrontierCode 2.0 25%, Terminal-Bench 4.1 (AA run) 20%, Bug Hunt Bench 15% (software engineering 60%), plus the 6 leaves outside software engineering every ranking shares. Value is a fixed **25%** cost score plus **75%** benchmark quality. That weight is nominal: on the current panel cost's covariance allocation of value variance is -49% on the API basis and -72% on the Plan basis; a negative allocation means dearer configurations score higher on quality, so cost offsets quality differences instead of adding spread of its own (see [methodology.md](methodology.md)).  API basis: higher-cost configurations tend to score higher here because their quality differences outweigh their cost penalties (cost's covariance allocation of value variance is -49%); Plan basis: higher-cost configurations tend to score higher here because their quality differences outweigh their cost penalties (cost's covariance allocation of value variance is -72%); at equal quality, lower cost never lowers the value score. For the cheapest configuration meeting a quality level, use cheapest-above-bar (O179, O180; weights unchanged). Cost is the contestant-model API token cost for the SDLC basket (not total agent or workflow operating cost): Artificial Analysis' (AA) published cost of running the AA-Briefcase, GDP.pdf, AutomationBench-AA, Terminal-Bench 4.1 (AA Index run), FrontierCode 2.0 and Terminal-Bench-Science once at API rates (the ValueRank ranking's basket; each ranking admits its own components, E254), scored on a log scale against frozen anchors so cost ratios keep their size. Coding and terminal tasks (Terminal-Bench 4.1 (AA Index run), FrontierCode 2.0) make up 34% of the basket's cost (median over 29 configurations with the full basket; 17% to 40%); with Terminal-Bench-Science's terminal tasks, whose quality O136 files under science, 56% (24% to 67%; E343); AA-Briefcase, which has no quality leaf, makes up 13%. Quality is the weighted mean of 9 (in the ValueRank ranking; 10 in the Frontier Leaders ranking, 10 in the AI Coding Daily ranking) benchmark leaves on fixed 0–100 anchors, and every configuration ranked in a ranking has all of that ranking's leaves for its exact configuration (O36): a leaf AA has not run comes from another party's run of the same benchmark, then from the model provider's published result, and a configuration still missing one after a logged exhaustive search is listed, not ranked. The Plan ranking divides the basket's API cost by a subscription route's Value Multiple at full utilisation, with one row per configuration, on its most favorable plan (O48, O219); a configuration with no eligible route is not ranked on the Plan basis and stays ranked on the API basis (O224). No Value Multiple is yet identified on the basket itself (0 of 28 rows), so the Plan ranking is labelled exploratory.

GPT-6.2 Sol (medium) leads the Plan ranking at 57.6; GPT-6.2 Astra (xhigh) leads the API ranking at 55.6; GPT-6.2 Astra (xhigh) leads on quality.

| Plan rank | API rank | Configuration | Plan value | API value | Quality | Quality coverage | API cost (USD per basket run) | Plan cost (USD per basket run) | Plan route | Flags | Noise band (Plan / API) |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|
| 1 | 8 | [GPT-6.2 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-medium/) | 57.6 | 52.4 | 55.2 | 100% | $376.68 | $32.15 | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | — | 1–6 / 1–8 |
| 2 | 5 | [GPT-6.2 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-high/) | 57.3 | 53.1 | 57.1 | 100% | $484.85 | $41.39 | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | — | 1–6 / 1–8 |
| 3 | 7 | [GPT-6.2 Sol (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-xhigh/) | 56.4 | 52.8 | 57.2 | 100% | $555.09 | $47.38 | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | — | 1–6 / 1–8 |
| 4 | 3 | [GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/) | 56.1 | 53.8 | 60.0 | 100% | $788.34 | $67.29 | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | — | 1–6 / 1–8 |
| 5 | 10 | [Gemini 4 Neon (high)](https://valuerank.alolabs.dev/models/gemini-4-neon-high/) | 54.4 | 51.0 | 61.3 | 100% | $2,729.37 | $97.72 | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | — | 1–6 / 9–11 |
| 6 | 2 | [GPT-6.2 Astra (high)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-high/) | 53.8 | 55.3 | 65.3 | 100% | $1,768.79 | $164.20 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 1–6† / 1–8 |
| 7 | 1 | [GPT-6.2 Astra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-xhigh/) | 53.4 | 55.6 | 66.3 | 100% | $2,085.11 | $193.57 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 7–15† / 1–8 |
| 8 | 12 | [Gemini 4 Neon (medium)](https://valuerank.alolabs.dev/models/gemini-4-neon-medium/) | 53.0 | 47.2 | 53.7 | 100% | $1,487.26 | $53.25 | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | — | 7–15 / 12–19 |
| 9 | 16 | [GPT-6.2 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-low/) | 52.6 | 45.2 | 43.3 | 100% | $216.88 | $18.51 | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | — | 7–15 / 12–19 |
| 10 | 6 | [GPT-6.2 Astra (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-medium/) | 52.3 | 52.9 | 61.1 | 100% | $1,385.56 | $128.63 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 7–15† / 1–8 |
| 11 | 9 | [GPT-6.1 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-1-sol/) | 52.1 | 51.2 | 57.3 | 100% | $950.68 | $88.25 | ChatGPT Pro 500 $500 · GPT-6.1 Sol (10.772×, measured) | route possibly superseded, fault window | 7–15 / 9–11 |
| 12 | 11 | [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 52.0 | 50.6 | 62.8 | 100% | $4,519.00 | $161.79 | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | — | 7–15 / 9–11 |
| 13 | 14 | [GPT-6.1 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-sol-medium/) | 51.0 | 46.2 | 46.7 | 100% | $360.71 | $33.49 | ChatGPT Pro 500 $500 · same-model measurement, another effort (O88, O90) (10.772×, measured) | route possibly superseded, fault window | 7–15 / 12–19 |
| 14 | 17 | [Claude Fable 5.2 (high)](https://valuerank.alolabs.dev/models/claude-fable-5-2-high/) | 50.2 | 45.2 | 57.1 | 100% | $6,545.30 | $114.33 | Claude Max 5x $100 · common Claude assumption (57.25×, assumption) | valuation basis unverified, route possibly superseded | 7–15† / 12–19 |
| 15 | 4 | [GPT-6.2 Astra (max)](https://valuerank.alolabs.dev/models/gpt-6-2-astra/) | 49.4 | 53.2 | 64.7 | 100% | $3,055.74 | $283.67 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 7–15† / 1–8 |
| 16 | 20 | [GPT-6.1 Terra (high)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-high/) | 49.0 | 42.6 | 40.1 | 100% | $236.92 | $21.99 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 16–22† / 20–22 |
| 17 | 19 | [GPT-6.1 Terra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-xhigh/) | 48.5 | 43.4 | 42.6 | 100% | $330.42 | $30.67 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 16–22† / 12–19 |
| 18 | 22 | [GPT-6.1 Terra (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-medium/) | 48.2 | 40.6 | 36.3 | 100% | $174.91 | $16.24 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 16–22† / 20–22 |
| 19 | 23 | [Claude Haiku 5.5 (xhigh)](https://valuerank.alolabs.dev/models/claude-haiku-5-5/) | 47.9 | 36.5 | 30.5 | 100% | $164.01 | $2.78 | Claude Pro $20 · common Claude assumption (58.9×, assumption) | AA cost caveat, route possibly superseded | 16–22† / 23 |
| 20 | 21 | [Claude Opus 5.5 (max)](https://valuerank.alolabs.dev/models/claude-opus-5-5/) | 47.4 | 42.6 | 53.9 | 100% | $7,048.37 | $119.67 | Claude Pro $20 · Opus 5.5 (58.9×, measured) | route possibly superseded | 16–22 / 20–22 |
| 21 | 18 | [Claude Fable 5.2 (xhigh)](https://valuerank.alolabs.dev/models/claude-fable-5-2-xhigh/) | 47.4 | 44.4 | 58.1 | 100% | $10,674.12 | $186.45 | Claude Max 5x $100 · common Claude assumption (57.25×, assumption) | valuation basis unverified, route possibly superseded | 16–22† / 12–19 |
| 22 | 15 | [Claude Fable 5.2 (max)](https://valuerank.alolabs.dev/models/claude-fable-5-2/) | 45.9 | 45.9 | 61.2 | 100% | $19,550.04 | $341.49 | Claude Max 5x $100 · common Claude assumption (57.25×, assumption) | valuation basis unverified, route possibly superseded | 16–22† / 12–19 |
| 23 | 24 | [GPT-6 Luna (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-luna-xhigh/) | 42.3 | 33.2 | 23.0 | 100% | $76.38 | $7.09 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 23–25† / 24–26 |
| 24 | 25 | [GPT-6 Luna (high)](https://valuerank.alolabs.dev/models/gpt-6-luna-high/) | 40.9 | 32.8 | 21.2 | 100% | $56.84 | $5.28 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 23–25† / 24–26 |
| 25 | 26 | [Claude Haiku 5.5 (medium)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-medium/) | 40.5 | 31.8 | 20.6 | 100% | $66.79 | $1.13 | Claude Pro $20 · common Claude assumption (58.9×, assumption) | AA cost caveat, route possibly superseded | 23–25† / 24–26 |
| 26 | 27 | [GPT-6 Luna (medium)](https://valuerank.alolabs.dev/models/gpt-6-luna-medium/) | 37.2 | 30.4 | 16.2 | 100% | $36.52 | $3.39 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 26–27† / 27–29 |
| 27 | 28 | [Claude Haiku 5.5 (low)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-low/) | 37.1 | 30.3 | 16.1 | 100% | $36.79 | $0.62 | Claude Pro $20 · common Claude assumption (58.9×, assumption) | AA cost caveat, route possibly superseded | 26–27† / 27–29 |
| 28 | 29 | [GPT-6 Luna (low)](https://valuerank.alolabs.dev/models/gpt-6-luna-low/) | 31.7 | 29.6 | 8.9 | 100% | $7.95 | $0.74 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 28† / 27–29 |
| — | 13 | [Gemini 4 Carbon (high)](https://valuerank.alolabs.dev/models/gemini-4-carbon/) | — | 47.0 | 58.9 | 100% | $5,716.87 | — | — | not ranked on Plan | — / 12–19 |

Values are rounded for display; ranks are competition ranks (equal values share the better rank). The Plan rank is that of the configuration's own plan row (its selected route) in the Plan ranking of every plan below. Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 3.8 value points (median, 95%) to separate, and 2 of 28 adjacent API ranks and 3 of 27 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 3 at correlation 0.3, 3 at correlation 0.6; Plan 3 at correlation 0.3, 3 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 17 Plan rows on an owner assumption (17 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.7 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise.

### Plan ranking: every plan (O48)

The Plan ranking has one row per configuration, on its most favorable plan (owner decisions O48, O219): of the plans on which the configuration has an admitted route, each with its route chosen by the official comparator, the plan whose route gives the lowest Plan cost. A configuration with no admitted route is not ranked on the Plan basis and has no Plan cost (owner decision O224); it is listed below the table. The table above shows each configuration's own plan row (its selected route). Route evidence over its 28 ranked rows: 8 on a current route; 20 possibly superseded, 0 expired and 13 in a fault window (a row can carry several flags).

| Plan rank | Configuration | Plan | Value Multiple | Plan cost (USD per basket run) | Plan value | Quality | Route evidence | Noise band |
|---:|---|---|---:|---:|---:|---:|---|---|
| 1 | GPT-6.2 Sol (medium) | ChatGPT Plus | 11.7155× | $32.15 | 57.6 | 55.2 | reports | 1–6 |
| 2 | GPT-6.2 Sol (high) | ChatGPT Plus | 11.7155× | $41.39 | 57.3 | 57.1 | reports | 1–6 |
| 3 | GPT-6.2 Sol (xhigh) | ChatGPT Plus | 11.7155× | $47.38 | 56.4 | 57.2 | reports | 1–6 |
| 4 | GPT-6.2 Sol (max) | ChatGPT Plus | 11.7155× | $67.29 | 56.1 | 60.0 | reports | 1–6 |
| 5 | Gemini 4 Neon (high) | Google AI Pro | 27.9304× | $97.72 | 54.4 | 61.3 | reports | 1–6 |
| 6 | GPT-6.2 Astra (high) | ChatGPT Pro 500 | 10.772× | $164.20 | 53.8 | 65.3 | assumption | 1–6† |
| 7 | GPT-6.2 Astra (xhigh) | ChatGPT Pro 500 | 10.772× | $193.57 | 53.4 | 66.3 | assumption | 7–15† |
| 8 | Gemini 4 Neon (medium) | Google AI Pro | 27.9304× | $53.25 | 53.0 | 53.7 | reports | 7–15 |
| 9 | GPT-6.2 Sol (low) | ChatGPT Plus | 11.7155× | $18.51 | 52.6 | 43.3 | reports | 7–15 |
| 10 | GPT-6.2 Astra (medium) | ChatGPT Pro 500 | 10.772× | $128.63 | 52.3 | 61.1 | assumption | 7–15† |
| 11 | GPT-6.1 Sol (max) | ChatGPT Pro 500 | 10.772× | $88.25 | 52.1 | 57.3 | controlled | 7–15 |
| 12 | Gemini 4 Neon (xhigh) | Google AI Pro | 27.9304× | $161.79 | 52.0 | 62.8 | reports | 7–15 |
| 13 | GPT-6.1 Sol (medium) | ChatGPT Pro 500 | 10.772× | $33.49 | 51.0 | 46.7 | controlled | 7–15 |
| 14 | Claude Fable 5.2 (high) | Claude Max 5x | 57.25× | $114.33 | 50.2 | 57.1 | assumption | 7–15† |
| 15 | GPT-6.2 Astra (max) | ChatGPT Pro 500 | 10.772× | $283.67 | 49.4 | 64.7 | assumption | 7–15† |
| 16 | GPT-6.1 Terra (high) | ChatGPT Pro 500 | 10.772× | $21.99 | 49.0 | 40.1 | assumption | 16–22† |
| 17 | GPT-6.1 Terra (xhigh) | ChatGPT Pro 500 | 10.772× | $30.67 | 48.5 | 42.6 | assumption | 16–22† |
| 18 | GPT-6.1 Terra (medium) | ChatGPT Pro 500 | 10.772× | $16.24 | 48.2 | 36.3 | assumption | 16–22† |
| 19 | Claude Haiku 5.5 (xhigh) | Claude Pro | 58.9× | $2.78 | 47.9 | 30.5 | assumption | 16–22† |
| 20 | Claude Opus 5.5 (max) | Claude Pro | 58.9× | $119.67 | 47.4 | 53.9 | controlled | 16–22 |
| 21 | Claude Fable 5.2 (xhigh) | Claude Max 5x | 57.25× | $186.45 | 47.4 | 58.1 | assumption | 16–22† |
| 22 | Claude Fable 5.2 (max) | Claude Max 5x | 57.25× | $341.49 | 45.9 | 61.2 | assumption | 16–22† |
| 23 | GPT-6 Luna (xhigh) | ChatGPT Pro 500 | 10.772× | $7.09 | 42.3 | 23.0 | assumption | 23–25† |
| 24 | GPT-6 Luna (high) | ChatGPT Pro 500 | 10.772× | $5.28 | 40.9 | 21.2 | assumption | 23–25† |
| 25 | Claude Haiku 5.5 (medium) | Claude Pro | 58.9× | $1.13 | 40.5 | 20.6 | assumption | 23–25† |
| 26 | GPT-6 Luna (medium) | ChatGPT Pro 500 | 10.772× | $3.39 | 37.2 | 16.2 | assumption | 26–27† |
| 27 | Claude Haiku 5.5 (low) | Claude Pro | 58.9× | $0.62 | 37.1 | 16.1 | assumption | 26–27† |
| 28 | GPT-6 Luna (low) | ChatGPT Pro 500 | 10.772× | $0.74 | 31.7 | 8.9 | assumption | 28† |

Not ranked on the Plan basis (no admitted plan route, owner decision O224; every cell searched in four stages, O222): Gemini 4 Carbon (high). It stays ranked on the API basis.

- **subset cost**: scored on the workload of the components it has, against that workload's own anchors; its ordering against main-workload rows is not identified (O17).
- **provider-claimed leaf**: a quality leaf comes from the model provider's own published result (O36's last source); the row competes but earns no interval label (E233).
- **provisional quality**: observed leaves cover under 70% of quality weight, fewer than two software-engineering leaves or under 40% software-engineering weight are observed, or a leaf weighing 20% or more of its ranking's quality is missing; ranked and flagged, never floored (O8).
- **partial component**: AA marks tasks of a basket component missing or declined (E37), or the component's cost cannot be reconciled with AA's prices (E170).
- **valuation basis unverified**: AA's cost reconciles with neither its displayed prices nor a registered price record; ranked, but outside interval outputs and cost anchors (E170 outcome 4).
- **no cost**: AA publishes no cost for the configuration, so it has no value score and no rank (AGENTS.md); its quality is shown.
- **AA cost caveat**: AA states that its published cost omits a pricing term.
- **not ranked on Plan**: no eligible Plan route, so the configuration is left out of the Plan ranking and has no Plan cost, rank or value; it stays ranked on the API basis (O224).
- **route possibly superseded**: the selected Plan route's evidence (or its donor's) may be superseded by age or a detected change (E18, E151, O77-O79); it stays selected, and earns no interval label when the trigger is a detected limit or price change rather than age alone or a model-availability change (E228, O107).
- **fault window**: the selected Plan route rests on a controlled measurement inside an acknowledged accounting-fault window; it stays selected until two concordant user reports for its own model and plan replace it, and a transfer resting on it then follows the replacing figure (O91-O95).

Not ranked in the ValueRank ranking (2 roster models): Muse Ember (max), Muse Ember (xhigh). Reasons are listed in [scores.md](scores.md#not-ranked). Of these, 2 qualify for the cohort but are listed, not ranked, because a benchmark is still missing after a logged search (O36, O38): Muse Ember (max) (an AA frontier family; no Bug Hunt Bench); Muse Ember (xhigh) (no Bug Hunt Bench).

**Listed frontier families: indicative value, not ranked and not comparable (O41).** Quality is the mean over the leaves the configuration has, renormalised, with no imputation, so these values cannot be compared with the ranking above.

| Configuration | Missing | Quality (remaining leaves) | Quality coverage | Plan value (indicative) | API value (indicative) | API cost (USD per basket run) | Plan cost (USD per basket run) |
|---|---|---:|---:|---:|---:|---:|---:|
| Muse Ember (max) | Bug Hunt Bench | 39.9 | 85% | — | 45.5 | $86.22 | — |
| Muse Ember (xhigh) | Bug Hunt Bench | 36.6 | 85% | — | 43.5 | $74.03 | — |

### Frontier Leaders ranking

The configurations LiveBench 2.0 has run, one per model family, normally at its top effort, scored on the shared benchmarks plus LiveBench 2.0 Overall. Its leaves: FrontierCode 2.0 18%, Terminal-Bench 4.1 (AA run) 13%, Bug Hunt Bench 10%, LiveBench 2.0 Overall 18% (software engineering 60%, of which 49% is coding-specific: LiveBench 2.0 Overall counts as SDLC work (O61), but only its Coding and Long Agentic categories are coding tasks (O122)), plus the 6 leaves outside software engineering every ranking shares. It ranks 7 configurations, each with every leaf for its exact configuration (O36); its cost anchors and quality bars are its own (anchor version `v3-2026-12-03-a11`), so its values are not comparable with the ValueRank ranking's. The interactive table is at [valuerank.alolabs.dev/rankings/frontier-leaders/](https://valuerank.alolabs.dev/rankings/frontier-leaders/).

| Plan rank | API rank | Configuration | Plan value | API value | Quality | Quality coverage | API cost (USD per basket run) | Plan cost (USD per basket run) | Plan route | Flags | Noise band (Plan / API) |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|
| 1 | 1 | [GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/) | 65.2 | 68.1 | 63.8 | 100% | $1,179.81 | $100.71 | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | — | 1 / 1–2 |
| 2 | 2 | [GPT-6.1 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-1-sol/) | 60.5 | 65.2 | 61.7 | 100% | $1,435.80 | $133.29 | ChatGPT Pro 500 $500 · GPT-6.1 Sol (10.772×, measured) | route possibly superseded, fault window | 2–3 / 1–2 |
| 3 | 4 | [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 58.4 | 58.9 | 67.6 | 100% | $6,728.02 | $240.88 | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | — | 2–3 / 3–4 |
| 4 | 7 | [Claude Opus 5.5 (max)](https://valuerank.alolabs.dev/models/claude-opus-5-5/) | 55.7 | 50.1 | 60.4 | 100% | $11,109.82 | $188.62 | Claude Pro $20 · Opus 5.5 (58.9×, measured) | route possibly superseded | 4–6 / 6–7 |
| 5 | 6 | [Claude Fable 5.2 (xhigh)](https://valuerank.alolabs.dev/models/claude-fable-5-2-xhigh/) | 54.3 | 50.4 | 64.0 | 100% | $15,655.24 | $273.45 | Claude Max 5x $100 · common Claude assumption (57.25×, assumption) | valuation basis unverified, route possibly superseded | 4–6† / 6–7 |
| 6 | 3 | [GPT-6.2 Astra (max)](https://valuerank.alolabs.dev/models/gpt-6-2-astra/) | 52.4 | 62.0 | 68.4 | 100% | $4,703.39 | $436.63 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 4–6† / 3–4 |
| — | 5 | [Gemini 4 Carbon (high)](https://valuerank.alolabs.dev/models/gemini-4-carbon/) | — | 54.5 | 64.2 | 100% | $8,856.38 | — | — | not ranked on Plan | — / 5 |

Coding and terminal tasks (Coding Agent Index, Terminal-Bench 4.1 (AA Index run), FrontierCode 2.0) make up 58% of the basket's cost (median over 7 configurations with the full basket; 53% to 61%); with Terminal-Bench-Science's terminal tasks, whose quality O136 files under science, 73% (69% to 77%; E343); AA-Briefcase, which has no quality leaf, makes up 12%; the Coding Agent Index's SWE-Atlas QnA (124 of its 322 tasks) has no quality leaf either, and its cost share is not separable because AA publishes one pooled cost.

Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 3.3 value points (median, 95%) to separate, and 2 of 6 adjacent API ranks and 1 of 5 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 5 at correlation 0.3, 5 at correlation 0.6; Plan 1 at correlation 0.3, 3 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 2 Plan rows on an owner assumption (2 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.3 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise.

**Configurations ranked in both this ranking and the ValueRank ranking (7): basket cost in each.** The two rankings admit different baskets (O57, E254), so one configuration has two basket costs; each ranking scores its own, and neither is the other's.

| Configuration | API basket cost, ValueRank ranking (USD) | API basket cost, Frontier Leaders ranking (USD) |
|---|---:|---:|
| GPT-6.2 Astra (max) | $3,055.74 | $4,703.39 |
| Gemini 4 Neon (xhigh) | $4,519.00 | $6,728.02 |
| Gemini 4 Carbon (high) | $5,716.87 | $8,856.38 |
| GPT-6.2 Sol (max) | $788.34 | $1,179.81 |
| Claude Fable 5.2 (xhigh) | $10,674.12 | $15,655.24 |
| Claude Opus 5.5 (max) | $7,048.37 | $11,109.82 |
| GPT-6.1 Sol (max) | $950.68 | $1,435.80 |

Cohort configurations without this ranking's full set (24): Claude Fable 5.2 (high), Claude Fable 5.2 (max), Claude Haiku 5.5 (low), Claude Haiku 5.5 (medium), Claude Haiku 5.5 (xhigh), GPT-6 Luna (high), GPT-6 Luna (low), GPT-6 Luna (medium), GPT-6 Luna (xhigh), GPT-6.1 Sol (medium), GPT-6.1 Terra (high), GPT-6.1 Terra (medium), GPT-6.1 Terra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (low), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh), Gemini 4 Neon (high), Gemini 4 Neon (medium), Muse Ember (max), Muse Ember (xhigh).

### AI Coding Daily ranking

The configurations AI Coding Daily has tested, mostly at high and medium effort, scored on the shared benchmarks plus AI Coding Daily. Its leaves: FrontierCode 2.0 21%, Terminal-Bench 4.1 (AA run) 17%, Bug Hunt Bench 12%, AI Coding Daily (excl. bug finding) 10% (software engineering 60%), plus the 6 leaves outside software engineering every ranking shares. It ranks 16 configurations, each with every leaf for its exact configuration (O36); its cost anchors and quality bars are its own (anchor version `v3-2026-12-03-a11-aicd`), so its values are not comparable with the ValueRank ranking's. The interactive table is at [valuerank.alolabs.dev/rankings/ai-coding-daily/](https://valuerank.alolabs.dev/rankings/ai-coding-daily/).

**API basis: higher-cost configurations tend to score higher here because their quality differences outweigh their cost penalties (cost's covariance allocation of value variance is -73%); Plan basis: higher-cost configurations tend to score higher here because their quality differences outweigh their cost penalties (cost's covariance allocation of value variance is -90%); at equal quality, lower cost never lowers the value score. For the cheapest configuration meeting a quality level, use cheapest-above-bar (O179, O180; weights unchanged).**

| Plan rank | API rank | Configuration | Plan value | API value | Quality | Quality coverage | API cost (USD per basket run) | Plan cost (USD per basket run) | Plan route | Flags | Noise band (Plan / API) |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|
| 1 | 3 | [GPT-6.2 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-medium/) | 60.7 | 57.2 | 59.2 | 100% | $376.68 | $32.15 | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | — | 1–4 / 1–4 |
| 2 | 2 | [GPT-6.2 Sol (high)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-high/) | 60.1 | 57.4 | 60.9 | 100% | $484.85 | $41.39 | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | — | 1–4 / 1–4 |
| 3 | 8 | [GPT-6.2 Sol (low)](https://valuerank.alolabs.dev/models/gpt-6-2-sol-low/) | 56.7 | 51.6 | 48.8 | 100% | $216.88 | $18.51 | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | — | 1–4 / 5–10 |
| 4 | 5 | [Gemini 4 Neon (high)](https://valuerank.alolabs.dev/models/gemini-4-neon-high/) | 56.6 | 53.0 | 64.2 | 100% | $2,729.37 | $97.72 | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | — | 1–4 / 5–10 |
| 5 | 9 | [Gemini 4 Neon (medium)](https://valuerank.alolabs.dev/models/gemini-4-neon-medium/) | 56.0 | 50.6 | 57.8 | 100% | $1,487.26 | $53.25 | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | — | 5–12 / 5–10 |
| 6 | 1 | [GPT-6.2 Astra (high)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-high/) | 55.9 | 57.7 | 68.2 | 100% | $1,768.79 | $164.20 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 5–12† / 1–4 |
| 7 | 6 | [GPT-6.1 Sol (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-sol-medium/) | 54.9 | 51.9 | 51.9 | 100% | $360.71 | $33.49 | ChatGPT Pro 500 $500 · same-model measurement, another effort (O88, O90) (10.772×, measured) | route possibly superseded, fault window | 5–12 / 5–10 |
| 8 | 4 | [GPT-6.2 Astra (medium)](https://valuerank.alolabs.dev/models/gpt-6-2-astra-medium/) | 54.9 | 55.9 | 64.5 | 100% | $1,385.56 | $128.63 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 5–12† / 1–4 |
| 9 | 7 | [Gemini 4 Neon (xhigh)](https://valuerank.alolabs.dev/models/gemini-4-neon/) | 54.0 | 51.9 | 65.5 | 100% | $4,519.00 | $161.79 | Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate) | — | 5–12 / 5–10 |
| 10 | 11 | [GPT-6.1 Terra (high)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-high/) | 52.4 | 48.2 | 44.7 | 100% | $236.92 | $21.99 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 5–12† / 11–12 |
| 11 | 12 | [GPT-6.1 Terra (medium)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-medium/) | 52.1 | 47.0 | 41.4 | 100% | $174.91 | $16.24 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 5–12† / 11–12 |
| 12 | 10 | [GPT-6.1 Terra (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-1-terra-xhigh/) | 51.9 | 48.6 | 47.1 | 100% | $330.42 | $30.67 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 5–12† / 5–10 |
| 13 | 13 | [GPT-6 Luna (xhigh)](https://valuerank.alolabs.dev/models/gpt-6-luna-xhigh/) | 47.3 | 41.5 | 29.7 | 100% | $76.38 | $7.09 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 13–15† / 13–16 |
| 14 | 14 | [GPT-6 Luna (high)](https://valuerank.alolabs.dev/models/gpt-6-luna-high/) | 45.9 | 41.3 | 27.8 | 100% | $56.84 | $5.28 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 13–15† / 13–16 |
| 15 | 15 | [Claude Haiku 5.5 (medium)](https://valuerank.alolabs.dev/models/claude-haiku-5-5-medium/) | 45.8 | 40.6 | 27.8 | 100% | $66.79 | $1.13 | Claude Pro $20 · common Claude assumption (58.9×, assumption) | AA cost caveat, route possibly superseded | 13–15† / 13–16 |
| 16 | 16 | [GPT-6 Luna (medium)](https://valuerank.alolabs.dev/models/gpt-6-luna-medium/) | 41.8 | 39.0 | 22.4 | 100% | $36.52 | $3.39 | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | route possibly superseded, fault window | 16† / 13–16 |

Coding and terminal tasks (Terminal-Bench 4.1 (AA Index run), FrontierCode 2.0) make up 33% of the basket's cost (median over 16 configurations with the full basket; 24% to 36%); with Terminal-Bench-Science's terminal tasks, whose quality O136 files under science, 56% (37% to 67%; E343); AA-Briefcase, which has no quality leaf, makes up 11%.

Benchmark sampling noise (O39, an independent-task approximation): two values must differ by about 4.3 value points (median, 95%) to separate, and 1 of 15 adjacent API ranks and 1 of 15 adjacent Plan ranks of different configurations do (0 more adjacent Plan pairs are one configuration on two plans, ordered by the plans' multiples alone; E258). Its net direction is not established: every configuration is scored on the same tasks, which correlates their errors and narrows the true threshold (API 1 at correlation 0.3, 2 at correlation 0.6; Plan 2 at correlation 0.3, 3 at correlation 0.6), while sources it leaves out widen it (run-to-run and harness variance, AA's single cost run and, for the 9 Plan rows on an owner assumption (9 owner-named transfers), that assumption's error). The noise band column groups each row with the band's first row it cannot be told apart from (O42); a Plan band marked † rests on an owner assumption (an owner-named transfer, an O46 provider quota ceiling or an O198 published dollar limit) and excludes its error: an assumed multiple can be wrong by a factor of about 1.8 before the row's value moves by the median threshold (a tolerance, not an estimate of the assumption's error). The S1T scenario shares in [scores.md](scores.md) show each row's rank-1 and top-3 frequencies under that noise. AI Coding Daily's noise treats its seven graded projects as seven trials of the share of 80 points (n = 7, the wide reading, E263); read as 80 trials, the median threshold would be 3.3 (API) and 3.4 (Plan), with 1 and 2 adjacent ranks separable.

**Workload cross-check warning (E41):** the ranking's basket-cost order agrees weakly with Terminal-Bench 4.1's cost per solved task (τ_b 0.43 on 16 configurations, below the pre-registered 0.5, a policy choice), so cost on the basket and cost per solved coding task can order configurations differently.

**Configurations ranked in both this ranking and the ValueRank ranking (16): basket cost in each.** The two rankings admit different baskets (O57, E254), so one configuration has two basket costs; each ranking scores its own, and neither is the other's.

| Configuration | API basket cost, ValueRank ranking (USD) | API basket cost, AI Coding Daily ranking (USD) |
|---|---:|---:|
| GPT-6.2 Astra (high) | $1,768.79 | $1,768.79 |
| Gemini 4 Neon (high) | $2,729.37 | $2,729.37 |
| Gemini 4 Neon (xhigh) | $4,519.00 | $4,519.00 |
| GPT-6.2 Astra (medium) | $1,385.56 | $1,385.56 |
| GPT-6.2 Sol (high) | $484.85 | $484.85 |
| Gemini 4 Neon (medium) | $1,487.26 | $1,487.26 |
| GPT-6.2 Sol (medium) | $376.68 | $376.68 |
| GPT-6.1 Sol (medium) | $360.71 | $360.71 |
| GPT-6.1 Terra (xhigh) | $330.42 | $330.42 |
| GPT-6.2 Sol (low) | $216.88 | $216.88 |
| GPT-6.1 Terra (high) | $236.92 | $236.92 |
| Claude Haiku 5.5 (medium) | $66.79 | $66.79 |
| GPT-6.1 Terra (medium) | $174.91 | $174.91 |
| GPT-6 Luna (xhigh) | $76.38 | $76.38 |
| GPT-6 Luna (high) | $56.84 | $56.84 |
| GPT-6 Luna (medium) | $36.52 | $36.52 |

Cohort configurations without this ranking's full set (15): Claude Fable 5.2 (high), Claude Fable 5.2 (max), Claude Fable 5.2 (xhigh), Claude Haiku 5.5 (low), Claude Haiku 5.5 (xhigh), Claude Opus 5.5, GPT-6 Luna (low), GPT-6.1 Sol (max), GPT-6.2 Astra (max), GPT-6.2 Astra (xhigh), GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), Gemini 4 Carbon, Muse Ember (max), Muse Ember (xhigh).

### What the evidence supports

- API basis, main workload: the definite frontier (no configuration can beat it on both cost and quality anywhere inside the published record's precision and missing-evidence bounds) is GPT-6.2 Astra (xhigh), GPT-6.2 Astra (high), GPT-6.2 Astra (medium), GPT-6.2 Sol (max), GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.1 Sol (medium), GPT-6.2 Sol (low), GPT-6.1 Terra (medium), GPT-6 Luna (xhigh), GPT-6 Luna (high), GPT-6 Luna (low), GPT-6 Luna (medium); the possible frontier adds none. Competing without a label of its own (E183): Claude Fable 5.2 (max): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (high): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Fable 5.2 (xhigh): unverified valuation basis (E222), a provider-claimed leaf (E233), or a change-flagged (E228) Plan route; competes at its published record; Claude Haiku 5.5 (xhigh): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor; Claude Haiku 5.5 (low): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor; Claude Haiku 5.5 (medium): AA's cost omits a pricing term (O94); competes over its published cost up to the stated factor. Cheapest at or above quality 55.2: not unique; possibly GPT-6.2 Sol (high), GPT-6.2 Sol (medium). (Bar comparison: compares 12 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315).) Cheapest at or above quality 36.3: not unique; possibly GPT-6.2 Sol (low), GPT-6.1 Terra (medium). (Bar comparison: compares 19 configurations that can qualify and 3 blocker(s) that can qualify but earn no label (E315).) Cheapest at or above quality 60.0: not unique; possibly GPT-6.2 Astra (medium), GPT-6.2 Sol (max). (Bar comparison: compares 7 configurations that can qualify and 1 blocker(s) that can qualify but earn no label (E315).) Safety-refusal flags (O63; costs and scores unchanged) on these rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (medium) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (xhigh) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (high) (14 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (xhigh) (22 blocked and 0 fallback attempts of 966). These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.58 on 29 configurations, uncertain agreement): the basket-cost order behind them agrees weakly with cost per solved task; the attribution is in scores.json `diagnostics.workloadCrossCheck.attribution`.
- Plan basis: interval outputs not evaluated (no row has FullCost and an identified M_W (E61/E67)).
- API basis, displayed record (not a claim; E203): cheapest at or above quality 55.2: GPT-6.2 Sol (medium) ($376.68 per basket run; 15 reach it); at or above quality 36.3: GPT-6.1 Terra (medium) ($174.91 per basket run; 22 reach it); at or above quality 60.0: GPT-6.2 Sol (max) ($788.34 per basket run; 8 reach it).
- API basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6.1 Terra (medium): GPT-6.1 Terra (low).
- API basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 55.2: rounding-stable only, 12 cheaper rows compared; at or above quality 36.3: rounding-stable only, 7 cheaper rows compared; at or above quality 60.0: rounding-stable only (contested by GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (xhigh)), 15 cheaper rows compared.
- API basis, noise-margin companion (O44; each bar plus 5.1 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 60.2: GPT-6.2 Astra (medium) ($1,385.56 per basket run); at or above quality 41.3: GPT-6.2 Sol (low) ($216.88 per basket run); at or above quality 65.1: GPT-6.2 Astra (high) ($1,768.79 per basket run).
- Plan basis, displayed record (not a claim; E203): cheapest at or above quality 55.2: GPT-6.2 Sol (medium) on ChatGPT Plus ($32.15 per basket run; 14 reach it); at or above quality 36.3: GPT-6.1 Terra (medium) on ChatGPT Pro 500 ($16.24 per basket run; 21 reach it); at or above quality 60.0: GPT-6.2 Sol (max) on ChatGPT Plus ($67.29 per basket run; 8 reach it).
- Plan basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6.1 Terra (medium): GPT-6.1 Terra (low).
- Plan basis, pointwise noise-margin screen (O171; Δ = (Q − H)/√(σ² + σ_H²) at correlation 0 with the bar setter, 1.96 per comparison; separate comparisons, not a simultaneous confidence statement, E337): at or above quality 55.2: rounding-stable only, 11 cheaper rows compared; at or above quality 36.3: rounding-stable only, 7 cheaper rows compared; at or above quality 60.0: rounding-stable only (contested by GPT-6.2 Sol (high) on ChatGPT Plus, GPT-6.2 Sol (medium) on ChatGPT Plus, GPT-6.2 Sol (xhigh) on ChatGPT Plus), 16 cheaper rows compared.
- Plan basis, noise-margin companion (O44; each bar plus 5.1 quality points, so the bar's own configuration cannot decide it): cheapest at or above quality 60.2: Gemini 4 Neon (high) on Google AI Pro ($97.72 per basket run); at or above quality 41.3: GPT-6.2 Sol (low) on ChatGPT Plus ($18.51 per basket run); at or above quality 65.1: GPT-6.2 Astra (high) on ChatGPT Pro 500 ($164.20 per basket run).
- Safety-refusal flags (O63; costs and scores unchanged) on these bars' cheapest rows: GPT-6.2 Astra (high) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Astra (medium) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (low) (6 blocked and 0 fallback attempts of 966); GPT-6.2 Sol (medium) (13 blocked and 0 fallback attempts of 966).
- Plan route flags on these bars' cheapest plan rows: GPT-6.1 Terra (medium) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)); GPT-6.2 Astra (high) on ChatGPT Pro 500 (possibly-superseded, measured inside an acknowledged accounting-fault window (O91, O92)).
- These outputs compare ranked configurations only; listed families shown with an indicative value (O41) are outside them (O43): Muse Ember (max), Muse Ember (xhigh).

Scenario shares by stream, diagnostics and the release gates are in [scores.md](scores.md); the inputs behind every number are in [raw-data.md](raw-data.md).

## Model inclusion

**Frontier rule.** Every model family on the Pareto frontier that Artificial Analysis (AA) renders on its Intelligence Index versus total cost to run chart is ranked at its highest point on that line (along the strictly rising line also its dearest). Frontier membership is AA's rendered line as observed; ValueRank never recomputes it from rounded values.

**Near-frontier rule.** A plotted configuration is near-frontier when its public (rounded integer) Intelligence Index is within 3 points of the rendered frontier's Index at its cost, meaning the highest Index among rendered-frontier points that cost no more. Every near-frontier family is ranked or is explicitly deferred by a dated, reasoned roster decision. Every configuration AA plots on the frontier or within the gap is a cohort row (O51); a near family's primary configuration is its near point with the smallest Index gap. The cost ratio to the frontier is reported for information only.

Policy as recorded: A plotted configuration is near-frontier when it lies within 3 Intelligence Index points of the rendered frontier at its cost. Every near-frontier model family must be in the primary ranking, with its own selected configuration, or be explicitly deferred with a dated, reasoned roster decision. The cost ratio to the cheapest frontier point of equal or higher intelligence is reported for information only.

Chart observed 2026-12-03T02:59:02Z (Intelligence Index v5.0.2): 161 catalog models selected, 141 plotted points and 20 rendered Pareto vertices across 8 families. 11 plotted points across 9 families are near-frontier.

Near-frontier models: 9 required, 0 deferred by roster decision.

Frontier families and the configuration selected for each:

- Claude Fable 5.2: Claude Fable 5.2 (max)
- Claude Haiku 5.5: Claude Haiku 5.5 (medium)
- GPT-6 Luna: GPT-6 Luna (high)
- GPT-6.1 Sol: GPT-6.1 Sol (medium)
- GPT-6.1 Terra: GPT-6.1 Terra (high)
- GPT-6.2 Astra: GPT-6.2 Astra (max)
- GPT-6.2 Sol: GPT-6.2 Sol (max)
- Muse Ember: Muse Ember (max)

Near-frontier families and each family's near point closest to the frontier (every configuration AA plots on or near the frontier is a cohort row, each effort its own row, O51; a family's primary configuration is its near point closest to the frontier, E193):

- Claude Fable 5.2: Claude Fable 5.2 (high), 0 Index points below the frontier
- Claude Haiku 5.5: Claude Haiku 5.5 (xhigh), 3 Index points below the frontier
- Claude Opus 5.5: Claude Opus 5.5 (max), 3 Index points below the frontier
- GPT-6 Luna: GPT-6 Luna (xhigh), 2 Index points below the frontier
- GPT-6.1 Sol: GPT-6.1 Sol (max), 2 Index points below the frontier
- GPT-6.1 Terra: GPT-6.1 Terra (xhigh), 1 Index point below the frontier
- GPT-6.2 Astra: GPT-6.2 Astra (medium), 0 Index points below the frontier
- Gemini 4 Carbon: Gemini 4 Carbon (high), 2 Index points below the frontier
- Gemini 4 Neon: Gemini 4 Neon (xhigh), 0 Index points below the frontier

AA footnote (Claude Haiku 5.5 (xhigh), Claude Haiku 5.5 (medium), Claude Haiku 5.5 (low)): Claude Haiku 5.5 has 5x higher pricing on longer-context inputs which are not currently reflected; we are working to include this in cost figures across Artificial Analysis.

## How v3 scores value

- **Cost is the SDLC basket.** SDLC basket v1: AA's published cost of running the AA-Briefcase, GDP.pdf, AutomationBench-AA, Terminal-Bench 4.1 (AA Index run), FrontierCode 2.0 and Terminal-Bench-Science once at API rates, in USD per basket run. Pending capture: Coding Agent Index, ITBench-AA. v2 used AA's cost to run the whole Intelligence Index per Index point.
- **Cost keeps its magnitude.** The cost score is 100 × (ln c_H − ln c) / (ln c_H − ln c_L), clipped to 0–100, against anchors frozen with anchor version `v3-2026-12-03-a11-common`. A model entering or leaving the cohort does not move another model's score. At the API anchors, doubling cost costs 2.12 value points, which 2.83 quality points offset.
- **Quality is measured, not ranked.** Each leaf (9 in the ValueRank ranking) is placed on fixed 0–100 anchors from its raw value, so quality no longer depends on which other models are ranked. Only configurations with every leaf are ranked (O36), so all ranked rows are scored on the same benchmarks; each leaf filled from another party or a provider is listed in [raw-data.md](raw-data.md#leaf-gap-fills-and-searches-o36).
- **Plan value is route evidence.** Each subscription route carries its Value Multiple, evidence grade (controlled measurement, concordant reports, owner-named assumption) and identification status; the Plan ranking is labelled exploratory until multiples are identified on the basket.
- **Uncertainty is shown, not hidden.** Interval outputs certify which frontier and cheapest-above-a-bar claims the published record supports; scenario shares report frequencies over declared streams.
- v3 values are not numerically comparable with v2 or earlier releases.

## Sources and audit trail

- [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking) and its model pages: Intelligence Index component scores and the per-task evaluation costs of the basket.
- [AA Coding Agent Index v2.1](https://artificialanalysis.ai/agents/coding-agents): the Coding Agent Index cost (FrontierCode 2.0, Terminal-Bench and SWE-Atlas-QnA-AA) for each exact configuration (O50); AA withdrew DeepSWE v1.1 in October 2026 and it is no longer a leaf (O49).
- AA's own Terminal-Bench 4.1 run (the leaf; [tbench.ai](https://www.tbench.ai/leaderboard/terminal-bench/4.1) rows fill a gap and serve as a cross-check, O37), [Bug Hunt Bench](https://bughunt.productcompass.pm/) owner-published runs, [Cognition's FrontierCode leaderboard](https://cognition.com/data/frontier-code-2.0/data.json) and model-provider results for leaves AA has not run (O36).
- [SemiAnalysis subscription measurements](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) (owner-selected 2026-10-07) for the Claude and ChatGPT plan Value Multiples; owner-named transfers are labelled as assumptions.
- The evidence bundle in `data/scores.json` lists every input artifact with its SHA-256; bundle hash `d2ffc036e3149ebf0ad114533126d67e96da6c97a610264770bea31d36182511`.
- [Methodology co-design record](research/2026-10-19-methodology-codesign/): the reviewed specification, every owner and editor decision, and each reviewer's findings.

## Files

- [methodology.md](methodology.md): how value, cost, quality, the Plan basis and the uncertainty outputs are computed
- [scores.md](scores.md): rankings, leaf scores, basket costs, Plan routes, interval outputs, scenario shares, diagnostics and release gates
- [raw-data.md](raw-data.md): every leaf input with its evidence locator, component costs, benchmark source tables, Plan routes and the evidence bundle
- [https://valuerank.alolabs.dev/](https://valuerank.alolabs.dev/): website, generated by `valuerank.site.build` (source under [valuerank/site/](valuerank/site/))
- [https://valuerank.alolabs.dev/benchmarks/terminal-bench-4/](https://valuerank.alolabs.dev/benchmarks/terminal-bench-4/): current Terminal-Bench 4.1 score-versus-cost page
- [data/](data/): machine-readable snapshots and generated outputs (pipeline code lives in [valuerank/](valuerank/))
- [docs/](docs/README.md): contributor documentation (repository layout, architecture, development, testing, refresh and release); `npm run verify` runs every check


## AA intelligence and total-cost comparison

Observed 2026-12-03T02:59:02Z; Artificial Analysis Intelligence Index v5.0. Scope: Complete displayed intelligence versus total evaluation cost Pareto line with all 161 catalog models selected; 141 eligible plotted points, every one read from its public tooltip. This is not ValueRank's composite-quality frontier.. Reconciliation: reconciled. This view compares AA intelligence index with AA total evaluation cost in USD. Primary composite-rank eligibility is shown separately. Membership is AA's directly observed displayed frontier; no frontier is recomputed from these rows. Source selected 161 models, plotted 141 eligible points, and displayed 20 frontier points. Public metric/export gaps are shown explicitly. All 8 distinct frontier model families are required in the main ranking using exact selected configurations; 7 are included. Other effort configurations remain separate comparison entries. 11 plotted configurations from 9 families lie within 3 Index points of the rendered frontier; 9 of those families are in the main ranking, 0 are deferred.

| Exact AA model | AA ID | Intelligence index | Total evaluation cost (USD) | Observed comparison | Primary rank status | Primary evidence gaps |
|---|---|---|---|---|---|---|
| [GPT-6 Luna (low)](https://artificialanalysis.ai/models/gpt-6-luna-low) | gpt-6-luna-low | 10 (rounded) | $9.09 | Observed AA frontier | Primary ranked | None |
| [GPT-6 Luna (medium)](https://artificialanalysis.ai/models/gpt-6-luna-medium) | gpt-6-luna-medium | 18 (rounded) | $39.55 | Observed AA frontier | Primary ranked | None |
| [Claude Haiku 5.5 (low)](https://artificialanalysis.ai/models/claude-haiku-5-5-low) | claude-haiku-5-5-low | 19 (rounded) | $39.60 | Observed AA frontier | Primary ranked | None |
| [GPT-6 Luna (high)](https://artificialanalysis.ai/models/gpt-6-luna-high) | gpt-6-luna-high | 21 (rounded) | $62.58 | Observed AA frontier | Primary ranked | None |
| [Claude Haiku 5.5 (medium)](https://artificialanalysis.ai/models/claude-haiku-5-5-medium) | claude-haiku-5-5-medium | 25 (rounded) | $72.70 | Observed AA frontier | Primary ranked | None |
| [Muse Ember (xhigh)](https://artificialanalysis.ai/models/muse-ember-xhigh) | muse-ember-xhigh | 34 (rounded) | $95.73 | Observed AA frontier | Unranked: incomplete benchmark evidence (O36) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench; Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall; AI Coding Daily ranking: no Bug Hunt Bench, AI Coding Daily (excl. bug finding) |
| [Muse Ember (max)](https://artificialanalysis.ai/models/muse-ember) | muse-ember | 36 (rounded) | $117.12 | Observed AA frontier | Unranked: incomplete benchmark evidence (O36) | Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no Bug Hunt Bench; Frontier Leaders ranking: no Bug Hunt Bench, LiveBench 2.0 Overall; AI Coding Daily ranking: no Bug Hunt Bench |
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
| [Gemini 4 Carbon (high)](https://artificialanalysis.ai/models/gemini-4-carbon) | gemini-4-carbon | 60 (rounded) | $8,239.69 | Near AA frontier (within 3 Index points) | Primary ranked | None |
| [Claude Opus 5.5 (max)](https://artificialanalysis.ai/models/claude-opus-5-5) | claude-opus-5-5 | 59 (rounded) | $8,909.67 | Near AA frontier (within 3 Index points) | Primary ranked | None |
