# E3 plan-allowance search, Meta lane (2026-12-17)

Provider slug `meta`. Owned folder `research/2026-12-17-ember-1-1-admission/plan/meta/`. Brief: `planning/ember-1-1-admission/E3-PLAN-SEARCH-BRIEF.md`.

**Scope.** Every cohort model of Meta (efforts pooled, O87) on every first-party Muse Code plan: Muse Ember 1.1 (`muse-ember-1-1`, frontier, max) and Muse Ember 1.0 (`muse-ember`, retained) × Everyday $5, High $15, Power $50, Maximum $200 = 8 cells. Window: 2026-11-03..2026-12-03 extended to 2026-12-17; readings dated after 2026-12-17 are queued (none found).

**Result, one line.** No new concordant weekly or monthly pair in any cell. The only admitted pair is the owner's own O234 reading on Muse Ember 1.1 × Power (already routed). Stage 4 (HyperResearch) is **complete**: all 16 steps ran by hand in resumed run 3 and `run verify`/`run finish` passed (see `stage4/README.md`), so the four-stage search for Meta is complete under O222.

## Stages (in order, each with its own README, archive and SHA-256 manifest)

| # | Stage | Record | Outcome |
|---|---|---|---|
| 1 | Plain web search + O167 freshness (since 2026-11-26) | `stage1/README.md` | 23 queries plus API sweeps; 25 archived files, 0 hash mismatches. No change to fees or limit sizes; one **metering-scope wording change** (see change records). No new reading. |
| 2 | Claude's Deep Research (method by hand) | `stage2/README.md` | Three lanes; 4 archived files, 0 mismatches. Reddit 2026-12-13..17 not reached (Arctic Shift 422). No new reading; no second observer. |
| 3 | Silver Bullet Deep Research (deep mode) | `stage3/README.md` | 10 sources, 8 quotes, 16 claims. validate_report PASS; verify_citations PASS (9/10; [9] 404 disclosed); verify_claim_support strict PASS (7 factual claims supported, 0 factual unsupported; 9 synthesis claims unsupported by design). phase_gate PASS. No second observer. |
| 4 | HyperResearch 0.13.3 (own venv and vault, by-hand pipeline) | `stage4/README.md` | **COMPLETE.** Steps 1–16+14.5 done by hand (browser-fetcher skipped); verify PASSED, finish done. 14 vault notes (10 kept + 4 gap-fill) and 5 raw archives (20 manifest rows, 0 mismatches). No new reading; no second observer. |

## Per-cell verdicts (8 cells)

Figures use the measured numerator only. Five-hour readings stay five-hour (O80/O82). Weekly to monthly ×52/12. Concordant iff largest lower ≤ 1.20 × smallest upper. Tier ratios (O232) are labelled and never count toward a pair.

| Model | Plan (fee) | Weekly/monthly reports | Five-hour reports | O86 concordance | Verdict |
|---|---|---|---|---|---|
| Muse Ember 1.1 | Everyday ($5) | 1: A1 (NavHur/slopsubs, 2026-12-08), $6.40/wk → $27.74/mo, 5.55× (5.36–5.75×) | 0 | Not concordant: one observer | **No pair.** No route from reports. |
| Muse Ember 1.1 | High ($15) | 0 | 0 | none | **No reports.** |
| Muse Ember 1.1 | Power ($50) | 1 owner reading (O234, 2026-12-16..17): $126–139/wk → $546–602/mo, 10.92–12.05× (set-identified) | 0 | Passes by O234 standing: 10.92 ≤ 1.20 × 12.05 | **Admitted pair (owner, O234).** Already routed as `muse-code-power-muse-ember-1-1-owner-reading`. |
| Muse Ember 1.1 | Maximum ($200) | 0 | 0 | none | **No reports.** O232 scaling deferred (O234). |
| Muse Ember 1.0 | Everyday ($5) | 0 (masc PR54694 is a zero-movement null, below resolution) | 1: A2 (slopsubs PR84, 2026-11-16), 3% of 5h window → $1.35 per 5h (1.16–1.62) | not applicable (five-hour unit) | **No weekly pair. Five-hour only; never converted (O80/O82).** |
| Muse Ember 1.0 | High ($15) | 0 | 0 | none | **No reports.** O233 on hold. |
| Muse Ember 1.0 | Power ($50) | 0 | 0 | none | **No reports.** O233 on hold. |
| Muse Ember 1.0 | Maximum ($200) | 0 | 0 | none | **No reports.** O233 on hold. |

Counted readings: 3 (A1 weekly, A2 five-hour, OWN Power weekly). Rejected and recorded in `reports.json`: HN sieve 2026-12-17 (qualitative), the slopsubs `feat(plans)` restatement of A1 (same measurement), developing-today #1301 (pooled, no model or tokens), masc PR54694 (below resolution), and the 2026-12-12..17 Reddit archives (referral-code posts; one "Thank you Mark for Ember 1.1" comment).

## Fees (first-party, the denominator only)

Muse Code Everyday $5.00/month, High $15.00/month, Power $50.00/month, Maximum $200.00/month (`dev.meta.ai/products/muse-code`, fetched 2026-12-17T06:56Z; the same four fees in the 2026-11-26 and 2026-12-02 product-page archives in `research/2026-12-12-muse-code-plan-multiples/archive/`). API rates (verbatim, `stage1/archive/meta-pricing-rate-limits.html`): Ember 1.1 cached $0.002 / input $0.07 / output $0.35 per 1M tokens; Ember 1.0 up to 200K $0.004 / $0.10 / $0.50, over 200K $0.012 / $0.30 / $1.50.

## Change records (O99 / O105 / O111), proposed for the owner

1. **Metering-scope wording (proposed, not in force as a limit change):** the subscriptions docs page's shared usage allowance now reads "including coding, image generation, video creation and 3D asset creation"; the 2026-11-26, 2026-12-02 and 2026-12-12 snapshots read "including coding, image generation and 3D asset creation". No size, window or date of change is stated. Candidate class: metering-only (O83/O99/O101, logged, splits nothing) or bundled (O111). **Owner classifies.** First seen between the 2026-12-12 and 2026-12-17 snapshots.
2. **Muse Ember 1.1 availability on Muse Code (O105/O107, flags, does not split):** the Meta blog dated 2026-12-07 says "Today we're introducing Muse Ember 1.1 in Muse Code and on Meta Model API." Already recorded in `research/2026-12-12-muse-code-plan-multiples/README.md` (A9); no allowance effect stated. Not re-proposed.
3. **Ember 1.1 API free week (2026-12-08..15, Model API only):** closed promotion, API only; not a Muse Code limit or price change (O99/O101). Not proposed.

No fee or limit-size change was found since 2026-11-26. The Stage 1 README's earlier "unchanged" verdict on the shared-allowance sentence was wrong and is corrected there.

## Reached / not reached (summary)

Reached: Meta docs, product, blog and changelog pages; trackers; HN Algolia; GitHub search and the NavHur/slopsubs repo; Bluesky; sov2ex; Arctic Shift (r/MetaAI and r/singularity, 2026-12-12..18). Not reached: PullPush (403); Arctic Shift 422 for LocalLLaMA, MuseAgent, r/singularity "muse code", r/MetaAI "ember"; reddit.com JSON (403); DuckDuckGo (bot challenge); X and Threads (login walls); linux.do and Zhihu (403/Cloudflare); `meta.ai/muse-code` (401). **Reddit 2026-12-13..17 is a stated gap, not a "none found".**

## Gaps and what would settle each cell

- **Ember 1.1 × Everyday:** a second independent observer's weekly reading (concordant with A1 within 1.20×) would make a pair.
- **Ember 1.1 × High, Maximum; Ember 1.0 × all weekly cells:** no measurement on file; each needs its own measured reading (O232 scaling is labelled only).
- **Stage 4:** complete in resumed run 3 (by-hand pipeline; `run verify` passed, `run finish` done). No further owner action needed for staging.

## Build notes for E4 (not edited here; owned folder only)

- `listedPlans` / `PLAN_SELLER` do not yet name Muse Code (`valuerank/value_v3.py` PLAN_SELLER has no Muse prefix), so Meta cells are not counted by `check_o71_coverage`. E4 to add.
- `data/price_records.json` observedAt is 2026-11-26 with 0 records; E218 requires ≤ 7 days old. Not this lane's file.
- `search-log-entry.json` is provided for E4 to append to `evidencePolicy.searchLog`; it records all four stages complete (Stage 4 completed in resumed run 3).

## Files

- `reports.json`: 8 cells, 3 counted reports, rejected list, archive paths and SHA-256.
- `search-log-entry.json`: one record, four stages in order, all complete.
- `stage1/`, `stage2/`, `stage3/`, `stage4/`: each with `README.md`, `MANIFEST.tsv` (sha256, bytes), `archive/`, `not-reached.tsv`.
- `stage4/final_report.md`, `stage4/run-verify.json`, `stage4/run-report.json`, `stage4/run/`: completed HyperResearch run archive (run 3).
- `reports/`: `MANIFEST.tsv` and the byte-identical copy of the O234 owner note (`owner-muse-power-value-2026-12-17.md`).

TDD log: `/Users/shafqat/projects/valuerank-ember11/e3-meta/TDD-LOG.md`.
