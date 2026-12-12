I found no second independent observer. Outside NavHur/slopsubs, I found no Ember 1.1 or Ember 1.0 reading that pairs a gauge percentage with the tokens or list cost that moved it, on any tier, dated 2026-10-02 or later. I also found no source that states an absolute weekly or five-hour limit, and no repo exposes one.

The notes are at `stage2/research_notes/Muse Code Ember allowance readings/code_hosts.md`. The raw files I rely on are in `archive/`. I added 14 `r2_*` rows to `MANIFEST.tsv`.

**Closest items, none qualifying:**
- **jeong-sik/masc PR #54694 (2026-11-25):** This is the only independent Ember item that pairs token counts with a gauge reading. It records a muse-ember-1.0 session on Muse Code 1.4.25 and quotes "`muse usage --json` read window 3 %, weekly 1 % before and after". The gauge did not move, and the PR gives no tier, contributor mode, effort or cost. I computed about $0.006 at Ember 1.0 list price; the PR does not give a cost. After the metering fix.
- **Simple-With-Us/Usage-Monitor PR #2136 (2026-12-08):** A live payload shows the five-hour window at 100% and the weekly at 64%, with no model, tier or tokens. After the fix.
- **luxdotdev/polaris PR #148 (2026-12-09):** The test fixture is an Everyday reading with the weekly gauge at 35% and the five-hour window at 107%. The PR also says one real muse-ember-1.1 turn was run, but nothing ties the fixture reading to that turn. After the fix.
- **Other readings:** hemsoft's Power fixture, the t3code issues, and meta-models/muse-code-sdk #102 and #110. Each lacks Ember, a model, or tokens. #102 is dated 2026-10-12 11:31Z, probably before the metering fix, and is flagged.
- **Free-plan widget repos:** mj3206mcj/muse-usage-widget and other single-user widget repos show only a "Free" plan, which is not one of the four paid tiers.

**Trackers and endpoint:** No tracker fixture holds a real Ember reading. The hemsoft README says "The CLI reports no units beyond a percentage, no absolute caps". The `muse usage --json` and `api.meta.ai/muse-code/key` payloads carry only percentages and reset times. The `"tier":"10000000000000000"` value in the clanker-usage shape is a recorder placeholder, not a limit.

**Weekly reset:** Four readings I checked all reset on a Monday at 00:00Z, so weekly percentages from different observers fall in the same week. That is an inference from four readings.

**Not found or not reached:**
- I could not find when Meta's metering fix landed, so the flags are by calendar date only.
- Search coverage was thin in places. I read only the first page of each commit search. GraphQL discussion search errored, and Codeberg returned 429.
- Gist coverage is a sample of 500 recent public gists, not a search.

I saved a short summary to memory.