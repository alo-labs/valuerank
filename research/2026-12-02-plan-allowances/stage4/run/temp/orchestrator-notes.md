# Orchestrator notes — plan-allowance-model-evidence-e73309

## 15:06Z — wave 1 dispatched (12 fetchers, ~118 assigned URLs)

Archive mechanics decided:
- `hyperresearch fetch` stores extracted text, not raw HTML. Raw bytes come from `temp/archive_page.py` (plain GET, no cookies, no JS, challenge-detection) → `archive/` + `MANIFEST.tsv` (url, fetch_time_utc, sha256, bytes, http_status, file, note_id, status).
- help.openai.com: headless crawl4ai hits a Cloudflare JS challenge, but a plain GET is served the full article (verified: article text present; only Cloudflare's passive beacon script). This is NOT a bypass: no challenge solved, no cookies. Note created from archived bytes via `temp/raw_to_text.py` with a provenance banner.
- Caveat for README: "byte-exact" = exact bytes the plain GET received; dynamic pages differ per request (help.openai.com body differed by 1 byte between two GETs 19s apart: nonce). JS-rendered pages (X, YouTube, SPA docs) may archive as shells → recorded as such.

Early signals from searches (unverified until fetched):
- OpenAI Part A in window: GPT-6.2 launch 11-17; billing-undercount fix ~11-24..27 ("40% faster Astra / 25% faster Sol"), banked reset; Pro help page "updated 20h ago" (≈12-01): Pro 100/500 doubled Work+Codex allowance; Pro 200 lower allowance doubled; Ultrafast Pro 200 = GPT-6.2 Sol in Codex only; Fast 2.5x, Ultrafast 8x (GPT-6 Astra / 6.1 Sol). December shared ChatGPT+Codex allowance (announced ~11-02, date TBD). Plus "unchanged". Per-5h message estimates for Plus: Astra 6–50, Sol 17–180 (via aicatchup/betterclaw — need OpenAI primary).
- Google Part A: Carbon Ultra 11-10; Neon 11-18 (Pro+Ultra Antigravity); Carbon Pro Antigravity 11-23 w/ Argon bucket merged into Gemini bucket + quota reset; Dec 1 global reset; custom-agent 4x billing (agy 1.5.17) reverted. Google publishes no numerators ("high"/"highest"); Gemini app: Ultra 5x/20x of Pro.
- Meta Part A: Ember 11-09 "in all Muse Code subscription plans"; Everyday 10–50 prompts/5h, High 5x, Power 20x, Maximum 80x (secondary). Weekly unpublished.
- Part B expected density: GPT-6.2 moderate (GitHub issues, linux.do 4x Plus 5h measured ~$11.38 avg for 6.2-sol, trackers); Neon/Carbon thin-moderate (forum drain threads, wokey aggregator, goremy single-dev $330/5h Ultra); Muse Ember likely ~0.

## Batch 11 returned
- Reddit (5 endpoints) + Bluesky (2) → HTTP 403 to unauthenticated GET; escalated (ids 9–15). Reddit/Bluesky are UNAUDITED, not "not found".
- HN reached: 0 eligible; near-misses note created. Leads: codex-resets.com, antigravity-cli issue 1890 ("reverted" — 4x custom-agent billing?), fairbake.dev (API-price only).

## Batch 3 returned (16 notes)
- ARCHIVE GAP: session egress proxy denies plain GETs to github.com + api.github.com (403, "GitHub access to this repository is not enabled for this session"). Per /root/.ccr/README.md: policy denial → report, do not retry/route around. GitHub evidence = rendered text from the standard `hyperresearch fetch` notes only; README must say "not saved byte-exact" for every GitHub row. No escalation queued (not a site bot-wall).
- Eligible candidate: #64580 aungaung99, Plus, GPT-6.2 Sol Medium, 2026-11-29: 5h meter 100%→98% on one task, 68,468 tokens (68,155 in incl 47,872 cached; 313 out), Codex Desktop. Only token-based single-model single-tier row so far.
- Flagged: #64133 Plus mixed Sol Low + Astra High, 29,483,312 tokens, 97%→limit in ~23 min. #64301 Plus Sol Medium, no tokens. Pro 200/500 rows: not found.
- No OpenAI staff replies on any issue.

## Batch 1 returned (15 notes)
- Numerators (OpenAI primary): Plus 5h local messages Astra 6-50, Sol 17-180 (estimates); Pro "no five-hour usage limit", no numeric allowance; credits/1M in/cached/out Astra 200/10/1000, Sol 50/2.5/250; USD Astra $8/$0.40/$40, Sol $2/$0.10/$10; "no separate cache-write charge".
- Speed multipliers GPT-6.2: Fast 2x; Ultrafast 6x included, credits 3x thru 2027-02-28 then 6x. vs Pro-tiers page: Fast 2.5x, Ultrafast 8x for GPT-6 Astra/6.1 Sol → different model families, not a contradiction, but verify which page covers 6.2 (stale-page risk flagged by fetcher: developers.openai.com pricing still says Ultrafast Pro $500 only).
- Pro 100/500 doubling dated 2026-10-29 (PRE-window baseline). No limit/price change for Plus/Pro in window from primaries except 11-17 launch (models added).
- Undercount fix: NO primary found yet (only undated thsottiaux snippet). Batch 2 is chasing; key Part A gap.
- Leads: "Tibo on X ... Pro 100 = 10X, 200 = 20X, 500 = 50X" note exists — ratio.

## Batch 2 returned (~21 notes)
- PRIMARY found: Tibo X post 2026-11-26 "you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on Sol" (CUT, factors 40%/25%, baseline = discounted launch week) + banked reset for Go/Plus/Pro/Business.
- Tibo X 2026-11-08 (date via modelpeers): Pro no 5h limit; Pro 100=10X, 200=20X, 500=50X vs Plus → unclassifiable restatement (ratio).
- Help 20001625: Dec shared ChatGPT+Codex allowance measured in tokens; Instant chat excluded; sizes not found. Pro group on shared meter since 11-24.
- Help 20001498: banked reset semantics (Pro weekly only; needs <80% remaining).
- Ultrafast GPT-6.2 = 6x (Pro 500 both; Pro 200 Sol) vs 8x GPT-6/6.1. Help 20001516 still shows old 8x — stale page conflict.
- Help 20001516 has 5h message estimates for GPT-6/6.1 only (no 6.2 row) — conflicts with batch 1 finding (Astra 6-50 / Sol 17-180) from which page? → reconcile in step 3.
- Part B leads unfetched: r/codex 1xs110r, codex issue 58742, community 1417767 & 1411466.

## Batch 5 returned (16 notes)
- Google numerators: NONE numeric. Antigravity Pro "A high, generous quota, refreshed every five hours until the weekly limit is reached" (Neon/Carbon/Hydrogen shared Gemini quota); Ultra "The highest, most generous quota, refreshed every five hours". Gemini app: Pro "4x higher than standard limits"; Ultra "5x or 20x higher than AI Pro limits". AI credits "deducted based on standard API pricing".
- Prices $19.99/$99.99/$199.99 unchanged in window.
- Neon 11-18 Pro+Ultra Antigravity + Gemini app (blog.google); API $3/$0.15/$15. Carbon Ultra-only 11-10 (Antigravity blog); plans+models pages now include paid Pro (undated). 11-23 date, Argon merge, Dec 1 reset, 4x revert → NOT in any Google primary read. Gemini app release notes end 2026.11.19.
- WAVE 2: source-analyst on antigravity changelog note (CLI/IDE/SDK sections Nov 5–Dec 2); fetch googleone 17103110 (credit $ rate), blog.google gemini-4-carbon-now-available, @antigravity/varun X posts on Dec 1 reset & Carbon-Pro.

## Batch 4 returned (14 notes)
- ELIGIBLE: haowang, linux.do/t/topic/3204066, 2026-11-19, Plus, GPT-6.2 Sol, 4 × 5h windows: $11.93/$10.91/$11.51/$11.18, avg $11.38, ~80.89M input tokens; long-context tier pricing not counted; effort/entrypoint not stated. NOTE dated 11-19 = inside undercount window (11-17..11-26) → flag. Raw archive blocked by Cloudflare → escalated (browser lane).
- Wokey (aggregator, mixed models): Plus week ≈$47 (41 accts, 11-23..11-30), Pro $200 ≈$1,095 (14 accts); Pro 100/500 "collecting".
- Pre-6.2 trackers (inventivehq, finopsllm) = GPT-6 family, out of model scope; projected Plus/Pro500 = ratio-derived.
- Atlas ADE Claude-only → deprecated. GPT-6.2 Astra measured: not found. Pro tier 6.2 measured single-model: not found.

## Batch 6 returned (~17 notes)
- PRIMARIES: Google Carbon blog 11-10 ("rolling out to all Google AI Ultra subscribers in Google Antigravity, the Gemini app, and AI Mode in Search"); Neon blog 11-18 (upd 11-23): Antigravity paid Pro+Ultra, Gemini app Pro+Ultra; Varun Mohan X (11-23 via testingcatalog embed): Gemini quota reset all Antigravity users + paid Pro gets Carbon + Argon bucket removed, capacity moved into general Gemini bucket (no amount) → unclassifiable.
- Gemini app Carbon for Pro: NOT confirmed (still Ultra-only per chromegeek/pasqualepillitteri).
- Secondary only: 11-21 caching change "about 22% more done within your quota" (chromegeek; X primary unfetched) → potential RAISE (cache accounting) — WAVE 2 chase. Dec 1 reset + Argon/3.8 Flash removal: secondary only — WAVE 2 chase primary.
- Context window conflict Neon 512K (Antigravity docs per lapaasvoice) vs 1M (blog) — irrelevant to allowance, skip.
- Escalations: ppc.land #3, towardsai #5.

## Batch 12 returned (3 notes)
- ELIGIBLE: Tenriffa, community.openai.com thread 1422616, 2026-11-29, Plus, GPT-6.2 Sol medium standard, Codex Desktop macOS: 5h windows 100.5% (11-28 07:32–12:32Z) and 98.2% (12:38–17:38Z) + third exhausted; 761 records, 180.73M processed tokens (178.36M cached in, 2.02M uncached in, ~342K out) over 11-28 08:12Z–11-29 10:20Z — tokens NOT split per window (flag: multi-window aggregate). Post-fix date (after 11-26) → current metering.
- aungaung99 #64580 confirmed (from search JSON; comments unread). Post-fix.
- Near-misses: qirenzhr forum 208340 Ultra $200 Carbon+Neon mixed, 438,297 input tokens, self-computed ~$1.75, no meter % → ineligible (mixed, no meter).
- Part A: OpenAI correction EMAIL 2026-11-25 (second-hand, community 1420514) "40% faster ... 25% faster than last week". Date discrepancy vs X post 11-26 — record both.
- Muse Code GitHub: 923 hits, none measured Ember → not found. CLIProxyAPI #8656: "Muse Code subscriptions cover requests from the Muse Code client only." (Part A metering-scope context).
- Escalations: linux.do search #16, Zhihu #17.
- Note: GitHub *search* API reachable; per-issue/comments API + github.com HTML blocked by proxy policy.

## Batch 8 returned (~20 notes)
- Part A Google (X @_mohansolo / GH comments): 11-21 caching "+22% per quota" (RAISE, secondary-cited); 11-23 reset + Carbon to paid Pro (RAISE models); 11-24 Neon "12% less quota per task" (RAISE; X post NOT fetched); 11-25 Neon cache hit +4.5%, "28% more tasks within quota" (RAISE; fetched); 11-26..11-30 custom-agent 4.00x burn in agy 1.5.17, called intentional 11-27, reverted server-side 11-30 (CUT then restore; default agent unchanged); 11-30/12-01 Argon + 3.8 Flash removed from personal plans + full reset (model-menu cut; Neon/Carbon unaffected); 12-01 Carbon+Argon API price $2/$10 → $4/$20 (API, not plan — matters for ValueRank fallback cost; flag).
- Pre-window numerator: Antigravity blog 2026-05-19 "Changes to Antigravity plans": Ultra "5X worth of tokens"/"20X worth of tokens" vs Pro, shared Gemini quota "drawn down according to API pricing" — ratio numerator only.
- Part B: #1890 @mascarenhas 11-26, Neon XHigh, agy CLI, ~$6.00 API-equiv per WEEKLY % point (runs $5.9999–$6.0004) — INELIGIBLE: tier not stated ("consumer OAuth plan"); $ derived by reporter from token counts × list price (still measured tokens). Keep as flagged row.
- WAVE 2: antigravity-cli issues label comp:billing/quota; #1886 comments (11.5k words); fetch @_mohansolo 11-24 Neon post.

## Batch 7 returned (14 notes)
- Google staff (yaoshengzhe, Collaborator, GH #1890): 11-27 "This is intentional, not a regression ... custom-agent requests ... draw quota at a higher rate" (CUT, user-measured 4.00x); 11-30 "We have reverted this change" (restore).
- Neon Part B with tier:
  * 12HCL, Pro, Neon High, forum 206181, 2026-11-27: $1.10 per 1% weekly; "$18.39 used 16%" (11-23..25, default agent). Post-26th figures at 4x → exclude.
  * Kevin13, Pro, Neon High default agent, forum 206231/205982: 11-27 $0.562 for 0.469% weekly → $1.20/1%; re-test 11-30 after revert $1.20/1%. Exclude $19.97/72% (custom agent 4x). Are 12HCL and Kevin13 $ figures self-computed from tokens × list price? → check (derived flag).
  * ferghost1, Ultra 20x, Neon only high+xhigh, GH #2086 comment, 2026-12-01: T+1h55m after reset: 4.37% weekly, 6.13% 5h; 2,008,841 uncached in, 20,315,182 cache read, 285,546 out. Tokens only (no $). GitHub not byte-archived.
  * Zydr114, Ultra 5x, Neon Extra, forum 202481, 2026-11-19: ~15% weekly for ~17.5M uncached input, abnormal cache eviction; conditional.
- Carbon: no eligible. Vellerok_Olitos $16.69/$33.39 per Carbon-high turn (no meter). Jiarong_Van Pro mixed Neon→Carbon 48.92M tok, $17.75 = 40.74pp weekly (mixed).
- Wokey (derived regression): Pro ≈$92/wk, $24/5h; Ultra $199.99 ≈$1,300/wk, $370/5h. goremy: unnamed creator $330/5h, $1,139/wk Ultra $200.

## Batch 9 returned (~16 notes)
- Meta primaries (undated docs; launch 11-09 via press): Ember "now available in all Muse Code subscription plans"; subscriptions doc lists Ember under Everyday (inherited upward). Plan cards on dev.meta.ai/developer.meta.com still omit Ember (stale).
- Numerators: Everyday "10-50 prompts every 5 hours"; High 5x, Power 20x, Maximum 80x; $5/$15/$50/$200. Weekly allowance exists, unsized. One allowance shared across coding/image/3D. ">200K input tokens uses your plan's usage faster" (no factor). Contributor mode default "gives you more usage" (no factor). No top-ups.
- musecodes.io = unofficial fan site (not first-party) → secondary only.
- No dated Muse Code change ≥11-05 except Ember added 11-09 (RAISE models).
- Escalations 6,7,18 closed (recovered via archive).

## Batch 14 returned (wave 2 Google Part B)
- 12HCL verified: "Google AI Pro, paid, student discount"; agy CLI 1.5.18; Neon High; "$1.10" per 1% weekly 11-23..25 (default-agent-equivalent? — he runs `agy acp --agent` = custom agent; pre-26-Nov the custom agent was NOT 4x, so $1.10 is pre-4x). "$0.31" since 11-26 = 4x custom-agent → exclude. $ poster-priced at Neon list ($3/$15, cached 5%).
- Kevin13 verified (206231): Pro ("paid India student plan" per 205982), Neon High, agy 1.5.18: default agent 0.469% weekly = $0.562 → $1.20/1%; custom 1.810% = $0.543 → $0.30/1% (4x window, exclude); after revert (1.5.20, 11-30) both $1.20/1%. Poster-priced at list.
- Independence: separate accounts & separate measurements; Kevin13 diagnosed 12HCL's issue (not shared data). Treat as 2 independent measurements, note interaction. BOTH are student-discount Pro → flag (documentation silent whether same limits).
- Carbon: Jiarong_Van 206490 Pro 11-28: 213 req, 48.92M tok, $17.75, weekly 75.13%→34.39% (40.74pp); switched Neon→Carbon that day (mixed), agent type unstated, 4x window overlap → flagged/ineligible as single-model.
- Gemini app: not found. Ultra×Carbon: not found.
- Part A: forum staff 12-01 "Paid Google AI Pro plans include Gemini 4 Neon, Gemini 4 Carbon, Gemini 4 Hydrogen, Claude Sonnet 5.5, and Claude Opus 5.5" (unchanged/confirm). Background safety monitors draw plan quota (#1886 "about 2.6x normal burn"; a_memnynay 38.3% of used weekly) — user-reported metering rule, no provider ack → unclassifiable/Part A user-reported.

## Changelog source-analysis returned
- Antigravity changelog (crawler text, not byte-backed): NO numeric quota/price/credit entries 11-05..12-02; NO Dec-1 "3x weekly" entry; NO 4x custom-agent billing or revert entry; Carbon 11-10 card names no plan; Neon 11-18 card "Google AI Ultra, Google AI Pro, and Gemini Enterprise". CLI 1.5.22 (12-02): adds `agy usage`, fixes under-counted workflow child-agent usage/cost totals (metering display fix). 11-30 App: selector highlights quotas ≤20%. CLI 1.5.14 (11-21): AI credits separate meter from "normal model quota". 11-20 tooltip "latency and quota tradeoffs" for thinking effort (note vs brief's effort-invariance premise — report as source statement only).

## Batch 16 returned (Meta)
- Conflict 1 resolved: Meta subscriptions doc (fetched 2026-12-02T15:15:14Z) "Access to Muse Ember, Muse Spark, Muse Wonder and Muse Image" on Everyday, inherited upward; "you pay a flat monthly rate for usage of Muse Code, instead of paying per token". museplaybooks (2026-11-16, third-party) per-token claim refers to CONSUMER Muse app → reject for Muse Code.
- Conflict 2 resolved: onehuman 500M/3B weekly tokens = consumer Muse app (Power $20 / Maximum $100), NOT Muse Code → do not use.
- Part B Ember: 0 eligible. Venues: HN (Algolia comments+stories, launch thread 50429024), Simon Willison, Tokscale (617.2M tokens, no tier/meter), OpenCode Data, web search. Reddit/X/Bluesky/V2EX/LINUX DO/Zhihu not site-searched (blocked) → "not found via search", unaudited for blocked venues.
- Escalation #20 thenewstack.

## Batch 13 returned (Google primaries)
- Wisevoter "3x weekly on Dec 1" = MISDATED secondary: primaries are Pichai + Mohan X posts 2026-05-22 ("we're 3x'ing the weekly Gemini quotas AGAIN on all paid plans") — pre-window. Tag unreliable-secondary; README must list it as a rejected claim.
- Pinned Mohan X primaries (IDs decoded): 11-21 "+22%" (raise); 11-23 Carbon for paid Pro + reset (raise models); 11-24 Neon "12% less quota per task" (raise 12%); 11-25 "28% more tasks within quota" (raise); 11-26 Thanksgiving reset (reset only); 12-01 3.8 Flash + Argon leaving AGY + reset (model cut, not Neon/Carbon).
- 9to5google 12-01: client v2.37.0 highlights quotas ≤20%. RuntimeWire: Argon API calls redirect to Carbon on Dec 15 at $4/$20 (API).
- Not found: Ultra 5x/20x in Google Cloud doc (Enterprise only); AI credit $ rate (packs 2,500/5,000/20,000, no price on page).

## Batch 15 returned (OpenAI)
- (a) Plus 5h estimates Astra 6–50 / Sol 17–180 on learn.chatgpt.com/codex/pricing (= developers.openai.com/codex/pricing), unchanged on 12-02 after correction; 20001516 scoped to GPT-6 and points to Work & Codex page for 6.2 → NOT a conflict.
- (b) Speed multipliers table: 6.2 Fast 2x / Ultrafast 6x included; credits Ultrafast 3x thru 2027-02-28 then 6x; GPT-6/6.1 Fast 2.5x / Ultrafast 8x. Speed doc's "8x" is speed, not allowance.
- (c) Correction email(s): robban quote (community 1409401/1062, 2026-11-26T11:49Z) "Starting now, you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on GPT-6.2 Sol than you did last week." Date: 11-25 US / 11-26 SGT; X post "2:50 AM · Nov 26, 2026". "40% faster" undefined.
- ELIGIBLE #4 GPT-6.2 Sol × Plus: masik19772097-ux, codex #63912, 2026-11-25T13:06Z: "двух попыток, 85 обращений к модели, более трёх миллионов обработанных токенов с учётом кэша и 11% пятичасового лимита" via OpenCode 2.3.2 ChatGPT OAuth (third-party entrypoint), lower-bound tokens incl cache; pre/at correction boundary → flag.
- Near-misses: #63954 Plus Astra 16/15pp weekly per full 5h window (no tokens); #63097 Pro 100 Sol xhigh weekly 40→0 (no tokens); szhlopp Pro 200 Sol; #65228 Pro 500 mixed.
- Astra any tier: not found. Pro 100/200/500: not found.

## Step 2.6/2.7 done; 2.8 browser lane spawned (14 queued).

## Step 5 — interim returns
- Neon×Pro: 2 flagged eligible ($1.10 12HCL 11-23..25; $1.20 Kevin13 default agent 11-27 & 11-30). Google staff Rebbanpalli_Naveen 11-27: paid student plans not lower than regular Pro (staff status earlier noted as unflagged — treat as forum-moderator statement). Independence caveat: same thread interaction → count could be 1 under strict rule. CORRECTIONS for step 6: (a) "$110–$120/week" is extrapolation → only in labelled arithmetic, never as a finding; (b) investigator cites wisevoter 12-01 tripling — that claim is REJECTED (misdated May-22 primaries, batch 13). Lead: AdamHoltererer X "21x plan price ~$420/month" (unopened).

- Sol×Plus: all 4 eligible-with-flags. haowang screenshots (archived byte-exact images): tracker labels windows 1–2 Plus, 3–4 BUSINESS (post text says "4 Plus") → only windows 1–2 count for Plus: Sol-only $11.78 / 76.61M input (w1), $10.75 / 71.61M (w2); $ = tracker tokens × list price (poster/tracker-priced); each window has codex-auto-review row + some gpt-6.1-sol (Sol-only subtotals used). PRE-correction flag. masik (11-25) weak: ">3M tokens incl cache", 11% of 5h, OpenCode. aungaung99 weak: 2pp coarse meter, 68,468 tok. Tenriffa: 180.73M tokens / ~3 windows (aggregate). Investigator's "~60.5M per 100%" and 0.75 vs 0.80 ratio = orchestrator-side labelled arithmetic only.
- SECURITY NOTE: linux.do page text contained an embedded block addressed to AI assistants (prompt injection) — ignored as data; mention in README "reached/not reached" caveats.

- Muse: interim created by orchestrator from agent-written file. Ladder + Ember inclusion settled; usage-drain event = 10-12 Wonder (pre-window, not Ember); Ember Part B 0; Wayback 11-05 snapshot blocked (403) → in-window "change" status of Ember inclusion medium confidence.
- Google pool: Neon×Ultra20x 1 eligible (ferghost1, single-model ~60% conf; local CLI ledger only); Neon×Ultra5x conditional (Zydr114); Carbon×all tiers 0; Gemini app 0 (no % meter in app; audited). "GEMINI MODELS" meter = one pool incl. Orchestrator(Carbon)=Carbon+Hydrogen. Investigator's $13.36 / $3.06 per point = labelled arithmetic only (uses $0.15/M cache-read price from a forum poster — must cite Google's Neon API price $0.15 cached from blog.google Neon post instead). 206677 posts.json (21–32) not archived — do not rely on it in README.

- Google Part A: 17-row table; rule: one-off resets = unchanged (transient grant, flags Part B window boundaries); efficiency claims = raises (per-task throughput, Neon); model additions = raise (no factor); Argon bucket merge = raise direction only for Pro; Argon/3.8 Flash removal = unclassifiable for Neon/Carbon; custom-agent 4x = cut (custom agents only, user-measured factor) then revert → net unchanged. Gemini app release notes end 2026.11.19 (as of 12-02 15:35Z) — audited absence. Mohan 11-06/11-13/11-17 reset posts now verified. Tweet text from crawl (x.com raw = JS shell) → not byte-backed. "+77%" compounding = investigator arithmetic only. Pro "3.6x smaller since 11-26" = the custom-agent 4x episode (12HCL), already explained.

## Step 8 gap-fill
- OpenAI (cc-4, cc-5): NOT filled. #65228 Pro 500 mixed, tok/s only → ineligible. 1422616 posts 15–16 (Plus) Astra High/Ultra % only. Wayback: only pre-6.2 snapshots (help 9793128 2026-09-18; codex pricing 2026-07-08); CDX blocked by egress policy. NEW Part A row: Codex changelog 2026-11-17 "With GPT-6.2 Sol, you can complete more tasks on the same paid plan than with GPT-6.1 Sol." (raise, no factor) + Ultrafast inclusion Pro 200 (Sol) / Pro 500 (both) (cannot be classified / raise of mode access).

- Google (cc-1,2,3,7,8): no count changes. AdamHoltererer X 2026-11-23 infographic "API dollars that $1 of plan fee buys at full use": Neon Pro 21x, Ultra 5x 24x, Ultra 20x 48x, "Neon preliminary" → Part B row flagged derived/ratio (no meter, no tokens), INELIGIBLE. #1890 Neon XHigh "~$6.00 API-equivalent per weekly percentage point" tier unstated ("consumer OAuth plan") → ineligible. Gemini app: Gemini Apps Help says limits viewable at "Settings → Usage Limits" → CORRECT Tension 4: the app has a usage panel; still 0 in-window reports tying it to tokens/$ for Neon/Carbon. Revert wording confirmed (yaoshengzhe 11-27 "This is intentional, not a regression." / 11-30 "We have reverted this change, no update required on your end."). #1890 46 collapsed comments unread (gh api denied).

## Step 10 — 3 drafts spawned (A breadth/Part A, B depth/Part B, C per-cell practitioner)
Synthesis plan thoughts (for step 11):
- Final skeleton = required headings 1–6 + Sources. Part A table should come from A (completeness), Part B tables + near-miss table from B (rigor), per-cell verdicts + reached/not-reached per-venue table from C.
- Must-commit verdict lines (current best): Sol×Plus 4 (2 PRE haowang w1–w2 / masik; 2 POST Tenriffa / aungaung99; 2 weak); Sol×Pro100/200/500 0; Astra×all 0; Neon×Pro 2 (student-discount; poster-priced; default agent); Neon×Ultra5x 0 clean + 1 conditional (Zydr114) — decide: count as 1 flagged-conditional? Brief says list reports with flags; Zydr114 is one model one tier with tokens + % → eligible-with-flags (anomaly) — B may argue ineligible; synthesizer to state as "1 (conditional)"; Neon×Ultra20x 1 (ferghost1 tokens); Carbon×all 0; Gemini app×all 0; Ember×all 0.
- Sources section must carry dates; README copy needs archive pointer (MANIFEST rows, NOT_ARCHIVED list).

## Step 11 done
- Synthesis pass 2 = 8,273 words; compression pass (the one permitted) → 6,205 words; gate target 2,000–5,000 (±20% → max 6,000). STILL OVER by ~205. Must be fixed by Edit hunks: patcher (step 14) must be NET-NEGATIVE; polish (step 15) cut ≥ 600 words to land ≈ 5,400–5,600 with buffer. Candidate cuts: Outlook paragraph, §2 prose duplicating table, §6 tweet-ID dates list, Sources titles shortened.
- Quote-integrity: 0 errors after orchestrator fixed escaped quotes (L172) and number-quoting (L180).
- Compression dropped: early Nov resets 11-06/11-13/11-17, Pro chat+work pilot row, several near-misses (Dialogue, szhlopp, PerfectScholar, Jiarong_Van, goremy) — critics may ask for them back; patcher must add only compactly.

## Step 12 notes for patcher
- Depth finding 6 (Rebbanpalli staff status): ALREADY VERIFIED by orchestrator from archived JSON discuss.ai.google.dev/t/205982.json → staff=False, moderator=False, admin=False, title "Regular". Keep "non-staff" wording. Neon×Pro count stays 2 with flag "student-discount Pro; equivalence to standard Pro not confirmed by Google" (not 0 — the brief's tier test is the plan named, which is Google AI Pro).
- Word budget: gate counts 6,205 (not wc's 5,975). Patcher must be NET-NEGATIVE.

Key eligibility risks to watch:
- Antigravity Gemini pool is SHARED across Carbon/Neon/Hydrogen → many reports are mixed-model unless the user says they used only one model.
- Trackers (Wokey, Atlas, inventivehq, finopsllm) = aggregators; often mix models; flag.
- Billing-undercount window 11-17..~11-26 means GPT-6.2 reports from that week measured a discounted meter — must flag date relative to fix (a factual note, not an adjustment).
