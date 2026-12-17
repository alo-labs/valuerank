# Price review for the 2026-12-17 cohort (E141/E170, E216) — E4b, 2026-12-17

Question (brief step 4): are AA's displayed prices for every cohort model the provider's standing
list price, or does AA's cost reconcile with a superseded or promotional tariff in force at the
cutoff? A price record is added only for such a tariff. Pages are archived in this folder
(`manifest.json` with SHA-256); AA's displayed prices are from `data/aa/aa_v432_snapshot.json`
(captured 2026-12-17T04:54:47Z), and reconciliation is `valuerank.value_v3.valuation_gate` with no
records (every page's Index category costs checked against its displayed prices).

## Result: no record added

AA's displayed per-1M (input/output) prices equal the standing list prices read today, and every
failure to reconcile is an AA-side cost/token inconsistency in the captured page payload, not a
tariff difference. Detail:

- **OpenAI** (`openai-developers-api-pricing.html`, Standard): gpt-6.3-astra $8/$40 (cached $0.40) —
  equal on every GPT-6.3 Astra configuration, persistent included (effort does not change the
  tariff); gpt-6.2-sol $2/$10, gpt-6.1-terra $1/$5, gpt-6-luna $0.10/$0.50, all equal to AA's
  displayed prices. GPT-6.2 Astra is not in the Standard table excerpt read (its law/healthcare
  configurations list $8/$40); AA displays $8/$40 and its cost reconciles exactly, so no
  superseded or promotional tariff is evidenced for it. The page's promotional Ultrafast prices
  (GPT-6.2 Astra/Sol, ending 2027-02-28) are a different speed tier AA does not price, and the
  law/healthcare promotional pricing (through 2026-12-31) is for those configurations, not the
  cohort's. GPT-6.1 Sol: AA displays $2/$10 and reconciles on neither price vector (below).
- **Anthropic** (`anthropic-pricing.html`): Fable 5.2 $8/$40, Opus 5.5 $4/$20, Sonnet 5.5 $2/$10,
  Haiku 5.5 $0.10/$0.50 (≤100K) — equal to AA's displayed prices on every Anthropic configuration.
- **Google** (`google-gemini-pricing.html`): Gemini 4 Neon input $3.00, Gemini 4 Carbon input
  $4.00 (paid tier) — equal to AA's displayed prices; AA's costs reconcile exactly on both.
- **Meta Muse Ember 1.1**: no readable list page by plain HTTPS (401; manifest). AA displays
  $0.07 input / $0.35 output / $0.002 cache read, and its Index cost reconciles **exactly** with
  those prices (implied tokens equal the published totals to the token). No other tariff is
  evidenced; no record.
- **Tencent Hy4 Flash**: TokenHub names Hy4 flash but publishes no readable per-token table
  (JS-rendered; manifest). AA displays $0.07/$0.281/$0.003 and its cost reconciles exactly. No
  superseded tariff evidenced; no record.

## The 13 unverified gates are not price records

With no records, `valuation_gate` returns "valuation basis unverified" for 13 configurations
(GPT-6 Luna low/medium/high/xhigh, GPT-6.1 Sol medium/max, Claude Fable 5.2 high/xhigh/max,
Claude Haiku 5.5 low/medium/xhigh, Muse Ember xhigh/max): their captured category costs do not
reconcile with their displayed prices under any cache-write rule (e.g. GPT-6 Luna (low)'s implied
output tokens are 5,838,874 against a published 5,823,065; Fable 5.2's input categories overrun
the published input total). The same outcome held for Fable 5.2 at v3.11.0 (scores.json), with an
empty registry. Registering a price record cannot fix this: a record only changes the outcome
when AA's cost reconciles with the record's prices *instead of* the displayed ones, and no
provider tariff read today differs from AA's displayed prices. E4c records this as a held/labels
matter for the release build, not a price-record matter; the registry's `review` text says so.
