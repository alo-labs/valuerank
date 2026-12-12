# DR-TRIANGULATE — Triangulation

Admiralty-style grades: source reliability (A primary-verified … F unknown) / information credibility (1 confirmed … 6 untestable). Core null claim triangulated across independent channel classes; no claim rests on a repeat of slopsubs.

| Claim | Sources | Grade | Verdict |
|---|---|---|---|
| Masc Ember 1.0 session: tokens known, gauge 3%/1% before and after (delta zero) | masc PR #54694 API + HTML archives [1] | A1 (author's own session journal + usage reads) | Supported verbatim; tier unstated noted as gap |
| Polaris Everyday Ember 1.1 turn verified, no delta pair | polaris PR #148 [4] | A2 | Supported; absence-of-pair is a property of the PR body read in full |
| Developing-today High weighted limits 100e9 / 300e9, weekly 8.83% 2026-10-27, no model | devtoday #1167 + #1301 + exporter source [2][3] | B1 (operator's own console reads; pooled account) | Supported for weighted units; contradicted for Ember attribution (no model) |
| Usage-Monitor 2026-12-08 weekly 64%, 5h 0% used, no model | UM PR #2136 [5] | B2 | Supported as gauge snapshot; free-week flag applies |
| Meta free week is Model-API-scoped; no absolute weekly size published | pricing page [6], product page [7], tracker [9] | A1 / B2 | Supported; tracker corroborates official silence |
| Metering fix 2026-10-12 22:31 UTC, Wonder-scoped wording | Wang fxTwitter JSON [8] | B1 (mirror; text + timestamp in JSON) | Supported as flag basis |
| No qualifying reading in gap channels | Arctic Shift [10], Mastodon [11], HN [12], Qiita/Zenn/note/Juejin/CSDN/YouTube/V2EX/trackers (MANIFEST) | B3 (negative evidence; timeouts logged) | Null within searched channels; not-reached list bounds the claim |

Contradictions flagged: (1) masc zero-delta vs slopsubs A2 3% five-hour movement for ~$0.04 — different tiers (unstated vs Everyday), different loads, whole-percent rounding; not a contradiction, a bound-vs-measurement distinction (see critique). (2) Weighted-unit fixture conflicts from Stage 2 (20e9 vs 400e9 window limits) remain unresolved; this run relies only on the live-console High pair, not fixtures.
