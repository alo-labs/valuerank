# Fetch batch 9: Meta primary sources for Muse Ember / Muse Code plans (Part A)

Fetch date: 2026-12-02. All archive paths are under /home/user/hr-vault/research/runs/plan-allowance-model-evidence-e73309/archive/ (see MANIFEST.tsv for sha256 and bytes). All archives are raw bytes from a plain GET (no JS executed) unless marked NOT_ARCHIVED.

## Headline findings

1. Meta first-party docs say Ember IS on all four Muse Code plans.
   - Blog (dev.meta.ai/resources/blog/build-with-muse-ember): "Muse Ember is now available in all Muse Code subscription plans". Page is undated; the date 2026-11-09 comes from press (TestingCatalog dated 9 Nov 2026, Unite.AI, Fello, CASRAI).
   - Docs (dev.meta.ai/docs/muse-ember, Availability): "Muse Ember is on Model API and in Muse Code, on pay-as-you-go and with any subscription." Table row: "Pay-as-you-go and every plan".
   - Docs (dev.meta.ai/docs/muse-code/subscriptions, Everyday Usage): "Access to Muse Ember, Muse Spark, Muse Wonder and Muse Image". High, Power and Maximum are "Everything from the ... plan", so inherited.
2. CONFLICT between Meta's own pages: the marketing plan cards on dev.meta.ai/models/muse-ember and developer.meta.com/ai/products/muse-code (both fetched 2026-12-02) still read "Access to Muse Spark, Muse Wonder and Muse Image" (Ember NOT named) for Everyday Usage. Fello (Nov 9) says the same: "The plan cards on November 9 still listed Muse Spark, Muse Wonder and Muse Image, not Ember". The docs page and the blog name Ember. Treat the docs and blog as the controlling statements (they are the more specific and later-edited pages, but neither is dated). The musecodes.io pricing page (checked 2026-10-19, before launch) also lacks Ember, which is expected.
3. Plan numerators: Meta publishes NO token, dollar or credit numerator. The only published numerator is "Send 10-50 prompts every 5 hours, including image and video uploads" for Everyday, plus multipliers 5x / 20x / 80x "more usage than the Everyday Usage plan". Not found: any weekly numerator, any per-model weighting, any Ember-specific factor.
4. Weekly limit EXISTS in Meta's own docs: "Your plan has a five-hour allowance and a weekly allowance. Both limits apply, separately from your monthly billing cycle." No weekly figure published. (musecodes.io says "its subscription docs don't mention a separate weekly cap", which is stale/wrong against the current docs.)
5. Metering rule relevant to Ember: "On a Muse Code subscription, a request with more than 200K input tokens uses your plan's usage faster." No factor stated. Shared allowance: "Your subscription includes a usage allowance shared by the work you do in Muse Code, including coding, image generation and 3D asset creation." Contributor mode default-on: "you get more usage from your plan in exchange for letting Meta use your content to train future Meta models" (no factor stated).
6. No Meta-dated change since 2026-11-05 to plan price or multipliers found. The only in-window event is Ember being added to the plans on ~2026-11-09 (launch). Pre-window events (all via third party musecodes.io only, not confirmed by a Meta page): Aug 31 2026 plans left beta; Sept: High 3x->5x and Power 10x->20x "without an announcement"; Oct 12 Maximum $200 80x added.
7. Muse Code changelog (dev.meta.ai/docs/muse-code/changelog, 69k words) has no version numbers or dates in the scraped text and no mention of Ember, plan multipliers or weekly caps. It does record: `muse usage` shows allowance "(window and weekly use, reset times, tier)"; `usage/read` returns "the last-seen 5-hour and weekly windows"; near-limit warnings. No dated entry around 2026-11-09 recoverable (raw has no 2026-1x dates).

## Per-URL ledger

| URL | note id | archive | source date | party | notes |
|---|---|---|---|---|---|
| dev.meta.ai/resources/blog/build-with-muse-ember | start-building-with-muse-ember-our-smallest-most-efficient-model | ARCHIVED 752330 B sha 3c069b76...068f1 | undated on page (CASRAI confirms undated; launch 2026-11-09 per press) | FIRST-PARTY Meta | "available in all Muse Code subscription plans"; API $0.10/$0.50, >200k $0.30/$1.50; example runs "cost about $3.96 at pay-as-you-go prices" (API-priced, not plan usage) |
| dev.meta.ai/models/muse-ember | muse-ember-meta-devmetaai-model-page | ARCHIVED 817597 B sha 833dfbf8...f6fc; headless fetch blocked (bot page); note built from archived raw via raw_to_text | undated | FIRST-PARTY Meta | plan cards without Ember named; "Build with Muse Ember on Muse Code ... Get started with our Muse Code subscription plans" |
| musecodes.io/pricing/ | muse-code-pricing-plans-5200-subscriptions-or-pay-as-you-go | ARCHIVED 51834 B sha 76fe74ec...dbdbb | "checked October 19, 2026" | THIRD-PARTY | footer: "(c) 2026 musecodes.io" and "This is an unofficial fan site, not affiliated with Meta Platforms, Inc."; its Subscribe buttons link out to developer.meta.com/ai/products/muse-code/. Not first-party. |
| musecodes.io/blog/meta-muse-vs-muse-code/ | meta-muse-vs-muse-code-which-subscription-do-you-actually-need-muse-code | ARCHIVED 33316 B sha baa3d403...a8f | undated (post-Oct 12) | THIRD-PARTY (same fan site) | source of the Sept silent 3x/10x -> 5x/20x claim and Oct 12 Maximum date |
| testingcatalog.com/meta-launches-muse-ember-for-low-cost-agentic-tasks/ | meta-launches-muse-ember-for-low-cost-agentic-tasks-testingcatalog | ARCHIVED 96339 B sha 423445ea...0d61; headless fetch blocked; note built from archived raw | 9 Nov 2026 | THIRD-PARTY (AI-drafted, human-reviewed) | no plan terms; confirms launch date, quotes @finkd-type posts "Available today on the Meta Model API and in Muse Code" via Zuckerberg embed (embedded in Fello) |
| unite.ai/meta-releases-muse-ember-... | meta-releases-muse-ember-for-lower-cost-agent-and-coding-work-uniteai | NOT_ARCHIVED: HTTP 403 to plain GET (error body kept). Text came from hyperresearch crawl only, so no byte-exact copy | "November 9, 2026" launch date in text; article undated | THIRD-PARTY (AI-generated author) | no plan terms |
| runtimewire.com/article/meta-launches-muse-ember-... | meta-launches-muse-ember-and-prices-it-at-010-per-million-input-tokens-for-agent | NOT_ARCHIVED: HTTP 503. Note body is a paywall/verification stub, effectively JUNK | 9 Nov (launch) | THIRD-PARTY | no usable content; recommend deprecate |
| casrai.org/news/meta-muse-ember-model-release-2026 | meta-releases-muse-ember-10-a-low-cost-hosted-casrai | ARCHIVED 163132 B sha 71c00cae...f67 | Published 12 Nov 2026, updated 27 Nov 2026 | THIRD-PARTY | only plan claim: "available in all Muse Code subscription plans" (cites Meta blog); notes Meta blog is undated |
| felloai.com/muse-ember/ | meta-muse-ember-price-benchmarks-and-the-200k-catch | ARCHIVED 113496 B sha 415c97de...ff4e73 | Updated November 9, 2026 | THIRD-PARTY (app vendor, has promo) | source of the "plan cards ... not Ember" observation |
| datacamp.com/blog/muse-ember | metas-muse-ember-a-low-cost-ai-model-for-agents-datacamp | NOT_ARCHIVED: 403 Cloudflare challenge on plain GET (challenge bytes kept, not bypassed). Text came from hyperresearch crawl only, so no byte-exact copy | "This week" after 9 Nov 2026; no explicit date | THIRD-PARTY | no plan terms |

## Chased primary pages (Phase 2; 8 fetched)

| URL | note id | archive | date | verdict |
|---|---|---|---|---|
| developer.meta.com/ai/products/muse-code/ | muse-code-meta | ARCHIVED 721281 B | undated | first-party; plan cards w/o Ember; model price table includes muse-ember-1.0 (<200k $0.10/$0.004/$0.50; >200k $0.30/$0.012/$1.50) |
| dev.meta.ai/docs/muse-code | muse-code-meta-model-api | ARCHIVED 310563 B | undated | first-party overview; points to auth/billing, Subscriptions, Changelog docs |
| dev.meta.ai/docs/muse-code/subscriptions | subscriptions-meta-model-api (note existed from another fetcher; backlink added) | ARCHIVED 361627 B sha fae89576...bb598 | undated | KEY first-party plan doc (see headline 1, 4, 5) |
| dev.meta.ai/docs/muse-ember | muse-ember-meta-model-api | ARCHIVED 252173 B | undated | KEY: "Pay-as-you-go and every plan"; ">200K input ... uses your plan's usage faster" |
| dev.meta.ai/docs/pricing-rate-limits | pricing-and-rate-limits-meta-model-api | ARCHIVED 305713 B | undated | API pricing only; Ember Standard mode only; no Contributor variant on API |
| dev.meta.ai/docs/muse-wonder | muse-wonder-meta-model-api | ARCHIVED 254774 B | undated | Wonder on every plan; Wonder Full on Power and Maximum |
| dev.meta.ai/docs/muse-code/configuration | configuration-and-context-meta-model-api | ARCHIVED 423226 B | undated | `contributor_mode_enabled` "On for subscriptions"; nothing on allowances |
| dev.meta.ai/docs/muse-code/changelog | changelog-meta-model-api | ARCHIVED 3929666 B | undated; versions/dates absent in scrape | no Ember/plan-change entries found by grep |
| research.meta.ai/blog/muse-ember | introducing-our-smallest-most-efficient-model-muse-ember | ARCHIVED 686199 B | undated in scrape | first-party launch post; no plan terms; API pricing and AA cost-per-task ($0.136 at max) |
| dev.meta.ai/docs/muse-code/auth | (no note; fetch returned AUTH_REQUIRED false positive, escalation #18 queued) | ARCHIVED 319510 B sha 8b513e97...444ba; text at temp/body-meta-muse-code-auth.md | undated | "Muse Code supports pay-as-you-go billing and a monthly subscription."; no numerators. Escalation #18 is unnecessary (content obtained from plain GET); #6 (dev.meta.ai/models/muse-ember) and #7 (testingcatalog) likewise obtained via archived raw. |
| dev.meta.ai/docs/pricing | none | 404 NOT_ARCHIVED | | wrong path |

## Part A items (Meta / Muse Ember)

| Date | Provider | Plan(s) | Model | Source | Verbatim quote | Class |
|---|---|---|---|---|---|---|
| 2026-11-09 (press date; Meta page undated) | Meta | Everyday, High, Power, Maximum | Muse Ember | https://dev.meta.ai/resources/blog/build-with-muse-ember | "Muse Ember is now available in all Muse Code subscription plans" | Raises (model added to the plans); no factor stated |
| undated | Meta | Everyday (inherited by others) | Ember, Spark, Wonder, Image | https://dev.meta.ai/docs/muse-code/subscriptions | "Access to Muse Ember, Muse Spark, Muse Wonder and Muse Image" | unchanged price; inclusion statement |
| undated | Meta | all | Ember | https://dev.meta.ai/docs/muse-ember | "On a Muse Code subscription, a request with more than 200K input tokens uses your plan's usage faster." | Cuts for >200K requests; factor not stated |
| undated | Meta | all | all | https://dev.meta.ai/docs/muse-code/subscriptions | "Your plan has a five-hour allowance and a weekly allowance. Both limits apply, separately from your monthly billing cycle." | unclassifiable (no figures); metering rule |
| undated | Meta | all | all | same | "Your subscription includes a usage allowance shared by the work you do in Muse Code, including coding, image generation and 3D asset creation" | shared allowance rule |
| undated | Meta | all | all | same | "In Contributor mode, you get more usage from your plan in exchange for letting Meta use your content to train future Meta models." | raises for Contributor on; factor not stated; default on |
| undated | Meta | Everyday | all | https://dev.meta.ai/docs/muse-code/subscriptions (and developer.meta.com page) | "Send 10-50 prompts every 5 hours, including image and video uploads" | numerator (only one published) |
| undated | Meta | High / Power / Maximum | all | same | "5x more usage than the Everyday Usage plan"; "20x more usage than the Everyday Usage plan"; "80x more usage than the Everyday Usage plan" | multipliers |
| undated | Meta | Everyday/High vs Power/Maximum | Wonder Full | same | "Access to Muse Wonder Full, the higher-capability variant of Muse Wonder" (Power) | model inclusion |
| undated | Meta | all | all | same | "You can upgrade to the next plan, or wait until your limit refreshes. If you are on the Maximum Usage plan, you must wait" | no top-ups |
| Pre-window, Sept 2026 | musecodes.io (THIRD-PARTY) | High, Power | all | https://musecodes.io/pricing/ | "High and Power launched at 3x and 10x; Meta raised them to 5x and 20x in September without an announcement." | Raises 5/3 = 1.67x (High) and 20/10 = 2x (Power); arithmetic mine, claim unconfirmed by Meta |
| Pre-window, 2026-10-12 | musecodes.io (THIRD-PARTY) | Maximum | all | https://musecodes.io/blog/meta-muse-vs-muse-code/ | "Maximum Usage ($200), added on October 12, gives eighty times." | new tier |
| Pre-window, 2026-08-31 | musecodes.io | all | | pricing page | "Added when Muse Code left beta on August 31, 2026" | |

Not found: any Meta-dated change on/after 2026-11-05 to plan prices, multipliers, weekly or five-hour numerators other than Ember's inclusion; any Meta statement of dollar, token or credit quota; any Ember weighting versus Spark/Wonder; any Meta help-center usage-limits article (dev.meta.ai/help not fetched; the docs reference "Help Center" at the sidebar, not chased); any Meta release-notes entry dated 2026-11-09 in the changelog.

## Provider-published numerators (verbatim)
- "Send 10-50 prompts every 5 hours" (Everyday). Multipliers 5x / 20x / 80x of Everyday.
- Arithmetic (labelled, mine): 5x of 10-50 = 50-250; 20x = 200-1000; 80x = 800-4000 prompts per 5 hours IF multipliers apply linearly to both ends. Meta does not state this.
- Meta's own pay-as-you-go benchmark costs (NOT plan usage): Pygments run "about $3.96 at pay-as-you-go prices: $2.12 for Muse Wonder and $1.84 for Muse Ember", 158M Ember input tokens vs 4.4M Wonder; photo job "$1.33: $0.81 for Muse Wonder and $0.52 for Muse Ember" (blog says "$0.50" in one place and "$0.52" in another).

## Source-conflict summary: Ember on all four plans?
- YES: Meta blog ("all Muse Code subscription plans"), Meta docs/muse-ember ("every plan"), Meta docs/subscriptions (Everyday lists Ember; others inherit), CASRAI (cites blog).
- NO/silent: Meta marketing plan cards on dev.meta.ai/models/muse-ember and developer.meta.com/ai/products/muse-code (Ember not named; as of 2026-12-02 fetch), Fello (Nov 9), musecodes.io (Oct 19, pre-launch).
- Resolution: not a real contradiction about access; the plan-card text is stale/incomplete. Recommend the README cite the docs/subscriptions and docs/muse-ember pages.

## Flags
- Escalations auto-queued by hyperresearch: #6 (dev.meta.ai/models/muse-ember), #7 (testingcatalog), #18 (dev.meta.ai/docs/muse-code/auth). All three were recovered from plain-GET archives; orchestrator may close them.
- Notes auto-tagged "openai" and "part-b-report" appeared on two notes I created (muse-ember-meta-devmetaai-model-page, meta-launches-muse-ember-for-low-cost-agentic-tasks-testingcatalog); those tags are wrong for this batch (not from me).
- Long source: changelog-meta-model-api is 69,091 words; low value (no Ember/plan entries found), do not delegate.
- Transient: the Bash tool was briefly denied mid-session, then worked again; no steps were skipped.
- Unfetched leads: Meta Help Center (dev.meta.ai/help/...), accountscenter.meta.com subscription page (login-gated), Meta X posts (@AIatMeta, @finkd, @alexandr_wang), research.meta.ai/static/muse-ember-evaluation-report, thenewstack.io/meta-muse-ember-launch/, interestingengineering.com Meta Muse Ember, artificialanalysis.ai/models/muse-ember.
- Notes with no summary yet (left as drafts): the Meta docs notes other than subscriptions; musecodes blog; Fello; CASRAI; DataCamp; testingcatalog.
