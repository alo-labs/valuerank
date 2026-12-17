# Claude plan allowances from Wokey (O235): archived evidence

Owner decision O235 (Shafqat, 2026-12-17 04:13 UTC): "Yes pls and also update the Claude allowance as per Wokey reports, which is now corroborated by our own analysis". See AGENTS.md, "Subscription allowance value-multiple evidence".

## Archived pages (O165)

Fetched with `curl -sL` on 2026-12-17 at 05:56:55Z (HTTP 200; response `date` header Thu, 17 Dec 2026 05:56:55 GMT). Both pages carry "Data updated 2026-12-14".

| File | URL | Bytes | SHA-256 |
|---|---|---:|---|
| claude-max-limits.html | https://wokey.ai/claude-max-limits | 101960 | af0fc4447c6f5615092b474d1c21260c1c3d179a49dbf09f59f24ea33c6530e9 |
| claude-pro-vs-max.html | https://wokey.ai/claude-pro-vs-max | 100755 | 527706d87c3424557b385b0f937b0ca8317c229ace4a395b66a4e532b89b6ec4 |

## Quoted spans (page text after removing markup; the pages use an en dash in ranges)

| Plan | Quoted span | Where | Normalised (hyphen) |
|---|---|---|---|
| Claude Ultra (Max 20x), $200/mo | `$1,974 ($1,779–$2,098), ≈ $8,554/mo 43× 169M 14.1M $514 (≈ 3.8 a week) 25 2026 12/07 – 12/14` | both pages, "Measured weekly limit by plan" table | $1,974 ($1,779-$2,098), 25 accounts, 12/07-12/14 |
| Claude Max (Max 5x), $100/mo | `$785 ($741–$826), ≈ $3,400/mo 34× 103M 6.2M $63 (≈ 12 a week) 10 2026 11/30 – 12/07` | both pages | $785 ($741-$826), 10 accounts, 11/30-12/07 |
| Claude Pro, $20/mo | `$205 ($193–$213), ≈ $888/mo 44× 25.3M 2.6M $27 (≈ 7.5 a week) 49 2026 12/07 – 12/14` | claude-pro-vs-max only | $205 ($193-$213), 49 accounts, 12/07-12/14 |
| Freshness | `Data updated 2026-12-14` | both pages | Data updated 2026-12-14 |

The pages also state the middle halves in prose ("the middle half of Claude Pro accounts sits between $193–$213 (±6%); ... Claude Max (Max 5x) ... $741–$826 (±6%); ... Claude Ultra (Max 20x) ... $1,779–$2,098 (±10%)").

## How ValueRank uses them

- Weekly medians: Pro $205 (n=49, week 2026-12-07..14), Max 5x $785 (n=10, week 2026-11-30..12-07), Max 20x $1,974 (n=25, week 2026-12-07..14). Monthly = weekly x 52/12: $888.33, $3,401.67, $8,554.00. Multiples on the fees: 44.4167x, 34.0167x, 42.77x.
- Priced at the median; the middle half is disclosed in the report fields, not as `valueMultipleLower`/`Upper`.
- Wokey's method (from its pages): limit changes on real subscription accounts behind its gateway against traffic served; priced at official API rates including cache reads and 5-minute and 1-hour writes, at one fixed traffic split; mixed-model, plan-level. Ultra's model mix is about Opus 5.5 50%, Fable 5.2 37%, other 13%.

## Owner's own measurement (corroboration)

Copied unchanged from ~/projects/agents-env (commit ea7f741, "what still separates the Claude plan figures from Wokey's"):

- `2026-12-17-claude-plan-value.md` (omni/research/): sha256 4b51b962f4b5efb48128daebeea02dadf0d790ab043238cdc7df583e59ed4c81
- `2026-12-17-claude-allowance-measurement.md` (claude/research/): sha256 0ab1f9ecfb58837a370c27cce706b47dfed5d54236bb3207cefcb5287e26be64

Reading: Ultra (sourcevo) about $1,630-1,860 a week after two corrections, 6-17% below Wokey's $1,974 (holds only if a 1-hour cache write counts about twice an input token against the limit, which no public source confirms); Max (gmail) about $890 a week, a floor, 13% above Wokey's $785 (a single account; cloud sessions unmeasured). No Pro reading: Pro rests on Wokey alone. The note also records that Fable has its own weekly sub-cap (sourcevo's Fable weekly read 45% with $252 of measured Fable, so at least about $560 a week of Fable list value).

## Checks and caveats

- O86 concordance (largest lower <= 1.20 x smallest upper) holds on Max and Ultra between Wokey's middle half and the owner's reading. The O218 Ultra user-report pair (WuM1ha1nho $2,000-2,800, gianfrugo $2,600-2,618) is O86-discordant with the owner's sourcevo reading (2,600 > 1.2 x 1,860), so that route is excluded.
- Wokey's Max data week (11-30..12-07) straddles the 2026-12-03 cutoff; its Pro and Ultra weeks (12-07..14) and the page date (2026-12-14) are after it. O235 admits the evidence by owner decision without moving the cutoff (as O203 and O234).
- Wokey's traffic split (about 92.8% cache reads, Claude Code traffic, week to 2026-11-02) is fixed across plans.
