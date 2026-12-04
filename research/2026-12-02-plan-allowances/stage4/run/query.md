---
vault_tag: plan-allowance-model-evidence-e73309
created: 2026-12-02T15:02:00Z
source: prompt.txt
---

# Plan-allowance research brief, 2026-12-02 (four-stage ladder, owner decision O222)

Task: independent research, as of 2026-12-02, into what first-party subscription plans actually allow for five models that currently have **no plan route** in ValueRank and therefore fall back to API cost. Use live web search and cite every claim with a URL and a date. Say "not found" where you find nothing. Do not estimate, extrapolate or convert figures yourself: quote what the source says, then (separately, labelled) show any arithmetic.

## Cells (model on plan)

- **GPT-6.2 Sol** and **GPT-6.2 Astra** (OpenAI, launched in Codex and ChatGPT Work 2026-11-17): ChatGPT Plus ($20), ChatGPT Pro 100, Pro 200, Pro 500.
- **Gemini 4 Neon** (Google, launched 2026-11-18) and **Gemini 4 Carbon** (Ultra since 2026-11-10, paid AI Pro in Antigravity since 2026-11-23): Google AI Pro, Google AI Ultra 5x ($99.99), Google AI Ultra 20x ($199.99), in Antigravity and the Gemini app.
- **Muse Ember** (Meta, launched 2026-11-09): Muse Code plans Everyday ($5), High ($15), Power ($50), Maximum ($200).

Allowances are effort-invariant: a report at any reasoning effort counts for the model.

## Part A. Plan terms and changes since 2026-11-05

For each plan above: every change to usage limits, plan price, credits, metering rules (including shared allowances, speed-mode multipliers, cache accounting) or which models the plan includes. Give date, provider, plan(s), model(s), source URL, a one-line verbatim quote, and whether it cuts, raises, leaves unchanged or cannot be classified in what the plan buys (with the stated factor, if any). Include provider-published numerators where they exist (for example a dollar or credit quota, a token allowance, message estimates per five hours).

## Part B. End-user reports dated 2026-10-02 to 2026-12-02

Reports that tie a plan's usage meter (five-hour, weekly or monthly percentage, or hitting the limit) to API-priced dollars or token counts for **one named model on one named plan tier**. Look in Reddit (r/codex, r/ChatGPTPro, r/OpenAI, r/google_antigravity, r/Bard, r/GeminiAI, r/singularity, r/LocalLLaMA, r/MetaAI), Hacker News, the Google AI developer forum, the OpenAI developer community, X, Bluesky, GitHub issues (openai/codex, google-gemini, Antigravity), V2EX, LINUX DO, Zhihu, YouTube descriptions, blogs and usage trackers (ccusage-style tools, Wokey, aiplans.dev, Atlas ADE). For each report give: observer handle, URL, plan tier, model, report date, measurement window (five-hour, weekly or monthly) and its start/end if stated, the quoted figures (dollars, tokens, percentage of meter), effort or speed mode if stated, entrypoint (CLI, IDE, app, headless) if stated. List only reports you could open. Mark any report where the plan tier or model is not stated, where several models were mixed, where the figure is derived from a ratio or credit table rather than measured, or where it is an aggregator.

## Evidence rules

- Save a copy of every page you rely on under your stage folder's `archive/` (raw bytes as fetched, plus a `MANIFEST.tsv` with URL, fetch time UTC, SHA-256, bytes). If a page cannot be saved byte-exact, say so.
- Never print or store cookies, tokens or credentials. Do not automate login or Cloudflare challenges.
- Do not write anything under `valuerank/`, `tests/`, `data/` or any draft. Write only inside your stage folder.

## Output

`README.md` in your stage folder with: method and volume (queries, sources swept), what was reached and not reached, a Part A table, a Part B table (one row per report, with flags), and a per-cell verdict line ("N independent eligible reports; values ...").
