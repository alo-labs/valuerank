# DR-PLAN — Research plan (deep, default)

## Source classes

1. Code hosts: GitHub issues/PRs/discussions/commits/code search via `gh` (authenticated CLI) + GitHub REST/GraphQL via curl; specific repos: developing-today/code, luxdotdev/polaris, Simple-With-Us/Usage-Monitor, jeong-sik/masc, meta-models/muse-code-sdk.
2. Forums/social indexes: Arctic Shift Reddit API (subreddit-scoped, spaced); Hacker News Algolia API (recheck post-Stage-2 window only if needed); Mastodon public APIs; Bluesky public API (expect 403, log it); V2EX API; YouTube oEmbed/descriptions via public pages where reachable without login.
3. Blogs/newsletters/trackers: Qiita API, Zenn API, note.com search pages, Juejin/CSDN search pages (log 403s), aiusagelimits / aiplans.dev-style tracker sites, ToolColumn/Enjoy-type pages already known (check for updates only).
4. Official: dev.meta.ai product/help/pricing/changelog pages — only for flags/prices/multiples already established; re-archive if relied on in this run's report.
5. Web search fallback: Bing/DuckDuckGo HTML via curl (expect challenges; log, do not bypass); search engines are discovery aids, never evidence without archiving the landing page itself.

## Search strategy

- Start from Stage 2 open leads (exact issue/PR URLs) — verify first-hand in this run, do not trust summaries.
- Then gap channels in order: Arctic Shift (spaced, one request per bash call batch with sleeps), GitHub Discussions, YouTube, V2EX, Zhihu (curl search URL; expect 403), Qiita/Zenn/note/Juejin/CSDN, tracker sites.
- Query variants: "Muse Code" + Ember 1.1/1.0 + weekly/five-hour/limit/gauge/%/tokens; "muse usage" + Ember; weighted units (weekly_weighted_limit); tier names + Ember tokens. Japanese variants: Muse Code 週間 制限 Ember; Chinese variants: Muse Code Ember 额度  weekly — logged in queries.md.
- Exclusion applied at triage: NavHur/slopsubs and verbatim repeats; scaled-by-multiple figures; consumer Muse; Model API/OpenCode free routes without plan gauge.

## Mode rationale

Deep (not ultradeep): conflicting/negative evidence needs critique cycles and triangulation, but the question is a single-cell evidence hunt with a defined stop rule; 2 critique cycles per phases.yaml.

## Quality gates

- Archive every relied-upon page raw via arch.sh; log every query in queries.md; failures in not-reached.tsv (via arch.sh).
- Register sources/evidence with skill scripts (verbatim one-sentence quotes); claims extracted, then verify_claim_support --strict; resolve needs_review before delivery.
- Human checkpoint skipped (no user) — recorded in scope.md, handoff.md, decision-record.md.
