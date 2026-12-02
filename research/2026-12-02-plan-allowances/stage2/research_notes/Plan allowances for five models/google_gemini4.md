# Google Gemini 4 Neon and Gemini 4 Carbon on Google AI Pro / Ultra 5x / Ultra 20x

Researcher notes, stage 2. Paths relative to `../../archive/`.

## Plan terms
- Google One help 16286513: "Based on your specific Google AI Ultra plan, you get 5x or 20x usage quota in Gemini and Google Antigravity compared to the Google AI Pro plan."
- Antigravity blog "Changes to Antigravity plans" (May 2026, background): single Gemini rate limit "drawn down according to API pricing"; "$100/month Ultra plan has a rate limit of 5X worth of tokens compared to the $20/month Pro plan, and the $200/month Ultra plan has a rate limit of 20X".
- 9to5Google 2026-11-23: Pro "now have access to Carbon"; Google "resetting Gemini quotas for everyone on Antigravity"; prior Saturday (2026-11-21) caching improvements "increased the amount you can get done in quota by 22%".
- TestingCatalog 2026-11-24: Argon capacity pooled into the Gemini quota for Pro.
- 9to5Google 2026-12-01: "As of November 30, Google Antigravity users no longer have access to Gemini 3.8 Flash ... or 4 Argon"; quota reset Monday evening.
- Gemini API pricing page (fetched 2026-12-02): Carbon $4.00 / $20.00 / caching $0.20 (standard), Neon $3.00 / $15.00 / $0.15. Carbon was $2 / $10 / $0.10 until 2026-11-30 (ubelai, limitdigest; HN quote of Google: "Gemini 4 Carbon will launch at the same introductory price as Argon at $2 per million input tokens and $10 per million output tokens").
- Custom-agent 4x quota rate (GitHub #1890, intentional per an Antigravity engineer, reverted 2026-11-30): quoted by Kevin13 (forum 206231) and confirmed by Google staff Rebbanpalli_Naveen (206231 #8, 2026-12-02): "the higher quota rate for custom agents has been reverted with no client update required". GitHub itself not reachable from this session.
- Wisevoter 2026-12-01 "Google CEO Sundar Pichai said the company tripled weekly Gemini quotas for all paid Antigravity plans": matches Pichai/Google posts dated May 2026 per search results; not corroborated for December; treated as unverified.

## End-user reports
### Neon, AI Pro
1. Kevin13 (forum 205982, 206231; 2026-11-27, update 2026-11-30): AI Pro (paid student), agy CLI 1.5.18, Neon High. Default agent: "$0.562", "Weekly quota used ... 0.469%", "5-hour quota used ... 1.87%", "Cost per 1% of weekly limit ... $1.20"; "my weekly limit is worth ~$120 of usage with the default agent". 1.5.20 (Nov 30): "$1.20 per 1% of the weekly limit". Custom-agent run (4x rate): "$19.97 ... used 72% of my weekly Gemini limit"; "The 5-hour limit ran out after about $7.40".
2. 12HCL (forum 206181, 2026-11-27): AI Pro (paid, student discount), agy CLI 1.5.18, Neon High. 23–25 Nov: "per 1% of the 5-hour limit $0.26 - $0.34"; "full 5-hour limit about $29"; "per 1% of the weekly limit about $1.10"; "full weekly limit about $110". After 26 Nov (custom agent): "about $8" per 5 h, "about $31" per week. Default agent: "$0.48 of API usage moved the 5-hour limit ~1.0%".
3. ConnectMongoose857 (r/codex 1y1dq06, 2026-11-20): "gemini pro 20$ plan, gemini 4 Neon on extra provides around ~337$ usd of api equivalent usage ... consumed 10% of weekly usage and 37% of 5hr"; image: total 23.59M tokens, $8.43. "These numbers are not in anyway rigorous."
4. Viper1 (V2EX t/1260176, 2026-11-27, account-resale listing): "周额度稍微多一点 大概是 110 刀（neon high）" (weekly quota a bit more, about $110, Neon high).
5. AdamHoltererer (X, 2026-11-23): chart "Google AI Gemini 4 Neon 21x $20 Pro"; "Neon preliminary". Method not given.
6. Otavio (forum 208039 #5, 2026-12-01): "30m of coding ate 10% of my weekly quota (Neon medium, no context)". No $.

### Neon, Ultra 5x
1. Pawel Huryn (X 2123650574373605874, 2026-11-20): "Google AI Ultra ($99.99): 25.8x on Gemini 4 Neon". Sulat (2026-11-21): Antigravity CLI token counts "read 10 to 38% low", true multiplier "28 to 41x".
2. AdamHoltererer (X, 2026-11-23): "24x $100 Ultra 5x"; "Neon preliminary".
3. Zydr114 (forum 202481, 2026-11-19): Ultra 5x, Neon Extra, "~15% of my weekly Ultra 5x quota" — no $.

### Neon, Ultra 20x
1. AdamHoltererer: "48x $200 Ultra 20x" (preliminary chart).
2. ConnectMongoose857 comment 19sy7xnm8h55w (2026-11-21): "on the ultra 20x plan ... around 2bn tokens on Gemini 4 Neon xhigh per week. Or around ~6740$ ... per month ... numbers were based on 20$ pro plan and extrapolating to ultra." Derived.
3. BryanORourke (forum 203267), Plenty_Candle_6161 (r/codex): % only.

### Carbon, AI Pro
1. Jane_FK (forum 205746, 2026-11-26): "gemini-4-carbon ... approximately 14 million tokens ... less than $12 ... Weekly quota consumed: ~27%". Antigravity app.

### Carbon, Ultra 5x
1. Yiji_Kong (forum 196351 #10, 2026-11-13): "Google AI Ultra $100 plan ... Gemini 4 Carbon (High) 3.00x" of published API price. Ratio only. Post #1 (2026-10-28, Ultra 5x, Argon): "implied bucket size is ~150 USD" (5-hour).

### Carbon, Ultra 20x
1. ubelai (r/google_antigravity 1xt8owo, 2026-11-11): Ultra 20x; Carbon (Low) + Flash; "If billed at Published Launch ($2 / $10 / $0.10): $12.24 burned"; "Actual live Language Server remainingFraction: 94.22% remaining (5.78% burned)"; 158-s pure-Carbon delta: "+0.28242%" of 5 h, "@ $2 / $10 / $0.10 (Launch): $0.58"; "On Ultra 20x ($2,400 weekly / $600 per 5 hours)" (at the 3x metered card).
2. submartingale (V2EX t/1257050, 2026-11-14): Ultra 20x, "~$990 / 周" with gemini-4-carbon 6.7% of the mix. Mixed models.
3. qirenzhr (forum 208340), Letter_G (202614): no meter-to-$ tie.

### Added after the retry sweep
- lex_orandi_62 (r/google_antigravity comment 19tip93jqmn6o on 1yau0qg, 2026-12-02): Ultra 20x; "1,164 Carbon (High) steps burned $173.84 (~13.5% of 20x weekly)" after Dec 1 (priced at Carbon $4/$20); mixed-model pool "$2,196 API-USD/week" (Nov 26–30) and "~$1,287–$1,296" (Dec 1–2); claims "effective weekly Gemini capacity was cut by ~41% after the Dec 1 global reset". The 13.5% is relative to the poster's own pool calibration.
