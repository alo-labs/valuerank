# Stage 4: HyperResearch 0.13.3 (profile full) — Anthropic Fable 5.2 / Haiku 5.5 plan allowances (2026-12-27)

Vault `stage4/hr-vault` (inside the owned lane folder), tag `plan-allowance-anthropic-fable-haiku-334a6a`, profile full. This session has no Skill/Agent tool and `claude -p` is not a route for this lane, so the 16-step pipeline was run BY HAND, one role after another, reading each step's SKILL.md fresh from the hr-venv package skills directory (the templates' route). **Browser-fetcher role SKIPPED (no real browser)** per instructions; escalation queue held 0 items. `hyperresearch run verify` PASSED (14/14 checks) and `run finish` returned status done (saved as `run-verify.json`, `run-report.json`); final report (2,046 words, structured, 37 wikilink citations, 0 dangling) copied to `final_report.md`, run dir to `run/`. Stage-1/2 primary evidence was imported byte-identical into the vault rather than refetching moving targets; the stage-4 evidence itself was fetched fresh (3 HN queries + 1 Bluesky query + 1 Fable-on-plan re-read, `timeout 120` on every fetch). Launch prompt saved as `prompt-hr.txt`.

## Method and volume

Headless fetches only (direct HTTP + venue APIs), no cookies/tokens/logins, no Cloudflare bypass. The vault holds 14 notes tagged with this run: 10 imported evidence notes (claude.com pricing, API pricing, Fable-on-plan article, Holiday 2026 promotion article, GitHub #114796/#119769/#119320/#114399, Bluesky orwamahmoud, Wokey cross-check) plus 3 fresh-sweep notes and the final report. **Raw pages archived** in `archive/` (10 imports + 5 fresh) plus 14 vault notes in `notes/`, the final report and the run artifacts, all hashed in `MANIFEST.tsv` (58 distinct rows after the Verifier-L1 dedupe of 13 duplicated vault-note rows; 71 before); unreachable items in `not-reached.tsv`; queries in `queries.md`. Honest volume note: the full profile's 55–80 source target was **not met by padding** — the cardinality rule caps primary fetches at 15 (10 imports + 5 fresh) and this is a thin corpus; coverage gaps are declared in `run/temp/coverage-gaps.md`, not hidden. Non-HyperResearch search: `hyperresearch research` returns `NO_SEARCH` under the builtin provider ("Use your agent's built-in search, then pipe URLs into fetch"); this Pi lane has no WebSearch tool, so URLs came from the stage-1–3 API sweeps plus the fresh stage-4 sweep, disclosed in `run/temp/search-plan.md`.

Two pipeline repairs were needed and are recorded here rather than hidden: the first `run verify` failed quote-integrity on one verbatim pricing-page span (the vault note paraphrased it), corrected by quoting the span verbatim in the note and re-syncing — verify then PASSED 14/14; and the first `levers render` call missed its required vault_tag argument, supplied on retry. The `levers render` step was run, as verify requires the shims.

## Tier / steps

Profile **full**: steps 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14.5, 15, 16 — all `done` in the run manifest (Step 1: full/structured/wikilink, collect modality). Roles executed sequentially by the orchestrator (fetchers, contradiction graph, loci analysts ×3, depth investigators, corpus critic, drafters ×3 roles, synthesizer, critics ×4, patcher (no patches needed), cite-checker (37 pairs judged supported by hand, 0 dangling), polish, readability). **Skip: browser-fetcher (step 2.8 drain) — no real browser; queue empty, nothing lost beyond the not-reached list.**

## Reached / not reached

Reached: claude.com pricing (Pro $20/Fable credits, Max 5x $100, Ultra $200/10x, Team/Enterprise rows), API pricing denominators, Fable-on-plan article (fresh re-read, terms unchanged), Holiday 2026 promotion article, GitHub #114796/#119769/#119320/#114399 bodies, Bluesky orwamahmoud note, Wokey terms text; fresh HN (0 priced hits) and Bluesky (0 posts) sweeps. Not reached: Arctic Shift r/ClaudeAI retry (HTTP 301 loop — same wall as stages 1–2); X search / reddit.com direct (login walls, not attempted); LINUX DO (HTTP 403, stage 1). Full log: `not-reached.tsv`. **Reddit coverage gap remains a stated gap, not a "none found".**

## Part A table (terms, never measurements)

**Fees and naming:** Pro $20/month; Max 5x $100/month (named Claude Max; 5x Pro usage every 5 hours and every week); Max 20x $200/month (named Claude Ultra; no 5-hour limit for verified accounts; 10x Pro usage every week; $200/month API credits) [[plans-pricing-claude-by-anthropic]]. **Fable availability:** included up to 50% of weekly limits on Max/Ultra/premium seats; on Pro and standard seats Fable runs on usage credits only — no included allowance [[claude-fable-models-on-your-plan]]. Haiku 5.5 is listed included on Free/Pro/Max/Ultra with no numeric allowance [[plans-pricing-claude-by-anthropic]]. **API denominators (per MTok):** Fable 5.2 input $8 / output $40 (5m write $10; 1h write $16; read $0.20); Haiku 5.5 input $0.10 (≤100k) / $0.50 (>100k), output $0.50 / $2.50 [[pricing-claude-platform-docs]] — identical to the 2026-12-17 record. Team standard "more usage than Pro", premium "5x standard", no numeric seat allowance; Enterprise US$20/seat plus usage at API rates [[plans-pricing-claude-by-anthropic]].

**Freshness since 2026-12-17:** No Fable-5.2- or Haiku-5.5-specific limit, price, metering, credit or availability change. The plan-wide Dec-21 holiday terms (typed by the 5.6 lane) apply: (1) temporary 2x usage limits, 2026-12-21 11am PT to 2027-01-03 4pm PT, on Pro/Max/Ultra/Team/seat-Enterprise — favourable, temporary, partition-relevant [[holiday-2026-usage-promotion-claude-help-center]]; (2) one banked reset usable to 2026-12-24 23:59 PT for pre-Dec-21 accounts — reset-type; readings using it in-span are excluded [[holiday-2026-usage-promotion-claude-help-center]]. No price change (API or plan), no standing limit/metering change.

## Part B table (end-user reports)

| Observer | Date | Cell | Figures | Eligibility |
|---|---|---|---|---|
| Apprehensive_Sky5123 (Reddit fit, carried) | ends 2026-12-02 | Ultra / Fable 5.2 | $712/week (4-week fit) | In-window (partly), pre-split; discordant vs orwamahmoud |
| orwamahmoud (Bluesky) | 2026-12-13 | Ultra (provisional tier) / Fable 5.2 | $563.43 half-week → $1,049–$1,162 full-week equiv. | Provisional; pair discordant |
| Pawel Huryn (X chart, carried) | 2026-11-19/20 | Max 5x / Fable 5.2 | month $2,560–$2,900 whole-week | Pre-window; counted last window |
| GitHub #114796 | 2026-12-07 | Max (tier unstated) / Fable 98% + Haiku 2% | $81.86; 5-hour 100%, weekly 15%, Fable-weekly 28% | Excluded: T/M/5H |
| GitHub #119769 Fable column | 2026-12-19–22 | Ultra / mixed | Fable $125/$204/$155 in mixed total; reset used Dec 22 | Excluded: mixed + reset-spanning (O112) |
| GitHub #119320 / #114399 | 2026-12-18 / 12-05 | unstated / Ultra, Fable | 98–99% weekly in 48 min; 100% in a day | Unpriced; corroboration only |
| Fresh HN/Bluesky sweep | 2026-12-27 | all | 0 priced hits | No priced observer (Haiku: none in any stage) |

## Per-cell verdicts (unchanged from Stages 1–3; Stage 4 adds no admitted reading)

| # | Plan | Model | Verdict |
|---|---|---|---|
| 1 | Pro | Fable 5.2 | No included allowance (credits only); no Plan route |
| 2 | Max 5x | Fable 5.2 | 0 eligible in window (Huryn pre-window); no route change |
| 3 | Max 20x (Ultra) | Fable 5.2 | 2 in-window readings, **discordant** (1,049.09 > 854.40), one provisional → 0 admitting pairs |
| 4 | Pro | Haiku 5.5 | 0 eligible; no route change |
| 5 | Max 5x | Haiku 5.5 | 0 eligible; no route change |
| 6 | Max 20x (Ultra) | Haiku 5.5 | 0 eligible; no route change |
| 7 | Free | Haiku 5.5 (listed) | 0 priced reports; no Plan row |
| 8 | Team standard seat ($20) | Fable 5.2 (credits only), Haiku 5.5 | 0 priced reports; no Plan route (O224) |
| 9 | Team premium seat ($100) | Fable 5.2, Haiku 5.5 | 0 priced reports; no route change |
| 10 | Enterprise | both | Usage at API rates; no Plan basis |

## What stage 4 added

(1) A completed 16-step HyperResearch run through `run verify` + `run finish` (passed/done). (2) Independent re-verification that no admitting pair exists in reached venues, including a fresh HN/Bluesky sweep this run (0 priced hits; Arctic retry 301 loop). (3) The carried Ultra discordance and the post-split mixed-measurement tension recorded as tensions that do not affect any cell (both members ineligible on their own screens). (4) Freshness re-confirmed by fresh re-read: Fable-on-plan terms unchanged; no Fable/Haiku-specific standing change since 2026-12-17.

**Qualifying reports found? No** (no admitting pair in any cell; verdicts inherited from Stages 1–3 unchanged).

Outcome: HyperResearch full tier, 16 steps by hand, run verify PASSED and run finish status done; browser-fetcher skipped (no real browser). No `claude -p` used and no re-authentication attempted.

## Verifier-fix notes (2026-12-27)

- L2: the per-cell table above now uses the 10-row standard (Team standard seat and Team premium seat separate, as in `reports.json` cells and the root README). `final_report.md` and its vault/notes copies are hashed pipeline artifacts (run-verify passed on them) and were deliberately NOT edited: their table keeps one combined "Team standard / premium seats" row, which carries the same two verdicts ("0 priced reports"; Fable on standard seats credits-only).
- L1: `MANIFEST.tsv` now lists 58 distinct rows (13 duplicated vault-note rows removed; no file or hash changed).
