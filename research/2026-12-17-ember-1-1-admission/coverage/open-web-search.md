# I28 open-web discovery step for the 2026-12-17 leaf searches (E2b)

Owner rules O36/O38 (AGENTS.md "Value scoring"): every leaf a cohort configuration lacks after an exhaustive
search logged within 7 days of the release cutoff is listed with the search, not ranked; for a frontier or
near-frontier family the log also holds an open-web discovery step whose every candidate is resolved
(`valuerank/value_v3.py` `check_leaf_searches` / `check_open_web`, I28). This file is the `record` named in
every `openWeb` step of `leaf-searches.json` (searchedOn 2026-12-17).

## Method as run (2026-12-17)

**Engine and run instant.** The step was run by the Mac session (Claude Code on the owner's Mac, the session that
launched the E2b lane) with its **WebSearch tool in standard mode**, from 2026-12-17T05:13:34Z to
2026-12-17T05:24Z (last query issued 05:23:53Z): all 90 distinct queries recorded in `leaf-searches.json` (three per configuration × leaf,
deduplicated in entry order, numbered Q1–Q90), every one run. Web content was treated as data. The per-query
reading is in `i28-websearch-log.md` (the run log, verbatim); every returned result link is a candidate in the
matching `openWeb.candidates` of `leaf-searches.json` (1,816 added, each with `foundBy`, `query` and a reason that
names its query and log group). E2b's executor had no WebSearch tool (bash only); its earlier attempts with
DuckDuckGo (bot challenge), Bing (unusable results) and Brave (HTTP 429) yielded no candidates and are superseded
by this run.

**Result.** No query surfaced an exact-configuration value of any missing leaf from any publisher. No result came
from the six board domains beyond the boards already read in full on 2026-12-17 (E2a capture). Every candidate is
`resolution: "reject"`. The nearest calls, resolved explicitly:

- **Claude Opus 5.5 × Argo-Bench** (Q89–90): shattered.io, a secondary write-up citing arXiv:2610.02122, reports
  34.8% pass / 59.5 average on 210 tasks with no effort stated. The value matches no row of the board as read
  2026-12-17 (XH 58.2616 is the highest Opus 5.5 rung; the board has no max rung), so it cannot be attributed to
  the exact configuration (max). Rejected; nothing transferred (O36).
- **GPT-6.1 Sol × LiveBench** (Q79–80): aiagentstore.ai gives 81.6 "at max thinking settings"; respan.ai and
  apxml restate LiveBench values. The entry is effort medium; the board's max row (81.17) is not transferred
  (O36); aggregator restatements. Rejected.
- **Claude Haiku 5.5 × LiveBench** (Q66–67): aiagentstore.ai's 67.9 is the max-effort row, question set
  2026-06-25 (not release 20261106). Rejected (O36, version).
- **Gemini 4 Neon × LiveBench** (Q54–55): fourweekmba restates the board's xhigh row (87.44); the entries are
  medium / high. Rejected (O36).
- **Claude Fable 5.2 × LiveBench** (Q57–58): The Aggregate's coding-category values are another leaf with no
  effort stated. Rejected.
- Aggregator restatements of other leaves (benchlm, stork.ai, apidog, aitoolsreview: VulcanBench, Bug Hunt,
  Terminal-Bench 4.0) are not the searched leaf and defer to the first-party board captures. Rejected.

The direct fetches of the live boards below (E2b, 2026-12-17) corroborate the same reading:

   | URL | Status | Bytes | Gap-relevant finding (count in body) |
   |---|---|---|---|
   | https://vulcanbench.com/leaderboard.html | 200 | 86,292 | "muse ember 1.1" ×10; "gpt-6.3" ×0; "hy4 flash" ×0 |
   | https://vulcanbench.com/benchmarks/swe-v4-muse-ember11-v336.html | 200 | 66,789 | "muse ember 1.1" ×36 (the Ember 1.1 v4 report; no GPT-6.3 / Hy4 Flash report) |
   | https://bughunt.productcompass.pm/data/benchmark.json | 200 | 1,160,519 | "gpt-6.3" ×38; "muse ember 1.1" ×31; "hy4 flash" ×0 |
   | https://argo-bench.com/ | 200 | 116,343 | "gpt-6.3" ×6; "muse ember 1.1" ×4; "hy4 flash" ×0 |
   | https://aicodingdaily.com/leaderboard | 200 | 460,346 | "gpt-6.3" ×10; "muse ember 1.1" ×4; "hy4 flash" ×4 |
   | https://www.tbench.ai/ | 200 | 220,513 | "gpt-6.3" ×2; "muse ember 1.1" ×1; "hy4 flash" ×1 |
   | https://livebench.ai/ | 200 | 887 | landing page only (data read from the release files in the E2a capture) |

## Queries recorded (per family × leaf; standard mode)

`leaf-searches.json` records three queries per (configuration, leaf), generated from the family display name
and the leaf's board, e.g. for Muse Ember 1.1 × Argo-Bench:

1. `"Muse Ember 1.1" Argo-Bench benchmark`
2. `"Muse Ember 1.1" Argo-Bench score results`
3. `"Muse Ember 1.1" site:vulcanbench.com OR site:bughunt.productcompass.pm OR site:livebench.ai OR site:aicodingdaily.com OR site:argo-bench.com OR site:tbench.ai`

The same three forms were used for every family (GPT-6 Luna, GPT-6.1 Terra, GPT-6.1 Sol, GPT-6.2 Sol,
GPT-6.2 Astra, GPT-6.3 Astra, Claude Fable 5.2, Gemini 4 Neon, Gemini 4 Carbon, Claude Opus 5.5,
Claude Haiku 5.5, Muse Ember, Muse Ember 1.1, Tencent Hy4 Flash) × every missing leaf. The search engines
above were those attempted for this query set; the resolvable evidence is the direct-fetch table plus the
full-board re-reads (each board searched in full at the exact model name and effort), which is the exhaustive
member of the search the brief requires ("the board itself, the model's own pages, and … the I28 open-web
step"). The model's own pages are the AA model pages (E1 capture, 2026-12-17, all 38) plus, for Ember 1.1,
Meta's Muse pages surfaced by the (unusable) Bing results (`https://muse.ai/`, `https://platform.muse.ai/`) —
provider marketing pages carrying no benchmark value for any of these leaves; rejected as not a benchmark
publication for the exact configuration.

## Candidates and their resolutions

Every candidate in `leaf-searches.json` carries `resolution: "reject"` with a reason (no `register` candidate
arose: no new publisher of any leaf for an exact configuration was found, so no registry addition is proposed).
The recurring candidates, resolved once here and per-entry in the JSON:

- **The board itself** (each leaf's own board URL): rejected as not the exact configuration where the board
  holds the model only at other efforts (nothing transferred, O36), or holds no row for the model at all.
- **VulcanBench Frontier v5** (`https://vulcanbench.com/leaderboard.html`): rejected for every VulcanBench gap —
  v5 is draft data at top effort only and is not the v4 leaf (O230).
- **LiveBench `muse-ember-1.1` / `gpt-6.3-astra` (max) rows** for the 1.0 / non-max configurations: rejected —
  a different version, or the wrong effort; nothing transferred (O36).
- **Bug Hunt `Hy4 Preview` (default)** for Tencent Hy4 Flash: rejected — a different model and effort.
- **Argo-Bench Muse Ember 1.1 low–xhigh rungs** for `muse-ember-1-1` (max): rejected — the board has no max
  rung (O231); the xhigh rung is not transferred.
- **Provider pages** (Meta's Muse pages; OpenAI/Google/Anthropic/Tencent model pages surfaced via search):
  rejected — marketing/docs pages publishing no value for these leaves at the exact configuration and effort.
- **tbench.ai rendered `(none)` row for Hy4 Flash** (in the coverage note, not a leaf-search entry, since
  Tencent Hy4 Flash's Terminal-Bench leaf comes from AA): not an exact match (AA effort is high), not transferred.

## What this does not claim

WebSearch returns the engine's top results for each query, not the whole web; a second publisher that no query
surfaces on 2026-12-17 is not excluded. The step's weight rests on (a) the full-board re-reads in the E2a captures,
(b) the model's own AA pages, (c) the direct fetches of the live boards, and (d) this WebSearch run of every
recorded query with every result resolved. No `register` candidate arose, so no registry addition is proposed.
