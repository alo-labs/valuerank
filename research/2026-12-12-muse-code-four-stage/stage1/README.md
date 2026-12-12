# Stage 1: web search (2026-12-12)

I ran 15 extended web searches and swept GitHub, Hacker News (Algolia) and Reddit (PullPush and Arctic Shift). Every page I relied on is under `archive/`, listed in `MANIFEST.tsv` with its URL, fetch time, SHA-256 and size. The searches are in `queries.md`. Pages that refused the fetch are in `not-reached.tsv`.

**Result:** I found one usable Ember reading per Ember version, both by one observer on one Everyday subscription. No cell has two independent readings, so the stop rule is not met and Stage 2 runs.

Prices are the brief's: Ember 1.1 at $0.07 input, $0.002 cached and $0.35 output per 1M tokens, and Ember 1.0 at $0.10, $0.004 and $0.50 per 1M.

## Part A: Ember readings

| # | Cell (version × tier × mode × unit) | Observer and source | Date, client | What moved the meter | Re-priced usage | Meter change | Allowance at list price | Flags |
|---|---|---|---|---|---|---|---|---|
| A1 | Ember 1.1 × Everyday ($5) × contributor (stated for the repo's Muse readings, not restated for this one) × **weekly** | NavHur/slopsubs (PedroNavHur): commit b41e13f9, 2026-12-09; `research/plans.md` at main | 2026-12-08, Muse Code (version not given) | 44 review sessions, clamped to `high` effort: 150.8M cached input, 7.9M fresh input, 2.68M output and reasoning | $0.3016 cached + $0.553 input + $0.938 output = **$1.79** (matches the source's own $1.79) | 35% → 63% of the week (28 points; whole-percent gauge, so 27-29) | **$6.40 a week** ($6.18-$6.64), so **$27.74 a month** at ×52/12, which is **5.55x** the $5 price (5.36-5.75x) | Inside the 1.1 promo window (12-08 to 12-15; see the note below). One observer. Mode flag: contributor not restated for this reading. |
| A2 | Ember 1.0 × Everyday ($5) × contributor × **five-hour** | NavHur/slopsubs PR 84 (merged 2026-11-17), commit dae6f3fa | 2026-11-16, Muse Code 1.4.20 (after the 11-09 launch, so O110 holds) | 10 runs of one prompt of about 39K input and a few hundred output tokens at `high` | About $0.00405 a run (39K × $0.10 + ~300 × $0.50 per 1M), so **$0.0405** in all. The source gives $0.004 a run. Cache state not given, so this is an upper bound. | 3% of the five-hour window (whole percent, so 2.5-3.5) | **$1.35 per five-hour window** ($1.16-$1.62). Stays in its own unit (O80/O82); not converted. | One observer. Cache unknown. Under 200K input, so no long-context rate. |

### Not used as Ember readings

- **slopsubs' weekly figure for Ember 1.0 ($4 a week).** This is the A2 five-hour reading times three, not a weekly reading. The ×3 comes from the weekly gauge rising a third as fast as the window across all of the repo's runs (mostly Wonder). It is a derived conversion, so O80/O82 exclude it.
- **slopsubs' High, Power and Maximum rows.** These are Everyday scaled by Meta's 5x/20x/80x multiples. That is the same model as O232, but it is not a measurement.
- **The linux.do thread 2849114 ("Muse Code subscriptions have a weekly limit").** A search summary says a user estimates the week at 2.5 to 3 five-hour windows. The page returned 403 to the fetch, so it is not archived and is not evidence (`not-reached.tsv`).
- **r/MuseAgent comment 19tv4km29ksro (2026-12-09).** It says the weekly bar "is climbing slower" since Ember 1.1, without numbers. Context only.

## O232 scaling of A1 (labelled, never used for concordance)

O232 lets one measured tier be scaled to the same model's other tiers by Meta's published multiples, 1x/5x/20x/80x, with a label.

| Tier | Price | Ember 1.1 monthly allowance at list price | Multiple of price | Basis |
|---|---|---|---|---|
| Everyday | $5 | $27.74 | 5.55x | **Measured** (A1) |
| High | $15 | $138.7 | 9.25x | O232-scaled from Everyday ×5 |
| Power | $50 | $554.9 | 11.10x | O232-scaled from Everyday ×20 |
| Maximum | $200 | $2,219 | 11.10x | O232-scaled from Everyday ×80 |

A2 scales the same way in five-hour units: High $6.75, Power $27.0 and Maximum $108 per window (O232-scaled, single observer).

## The 1.1 free week and the plan meter

- Meta's pricing page (`archive/meta-pricing-rate-limits.html`) says 1.1 is free "on Model API" from December 8 until 11:59pm PT on December 15. The free week is not stated for Muse Code plans.
- aipromonow and 9to5mac say 1.1 is free "on Muse Code" too. eesel says only on Model API.
- A1 shows the plan's weekly gauge moving on 1.1 on 12-08, so in practice 1.1 drew on the plan allowance during the free week.
- I price A1 at the post-promo list rate, as the brief says. Whether a reading taken inside the promo week counts is the owner's call (brief, "Ember 1.1 introductory week").

## Meta's own statements (archived)

- `meta-muse-ember-docs.html`: every Ember version is in Muse Code on pay-as-you-go and with any subscription. A 1.0 request over 200K input tokens is billed at long-context rates and, on a subscription, "uses your plan's usage faster". The 1.1 rows carry no long-context rate.
- `meta-subscriptions.html`: there is one allowance, shared by coding, image generation and 3D assets, with a five-hour allowance and a weekly allowance. Subscriptions default to contributor mode, which gives more usage. No numbers are given for either allowance.

## Per-cell verdicts

| Cell | Readings | Verdict |
|---|---|---|
| Ember 1.1 × Everyday × weekly | 1 (A1) | Not sufficient: needs a second independent observer |
| Ember 1.0 × Everyday × five-hour | 1 (A2) | Not sufficient, and a five-hour reading never stops the ladder |
| Ember (either version) × High, Power or Maximum | 0 measured | Only O232-scaled figures, which never count toward concordance |
| Spark 1.3 and Wonder | Evidence only (brief) | Not re-swept here. Huryn's High reading of 2026-10-01 (phuryn/experiments) predates the window and has had no new commits since 2026-10-02. |

**Stop rule:** not met. Neither Ember version has a weekly or monthly pair on any tier, so Stage 2 runs. Its targets are a second weekly Ember reading on any tier, and the version and mode details for A1.

## Not reached, or nothing found

- `linux.do` (HTTP 403).
- X and Threads (login walls; not attempted).
- Hacker News: no Ember usage reading in comments since 2026-10-02.
- Reddit (PullPush and Arctic Shift): no Ember usage reading. PullPush ignored the date filter, so I filtered by date myself.
- GitHub issues on Ember 1.1 (CommandCodeAI/command-code 1212/1216/1219/1220, oh-my-pi 22354, agentworks 6479) are about behaviour and availability, not plan usage.
- carteakey/tokemon issue 48 and vertopolkaLF/codex-minibar issue 96 describe `muse usage` output in percentages and contain no Ember readings.

## Redacted archive copies (added 2026-12-12)

4 file(s) in this stage are redacted copies, not the bytes fetched; they are listed in `../REDACTIONS.tsv`. Credential-shaped strings in these public pages (API-key, JWT, AWS-key and Bearer-token patterns) are replaced by `[REDACTED-credential-shaped]`, so nothing credential-shaped is committed. In `MANIFEST.tsv`, `sha256_at_fetch` and `bytes_at_fetch` are the hash and size recorded when each page was fetched, and `sha256_committed` and `bytes_committed` are those of the file in this repository. The `redaction` column points to the row in `REDACTIONS.tsv`. The original bytes are not committed and were not kept: these pages were not under git when they were redacted.

The first redaction pass used a pattern that was too broad, and it also replaced harmless text, mostly URL and file-name slugs containing `sk-`, such as `…-ri[sk-…]` and `0001-aa-ta[sk-…]`. `REDACTIONS.tsv` counts these per file in `false_positive_spans`. I re-fetched every redacted page. Five came back byte-identical to the fetch-time hash and were restored, then redacted again with a stricter pattern only where real matches remained. The rest change between fetches (search results, tag feeds, listings), so their over-redacted slugs can't be restored exactly. A rebuild that would have put the matched strings back was deliberately not done.

Readings check: no figure used in any reading comes from a redacted span. The slopsubs reading sources (PR #84: `stage1/archive/slopsubs-pr84.*`; commit b41e13f9: `stage1/archive/slopsubs-commit-b41e13f9.json`, `stage2/archive/gh-slopsubs-commit-b41e13f9.json`, `slopsubs-plans-b41e13f9.md`, `slopsubs-muse-caps-b41e13f9.ts`) carry no redaction and match their fetch-time hashes. The redacted spans in `gh-slopsubs-issues-all.json` and `gh-slopsubs-pulls-all.json` are the file name of an ADR document, not a figure.
