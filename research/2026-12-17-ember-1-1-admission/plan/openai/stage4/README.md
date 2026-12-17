# Stage 4: HyperResearch (hyperresearch 0.13.3, light tier, run by hand) — OpenAI, 2026-12-17

**Outcome line (Stage 4):** Ran by hand, not through the headless `/hyperresearch` pipeline. No new eligible priced
weekly or monthly report for any cell in the reached venues. One GitHub issue (openai/codex #67711, 2026-12-13) is a
window-stated GPT-6.3 Astra Plus weekly reading with token counts; it is candidate-only because it is a user-measured
token ledger, not a priced end-user reading (see Part B). The Plus GPT-6.3 Astra cell stays "one firm weekly observer" and
does not pass.

## Why this stage is not the full pipeline (method deviation, disclosed)

- The 2026-12-02 headless route is `claude -p` running the `/hyperresearch` pipeline. In this session `claude -p`
  returns **HTTP 401 "OAuth access token has expired"** (smoke test, 2026-12-17 06:52Z), so the full tier could not
  be run without re-authenticating, which this run does not do.
- The vault was created outside the repo at `e3-openai/hr-vault` (tag `plan-allowance-openai-e3-52560c`), the venv at
  `e3-openai/hr-venv`, as the brief asks. `hyperresearch install --steps-only` installed the 18 step skills.
- The run used the **light** tier by hand: steps 1, 2, 10, 15, 16 (profile list `1,2,10,15,16`). Step 1 decomposition is in
  `hr-vault/research/runs/plan-allowance-openai-e3-52560c/prompt-decomposition.json`; step 1 is recorded `done` and step 2 is left `running`
  in `run.json` (it was not run to completion). Steps 10, 15 and 16 were not run as separate passes: the verdicts below are the orchestrator's own
  synthesis of the fetched sources, which is the same shortcut the 2026-12-12 Haiku run recorded for its rung.
- `hyperresearch run verify` returns `passed: false` for the vault (missing `final_report_*.md` and `polish-log.json`).
  That is expected: no full-tier report was written. The vault's own verify is not the lane's acceptance test.

## Method and volume

- Arctic Shift (`r/chatgptplus`, `r/OpenAI`, `r/codex`, `r/ChatGPTPro`, after 2026-12-11): **HTTP 422 on all four**
  (kept as not-reached in `not-reached.tsv`; the API is overloaded, same as stages 1–3).
- Hacker News Algolia (two queries, 2026-12-11 onward): 200, 3 hits, none an eligible reading.
- Bluesky `app.bsky.feed.searchPosts` ("GPT-6.3 Astra limit", since 2026-12-11): 200, 18 posts. Two posts cite SemiAnalysis
  (a measured Pro 200 figure, see Part C). None is a priced end-user meter reading with a window.
- GitHub `openai/codex` issue search (created ≥ 2026-12-11, query `6.3 weekly`): 200, 62 total hits, 30 returned and read
  from the archived JSON. Full bodies fetched by issue number for 4 issues (#67551, #67711, #68137, #68496; `s4-gh-issue-*.json`).
- Qiita (`GPT-6.3 Astra`, 20 newest): 200. None is a Plus/Pro weekly reading.
- OpenAI Developer Community search (`GPT-6.3 Astra weekly`): 200, 18 topics. Read the snippets; the long threads
  (1433255, 1432483) carry Pro and Plus complaints in the same period; I did not check whether their authors are the GitHub reporters.
- Primary pages (archived, byte-exact): OpenAI "Choosing a model in ChatGPT" (20001354), "ChatGPT Work and Codex usage" (20001275),
  the Codex reset tracker (codex.si-resets.com), and the 2026-12-11 launch tweet and the 2026-12-12 "Reset landed" tweet by
  thsottiaux (fxtwitter mirror, `s4-x-thsottiaux-*.json`).

## Reached and not reached

| Venue | Status | Archive |
|---|---|---|
| Arctic Shift (4 subreddit searches) | 422 (overloaded) | not-reached.tsv |
| Hacker News Algolia | 200 | s4-hn-*.json |
| Bluesky searchPosts | 200 | s4-bsky-astra-limit-1211.json |
| GitHub issues API (search + 4 issues) | 200 | s4-gh-codex-63-weekly-1211.json, s4-gh-issue-*.json |
| Qiita | 200 | s4-qiita-astra.json |
| OpenAI community search | 200 | s4-oa-community-astra-weekly.json |
| OpenAI help pages (2) | 200 | s4-oa-help-*.html |
| Codex reset tracker | 200 | s4-codex-si-resets.html |
| X (tweets via fxtwitter) | 200 | s4-x-*.json |
| reddit.com directly, LINUX DO, Zhihu, X search | not attempted (login/403/Cloudflare, per policy) | — |

## Part A — changes since 2026-11-26 (stage 4 additions, not in stage 1)

- **2026-12-11** — launch and "3X usage on paid plans": thsottiaux (X, 2026-12-11 19:38:50 UTC): "We are launching GPT-6.3 Astra
  with 3X the usage on paid plans compared to prior Astra models." (`s4-x-thsottiaux-2131473806346813510.json`; the same
  claim as stage 1 E1, now with a primary X post.)
- **2026-12-12 04:09:55 UTC** — "Happy GPT-6.3 Astra day. Reset landed." (thsottiaux, X; `s4-x-thsottiaux-2131602423676641488.json`).
  The tracker lists a reset on **2026-12-12** "for all" (`s4-codex-si-resets.html`). A registered reset would split the
  GPT-6.3 Astra partition (O112/O156); see Part D for why the build check does not change any verdict.
- **2026-12-13 05:18:05 UTC** — "@kimmonismus The 3X is permanent on GPT-6.3 Astra." (thsottiaux, X reply; archived
  `s4-x-thsottiaux-2131981965352116608.json`). The tracker row carries this as a secondary repost.
- **2026-12-14 (Chat/Work merge, shared meter)** — stage 1 row 2 stands; the GitHub reports below describe its effect
  (zero-Chat Pro users see a lower multiplier, #68496; reset dates moved, #68137, #68494). Reported, not measured by us.
- Changes found: no new limit, price or availability change beyond stage 1's two (2026-12-11 3× launch and 2026-12-14
  shared meter). The Codex CLI version floor (0.177.1 for GPT-6.3 with ChatGPT sign-in) is from the help page.

## Part B — end-user reports (stage 4 candidates; window 2026-11-17..2026-12-17)

| # | Issue / post | Date | Plan | Model, effort | Window stated? | Figures | Eligible? | Why |
|---|---|---|---|---|---|---|---|---|
| B1 | openai/codex #67711 (scottconverse) | 2026-12-13 | ChatGPT Plus (Windows app) | GPT-6.3 Astra; effort not stated in the body (mixed, 81 idle turns) | yes: 2026-12-12 22:54 → 12-13 06:41 MT (UTC 05:54–13:41 on 12-13) | 60,160,028 tokens; weekly 29%→54% (25 pts); 5h windows 42%→100%, 0→98% | **candidate only** | token ledger, no $ priced by observer (user disclaims retail pricing); model stated; weekly 25 pts → arithmetic weekly ~$103–112 at list price (see Part C); the observer asks for a restore and reports an accounting anomaly (possible bug): anomaly-flagged by the build's rule |
| B2 | openai/codex #67148 (fabricio-lp) | 2026-12-11 | ChatGPT Plus (Linux CLI) | Astra, **medium** (model "as reported by the user") | 5h only (13:10–13:15 UTC) | 3.03M tokens; 5h 7%→86%; weekly 1%→13% | no | 5-hour reading (never converts, O82); model not verified by observer; weekly 12 pts (sub-window) |
| B3 | openai/codex #67644 (Vuki73) | 2026-12-13 | ChatGPT Plus (Windows) | Astra, Medium | 5h windows only | none priced; 5h 100%→0% in 5 min, weekly 74%→57% | no | 5h only; the 19 pt weekly drop coincides with a reconnect; no token count |
| B4 | openai/codex #67825 (kkkkk2010) | 2026-12-14 | Plus | Astra, High | no window ("in just two hours") | "35% of weekly in 2 hours"; "5h 43m per week" arithmetic | no | % only, no token or $ count; not a window-stated reading |
| B5 | openai/codex #67942 (thomasahle) | 2026-12-14 | Pro $500 and Pro $200 | Astra 6.3 vs 6.2, low | weekly (per-token step table, 2026-12-14 12:57–15:11 UTC) | per-point weighted tokens: 6.2 3.40M, 6.3 3.21M (1.06x); 2nd account 1.37M/pt | no | the observer's own **test** (two accounts, Pro); tokens at published credit rates (their own weights, not API-priced); not admitted as an observer reading; it is a per-token comparison that **contradicts** the 3× claim, so it is recorded as counter-evidence |
| B6 | openai/codex #68494 (Protocol-lgtm) | 2026-12-16 | Pro | Astra, High, default speed | weekly, 2 windows (AEDT) | weekly +24 pts Tue vs +17 Sun (~41%); token totals in table | no | % primarily; token totals only in a comparison table; reset moved unannounced; anomaly |
| B7 | openai/codex #68496 (WANGchuang715) | 2026-12-16 | Pro (prolite) | Astra, mixed Max/Standard | weekly (Dec 13 → Dec 16 windows) | 977,982,830 vs 290,963,925 tokens at 50% | no | mixed effort/speed; the observer's own sensitivity ranges; Chat/Work merge |
| B8 | openai/codex #68466 (xdx888999) | 2026-12-16 | Pro 100 | Astra, Persistent/Max mixed | weekly ~24h | 25% vs 36% at ~24 h | no | % only; model-mixed and speed-mixed ("not a matched workload") |
| B9 | openai/codex #68261 (2450133579) | 2026-12-15 | Plus (Windows) | Astra, high | 5h (resets 2026-12-15 20:59 UTC) | 5h +46 pts in 15-min idle gap; 1.44M tokens consumed 52% of 5h | no | 5h; token count for one window; anomaly (idle-gap jump) |
| B10 | openai/codex #68137 (WANGchuang715) | 2026-12-15 | Pro (prolite) | GPT-6.3 Astra | weekly windows Dec 12 11:59 and Dec 15 06:58 (UTC+8) | cumulative local tokens at equal % (5%: 85.7M vs 43.0M) | no | mixed effort (Max share 98%→48%); observer does not establish cause |
| B11 | openai/codex #67551 (lenentwin) | 2026-12-12 | Plus | Astra, High | 5h (36-min session; 16% of weekly) | 34.7M tokens; 5h 100%→0% | no | 5h; weekly 16% stated, no window start |
| B12 | openai/codex #67921 (gabrielscr) | 2026-12-14 | Pro (Windows) | GPT-6.3 Astra, mostly High, "other models and subagents" | weekly (Dec 13 08:47 → Dec 14 09:42 local) | +21 pts = 3.18M uncached + 427.7M cached + 671K output | no | **mixed-model** ("other models and subagents were active"), observer cannot isolate the 19 pts |
| B13 | openai/codex #68483, #68520, #68105, #68196 (various Pro/Plus) | 2026-12-15/16 | Pro/Plus | Astra | % or capacity errors | none priced | no | capacity/overload errors, not allowance readings |
| B14 | AI Coding Daily, OpenAI $20 section (12-17 snapshot) | "Updated 5 days ago" ≈ 2026-12-12 | Plus | GPT-6.3 Astra (Low/Med/High) | yes via dated row (stage 1 row 1) | $5.98 / $7.82 / $15.88 at 4%/6%/12% weekly | **yes (stage 1, one observer)** | see stage 1; the 12-17 snapshot confirms the same numbers |
| B15 | Bluesky (ritu_twts, Techyon, others) | 2026-12-11..16 | Plus/Pro | Astra | none | "3 prompts hit limit" anecdote; "3x" repost | no | anecdote, no meter reading |

**Confirmed counter-evidence:** #67942 (Pro, two accounts, Dec 14) measures about 1.06× the per-token weekly cost of Astra 6.3
versus 6.2 (the Help Center says ~1/3). It is an observer's controlled test, not admitted (no API-priced $ and not on Plus),
but it is the nearest counter-measurement to the 3× claim and the build must see it.

## Part C — arithmetic (labelled [arith], not an observer figure)

- **B1 (#67711) at list price:** the observer's token ledger (60,160,028 tokens: 59,971,840 cached input, 146,898 other input,
  41,290 output) at GPT-6.3 Astra list prices ($8 input, $0.40 cached, $40 output per 1M; `openai-api-gpt63-model.html`) is
  about **$26.82** for the window [arith]. The weekly meter moved 25 points (29%→54%), so the implied weekly allowance is about
  **$107** [arith]; the range over 24–26 points is $103–112 [arith]. Concordance with AI Coding Daily's Plus hull
  ([120.31, 170.86]) is 1.08 (≤ 1.20) [arith]: it would pass the O86 test. It is **not admitted** because the observer does not
  price it and states a probable accounting anomaly (see Part D).
- **SemiAnalysis (Dec 14, X, archived `s4-x-semianalysis-*`):** ChatGPT Pro 200's limit "is now worth $10,474 a month of GPT-6.3
  Astra at API prices, 52x the price"; on GPT-6.2 Astra "$3,538". That is a controlled SemiAnalysis measurement of Pro 200,
  not an end-user report. It is **not** a registry route for GPT-6.3 Astra (`routes mentioning gpt-6.3: []`) and it is
  recorded as context only. O45 gives SemiAnalysis figures only to GPT-6.1 Sol and GPT-6 Astra.
- **Dec 14 "Pro 200 ≈ $10,474/month of GPT-6.3 Astra" vs "$3,538 for 6.2 Astra" [arith]:** ratio 2.96×, consistent with
  "about 3×" (Help page). Not used as a numerator.

## Part D — build check (read-only, in memory)

`valuerank.plan_admission.evaluate(...)` at the 2026-12-17 cutoff, with the registry and a candidate record for AI Coding
Daily's 2026-12-12 GPT-6.3 Astra row (`[120.31, 170.86]`):

- With no reset registered: GPT-6.3 Astra Plus → `fails: 1 non-provisional report(s) in the current partition`; the candidate
  is in the cell and is not excluded by its own rules.
- With a 2026-12-12 `reset` record added: the same result (the candidate is still counted; `acrossResets` would be set,
  O156). **No verdict changes.**
- GPT-6.2 Sol and Astra on ChatGPT Plus → `passes`, admitting `AI Coding Daily` and `FinalEditor5344 (SearchInformed)`.
  These two cells are the stage-1 correction (see `stage1/README.md`, Correction section).

## Per-cell verdicts (stage 4)

Stage 4 adds no new admitted cell. Its candidates are B1 (GPT-6.3 Astra Plus; not admitted) and the counter-evidence B5 (Pro).
Verdicts are in `../README.md`.
