# Stage 4: HyperResearch 0.13.3 (profile full) — Meta Muse Code allowances (2026-12-17)

Vault `/Users/shafqat/projects/valuerank-ember11/e3-meta/hr-vault`, tag `muse-ember-allowance-8ed42b`, profile full. This session has no Skill/Agent tool and `claude -p` is not usable here (401 in run 2; not re-authenticated), so the 16-step pipeline was run BY HAND, one role after another, reading each step's SKILL.md fresh from the hr-venv package skills directory (the Tencent lane route). **Browser-fetcher role SKIPPED (no real browser)**; escalation queue held 0 items. `hyperresearch run verify` PASSED and `run finish` returned `passed/done` (saved as `run-verify.json`, `run-report.json`); final report (2,728 words, structured, 66 wikilink citations) copied to `final_report.md`, run dir to `run/`. Steps 1–2 and the 10 original vault notes + 5 raw archives were kept from runs 1–2 and not refetched; step-8 gap-fill added PR172/PR84 fetches and imported plans.md + owner note from the Stage 1/reports archives (see below).

## Method and volume

Headless fetches only (`hyperresearch fetch` + curl/import from byte-identical Stage 1 archives), no cookies/tokens/logins, no Cloudflare bypass. The vault holds 14 source notes: the 10 kept from runs 1–2 (Meta subscriptions/pricing/Ember docs, two blogs, changelog, configuration, three trackers) plus `172` and `84` (slopsubs PR bodies fetched in run 3) and `slopsubs-plans` + `owner-muse-power-value-2026-12-17` (imported from `stage1/archive/gh-slopsubs-plans-md.txt` and `reports/archive/owner-muse-power-value-2026-12-17.md` with frontmatter added; the raw `plans.md` URL fetch stalls in crawl4ai, so the archived copy was imported instead of refetching a moving target). **5 raw pages archived** in `archive/` from runs 1–2 (product page, changelog, configuration, 2 Arctic Shift pulls) with `MANIFEST.tsv`; the 4 gap-fill notes are in `notes/` and hashed in the rebuilt manifest. Unreachable items in `not-reached.tsv`. Honest volume note: the full profile's 55–80 source target was not met by padding — this is a thin single-family corpus (14 notes); coverage gaps are declared in `run/temp/coverage-matrix.md` and `run/comparisons.md`, not hidden. Non-HyperResearch search: `hyperresearch research` returns `NO_SEARCH` under crawl4ai ("Use your agent's built-in search, then pipe URLs into fetch"); the Pi lane has no WebSearch tool, so URLs came from the Stage 1–3 API sweeps, disclosed here and in `run/temp/search-plan.md`.

## Tier / steps

Profile **full**: steps 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14.5, 15, 16 — all `done` in the run manifest (Step 1: full/structured/wikilink, collect modality). Roles executed sequentially by the orchestrator (fetchers, loci analysts ×2, depth investigators ×6, corpus critic, drafters ×3, synthesizer, critics ×4, patcher (1 applied: x52/12 reconciliation), cite-checker (64 sampled pairs judged supported, 0 dangling), polish, readability). **Skip: browser-fetcher (step 2.8 drain) — no real browser; queue empty, nothing lost beyond the not-reached list.**

## Reached / not reached

Reached: Meta docs (subscriptions with video-creation wording, pricing-rate-limits, Ember, changelog Dec 8/16, configuration), product page fees $5/$15/$50/$200, blogs, trackers, slopsubs PR84/PR172/plans.md, owner note, Arctic Shift r/MetaAI (25 posts) + r/singularity (1 post). Not reached: Arctic Shift 422 for LocalLLaMA/MuseAgent/singularity-muse-code/MetaAI-ember; reddit.com JSON 403; DuckDuckGo bot challenge; X/Threads login walls; PullPush 403; raw plans.md via crawl4ai (stalls; archived copy imported). Full log: `not-reached.tsv`. **Reddit 2026-12-13..17 remains a stated gap, not a "none found".**

## Part A table (terms, never measurements)

**Muse Code tiers:** Everyday $5/month (10–50 prompts per 5 hours), High $15 (5× Everyday), Power $50 (20×), Maximum $200 (80×); five-hour and weekly allowances both apply separately from monthly billing; shared allowance covers coding, image generation, video creation (added between 2026-12-12 and 2026-12-17 snapshots), and 3D asset creation. **API denominators:** Ember 1.1 $0.002 cached / $0.07 input / $0.35 output per 1M (no long-context premium); Ember 1.0 $0.004/$0.10/$0.50 up to 200K, $0.012/$0.30/$1.50 over.

**Typed changes since 2026-11-26:** (1) metering-scope wording — "video creation" added to the shared-allowance sentence (first seen 2026-12-17 snapshot; no size/window/date stated; candidate metering-only or bundled, owner classifies). No fee or limit-size change found; Dec 8/16 changelog sections announce no limit/price/metering change. Ember 1.1 Muse Code availability (2026-12-07 blog) already recorded (2026-12-12 record A9); API free week Dec 8–15 closed, API-only.

## Part B table (end-user reports)

| Observer | Date | Cell | Figures | Eligibility |
|---|---|---|---|---|
| NavHur/slopsubs A1 | 2026-12-08 | Ember 1.1 × Everyday, weekly | 35%→63% (28 pts), 150.8M cached + 7.9M fresh in, 2.68M out = $1.79 → $6.40/wk ($6.18–6.64), $27.74/mo, 5.55× | Counted, single observer — not a pair |
| NavHur/slopsubs A2 | 2026-11-16 | Ember 1.0 × Everyday, 5-hour | 10 runs used 3% of window → $1.35/5h ($1.16–1.62) | Counted five-hour only; never converted |
| ValueRank owner O234 | 2026-12-16..17 | Ember 1.1 × Power, weekly | 5 readings overlap $126–139/wk → $546–602/mo, 10.92–12.05× | **Admitted pair by O234 standing** |
| HN sieve, devtoday #1301, masc PR54694, Reddit Dec 12–18 | Dec 2026 | various | qualitative / pooled / zero-movement / referral spam | Ineligible (see reports.json rejected) |

## Per-cell verdicts (unchanged from Stages 1–3; Stage 4 adds no admitted reading)

| Model | Plan (fee) | Verdict |
|---|---|---|
| Ember 1.1 | Everyday ($5) | No pair. A1 single observer. |
| Ember 1.1 | High ($15) | No reports. |
| Ember 1.1 | Power ($50) | **Admitted pair (owner, O234).** Already routed. |
| Ember 1.1 | Maximum ($200) | No reports. O232 scaling deferred. |
| Ember 1.0 | Everyday ($5) | No weekly pair. A2 five-hour only. |
| Ember 1.0 | High / Power / Maximum | No reports. O233 on hold. |

Cross-check (labelled, never a pair): A1 $6.40/wk × 20 (Power multiple) = $128/wk, inside the owner bracket $126–139.

## What stage 4 added

(1) A completed 16-step HyperResearch run through `run verify` + `run finish` (passed), superseding run 2's partial record. (2) Independent re-verification that no second concordant observer exists in reached venues, with rejected candidates enumerated per eligibility leg. (3) Exact A1/A2/owner arithmetic re-derived from primary bodies fetched/imported into the vault in stage 4 itself. (4) The A1×20 cross-check against the owner bracket. (5) Confirmation of fees, changelog silence, and the video-creation wording diff against Nov 26/Dec 2/Dec 12 snapshots.

**Qualifying reports found? No** (no new concordant pair; verdicts inherited from Stages 1–3 unchanged).

Outcome: HyperResearch full tier, 16 steps by hand, run verify PASSED and run finish status done; browser-fetcher skipped (no real browser). Run 2's `claude -p` 401 route was not retried and no re-authentication was attempted.
