# Fetch batch 12 (venue sweep B, Part B) - 2026-12-02

All archived under /home/user/hr-vault/research/runs/plan-allowance-model-evidence-e73309/archive/ (MANIFEST.tsv updated by archiver).

## Endpoint status
| Endpoint | Status | Results | Candidates |
|---|---|---|---|
| GitHub search openai/codex `"GPT-6.2" usage limit` (as given) | HTTP 422 "Query must include is:issue" (error body kept) ; reran with `is:issue GPT-6.2 usage` -> 200, total_count 168, 50 items | 50 | 64580 eligible; 65228, 64301, 64749, 64747, 64657 near-miss |
| GitHub search antigravity-cli quota (rerun with is:issue) | 200, total 270, 50 items | 50 | none eligible (2023, 2020, 1998 percent/qualitative only) |
| GitHub search "Muse Code" usage limit (rerun with is:issue) | 200, total 923, 30 items | 30 | none eligible |
| GitHub per-issue + /comments endpoints | BLOCKED by session proxy: HTTP 403 "GitHub access to this repository is not enabled for this session" for openai/codex, antigravity-cli, my-usage, kaoiro. Not bypassed. Issue bodies were read from the archived search JSON; comments NOT read. |
| discuss.ai.google.dev search Neon | 200, 50 posts | | see below |
| discuss.ai.google.dev search Carbon | 200 | ~50 topics | |
| community.openai.com search GPT-6.2 usage limit | 200, 30 topics | | 1422616 eligible; 1421439 near-miss |
| linux.do search.json | HTTP 403 Cloudflare challenge; escalation id 16 (bot_block). NOT REACHED |
| sov2ex search GPT-6.2 | 200, total 29 | 10 shown | none eligible; V2EX 1259788 read (topic+replies) |
| Zhihu search | HTTP 403; escalation id 17 (login_wall). NOT REACHED |
| YouTube results | 200, 1.5 MB HTML; 12 videoRenderer titles parsed (no descriptions, no watch pages fetched). Titles only: commentary on OpenAI's 2026-11-25 correction ("40% faster Astra"), no first-person measurements opened. Not escalated (page loaded). |

## Candidates

### ELIGIBLE
1. Tenriffa, https://community.openai.com/t/1422616/1 (+/3), posted 2026-11-29T14:41Z. Plan: ChatGPT Plus. Model: GPT-6.2 Sol (clarified in post 3). Effort: Medium; speed Standard (not Fast). Entrypoint: Codex Desktop macOS, local. Window: five-hour; dashboard 2026-11-28 07:32-12:32 UTC "100.5%" and 12:38-17:38 UTC "98.2%"; third window exhausted next morning. Tokens (2026-11-28 08:12 UTC to 2026-11-29 10:20 UTC, ~26 h spanning 3 windows): "761 model usage records; 180.73 million processed tokens; 178.36 million cached input tokens; 2.02 million uncached input tokens; Approximately 342,000 output tokens". Flags: token total not apportioned per window; user-measured. Note id: tenriffa-codex-quota-vs-761-sol-calls-on-plus-openai-community-1422616. Same thread has later pp-only tests (posts 15, 16: Plus, Sol/Astra at High/Medium/Ultra, no tokens) = ineligible.
2. aungaung99, https://github.com/openai/codex/issues/64580 , 2026-11-29T12:33Z. Plan: ChatGPT Plus. Model: GPT-6.2 Sol, Medium, Fast off. Entrypoint: Codex App (Windows 11 desktop). Window: five-hour, start/end not stated. Figures: "5-hour limit: 100% -> 98%", weekly "16% -> 16%"; log "Input tokens: 68,155; Cached input tokens: 47,872; Uncached input tokens: 20,283; Output tokens: 313; ... Total tokens: 68,468". Flags: whole-percent resolution; app showed 98% remaining while last rate-limit event reported "1% used"; comments not read (403). Note id: aungaung99-gpt-62-sol-plus-2pp-of-5h-for-68468-tokens-openaicodex-64580.

### NEAR-MISS / INELIGIBLE (with reasons)
- josef.haha, https://community.openai.com/t/1421439/11 (2026-11-29T19:53Z): Plus, GPT-6.2 Astra lowest effort, "My 5-hour allowance went from 7% to 99% used in just 4 minutes and 36 seconds"; "618 usage records" given to Support but no token figures quoted. Ineligible (no tokens/$). Post 1 (2026-11-26): "Astra Ultra ... entire 5-hour allowance was exhausted" within 5 min (tier not stated in post 1).
- yai, https://community.openai.com/t/1422616/14 (2026-12-01): Sol High, "75% quota in a single prompt ... 5-hours ... around 15-20% of the weekly"; tier not stated, no tokens. Ineligible.
- jacksoncoin0202-ops, https://github.com/openai/codex/issues/65228 (2026-12-02): Pro 500, Astra+Sol mixed; throughput (tok/s) and weekly peak % table by day (11/26 56%, 11/27 78%, 11/28 93-94%, 11/29 99%, 11/30 100%). No tokens/$ tied to meter; models mixed. Ineligible.
- pateus, https://github.com/openai/codex/issues/64301 (2026-11-27): Plus, Sol Medium; "100% of the five-hour usage allowance was consumed. Approximately 16% of the weekly allowance was consumed" over 5 tasks, 1h 11m 54s; token statistics referenced but not quoted in body; credits auto-spent. Ineligible (no token figures in body; comments unread).
- mehrshadmollaafzal 64749 (Pro 100), Heesunjookr 64747 (Pro 100, gpt-6-astra, not 6.2), webmaxstudio 64657 (Pro 500, Sol): meter inconsistency/429 reports, no tokens/$. Ineligible.
- Trujillo/Dialogue, https://community.openai.com/t/1420514/6 (2026-11-26): Pro 100 pilot, Astra Pro and Max in parallel (mixed): "my weekly balance fell about 10 percentage points on Nov 25"; no tokens. Ineligible. Same thread post 5 quotes OpenAI correction email (Part A lead): "users will reach their limits 40% faster on GPT-6.2 Astra and 25% faster on GPT-6.2 Sol than last week... Go, Plus, Pro, and Business subscribers are being given one banked reset starting Nov. 26" (secondhand quote of an email; screenshot not opened).
- Google forum (note google-ai-developer-forum-antigravity-quota-drain-threads-...): 208102 ozzyglenn (Carbon Medium, tier not stated, 74%->50% weekly, 100%->3% 5h in ~2h); 208159 Erdemozkan (Pro, Carbon, 60% weekly); 208084 Rhyfelwr (Pro/Ultra ambiguous, Neon High, 70.11% weekly in <15 h); 208039 (Otavio Pro Neon medium 10% weekly in 30 min; Waqas_Butt Carbon High 75% of 5h in 5 min; Ultra OP); 207594 Carson_Carstensen (Pro, Hydrogen/Neon mixed). All percent-only. Ineligible.
- qirenzhr, https://discuss.ai.google.dev/t/208340/1 (2026-12-02): Google AI Ultra ($200/mo), Carbon High + Neon High mixed; real log "input_tokens": 438297, "cache_read_tokens": 0; poster's derived "~$1.75+ in equivalent API quota (438k * $4/M ...)" and "~$72+ (~$215/day)". Flags: derived from API ratio by poster, models mixed, no meter %. Ineligible. Also asserts "Gemini 4 Carbon's pricing doubled on Dec 1" (Part A lead, unverified).
- antigravity-cli 2023 nqthiep (Pro, no model, qualitative "1-2 days"), 2020 nasadunadu (Neon High/XHigh, no tier, no numbers), 1998 yibol9768-alt (4x custom-agent multiplier; Part A lead, refs #1890). Ineligible.
- V2EX 1259788 bjzhou1990 (2026-11-25): "Gemini AI Pro ... neon 完全不够用，额度掉太快了，GPT-6.2 Sol Ultra 要耐用的多" (translation: Neon quota "not enough at all, drops too fast", GPT-6.2 Sol Ultra "much more durable"); replies e.g. noahhhh "额度很低，只有 Claude 1/3，GPT 一半不到" (translation: "quota is low, only 1/3 of Claude, less than half of GPT"). Qualitative, no figures. Ineligible. V2EX 1261391 (2026-12-01 "AI 工具调价汇总") is an aggregator listing official price changes (Part A lead: "Gemini 4 API 翻倍、GPT-6.2 Astra 降价"), not opened beyond search snippet.
- Muse Ember / Muse Code: GitHub search 923 hits; none with a measured figure. kaoiro #1343 (sakuraiyuta, 2026-12-01): `muse usage --json` yields `allowance.window.usedPercent` and `allowance.weekly.usedPercent` (integers 0-100) plus `resetsAtMs`; plan not stated; no model figures. CLIProxyAPI #8656 (bogorad, 2026-12-01) quotes error "This API key is billed to a Muse Code subscription. Muse Code subscriptions cover requests from the Muse Code client only." (Part A/terms lead). my-usage #13: "Free plan - N% used - Weekly limit resets" no figures. t3code 47090/47393 (Muse limits UI bugs) not opened. Verdict: NOT FOUND eligible.

## Per-venue verdicts
- GitHub openai/codex: 1 eligible (64580) in this batch (comments unreadable; many other issues 64xxx-65xxx exist beyond the 50 listed; 168 total hits, only first 50 inspected; excluded numbers owned by other batches).
- GitHub antigravity-cli: not found (eligible); only 50 of 270 inspected; excluded 2086 owned elsewhere.
- GitHub Muse Code: not found.
- Google AI developer forum: not found eligible (all percent-only) in the threads opened; Neon/Carbon searches list ~100 topics; ~6 opened plus others' batches.
- OpenAI community: 1 eligible (Tenriffa); 1421439 near-miss.
- LINUX DO: NOT REACHED (Cloudflare 403, escalation 16).
- V2EX: not found eligible.
- Zhihu: NOT REACHED (escalation 17).
- YouTube: reached (titles only), nothing eligible opened.

## Unfetched leads
- https://github.com/openai/codex/issues/64535 (Stroymind, "Rebalance Five-Hour and Weekly Usage Limits"), 64248 (brnokty, per-model usage transparency after GPT-6.2 accounting correction), 64392 (Katekyo76, ChatGPT Work) - not opened.
- OpenAI community 1409401 (Codex Rate Limit Discussion Thread), 1422869, 1421128 (mentions "Pro 100's 50 weekly Pro messages", Part A).
- Google forum 206963 (archived by another batch), 207790 (jyongchulwp: "long conversations grow past 300K tokens per call", Ultra, Neon High), 208273, 208419 (Pro, weekly drain Dec 1), 207407 (50-credit paywall until Dec 3, Part A).
- YouTube videos AkmcsDsn9gY, 9XLaTDF_B-8, GAadTj_ZxIA, f1Gn1yYLagI (commentary on correction).
- X thread referenced by V2EX 1260065: https://x.com/thsottiaux/status/2125784147889393806 (Tibo on GPT-6.2 launch billing error).
- Part A: Antigravity "4x custom agents" (antigravity-cli #1890/#1998), Carbon pricing doubling Dec 1, OpenAI 2026-11-25 correction email (40% Astra / 25% Sol).

## Notes added to vault: 3
- tenriffa-codex-quota-vs-761-sol-calls-on-plus-openai-community-1422616
- aungaung99-gpt-62-sol-plus-2pp-of-5h-for-68468-tokens-openaicodex-64580
- google-ai-developer-forum-antigravity-quota-drain-threads-gemini-4-neoncarbon-20
