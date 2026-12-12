# Muse Code four-stage allowance research, 2026-12-12 (owner exception)

Asked by the owner on 2026-12-12 14:00 UTC: "We'll need to make an exception - in particular the best useful data point would be Ember 1.1's allowance in the Muse Code plan tiers, but any data on Muse Code usage allowance will be greatly helpful. So, pls run the 4-stage ladder (obviously stopping after a stage if sufficient info has been already gathered) specifically only for Muse Code plan tiers."

This is an owner exception to the one-search-a-month rule (O164): the December four-stage search already ran on 2026-12-02 (`research/2026-12-02-plan-allowances/`), and a single-stage check ran earlier today (`research/2026-12-12-muse-code-plan-multiples/`). Research only: no route, report table, data file or build input changes.

## Cells

Meta Muse Code plans only: Everyday ($5/month), High ($15), Power ($50), Maximum ($200). The Muse app plans (Power $20, Max $100) are a different product and are out of scope.

Models, in priority order:
1. **Muse Ember 1.1** (`muse-ember-1.1`, in Muse Code from 2026-12-07 per Meta's blog).
2. **Muse Ember 1.0** (in Muse Code from 2026-11-09).
3. **Muse Spark 1.3** and **Muse Wonder / Wonder Full**: evidence only (O85), never moved to Ember.

## What counts

A reading ties the Muse Code meter (five-hour, weekly or monthly percentage, or hitting a limit) to token counts or API-priced dollars for one named model on one named tier. Reports dated 2026-10-02 to 2026-12-12; an Ember 1.0 measurement must start on or after 2026-11-09, an Ember 1.1 one on or after 2026-12-07 (O110). For each reading give observer, URL, tier, model, report date, measurement window and its start/end, the quoted figures, effort or mode (Contributor or standard) if stated, entrypoint if stated. Flag: tier or model unstated, models mixed, figure derived from a ratio or credit table rather than measured, aggregator, secondary source, not archived.

Also record any Meta statement of a Muse Code allowance, limit or metering change (Part A), with date, URL and a verbatim one-line quote; and resolve if possible whether Ember 1.1's $0 introductory week (Dec 8-15) covers Muse Code and how Muse Code meters Ember 1.1.

## Re-pricing (per million tokens; input / cached input / output)

- Ember 1.0: $0.10 / $0.004 / $0.50; above 200K input, $0.30 / $0.012 / $1.50.
- Ember 1.1: $0.07 / $0.002 / $0.35 (no long-context rate published).
- Spark 1.3: $1.25 / $0.15 / $4.25 (standard); Contributor $0.10 / $0.002 / $0.20.
- No Ember Contributor rate is published: a Contributor-mode Ember reading is priced at the standard rate and flagged.
- Wonder: $4.00 / $0.20 / $20.00.

Ember 1.0 session totals without per-request sizes are shown at both bounds (all requests at or under 200K; any stated share above 200K at the higher rate); readings with requests over 200K are flagged. Ember 1.1 has no long-context rate and none is invented. A reading must name one model per session, or give per-call model ids; otherwise it is flagged mixed (M) and stays at plan level. Quote the source's own figures first; show re-pricing arithmetic separately and labelled. A five-hour reading stays in its own unit (O80, O82). A weekly reading converts to monthly at x52/12.

## Sufficiency and stop rule

- A cell is model version x tier x pricing mode (standard or Contributor). Ember 1.0 and Ember 1.1 are separate models: a 1.0 reading and a 1.1 reading never pair, and neither sets the other's figure. Readings in different modes never pair or pool.
- A pair is two concordant readings (O86: largest lower bound at most 1.20x the smallest upper bound) from two different observers, each archived byte-exact with a SHA-256 hash. Two readings by one observer, or WebFetch summaries and secondary retellings, are recorded as leads and never count toward the stop rule.
- Five-hour readings stay in their own unit (O80, O82): they are recorded, never converted, never scaled, and never stop the ladder.
- The ladder stops after a stage only when Ember 1.1 or Ember 1.0 has a weekly or monthly pair on at least one tier (reported per version). Otherwise the next stage runs.
- A pair may be scaled to the other tiers of the same model at Meta's ratios (Everyday 1x, High 5x, Power 20x, Maximum 80x), each figure labelled as scaled and as assuming the ratio applies to the weekly allowance too (O232). Scaled figures never enter a concordance test or a pool.
- Excluded: a reading that spans a global meter reset (O112). A Meta limit or price change found in Part A splits the partition (O83, O99); a metering-only change is logged (O101).

## Ember 1.1 introductory week

Meta's pages put Ember 1.1 at $0 from 2026-12-08 to 12-14 or 12-15 on the Model API; whether that covers Muse Code is unresolved. Every 1.1 reading before 2026-12-16 is flagged "inside promo window", priced at the list rate ($0.07 / $0.002 / $0.35), never $0. How to classify the promo (metering-only under O99 or a bundled grant under O111) is the owner's call; this run records the evidence, and a promo-window pair does not support a route without an owner decision.

## Window and handling

Report window 2026-10-02 to 2026-12-12. Items dated after 2026-12-12 that later stages find are recorded and marked "after window, queued". This run changes no route: a fresh Ember reading is the trigger that lifts the O233 hold, and the run only reports it to the owner.

## Budgets and logging

Stage 1: up to 80 search queries and 120 fetches. Every query string is saved in `stageN/queries.md`; every blocked source is logged as "not reached", never "none found". The Everyday model-list conflict (docs include Ember, product page omits it) is flagged on any Everyday Ember reading. Spark and Wonder readings are evidence only because they are not cohort models (O224, O232).

## Stages

1. Plain web search (WebSearch, page fetches, public APIs such as Hacker News Algolia and Arctic Shift where reachable).
2. Claude Deep Research (`anthropic-skills:deep-research`).
3. Silver Bullet Deep Research (`silver-deep-research`, deep mode).
4. HyperResearch (`hyperresearch` in its own virtualenv, vault outside the repository).

Each stage gets the accumulated findings of the stages before it and searches for what they missed. Sources to sweep: r/MetaAI, r/LocalLLaMA, r/singularity, r/ClaudeAI-adjacent and r/opencode threads that mention Muse Code; Hacker News; X; Bluesky; Threads; GitHub issues and discussions (Muse Code CLI, OpenCode, Kilo, Cline integrations); V2EX, LINUX DO, Zhihu; YouTube descriptions; blogs; usage trackers (aiusagelimits, OneHuman, aiplans.dev, Wokey); Meta's developer docs, changelog, blog and community forum.

## Evidence rules

- Save every page relied on under the stage's `archive/` (raw bytes as fetched) with a `MANIFEST.tsv`: URL, fetch time UTC, SHA-256, bytes. Say when a copy is not byte-exact (for example a WebFetch summary).
- Never print or store cookies, tokens or credentials. Do not automate logins or Cloudflare challenges.
- Write only inside `research/2026-12-12-muse-code-four-stage/`.

## Output per stage

`stageN/README.md`: method and volume, reached and not reached, a Part A table, a Part B table (one row per reading, with flags), per-cell verdict lines, and what this stage added over earlier ones.

## Advisor review

Opus 5.5 high (Pi, freehand) reviewed this brief before Stage 1: `reviews/advisor-opus-high.md`. Its Critical and High items (unit of the stop rule, versions kept apart, independent observers, Contributor split, the promo week) and Medium items (byte-exact archiving, exclusions, scaled figures kept out of concordance, window handling) are folded into the sections above; its search targets seed Stage 1.
