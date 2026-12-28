# Silver Bullet Deep Research — Kimi K3.1 Pro plan allowances (stage 3, deep mode)

## Report Metadata
- Workflow: WF-SILVER-DEEP-RESEARCH (FS-SILVER_DEEP_RESEARCH), mode deep, research_type default.
- Question: Kimi K3.1 Pro allowances on every Kimi plan in window 2026-11-27..2026-12-27, plus Part A terms since 2026-12-17 including the weekly-quota removal.
- Retrieval: curl fallback (search-cli not installed); archives in stage1/stage2 of the lane folder.

Window for reports: 2026-11-27..2026-12-27. Five-hour figures never convert (O80/O82); weekly→monthly ×52/12; concordant iff largest lower ≤ 1.20 × smallest upper (O86); efforts pool (O87); reset-spanning excluded (O112); post-change readings sit in a new partition (O83/O84).

## Executive summary
No (plan) cell has any eligible in-window end-user report, so no cell passes admission. Kimi removed the weekly quota for both legacy and new plans [1]; only the rolling 5-hour window applies beside the shared monthly pool [2][7]. A 2026-12-13 archived snapshot still shows the legacy weekly quota [5][6], bracketing the legacy removal to 2026-12-13..2026-12-26 (first observed 2026-12-26). Tier names were renamed with pricing unchanged [3]. K3.1 Pro access starts at legacy Moderato / new Plus [4][9].

## 1. Plan terms
- "The weekly quota limit is removed for both legacy and new plans" [1]; "Only the rolling 5-hour rate window applies" [2].
- "Kimi membership tiers have been renamed, with pricing unchanged." [3]
- "K3.1 Pro and K3 access Moderato and above Plus and above" [4]; "K3.1 Pro : available on Plus / Moderato and above;" [9].
- "Kimi Code has a rolling 5-hour usage limit and no weekly limit." [7]; "Weekly usage limit Does not apply" [8].
- 2026-12-13 snapshot: "Existing subscribers on legacy plans are not affected:" [5]; "Weekly rate window Yes No" [6].
- Stale catalogue line: "reached your weekly (7-day) usage limit" [10] — against the normative pages, recorded as stale.

## 2. End-user reports in window
No dated in-window reading ties a Kimi plan meter to API-priced dollars or tokens for K3.1 Pro on one named tier in reached venues (HN Algolia, Bluesky, GitHub MoonshotAI, Bing, V2EX, Bilibili visible text). Reached candidates screened out: HN resale marketing ("triple the included usage you pay for" — a gateway's claim, not a plan measurement); GitHub kimi-code #6318 (access bug: "Your current subscription does not have access to Kimi Code" — no meter fraction valued at API prices). All 27 registry Kimi reports are dated 2026-10-23..25: outside the window and in the pre-removal partition, weekly-meter ones measuring a removed meter.

## 3. Timing and partition constraint (structural)
The weekly removal splits every Kimi plan's partition (O84). Readings before it (including all registry reports) do not count after it. Readings inside the window but before the (undated, bracketed) change cannot be placed in the new partition from their own text unless dated after the change — and none was found in any case. The search therefore finds 0 eligible reports in the new partition this window.

## 4. Per-cell verdicts
Every K3.1 Pro cell — legacy Moderato, Allegretto, Allegro, Vivace; new Plus, Pro, Max, Ultra: 0 eligible in-window reports (O86 n/a). Below-threshold tiers (legacy Andante, new Go) have no K3.1 Pro Kimi Code cell.

## Introduction
This report answers one question for the December ValueRank refresh: what do end users measurably get, at API list prices, for Kimi K3.1 Pro on each Kimi membership plan, and did Kimi change any limit, price, metering, credit or availability term since 2026-12-17? It is stage 3 (Silver Bullet Deep Research, deep mode) of a four-stage search; stages 1–2 archives are the retrieval base and every quote was checked as an exact substring of its archived copy (12 of 12 after two wording corrections to match the archived bytes).

## Methodology
Mode `deep`, research type `default`, through packaging with critique cycles (`critique.md`). search-cli was not installed, so retrieval fell back to curl against public endpoints (Kimi docs, Wayback, HN Algolia, Bluesky, GitHub API), recorded in `run_manifest.json`. Claims were verified with the skill's `verify_claim_support.py` run from its scripts directory (log in `validation/`).

## Main Analysis
See sections 1–4 above: current terms and the bracketed weekly removal, in-window candidates and their screens, the partition constraint, and per-cell verdicts.

## Synthesis
Provider pages agree: one meter family (rolling 5-hour window + shared monthly pool), no weekly limit, prices stated unchanged under renamed tiers. End-user measurement in the window is confined to a resale claim and support bugs, so no cell can be measured this window; the question reopens for post-removal readings with archived copies.

## Limitations
Reddit (Arctic Shift down), LINUX DO and Zhihu (403) and X (shell) were unreachable in stages 1–3. A priced in-window reading on those venues would not have been seen. Membership pricing pages are JS shells in plain fetch, so plan prices were not re-read this run (provider states "pricing unchanged").

## Recommendations
Admit no Kimi cell from this search. Record the weekly removal as one typed limit record (all Kimi plans, both legacy and new; date = first-seen 2026-12-26, bracket documented) splitting every Kimi partition (O84). Task stage 4 with a final fresh sweep and a re-read of the membership page.

## Bibliography
[1] Kimi Code docs, Membership Benefits (weekly removed for both) — https://www.kimi.com/code/docs/en/kimi-code/membership.html
[2] Kimi Code docs, Membership Benefits (5-hour only) — https://www.kimi.com/code/docs/en/kimi-code/membership.html
[3] Kimi Code docs, Membership Benefits (renamed, pricing unchanged) — https://www.kimi.com/code/docs/en/kimi-code/membership.html
[4] Kimi Code docs, Membership Benefits (K3.1 Pro thresholds) — https://www.kimi.com/code/docs/en/kimi-code/membership.html
[5] Wayback snapshot 2026-12-13, legacy unaffected — https://web.archive.org/web/20261213095323id_/https://www.kimi.com/code/docs/en/kimi-code/membership.html
[6] Wayback snapshot 2026-12-13, weekly Yes/No table — https://web.archive.org/web/20261213095323id_/https://www.kimi.com/code/docs/en/kimi-code/membership.html
[7] Kimi help, Membership Credit Updates (5-hour, no weekly) — https://www.kimi.com/en/help/membership/membership-update-rules
[8] Kimi help, limits table (weekly does not apply) — https://www.kimi.com/en/help/membership/membership-update-rules
[9] Kimi Code docs, What's New (K3.1 Pro access) — https://www.kimi.com/code/docs/en/kimi-code/whats-new.html
[10] Kimi Code docs, Error Reference (stale weekly 429 line) — https://www.kimi.com/code/docs/en/kimi-code/error-reference.html
