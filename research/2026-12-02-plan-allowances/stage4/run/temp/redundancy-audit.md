# Redundancy audit — after waves 1+2

Claim files exist for ~15 key notes only (fetchers wrote claims selectively), so clustering was done by citation ancestry from the batch reports.

## Derivative clusters (canonical upstream → derivatives; derivatives discounted in coverage counts)

1. **OpenAI billing-undercount fix (2026-11-25/26)** — canonical: Tibo X post (note `tibo-on-x-we-made-a-billing-mistake-at-launch-of-gpt-62-that-incorrectly-discoun`) + OpenAI email (quoted by robban, community 1409401/1062). Derivatives: ghacks, notebookcheck (billing fix), abit.ee, fourweekmba (escalated), makeuseof/i10x/mean.ceo/medium (search-only), modelpeers detail page. Independent primaries: 2 (X post, email). 
2. **OpenAI December shared allowance** — canonical: help 20001625. Derivatives: notebookcheck (shared limit), betterclaw, aq.dev.
3. **OpenAI Plus 5h estimates (Astra 6–50 / Sol 17–180)** — canonical: learn.chatgpt.com/codex/pricing (= developers.openai.com/codex/pricing). Derivatives: aicatchup, betterclaw, belreos, getplus, mark-iap GitHub comment.
4. **Pro 10X/20X/50X** — canonical: Tibo X 11-08. Derivatives: modelpeers, cellcog, whizi.
5. **Google Neon/Carbon availability** — canonical: blog.google Carbon (11-10), Neon (11-18), Antigravity Neon blog, Mohan X 11-23. Derivatives: therundown, androidauthority, 9to5google, chromegeek, testingcatalog, cryptobriefing, lapaasvoice, pasqualepillitteri, orcarouter, enjoy.dev.
6. **Google quota-efficiency raises (11-21/24/25), resets (11-23/26/12-01)** — canonical: Mohan X posts (pinned in batch 13). Derivatives: agyresets, resetgemini, gemini-reset.org, chromegeek, sureno, newsbytes, 9to5google.
7. **"3x weekly quota Dec 1"** — wisevoter (unreliable; misdated May-22 primaries). Excluded.
8. **4x custom-agent billing** — canonical: antigravity-cli #1890 (staff replies 11-27/11-30) + forum 206231/206181 measurements. Derivatives: dev.to alanwest (404), resetgemini tracker.
9. **Muse Ember in all plans** — canonical: dev.meta.ai blog + subscriptions doc. Derivatives: TestingCatalog, Fello, Unite, CASRAI, i-scoop, eesel, aiwiz, limitdigest, onehuman.
10. **Aggregators (Part B)** — Wokey (Codex, Antigravity), goremy (relays one unnamed creator), belreos (relays X users), Tokscale, OpenCode Data: each one source, none independent of their own pooled data; never counted as independent eligible reports.

## Independence of Part B eligible candidates

- GPT-6.2 Sol × Plus: haowang (LINUX DO), Tenriffa (OpenAI community), aungaung99 (codex #64580), masik19772097-ux (codex #63912) — four distinct observers, distinct venues/accounts; independent.
- Gemini 4 Neon × Pro: 12HCL (forum 206181) and Kevin13 (forum 206231) — distinct accounts and measurements; Kevin13 diagnosed 12HCL's issue (interaction, not shared data). Treated as independent with note; both student-discount Pro.
- Neon × Ultra 20x: ferghost1 (#2086 comment). Neon × Ultra 5x: Zydr114 (conditional).

No atomic item drops below 2 independent sources because of derivative discounting except those already uncovered (Astra, Pro tiers, Carbon, Gemini app, Ember Part B) — these are audited absences, not wave-3 targets (two waves + targeted gap searches already spent on them; blocked venues escalated).
