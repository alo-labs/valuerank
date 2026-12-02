# DR-SCOPE: plan allowances, stage 3 (Silver Bullet Deep Research, deep mode)

## Bounded question
As of 2026-12-02, for 15 model-plan cells, find (A) every change since 2026-11-05 to usage limits, price, credits, metering rules or included models, and (B) end-user reports dated 2026-10-02 to 2026-12-02 that tie a plan usage meter (five-hour, weekly, monthly, or hitting the limit) to API-priced dollars or token counts for one named model on one named plan tier.

Cells:
- GPT-6.2 Sol, GPT-6.2 Astra x ChatGPT Plus ($20), Pro 100, Pro 200, Pro 500 (8 cells)
- Gemini 4 Neon, Gemini 4 Carbon x Google AI Pro, Ultra 5x ($99.99), Ultra 20x ($199.99) (6 cells)
- Muse Ember x Muse Code Everyday ($5), High ($15), Power ($50), Maximum ($200) (4 cells; the brief lists them as one model on four plans)

Known reports to extend (from the caller): IndividualPlus2011 (Plus, Sol, $9.75 per 5h, 2026-11-24); Pawel Huryn (Ultra 5x, Neon ~$2,580/month, self-flagged undercount); ubelai (Ultra 20x, Carbon $204-$212 per 5h, $816/week at intro price); Yiji_Kong (Carbon metered at 3.00x Argon); nothing for Muse Ember. Task: verify these and find second independent observers.

## Assumptions
- asm 1 (high): allowances are effort-invariant; a report at any reasoning effort counts for the model (brief).
- asm 2 (medium): an observer's dollar figure is accepted as that observer's API-priced estimate; we do not recompute it except in labelled arithmetic.
- asm 3 (medium): Reddit content is read through the Arctic Shift mirror (reddit.com returns 403 here); the mirror holds the version captured at ingest, so later edits may be missing.
- asm 4 (low): relative dates on pages ("5 days ago") are interpreted against the fetch date 2026-12-02.

## In scope
First-party plan pages, help centres, changelogs and provider-staff posts (Part A); user reports on Reddit, HN, Bluesky, X (fxtwitter), Discourse forums (Google AI developer forum, OpenAI developer community), GitHub issues, V2EX/LINUX DO, trackers (Wokey, AI Coding Daily) (Part B).

## Out of scope
Estimating allowances ourselves; any plan or model not in the cell list except where it is the observer's control; writing outside the stage folder; logging in anywhere.
