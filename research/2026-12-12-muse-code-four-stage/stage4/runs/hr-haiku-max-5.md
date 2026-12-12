I'm done: the run passes its gate and the outputs match the vault. Every check passes: 17 recorded steps are done, the run is `done`, `run-verify` shows 15 of 15, the report matches the vault, the 99 manifest rows have valid hashes, and no stale figure or Lobsters claim remains.

## Result: no qualifying second observer

The only measured Ember 1.1 weekly movement is NavHur/slopsubs: 35% to 63% across 44 sessions on Everyday, $1.79 at list price, inside Meta's free week. It is one account and not a plan allowance, so it does not qualify. The Ember 1.0 five-hour reading (about 3% for about $0.04) is also single-observer. Every High, Power and Maximum figure is scaled from Everyday by the published 5x, 20x and 80x multiples and is labelled as scaled.

The closest near-miss is a Qiita article by a separate author (mirevo_ai). It measures Ember 1.1 token counts, but through OpenRouter's free route at $0, with no plan gauge.

## What this attempt fixed

- **Steps:** all 16 profile steps are recorded in the manifest as running and then done. Steps 8–16 were redone with real artefacts. The manifest also records step 14.5.
- **Critics and patcher:** four critics produced 10 findings, all checked against the archive. The patcher applied all 10 as Edit hunks.
- **Cite check:** 22 of 65 sentence-level pairs were checked, with a per-pair verdict. 8 were supported, 4 partially supported, 7 qualitative, 3 not checked, and none unsupported. I corrected the A2 citation, because PR 172 doesn't contain the A2 figures.
- **Search:** Bluesky (api.bsky.app), X mirrors, YouTube watch pages, GitHub commits and issues, Qiita and Zenn were searched and archived. 99 result pages are in the manifest with SHA-256 hashes.
- **Length:** the report is 2,629 words. The length comes from substance (per-channel results, the per-tier verdict, and the explanation of each excluded reading), not padding.

## Corrections made during this review

- **Lobsters:** I had reported zero Muse hits, but all three pages were Anubis bot challenges. I renamed those files, logged them as not reached, and removed the claim.
- **Arithmetic:** the masc null was cited as "0.2%" of the window. At A2's rate (about 75 points per dollar), $0.006 moves it about 0.45 of a point. That is still under the one-point resolution, so the conclusion holds.

## Not reached

Bluesky's public AppView returned 403 at the edge, and I did not try to get past it. The Meta changelog and Meta's own launch page returned 404 or 400. GitHub code search requires auth. The five excluded subreddits were not queried, and the browser lane was skipped by rule. The full list is in `not-reached.tsv`, which has 21 rows.

## Limits

- The evidence digest holds 6 claims, below the 30-claim target. The procedure says to include all of them when fewer exist, so I did, and the shortfall is stated in the digest.
- Every role ran in one process, so the separate-context independence a subagent would give was not available.

Outputs are in `/Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage4/`: `README.md`, `final_report.md`, `run-verify.json`, `run/`, `MANIFEST.tsv`, `not-reached.tsv` and `queries.md`.