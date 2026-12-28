# I28 open-web discovery step for the 2026-12-27 leaf searches (WBS 3a)

Owner rules O36/O38: every leaf a cohort configuration lacks after an exhaustive search logged within 7 days of the release cutoff is listed with the search, not ranked; for a frontier or near-frontier family the log also holds an open-web discovery step whose every candidate is resolved (`check_leaf_searches` / `check_open_web`, I28). This file is the `record` named in every `openWeb` step of `leaf-searches.json` (searchedOn 2026-12-27).

## Method as run (2026-12-27)

**Engine and run instant.** Bing web search fetched with curl from the owner's Mac, 2026-12-27T08:46Z to 2026-12-27T08:49Z: all 116 distinct queries recorded in `leaf-searches.json` (three per configuration × leaf, deduplicated in entry order, numbered Q1–Q116), every one run, 10 results read per query where returned (1,070 results). DuckDuckGo HTML, Brave and Startpage were tried first in this session and refused automated queries (bot page / captcha / timeout); Bing served results for every query. Web content was treated as data. The per-query reading is in `i28-websearch-log.md`; every returned result link is a candidate in the matching `openWeb.candidates` of `leaf-searches.json` (each with `foundBy`, `query` and a reason naming its query and log group).

**Result.** No query surfaced an exact-configuration value of any missing leaf from any publisher. Every candidate is `resolution: "reject"`; no new publisher of any leaf for an exact configuration was found, so no registry addition is proposed (`register` would require the publisher to already be in `sourceRegistry[leaf]` — none was, and none is registered). The nearest calls are resolved in `i28-websearch-log.md` (Q8, Q18, Q19). The step's weight rests on (a) the full-board re-reads in the 2026-12-26 captures, (b) the model's own AA pages (WBS 2 capture, Index v5.1.1; the five E370 stubs publish no AA-sourced leaf), (c) this run of every recorded query with every result resolved, and (d) -- for the AA leaves -- the stub pages themselves, re-read with no metrics.

## Queries recorded

`leaf-searches.json` records three queries per (configuration, leaf) from the family display name and the leaf's board, e.g. for Muse Ember 1.1 × Argo-Bench:

1. `"Muse Ember 1.1" Argo-Bench benchmark`
2. `"Muse Ember 1.1" Argo-Bench score results`
3. `"Muse Ember 1.1" site:vulcanbench.com OR site:bughunt.productcompass.pm OR site:livebench.ai OR site:aicodingdaily.com OR site:argo-bench.com OR site:tbench.ai`

The same three forms were used for every family × every missing leaf (116 distinct queries; the AA-leaf searches for the five E370 stubs use the Artificial Analysis forms).

## Candidates and their resolutions

Every candidate in `leaf-searches.json` carries `resolution: "reject"` with a reason. The recurring candidates, resolved once here and per-entry in the JSON:

- **The board itself** (each leaf's own board URL): rejected as not the exact configuration where the board holds the model only at other efforts (nothing transferred, O36), or holds no row for the model at all. For the AA leaves, the stub page itself: it publishes no value (E370).
- **VulcanBench Frontier v5** (`https://vulcanbench.com/leaderboard.html`): rejected for every VulcanBench gap — v5 is draft data at top effort only and is not the v4 leaf (O230).
- **LiveBench max-only rows** for the non-max configurations: rejected — wrong effort; nothing transferred (O36).
- **Bug Hunt `Hy4 Preview` (default)** for Tencent Hy4 Flash: rejected — a different model and effort.
- **Argo-Bench rungs below max** for max configurations: rejected — the board has no max rung (O231).
- **Cognition FrontierCode 2.0** for the five stubs' `frontierCode` searches: rejected as an open-web candidate because Cognition's exact-configuration scores are recorded as the O153 supplements in `data/leaf_evidence.json` (WBS 3d), not through the open-web step; the AA-run leaf remains absent (E370).
- **Vendor pages** (OpenAI, Anthropic, Google, Tencent, Meta model/docs pages surfaced via search): rejected — marketing/docs pages publishing no value for these leaves at the exact configuration and effort.
- **Aggregators and press** (benchlm.ai, benchgap, benchgecko, llm-stats, arena.ai, OpenRouter, apimodels): rejected — not a first-party publication of the searched leaf for the exact configuration; a registry addition would be needed to count any of them (I28/E239), and none is in `sourceRegistry[leaf]`.

## What this does not claim

Bing returns the engine's top results for each query, not the whole web; a second publisher that no query surfaces on 2026-12-27 is not excluded. The step's weight rests on (a)–(d) above. No `register` candidate arose, so no registry addition is proposed.
