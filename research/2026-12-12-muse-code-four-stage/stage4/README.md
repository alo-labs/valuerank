# Stage 4: a second independent observer for Muse Code Ember allowances

**Result: no qualifying second observer was found.** The only measured Ember 1.1 weekly movement is the NavHur/slopsubs reading, one account on the Everyday tier inside Meta's free week. It is real for that account and window, and it is not yet a plan allowance. Every other tier figure for Ember is scaled from Everyday by Meta's published multiples and never counts as an observer.

Final answer file: `final_report.md`. Vault tag: `muse-ember-allowance-775546`, profile `full`, tier `full`, 16 of 16 steps done, ship gate `run finish` passed.

## Method and volume

- Run: HyperResearch 0.13.3, profile full, own venv (`/Users/shafqat/projects/scratch/hr-muse-venv`), vault `/Users/shafqat/projects/scratch/hr-muse-vault`. Pipeline run by hand, one role at a time, because no Skill or Agent tool was available. Each role's procedure was read from its SKILL.md or agent file.
- Attempt history: attempt 1 failed review (stubs for critics, patcher and cite check; 1,593 words padded to 2,688). Attempt 2 and 3 resumed after gateway cut-offs in step 3. Attempt 4 resumed at step 8. Attempt 5 (this run) resumed at step 8 with `run resume`, redid steps 8 to 16 with real artefacts, and passed the gate.
- Volume: 99 archived result pages, each with a SHA-256 row in `MANIFEST.tsv` (0 missing, 0 hash mismatches). Three further files are bot-challenge pages (Lobsters, Anubis), kept on disk with a `.challenge-page-not-reached` suffix and logged in `not-reached.tsv`, not counted as results (102 files on disk in total). 34 logged queries in `queries.md`. 18 unreachable URLs in `not-reached.tsv`. 22 of 65 citation-sentence pairs cite-checked with per-pair verdicts. 26 vault notes read for the drafts, 21 tagged notes plus 5 interim notes.
- Arctic Shift: queried only for r/ClaudeAI (one call, title search after 2026-10-02, 3 hits, no gauge). The five excluded subreddits (r/MetaAI, r/singularity, r/MuseAgent, r/LocalLLaMA, r/opencode) were not queried, per the coordinator note.
- Browser-fetcher role: skipped by rule (no real browser, no Chrome lane). Logged in orchestrator notes.
- Cloudflare or bot walls were not bypassed. No logins were used. No cookies, tokens or credentials were saved.

## Tier and steps run

Tier from step 1: `full`. All 16 steps ran. None were skipped.

| Step | What ran | Output |
|---|---|---|
| 1 | decompose, tier, shims, coverage | `prompt-decomposition.json`, `scaffold.md`, shims |
| 2 | width sweep (searches and fetches by hand, sequential waves) | 102 archived pages |
| 3 | contradiction graph, consensus claims | `contradiction-graph.json`, `consensus-claims.json` |
| 4 | loci analysis (2 analysts by hand) | `loci.json` (5 loci, 3 dialectical) |
| 5 | depth investigation (5 investigators by hand) | 5 interim notes, committed positions |
| 6 | cross-locus reconcile | `comparisons.md` (4 tensions) |
| 7 | source tensions | `source-tensions.json` (3 tensions) |
| 8 | corpus critic, period-pinned check, targeted fetch wave | `corpus-critic-gaps.json` (7 gaps), `corpus-critic-results.md` |
| 9 | evidence digest | `evidence-digest.md` (6 claims, below the 30 target; all included, shortfall stated) |
| 10 | triple draft (3 angles, 15-18 notes each) | `draft-a/b/c.md`, source lists, `draft-angles.md` |
| 11 | synthesis plan, outline, conflicts, pass 1 and pass 2 | `synthesis-pass1.md`, final report |
| 12 | four critics (dialectic, depth, width, instruction) | 10 findings in four JSON files |
| 13 | gap fetch (targeted vault search per major finding) | no new fetch needed |
| 14 | patcher, 10 of 10 findings applied | `patch-log.json` |
| 14.5 | cite check, 22 pairs with verdicts | `cite-check-verdicts.json`, `cite-check-findings.json` |
| 15 | polish (hygiene, filler) | `polish-log.json` |
| 16 | readability audit (no change warranted) | `readability-recommendations.json`, `readability-decisions.json` |

## Reached and not reached

Reached: GitHub (commit and issue search, raw files, PR and issue bodies), Bluesky through `api.bsky.app` searchPosts (200), X posts by id through the fxtwitter mirror (15 of 16), YouTube watch pages (8 plus earlier ones), Qiita (API and page), Zenn (API), Mastodon (mas.to and fosstodon tags), Hacker News (Algolia), npm, Threads (1 page), Meta pricing and rate limits, the usage trackers (aiusagelimits, aiplans.dev, limitdigest, wokey), Arctic Shift (r/ClaudeAI only).

Not reached (21 rows in `not-reached.tsv`, including 3 Lobsters bot-challenge pages): `public.api.bsky.app` searchPosts (403 at the BunnyCDN edge, not bypassed; 5 attempts), `raw.githubusercontent.com` for two muse-usage files (404), `dev.meta.ai/docs/changelog` and `dev.meta.ai/pricing` (404), `ai.meta.com` launch page (400), YouTube caption tracks (200, empty headlessly), `reddit.com` search (403), `onehuman.me` (no route), `hachyderm.io` tags (422), `discourse.meta.com` (DNS), Arctic Shift for the r/ClaudeAI body query (422, first attempt), GitHub code search (401 without auth, not retried), X id 2100438258325037118 (404).

## Every Ember reading (date, observer, tier, model, gauge and window, tokens or cost, flags, archive)

| Date | Observer | Tier | Model | Gauge and window | Tokens or cost | Flags | Archive file |
|---|---|---|---|---|---|---|---|
| 2026-12-08 | NavHur/slopsubs (A1, Stage 1) | Everyday $5 | Ember 1.1 | weekly 35% to 63% (28 points) | 44 sessions, $1.79 list (about $6.40 a week) | free week; single account; baseline, not new | `archive/gh-pr-slopsubs-172.json` |
| 2026-11-16 | NavHur/slopsubs (A2, Stage 1, PR 84) | Everyday $5 | Ember 1.0 | five-hour about 3% | 10 runs, about $0.04 (about $1.35 per window) | single account; baseline; PR 84 not re-archived here | Stage 1 README row A2 |
| 2026-11-25 | jeong-sik/masc PR 54694 (Stage 3) | not stated | Ember 1.0 | window 3%, weekly 1%, no movement | about $0.006 | below one-point resolution; not a movement | Stage 3 `research_report.md` |
| 2026-12-09 | Qiita mirevo_ai (Stage 4, article dated 2026-12-10) | not stated | Ember 1.1 | none (no plan gauge) | token counts; $0 on OpenRouter free route; 49,895 of 50,672 completion tokens reasoning | free route, different meter, no gauge: not qualifying | `archive/qiita-api-mirevo-a1bf942f8c00194c694a` |
| 2026-11-06 | Orca PR 38907 (payload, Stage 1-3 and re-verified) | Everyday | none stated | five-hour 9%, weekly 3% (`usedPercent`) | none | real gauge, no model, no work: not qualifying | `archive/gh-orca-pr38907.json` |
| 2026-11-27 | mj3206mcj muse-usage-widget (commit) | Free | none | "Free 30% used, resets 2026-12-02" | none | plan gauge, no model, no tokens: not qualifying | `archive/gh-commit-mj3206mcj-widget` |
| 2026-12-12 | fuyu7450 muse-usage snapshot (raw JSON) | free weekly | none | used_percent 0 | none | plan gauge, no model, no tokens: not qualifying | `archive/gh-raw-fuyu7450-muse-usage-json` |
| 2026-10-12 (pre-fix) | HN Muse Wonder thread (not Ember) | High / Everyday (Wonder) | Muse Wonder | weekly 4% (two prompts); 14% weekly, UI 17% | not stated | pre-fix; Wonder, not Ember; context only | `archive/hn-item-50059115.json` |

Scaled figures (not observers): High 5x, Power 20x, Maximum 80x of Everyday (published multiples, labelled scaled). The NavHur PR also states derived value-per-dollar ratios (5.5x Everyday, 9.2x High, 11x Power and Maximum); these are estimates from one observer.

## What Stage 4 added over Stages 1-3

- A deeper check of the one candidate, from its own PR body (`gh-pr-slopsubs-172.json`): the "28% of the week" row is the same 35-to-63% move, not a second observation. The PR's gauge code and its 5x, 20x, 80x test expectations are the author's own derivations, not measurements.
- Qiita mirevo_ai (a separate author, Ember 1.1 token counts through the free route). It is the closest near-miss: a real Ember measurement by another observer, but on a free route at $0 with no plan gauge.
- Meta's pricing page archived and checked: Ember 1.1 and 1.0 Standard-mode rates, the free week to 2026-12-15 11:59pm PT, 150 RPM, and a statement that the page covers pay-as-you-go only. This leaves open whether the subscription gauge uses the free-route meter.
- The GitHub muse-usage snapshot repositories: real plan gauges (free weekly 0%, Free 30% used) with no model or token count, which fails the pairing test.
- Eight YouTube watch pages (descriptions checked; caption tracks empty), Bluesky (four searches through `api.bsky.app`), Zenn (48 articles, none with a gauge), r/ClaudeAI via Arctic Shift (3 title hits, no gauge), and the X launch and fix posts re-dated from their `created_at` fields (launch 2026-12-08 16:05:17 UTC; fix 2026-10-12 22:31:38 UTC).
- Corrected earlier items: the Orca payload (9% and 3%) was confirmed on its parsed JSON; the masc row was restated to its window and weekly figures; the A2 citation was moved to Stage 1 (PR 84) because the PR 172 archive carries no A2 numbers.

## Verdict

Qualifying second observer found: **no.**

## Known limits

- The evidence digest has 6 claims, below the 30-claim exit target. The procedure says to include all of them when fewer exist, and the shortfall is stated in the digest.
- The cite check covers 22 of 65 sentence-level pairs (stratified across all 18 cited sources), not every pair. Four of the checked pairs are partially supported; the A2 citation was corrected, and the rest are wording or scope matches. Uncited pairs remain unchecked.
- Bluesky `public.api.bsky.app` was not reached (403). Results come from `api.bsky.app`, which returned 200 for Muse queries but is not the public AppView the brief named.
- The full pipeline ran by hand: the step roles were performed in one process, so the separate-context independence the Skill and Agent tools would give was not available.
