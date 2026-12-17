# Stage 2: Claude's Deep Research (anthropic-skills:deep-research method, researcher loop by hand) — Tencent Hy4 Flash (2026-12-17)

Brief: `../brief.md`. Window: 2026-11-17 to 2026-12-17. No Agent/subagent tool in this session, so the deep-research researcher loop (reflect → search → fetch → repeat, primary sources preferred) was followed by hand, as in `research/2026-12-02-plan-allowances/stage2/`. Notes: `research_notes/tencent.md`. Archives: `archive/` (12 rows in MANIFEST.tsv; China doc shells noted unreadable).

## Part A: plan terms and changes

**International Personal plan (USD), Tencent Cloud docs (updated 2026-12-16, fetched 2026-12-17):** "Lite USD 7/month, 1000 credits; Standard USD 17/month, 2600 credits; Pro USD 51/month, 7900 credits; Max USD 103/month, 15900 credits" per subscription month; "All four tiers support the following models … Hy4 flash hy4-flash". Credits unused in the period are forfeited. On exhaustion calls fail (no pay-as-you-go switch). Model library is dynamic ("Models may be added, replaced, upgraded, adjusted…"). Source: intl doc 1300/81315.

**Credit deduction (list):** "Hy4 flash hy4-flash — 10.938 (non-cached input) / 43.906 (output) / 0.469 (cached input) credits per million tokens". Source: intl doc 1300/81316.

**Promotions affecting Hy4 flash credit prices (same doc):**
- 2026-11-16 to 2026-12-03 22:59:59 Beijing: Hy4 flash at 50% — 5.469 / 21.953 / 0.234.
- Promotion 1, 2026-12-04 00:00 to 2026-12-16 12:00 Beijing: Hy4 flash 9.625 / 38.638 / 0.413.
- After 2026-12-16 12:00 Beijing: list prices restored (10.938 / 43.906 / 0.469) unless extended (page current at fetch 2026-12-17; no extension quoted).

Classification (O99/O101/O105/O111 proposal, for E4): these are **metering/credit-price** changes, time-bounded. The Nov 16–Dec 3 50% window straddles the report window start (2026-11-17) and ends inside it; the Dec 4 change and Dec 16 revert are **since 2026-11-26** — O167-relevant. Proposed typed records (see `../changes.json`): (a) `tencent-hy4flash-promo-50pct-2026-11-16` type=metering, direction=benign for users in window, factor 0.50 on credit coefficients (i.e. 2× tokens per credit), inForce until 2026-12-03; (b) `tencent-hy4flash-promo1-coefficients-2026-12-04` type=metering, factor 9.625/10.938=0.880 (input), in force 2026-12-04–12-16; (c) revert to list 2026-12-16 12:00 Beijing, factor 1/0.880 relative adverse vs promo1 but unchanged vs list — logged, not a limit cut vs standing terms. Under O99 a metering-only announcement is logged and does not split partitions; under O111 a bundled credit grant would block — these promos are coefficient discounts, not grants; E4 decides typing. **No Hy4-Flash limit, price (USD tier fees), or availability change since 2026-11-26 found.** The Dec 10 discontinuation in the same model list is DeepSeek-V4-Flash (vendor direct), not Hy4 Flash — recorded to prevent misreading. Kimi K3 cache-write counting from 2026-11-20 is another model (metering, logged).

**China personal plans (product page, stage1 archive):** Hy Token Plan Lite/Standard/Pro/Max 28/78/238/468 CNY/month for 560/1560/4760/9360 credits. China credit coefficients not readable in plain fetch (JS shell) — Stage 3/4 tasked to confirm or record not-reached.

Provider-published numerators (credit allotments, coefficients, PAYG 0.5/2/0.02 CNY) are terms only — never allowance evidence (AGENTS.md).

## Part B: end-user reports

Stage 2 sweeps (HN `"Tencent Token Plan"`, Bluesky `"Token Plan" 腾讯`, GitHub, models.dev catalog) found **no new eligible report**: no observer tying Token Plan credits/% to Hy4 Flash tokens on a named tier in window. Stage 1's nafnlaus posts remain the only meter anecdotes (DeepSeek/GLM, Aug–Sep 2026, outside window; "$103" now identified as intl Max $103/month — still ineligible). HN Hy4 Flash discussion uses OpenRouter, not Token Plan.

## Per-cell verdicts (Stage 2)

- **Hy4 Flash × Token Plan Personal (intl) Lite/Standard/Pro/Max**: plans verified on Tencent's own docs with Hy4 Flash listed on all tiers; **0 independent eligible end-user reports** in window. Provider terms imply a computable ceiling (see top README [arith], labelled provider-derived — not a route).
- **Hy4 Flash × China Hy Token Plan tiers**: fees/credits verified on product page; per-model coefficients not reached in readable form; **0 reports**.

## Reached / not reached

Reached: intl docs 81315/81316/81317/81318 (readable), press release, models.dev catalog, TokenHub model page. Not reached: China doc pages (JS shells, unreadable by plain fetch), Reddit beyond Stage 1's sweep, LINUX DO/Zhihu, X search.

Outcome: plan terms verified on Tencent's own intl docs (Hy4 flash on all four intl tiers; list coefficients 10.938/43.906/0.469; promotions recorded as typed metering changes); zero eligible end-user reports. Stage-1 note that the China documents were JS shells is corrected in stage 4 (gzip pages decode). Records 13 archived files. The MANIFEST lists 13 rows: the 13th, tencent-tokenhub-hy4flash-en.html, was archived without a row by the Pi lane; on resume its row was added (URL from the run log; fetched_utc taken from file mtime; SHA-256 and bytes verified).
