---
title: '[Quota Bug / Regression] Disproportionate Weekly Quota Drain on KV Cache Reads
  (cache_read_tokens) in Antigravity (Google AI Pro) — Local Telemetry Evidence (Nov
  25–28, 2026) - Google Antigravity - Google AI Developers Forum'
id: quota-bug-regression-disproportionate-weekly-quota-drain-on-kv-cache-reads-cache
tags:
- plan-allowance-model-evidence-e73309
- part-b-candidate
created: '2026-12-02T15:15:22.034621Z'
updated: '2026-12-02T16:36:00.738028Z'
source: https://discuss.ai.google.dev/t/206490
source_domain: discuss.ai.google.dev
fetched_at: '2026-12-02T15:15:21.895924Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'Jiarong_Van (2026-11-28), paid Google AI Pro (g1-pro-tier), Antigravity
  Desktop 2.35.2 Windows: local telemetry; 11/28 213 requests, 48.92M total tokens
  (4.05M uncached input, 44.34M cache read, 0.52M output), API-equiv $17.75 = 40.74
  pts weekly (75.13% to 34.39%); poster says switched Neon to Carbon ($2/$10) that
  day; implied weekly cap about $43.5-45.7. Poster-computed from local pricing ledger;
  model mix on day not fully isolated.'
---

*Suggested by [[bug-abnormal-weekly-gemini-quota-drain-after-dec-1-reset-64-burned-in-20h-on-goo]] — Pro telemetry tokens/dollars*

[ Skip to main content ](https://discuss.ai.google.dev/t/quota-bug-regression-disproportionate-weekly-quota-drain-on-kv-cache-reads-cache-read-tokens-in-antigravity-google-ai-pro-local-telemetry-evidence-nov-25-28-2026/206490#main-container)  
#  Build with Google AI Forum 
[ Read the community guidelines  _arrow_forward_ ](https://discuss.ai.google.dev/faq) [ Browse topics by tag  _arrow_forward_ ](https://discuss.ai.google.dev/tags)
Hi Everyone,
Starting June 19, 2026, the Gemini API will stop accepting requests from unrestricted API keys to prevent unauthorized usage and billing risks.
If your Google Cloud project has the Gemini API enabled and contains unrestricted keys, please restrict them immediately.
###  [](https://discuss.ai.google.dev/t/quota-bug-regression-disproportionate-weekly-quota-drain-on-kv-cache-reads-cache-read-tokens-in-antigravity-google-ai-pro-local-telemetry-evidence-nov-25-28-2026/206490#p-311902-what-to-do-1)What to do:
  * Option 1 (Restrict existing keys): Go to [Google Cloud Credentials](https://console.cloud.google.com/apis/credentials), select your key, and under API restrictions, restrict it to Gemini API ([generativelanguage.googleapis.com](http://generativelanguage.googleapis.com)).
  * Option 2 (New keys): Generate new restricted keys in [Google AI Studio](https://aistudio.google.com/app/apikey) and update your code.


Note: Keys generated directly in AI Studio are restricted to the Gemini API by default.
#  [ [Quota Bug / Regression] Disproportionate Weekly Quota Drain on KV Cache Reads (cache_read_tokens) in Antigravity (Google AI Pro) — Local Telemetry Evidence (Nov 25–28, 2026) ](https://discuss.ai.google.dev/t/quota-bug-regression-disproportionate-weekly-quota-drain-on-kv-cache-reads-cache-read-tokens-in-antigravity-google-ai-pro-local-telemetry-evidence-nov-25-28-2026/206490)
You have selected **0** posts.
[ Select all ](https://discuss.ai.google.dev/t/quota-bug-regression-disproportionate-weekly-quota-drain-on-kv-cache-reads-cache-read-tokens-in-antigravity-google-ai-pro-local-telemetry-evidence-nov-25-28-2026/206490)
[ Cancel selecting ](https://discuss.ai.google.dev/t/quota-bug-regression-disproportionate-weekly-quota-drain-on-kv-cache-reads-cache-read-tokens-in-antigravity-google-ai-pro-local-telemetry-evidence-nov-25-28-2026/206490)
[ Nov 28  ](https://discuss.ai.google.dev/t/quota-bug-regression-disproportionate-weekly-quota-drain-on-kv-cache-reads-cache-read-tokens-in-antigravity-google-ai-pro-local-telemetry-evidence-nov-25-28-2026/206490/1 "Jump to the first post")
1 / 1
Nov 28 
[ 4d ago ](https://discuss.ai.google.dev/t/quota-bug-regression-disproportionate-weekly-quota-drain-on-kv-cache-reads-cache-read-tokens-in-antigravity-google-ai-pro-local-telemetry-evidence-nov-25-28-2026/206490/1)
##  post by Jiarong_Van 4 days ago 
[ Jiarong_Van ](https://discuss.ai.google.dev/u/jiarong_van)
**Environment & Plan:**
- **Client:** Google Antigravity Desktop v2.35.2 (Windows x64)
- **Subscription Tier:** Paid Google AI Pro ($19.99/mo, `g1-pro-tier`)
- **Weekly Quota Reset Anchor:** `2026-11-26T07:15:51Z` (verified via `accounts_v1.json` next reset `2026-12-03T07:15:51Z`)
### 1. Summary of the Issue
Following the November 26, 2026 reset, weekly quota consumption in the `shared_gemini_main` pool accelerated by nearly **3x–3.6x** during standard coding workflows—**even though 90.66% of total tokens were `cache_read_tokens` (KV-cache hits) and actual API-equivalent dollar cost remained completely flat compared to pre-reset usage.**
On Nov 28 alone, local telemetry (09:49 to 16:00 UTC+8) recorded **48.92M total tokens** consuming **40.74 percentage points** of my weekly quota (`75.13% → 34.39%`), despite representing only **$17.02–$17.75** in standard API value and just **4.57M** uncached input + output tokens.
*(Note: Even running a single lightweight local metadata query to inspect my usage logs today consumed another ~3% of my weekly quota.)*
### 2. Local Telemetry Comparison: Pre-Reset vs. Post-Reset (UTC+8)
*(Verified from `token_usage_archive_v2.json`, `pricing_ledger_v1.json`, and `accounts_v1.json`)*
| Date / Period (UTC+8) | Requests | Total Tokens | Uncached Input | Cache Read (% of Total) | Output (incl. Thinking) | API Equiv. USD | Weekly Quota Impact |
| :— | :—: | :—: | :—: | :—: | :—: | :—: | :—: |
| **11/25 (Pre-Reset)** | 303 | 16.74M | 2.77M | 13.64M (81.43%) | 0.33M | **$15.36** | Baseline (Healthy) |
| **11/27 (Post-Reset D1)** | 259 | 28.97M | 3.42M | 25.36M (87.55%) | 0.19M | **$15.48** | **-24.87%** (`100% → 75.13%`) |
| **11/28 (Post-Reset D2)** | 213 | 48.92M | 4.05M | 44.34M (90.66%) | 0.52M | **$17.75** | **-40.74%** (`75.13% → 34.39%`) |
### 3. Root Cause Evidence from Ledger
1. **Cache Reads Penalized at Full Quota Weight:** On Nov 28, I switched from `Gemini 4 Neon` ($3/$15) to the 33% cheaper `Gemini 4 Carbon` ($2/$10, $0.10/M cache read) and made 30% fewer requests than on Nov 25 (213 vs. 303). While real API cost stayed nearly identical ($17.75 vs. $15.36), the quota meter deducted **40.74%** of my weekly allowance—implying a full weekly cap of only **~$43.5–$45.7** in API value (and as low as **$34.6/wk** during peak subagent steps).
2. **Subagent Cache Amplification:** During a single 18-minute subagent run (`cf44c364`), KV cache context reached ~495K tokens. Tool calls outputting just **37 tokens** (`Step 142`, $0.0654 API cost) were billed at **502,925 total tokens** against the weekly percentage meter, treating 5%-cost cache hits as heavy compute.
3. **3rd-Party Pool Volatility:** Similarly, `Claude Opus 5.5` consumed **>56.71%** of its weekly allowance (dropping straight to 0%) after just **29 requests** ($3.25 API equivalent / 2.29M tokens).
### 4. Request to the Team
- Please investigate the post-Nov 26 quota metering weight for **`cache_read_tokens`** so KV-cache hits are discounted proportionally to their actual compute cost (~5%–10% of uncached input) rather than draining full weekly quota.
- Please restore a fair weekly baseline for paid **Google AI Pro** subscribers and consider crediting back the disproportionate quota drained since Nov 26.
Me too (5)
123 views 
Summarize
Reply
###  Related topics   
Topic list, column headers with buttons are sortable.  
|  Topic   |  Replies   |  Views   |  Activity   |  
| --- | --- | --- | --- |  
|  [[Bug] Severe Weekly Gemini Quota Drain After Nov 26 Update (57% Lost in ~2 Days on Google AI Pro)](https://discuss.ai.google.dev/t/bug-severe-weekly-gemini-quota-drain-after-nov-26-update-57-lost-in-2-days-on-google-ai-pro/206770) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Bug] Google AI Pro — Antigravity weekly quota draining to 0% in 2 days](https://discuss.ai.google.dev/t/bug-google-ai-pro-antigravity-weekly-quota-draining-to-0-in-2-days/207520) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [Bug Report / Quota Drain- Google AI Pro (5 TB): 5h limit hit 0% and 29%–50% of weekly quota drained in just 2–3 prompts after Dec 1 reset + Claude UI bug](https://discuss.ai.google.dev/t/bug-report-quota-drain-google-ai-pro-5-tb-5h-limit-hit-0-and-29-50-of-weekly-quota-drained-in-just-2-3-prompts-after-dec-1-reset-claude-ui-bug/207965) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Quota Issue] Weekly limit exhausted too fast on Google AI Pro, 5-hour reset unusable](https://discuss.ai.google.dev/t/quota-issue-weekly-limit-exhausted-too-fast-on-google-ai-pro-5-hour-reset-unusable/206677) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  2.7k  |  
|  [Usage limits seem to be bugged and draining comically fast today](https://discuss.ai.google.dev/t/usage-limits-seem-to-be-bugged-and-draining-comically-fast-today/208052)  |
