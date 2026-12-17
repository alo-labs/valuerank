# Price review for the 2026-12-17 cohort (E141/E170, E216) — E4b, 2026-12-17

Question (brief step 4): are AA's displayed prices for every cohort model the provider's standing
list price, or does AA's cost reconcile with a superseded or promotional tariff in force at the
cutoff? A price record is added only for such a tariff. Pages are archived in this folder
(`manifest.json` with SHA-256); AA's displayed prices are from `data/aa/aa_v432_snapshot.json`
(captured 2026-12-17T04:54:47Z), and reconciliation is `valuerank.value_v3.valuation_gate` with no
records (every page's Index category costs checked against its displayed prices).

## Result: no superseded/promotional record added; four banded records added by E366 (below)

AA's displayed per-1M (input/output) prices equal the standing short-band list prices read today. The failures to reconcile flat are **not** a payload inconsistency and not a display error: AA's category costs now price the providers' long-context band (E366, next section), so they reconcile exactly under the in-force banded tariff while displayed prices and token totals stand still. No superseded or promotional tariff is in force. Detail:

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

## E366 correction: eleven of the thirteen verify banded; Fable 5.2 stays unverified

The paragraph this section replaces called the failures an "AA-side cost/token inconsistency in the captured page
payload". That diagnosis is **wrong** and is corrected here (E366): between AA's 2026-12-03 and 2026-12-17 captures the
eleven flipped rows' category costs rose while displayed prices, Index and token totals stayed identical, because AA
now prices the providers' long-context band. Solving `sum_f c_f/p_f = T_in + (m_in - 1) L_in` and
`c_out/p_out = T_out + (m_out - 1) L_out` gives whole-number band tokens within [0, T] for GPT-6 Luna
low/medium/high/xhigh (OpenAI >272K, 2x/1.5x; Luna low `{input 9018063, output 31618}`), GPT-6.1 Sol base/medium
(same OpenAI band), Claude Haiku 5.5 low/medium/xhigh (Anthropic >100K, 5x/5x), and Muse Ember base/xhigh
(Meta >200K, 3x on every published category). Four in-force banded records are therefore registered in
`data/price_records.json` (evidence: `research/2026-12-17-ember-1-1-admission/e4e/prices/` plus `e4b/prices/` for
Anthropic; method and solves in `e4e/REPORT-PHASE-A.md`). A banded record cures a row exactly as E170's "with E157 band
and category demand" path allows: AA's cost reconciles with the banded tariff instead of the flat displayed vector.

Claude Fable 5.2 (base/high/xhigh) is the exception that proves the rule: the archived Anthropic page lists
`longContext: null` for it (no provider page shows long rates), and its band equations give non-integers and a
negative L_out under any trial band, so no record is registered and it stays "valuation basis unverified" (it was
unverified already on main). Muse Ember 1.1 publishes no long-context rates and reconciles flat. With the banded
records joined, a14 was re-frozen in place and the E20 clip gate clears on all three rankings
(`e4e/REPORT-PHASE-B.md`); no gate state was edited.
