# O167 freshness results to type in WBS 4.2 (Orchestrator notes, 2026-12-26T23:55Z)
Source: plan/freshness/README.md + freshness.json (lane x4-fresh, Ember XHigh, hashes re-verified 66/66).
- Anthropic 2026-12-21: Opus 5.6 / Sonnet 5.6 available on Pro, Max 5x, Max 20x; "Consumer plans don't change." -> O105 availability record on the three Claude plans (flag prints label only, no partition split). Opens O164 cells for the new models (lane x4-claude56).
- Google 2026-12-18: Gemini Helium on all plans, no limit/fee change -> O105 availability record on Google plans.
- OpenCode Go (page undated; API release dates to 12-22): Gemini 4 Argon limit $30->$15 (non-cohort, no route); Ember 1.1 added at $60 (12-16, already known at v3.13.0); DeepSeek relabel same $100. Classify: per-model dollar limit of a non-cohort model -> logged limit-change record; decide in 4.2 whether O83 split applies to the OpenCode Go partition (per-model limits are separate meters, so expected: logged, no split for cohort models).
- Kimi (undated): weekly quota removed on all plans -> limit change; O84 splits every Kimi plan. No Kimi Plan route, so logged only; date unknown -> record "undated, observed 2026-12-26".
- OpenAI, Meta, Tencent, xAI: none. Xiaomi, Z.AI: not reached (JS shell) -> recorded as not reached, not as no change.
- O130 SemiAnalysis re-read 2026-12-26T23:45:56Z, sha256 b3a07ebe...74f0: no change; no models added; no new article.

## From lane x4-claude56 (verified 2026-12-27 ~00:05Z; manifests 31/19/8/5 rows, every hash OK)
- No Claude 5.6 cell admitted (0 eligible reports on Pro / Max 5x / Max 20x for Opus 5.6 or Sonnet 5.6). Cause: launch 2026-12-21, so every reading falls inside the holiday promotion. The search is logged (search-log-entry.json): the four O222 stages ran, so O224 is met. Decision: Opus 5.6 and Sonnet 5.6 rows take E371's fallback (no Plan route of their own beyond what E371 states). Re-run after 2027-01-03.
- Typed records to add in WBS 4.2 (data/plan_cost_routes.json partitionSplits, meterFamily "Claude"):
  1. 2026-12-21 type "limit", direction "benign", holiday promotion: usage counts half toward five-hour and weekly limits until 2027-01-03 16:00 PT. Source: support.claude.com article 19096155, archived stage4/archive/anthropic-holiday-promo-fresh.html, sha256 55c4e7cb… Splits the Claude partition (O83). Flags the Claude routes (O79/O113). Benign, so it never widens a hull (O196).
  2. 2026-12-21 type "reset": banked one-off reset, usable to 2026-12-24. Under O156, a reading across it counts and carries the across-resets flag.
  3. 2026-12-21 type "availability": Opus 5.6 and Sonnet 5.6 on all paid plans (O105, flag only). This is the same record as the Anthropic item above.
- SUPERSEDED (PLAN.md revision 10+, WBS 4.3): check_change_records takes the earliest applicable record (plan_admission.py:196-200), so the SemiAnalysis routes keep changeDetectedOn 2026-09-28 and blockingChangeOn 2026-10-09 (Pro) / 2026-10-07 (Max 5x, Max 20x); the Wokey routes are not controlled and carry no derived flag. A red test pins this; do not set 2026-12-21 on them.
