# Gap-fill: Google (cc-1, cc-2, cc-3, cc-7, cc-8), fetched 2026-12-02

Limits of this pass: Bash for `gh api` was denied (not worked around), so the 46 collapsed ("Load more") comments on GitHub #1890 were NOT read. WebSearch returned only generic results for most queries.

## cc-1: AdamHoltererer X post (FILLED; verdict: ineligible, ratio-derived)

Queries: "AdamHoltererer Antigravity Neon quota 21x plan price $420 month"; "Adam Holter 'How subsidized are the different tiers' Gemini 4 Neon ...". Neither found the post; URL was recovered from the Kevin13 forum JSON (note 205982, which printed it truncated as "<com/AdamHoltererer/status/2124931049327083971>").

Fetched:
- https://x.com/AdamHoltererer/status/2124931049327083971 -> note `adam-holter-on-x-how-subsidized-are-the-different-tiers-for-different-subscripti`; raw archive OK (200, 138541 bytes, plain GET, no JS; byte-exact of what the server returned). Crawler text has only the tweet text plus three replies; the figures are inside an image.
- https://cdn.syndication.twimg.com/tweet-result?id=2124931049327083971&token=a -> note `tweet-result`; gives `created_at` 2026-11-23T18:20:16.000Z, text "How subsidized are the different tiers for different subscriptions?", user Adam Holter @AdamHoltererer, 555.5K views per crawler. Not separately archived.
- Image https://pbs.twimg.com/media/HX1Fho9W0AAUupK.jpg?name=large -> archived (200, 106853 bytes). I read the image directly.

What the image says (verbatim reading, "Google AI / Gemini 4 Neon" row): Pro $20 = "21x"; Ultra 5x $100 = "24x"; Ultra 20x $200 = "48x". Other rows: ChatGPT "GPT-6.2 Sol" Plus $20 15x, Pro 10x $100 30x, Pro 20x $200 30x, Pro 500 $500 30x; Claude Opus 5.5 Pro $20 64x, Max 5x $100 77x, Ultra $200 66x. Footnote verbatim: "API dollars that $1 of plan fee buys at full use, tiers within one subscription. Priors live, Nov 23. Neon preliminary. Sol assumed = 6.1 Sol. GLM-5.4 off-peak quota at GLM-5.3 API prices."
(Note: tweet text and image do not contain the words "$420/month" or "Pro measured"; that phrasing is Kevin13's.)

Arithmetic (mine, labelled): 21 x USD 20 = USD 420 per month, which is what Kevin13 called "about $420/month". Same method: 24 x 100 = USD 2,400; 48 x 200 = USD 9,600 per month. Ratio Ultra 20x / Pro = 22.9x; Ultra 5x / Pro = 5.7x (vs plan-price ratios 10x and 5x; vs Google's "5x or 20x higher than AI Pro").

Part B row: handle AdamHoltererer; URL above; 2026-11-23; tiers Pro / Ultra 5x / Ultra 20x (all in one chart); model Neon (labelled "preliminary"); window: "at full use", no meter window; no tokens, no meter percent; effort/entrypoint not stated. FLAGS: ratio-derived, aggregator-style infographic, "preliminary", not a first-person meter observation, no meter-to-dollar tie. ELIGIBLE: NO. It does not add an independent Neon x Pro report; the Neon x Pro count stays 2 (flagged, correlated). It is a useful cross-check only: the chart's implied full-use value for Pro (USD 420/month) is 3.5x Kevin13's measured week-based figure (about USD 120/month), a gap the chart footnote does not explain.

## cc-2: GitHub #1890 "mascarenhas" (FILLED: tier NOT stated; Ultra count unchanged)

Fetched (already in vault, read via note `bug-agy-acp-agent-custom-agent-consumes-4x-gemini-quota-per-token-in-1517-vs-151`; raw archiver 403 per instructions = NOT byte-exact; crawler text only). Visible: issue body, comments 1-7 and 10-23; "46 remaining items" collapsed and unread.
- Issue opened "on Nov 26, 2026" (resetgemini.com secondary says 2026-11-26 05:49 UTC and names the opener "@mascarenhas"; the crawled GitHub page does not show the author login, so the handle is second-hand).
- Tier: body says only "(consumer OAuth plan, Gemini Models)". No tier stated anywhere in visible comments. -> NOT assignable to a cell.
- Model: Gemini 4 Neon (XHigh) only, headless `agy acp` stdio client, fresh sessions (0 cached tokens), 2 streamGenerateContent calls per run, zero tools.
- Verbatim: "~$6.00 API-equivalent per weekly percentage point on Gemini 4 Neon"; table rows: default agent 1.5.16 "$0.079041 ... 0.013173 pp ... $6.0004"; 1.5.17 default "$0.085758 ... 0.014293 pp ... $5.9999"; custom 1.5.16 "$0.038835 ... 0.006470 pp ... $6.0022"; custom 1.5.17 "$0.048201 ... 0.032133 pp ... $1.5001 ... 4.001x". Token counts e.g. "12,007 / 2,868" (in/out).
- Arithmetic (mine): USD 6.00 per weekly pp is 5.0x Kevin13's USD 1.20 per 1% (Pro, default agent) and 5.45x 12HCL's USD 1.10. That is consistent with Ultra 5x but equally consistent with other explanations (the Google "5x" is relative to Pro; it is NOT a tier statement). Do not assign.
- Flags: tier not stated; tiny deltas (0.006-0.014 pp) rely on `remaining_fraction` fine precision; no cache, no real workload. ELIGIBLE: NO (tier unstated). If the collapsed comments contain a tier statement, it would convert to Ultra 5x or other: unread.
- Staff wording (cc-8), verbatim, yaoshengzhe (labelled "Collaborator"), comment dated Nov 27, 2026: "This is intentional, not a regression. Conversations run by a custom agent (`.agents/agents/*`, plugin agents, and their subagents) are billed as custom-agent requests, which draw quota at a higher rate than the default agent." Issue closed as completed Nov 27, 2026.

Forum threads fetched this pass (Discourse JSON; archived byte-exact, plain GET):
- https://discuss.ai.google.dev/t/203314.json (note `203314json`), kun_qian 2026-11-21, "Gemini Ultra 5x" Neon Extra: "30 rounds of conversation ... used it all up" in a day and a half. No tokens or dollars. Staff reply Rebbanpalli_Naveen 2026-11-23. NOT eligible (no token/$ tie; "Extra" effort; Ultra 5x named).
- https://discuss.ai.google.dev/t/206452.json (note `206452json`), Panth_patel 2026-11-28 and replies to 2026-12-01 (Jio-bundled Pro, mixed models, no figures). NOT eligible. stucandoit 2026-11-29: "i'm down to only 25% allowance with 4 full days to reset. Oh i'm on the a.i pro plan." Orchestrator, no tokens. NOT eligible.
- https://discuss.ai.google.dev/t/208320.json (note `208320json`), Speer_Albert 2026-12-02: Pro (paid), Neon AND Carbon mixed, "64% burned" in ~20 h after Dec 1 reset, no tokens. NOT eligible (mixed models, no tokens, post-12-01 tripling regime unclear).
- https://discuss.ai.google.dev/t/205405.json: JUNK_CONTENT on fetch ("Missed the Nov 23 Carbon Global Quota Reset", Ultra); not read. Search snippet title only.
- ferghost1 / #2086 and Zydr114: not re-opened this pass; the shared-pool check was not done. Status: unchanged.

Result cc-2: NOT FILLED for a second Ultra row. Neon x Ultra 5x and Ultra 20x stay at n=1 each. Lead: #1890 collapsed comments (need a browser/"Load more" or authenticated API; `gh api` was denied).

## cc-3: Carbon (NOT FOUND)

Queries: "Gemini 4 Carbon Antigravity quota percent tokens Carbon only weekly Ultra usage"; "Gemini 4 Carbon price doubled December 1 API pricing Antigravity quota". No Carbon-only ledger, no Google statement tying the 12-01 API price change to Antigravity quota weighting. The search engine's snippet claiming "Gemini API pricing page shows one output price rising from $10 to $20 per million tokens on December 1, 2026" is unattributed to a model and is not a fetched page; do not use. Speer_Albert (above) is Neon+Carbon mixed. Carbon x any plan remains 0 eligible; 12-01 weighting unclassifiable.

## cc-7: Gemini app meter (PARTLY FILLED, Google primary)

Fetched and archived byte-exact (plain GET, 200):
- https://support.google.com/gemini/answer/16275805?hl=en (note `gemini-apps-limits-feature-availability-gemini-apps-help-2`, 1,684,823 bytes). Verbatim: "Gemini Apps have compute-based usage limits that determine how much you can interact with Gemini tools and features. These limits factor in the complexity of your prompt, the models and features you use, and the length of your chat. Your limit refreshes every 5 hours until you reach your weekly limit." Table: "AI Plus | 2x higher than standard limits; AI Pro | 4x higher than standard limits; AI Ultra | 5x or 20x higher than AI Pro limits depending on your subscription". "To view your usage limits: ... select Settings Usage Limits." Also: "Gemini Apps will notify you when you're close to your limit based on your plan's level." Credits: "AI credits are deducted based on standard API pricing for the specific model and complexity of request." Page has no revision date in the crawled text; classification vs 11-05: UNCHANGED/cannot date. Neon and Carbon not named on it.
- https://support.google.com/gemini/answer/17004136?hl=en (note `changes-to-gemini-model-access-and-limits-gemini-apps-help`, 1,630,947 bytes): "Starting in October 2026, there will be changes to model availability for Gemini Apps when you use a personal account." takes effect "for users without an AI subscription on October 9th". Pre-window; no Neon/Carbon, no change to Pro/Ultra limit multipliers.
Conclusion: a Usage Limits panel exists in the app (so "no visible meter" premise in Tension 4 is wrong as stated), but the Google page does not say it shows a percent. An unfetched search-result write-up (May-June 2026, Reddit-sourced; not opened) says the panel shows a "% used" bar with no units. No in-window user report tying that panel to tokens/$ for Neon or Carbon found (queries: "Gemini app Usage limits screenshot Neon weekly limit % used ..."; EN only; JP query not run). Gemini app x Neon/Carbon x Pro/Ultra: 0 eligible reports; cell is testable in principle but nothing found.

## cc-8: revert wording/date (FILLED from primary)

GitHub #1890, comment by yaoshengzhe (Collaborator), "Nov 30, 2026", verbatim: "As context, we initially made this change to combat abuse and the analytics suggested this would not have a meaningful impact to what our users could get done, but analytics don't replace user feedback. We have reverted this change, no update required on your end. We will look into additional ways to curtail abuse, and continue to invite feedback."
Part A classification: custom-agent 4x draw (agentScript=true) ran about 2026-11-26 (1.5.17) to revert 2026-11-30; net UNCHANGED for the plan, a transient CUT of "4.00x" (per #1890 table) in effective allowance for custom agents only; default agent unchanged ("The default agent and built-in agents are unchanged", 2026-11-27). Also: stai-code, Dec 1, 2026, Desktop IDE v44.9.1: "608.28M tokens / 3,137 requests recorded in that window even at a 91.2% cache hit rate" (Nov 26-30; plan not stated, models not stated; asks for retroactive reset, none granted in thread). Forum staff (Rebbanpalli_Naveen, per earlier note) 2026-12-02: forum cannot restore consumed quota.
Not checked: Antigravity changelog 1.5.20/1.5.21; any genuine 12-01+ quota change (Wisevoter claim not re-verified).

## Net effect for the orchestrator
- Neon x Pro: still 2 flagged eligible (12HCL, Kevin13); AdamHoltererer = ineligible ratio chart (2026-11-23), cross-check only.
- Neon x Ultra 5x / 20x: still n=1 each; #1890 USD 6.00 per weekly pp is Neon-only and precise but tier-unstated.
- Carbon: 0; Gemini app: 0.
- Unfetched leads: #1890 collapsed 46 comments; forum t/205405 (junk on JSON fetch; retry HTML); forum t/207924 (Ultra 5x desync, already in vault); resetgemini.com/gemini-4-limits (not opened).
