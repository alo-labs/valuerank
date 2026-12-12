# Stage 2: deep-research (anthropic-skills:deep-research)

## Deviation: an Opus High start, stopped and voided

At 14:20Z on 2026-12-12 I started the three Stage 2 researchers at Opus High (Pi, `--freehand`). That broke the ladder rule. Research is a medium-tier task, so every helper starts at the first rung, Haiku Max, and moves up only after a failed review at the rung below.

At 14:22Z I stopped all three, after about a minute's work. Their logs are kept in `runs/voided-opus-high/` and none of their output counts as a Stage 2 result. The three files they archived stay in `archive/` as prior material: `gh-slopsubs-commit-b41e13f9.json`, `slopsubs-muse-caps-b41e13f9.ts` and `slopsubs-plans-b41e13f9.md`. All three restate the Stage 1 slopsubs source.

I then restarted Stage 2 at Haiku Max (plain Pi), with the same three briefs (`prompt-*.txt`).

## Haiku Max round (14:22Z to 16:59Z)

- **social: passed review.** It wrote `research_notes/.../social.md`. It found no qualifying second Ember reading; its closest readings are Spark or Wonder, or name no model.
- **code_hosts and official: failed review.** Both runs ended without writing a notes file: official at about 14:54Z and code at about 15:58Z, each on a progress message mid-task. Their progress messages are kept as `runs/researcher-{code,official}-haiku-max.progress.md`. Their archived pages stay in `archive/` and are listed in `MANIFEST.tsv`.

## Sonnet High round (from 17:04Z)

Under the ladder rule, I reran the two failed lanes one rung higher, at Sonnet High (plain Pi). Each was given the earlier run's progress messages and archive and told to verify every lead itself. The briefs are `prompt-{code,official}-sonnet.txt`.

**Social lane review (17:12Z): pass.** `social.md` answers the brief. It states the null result plainly, puts each near-miss in a table with the reason it fails, flags the readings from around 10-12 for timing, keeps consumer Muse figures out, records Meta's tier multipliers, and lists its coverage gaps and the requests that failed.

**Ladder change (owner, 17:07Z):** from the next helper on, Ember 1.1 Max (Pi `--freehand`, `omniroute/free-first`) is the first rung and the floor. The two Sonnet High reruns that were already running finish as they are.

**Sonnet High round reviews (17:27Z): both pass.** `code_hosts.md` and `official.md` each answer their brief. Each states the null result for a second observer, gives every near-miss with the reason it fails, marks inferences as inferences, and lists coverage gaps. New context from them: jeong-sik/masc#54694 is an Ember 1.0 session where the gauge did not move (window 3%, weekly 1% before and after). developing-today/code#1167 is a High weekly reading of 8.83% of a 300e9 "weighted units" limit, with no model. Alexandr Wang's X post of 2026-10-12 22:31Z dates the metering fix. Meta's free Ember 1.1 week applies to API pricing only.

**Report (17:29Z).** Written at Ember 1.1 Max (`omniroute/free-first`, Pi `--freehand`) to `reports/Muse Code Ember allowance readings.md`. I checked it against the notes and against Stage 1, and it passes. The 35%→63% gauge move for $1.79 gives $6.40 a week and $27.74 a month. The Ember 1.0 reading of $1.35 per five-hour window is not converted. Higher tiers are labelled O232-scaled and kept out of concordance. Pre-fix readings are flagged.

**Stop rule after Stage 2: not met.** No second independent observer has an Ember 1.1 or 1.0 weekly or monthly reading on any tier. Going on to Stage 3.

## Redacted archive copies (added 2026-12-12)

21 file(s) in this stage are redacted copies, not the bytes fetched; they are listed in `../REDACTIONS.tsv`. Credential-shaped strings in these public pages (API-key, JWT, AWS-key and Bearer-token patterns) are replaced by `[REDACTED-credential-shaped]`, so nothing credential-shaped is committed. In `MANIFEST.tsv`, `sha256_at_fetch` and `bytes_at_fetch` are the hash and size recorded when each page was fetched, and `sha256_committed` and `bytes_committed` are those of the file in this repository. The `redaction` column points to the row in `REDACTIONS.tsv`. The original bytes are not committed and were not kept: these pages were not under git when they were redacted.

The first redaction pass used a pattern that was too broad, and it also replaced harmless text, mostly URL and file-name slugs containing `sk-`, such as `…-ri[sk-…]` and `0001-aa-ta[sk-…]`. `REDACTIONS.tsv` counts these per file in `false_positive_spans`. I re-fetched every redacted page. Five came back byte-identical to the fetch-time hash and were restored, then redacted again with a stricter pattern only where real matches remained. The rest change between fetches (search results, tag feeds, listings), so their over-redacted slugs can't be restored exactly. A rebuild that would have put the matched strings back was deliberately not done.

Readings check: no figure used in any reading comes from a redacted span. The slopsubs reading sources (PR #84: `stage1/archive/slopsubs-pr84.*`; commit b41e13f9: `stage1/archive/slopsubs-commit-b41e13f9.json`, `stage2/archive/gh-slopsubs-commit-b41e13f9.json`, `slopsubs-plans-b41e13f9.md`, `slopsubs-muse-caps-b41e13f9.ts`) carry no redaction and match their fetch-time hashes. The redacted spans in `gh-slopsubs-issues-all.json` and `gh-slopsubs-pulls-all.json` are the file name of an ADR document, not a figure.
