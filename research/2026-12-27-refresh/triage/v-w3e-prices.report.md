# Verifier report — WBS 3e (provider price pages, `data/price_records.json`, E170 gate)

## Verdict: **PASS**

No Critical or High objections. All acceptance criteria in PLAN.md:307–316 and :535 are met on re-checking, not on the Executor's word. One Medium wording inaccuracy and two Low items below; none changes any registered rate, scope, hash, or gate outcome.

Plan item verified verbatim (PLAN.md:307–316): *“Run `valuation_gate` … over all 36 current pages: today 16 return ‘valuation basis unverified’ … For each, register a banded record from an archived provider page (E366 pattern; reserve E377 only if one is registered) or record that the row stays unverified, as Fable 5.2 does”*; acceptance (:535): *“E170/E216: price_records.json `observedAt` within 7 days of the cutoff; the valuation gate result on all 36 pages equals the 3e expected list.”*

## Evidence per check

**(1) Manifest SHA-256 — PASS.** `python3 -I` recomputation of all 11 `manifest.json` entries against the archived bytes: every `bytes` and `sha256` matches (e.g. `openai-pricing-data.BVUpgRIh.js` 4980 B, `c2a61ab3…51f`; `anthropic-pricing.html` 1490893 B, `c581149b…374`). Output: `ALL_OK True entries 11`. Fetch instants run 2026-12-27T07:40:20Z–07:40:51Z as claimed; 10 HTML files have `.headers.txt` companions. Brief's provider list (Anthropic ×2, OpenAI, Google, DeepSeek, Xiaomi, Kimi, Z.AI, Tencent, Meta) is all present.

**(2) E377 record — PASS.**
- Archived `openai-pricing-data.BVUpgRIh.js`, map `r`, key `standard`: `"gpt-6.3-astra":{input:16,cachedInput:.8,cacheWrite:20,output:60}` — exactly the record's `longPrices` {16, 0.8, 20, 60}.
- Archived `openai-developers-api-pricing.html`, Standard table (text-extracted): `gpt-6.3-astra Short $8.00 Long $16.00 Short $40.00 Long $60.00 Short $0.40 Long $0.80 Short $10.00 Long $20.00 …` — exactly `prices` {8, 0.4, 10, 40}; footnote: *“use Short for requests with up to 272,000 input tokens, including cached input. Above 272,000 input tokens, Long rates apply to all input and output tokens in that request”* — exactly threshold 272000, multipliers 2.0/1.5.
- Scope: `aaSlugs` = `[gpt-6-3-astra, -low, -medium, -high, -xhigh, -persistent]` — exactly the six `gpt-6-3-astra*` page slugs in `aa-pages.json` (capturedAt 2026-12-26T23:04:25Z) and the six cohort configurations in `aa/cohort.json`. `aaSlug: gpt-6-3-astra` present.
- E141: `effectiveFrom: null` with a substantive `effectiveFromBasis` (“observed only … no published effective date is shown … none is claimed”), matching the E366 Luna pattern field-for-field. Source sha256 `c2a61ab3…` equals the recomputed file hash.

**(3) Gate + tests — PASS.**
- `python3 -I research/2026-12-27-refresh/prices/check_gate.py` → exit 0: `pages checked: 36 … valuation basis unverified (12): ['claude-opus-5-6', … 'claude-fable-5-2-xhigh'] GREEN: every row matches expected_gate.json`.
- `.venv/bin/python -m pytest tests/test_price_records_2026_12_27.py -q` → `.... [100%]`, exit 0 (4 passed).
- Red corroborated independently without touching files: joining the HEAD registry (`git show HEAD:data/price_records.json`, observedAt 2026-12-17T09:39:00Z, 4 records, no E377) to the 36 pages in memory gives exactly the brief's 16 unverified (4 Astra + 9 Claude 5.6 + 3 Fable 5.2). The four Astra band tokens recomputed via `valuation_gate` match `expected_gate.json`/review exactly (high {1443301, 2008}, xhigh {7681724, 11673}, max {951796348, 2028927}, persistent {9068966605, 13566103}); low/medium are flat-compatible.

**(4) The 12 unverified Claude rows — PASS (disposition required).**
- `anthropic-pricing.html` embedded api map: `Opus 5.6 {4/20/5/0.2, longContext:null, fastMode:{8/40}}`, `Sonnet 5.6 {2/10/2.5/0.1, longContext:null}`, `Fable 5.2 {8/40/10/0.2, longContext:null}`; only Haiku 5.5 carries a long band (>100K, 5×).
- `anthropic-api-pricing.html` body text: *“Claude 4.6 and later models (except Claude Haiku 5.5) … include the full 1M token context window at standard pricing”*; the 2× Opus 5.6 entry is explicitly **fast-mode** pricing “across the full context window,” not a context band. No long-context tariff is published for Opus 5.6, Sonnet 5.6 or Fable 5.2. Confirmed.
- Required outcome: PLAN 3e permits registration only *“from an archived provider page”* or recording the row as staying unverified *“as Fable 5.2 does”*; E366 precedent (`e4e/REPORT-PHASE-A.md`): *“no provider page shows long rates, so … no record is registered for it. It stays ‘valuation basis unverified’”*; E170 code (`value_v3.py:659`) returns `GATE_UNVERIFIED` when cost *“reconciles with neither its displayed prices nor a registered price record,”* and `emit_docs.py:90` defines that outcome as E170 outcome 4 (ranked, outside anchors/intervals). The 12-row disposition is the plan's required outcome.

**(5) observedAt ≤7 days — PASS.** `2026-12-27T07:40:21Z` is **3.68 days** before the planned 2026-12-31 build day (PLAN.md:79, *“Target build day: 2026-12-31 UTC”*), inside the E216 7-day gate (`PRICE_RECORD_MAX_AGE_DAYS`, enforced `value_v3.py:1180`).

**(6) Diff confinement + review text — PASS with O1/O2 below.** `git diff HEAD -- data/price_records.json` shows only three hunks: `observedAt` 2026-12-17→2026-12-27T07:40:21Z, the E377 record appended, `review` rewritten. Record-by-record comparison vs HEAD: 4 existing records byte-identical, 1 added (`openai-gpt-6-3-astra-banded-2026-12-27`), 0 removed/changed. Review claims spot-verified by re-running the gate over all 36 pages: Luna medium/high still verify through the E366 Luna record, Luna low/Terra/Sol flat, Astra tokens exact, no revalued/not-in-force rows. Worktree `value_v3.py` diff hunks are the parallel 1.x lane's E367–E369 field readers (no `valuation_gate`/price hunk), consistent with “no change needed for 3e” — attributed by hunk, not by Executor assertion.

## Objections

**O1 — Medium: trial-multiplier sentence is inaccurate for Sonnet 5.6 under the gate's own tolerance.**
Evidence: my trial runs through `valuerank.value_v3.reconciles_banded` return whole-number dicts for Sonnet rows (e.g. `claude-sonnet-5-6` at 2× → `{input: 414013922, output: 0}`; at 1.25×/1.1× likewise; `claude-sonnet-5-6-high` at 2× → `{122032561, 0}`; low/medium at 1.1×), because `_band_count` tolerance is relative (`max(1e-6, 1e-9·|value|)` ≈ 0.41 tokens at 4×10⁸). The *raw* solves are indeed non-integer (Sonnet max input excess 414013921.594 tokens, output excess 0.000; Fable 5.2 output excess negative, confirming the negative-L_out claim; Opus fails all trials), so the disposition is unaffected — no provider band exists to register. But the sentence in the `review` text, `prices/README.md`, and `expected_gate.json` basis (“*non-integer band tokens under every trial multiplier (2x, 5x, 2x/1.5x, 1.25x, 1.1x)*”) overstates.
Exact fix (wording only, no numeric change): reword those three places to e.g. “*raw band solves are non-integer (Sonnet 5.6: output excess 0, input excess fractional); some Sonnet trials round within the gate's relative tolerance, but no long band is published, so no record can be evidenced.*”

**O2 — Low: “4.7 days before the planned 2026-12-31 cutoff day” (review + README) uses an unstated reference instant.** To 2026-12-31T00:00Z (the test's reference) it is 3.68 days; 4.7 days reaches only day-end (2027-01-01T00:00Z). Fix: state the reference (“3.7 days before 2026-12-31T00:00Z”) in `review` and README.

**O3 — Low (downstream, not 3e-owned): three pre-existing closed-world tests are now red**, reproduced exactly as disclosed: `tests/test_e366_banded_valuation.py` (2 failures; observed: evidence-file equality asserts the old four-record set, “Right contains 1 more item: openai-gpt-6-3-astra-banded-2026-12-27”) and `tests/test_e4c_release.py::test_price_records_review_records_e4b_and_e170` (asserts `observedAt.startswith("2026-12-17")`). These fail for the intended reason (new record + new clock), are in files 3e does not own, and the Executor flagged them. Exact fix owned by WBS 6: update the literals to five records / 2026-12-27 and add the E377 evidence entry. Not a blocker for 3e acceptance.

*Observation (no fix for 3e):* `data/aa_mapping.json` currently lists five `gpt-6.3-astra*` ids (no `-low`) while cohort/pages/E377 scope six. The scope is correct against the page/cohort universe the gate joins on; mapping completeness is the parallel 1.4 lane's item — confirm at integration.

**Summary:** hashes 11/11, E377 rates/threshold/scope/E141 basis exact, gate green with the correct 12 unverified, pytest 4/4, Anthropic no-band confirmed with plan-required unverified outcome, observedAt 3.68d ≤ 7d, registry diff confined to observedAt + E377 + review. **PASS**, subject to the O1/O2 wording fixes before WBS 6a/7.2a rely on the review text, and O3 in WBS 6.

<!-- tool calls: {"ctx_read": 9, "ctx_grep": 1, "bash": 25} -->
