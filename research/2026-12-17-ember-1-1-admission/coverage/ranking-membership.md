# Ranking membership at the 2026-12-17 cutoff (E2b)

Computed from `coverage-2026-12-17.json` (`membership.perConfiguration`): a configuration is **ranked** in a
ranking only with the ranking's full leaf set (O36); otherwise it is **listed** with its missing leaves and
the logged search (O38). Leaves per ranking (`valuerank/quality.py` TRACKS, O226/O230/O231):

- **ValueRank ranking** (`common`, 10 leaves): FrontierCode 2.0, Terminal-Bench 4.1 (AA run), Bug Hunt,
  VulcanBench Frontier v4, GDP.pdf, AutomationBench-AA, AA-Omniscience, HLE-Diamond,
  Terminal-Bench-Science, CritPt v2 (hard).
- **Frontier Leaders ranking** (`max`, 11 leaves): the ValueRank set plus LiveBench 2.0 Overall (release
  20261106, O211 pin).
- **AI Coding Daily ranking** (`aicd`, 12 leaves): FrontierCode 2.0, Terminal-Bench 4.1 (AA run), Bug Hunt,
  AI Coding Daily, VulcanBench Frontier v4, GDP.pdf, AutomationBench-AA, Argo-Bench v1.4.3, AA-Omniscience,
  HLE-Diamond, Terminal-Bench-Science, CritPt v2 (hard).

Every cohort configuration has all eight AA leaves (FrontierCode, Terminal-Bench, GDP.pdf,
AutomationBench-AA, Omniscience, HLE-Diamond, Terminal-Bench-Science, CritPt) on its E1 AA page, so membership
turns only on the independent leaves below. Claude Fable 5.2 (max)'s LiveBench leaf is the owner-admitted
O227 site note (84.2, no category scores); it counts as present for membership, exactly as at v3.11.0.

## Muse Ember 1.1 (max) — explicit result

**Ranked in the ValueRank ranking and in the Frontier Leaders ranking; listed (not ranked) in the AI Coding
Daily ranking, missing Argo-Bench.**

- ValueRank: complete (Bug Hunt max 34.8 planted + 71.2 extras; VulcanBench v4 max 84.5848 over 22 judged
  tasks, E364 headline; both exact).
- Frontier Leaders: complete (LiveBench 20261106 max Overall 69.88, added in place 2026-12-16; exact).
- AI Coding Daily: AI Coding Daily (Max) is exact (OpenCode, tested 2026-12-09) but Argo-Bench has no max
  rung (low–extra-high only), so the max configuration cannot be ranked there (O231). The logged O36/O38
  search for (`muse-ember-1-1`, `argoBench`) is in `leaf-searches.json`.

This matches the PLAN.md progress note ("Ember 1.1 cannot be ranked in AI Coding Daily (max-only AICD vs no
max on Argo)") and adds the two ranked memberships the note did not state.

## Complete / listed counts

| Ranking | Ranked (full leaf set) | Listed (missing ≥1 leaf) |
|---|---|---|
| ValueRank | 29 of 38 | 9 |
| Frontier Leaders | 8 of 38 | 30 |
| AI Coding Daily | 14 of 38 | 24 |

Every configuration is incomplete in at least one ranking (union), hence 71 logged searches; none is incomplete
in all three. The nine configurations unranked in the ValueRank ranking are those missing Bug Hunt and/or
VulcanBench (the two leaves that gate every ranking).

## ValueRank ranking

**Ranked (29):** GPT-6 Luna (low, medium, high, xhigh), Muse Ember 1.1 (max), GPT-6.1 Terra (medium, high,
xhigh), GPT-6.1 Sol (medium, max), GPT-6.2 Sol (low, medium, high, xhigh, max), GPT-6.2 Astra (medium, high,
xhigh, max), Claude Fable 5.2 (high, xhigh, max), Gemini 4 Neon (medium, high, xhigh), Claude Haiku 5.5
(low, medium, xhigh), Claude Opus 5.5 (max).

**Listed (9), with missing leaves:**

| Configuration | Missing |
|---|---|
| Tencent Hy4 Flash (high, frontier) | Bug Hunt, VulcanBench |
| GPT-6.3 Astra (high, xhigh, max, medium, frontier/near) | VulcanBench |
| GPT-6.3 Astra (persistent, near) | Bug Hunt, VulcanBench |
| Muse Ember (xhigh, max, retained) | Bug Hunt, VulcanBench |
| Gemini 4 Carbon (high, retained) | VulcanBench |

(The GPT-6.3 Astra rows are four configurations: high, xhigh, max, medium — plus persistent, listed above
with Bug Hunt as well. Gemini 4 Carbon remains VulcanBench-missing as at v3.11.0; Muse Ember 1.0 remains
Bug Hunt- and VulcanBench-missing, now joined by Tencent Hy4 Flash and GPT-6.3 Astra (persistent).)

## Frontier Leaders ranking

**Ranked (8):** Muse Ember 1.1 (max), GPT-6.2 Sol (max), GPT-6.2 Astra (max), Claude Fable 5.2 (max, O227
site note), GPT-6.1 Sol (max), Gemini 4 Neon (xhigh), Claude Fable 5.2 (xhigh), Claude Opus 5.5 (max).

All other 30 configurations are listed. The binding leaf is LiveBench (one run per model at its top effort):
configurations below each model's top effort, plus the nine ValueRank-incomplete configurations, lack it.
GPT-6.3 Astra (max) misses only VulcanBench here (its LiveBench max row was added in place); Muse Ember 1.1
(max) is complete because its LiveBench max row was likewise added in place on 2026-12-16.

## AI Coding Daily ranking

**Ranked (14):** GPT-6 Luna (medium, high, xhigh), GPT-6.1 Terra (medium, high, xhigh), GPT-6.2 Sol (low,
medium, high), GPT-6.2 Astra (medium, high), Gemini 4 Neon (medium, high), Claude Haiku 5.5 (medium).

All other 24 configurations are listed. Two structural causes dominate: (1) every max-effort configuration
misses Argo-Bench (no max rung exists on that board), and (2) the board's effort coverage (no GPT-6.1 Sol
rows at all in this capture; several families at medium/high only). Tencent Hy4 Flash has an exact AI Coding
Daily row (High) but misses Bug Hunt, VulcanBench and Argo-Bench, so it is listed in every ranking.

## Board values (for the ranked sets)

"—" means no exact-configuration row (nothing transferred). † = VulcanBench judged on fewer than 23 tasks
(E364 headline over judged tasks; five cohort rows: Claude Haiku 5.5 (xhigh) n=22, Claude Haiku 5.5
(medium) n=22, Gemini 4 Neon (xhigh) n=22, GPT-6 Luna (xhigh) n=21, Muse Ember 1.1 (max) n=22). AI Coding
Daily shows the new-weights leaf (80 points scaled to 0–100) with the O228 90-point reconstruction in
parentheses; E4 applies the owner's choice. Bug Hunt shows planted (+ extras); the O170 leaf percentages use
this board's scale (64.7 + 92.3 = 157.0) in `coverage-2026-12-17.json`.

| Configuration | Tier | Bug Hunt | Vulcan v4 | LiveBench 20261106 | AICD new80 (O228 pts) | Argo | tbench 4.1 rendered |
|---|---|---|---|---|---|---|---|
| GPT-6 Luna (low) | frontier | 4.7 (+3.7) | 40.83 | — | — | 4.9796 | — |
| GPT-6 Luna (medium) | frontier | 3.7 (+2.3) | 45.72 | — | 57.84 (58.69) | 10.4613 | — |
| Tencent Hy4 Flash | frontier | — | — | — | 68.79 (68.93) | — | — |
| Muse Ember 1.1 (max) | frontier | 34.8 (+71.2) | 84.58† | 69.88 | 79.75 (74.35) | — | — |
| GPT-6.1 Terra (high) | frontier | 9.7 (+6.7) | 79.19 | — | 63.05 (62.78) | 41.4944 | — |
| GPT-6.1 Terra (xhigh) | frontier | 11.3 (+17) | 83.68 | — | 71.00 (68.44) | 44.0251 | — |
| GPT-6.2 Sol (medium) | frontier | 45.7 (+49.3) | 88.94 | — | 86.89 (81.83) | 49.4149 | — |
| GPT-6.2 Sol (high) | frontier | 49.7 (+52.7) | 88.86 | — | 87.34 (81.84) | 52.8465 | — |
| GPT-6.2 Sol (xhigh) | frontier | 49 (+52.3) | 89.01 | — | — | 58.6177 | — |
| GPT-6.2 Sol (max) | frontier | 54.7 (+56) | 88.74 | 80.31 | — | — | 61.5 |
| GPT-6.3 Astra (high) | frontier | 59.7 (+63.3) | — | — | 91.37 (85.14) | 65.2159 | — |
| GPT-6.2 Astra (xhigh) | frontier | 60.2 (+72) | 89.05 | — | — | 62.6049 | — |
| GPT-6.3 Astra (xhigh) | frontier | 63.3 (+59.7) | — | — | — | 66.8305 | — |
| GPT-6.2 Astra (max) | frontier | 62.7 (+60) | 89.42 | 84.87 | — | — | 62.1 |
| GPT-6.3 Astra (max) | frontier | 64.7 (+66) | — | 85.03 | — | — | 68.2 |
| Claude Fable 5.2 (max) | frontier | 58 (+24.7) | 93.85 | —* | — | — | 65.8 |
| GPT-6 Luna (high) | near | 8.6 (+3.2) | 57.35 | — | 70.79 (68.11) | 10.3732 | — |
| GPT-6.1 Terra (medium) | near | 7.3 (+7.3) | 80.10 | — | 66.08 (64.71) | 32.8742 | — |
| GPT-6.2 Sol (low) | near | 36 (+28.7) | 88.44 | — | 85.78 (80.92) | 24.0983 | — |
| GPT-6.3 Astra (medium) | near | 52 (+46) | — | — | 90.57 (84.25) | 61.7641 | — |
| GPT-6.1 Sol (max) | near | 44.3 (+65.3) | 88.35 | 81.17 | — | — | 60.9 |
| GPT-6.2 Astra (medium) | near | 50.3 (+62.7) | 88.89 | — | 88.79 (82.83) | 55.4064 | — |
| Gemini 4 Neon (medium) | near | 44 (+24.3) | 87.48 | — | 81.76 (76.11) | 60.7171 | — |
| GPT-6.2 Astra (high) | near | 59.6 (+76.2) | 89.26 | — | 89.47 (83.61) | 63.9006 | — |
| Gemini 4 Neon (high) | near | 57.6 (+63.2) | 87.87 | — | 81.33 (76.28) | 64.3894 | — |
| Claude Fable 5.2 (high) | near | 43 (+16.5) | 92.76 | — | — | 64.4619 | — |
| Gemini 4 Neon (xhigh) | near | 60.4 (+48.6) | 87.70† | 87.44 | 83.35 (77.30) | — | 61.2 |
| Claude Fable 5.2 (xhigh) | near | 49 (+16.7) | 93.25 | 84.88 | — | 70.0108 | — |
| GPT-6.3 Astra (persistent) | near | — | — | — | — | — | — |
| Claude Haiku 5.5 (low) | retained | 11 (+2) | 84.42 | — | — | 12.6041 | — |
| Claude Haiku 5.5 (medium) | retained | 12 (+4) | 84.03† | — | 72.15 (71.69) | 15.4447 | — |
| Muse Ember (xhigh) | retained | — | — | — | — | — | 30.6 |
| Muse Ember (max) | retained | — | — | — | 64.89 (64.35) | — | — |
| GPT-6.1 Sol (medium) | retained | 29 (+30.5) | 86.44 | — | — | 34.4148 | — |
| Gemini 4 Carbon (high) | retained | 57.3 (+25) | — | 83.33 | — | 62.2111 | 64.5 |
| Claude Opus 5.5 (max) | retained | 41.7 (+9) | 90.22 | 83.44 | — | — | 65.8 |
| Claude Haiku 5.5 (xhigh) | retained | 18.3 (+6.7) | 91.83† | — | — | 22.98 | — |
| GPT-6 Luna (xhigh) | retained | 19 (+16.8) | 78.79† | — | 74.50 (71.45) | 12.8048 | — |

\* Claude Fable 5.2 (max)'s LiveBench value is the O227 site note 84.2 (no table row, no categories); the
coverage cell is `absent` with `siteNoteOverallAtMax: 84.2`, and membership counts it present. The tbench.ai
rendered column is the gap-fill reference only (the Terminal-Bench leaf is AA's run, O37).
