# Stage 4: HyperResearch 0.13.3 (profile full) — Google Gemini 4 Neon/Carbon allowances (2026-12-17)

Vault `/Users/shafqat/projects/valuerank-ember11/e3-google/hr-vault`, tag `google-plan-allowances-575231`, profile full. Run 2 stopped with the headless pipeline unrun (`claude -p` 401; not re-authenticated, no credential minted or read). This resumed run finished Stage 4 BY HAND (Meta/Tencent route): the orchestrator executed the 16 steps sequentially, reading each step's SKILL.md fresh from the vault `.claude/skills/` directory, with `timeout 120` on every fetch/import operation. **Browser-fetcher role SKIPPED (no real browser)**; escalation queue held 0 items. `hyperresearch run verify` PASSED and `run finish` returned `passed/done` (saved as `run-verify.json`, `run-report.json`); final report (2,362 words, structured, 94 wikilink citations) copied to `final_report.md`, run dir to `run/`. The 12 vault notes fetched 2026-12-17 and the step-1 scaffold were kept and not refetched; step-8 gap-fill imported the primary measurement bodies already archived in stages 1-2 (#2199, #2280 comments, #2622, Huryn) plus the stage-4-archived #2086 comments and the 9to5 article, as vault notes (raw bytes unchanged in stage1/stage4 archives).

## Method and volume

Headless fetches only (kept crawl4ai notes + archive imports), no cookies/tokens/logins, no Cloudflare bypass. The vault holds 18 source notes: the 12 kept from run 2 (plans/models/FAQ docs, price page, two launch blogs, plan-change blog, Google AI plans page, AI Coding Daily, forum 206231/206181, Wokey) plus 6 gap-fill imports. **21 manifest rows** in `archive/MANIFEST.tsv` (canonical columns url, fetched_utc, sha256, bytes, file, http_status; the 12 hr-note duplicates from run 2 were replaced by the single `notes/` copies with identical hashes). Unreachable items in `not-reached.tsv`. Honest volume note: the full profile's 55-80 source target was not met by padding — this is a thin six-cell corpus (18 notes, ~15 relied pages); coverage gaps are declared in `run/temp/coverage-gaps.md` and `run/comparisons.md`, not hidden. Non-HyperResearch search: `hyperresearch research` returns `NO_SEARCH` under crawl4ai; URLs came from the Stage 1-3 sweeps, disclosed here and in `run/temp/search-plan.md`.

## Tier / steps

Profile **full**: steps 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14.5, 15, 16 — all `done` in the run manifest (Step 1: full/structured/wikilink, collect modality; decomposition expanded this run from the thin run-2 file). Roles executed sequentially by the orchestrator (fetchers/inventory, loci analysts x2, depth investigators x6, corpus critic, drafters x3, synthesizer, critics x4, patcher (1 applied: x52/12 discipline), cite-checker (88 sampled pairs judged supported, 0 dangling, 0 unsupported), polish, readability). **Skip: browser-fetcher (step 2.8 drain) — no real browser; queue empty, nothing lost beyond the not-reached list.**

## Reached / not reached

Reached: Google docs/pricing/blog (kept vault notes), AI Coding Daily, forum 206231/206181, Wokey, GitHub #2199/#2280/#2622/#2086 bodies (imports), Huryn X copy, 9to5 article. Not reached: Reddit Arctic Shift 422 (Neon sweeps, stages 1-2 stand); X login wall; Bluesky gave 11 posts with no reading (stage 2). Full log: `not-reached.tsv`. **Reddit remains a stated gap, not a "none found".**

## Part A table (terms, never measurements)

**Plans:** Google AI Pro $19.99, Ultra 5x $99.99, Ultra 20x $199.99; Ultra highest five-hour quota and weekly limits, paid Pro high five-hour quota until weekly limit; Carbon on paid Pro/Ultra/Enterprise shared quota, Neon on Ultra/paid Pro. **API denominators (Dec 2026):** Carbon $4.00/$20.00/$0.20, Neon $3.00/$15.00/$0.15 per 1M (in/out/caching).

**Typed changes since 2026-11-26:** (1) price 2026-12-01 Carbon $2/$10 -> $4/$20 (direction unclear for plans). (2) metering 2026-12-01 Carbon weight to 3x list, halved Carbon week per Wokey + #2199 dated measurement (adverse, factor 0.5 aggregator-stated, NOT announced). (3) reset 2026-12-01 reported global reset (06:19 UTC from freshness record). (4) availability 2026-11-30 Argon + 3.8 Flash leave personal Antigravity (Wokey gateway 2026-12-01 discrepancy carried; non-cohort ids). No plan-fee change found.

## Part B table (end-user reports)

| Observer | Date | Cell | Figures | Eligibility |
|---|---|---|---|---|
| AICD / Kevin13 / 12HCL | 2026-11-25..30 | Neon x Pro weekly | $115.8-161.1 / ~$120 / $114.94 per week | **Admitted trio (already routed); O86 pass** |
| Huryn (X) | 2026-11-20 | Neon x Ultra 5x monthly | ~$2,530-2,630/month | Counted, single observer |
| ferghost1 (#2086) | 2026-12-01 | Neon x Ultra 20x weekly | 4.37% for $13.36 ledger -> ~$306/wk ref | ANOM bug thread, 0 counted |
| banmaczk (#2199) | 2026-12-03 | Carbon x Pro 5h | Carbon Low $10.0-10.9/5h measured | Counted 5h only; weekly DER |
| qxjz12345 (#2622) + MIX threads | 2026-12-02..16 | Carbon x Ultra 20x | derived ~$1,050-1,140/wk equiv | ANOM/MIX/derived, 0 counted |

## Per-cell verdicts (unchanged from Stages 1-3; Stage 4 adds no admitted reading)

| Model | Plan | Verdict |
|---|---|---|
| Gemini 4 Neon | Google AI Pro | **PASS already admitted; no change** (shared-thread caveat carried). |
| Gemini 4 Neon | Google AI Ultra 5x | FAIL: 1 report. |
| Gemini 4 Neon | Google AI Ultra 20x | FAIL: 0 counted. |
| Gemini 4 Carbon | Google AI Pro | FAIL: 1 observer, five-hour only. |
| Gemini 4 Carbon | Google AI Ultra 5x | FAIL: 0 in window. |
| Gemini 4 Carbon | Google AI Ultra 20x | FAIL: 0 counted. |

## What stage 4 added

(1) A completed 16-step HyperResearch run through `run verify` + `run finish` (passed), superseding run 2's partial record. (2) Independent re-verification from vault bodies that no second concordant observer exists in reached venues, with rejected candidates enumerated per eligibility leg. (3) The Carbon weight-doubling upgraded from aggregator-only to measured-not-announced (Wokey + dated #2199), with the Argon date discrepancy (2026-11-30 scheduled vs 2026-12-01 gateway) carried openly. (4) Exact trio/5h arithmetic re-derived in the final report.

**Qualifying reports found? No** (no new concordant pair; verdicts inherited from Stages 1-3 unchanged).

Outcome: HyperResearch full tier, 16 steps by hand, run verify PASSED and run finish status done; browser-fetcher skipped (no real browser). Run 2's `claude -p` 401 route was not retried and no re-authentication was attempted.
