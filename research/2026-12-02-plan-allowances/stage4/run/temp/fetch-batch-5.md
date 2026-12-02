# Fetch batch 5 report (Google primary sources, Part A)

Fetch time of all pages: 2026-12-02 (UTC ~15:09-15:14). Archive rows are in archive/MANIFEST.tsv (raw bytes from plain GET, no JS executed). Where the note text came from the headless crawl rather than from the archived bytes, that is stated.

## Headline finding
Google publishes NO numeric quota (no dollars, tokens, messages, percentages) for Antigravity or the Gemini app on any plan. Wording used instead: "highest, most generous quota, refreshed every five hours" (Ultra), "A high, generous quota, refreshed every five hours until the weekly limit is reached" (paid Pro), "5x or 20x usage quota in Gemini and Google Antigravity compared to the Google AI Pro plan" (Ultra tiers), Gemini app "AI Pro 4x higher than standard limits", "AI Ultra 5x or 20x higher than AI Pro limits". The only dollar numerators Google gives are AI-credit overage metering ("deducted based on standard API pricing for the specific model") and Cloud credits ($10/$40/$100 monthly from Google Developer Program, not Antigravity quota). Numerator for in-plan quota: not found.

Surface key: ANTI = Antigravity (App/CLI/IDE ext); APP = Gemini app.

## Per-URL results

### 1. https://antigravity.google/docs/plans/  (ANTI)
- note: plans-google-antigravity-docs; archive: ARCHIVED (antigravity.google_docs_plans___bce93984c96f.raw, 133505 B; orchestrator row also exists). Note text from crawl4ai.
- Source date: none shown on page (undated living doc; fetched 2026-12-02). Page title "Plans".
- Quotes (all undated, as of fetch 2026-12-02):
  - Ultra: "The highest, most generous quota, refreshed every five hours" / "The highest weekly rate limits" / "Full access to frontier Gemini models and third-party partner models".
  - Paid Pro: "A high, generous quota, refreshed every five hours until the weekly limit is reached" / "A higher weekly rate limit" / "Access to frontier Gemini models—including Gemini 4 Neon, Gemini 4 Carbon, and Gemini 4 Hydrogen—within your shared Gemini quota, plus paid-tier third-party models".
  - Pro trial: "A lower quota entitlement and a more limited set of models (including Gemini 4 Hydrogen) than paid Google AI Pro subscriptions, subject to available capacity".
  - Free/Plus: "A meaningful quota, refreshed weekly" / "Access to Gemini 4 Hydrogen".
  - Metering: "Under the hood, the rate limits correlate with the amount of work done by the agent... more complex tasks consume more quota." "Usage limits for this service are subject to modification."
  - Overages: "AI credits are consumed at standard Gemini Enterprise consumption pricing." Setting "AI Credit Overages": Never / Always.
  - No Ultra 5x vs 20x split on this page; "Google Workspace plans don't include Antigravity plans or higher rate limits."
- Classification: Carbon listed for paid Pro = raises (access), no factor. Neon/Carbon/Hydrogen "within your shared Gemini quota" = shared allowance (Neon, Carbon, Hydrogen draw on one Gemini bucket). Not found: any numeric quota; any date of the Carbon-to-Pro edit; any mention of Argon (Argon absent from this page's text), Dec 1 reset, or custom-agent 4x billing.

### 2. https://antigravity.google/blog/gemini-4-neon-in-google-antigravity/  (ANTI)
- note: gemini-4-neon-in-google-antigravity-google-antigravity-blog; ARCHIVED (180175 B).
- Date: Nov 18, 2026 (The Antigravity Team).
- Quote: "Starting today, Gemini 4 Neon is rolling out across paid Google AI Pro and Google AI Ultra subscribers in the Antigravity desktop app, Antigravity CLI, and Antigravity IDE extensions". Efficiency claim: "Neon at its default High thinking level shows a 32% lower cost per task than Carbon." Orchestrator "stretching your quota further on every run." Enterprise via Gemini for business.
- Classification: Neon added to paid Pro and Ultra on Antigravity = raises (new model access, no factor). Note: forum page says default thinking High; docs/models page says Medium (default) -- the two Google pages disagree.

### 3. https://antigravity.google/docs/models/  (ANTI)
- note: choose-a-model-google-antigravity-docs; ARCHIVED (209123 B). Table cells are scrambled in crawl text; the prose is reliable.
- Date: undated living doc.
- Quotes: "Gemini 4 Carbon is included on paid Google AI Pro plans (and trials with eligible premium devices), Google AI Ultra, and Gemini Enterprise within the shared Gemini quota." "Gemini 4 Neon isn't available on Free and Plus plans." Availability line for Neon: "Google AI Ultra, Google AI Pro (paid plans, or trials with eligible premium devices), and Gemini Enterprise". Neon context "Up to 512K tokens." In-app selector shows separate meters: "Gemini Models: Weekly Limit Remaining / Five Hour Limit Remaining" and "Claude models: Weekly Limit Remaining / Five Hour Limit Remaining". Gemini 4 Argon still listed in the selector text (Pro/Ultra row), no removal notice in crawl text. Models list includes Claude Opus 5.5, Sonnet 5.5, Gemini 3.8/3.7/3.6 Flash, 3.1 Pro.
- Classification: Carbon on paid Pro = raises (no factor); shared Gemini bucket = shared allowance rule; separate Claude bucket.

### 4. https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301  (ANTI)
- note: gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity-goog; ARCHIVED (53122 B).
- Date: first post by "rody" (Google Antigravity team), Nov 18, 2026; page rendered at ~Nov 25+ ("7d ago").
- Quotes: "Gemini 4 Neon is rolling out today in the Antigravity app, Antigravity CLI, and Antigravity IDE Extensions." Plan table: Free/Plus "Not included"; "Google AI Pro (paid) Included"; "Google AI Pro (trial) Only on trials with eligible premium devices"; "Google AI Ultra Included"; Enterprise "Included through Gemini for business" (Orchestrator (Neon) "Not included"). "At its default High thinking level, about 32% lower cost per task than Carbon, so your quota goes further."
- Related-topic titles seen (user complaints, not fetched): "Gemini 4 Neon missing despite active Google AI Pro plan" (203511), "[Google AI Ultra] Gemini 4 Neon, Carbon and Argon missing in Antigravity CLI" (205355), "Request for Backend Entitlement Resync: Neon Unavailable on Student Google AI Pro Plan" (207533), "Cannot access Gemini 4 Neon in Antigravity on Google AI Pro Student plan" (203213), 204238, 203602. Possible Part B-adjacent entitlement leads, but not usage meter reports.
- Classification: raises (Neon access), no factor.

### 5. https://x.com/antigravity/status/2110866531932316011  (ANTI)
- note: google-antigravity-on-x-were-rolling-out-gemini-4-argon-in-antigravity-to-paid-g; ARCHIVED (134572 B; likely a JS shell in raw bytes, the note text is from the crawl).
- Date: not displayed in crawled text. Secondary source (pasqualepillitteri.it, see below) says announced October 15 (2026). Not verified from X itself.
- Quote: "We're rolling out Gemini 4 Argon in Antigravity to paid Google AI Pro subscribers today... We've rolled out a separate weekly-only Argon quota for Pro on top of the existing Gemini bucket for 3.8 Flash". 1.5M views. A reply complains Pixel 10 Pro bundled year does not count as paid Pro.
- Relevance: PRE-window (Oct) and about Argon, not the five cells. Context only: shows Pro has "separate weekly-only" per-model buckets. Classification for this brief: out of window.

### 6. https://support.google.com/gemini/answer/16275805?hl=en  (APP)
- hyperresearch fetch: FAILED (JUNK_ESCALATED, bot-detection page; queued as escalation #4 automatically by the tool). Plain-GET archive: ARCHIVED, 1,684,826 B, sha256 245ee3b1acee0964ea992aa5f62587d7e2e140c69c31475a494b0075db17ba11, fetch 2026-12-02T15:11:01Z, and the bytes contained the real article (not a challenge page). Note created via raw_to_text fallback: gemini-apps-limits-feature-availability-gemini-apps-help (body file temp/body-gemini-limits.md). Escalation #4 may be redundant; orchestrator can close it.
- Date: undated; footer "©2026 Google".
- Quotes: "Gemini Apps have compute-based usage limits... Your limit refreshes every 5 hours until you reach your weekly limit." Table "Usage limits": "Without an AI plan: Standard limits; AI Plus: 2x higher than standard limits; AI Pro: 4x higher than standard limits; AI Ultra: 5x or 20x higher than AI Pro limits depending on your subscription". Context: "AI Pro & AI Ultra 1 million tokens". "If you have a Google AI subscription and reach your limit, you can continue your conversation with Flash-Lite." "AI credits are deducted based on standard API pricing for the specific model and complexity of request." "Limits may change without notice, including due to capacity constraints."
- Not found: any model-by-model split (no mention of Neon or Carbon on this page), any numeric quota.
- Arithmetic (labelled, mine): none performed. (If a downstream user multiplies 4x by 5x = 20x for Ultra 5x relative to standard, that is derivation, not a Google statement; Google states Ultra relative to Pro only.)

### 7. https://support.google.com/googleone/answer/16286513?hl=en  (BOTH)
- note: use-google-ai-ultra-benefits-google-one-help; ARCHIVED (1,798,365 B). Undated.
- Quotes: "Based on your specific Google AI Ultra plan, you get 5x or 20x usage quota in Gemini and Google Antigravity compared to the Google AI Pro plan." "Gemini app with access to Gemini 4 Carbon." "Google Antigravity with the highest limits, prioritized traffic, and first access to new models." "AI credits are deducted based on standard API pricing for the specific model and complexity of request." Antigravity two-tier system: "Baseline quota: Based on your subscription tier, you receive time-bound usage limits" then AI credits. "Capacity is subject to availability and not guaranteed." Storage "20 TB or 30 TB". 
- Not found: dollar/credit price of a credit; Neon-specific statement.

### 8. https://blog.google/feed/new-antigravity-rate-limits-pro-ultra-subsribers/  (ANTI)
- note: google-announces-higher-antigravity-rate-limits-for-google-ai-pro-ultra-subscrib; ARCHIVED (381889 B).
- Date: Dec 05, 2025 (as printed). OUT OF WINDOW and pre-dates all five models (mentions Gemini 3 Pro). Page has Dec 2026 "related stories" sidebar only.
- Quote: "Google AI Pro and Ultra subscribers now receive priority access, featuring our highest, most generous rate limits with quotas that refresh every five hours." Free: "larger, weekly based rate limit". Useful only as history of the five-hour structure. No numbers.

### 9. https://blog.google/products-and-platforms/products/google-one/google-ai-subscriptions/  (BOTH)
- note: google-ai-subscription-updates-from-google-io-2026; ARCHIVED (374213 B).
- Date: May 19, 2026. PRE-window (context for baseline prices/multipliers).
- Quotes: "We're launching a $100/month AI Ultra plan... A 5X higher usage limit in the Gemini app and Google Antigravity than our Pro plan". "We're also reducing the monthly price of our top-tier AI Ultra plan from $250 to $200... including a 20X higher usage limit in the Gemini app and Google Antigravity than our Pro plan". "We're moving from daily prompt limits to a 'compute-used' model... Your limit will now refresh every five hours until you reach your weekly limit." "AI Pro and Ultra subscribers can buy pay-as-you-go top-up AI credits for Google Antigravity, Google Flow and, coming soon, the Gemini app."
- Note price wording: blog says "$100/month"/"$200"; the plans page says $99.99 and $199.99.

### 10. https://one.google.com/about/google-ai-plans/  (BOTH)
- note: google-ai-plans-with-cloud-storage-google-one; ARCHIVED (458586 B; crawl text is client-rendered, raw bytes may be a shell). Undated; page shows US pricing, fetched 2026-12-02.
- Quotes: "Google AI Plus $4.99/mo"; "Google AI Pro $19.99/mo ... four times more access to Gemini"; "Google AI Ultra From $99.99/mo ... 5x higher usage limits in Gemini than the AI Pro plan"; comparison header "Google AI Ultra 5x $99.99/mo" and "Google AI Ultra 20x $199.99/mo"; row "Higher Usage Limits: Two times (non-AI plans) | Four times (non-AI plans) | 5x (Pro plan) | 20x (Pro plan)". "Ultra plans are billed monthly only". Banner "Unlock our strongest model Gemini 4 Carbon". Pro card "Includes Gemini 4 Neon"; Pro benefit "Access to Gemini 4 Neon for deeper analysis in the Gemini app"; Pro "Expanded access to Gemini 4 Neon in Google Antigravity and Google AI Studio"; Ultra "Higher access to Gemini 4 Carbon... Higher access to Gemini 4 Neon... in the Gemini app"; Ultra "Higher rate limits and access to Gemini 4 Carbon and Gemini 4 Neon in Google Antigravity". Antigravity row: "Agent requests | Limited | Expanded | Higher | Highest". Cloud credits "$10 monthly credits | $40 monthly credits | $100 monthly credits" (Developer Program, Plus/Pro/Ultra; not Antigravity quota).
- PAGE INCONSISTENCY to flag: the Pro FAQ text lists Neon but the page does NOT list Carbon for Pro in the Gemini app (FAQ: "Google Search: Get access to the Gemini 4 Carbon model in AI Mode" for Pro only). The matrix check marks were lost in the crawl; verify Carbon x Pro (Gemini app) from the raw HTML or a screenshot before relying on it. Carbon for Pro in Antigravity is stated on the Antigravity plans page, not here.
- Classification: prices $99.99 / $199.99 = unchanged vs May 2026 blog ($100 / $200); no change found since 2026-11-05.

## Phase 2 chased (8 cap: used 5)
a. https://antigravity.google/changelog -> note changelog-google-antigravity-docs (ANTI). ARCHIVE: row written, but the plain-GET bytes are only 3,701 B (JS shell). The note text (101k words) is crawl-rendered and is NOT byte-backed by the archive: say so in README. I read only the App section from Nov 30 back to Nov 9. Entries relevant (all verbatim quotes of headings/lines):
   - Nov 30, 2026 "Model selector upgrade prompts...": "Updated the View Usage panel in the model selector to highlight any quota with 20% or less remaining, and to show an upgrade option when a quota is running low". Unclassifiable (UI only).
   - Nov 20, 2026: "Gemini 4 Neon and Orchestrator (Neon) are now available for eligible paid consumer plans".
   - Nov 18, 2026 (Model launch): "Gemini 4 Neon is now available on Google AI Ultra, Google AI Pro, and Gemini Enterprise, and it's the default model".
   - Nov 10, 2026 (Model launch) Gemini 4 Carbon; Nov 12 Gemini 4 Hydrogen.
   - Nov 27 (Auto mode); Nov 23 "Default Orchestrator and Executor models... now start at High thinking effort" (affects quota burn; unclassifiable). Nov 9: "Remote agents have finished rolling out to Google AI Ultra subscribers and to Google AI Pro subscribers on a paid plan."
   - NOT FOUND in the App section Nov 9-30: any entry for Carbon on paid Pro (Nov 23), Argon removal, Dec 1 global quota reset, 5x/20x multiplier change, custom-agent 4x billing revert. CLI / IDE / SDK sections of the changelog were NOT read (unscanned). Wave 2 should grep those with a browser-lane copy.
b. https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity -> note gemini-4-carbon-and-swarm-google-antigravity-blog (ANTI); ARCHIVED (187796 B). Date Nov 10, 2026. Quote: "Starting today, Google AI Ultra subscribers can build with Gemini 4 Carbon in the Antigravity App, the Antigravity CLI, and Antigravity IDE extensions". Quote: "parallel multi-agent systems consume quota much faster than a standard chat." Scientists can apply for "Antigravity's highest usage tier free of charge for 6 months." Carbon at launch = Ultra only (Pro came later).
c. https://discuss.ai.google.dev/t/gemini-4-neon-hydrogen-argon-is-currently-available-to-paid-pro-and-ultra-subscribers/202536 -> note gemini-4-neonhydrogenargon-is-currently-available-to-paid-pro-and-ultra-subscrib (ANTI); ARCHIVED (70024 B). Thread started Nov 19 by user waleed2 (student-discount Pro: Carbon/Argon/Hydrogen/Neon shown "Unavailable"); replies by Tyangs etc. were collapsed in crawl; 16 posts, last "10 hours ago". Entitlement complaint, not a usage meter report. Student-discount paid Pro excluded from flagship models appears to be a recurring theme (see related topics above). Reply bodies not captured.
d. https://support.google.com/googleone/answer/16287445?hl=en -> note manage-your-ai-credits-with-google-one-google-one-help (BOTH); ARCHIVED (1,721,450 B). Quote: "The amount of AI credits used for each feature and model varies." AI credits available to Pro and Ultra; "not eligible: Google One members subscribed through a third party, Pixel Pass, or Apple billing"; credits are shared with family group. No credit-per-dollar rate found on this page (the purchase page support.google.com/googleone/answer/17103110 was NOT fetched: lead).
e. https://gemini.google/release-notes/ -> note gemini-apps-release-updates-improvements (APP); ARCHIVED (328336 B; archive may be a JS shell; note text from crawl). Newest entry in the crawl is 2026.11.19 (Computer use on Mac; Tasks in Gemini 2026.11.17). NOT FOUND: any release-note entry for Gemini 4 Neon or Gemini 4 Carbon in the Gemini app, or for any usage-limit change since 2026-11-05. Oldest relevant: 2026.10.13 "Gemini 4 Argon is rolling out globally for Google AI Pro & Ultra subscribers in the Gemini app". The Neon app availability statement instead lives in the blog post below.
f. https://antigravity.google/docs/faq -> note faq-google-antigravity-docs (ANTI); ARCHIVED (170075 B). "What are the model rate limits? Refer to the Plans documentation". Workspace: "gets a limited starter quota". ToS: no use of Antigravity entitlements inside third-party software; headless `agy -p` is permitted.
g. https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/ was already in the vault (note introducing-gemini-4-neon, fetched by another batch). I read it; did not re-archive (another batch owns it). Date Nov 18, 2026, "Last updated November 23, 2026". Quote: "Gemini 4 Neon is rolling out today in the Gemini API in Google AI Studio, Gemini for business..., for paid Google AI Pro and Ultra subscribers in Google Antigravity, and for Pro and Ultra subscribers in the Gemini app." API price quote: "$3 per million input tokens ($0.15 per million cached input tokens, a 95% discount) and $15 per million output tokens, with a 1 million-token context window." (These are the API denominators for ValueRank; Neon only.)

Also noticed in vault (other batch): pasqualepillitteri.it note "gemini-4-argon-leaves-antigravity-on-nov-30-as-carbon-arrives-for-ai-pro" (secondary, Italian blog, dated update "November 24, 2026"): says "Gemini 4 Carbon is now available to paid AI Pro users too... The plans page and the models table... say so" and "Argon will be removed on November 30, 2026"; also links to "Gemini 4 Carbon... price doubles on December 1" and a "free quota reset" article. No Google-primary page I fetched confirms the Nov 23 Carbon-to-Pro date, the Argon removal, the Dec 1 reset, or the 4x custom-agent billing revert. Treat those as unconfirmed by primary sources.

## Part A cut/raise table (this batch)
| Date | Provider | Plan(s) | Model(s) | Surface | Quote | Direction |
|---|---|---|---|---|---|---|
| 2026-11-18 | Google | paid AI Pro, Ultra | Gemini 4 Neon | ANTI | "Starting today, Gemini 4 Neon is rolling out across paid Google AI Pro and Google AI Ultra subscribers" (antigravity blog) | raises (access), no factor |
| 2026-11-18 | Google | Pro, Ultra | Gemini 4 Neon | APP | "for Pro and Ultra subscribers in the Gemini app" (blog.google) | raises (access), no factor |
| 2026-11-10 | Google | Ultra | Gemini 4 Carbon | ANTI | "Starting today, Google AI Ultra subscribers can build with Gemini 4 Carbon" | raises (access) |
| undated, per plans page by 2026-12-02 | Google | paid Pro | Gemini 4 Carbon | ANTI | "Gemini 4 Carbon is included on paid Google AI Pro plans... within the shared Gemini quota." | raises (access); date of change not found in primary source |
| 2026-11-30 | Google | all with upgrade path | n/a | ANTI | "highlight any quota with 20% or less remaining" | unclassifiable (UI) |
| 2026-11-05 to 2026-12-02 | Google | Pro/Ultra | n/a | both | prices $19.99 / $99.99 / $199.99; 5x / 20x vs Pro | no change found (May 19, 2026 blog: $100 and $200, 5X and 20X) |

## Not found
- Any numeric quota in Antigravity or the Gemini app (per plan or per model).
- Primary-source date for Carbon on paid Pro; Argon removal; Dec 1 reset; custom-agent 4x billing; any change to 5x/20x multipliers.
- Gemini app release-note entries for Neon/Carbon.
- Credit-to-dollar rate (page 17103110 not fetched).

## Leads not fetched
- https://support.google.com/googleone/answer/17103110 (purchase AI credits; price)
- https://antigravity.google/support , https://antigravity.google/docs/plans.md (markdown twin; may show last-modified)
- Changelog CLI / IDE / SDK sections (read from a rendered copy)
- Forum threads 203511, 205355, 203213, 204238, 207533, 203602 (entitlement/complaints)
- https://support.google.com/googleone/answer/14534406 (Use Google AI Pro benefits)
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/

## Totals
Notes added by me: 16 (10 assigned, 1 of them via the raw_to_text fallback, plus 6 chased: changelog, Carbon blog, forum 202536, AI credits help, Gemini release notes, Antigravity FAQ; the Neon launch post was a duplicate already in the vault). Phase 2 chased 6 of the 8-source cap. Long source flagged: changelog (101,396 words; only the App section Nov 9-30 read); recommend source-analyst or a CLI/IDE-section search. Per-note summaries and claims JSON were not written (time); the batch report holds the verbatim extractions.
