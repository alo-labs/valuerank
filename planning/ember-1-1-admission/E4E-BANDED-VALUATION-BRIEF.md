# E4e brief: verify AA's banded (long-context) costs against the in-force tariff (E366)

Role: Executor. Ladder: Claude high, rung 1 = Ember 1.1 Max (Pi --freehand, omniroute/ember-1.1-free, effort max
pinned). Two runs: phase A now (evidence, code, tests), phase B after E4d has pushed (re-freeze, regen, text).
Branch claude/project-thread-kdy18n; fresh clone per phase. No AA or benchmark-board reads (the cutoff
2026-12-17T08:32:22Z must not move); provider price pages are not AA (O65 does not apply) but the lane has no web:
the Remote Control session reads any missing provider page with the built-in browser and archives it under
research/2026-12-17-ember-1-1-admission/e4e/prices/ (raw HTML + sha256 in a manifest) before phase A starts.

## Why (Orchestrator-verified)
v3.13.0's build holds ValueRank and AI Coding Daily at the API clip gate (E20) because 12 rows got E170 outcome
"valuation basis unverified" and so cannot be anchor references. Between AA's 2026-12-03 and 2026-12-17 captures,
those rows' category costs rose while displayed prices, Index and token totals stayed identical. The Advisor (Fable
Medium, planning/ember-1-1-admission/ADVISOR-E20-HOLD-BRIEF.md; report relayed by the Orchestrator) showed AA now prices
the providers' long-context band: solving sum_f c_f/p_f = T_in + (m_in - 1) L_in and c_out/p_out = T_out + (m_out - 1)
L_out gives whole-number band tokens within [0, T] for every flipped row (Orchestrator re-checked: GPT-6 Luna
low/medium/high/xhigh, GPT-6.1 Sol base/medium with m_in 2, m_out 1.5; Claude Haiku 5.5 low/medium/xhigh with 5/5;
Muse Ember base/xhigh with 2/1.5), while Claude Fable 5.2 (unverified already on main) gives non-integers and a
negative L_out. AA also dropped its Haiku note that the long-context price was not yet reflected. E170 already allows
revaluation "with E157 band and category demand"; this is an editorial entry (E366), not an owner decision.

## Phase A (owned: valuerank/value_v3.py valuation functions, data/price_records.json, new tests file
tests/test_e366_banded_valuation.py, research/2026-12-17-ember-1-1-admission/e4e/**)
1. Evidence: from archived provider pages (e4b/prices/: anthropic-pricing.html lists Haiku 5.5 > 100K tokens at
   0.50/2.50/0.05/0.625, threshold 100,000; openai-developers-api-pricing.html states the 272,000-token Long rule) and
   the RC-archived pages in e4e/prices/, write one in-force banded price record per model line: threshold, short and
   long price vector per category, model scope (which AA slugs), source file + sha256, observedAt. A record whose long
   rates no provider page shows is not registered: that row stays unverified (say which).
2. TDD (tests failing first, for the intended reason, logged in e4e/TDD-LOG.md): Luna low 12-17 page with its record ->
   "compatible as captured" with impliedBandTokens {input 9018063, output 31618}; without the record -> unverified;
   Fable 5.2 with a trial band -> unverified (non-integer / negative); band tokens above the total rejected; differing
   long multipliers across input categories handled only if the record says so (else unidentified, E157); a 12-03 page
   (no band demand) still reconciles flat. Integer tolerance: state it and why.
3. Code: value_v3.reconciles_banded(page, record) and valuation_gate trying in-force banded records after the flat
   check and before superseded records; the outcome carries impliedBandTokens and the record id; nothing else changes.
   Keep 100% coverage of touched modules (light run on the Mac: only the touched test modules).
Commit (signed, by name) and push. Report: records registered, rows that now verify, rows still unverified.

## Phase B (after E4d's push; owned: anchors, regen outputs, ledger/AGENTS/draft text)
4. Pull. Re-freeze a14 in place (a14 was never published) on the same cohort with the now-verified references, keep a13
   in e4c/previous-anchors/, dual run a13 -> a14 for each ranking, pinned regen at 2026-12-17T08:32:22Z (e4c/regen.sh).
   Acceptance: releaseHold.hold is false on all three rankings with no gate state edited; report the new low/high
   anchors and every rank change of Ember 1.1, Luna, Haiku 5.5, GPT-6.1 Sol and Muse Ember.
5. Text: ledger entry E366 (banded valuation; amends E170/E141 wording), the price-review file's "payload
   inconsistency" corrected, AGENTS.md's v3.13.0 paragraph, release record and changelog lines, r248 draft and its
   changed-text extract (changes-r248.md) updated.
6. Light tests on the Mac for touched modules only; signed commit; pull --rebase; push. Report as above.
