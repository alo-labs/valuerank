# Stage 4: HyperResearch 0.13.3 (profile full, 16 steps) — OpenAI redo (2026-12-17)

Vault `/Users/shafqat/projects/valuerank-ember11/e3-openai/hr-vault`, tag `openai-plan-allowance-cd800c`, profile full. This session has no Skill/Agent tool and `claude -p` is not usable here (HTTP 401, expired OAuth; not re-authenticated, no credential minted or read), so the 16-step pipeline was run **BY HAND**, one role after another sequentially, reading each step's SKILL.md fresh from the hr-venv package skills directory (the Tencent/Meta lane route). **Browser-fetcher role SKIPPED (no real browser)** per instruction; escalation queue held 0 items (`hyperresearch escalation list` verified). `hyperresearch run verify` **PASSED** and `run finish` returned `passed/done` (saved as `run-verify.json`, `run-report.json`); final report (2,648 words, structured, 79 wikilink citations) copied to `final_report.md`, run dir to `run/`, launch prompt to `prompt-hr.txt` with `hr-launch.log`.

**Two runs recorded.** (1) The run-2 light-tier by-hand run is preserved unchanged under `run-light/` (README, MANIFEST.tsv, ARCHIVE-NOTE.md, not-reached.tsv, archive/ — 22 rows, moved with `git mv`, commit e5abd3df). Its verdicts stand as the first Stage-4 pass. (2) This full-pipeline redo (tag `cd800c`) re-verifies independently with fresh fetches (timeout 120 on every fetch) plus byte-identical period-pinned imports. Stage 4 adds **no new admitted cell and no verdict change**; what it adds is a completed adversarial pipeline (steps 3–16) over fresh bodies, including first-hand fetches of the counter-evidence issues.

**Outcome line (Stage 4, full redo):** HyperResearch full tier, 16 steps by hand, run verify PASSED, run finish done. Qualifying reports found? **No** — no new eligible priced weekly/monthly report in reached venues; GPT-6.3 Astra Plus stays FAIL (1); both GPT-6.2 Plus passes stand.

## Method and volume

Headless fetches only (`hyperresearch fetch` + curl `--max-time 120`), no cookies/tokens/logins, no Cloudflare bypass. Wave 1+2 fetched the OpenAI primary set (launch post, release notes, shared-usage/Pro-tiers help, Codex pricing, API pricing + GPT-6.3 model page), AICD/Wokey trackers, GitHub issue searches ×8 with bodies for #67551/#67711/#67942/#68137/#68496/#68526, HN/Bluesky/OpenAI-Community venue APIs, X posts by ID (3 thsottiaux + SemiAnalysis), reset tracker, Qiita/V2EX (null). **61 vault notes** tagged `cd800c` (56 fetched + 5 period-pinned imports: SearchInformed Sol/Astra posts, AICD 2026-12-02 snapshot, IndividualPlus table, r/codex Pro posts). Step-8 gap-fill added #68494/#68466/#68483 bodies and Arctic retries. **62 raw pages archived** in `archive/` with `MANIFEST.tsv` (canonical columns url, fetched_utc, sha256, bytes, file, http_status; final_report row included) plus 4 imported sources hashed in the stage-1 manifest; unreachable items in `not-reached.tsv`; queries in `queries.md`. Honest volume note: the full profile's 55–80 source target is met in vault notes (61) but relied raw pages are 62 incl. API corpora — this is a bounded 24-cell question, and coverage gaps are declared in `run/temp/coverage-gaps.md`, not padded. `hyperresearch research` returns NO_SEARCH under crawl4ai (no WebSearch tool in this lane); URLs came from stage-1..3 sweeps + fresh targeted API queries, disclosed in `run/temp/search-plan.md`.

## Tier / steps

Profile **full**: steps 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14.5, 15, 16 — all `done` in the run manifest (Step 1: full/structured/wikilink, collect modality). Roles executed sequentially by the orchestrator (fetchers, contradiction graph, loci analysts ×2, depth investigators ×4, cross-locus reconcile, source tensions ×4, corpus critic + gap-fill fetcher, evidence digest (30 claims), drafters ×3 angles, synthesizer two-pass, critics ×4, gap-fetch (0 fetch-worthy), patcher (1 confirm-applied), cite-checker (79 pairs extract: 0 dangling, 76 sampled judged supported by hand, 0 critical), polish (0 edits), readability (2 recs, 0 applied)). **Skip: browser-fetcher (step 2.8 drain) — no real browser; queue empty, nothing lost beyond the not-reached list.**

| Run | Tier/route | Verify | Archive |
|---|---|---|---|
| `run-light/` (run 2) | light, by hand (`claude -p` 401) | failed (expected: no final report) | 22 rows (18×200, 4×422) |
| this redo (`cd800c`) | full, by hand sequential | **PASSED** (`passed: true`) + finish `done` | 62 rows (58×200 fresh + 4×422 retries kept) + imports |

## Reached / not reached

Reached: launch/release-notes/shared-usage/Pro-tiers/help/pricing primaries in full; AICD 12-17 page (GPT-6.3 rows + GPT-6.2 rows stamped 20-days-old) and 12-02 snapshot (imported); GitHub searches/bodies above; HN, Bluesky, OA Community, V2EX, Qiita APIs; reset tracker; X-by-ID. Not reached: Arctic Shift subreddit full-text for 2026-12-11 onward (422 on wave + step-8 retries; one r/codex weekly retry returned 200 and was screened — no priced report; author pulls succeeded); reddit.com direct / X search / LINUX DO / Zhihu (login/403/Cloudflare — not attempted). Full log: `not-reached.tsv`. **Reddit 2026-12-11..17 full-text remains a stated gap, not a "none found".**

## Part A table (terms, never measurements)

**Typed changes since 2026-11-26 (all plans unless model-scoped):** (1) **2026-12-11 limit+availability, GPT-6.3 Astra only:** launched with "3X usage on paid plans compared to prior Astra models" (primary X wording `archive/x-thsottiaux-2131473806346813510.json`; launch post `archive/oa-introducing-gpt63-astra.html`); "The 3X is permanent" (2026-12-13). Proposed limit factor 3.0 vs 6.2 Astra (model-scoped) + availability. Pro arm contested — see Part B counter-evidence. (2) **2026-12-14 metering, all plans:** Chat+Work merged, allowance "shared across ChatGPT and Codex … measured in tokens" (help 20001625, no sizes); Plus five-hour+weekly, Pro weekly-only. Metering-only, no split. (3) **2026-12-12 reset (proposed):** "Reset landed" (X) + tracker all-reset; verdict-neutral (build check in run-light Part D). No other limit/price/availability change found. Denominators: GPT-6.3 API $8/$0.40/$40 per 1M; API pricing page for earlier models.

## Part B table (end-user reports; window 2026-11-17..2026-12-17)

| # | Observer / venue | Date | Cell | Figures | Eligibility |
|---|---|---|---|---|---|
| B1 | AI Coding Daily | 2026-11-27 | 6.2 Sol × Plus, weekly | $2.61/$4.12/$5.78 at 5/8/10% → hull $47.45–60.84 | **Eligible (pair leg A)** |
| B2 | SearchInformed (FinalEditor5344) | 2026-11-26..27 | 6.2 Sol × Plus, weekly | ~$53 (whiskers $48–60), 135 tasks | **Eligible (pair leg B)** — concordance 0.80 PASS (hull) |
| B3 | AI Coding Daily | 2026-11-27 | 6.2 Astra × Plus, weekly | $7.26/$13.07 at 20/35% → hull $35.41–37.88 | **Eligible (pair leg A)** |
| B4 | SearchInformed | 2026-11-28..29 | 6.2 Astra × Plus, weekly | ~$39 (whiskers $35–43), 63 tasks | **Eligible (pair leg B)** — concordance 0.94 PASS (hull) |
| B5 | AI Coding Daily | 2026-12-12 | 6.3 Astra × Plus, weekly | 4/6/12% → $5.98/$7.82/$15.88 → hull $120.31–170.86 | **Eligible, single observer** |
| B6 | IndividualPlus2011 | 2026-12-12 | 6.3 × Plus | 5h $17.80; week $106.80 = 5h×6, no windowStart | Not admitted (derived/O194; 5h stays 5h) |
| B7 | scottconverse #67711 | 2026-12-13 | 6.3 × Plus, weekly | 60,160,028 tokens; 29%→54% (25 pts); window stated | Candidate only (unpriced ledger + anomaly); arith ~$103–112/wk would concord 1.08 |
| B8 | #67942 two-account test | 2026-12-14 | 6.3 vs 6.2 × Pro | 1.06× per-token (3.40M vs 3.21M/pt) | Counter-evidence only (credit weights, not API $) |
| B9 | stofancy #68526 | Dec 12/13/15 | 6.3 × Pro 100 | Fitted ~28,158 units/100% wk | Excluded (fitted; observer disclaims balance) |
| B10 | r/codex + GH #68494/#68466/#68483/#67551/#68137/#68496 | Dec 12–16 | Pro/Plus 6.3 | % trajectories, 5h, mixed, capacity | Ineligible (per-leg reasons in final_report §4) |

## Per-cell verdicts (unchanged from Stages 1–3 + light run; full redo adds no admitted reading)

| Model | Plus | Pro 100 | Pro 200 | Pro 500 |
|---|---|---|---|---|
| GPT-6 Luna | FAIL (0) | FAIL (0) | FAIL (0) | FAIL (0) |
| GPT-6.1 Terra | FAIL (0), 5h only | FAIL (0) | FAIL (0) | FAIL (0) |
| GPT-6.1 Sol | FAIL (0) in window | FAIL (0) | FAIL (0) | FAIL (0) |
| GPT-6.2 Sol | **PASS** (0.80) | FAIL (0) | FAIL (0) | FAIL (0) |
| GPT-6.2 Astra | **PASS** (0.94) | FAIL (0) | FAIL (0) | FAIL (0) |
| GPT-6.3 Astra | FAIL (1) | FAIL (0) | FAIL (0) | FAIL (0) |

Monthly [arith]: Sol pair ~$234/mo (11.7×), Astra pair ~$161/mo (8.0×), GPT-6.3 single hull $522–742/mo if ever paired.

## What stage 4 (full redo) added

(1) A completed 16-step HyperResearch run through `run verify` PASSED + `run finish` done, superseding the light run's expected verify failure (light run preserved in `run-light/`). (2) Fresh byte-exact re-verification of all primaries and fresh bodies for counter-evidence #67942/#68526 (previously search-result snippets) + gap bodies #68494/#68466/#68483 — verdicts unchanged, evidence now first-hand. (3) Adversarial Pro hunts (Pro 500/200/dollars searches) confirming zero priced Pro reports in reached venues. (4) Explicit eligibility-leg adjudication table for every GPT-6.3 candidate (steelman draft B in run/temp). (5) Encoding-sensitivity disclosure (hull vs tight bounds; GPT-6.3 FAIL invariant, 6.2 passes hull-dependent — flagged for E4).

**Qualifying reports found? No** (no new concordant pair; verdicts inherited from Stages 1–3 + light run unchanged).

Outcome: HyperResearch full tier, 16 steps by hand, run verify PASSED and run finish status done; browser-fetcher skipped (no real browser). `claude -p` 401 route not retried; no re-authentication attempted.
