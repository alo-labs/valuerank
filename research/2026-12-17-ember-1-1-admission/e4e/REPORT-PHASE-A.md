# E366 phase A report: banded (long-context) valuation verified against the in-force tariff

Executor lane E4e phase A (branch `claude/project-thread-kdy18n`). No AA or benchmark-board
page was read; evidence is only the archived provider pages (`e4e/prices/` from the Remote
Control session, commit 48d4adac, plus `e4b/prices/` for Anthropic). Phase B (re-freeze,
regen, ledger/AGENTS/draft text) is deliberately not started.

## Records registered (4, in `data/price_records.json`, kind=banded)

One in-force record per model line, each with threshold, short and long price vectors per
category, AA slug scope, source file + sha256 and observedAt. The e4e evidence view of the
same records (plus the lines not registered) is `banded-price-records.json` beside this report.

| Record id | Threshold | Short -> Long (input / cacheRead / cacheWrite / output, per 1M) | AA slugs | Source (sha256) |
|---|---|---|---|---|
| `openai-gpt-6-luna-banded-2026-12-17` | 272,000 | 0.10/0.01/0.125/0.50 -> 0.20/0.02/0.25/0.75 (2x / 1.5x) | gpt-6-luna-low, -medium, -high, -xhigh | `e4e/prices/openai-pricing-data.Y2R97SI_.js` map `r` key `standard` (`000ed6ba…`); short + 272K rule in `openai-developers-api-pricing.html` (`aea4d3e4…`) |
| `openai-gpt-6-1-sol-banded-2026-12-17` | 272,000 | 2/0.10/2.5/10 -> 4/0.20/5/15 (2x / 1.5x) | gpt-6-1-sol, gpt-6-1-sol-medium | same OpenAI module |
| `anthropic-claude-haiku-5-5-banded-2026-12-17` | 100,000 | 0.10/0.01/0.125/0.50 -> 0.50/0.05/0.625/2.5 (5x) | claude-haiku-5-5-low, -medium, -xhigh | `e4b/prices/anthropic-pricing.html` (`be5b5df5…`), embedded `longContext` + rendered >100K rows |
| `meta-muse-ember-1-0-banded-2026-12-17` | 200,000 | 0.10/0.004/0.10/0.50 -> 0.30/0.012/0.30/1.50 (3x) | muse-ember, muse-ember-xhigh | `e4e/prices/meta-dev-pricing-rate-limits.html` (`bdd3776e…`) |

Discrepancy with the brief's Why (flagged, not followed): the brief relayed Muse Ember at
"m_in 2, m_out 1.5", but the archived Meta page shows 3x on every published category, and
3/3 solves both Ember rows exactly while 2/1.5 leaves the base row non-integer on input.
The page's rates were registered. Meta publishes no cache-write row: the short cacheWrite
follows AA's displayed rule (input rate; creator `meta` carries no premium) and the long
cacheWrite applies the same published 3x — recorded in the record's source note.

## Rows that now verify (11 of the 13 unverified)

Against the committed 2026-12-17 snapshot (`data/aa/aa_v432_snapshot.json`,
2026-12-17T04:54:47Z) through `valuation_gate` with the registered records joined as
`assemble` joins them: GPT-6 Luna low/medium/high/xhigh, GPT-6.1 Sol base/medium,
Claude Haiku 5.5 low/medium/xhigh, Muse Ember base/xhigh — all "compatible as captured"
with whole-number `impliedBandTokens` in [0, T] and the record id on the outcome. Luna low:
`{input 9018063, output 31618}` as the brief requires. All other cohort rows still verify
flat with no band tokens. Without its record Luna low stays unverified (tested).

## Rows still unverified (3)

Claude Fable 5.2 base/high/xhigh. The archived Anthropic page lists Fable 5.2 with
`longContext: null` — no provider page shows long rates, so per the brief no record is
registered for it. Its band equations under any trial band give non-integer L_in and a
negative L_out (tested with a trial 2/1.5 band). It stays "valuation basis unverified"
and can never be an anchor reference on this evidence.

Not registered, no row affected: Muse Ember 1.1 (page states no long-context rates; it
already reconciles flat) and the other OpenAI Standard Long lines (GPT-6.3/6.2 Astra,
GPT-6.2 Sol, GPT-6.1 Terra), which no flipped row scopes.

## Code and tests

- `valuerank/value_v3.py`: `reconciles_banded(page, record)` solving
  `sum_f c_f/p_f = T_in + (m_in - 1) L_in`, `c_out/p_out = T_out + (m_out - 1) L_out`;
  `valuation_gate` tries in-force banded records after the flat check and before
  superseded records; the compatible outcome carries `impliedBandTokens` and the record
  id (every gate outcome now carries `impliedBandTokens`, null when flat/not applicable).
  Differing input multipliers return unidentified (None) declared or not (E157: the band
  split across categories is unpublished — see the report note in TDD-LOG). The two small
  scope joins in `assemble` (banded records scope by `aaSlugs`, superseded by `aaSlug`)
  are the only other change; nothing else changes.
- Integer tolerance: relative 1e-9 with a 1e-6-token floor (rationale in the test module
  docstring and TDD-LOG): exact solves land within ~1e-6 tokens of an integer, Fable's
  ~0.15–0.85 tokens away and negative.
- `tests/test_e366_banded_valuation.py` (15 tests): see TDD-LOG.md for red/green.
  Targeted run: `tests/test_e366_banded_valuation.py tests/test_value_v3.py` green.
  Coverage of the touched valuation functions is 100% (branch); the module-wide light
  run shows the same pre-existing uncovered lines as HEAD (97.06% → 97.16% on
  `value_v3.py` with only these two test files; the remainder is covered by the full
  suite on CI, and E4d owns the other lanes' failures).

Phase B must still re-freeze a14 with the now-eligible references and regenerate; until
then the committed `data/scores.json` releaseHold is unchanged by this phase.
