# O209 targeted review: r248 / v3.13.0

Advisor, read-only, at 595ada17. Two High findings should be fixed before the confirmation round; the rendered draft's own figures are otherwise right.

## High

**H1. `perplexity/changes-r248.md` was not regenerated after the E366 re-freeze.** Nine of its 70 NEW entries carry first-freeze numbers. `draft-r248.md` itself is current (`draft_figures.check()` returns no problems at the pinned clock). Stale lines: :20 "0 of 13" (data: 1 of 13); :24 "-62%" (-63%); :54 clipped list still names Muse Ember 1.1 (max) and Tencent Hy4 Flash; :64 "5 and 10" (6 and 14); :118-119 Luna (low) "9.87", Tencent "2.18", Ember 1.1 "1.74" (draft: Luna 2.22 only); :128 "4.19 (5.59)" (3.08 (4.11)); :162 "3.62 to 2.84, 4 of 13" (3.64 to 2.82, 1 of 13). The changed sentence at draft:88 is missing. `perplexity/draft-r248.md` is stale too. Fix: regenerate both with `perplexity/tools/`, no hand edits.

**H2. The draft says Frontier Leaders' labels are withheld; the data issues them.** draft-r248.src.md:117 (changes :166, :168) renders "defined on 8 configurations (below the eight-configuration floor … suppressed)" and "8 configurations are below E41's floor … labels are withheld". scores.json `v3Tracks.max`: cross-check "defined", n 8, minRows 8, τ_b 1.0; `labelGate` null; headline bar "certified" (v3.12.0: withheld at n 7). Fix: reword both sentences, and record "Frontier Leaders' interval labels are issued again (O187)" in the changelog note, the ledger entry and r248's history line.

## Medium

- **M1. Dual-run counts.** ledger.md:3266 says "27 of 29, all 8, 11 of 14"; `data/v3_dual_run*.json` now give 20 of 29, 8 of 8 and 0 of 14.
- **M2. O234 amendment not applied to the route.** data/plan_cost_routes.json:9603 (shown on site/plans/index.html) still says "after the 2026-12-03 release cutoff … moves no ValueRank ranking (Muse Ember 1.1 is not in the cohort". Fix in `apply_plan_registry.py`.
- **M3. O236 leftovers.** valuerank/emit_docs.py:60 has "points / 90", so methodology.md:143 prints "points of 80 | z = 100 × points / 90". draft:28 says "90 points in all". draft:79 says "10-point bug-finding column"; the board's is now 20 (ledger.md:3252).
- **M4. History rendered with live a14 values.** draft:95 (O223 paragraph: 2026-12-17 cutoff, "same 20 frontier and 11 near", "31-configuration cohort as `v3-2026-12-17-a14`", "against the a9 objects"); :47; :63 ("a9 … against the O223 re-freeze"; it is a13 against a14); :162 "the second under v5.0.2" (third); :61, :88; :179 compares with v3.9.0. Fix: freeze the old figures as literals.
- **M5. E366 overclaims.** (a) draft:162 "ranked rows … Muse Ember publish … band tokens": Muse Ember is unranked; scores.json publishes band tokens for nine ranked rows. (b) draft:58 "rows whose providers publish a band": the archived OpenAI map also has Long rates for GPT-6.2 Sol, GPT-6.2 Astra, GPT-6.1 Terra and GPT-6.3 Astra, which reconcile flat. (c) At 2x and 1.5x any whole-token cost solves to an integer, so the six OpenAI rows are tested by bounds only; say so. (d) ledger.md:3268 names E170's "evidenced revaluation" path; code and data return "compatible as captured" (value_v3.py:603).
- **M6. Record dates.** `effectiveFrom` "2026-12-17" is the observation day, not a published date (E141). The OpenAI and Meta pages were read 09:37-09:39Z, after the cutoff; say in-force-at-V is inferred from AA's 04:54Z costs.
- **M7. "Thirteen" names fourteen** configurations (ledger.md:3264; price_records.json `review`): eleven banded plus three Fable 5.2.
- **M8. e4c/README.md:24-31** still states the hold, "13 unverified rows" and "(#61.4)".

## Low

- E365 is a bullet under O236 (ledger.md:3255), with no heading; its record is dated 2026-12-12 though the change is undated.
- AGENTS.md:19 "now 90 points" precedes the O236 sentence.

## Checked and correct

- Cutoff, cohort 38 = 16/13/9, ranked 29/8/14, listed 30/24, excluded 9, chart 189/164 with 16 vertices.
- Ember 1.1 (max): 56.6 API, rank 1 on both bases in ValueRank and Frontier Leaders; not in AI Coding Daily's 14 rows. No "61.4" in AGENTS.md, README, draft, changelog or site.
- a14 lows 4.43 / 37.57 / 19.64 and Plan highs 500.25 / 195.44; first-freeze factors 2.83 and 2.23; `releaseHold.hold` false; first freeze not on origin/main.
- O236 exact in AGENTS.md, ledger and changelog; `AICD_POINTS = 80.0`.
- Price records match the archived pages (272K 2x/1.5x; 100K 5x; 200K 3x; hashes match; Fable 5.2 `longContext: null`); only Fable 5.2 is unverified.
- E365 typed metering; Ember 1.1's Plan row carries no superseded flag.

Not checked: Ember 1.1's named missing leaf, E4e's band-token arithmetic, E157/E184/O12 beyond the dual-run files.
