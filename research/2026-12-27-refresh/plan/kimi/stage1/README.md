# Stage 1: plain web search + Part A freshness — Kimi K3.1 Pro (2026-12-27)

Brief: WBS 4.1 owed four-stage plan-allowance search for Kimi K3.1 Pro (efforts pool, O87) x every Kimi plan. Window **2026-11-27..2026-12-27** (readings after 2026-12-27 queued, none used). Plain web search tool was not available in this session; curl/Algolia/Bluesky/GitHub/Bing direct fetches stand in for it and every query is in `queries.md` (same substitution as the template lanes).

## Part A — the weekly-quota-removal change, dated by bracket

Current membership page (`kimi-code-membership.html`, byte-identical to the freshness read of 2026-12-26, SHA-256 05cfc37e…):
- "📢 Quota updates for legacy and new plans / 1. Weekly quota limit removed for legacy plans … We have decided to remove the weekly quota limit for legacy plans." / "2. Ongoing improvements … we increased quota on both legacy and new plans, providing several times the token quota of models such as K2.8 and K3.1 Pro" (that increase is the K3.2 Flash quota).
- "Quota and Limits: The weekly quota limit is removed for both legacy and new plans. Only the rolling 5-hour rate window applies … All members share the Kimi membership monthly total quota …"

Wayback bracket (membership page snapshots, gzip-decoded, archived):
- 2026-12-13 snapshot (`wayback-membership-2026-12-13-dec.html`): "For new members, the weekly quota limit is removed … Existing subscribers on legacy plans are not affected" and table row "Weekly rate window | Yes | No"; Quota section: "Existing members on legacy plans: rules are unchanged — quota refreshes automatically every 7 days".
- Current page: weekly row gone from the table, quota section applies removal "for both legacy and new plans".
=> The legacy-weekly removal took effect **after 2026-12-13 and on/before 2026-12-26** (first observed 2026-12-26). No dated announcement found: What's New (freshness + this run, byte-identical) dates only K3.2 Flash (2026-12-21) and feature releases (12-10/12-23) after 2026-12-17, with no quota entry. Recorded as **"undated on page, bracketed 2026-12-13..2026-12-26, observed 2026-12-26"**; typed date proposal 2026-12-26 first-seen (E375/E365 style) in reports.json.

Other Part A facts (fresh re-reads 2026-12-27, byte-identical to freshness where comparable):
- "Kimi membership tiers have been renamed, with pricing unchanged." No price change found since 2026-12-17; membership pricing pages (global + CN) are JS shells in plain fetch (visible text ~30 chars) — prices not re-read this run; rename is a label change, no typed price record.
- Help page (`kimi-help-membership-update-en.html`): "Kimi Code has a rolling 5-hour usage limit and no weekly limit"; table "Weekly usage limit | Does not apply"; monthly credit pool shared, refreshes monthly on subscription cycle, no rollover. Undated on page. This states the meter family: 5-hour window + monthly pool (shared credit pool across Kimi features).
- Extra Usage (pay-as-you-go top-up near API pricing) unchanged in text; it is not a subscription allowance.
- K3.1 Pro access: table "K3.1 Pro and K3 access | Moderato and above | Plus and above"; What's New 2026-10-23: "K3.1 Pro: available on Plus / Moderato and above; Pro / Allegretto and above unlock up to 1M context." Kimi Code availability: legacy Andante+, new Plus+. So below-threshold tiers (legacy Andante; new Go) have no K3.1 Pro Kimi Code cell.
- API denominators unchanged on the evidence reached: October lane used $2.00 input / $0.20 cached / $10.00 output per 1M; the pricing-docs SPA fetched this run lists K3.1 Pro but its price table did not extract as text — no price change is asserted from it. No in-window report needs repricing (none eligible).

## Part B — end-user reports found in window

0 eligible. Reached candidates, all screened out:
- HN comment 50840650 (2026-12-10, valliveeti): resale gateway marketing ("triple the included usage"), not a meter-tied end-user measurement on a named Kimi plan. Ineligible.
- GitHub MoonshotAI window items (quota code fixes, 403-classification, an international-Pro rejection bug): developer fixes, no meter-tied dollars/tokens for one named model on one named tier. Ineligible.
- Generic GitHub quota-tool searches: tooling noise, no measurement.
- Bing/V2EX/Bilibili visible text: no metered measurement.
Unreached: Arctic Shift 500/301 (4 queries), LINUX DO 403, Zhihu 403, X shell, reddit.com shell. See not-reached.tsv + queries.md.

## Existing registry reports re-test (data/plan_reports.json, 27 Kimi reports, all 2026-10-23..25)

All 27 are dated 2026-10-23..2026-10-25: outside the 2026-11-27..2026-12-27 window, AND before the weekly-removal partition (bracket above; legacy weekly still present in the 2026-12-13 snapshot for legacy plans, and the Oct reports' "7d = 5 x 5h" weekly meter no longer exists). Weekly-unit reports (fcten week, astralyn week, kojimako weeks) measure a meter that has been removed — they do not count after the change (O84). 5h/month reports are in the old partition too (a reading after a registered limit change sits in a new partition, O83/O84). E.g. kojimako-allegro-5h-1025 ($33.5/5h, 2026-10-25, derived): pre-window + pre-partition; not counted. No existing report is eligible in this lane; none is deleted or edited here (data/ is not owned).
