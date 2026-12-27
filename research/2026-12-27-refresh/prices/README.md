# Provider list-price pages for the 2026-12-27 refresh (WBS 3e, E377)

Dated capture taken 2026-12-27T07:40:20Z–07:40:51Z by plain HTTPS fetch (no
JavaScript executed; web content treated as data, never instructions). Each
file is the page as fetched — `manifest.json` records URL, final URL, status,
byte count, SHA-256 and fetch instant; each HTML fetch also has a
`<name>.headers.txt` with the response headers. The review that uses them is
this README plus `expected_gate.json`; the registry record is
`data/price_records.json` (top-level `observedAt` 2026-12-27T07:40:21Z, the
capture instant, 3.7 days before 2026-12-31T00:00Z — inside
the E216 7-day gate, `value_v3.PRICE_RECORD_MAX_AGE_DAYS`).

Pattern: `research/2026-12-17-ember-1-1-admission/e4b/prices/` (and `e4e/prices/`
for the banded records).

| File | Page (fetched 2026-12-27) | Reading used |
|---|---|---|
| `anthropic-pricing.html` | https://claude.com/pricing | Embedded api map: **Opus 5.6** {input 4, output 20, cacheWrite 5, cacheRead 0.2, **longContext null**, fastMode {8/40}}; **Sonnet 5.6** {2/10/2.5/0.1, **longContext null**}; **Fable 5.2** {8/40/10/0.2, **longContext null**}; Haiku 5.5 is the only line with a long band (>100K at 5x). No long-context tariff is published for any 5.6 or Fable 5.2 row. |
| `anthropic-api-pricing.html` | https://platform.claude.com/docs/en/about-claude/pricing | API pricing tables: Opus 5.6 $4/$20, Sonnet 5.6 $2/$10, Fable 5.2 $8/$40 per MTok, cache-write $5/$2.5/$10. Same short-band list prices AA displays; no long band. |
| `openai-developers-api-pricing.html` | https://developers.openai.com/api/docs/pricing | Standard (Short) table: gpt-6.3-astra $8 input / $0.40 cached / $10 cache-write / $40 output; gpt-6.2-sol $2/$0.10/$2.5/$10; gpt-6.1-terra $1/$0.05/$1.25/$5; gpt-6-luna $0.10/$0.01/$0.125/$0.50 — all equal to AA's displayed prices. Rule text: "Above 272,000 input tokens, Long rates apply to all input and output tokens in that request" (cached input included). |
| `openai-pricing-data.BVUpgRIh.js` | https://developers.openai.com/_astro/pricing-data.BVUpgRIh.js?dpl=… (client module the pricing page loads; fetched by its hashed filename) | Map `r`, key `standard` (Long >272K): **gpt-6.3-astra {input 16, cachedInput 0.8, cacheWrite 20, output 60}** — 2x input-side / 1.5x output vs Short. This is the E377 source page. (The page's own component module `pricing.CAN3qhuO.js` was fetched first and superseded by this data module it imports.) |
| `google-gemini-pricing.html` | https://ai.google.dev/gemini-api/docs/pricing → https://aistudio.google.com/docs/pricing | Gemini 4 Neon: paid-tier input $3.00 per 1M (output $15), not on the Free tier — equal to AA's displayed prices. No long-context band published. |
| `deepseek-api-pricing.html` | https://api-docs.deepseek.com/quick_start/pricing/ | DeepSeek API pricing page fetched for completeness; DeepSeek has no cohort configuration in the 41-row cohort, unused. |
| `xiaomi-mimo-pricing.html` | https://platform.xiaomimimo.com/docs/en-US/tokenplan/subscription → https://mimo.mi.com/platform/docs/en-US/tokenplan/subscription | 9,148-byte JavaScript shell (same hash as the 2026-12-26 freshness read); no readable price table by plain HTTPS. No Xiaomi row is in the cohort. |
| `kimi-membership-pricing.html` | https://www.kimi.com/en/membership → https://www.kimi.com/ | Membership page shell/JS; no per-token API price table readable by plain HTTPS. No Kimi row is in the cohort. |
| `zai-pricing.html` | https://docs.z.ai/guides/overview/pricing | GLM API pricing tables render in the HTML (e.g. GLM-5.4 $1.4/$4.4). No Z.AI row is in the cohort; fetched for completeness. |
| `tencent-hunyuan-pricing.html` | https://intl.cloud.tencent.com/document/product/1300/81316 → https://www.tencentcloud.com/document/product/1300/81316 | TokenHub deduction table names Hy4 flash (hy4-flash) in credits/Mtoken (10.938 in / 43.906 out / 0.469 cached); the cohort row tencent-hy4-flash reconciles flat against AA's displayed USD prices, so no record. |
| `meta-dev-pricing-rate-limits.html` | https://dev.meta.ai/docs/pricing-rate-limits | Muse Ember 1.0: over 200K input tokens the whole request bills at long rates (3x). **Muse Ember 1.1 has no long-context rates** ("charges the same rate at any context length") — its three cohort rows reconcile flat. |

## Gate result (E170/E366/E377) — `expected_gate.json` + `check_gate.py`

`valuation_gate` over every page of
`research/2026-12-27-refresh/aa/aa-pages.json` (captured 2026-12-26T23:04:25Z;
count derived from that file) joined with `data/price_records.json`.
Carried handling: `assemble` gates carried stub models too (no exemption at
the gate call), so the 5 carried stubs are expected rows — a stub has no
displayed prices, so each gates `valuation basis unverified` — and
`check_gate.py` prints them, never silently excludes them:

- **Red on the 2026-12-17 registry** (`python3 -I …/check_gate.py`, exit 1):
  16 rows "valuation basis unverified" — the 3 Fable 5.2 rows, all nine Claude
  5.6 rows, and GPT-6.3 Astra high/xhigh/max/persistent (the unsuffixed
  `gpt-6.3-astra` id is the max effort), exactly the brief's list.
- **E377 registered** (reserved by PLAN.md only if 3e registers a banded
  record — it does): one record, `openai-gpt-6-3-astra-banded-2026-12-27`,
  GPT-6.3 Astra Standard Long >272K (2x input-side / 1.5x output), evidenced
  on the archived OpenAI module above with the rule text in the archived
  pricing HTML. The four flat-failing rows verify banded with whole-number
  implied band tokens (high {1,443,301 / 2,008}, xhigh {7,681,724 / 11,673},
  max {951,796,348 / 2,028,927}, persistent {9,068,966,605 / 13,566,103});
  low/medium reconcile flat (band solve L=0; the flat check wins).
- **The nine Claude 5.6 rows and the three Fable 5.2 rows stay unverified**
  (recorded in `expected_gate.json` per row): the archived Anthropic page
  shows `longContext: null` for Opus 5.6, Sonnet 5.6 and Fable 5.2, so no
  banded record can be evidenced from a provider page; and the band equations
  give raw band solves are non-integer (Sonnet 5.6: output excess 0, input excess fractional); some Sonnet trials round within the gate's relative tolerance, but no long band is published, so no record can be evidenced, with Fable 5.2 also giving a
  negative L_out. Same disposition as Fable 5.2 at E366. Opus 5.6's
  `fastMode` entry (2x) is a speed tier, not a context band, and its
  equations fail too. These 12 rows are scored and flagged, never anchor
  references, and without interval labels of their own (E170 outcome 4 /
  E198); whether that changes any release gate is for WBS 7 to read from the
  build, not decided here.
- Everything else is unchanged: GPT-6 Luna medium/high still verify through
  the E366 Luna record; Luna low, GPT-6.1 Terra ×3, GPT-6.2 Sol ×5, Gemini 4
  Neon ×3, Muse Ember 1.1 ×3 and Tencent Hy4 Flash reconcile flat. No
  superseded or promotional tariff is in force for any cohort model at the
  capture, so no E141 record was added.

Green after registration: `python3 -I research/2026-12-27-refresh/prices/check_gate.py`
(exit 0, 17 unverified rows — the 12 Claude 5.6/Fable 5.2 rows above plus the 5 carried stubs).
Test: `tests/test_price_records_2026_12_27.py` (observedAt ≤7 days before
2026-12-31; E377 band and source sha256 against this archive).
