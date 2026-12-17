# Stage 1: plain web search + O167 freshness check — Meta (2026-12-17)

**Question.** Every cohort model of Meta (efforts pooled, O87) on every first-party Meta plan: **Muse Ember 1.1** (`muse-ember-1-1`, frontier, max) and **Muse Ember 1.0** (family "Muse Ember"; `muse-ember` max + `muse-ember-xhigh`, retained) × **Muse Code Everyday $5, High $15, Power $50, Maximum $200** = 8 cells. Report window to 2026-12-17 (previous window 2026-11-03..2026-12-03); readings dated after 2026-12-17 are queued, not admitted. Freshness since 2026-11-26.

**Method.** No WebSearch tool in this environment: curl against public APIs (Hacker News Algolia, GitHub API, Bluesky `api.bsky.app`) plus direct fetches of Meta's docs/blog and tracker pages — the same degraded-equivalent the 2026-12-02/12 runs recorded. Queries in `queries.md` (23 numbered + API sweeps). 25 archived files in `archive/`, all SHA-256-verified in `MANIFEST.tsv`; unreachable in `not-reached.tsv`.

**Outcome (one line).** No new qualifying end-user reading since the 2026-12-12 run; the only measured Ember readings remain the single-observer slopsubs pair (A1 weekly, A2 five-hour) plus the owner's O234 Power reading (already routed); no second independent observer for any cell.

## Part A — plan terms + O167 freshness (since 2026-11-26)

| Item | Evidence (stage1 archive) | Verdict |
|---|---|---|
| Fees Everyday $5 / High $15 / Power $50 / Maximum $200 per month | First-party product page `dev.meta.ai/products/muse-code` (fetched 2026-12-17T06:56Z, Stage 4 archive): "Everyday Usage … $5.00/month", "High Usage … $15.00/month", "Power Usage … $50.00/month", "Maximum Usage … $200.00/month". The 2026-11-26 and 2026-12-02 product-page archives (`research/2026-12-12-muse-code-plan-multiples/archive/`) show the same four fees. Tracker cross-check `aiusagelimits-muse.html`: "Everyday High Power Maximum Price $5/mo $15/mo $50/mo $200/mo". (The subscriptions docs page `meta-subscriptions.html` carries no fee figures; corrected in this revision.) | **Unchanged** since 2026-11-26. No price change record. |
| Tier multiples High 5x, Power 20x, Maximum 80x "more usage than the Everyday Usage plan" | `meta-subscriptions.html`: "5x more usage than the Everyday Usage plan" / "20x…" / "80x…" | **Unchanged.** Provider ratios only — never a numerator (O232 scaling may label, never concord). |
| Everyday "Send 10-50 prompts every 5 hours, including image and video uploads" | `meta-subscriptions.html` verbatim | **Unchanged.** Provider message estimate, not a measured numerator. |
| "Your plan has a five-hour allowance and a weekly allowance. Both limits apply, separately from your monthly billing cycle." Shared allowance: "including coding, image generation, video creation and 3D asset creation" (`meta-subscriptions.html`, 2026-12-17). | `meta-subscriptions.html` verbatim | **CHANGED (wording, metering scope), corrected in this revision.** The 2026-11-26 and 2026-12-02 snapshots read "including coding, image generation and 3D asset creation" (no "video creation"); the 2026-12-12 snapshot is the same. The 2026-12-17 page adds "video creation" to the shared allowance. It does not state a size, a window or a date of change, so it is a metering-scope change with no stated factor (O99 typed-record candidate; the owner classifies, O111). No weekly size published. |
| Ember 1.1 in Muse Code (2026-12-07 blog: "Today we're introducing Muse Ember 1.1 in Muse Code and on Meta Model API.") | `meta-ember11-blog.html` | **Availability (O105/O107): flags, does not split.** Already recorded 2026-12-12; no allowance effect stated. Ember 1.1 is now a cohort model — its cells are searched here (O164 new-cohort opening). |
| Ember 1.1 $0 free week on Model API 2026-12-08..15 (pricing page now no longer shows it) | `meta-pricing-rate-limits.html` (rates now listed, no free-period line); `aiusagelimits-muse.html`: "it was free on Model API from December 8 through 11:59pm Pacific Time on December 15, 2026, and Meta's page no longer shows the free period" | **Closed promo, API only.** Not a Muse Code limit/price/metering change (O99/O101: logged; classification as metering-only vs bundled grant O111 stays the owner's — already flagged in the 2026-12-12 record; A1 taken inside it). No new change record proposed. |
| Ember API rates: 1.1 $0.07/$0.002/$0.35 (no long-context rate); 1.0 $0.10/$0.004/$0.50 ≤200K, $0.30/$0.012/$1.50 >200K | `meta-pricing-rate-limits.html` verbatim ("Muse Ember 1.1 ( muse-ember-1.1 ) rates: … Cached input $0.002 Input $0.07 Output $0.35") | **Unchanged** since 2026-12-12. These price this lane's readings. |
| Everyday model list: docs include Muse Ember; tracker/slopsubs note product-page omission | `meta-subscriptions.html`: "Access to Muse Ember, Muse Spark, Muse Wonder and Muse Image"; `musecodes-pricing.html` lists Spark/Wonder/Image for Everyday | **Conflict open, unchanged.** Flagged on any Everyday Ember reading (A1/A2/owner Everyday leg). |
| Muse app plans (Power $20 / Maximum $100, 500M/3B Muse tokens/wk) | `aiusagelimits-muse.html` | **Different product — out of scope** (as before). Not Muse Code cells. |

**Freshness verdict (O167), corrected: no Meta fee or limit-size change since 2026-11-26; one metering-scope wording change found ("video creation" added to the shared allowance, between the 2026-12-12 and 2026-12-17 snapshots). Proposed typed change record below (O99), for the owner to classify.** The only post-2026-11-26 Meta events are the Ember 1.1 launch (2026-12-07, availability O105) and its API free week closing 2026-12-15 (both already recorded). **No typed change record is proposed.** (Typed records per O99/O105/O111 would be: availability flag for Ember 1.1 — already the standing treatment; nothing to add.)

## Part B — readings

Only end-user measurements tied to the Muse Code meter (gauge % moved by known tokens/list-cost) for one named model on one named tier count. List prices: Ember 1.1 $0.07/$0.002/$0.35; Ember 1.0 $0.10/$0.004/$0.50 (≤200K).

| ID | Cell | Observer / source | Date | Meter move | List-price cost | Implied allowance | Flags |
|---|---|---|---|---|---|---|---|
| A1 | Ember 1.1 × Everyday × **weekly** | NavHur/slopsubs (PedroNavHur), `gh-slopsubs-plans-md.txt` + PR172 | measured 2026-12-08 | 44 review sessions, 35%→63% of week (28 pts, whole-% gauge 27–29); 150.8M cached + 7.9M fresh in, 2.68M out | $0.3016+$0.553+$0.938 = **$1.79** | **$6.40/wk** ($6.18–6.64) → **$27.74/mo** ×52/12 → **5.55×** $5 (5.36–5.75×) | Single observer. Inside Ember 1.1 free week (API promo; plan gauge still moved). Contributor mode not restated for this reading. **Not concordant-paired** (one observer). |
| A2 | Ember 1.0 × Everyday × **five-hour** | NavHur/slopsubs PR84, `gh-slopsubs-pr84.json` + plans.md | measured 2026-11-16 | 10 runs (~39K in, few hundred out, `high`, contributor on): 3% of 5h window (2.5–3.5) | ~$0.0405 total (upper bound; cache unknown) | **$1.35 per 5h** ($1.16–1.62). **Stays five-hour (O80/O82)** — never converted, never stops the ladder. | Single observer. Slopsubs' "$4/week" (=A2×3) is a derived conversion — excluded (O80/O82). |
| OWN | Ember 1.1 × **Power** × weekly | ValueRank owner (own Muse Code account), O234 — `research/2026-12-17-muse-ember-1-1-plan-reading/` (route in data/, not re-archived here) | 2026-12-16..17 | dashboard weekly 3–6% vs API spend (8,933 calls, ~96% cache) | weekly bracket $126–139 API-equiv. | monthly $546–602 → **10.92–12.05×** $50 (mid 11.48×, $574) | **Counts as two concordant reports (O234)** — the only admitted pair in any Meta cell. Observed usage, capacity not established; ~96%-cached mix. Already routed (`muse-code-power-muse-ember-1-1-owner-reading`); E4 wires listedPlans/PLAN_SELLER. No O232 scaling recorded. Dated 2026-12-17 = on the cutoff day, not after it. |

### Near-misses checked this stage (not qualifying)
- **HN sieve, 2026-12-17T01:32Z** (`hn-muse_code_ember.json` #50929196): uses "OpenCode Go and a MuseCode Everyday subscription", calls Ember 1.1 "unlimited … this month" — **no gauge %, tokens or dollars tied to a meter**. Qualitative only; not a reading. (Dated on the cutoff day; nothing to queue.)
- **GitHub `feat(plans): add Muse Ember 1.1 to Muse Code`** (slopsubs, via `ghsearch-ember-weekly.json` body): restates A1 (44 runs, 28% of week, $1.79) as the site's Everyday row — **same observer, same measurement**; not a second observer.
- **developing-today/code #1167/#1301** (2026-12-12 record): High pooled account, 1.02% of 100e9 weighted units/5h, 8.83% of 300e9/wk — **no model, no tokens**; plan-level only.
- **jeong-sik/masc PR #54694** (2026-12-12 record): Ember 1.0, gauge did not move (5h 3%→3%, weekly 1%→1%) — below 1-point resolution; consistent with A2, confirms nothing.
- **Bluesky/GitHub sweeps** (`bsky-*.json`, `ghsearch-*.json`): demos, catalog updates, `muse usage --json` tooling issues (Omarchy, t3code, fuelgauge) — **no Ember gauge+tokens pairing**. The `muse usage` payloads pasted in tooling issues name no model/workload.
- **Qiita mirevo_ai** (2026-12-12 stage 4): Ember 1.1 token counts on OpenRouter free route at $0, no plan gauge — different meter.
- **Huryn Spark 1.3 High** (evidence only, Spark ≠ Ember): unchanged; never transferred (O232/O224).

## Per-cell verdicts (8 cells)
| Model × plan | Weekly/monthly eligible reports | Five-hour reports | O86 concordance | Verdict |
|---|---|---|---|---|
| Ember 1.1 × Everyday | 1 (A1, $6.40/wk) | 0 | N/A — needs 2nd observer | **No pair. No route from reports.** (O232-scaled figures labelled only.) |
| Ember 1.1 × High | 0 | 0 | — | **No reports.** |
| Ember 1.1 × Power | **1 owner measurement = admitted pair (O234)** | 0 (owner 5h ~3–4% unanchored, not priceable as a window allowance) | **Passes by O234 standing** | **Admitted pair exists (owner).** Route already in data/. |
| Ember 1.1 × Maximum | 0 | 0 | — | **No reports.** (O232 scaling deferred per O234.) |
| Ember 1.0 × Everyday | 0 qualifying (masc null is not a moved gauge) | 1 (A2, $1.35/5h) | N/A | **No weekly pair; 5h never converts (O80/O82).** |
| Ember 1.0 × High/Power/Maximum | 0 | 0 | — | **No reports.** O233 Spark-borrow remains on hold (E4/owner call). |

**Stage outcome:** Stage 1 complete. Stop rule (a weekly/monthly new pair beyond the O234 owner pair) not met → Stage 2 runs.

## Reached / not reached
Reached: Meta docs/blog/pricing (200), HN Algolia (104 hits), GitHub API search+repos (200), Bluesky api.bsky.app (86 posts), trackers aiusagelimits/musecodes/enjoy.dev.
Not reached: PullPush (403 Cloudflare), Arctic Shift (429 — retried singly), reddit.com direct (not attempted; prior-run Arctic archives cover to 2026-12-12), X/Threads search (login walls), LINUX DO/Zhihu (403, not automated), YouTube (not swept this stage — Stage 4 target), `www.meta.ai/muse-code` (401). **Gap stated: Reddit 2026-12-13..17 not covered this stage.**
