# OpenAI GPT-6.2 Sol and GPT-6.2 Astra on ChatGPT Plus / Pro 100 / Pro 200 / Pro 500

Researcher notes, stage 2 (Claude Deep Research methodology, run by hand). Window 2026-10-02 to 2026-12-02. All archive paths are relative to `../../archive/`.

## Plan terms (first-party)

- Codex pricing page (fetched 2026-12-02, `pages/developers.openai.com_codex_pricing.html`): "The estimates below show local messages per five-hour period for Plus and Standard Business. Pro plans currently have no five-hour limit." Table: "GPT-6.2 Astra 6-50 6-50 GPT-6.2 Sol 17-180 17-180". "These estimates are not fixed message limits". "Weekly limits may also apply."
- About ChatGPT Pro tiers (help 9793128, "Updated: 21 hours ago" at fetch, `pages/help.openai.com_9793128-about-chatgpt-pro-tiers.html`): plan table "Pro 200 $200 GPT-6.2 Sol in Codex only" (Ultrafast column); "On Pro 200, Ultrafast is available only for GPT-6.2 Sol in Codex, using your existing plan limits." Background (2026-10-29, before the Part A window): "Pro 100 and Pro 500 now include twice their previous Work and Codex allowance. On Pro 200, only the lower allowance doubled." "Plus usage is unchanged."
- Understanding ChatGPT and Codex usage limits (help 20001625, `pages/help.openai.com_20001625-understanding-chatgpt-and-codex-usage-limits.html`): "Starting in December, Plus, Pro, and Business plans' usage allowance will be shared across ChatGPT and Codex ... Your usage for ChatGPT and Codex will be measured in tokens". "A small group of users may see the usage changes before December".
- Rate card (Business/Enterprise credits; `pages/help.openai.com_en_articles_20001106-codex-rate-card.html`): GPT-6.2 Astra 200 / 10 / 1,000 credits per 1M (input / cached / output); GPT-6.2 Sol 50 / 2.5 / 250. "Fast mode is usually charged at 2× the Standard rate". "For GPT-6.2 Astra and GPT-6.2 Sol, purchased-credit Ultrafast usage is charged at a promotional 3× Standard rate through Februa[ry]". "Pro $200 also includes GPT-6.2 Sol Ultrafast in Codex using existing plan limits." Applies to credits, not to Plus/Pro meters.
- API list prices (`pages/developers.openai.com_api_docs_pricing.html`): gpt-6.2-astra $8.00 / $40.00 / cached $0.40; gpt-6.2-sol $2.00 / $10.00 / cached $0.10.
- Billing correction: Tibo (OpenAI, @thsottiaux) on X, 2026-11-26 02:50 UTC (`pages/x_thsottiaux_2125784147889393806.json`): "We made a billing mistake at launch of GPT-6.2 that incorrectly discounted GPT-6.2 Astra and Sol usage for most users ... you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on Sol ... one banked reset for everyone on Go, Plus, Pro, and Business." The two emails (2026-11-25 "An update to Codex usage", then the correction) are quoted by user Trujillo in the OpenAI forum (`pages/openaiforum_1420514.json`, post 5): "no rate-limit changes for GPT-6.1 Sol, GPT-6 Astra, or other models".

## End-user reports found

### Plus, GPT-6.2 Sol
1. IndividualPlus2011, r/codex 1y4fuap, 2026-11-24: "At launch, Sol 6.2 had a $11.75 allowance per 5-hour window ... Sol usage has been decreased to $9.75". Method: "I count tokens and their API cost equivalent"; "I never exceeded 272k context window". Plus.
2. IndividualPlus2011, r/codex 1y62rne, 2026-11-26: "GPT 6.2 Sol usage has been reduced from $11.75 to $9.40 (-17%) to $7.80 (another -17%) per 5-hour window". "It's measured on a Plus account".
3. FinalEditor5344, r/codex 1y753sp, 2026-11-27 (chart in `pages/reddit_1y753sp_ac2ifvfi784i1.jpeg`): "a week of Plus covered about $71 of 6.2 Sol work at launch and about $53 now"; chart: "6.2 Sol now Nov 26-27 $53", "ChatGPT Plus, Codex CLI, medium reasoning". Comment 19tadj6qycjj7: "6.2 now costs about 10% more per task at API list prices ($0.067 vs $0.061), and fits about 10% fewer tasks in a 5-hour window (122 vs 134)."
4. Tenriffa, OpenAI forum 1422616, 2026-11-29: ChatGPT Plus, Codex Desktop macOS, GPT-6.2 (confirmed Sol in post 3), medium, Standard speed. "Between November 28, 08:12 UTC and November 29, 10:20 UTC ... 180.73 million processed tokens 178.36 million cached input tokens 2.02 million uncached input tokens Approximately 342,000 output tokens". Dashboard: "November 28, 07:32–12:32 UTC: 100.5% November 28, 12:38–17:38 UTC: 98.2% A third five-hour allowance was exhausted the following morning."
5. egomarker, r/codex comment 19t8fy3hyvlxg on 1y62rne, 2026-11-26: "I grabbed five plus accounts ... The lowest i got for 5hr is $9.23 and the highest is $13.33." 2026-11-30 (19teqj1mw7i9u on 1y8njch): "several Plus accounts and they all are around $12 per 5 hour window". Model not named (thread is about 6.2 Sol).
6. kerwin1874, V2EX t/1261595, 2026-12-02: "GPT Plus 6.2 sol high 现在 5 小时大概有 40m-50m" (5 hours about 40M–50M [tokens]).
7. AppropriateRanger401, r/codex 1y8njch, 2026-11-29: "one weekly limit on the Plus plan was worth ~$190 ... decrease to the current $110". Model not stated.

### Plus, GPT-6.2 Astra
1. IndividualPlus2011, 1y62rne, 2026-11-26: "Astra is only $5.80 per 5 hours."
2. FinalEditor5344, r/codex 1y8h9ix, 2026-11-29 (charts `pages/reddit_1y8h9ix_*.jpeg`): "GPT-6.2 Astra: weekly Plus allowance down 41%"; "6.2 Astra now Nov 28-29 $39"; "6.2 Astra at launch Nov 18-25 $66"; ChatGPT Plus, Codex CLI, medium.
3. Tenriffa (forum 1422616 posts 15–16): Astra percentage-point readings only, no $ or tokens (not eligible).
4. daichiyukine, r/codex 1y9cp9c, 2026-11-30: Plus, Astra medium, "fully exhausting a 5-hour allowance consumes approximately 15–16% of the weekly allowance" (no $ or tokens, not eligible).

### Pro 100 / 200 / 500
- Cresol97, r/OpenAI 1xzo56j, 2026-11-18: "$100 plan ... between 800M and 1.5B per week ... I mainly use Astra and Sol on xHigh." Mixed models; tokens not split.
- AdamHoltererer chart (X 2124931049327083971, 2026-11-23): ChatGPT GPT-6.2 Sol 15x Plus, 30x Pro 10x / Pro 20x / Pro 500 — footnote "Sol assumed = 6.1 Sol". Not a measurement of 6.2 Sol.
- Dialogue (forum 1420514 post 6), Pro 100 pilot: 6.2 Astra Pro and Max, weekly balance fell ~10 pp then ~15–20 pp; no $ or tokens.
- No eligible Pro-tier report for either model.
