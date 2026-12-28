# O167 all-provider freshness check + O130 SemiAnalysis re-read (2026-12-27)

Pre-release checks for ValueRank v3.14.0 (as-of 2026-12-27 UTC). Freshness window: **after
2026-12-17** (the v3.13.0 search cutoff in `data/plan_cost_routes.json`). Live clock at fetch:
2026-12-26 UTC. Machine record: `freshness.json`. Every fetched page is in `archive/` with its
URL, fetch UTC, SHA-256, bytes and status in `MANIFEST.tsv` (66 rows, re-verified after writing).

Template followed: `research/2026-12-03-recapture/plan/freshness/README.md` and the "Part A"
freshness sections of `research/2026-12-17-ember-1-1-admission/plan/*/stage1/README.md`.

## Providers checked

Every provider with a Plan route in `data/plan_cost_routes.json` — Anthropic, Google, Meta,
OpenAI, OpenCode, Xiaomi — plus the three provider-level-evidence providers with no Plan route
(Kimi, Z.AI, xAI) and Tencent (no Plan route at v3.13.0; searched in its own lane on
2026-12-17, so it gets a dated record here too). One plain web search per provider (Bing, two
query forms, raw HTML archived) plus one Hacker News Algolia date-filtered query per provider,
plus each provider's own pricing/plan/news page fetched in this run. Bing's top results were
generic for most queries and no finding rests on them; every finding rests on the provider page.
Unreached, stated not hidden: DuckDuckGo (bot/anomaly page), X search and reddit.com direct
(login/bot walls, not attempted), and the Xiaomi/Z.AI pages below (JavaScript shells).

## Findings (after 2026-12-17)

| Provider | Finding | Date | Plans | Direction |
|---|---|---|---|---|
| Anthropic | **Change — model availability (API).** Opus 5.6 / Sonnet 5.6 launched; "Consumer plans don't change." Plan fees/multipliers unchanged (Pro $20, Max 5x $100, Ultra $200). | 2026-12-21 | Pro, Max 5x, Max 20x | Benign/neutral for allowances; new-model rows priced identically to superseded 5.5 rows ($4/$20, $2/$10). Owner classifies any availability flag. |
| OpenAI | **None.** Release notes 12-18/22/23 are features (Live 1.2 Voice: "Turning on video won't use up your allowance any faster"); help 20001625 shared-allowance text unchanged, no sizes published. | — | Plus, Pro 100/200/500 | — |
| Google | **Change — model availability.** "Gemini Helium is now available across all plans". No quota, fee or list-price change (Carbon $4/$20, Neon $3/$15 per 1M as at 12-17). | 2026-12-18 | Pro, Ultra 5x/20x, Free/Plus | Benign/neutral for Neon/Carbon cells; added model only. |
| Meta | **None.** Fees $5/$15/$50/$200 and 5x/20x/80x ratios unchanged; "video creation" wording (E365) still present, no new announcement. | — | Everyday–Maximum | — |
| OpenCode (Go) | **Change — limit + availability.** Gemini 4 Argon Go limit $30→$15/mo (non-cohort; token price now $4/$20); Muse Ember 1.1 added at $60 Go (release_date 2026-12-16); DeepSeek V4.1 Flash row relabelled "…1214" at the same $100. All other limits identical to the 2026-11-26 read; no cohort model's limit changed; Go still $10/mo, 20%/50% windows unchanged. | undated page; API release_dates 2026-12-01..22 | OpenCode Go | Argon: adverse but non-cohort/no route. Ember 1.1: benign addition. Owner classifies. |
| Xiaomi | **None found — page not readable.** MiMo docs fetch is a 9,148-byte JS shell (as on 2026-11-26); searches returned no announcing article. Not-reached, not proof of no change. | — | MiMo Token Plan tiers | — |
| Tencent | **None new.** Page (updated 2026-12-16) still prints the Dec 4–16 Hy4-flash promotion (9.625…) reverting to list (10.938…) — the metering-only records already in the registry at 12-17. | — | Token Plan Personal | — |
| xAI | **None found.** Current pricing page: Free/Plus $8/Premium $30/Super $100/Ultra $200, no dated announcement after 2026-12-17. | — | SuperGrok tiers | — |
| Z.AI | **None found — tier table not readable.** Subscribe page is a JS shell; "Plans from $18/month" unchanged in its meta description and in docs.z.ai/llms.txt. | — | Coding Plan | — |
| Kimi | **Change (undated on page) — limit shape + availability.** "The weekly quota limit is removed for both legacy and new plans. Only the rolling 5-hour rate window applies"; K3.2 Flash quota "increased … several times"; "pricing unchanged". What's New dates K3.2 Flash in Kimi Code to 2026-12-21 with no quota announcement, so the notice cannot be dated after 2026-12-17 from these sources. | unstated (flagged for owner dating) | Kimi membership legacy + new | Benign on size, but meter shape changes. No Plan route rests on it. |

OpenCode Go rows added since the 2026-11-26 API read (all non-cohort except Ember 1.1):
Step 5 (2026-12-01), Hy4.1 flash (2026-11-30), Beam Contributor free (2026-12-01), GLM-5.4
(2026-12-03), MiniMax M4 (2026-12-03), Muse Ember 1.1 (2026-12-16, Go $60), DeepSeek V4.1
Flash 1214 Fast (2026-12-15), Gemini Decision 2 (2026-12-15), Jev 1.16 (2026-12-16),
GLM-5.3 Fast and Kimi K3.1 Pro Fast (2026-12-20), Kimi K3.2 Flash (2026-12-22), SubQ Savant
1.4/1.5 (2026-12-22). Removed since 2026-11-26 (all non-cohort): Muse Spark 1.2/1.3
Contributor, Hy3, Hy4 preview, Kimi K2.7 Code, Step 5 Preview, Beam Free, Hy4 flash Free,
HungerG Free.

## O130 — SemiAnalysis re-read

- Article: https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x
- Fetched 2026-12-26T23:45:56Z; saved as `archive/semianalysis-anthropic-subscriptions-offer-5x.html`
  (373,289 bytes, HTTP 200); **SHA-256 `b3a07ebe7876a7ccd6ffc4d18b7e478b54f7bc7b3256c101ac9e8bdc79e474f0`**.
- Page dates unchanged: visible "Oct 05, 2026", `datePublished` = `dateModified` =
  2026-10-05T20:01:09Z. Stripped visible text is identical to the 2026-12-17 capture except the
  subscriber count (257 → 260).
- **Figure-table diff vs `data/plan_allowance_measurements.json`: no difference found in what
  this read can verify.** The two figures stated in body text — $2,485 of Fable 5.1 on Max 20x
  and $2,897 of GPT-6 Astra on Pro 200 — still equal the registry transcription verbatim. All
  other transcribed figures sit in chart images the public (partly paywalled) HTML cannot
  decode, so they are not re-verified — the standing limitation recorded at the
  2026-11-26 / 12-03 / 12-17 re-reads. The SemiAnalysis measurement entries (Claude Max 20x
  Opus 5.5 ≈$11,726/mo, 58.6x; ChatGPT Pro 200 GPT-6.1 Sol ≈$2,084/mo, 10.4x) therefore stand
  uncontradicted, with the chart figures unverified as before.
- **Models added after selection: none in the selected article** — still Opus 5.5, Sonnet 5.5,
  Fable 5.1, GPT-6.1 Sol, GPT-6 Astra. (GPT-6.3 Astra is only in SemiAnalysis's 2026-12-14 X
  post, already a registry watch item; not this article, changes nothing, O40.)
- **New SemiAnalysis subscription-usage article: none found** after 2026-12-17 in the searches
  recorded in `freshness.json` (Bing ×3 forms + HN Algolia). Recorded only, per brief.

## Per-provider query/source detail

Queries, sources (URL, fetch UTC, SHA-256, file, status), verbatim quotes and directions are in
`freshness.json`. Search result pages: `archive/bing-*.html`, `archive/bing2-*.html`,
`archive/hn-*.json` (parsed: `archive/bing-searches.json`, `bing-searches2.json`,
`hn-searches.json`). Provider pages: `archive/anthropic-*.html`, `openai-help-*.html`,
`google-*.{html,md,md.txt}`, `meta-*.html`, `opencode-go-*`, `xiaomi-*`, `tencent-*`,
`xai-pricing.html`, `zai-*`, `kimi-*`, `semianalysis-*.html` — all with `MANIFEST.tsv` rows.
