# Verification report — WBS 4.1 Kimi K3.1 Pro (E375/O222)

**Verdict: CONDITIONAL PASS.** The zero-admission verdict stands on the reached, archived evidence, and all 109 manifest hashes recompute. Do not let WBS 4.3 copy the proposed change record verbatim (H1), add the missing structured exclusion (M1), and strengthen the checker (M2). None of the objections changes any cell verdict on reached venues.

Brief, executor report, PLAN rev 50 (WBS 4.1, E375), and AGENTS.md O84/O86/O87/O112/O165/O222 read. Live spot-checks: 2 URLs (HN item matches archive; membership page fetched 200).

## Per-check results

### (1) Four stages in order, fed forward, hashes — **PASS**
- Manifest fetch instants run in order on 2026-12-27: stage1 07:48:08–07:50:26Z (37 rows) → stage2 07:50:39–07:50:53Z (10) → stage3 07:51:55Z (8) → stage4 07:52:01–07:53:30Z (54). Stage-4 `run-verify.json` passed=true (17 checks), `run-report.json` all 16 steps + 14.5 done, run `plan-allowance-kimi-eb57d3` shipped.
- Feeding is byte-level, not asserted: stage3's 8 archives are byte-identical copies of stage1/stage2 files (8/8 hash matches) and its evidence locators point at stage1/stage2 archives; stage4 imports stage1/2 pages byte-identical (its MANIFEST annotates each import) plus fresh HN/Bluesky sweeps and a fresh membership re-read (SHA `05cfc37e…`, identical to the freshness-lane capture of 2026-12-26T23:45:54Z).
- **Full recompute: 109/109 MANIFEST rows match SHA-256 and byte count** (37+10+8+54). Random 10 (seed 7: `stage2/hn2-2.json`, `stage1/bsky-0.json`, `stage3/kimi-code-whatsnew.html`, `stage4/run/critic-findings-depth.json`, `stage1/kimi-api-pricing-global.html`, `stage1/wayback-cdx-membership.json`, `stage4/run/temp/coverage-matrix.md`, `stage4/notes/kimi-membership-benefits-current.md`, `stage1/bing-kimi-k31pro-plan.html`, `stage2/gh-6597-cn-429.json`) all match. Every archive cited in `reports.json` matches: HN `f0a138fb…`, GH#6318 `a3437931…`, change-record source `05cfc37e…`, bracket `46d26c03…`.

### (2) Candidate verdicts follow the rules — **PASS** (with M1)
`reports.json`: `reports: []`, `admittedCells: []`, 10 cells each `kimi-k3-1-pro`, 0 in-window reports, O86 correctly n/a with no pair. Excluded items carry reasons consistent with the rules:
- HN 50840650 (2026-12-10, archive verified: "triple the included usage" Wideband resale marketing — no tier, meter, or API-priced measurement; provider/gateway marketing never counts).
- GH kimi-code #6318 (2026-12-13, 403 access bug, no meter-tied $ for one model/tier).
- Registry re-test: I recomputed `data/plan_reports.json` — exactly 27 Kimi reports, dated 2026-10-23 (4), 10-24 (16), 10-25 (7), all pre-window (2026-11-27..12-27) and pre-partition; e.g. `kojimako-allegro-5h-1025` ($33.5/5h, window 2026-10-25) correctly excluded under O84, weekly-unit reports measuring the removed meter. O112 (reset-spanning) is moot with no admitted reading; O87 pooling is by model id throughout.

### (3) Proposed change record typing/dates — **FAIL (formal)** / supported in substance (H1)
Substance is right and quote-verified against archives (stage3's 12 quotes are exact substrings after whitespace/tag normalisation, 12/12): current page "The weekly quota limit is removed for both legacy and new plans. Only the rolling 5-hour rate window applies…"; 2026-12-13 Wayback snapshot still has legacy weekly ("Existing subscribers on legacy plans are not affected:", "Weekly rate window Yes No", "every 7 days"). So legacy removal ∈ (2026-12-13, 2026-12-26], undated on page, first-seen 2026-12-26 — type `limit`, direction `benign` (both as E375 prescribes). Formal defects in H1 below.

### (4) `search-log-entry.json` shape — **PASS**
`searchedOn: 2026-12-27`, `targetedCells: true`, no `freshnessCheck` key (verified by parse), `providers: ["Kimi"]`, `models: ["Kimi K3.1 Pro"]`, 10 plans (legacy Andante/Moderato/Allegretto/Allegro/Vivace, new Go/Plus/Pro/Max/Ultra), four stages in O222 order with outcomes and record paths.

### (5) Lane checker — **PASS on exit 0; FAIL on strength** (M2)
`python3 -I research/2026-12-27-refresh/plan/kimi/check_deliverables.py` → exit 0, all 21 structural + 2 substantive PASS. The hash/existence/run-verify checks are real (mutation probes on a /tmp copy: corrupting a manifest SHA and corrupting `providers` both correctly exit 1). But the checker contains **zero** references to `plans`, `searchedOn`, or `changeRecords` — mutating plans to `["Kimi Plus only WRONG"]` + `searchedOn` to `2026-01-01`, or the change record's date/sourceSha256, still exits 0. Its `o86_ok` helper only tests lower≤upper, never the 1.20× concordance (vacuous here with zero eligible reports).

### (6) No edits outside the lane folder — **PASS**
`research/2026-12-27-refresh/plan/kimi/` is wholly untracked (`??`), `git diff --name-only | grep -i kimi` is empty, and `data/plan_reports.json` / `data/plan_cost_routes.json` show no modification. All other `M` files attribute to parallel lanes (e.g. the one-line `freshness/DECISIONS-PENDING.md` hunk is the Xiaomi/Z.AI browser re-read, not Kimi content); no hunk attributable to this lane touches a tracked file.

### (7) Unreachable venues + bounded zero — **PASS** (L1, L5)
`not-reached.tsv` files carry attempt instants (stage1: Arctic 500×2/301×2, LINUX DO 403×2, Zhihu 403, 404s; stage2 retries; stage4 Arctic retry 2026-12-27T07:52:07Z HTTP 500). The zero is explicitly venue-bounded: stage4 `final_report.md` §5 — "A priced post-removal reading on those venues… would have been missed; the zero verdict is bounded to reached venues" — echoed in stage4 README and `reports.json` notes.

## Objections

**H1 (High) — Change record is not machine-applicable as written.** `plans: ["Kimi legacy plans (Andante, …)", "Kimi new plans (Go, …)"]` are grouped strings; `plan_admission.applies()` requires exact plan-label membership, so this record would never split any report. `meterFamily: "Kimi membership credit pool (…)"` is not a key in `reportEligibilityProfile.meterFamilies` (only `Claude` exists) — `profile_records()` raises on an unknown family.
*Exact fix (in `reports.json`, mirrored in README):* make it provider-only like the existing Kimi 2026-10-24 split — `{provider:"Kimi", type:"limit", direction:"benign", date:"2026-12-26"}` with no `plans`/`meterFamily`, folding `dateBasis`/bracket into the `basis` text ("O84: splits every Kimi plan; undated on page, bracketed (2026-12-13, 2026-12-26], first-seen 2026-12-26; source sha 05cfc37e…, bracket sha 46d26c03…"). Alternatively register a short family key first and list exact canonical plan labels — but provider-only is the E375-intended shape.

**M1 (Medium) — GH #6597 missing from structured exclusions.** It is archived (`stage2/archive/gh-6597-cn-429.json`, sha `33e09125…`, created 2026-12-18) and reasoned in stage2 README/search-log prose (third-party client/API-key confusion; tried `kimi-for-coding`/`k3.1-pro-highspeed`/`kimi-k3`; no meter fraction at API prices), but absent from `reports.json.excludedCandidates`.
*Fix:* add an entry mirroring #6318 with that archive/date/reason; checker archive count then becomes 3.

**M2 (Medium) — Checker does not test what acceptance claims.** *Fix:* add assertions for `searchedOn=="2026-12-27"`, exact 10-plan set, `len(cells)==10`, change-record fields (`type/direction/date`, source+bracket SHA recomputed against `stage1/archive/…`), and a true O86 concordance check; rerun and keep exit 0.

**L1 (Low)** — `stage3/not-reached.tsv` has no instants (stage/venue/reason only). Fix: add an instant column citing the stage1/2 timestamps, or label it a summary pointing at those files.
**L2 (Low)** — "pricing unchanged" and the Go-tier no-cell rest on provider statement and the 2026-12-13 snapshot respectively (CN/global price pages are JS shells, disclosed). Already attributed honestly; 4.3 must keep that attribution in its basis text. Vivace's ladder position likewise has no explicit archive line (current page never names it) — including the cell is conservative and harmless.
**L3 (Low)** — The K3.2 Flash quota-increase sentence is read as Flash-only ("quota settings for K3.2 Flash… providing several times the token quota of models such as K3.1 Pro"). Text supports this; Orchestrator should confirm no separate typed record is owed for the non-cohort Flash change in 4.3's notes.
**L4 (Low)** — TDD red run and stage3 `validate_report` output are claimed but not archived in the lane (only `validation/verify_claim_support.json`, pass 10/10, is present). Fix opportunistically on next touch; not verdict-bearing.
**L5 (Low)** — Top-level README's verdict table doesn't itself carry the venue-bounded qualifier (it lives in stage4 §5). Fix: one sentence under Part B — "0 eligible in reached venues; Reddit/X/LINUX DO/Zhihu unreached (see Stages)."

**Deviation note (for WBS 6 decision list, not a lane defect):** PLAN §4.1 calls for real search tools and the headless `/hyperresearch` pipeline; the lane ran stage 1 by direct HTTP (no WebSearch tool) and stage 4 by hand (no `claude -p`, browser-fetcher skipped) — both brief-authorised and disclosed in every stage README and the search-log `unreachable` field. The Orchestrator should carry this degraded-conditions item into the decision list alongside the Anthropic one.

## Final verdict

**Conditional PASS.** Accept the lane's zero-admission verdicts and the bracketed weekly-removal finding; require H1 + M1 + M2 fixes (all in-lane, none verdict-changing) before WBS 4.3 consumes the deliverables.

<!-- tool calls: {"ctx_read": 6, "ctx_ls": 1, "read": 2, "bash": 21} -->
