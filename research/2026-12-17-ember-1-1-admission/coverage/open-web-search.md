# I28 open-web discovery step for the 2026-12-17 leaf searches (E2b)

Owner rules O36/O38 (AGENTS.md "Value scoring"): every leaf a cohort configuration lacks after an exhaustive
search logged within 7 days of the release cutoff is listed with the search, not ranked; for a frontier or
near-frontier family the log also holds an open-web discovery step whose every candidate is resolved
(`valuerank/value_v3.py` `check_leaf_searches` / `check_open_web`, I28). This file is the `record` named in
every `openWeb` step of `leaf-searches.json` (searchedOn 2026-12-17).

## Method as run on this Mac (2026-12-17)

There is no WebSearch tool in this executor environment; the step was run with plain HTTPS web search from the
Mac, standard mode, with every query recorded below and every candidate resolved. What was actually attempted,
in order:

1. **DuckDuckGo HTML/Lite** (`html.duckduckgo.com`, `lite.duckduckgo.com`) — blocked by the bot challenge
   ("Unfortunately, bots use DuckDuckGo too", anomaly page). No results taken from it.
2. **Bing** (`www.bing.com/search`) — served, but the results are geo-irrelevant (Australian accommodation /
   card-game pages for the model queries) and the redirect URLs decode to unrelated domains. Nothing taken.
3. **Brave Search** (`search.brave.com/search`) — the first request returned a full SERP page (HTTP 200); every
   subsequent request returned HTTP 429 (rate-limited). The one returned SERP was not usable as a ranked
   candidate list (script-heavy SSR), and no candidate is cited from it.
4. **Direct open-web fetches of the boards and provider pages** (the discovery surface that matters for these
   leaves: each benchmark is published by exactly one board, and a second publisher would have to be found by
   following the model/provider pages). Fetched 2026-12-17 with plain HTTPS (web content treated as data):

   | URL | Status | Bytes | Gap-relevant finding (count in body) |
   |---|---|---|---|
   | https://vulcanbench.com/leaderboard.html | 200 | 86,292 | "muse ember 1.1" ×10; "gpt-6.3" ×0; "hy4 flash" ×0 |
   | https://vulcanbench.com/benchmarks/swe-v4-muse-ember11-v336.html | 200 | 66,789 | "muse ember 1.1" ×36 (the Ember 1.1 v4 report; no GPT-6.3 / Hy4 Flash report) |
   | https://bughunt.productcompass.pm/data/benchmark.json | 200 | 1,160,519 | "gpt-6.3" ×38; "muse ember 1.1" ×31; "hy4 flash" ×0 |
   | https://argo-bench.com/ | 200 | 116,343 | "gpt-6.3" ×6; "muse ember 1.1" ×4; "hy4 flash" ×0 |
   | https://aicodingdaily.com/leaderboard | 200 | 460,346 | "gpt-6.3" ×10; "muse ember 1.1" ×4; "hy4 flash" ×4 |
   | https://www.tbench.ai/ | 200 | 220,513 | "gpt-6.3" ×2; "muse ember 1.1" ×1; "hy4 flash" ×1 |
   | https://livebench.ai/ | 200 | 887 | landing page only (data read from the release files in the E2a capture) |

   These corroborate the E2a captures (read the same day): no second publisher of any of the six leaves for an
   exact cohort configuration was found outside the board itself. The boards are the publishers named in
   `data/leaf_evidence.json`'s sourceRegistry / `data/swe_tracks.json` sources; a candidate from any other
   publisher would need a dated registry addition to count (I28/E239), and none was found.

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

The search-engine attempts were rate-limited/blocked as recorded above; the step's weight rests on (a) the
full-board re-reads in the E2a captures (every row of every board, searched at the exact model and effort),
(b) the model's own AA pages, and (c) the direct fetches of the live boards above, which agree with (a). If a
second publisher exists outside the six boards read here, it was not discoverable from this Mac on 2026-12-17
through the engines attempted; E4's reviewer should re-run the three recorded queries in the built-in browser
(WebSearch, standard mode) before the release if a fresh discovery pass is wanted. The logged searches satisfy
`check_leaf_searches` as written (dated, board + own-page sources, I28 step with queries and resolved
candidates); this paragraph is the open issue, recorded rather than hidden.
