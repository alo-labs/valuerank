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
and the re-capture entry; E365 has its own ledger heading (E4f). Version v3.13.0 in release.py/package.json/pyproject.toml, outgoing
ranks under `v3120`, changelog note naming Ember 1.1's admission. Methodology draft **r248**
(`draft-r248.src.md` + rendered `draft-r248.md`, review copy `perplexity/draft-r248.md`, changed-text
extract `perplexity/changes-r248.md` for the O209 check).

Gates at the stamped cutoff: O71/O81/O222/E213/E216/E218 pass (build-computed admission; the Anthropic
Max 20x position is main's O235 Wokey routes outranking SemiAnalysis, O218 route excluded). O60 holds
(every source updated before 2026-12-17) and O69 holds (Bug Hunt pin 436b2f3, meta 2026-12-14, newest
row 2026-12-11; no row dated on the cutoff's day).

Superseded by E366 (E4f, O209 M8): the first a14 freeze left fourteen configurations valuation-basis
unverified (eleven banded plus the three Claude Fable 5.2 configurations; cause: AA's category costs
price the providers' long-context band, displayed short-band prices and token totals unchanged), so the
clip gate then held the ValueRank and AI Coding Daily rankings at that unpublished freeze. E366
registered four in-force banded records; eleven configurations verify banded, a14 was re-frozen in place
with them as references, and `releaseHold.hold` is false on all three rankings. Claude Fable 5.2 alone
keeps the valuation-basis-unverified outcome. No hold remains for the O209 review.

Membership: ValueRank 29 ranked / 9 listed, Frontier Leaders 8 / 30, AI Coding Daily 14 / 24.
Muse Ember 1.1 (max): API value 56.65, rank 1 on both bases in ValueRank and in Frontier Leaders;
listed in AI Coding Daily missing Argo-Bench. GPT-6.3 Astra (5 efforts) and Tencent Hy4 Flash: listed
everywhere with their missing leaves; Tencent has no Plan row (O224, no admitted report).
