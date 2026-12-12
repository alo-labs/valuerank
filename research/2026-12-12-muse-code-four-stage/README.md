# Muse Code plan allowances for Ember: four-stage search (2026-12-12)

**Question.** How much Ember 1.1 (first priority) or Ember 1.0 usage does each Muse Code plan tier allow: Everyday $5, High $15, Power $50 and Maximum $200? Only readings dated 2026-10-02 or later count. A reading is a weekly or five-hour gauge percentage that moved by a known number of tokens or a known list-price cost.

**Stop rule (O86).** Stop when Ember 1.1 or 1.0 has a weekly or monthly reading on at least one tier from two independent observers that agree within 1.20×. Figures scaled from one tier to another (O232) never count.

**Result: all four stages ran, and the stop rule was not met.** There is one measured Ember 1.1 plan allowance, from one observer (NavHur/slopsubs) on Everyday: about **$6.40 a week** at list price, which is **$27.74 a month** (×52/12), or **5.55×** the $5 price. Nothing in four stages of search found a second independent observer of an Ember weekly or monthly reading on any tier. No High, Power or Maximum Ember allowance was measured. The figures for those tiers below are scaled and labelled as such.

## Best available figures

List prices per 1M tokens (brief): Ember 1.1 costs $0.07 for input, $0.002 for cached input and $0.35 for output. Ember 1.0 costs $0.10, $0.004 and $0.50. Above 200K input tokens, Ember 1.0 costs $0.30, $0.012 and $1.50.

### Measured readings (both from one observer, one Everyday subscription)

| ID | Model and tier | Window | What moved the gauge | Cost at list price | Gauge move | Allowance at list price | Flags |
|---|---|---|---|---|---|---|---|
| A1 | Ember 1.1, Everyday; `high` effort (clamped); contributor mode not restated for this reading | weekly | 44 review sessions on 2026-12-08: 150.8M cached input, 7.9M fresh input and 2.68M output tokens | $0.3016 + $0.553 + $0.938 = **$1.79** (the source also states $1.79) | 35% → 63% (28 points; the gauge shows whole percents, so 27–29 points) | **$6.40 a week** ($6.18–$6.64), or **$27.74 a month**, which is **5.55×** the price (5.36–5.75×) | Single observer. Taken inside Meta's Ember 1.1 free week (Dec 8–15, a Model API promotion); the plan gauge still moved. |
| A2 | Ember 1.0, Everyday; `high` effort; contributor mode on | five-hour | 10 runs on 2026-11-16, each about 39K input and a few hundred output tokens | About $0.0405 in total, an upper bound because the cache state is unknown | 3% (2.5–3.5) | **$1.35 per five-hour window** ($1.16–$1.62) | Single observer. A five-hour figure is never converted to a weekly or monthly one (O80/O82). |

Sources: A1 is in `stage1/archive/slopsubs-commit-b41e13f9.json`, `stage2/archive/slopsubs-plans-b41e13f9.md` and `stage4/archive/gh-pr-slopsubs-172.json`. A2 is in `stage1/archive/slopsubs-pr84.*` and `stage1/archive/slopsubs-commit-dae6f3fa.json`. The figures and their checks are in `stage1/README.md`.

### Higher tiers: scaled, not measured (O232)

Meta publishes multiples, not amounts. High gives "5x more usage than the Everyday Usage plan", Power 20× and Maximum 80× (`stage1/archive/meta-subscriptions.html`; also `stage2/archive/dev-docs-muse-code-subscriptions.html`). If A1 is scaled by those multiples, assuming Meta's ratio applies to the weekly allowance too (it is stated for usage overall, not per window):

| Tier | Price | Ember 1.1 a month at list price | Multiple of price | Basis |
|---|---|---|---|---|
| Everyday | $5 | $27.74 | 5.55× | Measured (A1, single observer) |
| High | $15 | $138.7 | 9.25× | Scaled ×5 at Meta's ratio; assumes the ratio holds for the weekly allowance |
| Power | $50 | $554.9 | 11.10× | Scaled ×20 at Meta's ratio; assumes the ratio holds for the weekly allowance |
| Maximum | $200 | $2,219 | 11.10× | Scaled ×80 at Meta's ratio; assumes the ratio holds for the weekly allowance |

A2 is not scaled: a five-hour reading stays in its own unit and on its own tier (O80/O82).

### Context that is not an Ember reading

- **developing-today/code #1167 and #1301:** a pooled High account shows 1.02% of a 100e9 "weighted units" five-hour limit and 8.83% of a 300e9 weekly limit (26,484,231,500 / 300,000,000,000), dated 2026-10-27. No model or token count is given, so it cannot be converted to Ember (`stage3/archive/gh-devtoday-1301-comments.json`).
- **jeong-sik/masc PR #54694:** an Ember 1.0 session on 2026-11-25 that did not move the gauge (five-hour 3% → 3%, weekly 1% → 1%). It cost about $0.006 at list price, derived here. That is below the gauge's one-point resolution, so it is consistent with A2 but does not confirm it (`stage3/archive/gh-masc-pr54694-api.json`).
- **Qiita, mirevo_ai (Stage 4):** Ember 1.1 token counts measured on OpenRouter's free route at $0, with no plan gauge.
- **Metering fix:** Meta announced a metering fix on 2026-10-12 at 22:31 UTC. Readings before it are flagged. A1 and A2 both come after it.

## What each stage did

| Stage | Method | Rungs (review outcome) | Result |
|---|---|---|---|
| 1 | Extended web search plus GitHub, Hacker News and Reddit sweeps (`stage1/`) | Run by me directly | Found A1 and A2, both from one observer. |
| 2 | anthropic-skills:deep-research, three researcher lanes plus a writer (`stage2/`) | An Opus High start was stopped and voided after one minute. Haiku Max: the social lane passed; the code and official lanes failed. Sonnet High: both reruns passed. The writer ran at Ember 1.1 Max and passed. | No second observer. Found the masc null and developing-today, and confirmed the free week covers API pricing only. |
| 3 | silver-deep-research, deep mode (`stage3/`) | Ember 1.1 Max (failed), then Haiku Max (failed twice; the strict claim check still had 46 unsupported claims), then Sonnet High (passed) | No second observer. Strict claim check: 17 factual claims, all supported. The Reddit grid is partial (see the limits below). |
| 4 | HyperResearch 0.13.3, full profile, own venv, vault outside the repo (`stage4/`) | Ember 1.1 Max (failed: stub critics, padded report), then Haiku Max (passed) | No second observer. 99 archived pages, all hashes match. Nearest miss: Qiita mirevo_ai. |

Each stage keeps its raw pages in `archive/`, a `MANIFEST.tsv` with URL, fetch time, SHA-256 and size, and a `not-reached.tsv`. The reviews are in each stage folder.

## Limits

- **One observer.** Every measured Ember figure comes from one Everyday subscription. A1 is the best figure available, not a confirmed plan allowance.
- **The free week.** Meta's pricing page makes Ember 1.1 free on Model API from Dec 8 to Dec 15. Some secondary sites say it is free on Muse Code too; eesel says API only. A1's plan gauge moved during that week, so the plan did meter Ember 1.1. Whether a reading taken that week counts is the owner's call. A1 is priced at the post-promotion list rate.
- **Coverage.** The following were not reached or not searched:
  - linux.do (403);
  - X and Threads search (login walls; not attempted). Stage 4 did fetch 15 of 16 X posts by id through the fxtwitter mirror and one Threads post page (HTTP 200); none held an Ember reading;
  - Bluesky's public AppView, `public.api.bsky.app` (403 at the edge; not bypassed). Stage 4's four searches through `api.bsky.app` returned 200 but found no gauge reading;
  - Lobsters (bot-challenge pages);
  - GitHub code search (needs a login);
  - Stage 3's Arctic Shift grid, which was stopped partway: r/MuseAgent, r/LocalLLaMA and r/opencode posts and all comments were not covered.
- **No logins.** No logins, cookies or bot-wall bypasses were used. The subscription-quota endpoint, which needs a login, was not called.
- **Redactions.** Some archive copies in Stages 1 and 2 are redacted. Stages 3 and 4 needed none. See `REDACTIONS.md`. No figure used here comes from a redacted span.

## What would settle it

A second Muse Code subscriber posting the before and after weekly gauge for a known Ember 1.1 or 1.0 workload, on any tier. That means token counts or list cost, dated after 2026-10-12, and ideally after Dec 15 so it falls outside the free week. On Everyday, a reading within 1.20× of A1's $6.40 a week would meet the stop rule. On another tier, two new independent readings would be needed, because a figure scaled from A1 never counts toward the stop rule (O232).
