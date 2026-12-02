---
title: Interim report — neon-pro-student-custom-agent-4x-and-list-price-derivation
id: interim-report-neon-pro-student-custom-agent-4x-and-list-price-derivation
tags:
- plan-allowance-model-evidence-e73309
- locus-neon-pro-student-custom-agent-4x-and-list-price-derivation
created: '2026-12-02T15:34:33.097936Z'
updated: '2026-12-02T16:36:00.271856Z'
status: review
type: interim
deprecated: false
summary: 'Neon x AI Pro: 2 flagged eligible reports (about 1.10 and 1.20 USD per 1%
  weekly); 4x-window 0.30/0.31 excluded; student Pro = paid Pro per Google staff;
  observers correlated via one forum thread'
---

# Interim report: neon-pro-student-custom-agent-4x-and-list-price-derivation

**Locus question:** Do 12HCL ($1.10/1% weekly) and Kevin13 ($1.20/1%) constitute 2 independent eligible Gemini 4 Neon x Google AI Pro reports?
**Flavor:** dialectical

## What the corpus already said
Forum 206181 (12HCL), 206231 (Kevin13), 205982 (Kevin13 original) and GitHub #1890 were already in the vault: [[paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-36x-smaller-s]], [[antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent]], [[bug-agy-acp-agent-custom-agent-consumes-4x-gemini-quota-per-token-in-1517-vs-151]]. The vault bodies for the two forum notes are only the rendered first posts; the later replies (which carry the decisive facts) were absent, so I fetched the Discourse JSON for all three threads.

## What the new sources say (fetched 2026-12-02, archived byte-exact via archive_page.py, plain GET)
- [[206181json]] https://discuss.ai.google.dev/t/206181.json (3 posts). Post 1, 12HCL, 2026-11-27T08:43Z: "Plan: Google AI Pro, paid, student discount. Antigravity shows 'Google AI Pro'. Client: Antigravity CLI 1.5.18. Model: Gemini 4 Neon (High)." Table "Measured at Gemini 4 Neon API list prices ($3 / $15 per million tokens, cached input at 5%)": per 1% weekly "about $1.10" (23-25 Nov) vs "about $0.31" (since 26 Nov 13:21 UTC+5); per 1% of 5h "$0.26 - $0.34" vs "$0.076 - $0.114"; full 5h about $29 vs about $8; "25 Nov: $18.39 of Neon used 16% of the weekly limit"; "about 50-70k input tokens and about 4k output tokens per request". No cached/uncached split. "a second account in my family group shows the identical meter". Post 2 (Kevin13) diagnoses the 4x. Post 3, 12HCL, 2026-11-27T11:23Z: "My app starts agy acp --agent <file>, and the plain agy app (default agent) was never affected... default agent (agy app): $0.48 of API usage moved the 5-hour limit ~1.0%; custom agent (agy acp --agent): $0.37 moved it ~5.5%, and the week 1.86%"; "The jump lines up with 1.5.17 arriving on my machine around midday on 26 Nov".
- [[206231json]] https://discuss.ai.google.dev/t/206231.json (8 posts). Post 1, Kevin13, 2026-11-27T11:02Z: "Google AI Pro, Linux, agy 1.5.18, Gemini 4 Neon (High), interactive CLI"; quota read from `/usage` JSON `remaining_fraction`; token cost "taken from the conversation DB and priced at Neon API rates ($3/M input, $0.15/M cached, $15/M output)"; custom $0.543 -> 1.810% weekly / 7.24% 5h; default $0.562 -> 0.469% weekly / 1.87% 5h; "$0.30" vs "$1.20" per 1% weekly. Post 2: not ACP, plain interactive CLI. Post 3 (2026-11-28), engineer on #1890 (quoted second-hand): "This is intentional, not a regression." Post 7 (2026-11-30T08:53Z), after revert, agy 1.5.20, about $0.50 per side: "Custom agent (--agent): $1.20 per 1% of the weekly limit... Default agent: $1.20 per 1%, unchanged". Post 8 (2026-12-02), forum staff Rebbanpalli_Naveen confirms the revert and adds "forum support cannot manually adjust or restore previously consumed quota".
- [[205982json]] https://discuss.ai.google.dev/t/205982.json. Kevin13, 2026-11-27T00:37Z, "paid India student plan"; since the 3 PM IST 26 Nov reset: 305 requests, 2.0M uncached input, 41.3M cached input (95.5% hit), 0.52M output; "exact per-request sum... $19.97"; used 72% of weekly; 5h limit ran out after about $7.40 (all custom agent, as later learned). Post 2 corrects: default-agent weekly limit worth ~$120. Post 3, Google forum staff Rebbanpalli_Naveen, 2026-11-27: "paid student plans do not have lower Antigravity limits than regular AI Pro plans per the Plans page".
- Antigravity Plans page (archived, in vault) https://antigravity.google/docs/plans: separates "Paid Google AI Pro subscribers" from "Google AI Pro trial subscribers (standard free and promotional trials)" who get "A lower quota entitlement". It does not mention students. Google One page https://one.google.com/about/google-ai-plans/, footnote 14: student offers "provide students with discounted pricing and benefits on the Google AI Plus and Google AI Pro plans", SheerID verification. So Google's documented line is paid vs trial/promo; the explicit student statement is forum staff, not a docs page.
- Context: Wisevoter 2026-12-01 (aggregator stub, archived): Pichai "tripled weekly Gemini quotas for all paid Antigravity plans". This postdates all figures here, so $1.10-$1.20 describe the pre-tripling regime.

## Per-report table
| handle | URL | date | tier | model | agent | window | verbatim figures | tokens | effort/entry | flags | eligible? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 12HCL (pre) | forum 206181 post 1 | 2026-11-27 (data 23-25 Nov) | AI Pro paid, student discount | Neon | app uses `agy acp --agent` (custom) but pre-1.5.17, so 1x | weekly + 5h, 23-25 Nov | "about $1.10" per 1% weekly; "$0.26 - $0.34" per 1% 5h; "$18.39 ... 16%" (25 Nov) | 50-70k in / ~4k out per request; no cache split | High; ACP app | poster-priced at list from logged tokens; student; day-level aggregate | yes, with flags (weaker) |
| 12HCL (4x window) | same | 2026-11-26/27 | same | Neon | custom, 4x | weekly/5h | "about $0.31"; "$15.90 ... 50%"; "$9.12 ... 30%"; "$7.73 (41 requests)" 5h | same | High | 4x artefact, later reverted | NO |
| 12HCL A/B | 206181 post 3 | 2026-11-27 | same | Neon | default | 5h | "$0.48 ... ~1.0%" of 5h | ~50k ctx | High; agy app | single A/B, no weekly figure | marginal (5h only) |
| Kevin13 A/B | 206231 post 1 | 2026-11-27 | AI Pro paid, India student | Neon | default | weekly + 5h, one turn pair | "$1.20" per 1% weekly ($0.562 -> 0.469%); 1.87% of 5h | from conversation DB; split not published | High; interactive CLI 1.5.18 | remaining_fraction at full precision; short test | yes |
| Kevin13 re-test | 206231 post 7 | 2026-11-30 | same | Neon | default and custom | weekly | "$1.20 per 1%" both, ~$0.50 per side | not given | High; agy 1.5.20 | post-revert | yes (same account, not a new observer) |
| Kevin13 week | 205982 posts 1-2 | 2026-11-27 | same | Neon | custom 4x | weekly + 5h | $19.97 -> 72% weekly; 5h at $7.40; "~$120" default-rate week | 2.0M uncached / 41.3M cached / 0.52M out | High; CLI | 4x artefact; "$120" is poster-scaled (derived) | NO (4x); ~$120 derived |
| AdamHoltererer (X) | cited only by Kevin13 | -- | -- | -- | -- | -- | "21x the plan price, about $420/month" (second-hand) | -- | -- | not opened by me | not listed |

## Evidence synthesis
Independence. The two observers are on separate accounts with separate logs (12HCL: reset 13:21 UTC+5 on 26 Nov, plus a family-group second account; Kevin13: 3 PM IST), different entrypoints (12HCL's own app via `agy acp --agent`; Kevin13 interactive `agy --agent`), and separately computed prices. They are not sociologically independent: 12HCL links Kevin13's 205982 post as "A similar report", Kevin13 replied in 12HCL's thread supplying the explanation, and 12HCL then adopted the 4x framing and workaround; both use the same method (list price x local token logs). I count two measurements on two accounts but one correlated discourse thread. Under a strict rule that bars same-thread reports, the count is 1.

Which figure is which. Kevin13's $1.20 is default-agent, read from `/usage` remaining_fraction, and re-confirmed on 1.5.20 on 2026-11-30. 12HCL's $1.10 is the 23-25 Nov week (day-level averages) for an app that uses a custom agent but before 1.5.17 introduced the multiplier, so it is effectively the standard rate; 12HCL's own default-agent A/B has no weekly number. The $0.30/$0.31 figures belong to the 4x window (about 2026-11-26 to 2026-11-30) and are not the plan's standard rate, though they are real, transient, and Google called them "intentional" before reverting. The $1.10 vs $1.20 agreement (within 9%) is mild cross-validation.

List-price derivation. Both are measured meter percentages tied to token counts logged by Antigravity; the only derived step is tokens x Google's published Neon API list prices. This is not a ratio or credit-table conversion in the brief's sense, but the dollars are poster-computed, and the cached rate ($0.15 = 5% of $3) is the poster's assumption; 12HCL's lack of a cache split makes it irreproducible. Arithmetic check (mine, labelled): Kevin13's 2.0 x 3 + 41.3 x 0.15 + 0.52 x 15 = 6.00 + 6.195 + 7.80 = $19.995, matching his $19.97. Flag both as "poster-priced at list".

Student tier. Google docs split paid vs trial/promotional and are silent on students. The only explicit statement is forum staff (2026-11-27) that paid student plans have no lower Antigravity limits. Both posters self-describe as paid; a free-year student promo might fall under "promotional trials", but neither says that. Both UIs show "Google AI Pro".

## Committed position
The evidence adds up to one clean, two-account Gemini 4 Neon x Google AI Pro figure of about $1.10-$1.20 of list-priced API per 1% of weekly meter (implied full week about $110-$120) in the standard regime, plus a transient 4x regime ($0.30-$0.31) that must be reported but excluded from the eligible set. I side with counting Kevin13's default-agent $1.20 as eligible and 12HCL's $1.10 as a second eligible report with flags (student discount; custom-agent app pre-multiplier; day-level aggregate; poster-priced; no cache split; same-thread correlation with the other observer). Student-discount Pro is the "Google AI Pro" tier for the brief because Google staff stated paid student plans have no lower limits and the Plans page draws its line at paid vs trial/promotional. Suggested verdict line: "2 eligible reports (flagged; correlated through one forum thread); values about $1.10 and $1.20 per 1% weekly; pre-2026-12-01 weekly-quota tripling".

- **Position:** Count 2 flagged eligible Neon x AI Pro reports at about $1.10 and $1.20 per 1% weekly; exclude the 4x-window $0.30/$0.31.
- **Confidence:** medium (about 65%) on "2 eligible"; high (about 85%) that $1.20 is a clean default-agent value; medium-low on 12HCL's $1.10 being default-equivalent.
- **Boundary conditions:** Weekly window, agy CLI 1.5.16/1.5.18/1.5.20, High effort (effort-invariant per brief), before the reported 12-01 tripling of paid Antigravity weekly quotas. Not the Gemini app, not post-12-01 usage.
- **What would change this position:** (a) a Google doc or staff statement that student plans differ from standard Pro (flip to ineligible); (b) 12HCL revealing a pre-26 Nov multiplier or mixed-model use; (c) a strict rule barring same-thread reports (count becomes 1); (d) the X post by AdamHoltererer or another non-student Pro measurement conflicting with $1.10-$1.20.
- **Evidence weight:** 3 Discourse threads read in full JSON (byte-exact archive); 1 staff statement on tier; 1 official Plans page silent on students; 1 aggregator on the 12-01 tripling; zero provider-published numerators.

## Open questions
- The X post (AdamHoltererer, "21x ... about $420/month") was not opened; a possible third Pro report.
- GitHub #1890 and #1886 not re-fetched (github raw archive blocked); engineer wording is second-hand via Kevin13.
- Whether the 12-01 tripling applied to Pro; Wisevoter is a stub.
- Whether 12HCL's pre-26 Nov figure includes safety-monitor drain (#1886); Kevin13 estimates it at about 5% of his usage.

## Sources
1. [[206181json]] forum 206181 JSON (12HCL)
2. [[206231json]] forum 206231 JSON (Kevin13)
3. [[205982json]] forum 205982 JSON (Kevin13 original)
4. [[paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-36x-smaller-s]]
5. [[antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent]]
6. [[bug-agy-acp-agent-custom-agent-consumes-4x-gemini-quota-per-token-in-1517-vs-151]]
7. https://antigravity.google/docs/plans (archived)
8. https://one.google.com/about/google-ai-plans/ (archived)
