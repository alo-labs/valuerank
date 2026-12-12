# Evidence digest (step 9, attempt 5)

Scope note: the claims files hold 6 claims in total, below the 30-claim exit target. The procedure says to include all of them when fewer exist, so every claim is listed here. Consensus and tension entries are added below as the only other evidence. Nothing is padded.

### Atomic item: Ember 1.1 measured weekly readings

- Ember 1.1 on Muse Code Everyday moved the weekly gauge from 35% to 63% across 44 review sessions, $1.79 at list price. (empirical, medium)
  > "44 review sessions on Everyday moved the weekly gauge from 35% to 63%."
  [navhur-slopsubs-pr-172-ember-11-weekly-35-to-63-percent-44-sessions]

### Atomic item: Ember 1.0 five-hour readings

- Not present in the claims files. The Stage 1 A2 reading (3% of the five-hour window, about $0.04 for 10 runs) lives in Stage 1 and is not a Stage 4 claim. See comparisons.md Tension 3.

### Atomic item: Metering fix and pre-fix readings (Wonder, not Ember)

- Meta fixed the issue that caused unusually fast quota usage for Muse Wonder and Muse Spark, announced 2026-10-12 22:31 UTC. (expert-opinion, high)
  > "we have identified and fixed the issue that was causing the unusually fast quota usage for muse wonder and muse wonder full. you will now see much lower usage against your limits."
  [wang-fix-post-2109774017574113780-metering-fix-2026-10-12-2231-utc]

- A Muse Code High-tier user reported two small Muse Wonder Max-contributor prompts moved the weekly quota by 4%. (anecdotal, low)
  > "Two somewhat small prompts with Muse Wonder Max-contributor used 4% of my weekly quota and I quickly switched back."
  [hn-50059115-muse-wonder-thread-2026-10-12-pre-fix]

- A Muse Code Everyday user reported 14% weekly usage on Muse Wonder, pre-fix, with pasted UI showing Weekly 17% used. (anecdotal, low)
  > "I blew through 14% weekly usage and I'll I asked:"
  [hn-50059115-muse-wonder-thread-2026-10-12-pre-fix]

### Atomic item: Gauge shape and tooling (no model, no measurement)

- Orca's Muse quota feature shows the five-hour window and weekly allowance in a status bar chip, with a chip example of 38% 3h 15m and 12% 2d 16h. (empirical, low; no model, no tokens)
  > "chip shows the five-hour window and the weekly allowance, 38% 3h 15m · 12% 2d 16h."
  [orca-pr-38907-muse-usage-json-payload-everyday-5h-9-weekly-3]

- The Unity CLI Muse Code demo uses Muse Spark 1.2 and reports no usage gauge reading. (anecdotal, low)
  > "I put Meta Muse Code + the Unity CLI to the test with a real Unity project"
  [youtube-5ioick1awag-unity-cli-muse-code-demo]

### Consensus entries (from consensus-claims.json)

- [consensus] Muse Code has a five-hour window and a weekly allowance, shown as percentages on a gauge. (aiusagelimits-meta; orca-pr-38907; gh-agentdash-60)
- [consensus] The weekly size of Muse Code plans is not published by Meta. (aiusagelimits-meta; tracker-aiusagelimits-meta-muse)
- [consensus] No qualifying second observer exists for Ember 1.1 or 1.0 measured gauge readings after exclusion of NavHur/slopsubs and repeats. (stage3 bounded null; stage4 widened channels null)

### Contested pairs (from contradiction-graph and source-tensions)

- Ember 1.1 weekly move: real plan reading or free-week promotion artefact. Side A: the NavHur move is a real plan reading. Side B: the move sits inside the free week, so it may be a promotion effect. Both sides are kept.
- High tier: absolute weighted units versus the 5x multiplier. Side A: High has absolute weighted allowances (100e9 per 5h, 300e9 per week, Stage 3). Side B: the multiplier is a ratio, not a measurement.
- Ember 1.0 five-hour move: 3% for about $0.04 versus zero movement for about $0.006. Both are kept, with the resolution bound stated.
