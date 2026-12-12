**Review of brief.md: Muse Code four-stage search, 2026-12-12**

The brief scopes the search correctly, but its stop rule can halt the ladder on evidence that yields no value multiple. Almost every Ember 1.1 reading that could exist today falls inside the $0 week. I made no edits.

**1. Errors or gaps against AGENTS.md**

1.1 **Critical: a five-hour pair can stop the ladder but produce no multiple.** The rule stops after "a concordant pair on at least one tier" without naming a unit. Under O80/O82 a five-hour pair can never give a monthly value multiple. Change it to: stop only on a weekly or monthly concordant pair for one model, one tier and one pricing mode. Five-hour pairs are recorded but never stop the ladder or get scaled under O232. Meta's ratio sentence sits next to "10-50 prompts every 5 hours", so scaling a weekly reading assumes the ratio applies weekly too. Say that in every scaled row, as the 12-12 addendum did.

1.2 **High: the brief never says Ember 1.0 and 1.1 are separate models.** They have different model ids and prices, and 1.1 is a new version (O232: never move a reading across models; O8: nothing transferred across versions). The brief should state:
- a 1.0 reading and a 1.1 reading never form a pair;
- a 1.1 pair never sets the 1.0 cohort figure, and the reverse also holds;
- it must name which identity the ValueRank "Muse Ember" row is.

"Ember 1.1 (or, failing any 1.1 reading, Ember 1.0)" is ambiguous when exactly one 1.1 reading exists. Better: stop when either version has a qualifying pair, reported separately.

1.3 **High: two readings from one person count as a pair.** O71/O74 mean two user reports, and the Huryn pair was rightly treated as not independent. Require two different observers, or at least separate sessions with the dependence flagged, as the Kevin13/12HCL same-thread case was.

1.4 **High: Contributor and standard readings aren't kept apart.** Huryn's Spark runs gave 9.2x standard and 5.8x Contributor, which fail O86 against each other. A cell has to be model × tier × mode. The re-pricing table also leaves out the Spark Contributor rate ($0.10 / $0.002 / $0.20) and says nothing about whether Ember has a Contributor variant or rate.

1.5 **Medium: "archived" isn't defined.** Under O165/O168 only a byte-exact copy with a SHA-256 hash counts. WebFetch summaries and secondary sources should never count toward the stop rule, only as leads.

1.6 **Medium: missing exclusion rules.**
- O112: a reading that spans a global meter reset is excluded.
- O83/O99/O101: a Meta limit or price change found in Part A splits the partition, while a metering-only change is only logged.
- The free week needs a classification decided before the search (see 3.1).

1.7 **Medium: scaled figures could enter concordance.** State that scaled figures (O232) never enter a concordance test or pool. A measured High reading scaled to Power must not pair with a measured Power reading.

1.8 **Medium: report window and O233.**
- The window ends 2026-12-12, but stages 2-4 will run past it. Say whether later items are excluded or "queued", as the 12-02 run did.
- A fresh Ember reading is the trigger that lifts the O233 hold. The brief should say the run only reports this to the owner and wires nothing in.

1.9 **Low: smaller points.**
- No query or fetch budgets per stage (the 12-12 run had 60/80).
- Search query strings must be saved; the 12-12 run lost them.
- O85 is about plans the ranking doesn't list. For Spark and Wonder the reason is that they are not cohort models, so cite O224/O232 instead.
- The Everyday conflict (product page omits Ember, docs include it) should be flagged on any Everyday Ember reading.

**2. Search targets the earlier runs did not try**

Already covered:
- Arctic Shift on r/MetaAI, LocalLLaMA, MuseCode and MetaMuse up to 12-02
- HN Algolia
- Bluesky (general terms)
- GitHub "Muse Code" search (923 hits)
- t3code #27096
- tokscale (Ember 1.0)
- OneHuman, o-mega, Huryn

Not yet tried:

2.1 **High: Reddit after 2026-12-02.** No run has this window, and it is the whole Ember 1.1 period. Try other read-only mirrors: PullPush (api.pullpush.io), Arctic Shift again, and search engines with `site:reddit.com` limited to after Dec 7. Queries:
- "Ember 1.1" Muse Code limit
- "ember 1.1" weekly
- "muse code" "hit the limit"
- "muse code" "% of my weekly"
- "$15 plan" ember
- "Everyday plan" ember tokens

Run them in r/MetaAI, r/MuseCode, r/LocalLLaMA, r/opencode, r/ChatGPTCoding, r/vibecoding and r/singularity.

2.2 **High: repeat measurers.**
- phuryn/experiments: check commits since 2026-11-20 through the GitHub commits API for a new Muse folder (e.g. 05-…) or Ember CSVs.
- aicodingdaily.com: it published per-prompt meter-to-dollar tables for GPT-6.2; check for a Muse Code or Ember table.
- SearchInformed (FinalEditor5344), Kingy AI follow-ups, Wokey's Muse page, and the o-mega page updated 12-04.

2.3 **High: usage-tool outputs, which give per-call model ids.**
- tokscale.ai/models/muse-ember-1.1 and its public profiles.
- GitHub code and issue search for "muse-ember-1.1" together with: usage, statusline, ccusage, "weekly_percent", "five_hour", "rate_limit".
- Issues in sst/opencode, Kilo, Cline, Roo, Zed and Crush about the Muse Code provider since Dec 7.
- Muse Code CLI release notes (1.4.x → 1.5): any change to `/usage` or `/status`, or how 1.1 is metered.

2.4 **Medium: Threads (threads.net).** Never searched, and it is Meta's own network, so Muse Code staff may answer there. Search "Muse Code" limits, "Ember 1.1" free, "usage" plus staff names. On X, look for replies from Meta devrel under the Dec 7 announcement by conversation id (fxtwitter) and ask "does the free week count against Muse Code usage?"

2.5 **Medium: other languages.** Run V2EX/sov2ex, nodeseek, Juejin, Bilibili and Zhihu (search engine only, no Cloudflare automation) with: "Muse Code 额度", "Ember 1.1 额度", "Muse Code 周限额", "Muse Code 5小时". Run Zenn/Qiita with "Muse Code 使用量 Ember". The earlier V2EX queries were all about Antigravity and Codex.

2.6 **Medium: Part A sources.**
- Wayback or byte-exact diffs of dev.meta.ai/docs/muse-code/subscriptions and pricing-rate-limits from 12-02 to now. Look for the 200K sentence and any 1.1 line. The 12-12 copies were WebFetch summaries, so take byte-exact copies.
- The Muse Code model picker or docs models page, to see whether 1.1 is shown as free or with a usage weight.
- Meta's community forum and changelog entries after 12-07.

2.7 **Low: YouTube and HN.**
- YouTube "Muse Code Ember 1.1 limits test": descriptions and pinned comments.
- Comments under HN story 50855070.
- Bluesky queries for "Ember 1.1" specifically.

**3. Risks and how to handle them**

3.1 **Critical: the Ember 1.1 free week (Dec 8-14 or Dec 8-15).** Every 1.1 measurement possible by 12-12 falls inside it. If Muse Code didn't meter 1.1 that week, the meter doesn't move and the multiple is undefined or infinite. If it metered 1.1 at a promotional weight, the reading doesn't hold after the week.

Handling:
- Flag every 1.1 reading with "inside promo window".
- Price it at the $0.07 / $0.002 / $0.35 list rate, never $0.
- Before the search, decide how to classify the promo: metering-only (O99) or bundled grant (O111).
- Don't let promo-window pairs stop the ladder or support a route without an owner decision.
- Note that a clean 1.1 reading can't exist before Dec 15 or 16. Recommend re-checking after the promo.

3.2 **High: Contributor mode is on by default.** Most casual Ember readings will be in Contributor mode without saying so.
- Record the mode, or flag "mode unstated".
- If Meta publishes no Ember Contributor rate, price at the standard rate and flag it.
- Never pool readings of different modes.
- Show standard-rate figures for a Contributor reading only as a labelled comparison, as Huryn's 114x was.

3.3 **High: mixed-model sessions.**
- Default-model switches from 1.0 to 1.1 after Dec 7.
- Subagents or auto-routing to Spark or Wonder.
- Users who switch models mid-window. The BladeMasterRUSH reading ("mostly ember") is this case.

Require per-call or per-session model ids, or an explicit single-model statement. Otherwise flag M and keep it at plan level (AGENTS.md line 29). A session crossing Dec 7 needs the version stated.

3.4 **Medium: the 200K long-context rate.** Ember 1.0's higher rate applies per request above 200K input, so session totals can't be re-priced exactly.
- Without per-request data, show both bounds: all requests under 200K, and the share over 200K at the higher rate.
- For 1.1, use the single published rate and flag "no long-context rate published". Don't invent one.
- The claim that a request over 200K "uses the plan's usage faster" is unverified, but it means long-context readings meter differently. Flag any reading with requests over 200K and don't pair it with short-context readings without saying so.

3.5 **Medium: reach.** Reddit, X search, LINUX DO and GitHub issue pages have been blocked before. Log each blocked source as "not reached". Don't record "none found" for a source that wasn't searched. Never bypass Cloudflare or logins.

3.6 **Low: tool runs.**
- In the last Deep Research run the subagent had no Agent tool. Record how the loop was actually run.
- Pass stage 1's findings in HyperResearch's prompt.
- Keep its vault and virtualenv outside the repository and write only under this folder.