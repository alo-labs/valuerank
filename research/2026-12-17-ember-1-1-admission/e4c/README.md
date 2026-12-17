# E4c: plan gates, release record, re-freeze and the release build (v3.13.0)

Cutoff (stamped by the single real-clock build, O65/E217): **2026-12-17T08:32:22Z**. Anchors: **a14**
(`v3-2026-12-17-a14`, `-common`, `-aicd`); previous a13 objects in `previous-anchors/` for the O12 dual run.
No AA or board was read after the build; every later step ran pinned to the stamped instant.

| File | What |
|---|---|
| `apply_plan_registry.py` | The E3 December record into `data/plan_cost_routes.json` / `data/plan_reports.json` / `data/price_records.json`: one all-provider four-stage search entry (Anthropic, OpenAI, Google, Meta, Tencent; stage 1 = the Mac WebSearch supplement in extended mode for every provider), the 2026-12-12 Muse Code targeted entry, reportingWindow 2026-11-17..2026-12-17 + searchCutoff/asOf 2026-12-17 (E213/E218), 11 typed change records (incl. E365 Meta video-creation metering-only, OpenAI GPT-6.3 Astra limit 3.0 model-scoped, Anthropic 2026-12-07 credit, Tencent coefficient metering), GPT-6.3 Astra's 20 O45 common-GPT routes (every effort incl. persistent, lower-of per plan naming its donor), Tencent's International listed plans (Lite $7 / Standard $17 / Pro $51 / Max $103; China CNY tiers unlisted — the build lists no non-USD plan), the SemiAnalysis re-read (O130) and the 2026-12-14 SemiAnalysis X watch item (O40, no route). Idempotent. |
| `refreeze.py` | Modelled on 2026-12-08's: freezes a14 inside the score build, then builds. Run exactly once on the real clock. |
| `regen.sh` | Pinned regeneration (scenarios, scores, reconciliation, docs, OG cards, draft render+check). |
| `previous-anchors/` | The a13 anchor objects for the O12 dual run (`data/v3_dual_run*.json`). |

Release record: O236 (AI Coding Daily follows the board's 80-point weights, scaled 0-100) replaces the
`O2XX-AICD` token in code, data and tests; AGENTS.md's O234 sentence is amended (the route now prices
Muse Ember 1.1 (max)'s Plan rows); the ledger gains O234 (amendment), O235 (main's Wokey record), O236
(+E365) and the re-capture entry. Version v3.13.0 in release.py/package.json/pyproject.toml, outgoing
ranks under `v3120`, changelog note naming Ember 1.1's admission. Methodology draft **r248**
(`draft-r248.src.md` + rendered `draft-r248.md`, review copy `perplexity/draft-r248.md`, changed-text
extract `perplexity/changes-r248.md` for the O209 check).

Gates at the stamped cutoff: O71/O81/O222/E213/E216/E218 pass (build-computed admission; the Anthropic
Max 20x position is main's O235 Wokey routes outranking SemiAnalysis, O218 route excluded). O60 holds
(every source updated before 2026-12-17) and O69 holds (Bug Hunt pin 436b2f3, meta 2026-12-14, newest
row 2026-12-11; no row dated on the cutoff's day). E170: 13 unverified rows (cause in the ledger:
AA category costs re-published between captures at unchanged displayed prices and token totals; no
E141 record can cure them). Consequence: the clip gate holds the ValueRank and AI Coding Daily
rankings at a14 (`releaseHold`); Frontier Leaders clears. This is the one open item for the O209 review.

Membership: ValueRank 29 ranked / 9 listed, Frontier Leaders 8 / 30, AI Coding Daily 14 / 24.
Muse Ember 1.1 (max): API rank 1 (#61.4) and Plan rank 1 in ValueRank; API rank 1 and Plan rank 1 in
Frontier Leaders; listed in AI Coding Daily missing Argo-Bench. GPT-6.3 Astra (5 efforts) and Tencent
Hy4 Flash: listed everywhere with their missing leaves; Tencent has no Plan row (O224, no admitted report).
