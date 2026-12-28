# Ranking membership at the 2026-12-27 refresh (WBS 3a)

Computed from `coverage-2026-12-27.json` (`membership.perConfiguration`): a configuration is **ranked** in a
ranking only with the ranking's full leaf set (O36); otherwise it is **listed** with its missing leaves and
the logged search (O38). Leaves per ranking (`valuerank/quality.py` TRACKS, O226/O230/O231, E367):

- **ValueRank ranking** (`common`, 10 leaves): FrontierCode 2.0, Terminal-Bench 4.1 (AA run), Bug Hunt,
  VulcanBench Frontier v4, GDP.pdf, AutomationBench-AA v1.5, AA-Omniscience, HLE-Diamond,
  Terminal-Bench-Science, FrontierPhysics (E367, new key; CritPt raw and unscored).
- **Frontier Leaders ranking** (`max`, 11 leaves): the ValueRank set plus LiveBench 2.0 Overall (release
  20261106, O211 pin kept, E373).
- **AI Coding Daily ranking** (`aicd`, 12 leaves): FrontierCode 2.0, Terminal-Bench 4.1 (AA run), Bug Hunt,
  AI Coding Daily, VulcanBench Frontier v4, GDP.pdf, AutomationBench-AA v1.5, Argo-Bench v1.4.3,
  AA-Omniscience, HLE-Diamond, Terminal-Bench-Science, FrontierPhysics.

Every non-stub configuration carries all eight AA leaves on its WBS 2 AA page (Index v5.1.1), so membership
turns on the independent leaves below. The five E370 carried stubs (GPT-6.2 Astra ×4, GPT-6.1 Sol) publish
no AA-sourced leaf: every AA leaf is missing for them (their FrontierCode leaf is filled by the O153
Cognition supplement in `data/leaf_evidence.json`, WBS 3d, which does not make the AA-run leaf present
here). Claude Fable 5.2 (max)'s LiveBench leaf is the owner-admitted O227 site note (84.2, no category scores);
it counts as present for membership, exactly as at the previous release.

## Muse Ember 1.1 — explicit result

**Ranked in the ValueRank ranking and in Frontier Leaders; listed (not ranked) in AI Coding Daily, missing Argo-Bench.**

- ValueRank: complete (Bug Hunt max 34.8 planted + 71.2 extras at the O170 scale 213.7; VulcanBench v4 max
  84.5848 over 22 judged tasks, E364 headline; both exact).
- Frontier Leaders: complete (LiveBench 20261106 max Overall 69.88; exact).
- AI Coding Daily: AI Coding Daily (Max) is exact (OpenCode, tested 2026-12-17) but Argo-Bench has no max
  rung (low–extra-high only), so the max configuration cannot be ranked there (O231). The logged search for
  (`muse-ember-1-1`, `argoBench`) is in `leaf-searches.json`.

## Complete / listed counts

| Ranking | Ranked (full leaf set) | Listed (missing ≥1 leaf) |
|---|---|---|
| ValueRank | 20 of 41 | 21 |
| Frontier Leaders | 5 of 41 | 36 |
| AI Coding Daily ranking | 10 of 41 | 31 |

Every configuration is incomplete in at least one ranking (union), hence 119 logged searches; none is
complete in all three rankings except as listed below.

## ValueRank ranking

**Ranked (20):** GPT-6 Luna (low) (frontier), GPT-6 Luna (medium) (frontier), Muse Ember 1.1 (high) (frontier), Muse Ember 1.1 (xhigh) (frontier), Muse Ember 1.1 (max) (frontier), GPT-6.1 Terra (high) (frontier), GPT-6.2 Sol (medium) (frontier), GPT-6.2 Sol (high) (frontier), GPT-6.2 Sol (xhigh) (frontier), GPT-6.1 Terra (medium) (near), GPT-6.2 Sol (low) (near), GPT-6.2 Sol (max) (near), Gemini 4 Neon (xhigh) (near), Claude Fable 5.2 (max) (near), GPT-6.1 Terra (xhigh) (retained), GPT-6 Luna (high) (retained), Gemini 4 Neon (medium) (retained), Gemini 4 Neon (high) (retained), Claude Fable 5.2 (high) (retained), Claude Fable 5.2 (xhigh) (retained).

**Listed, with missing leaves:**

| Configuration | Missing |
|---|---|
| GPT-6.3 Astra (low) (frontier) | vulcanBench |
| GPT-6.3 Astra (medium) (frontier) | vulcanBench |
| Claude Sonnet 5.6 (high) (frontier) | vulcanBench |
| Claude Opus 5.6 (low) (frontier) | vulcanBench |
| Claude Opus 5.6 (medium) (frontier) | vulcanBench |
| Claude Opus 5.6 (high) (frontier) | vulcanBench |
| Claude Opus 5.6 (xhigh) (frontier) | vulcanBench |
| Claude Opus 5.6 (max) (frontier) | vulcanBench |
| Claude Sonnet 5.6 (low) (near) | vulcanBench |
| Claude Sonnet 5.6 (medium) (near) | vulcanBench |
| GPT-6.3 Astra (high) (near) | vulcanBench |
| GPT-6.3 Astra (xhigh) (near) | vulcanBench |
| Claude Sonnet 5.6 (max) (near) | vulcanBench |
| GPT-6.3 Astra (max) (near) | vulcanBench |
| Tencent Hy4 Flash (retained) | bugHunt, vulcanBench |
| GPT-6.3 Astra (persistent) (retained) | bugHunt, vulcanBench |
| GPT-6.2 Astra (xhigh) (retained) | frontierCode, terminalBench, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |
| GPT-6.2 Astra (max) (retained) | frontierCode, terminalBench, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |
| GPT-6.1 Sol (max) (retained) | frontierCode, terminalBench, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |
| GPT-6.2 Astra (medium) (retained) | frontierCode, terminalBench, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |
| GPT-6.2 Astra (high) (retained) | frontierCode, terminalBench, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |

## Frontier Leaders ranking

**Ranked (5):** Muse Ember 1.1 (max) (frontier), GPT-6.2 Sol (max) (near), Gemini 4 Neon (xhigh) (near), Claude Fable 5.2 (max) (near), Claude Fable 5.2 (xhigh) (retained).

**Listed, with missing leaves:**

| Configuration | Missing |
|---|---|
| GPT-6 Luna (low) (frontier) | livebench2Overall |
| GPT-6 Luna (medium) (frontier) | livebench2Overall |
| Muse Ember 1.1 (high) (frontier) | livebench2Overall |
| Muse Ember 1.1 (xhigh) (frontier) | livebench2Overall |
| GPT-6.1 Terra (high) (frontier) | livebench2Overall |
| GPT-6.3 Astra (low) (frontier) | livebench2Overall, vulcanBench |
| GPT-6.2 Sol (medium) (frontier) | livebench2Overall |
| GPT-6.2 Sol (high) (frontier) | livebench2Overall |
| GPT-6.2 Sol (xhigh) (frontier) | livebench2Overall |
| GPT-6.3 Astra (medium) (frontier) | livebench2Overall, vulcanBench |
| Claude Sonnet 5.6 (high) (frontier) | livebench2Overall, vulcanBench |
| Claude Opus 5.6 (low) (frontier) | livebench2Overall, vulcanBench |
| Claude Opus 5.6 (medium) (frontier) | livebench2Overall, vulcanBench |
| Claude Opus 5.6 (high) (frontier) | livebench2Overall, vulcanBench |
| Claude Opus 5.6 (xhigh) (frontier) | livebench2Overall, vulcanBench |
| Claude Opus 5.6 (max) (frontier) | livebench2Overall, vulcanBench |
| GPT-6.1 Terra (medium) (near) | livebench2Overall |
| GPT-6.2 Sol (low) (near) | livebench2Overall |
| Claude Sonnet 5.6 (low) (near) | livebench2Overall, vulcanBench |
| Claude Sonnet 5.6 (medium) (near) | livebench2Overall, vulcanBench |
| GPT-6.3 Astra (high) (near) | livebench2Overall, vulcanBench |
| GPT-6.3 Astra (xhigh) (near) | livebench2Overall, vulcanBench |
| Claude Sonnet 5.6 (max) (near) | livebench2Overall, vulcanBench |
| GPT-6.3 Astra (max) (near) | vulcanBench |
| Tencent Hy4 Flash (retained) | bugHunt, livebench2Overall, vulcanBench |
| GPT-6.1 Terra (xhigh) (retained) | livebench2Overall |
| GPT-6 Luna (high) (retained) | livebench2Overall |
| Gemini 4 Neon (medium) (retained) | livebench2Overall |
| Gemini 4 Neon (high) (retained) | livebench2Overall |
| Claude Fable 5.2 (high) (retained) | livebench2Overall |
| GPT-6.3 Astra (persistent) (retained) | bugHunt, livebench2Overall, vulcanBench |
| GPT-6.2 Astra (xhigh) (retained) | frontierCode, terminalBench, livebench2Overall, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |
| GPT-6.2 Astra (max) (retained) | frontierCode, terminalBench, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |
| GPT-6.1 Sol (max) (retained) | frontierCode, terminalBench, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |
| GPT-6.2 Astra (medium) (retained) | frontierCode, terminalBench, livebench2Overall, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |
| GPT-6.2 Astra (high) (retained) | frontierCode, terminalBench, livebench2Overall, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |

## AI Coding Daily ranking

**Ranked (10):** GPT-6 Luna (medium) (frontier), GPT-6.1 Terra (high) (frontier), GPT-6.2 Sol (medium) (frontier), GPT-6.2 Sol (high) (frontier), GPT-6.1 Terra (medium) (near), GPT-6.2 Sol (low) (near), GPT-6.1 Terra (xhigh) (retained), GPT-6 Luna (high) (retained), Gemini 4 Neon (medium) (retained), Gemini 4 Neon (high) (retained).

**Listed, with missing leaves:**

| Configuration | Missing |
|---|---|
| GPT-6 Luna (low) (frontier) | aiCodingDaily |
| Muse Ember 1.1 (high) (frontier) | aiCodingDaily |
| Muse Ember 1.1 (xhigh) (frontier) | aiCodingDaily |
| Muse Ember 1.1 (max) (frontier) | argoBench |
| GPT-6.3 Astra (low) (frontier) | vulcanBench |
| GPT-6.2 Sol (xhigh) (frontier) | aiCodingDaily |
| GPT-6.3 Astra (medium) (frontier) | vulcanBench |
| Claude Sonnet 5.6 (high) (frontier) | vulcanBench |
| Claude Opus 5.6 (low) (frontier) | vulcanBench |
| Claude Opus 5.6 (medium) (frontier) | vulcanBench |
| Claude Opus 5.6 (high) (frontier) | vulcanBench |
| Claude Opus 5.6 (xhigh) (frontier) | aiCodingDaily, vulcanBench |
| Claude Opus 5.6 (max) (frontier) | aiCodingDaily, vulcanBench, argoBench |
| Claude Sonnet 5.6 (low) (near) | vulcanBench |
| Claude Sonnet 5.6 (medium) (near) | vulcanBench |
| GPT-6.2 Sol (max) (near) | aiCodingDaily, argoBench |
| GPT-6.3 Astra (high) (near) | vulcanBench |
| GPT-6.3 Astra (xhigh) (near) | aiCodingDaily, vulcanBench |
| Claude Sonnet 5.6 (max) (near) | aiCodingDaily, vulcanBench, argoBench |
| GPT-6.3 Astra (max) (near) | aiCodingDaily, vulcanBench, argoBench |
| Gemini 4 Neon (xhigh) (near) | argoBench |
| Claude Fable 5.2 (max) (near) | aiCodingDaily, argoBench |
| Tencent Hy4 Flash (retained) | bugHunt, vulcanBench, argoBench |
| Claude Fable 5.2 (high) (retained) | aiCodingDaily |
| Claude Fable 5.2 (xhigh) (retained) | aiCodingDaily |
| GPT-6.3 Astra (persistent) (retained) | bugHunt, aiCodingDaily, vulcanBench, argoBench |
| GPT-6.2 Astra (xhigh) (retained) | frontierCode, terminalBench, aiCodingDaily, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |
| GPT-6.2 Astra (max) (retained) | frontierCode, terminalBench, aiCodingDaily, gdpPdf, automationBench, argoBench, omniscience, hle, tbScience, frontierPhysics |
| GPT-6.1 Sol (max) (retained) | frontierCode, terminalBench, aiCodingDaily, gdpPdf, automationBench, argoBench, omniscience, hle, tbScience, frontierPhysics |
| GPT-6.2 Astra (medium) (retained) | frontierCode, terminalBench, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |
| GPT-6.2 Astra (high) (retained) | frontierCode, terminalBench, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics |

