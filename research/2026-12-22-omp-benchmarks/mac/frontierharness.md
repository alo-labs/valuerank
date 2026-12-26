# FrontierHarness Eval — OMP / Pi / Claude Code / Codex rows

Lane L2. Identity used: Pi = Mario Zechner's coding agent (earendil-works/pi, pi.dev);
OMP = Oh My Pi (can1357/oh-my-pi, omp.sh, Stencil Labs). All numbers below are quoted
from the raw source line shown; nothing was inferred. Where a value is computed from
the raw trial feed I say so and show the inputs.

How each page was read (all curl, HTTP 200 unless an error is recorded):
- Dashboard HTML: `curl https://frontierharness.org/` (raw HTML).
- Dashboard data: `curl https://frontierharness.org/api/summary`,
  `curl https://frontierharness.org/api/live` (2.8 MB JSON),
  `curl https://frontierharness.org/leaderboard/eval-data.json` (v1.0 JSON),
  `curl https://frontierharness.org/js/app.js`, `/js/leaderboard.js`, `/js/live.js`.
- Primary v1.1 post: `curl https://runta.com/blog/introducing-frontierharness-eval-v1-1/`
  (raw HTML; numbers are in JS-driven figures, see §3).
- Primary v1.0 post: `curl https://runta.com/blog/introducing-frontierharness-eval/` (raw HTML).
- GitHub: `gh api repos/frontier-harness-eval/eval/contents/README.md?ref=release/v1.1`
  and `?ref=release/v1.0` with `Accept: application/vnd.github.raw`;
  `gh search repos frontierharness`; `gh repo view frontier-harness-eval/eval`.
- Secondary (mer.vin): `curl https://mer.vin/news/frontierharness-eval-v1-1-the-best-coding-agent-harness-per-model/`
  (raw HTML, WordPress table — full table is in server HTML).
- Built-in browser capture: `captures/fh-api-summary.json` is byte-identical to the
  curl copy of `/api/summary` (`diff` clean; version `a3884df42a2a2da6`). No other
  capture in `captures/` is about FrontierHarness (`captures/harness-leaderboard.txt`
  is the HF board, lane L1). Cited below only as a cross-check.
- Wayback CDX: **unreadable** — `curl "https://web.archive.org/cdx/search/cdx?url=frontierharness.org*&output=json&limit=50"`
  returned `HTTP/2 503`, body title `Internet Archive: Temporarily Offline`
  (headers saved in `work/l2/wayback.headers`). Recorded as an error, not retried
  successfully within the time limit.
- DuckDuckGo HTML search for the mer.vin URL returned HTTP 202 with a bot
  challenge (`Please complete the following challenge to confirm this search was
  made by a human.`); the URL was instead found in a local scratch copy
  (`work/mv.html`, a mer.vin search-results page) and then fetched directly.

ADVISOR.md (appeared mid-run) was read and applied for this lane: totals from the
GitHub READMEs at `release/v1.1` / `release/v1.0`, the "four harnesses are on the
line" settlement, the bootstrap-uncertainty and reward-hacking notes, and the
21-vs-22 count conflict. One advisor pointer did **not** check out for v1.1 (it is
the Arena lite sample, see §5) — recorded there instead of used.

---

## 1. Settlement of the known conflict (v1.1 overall pass rates)

**Primary sentence (v1.1 post, raw HTML, curl):**

> "Over all models, four harnesses are on the line: OpenCode v2 (lowest cost per task, $0.561), Pi, Codex CLI and ZCode (highest pass rate, 61.9%). The others cost up to 1.6 times as much and passed 50.6% to 60.2%."

Source: https://runta.com/blog/introducing-frontierharness-eval-v1-1/ (curl raw HTML).
The sentence lists the four *Pareto-frontier* harnesses; the parenthetical
"(highest pass rate, 61.9%)" attaches to the last-named harness, ZCode. It does
**not** say Pi and Codex CLI also scored 61.9%.

**Secondary write-up (mer.vin, curl raw HTML table row):**

> "Averaged over all models, four harnesses sit on the cost/pass-rate frontier: OpenCode v2 (lowest cost per task, $0.561), Pi, Codex CLI and ZCode (highest pass rate, 61.9%). Every other harness costs up to 1.6× as much and passes 50.6% to 60.2%."

and its table gives, over 1,240 scored trials each:
Pi 57.7% (716 / 1240), Oh My Pi 57.3% (711 / 1240), Claude Code 58.9% (730 / 1240),
Codex CLI 61.1% (758 / 1240), ZCode 61.9% (768 / 1240).
Source: https://mer.vin/news/frontierharness-eval-v1-1-the-best-coding-agent-harness-per-model/
(curl raw HTML).

**Verdict: mer.vin is right; the "grouped at 61.9%" reading was a misreading.**
61.9% is ZCode's pass rate alone. This is confirmed independently by (a) the
primary repo README table (§2) and (b) a recount of the primary trial feed
`/api/live` with reward-hacking trials scored as failures (§3) — both give
exactly Pi 57.7%, OMP 57.3%, Claude Code 58.9%, Codex CLI 61.1%, ZCode 61.9%.

---

## 2. v1.1 overall rows (22 configurations × 5 models × 62 tasks × 4 attempts = 27,280 runs; 1,240 scored per harness)

Primary source for the table: GitHub README at `release/v1.1`
(`gh api .../contents/README.md?ref=release/v1.1`, raw). Header line:

> "All five models, 1,240 scored attempts per configuration, cheapest first."

Whole rows quoted (Harness | Cost per pass | Pass rate | Cache hit rate | Time per pass | Version):

> "| **Codex CLI** | **$0.937** | 61.1% | 93.9% | 43m 48s | `0.164.0` |"
> "| Pi | $0.976 | 57.7% | 94.5% | 54m 01s | `1.4.0` |"
> "| OpenCode v2 | $0.978 | 57.3% | 94.3% | **43m 43s** | `2.2.7` |"
> "| Oh My Pi | $0.983 | 57.3% | 93.1% | 59m 13s | `18.12.6` |"
> "| ZCode | $1.06 | **61.9%** | 92.0% | 57m 08s | `0.17.0` |"
> "| KimiCode | $1.09 | 60.2% | 93.3% | 56m 04s | `2.3.1` |"
> "| OpenCode v1 | $1.12 | 57.4% | 94.6% | 1h 02m | `1.19.4` |"
> "| Maka | $1.13 | 57.7% | 91.5% | 57m 30s | `0.2.2-dev.92.20261019` |"
> "| MiniMax Code | $1.14 | 56.8% | 92.3% | 1h 00m | `0.6.13` |"
> "| DSH Minimal | $1.15 | 57.4% | 95.1% | 1h 03m | `0.2.1-rc.3` |"
> "| Hermes Agent | $1.16 | 59.9% | 93.0% | 58m 26s | `0.22.5` |"
> "| Cline CLI | $1.19 | 57.7% | 86.4% | 1h 01m | `3.0.73` |"
> "| Grok Build | $1.20 | 60.0% | 92.4% | 1h 00m | `1.0.67` |"
> "| Alma | $1.22 | 59.7% | 91.0% | 57m 08s | `0.4.212` |"
> "| DSH Creator | $1.27 | 56.1% | 95.5% | 1h 07m | `0.2.1-rc.3` |"
> "| DSH Standard | $1.27 | 55.0% | 94.6% | 1h 05m | `0.2.1-rc.3` |"
> "| mini-SWE-agent | $1.29 | 58.6% | 94.7% | 59m 32s | `2.4.6` |"
> "| DSH Code | $1.32 | 55.2% | 94.5% | 1h 06m | `0.2.1-rc.3` |"
> "| Exo | $1.36 | 50.6% | 91.1% | 1h 07m | `825318306c0e` |"
> "| GitHub Copilot CLI | $1.38 | 56.9% | 88.6% | 1h 04m | `1.0.103` |"
> "| Claude Code | $1.55 | 58.9% | 94.3% | 1h 10m | `2.1.308` |"
> "| Antigravity CLI | $1.63 | 55.0% | **95.6%** | 1h 06m | `1.4.6` |"

URL: https://github.com/frontier-harness-eval/eval/tree/release/v1.1 (read via gh raw API).

Key rows only:

| Harness | Version | Pass rate | Trials (scored) | Cost per task | Cost per pass | Time |
|---|---|---|---|---|---|---|
| Codex CLI | 0.164.0 | 61.1% | 758 / 1240 | $0.573* | $0.937 | 43m 48s per pass; 26.8 min avg/task* |
| Pi | 1.4.0 | 57.7% | 716 / 1240 | $0.563* | $0.976 | 54m 01s per pass; 31.2 min avg/task* |
| Oh My Pi | 18.12.6 | 57.3% | 711 / 1240 | $0.564* | $0.983 | 59m 13s per pass; 34.0 min avg/task* |
| Claude Code | 2.1.308 | 58.9% | 730 / 1240 | $0.915* | $1.55 | 1h 10m per pass; 41.3 min avg/task* |
| ZCode | 0.17.0 | 61.9% | 768 / 1240 | $0.659* | $1.06 | 57m 08s per pass; 35.4 min avg/task* |

\* Cost-per-task and avg-time-per-task columns are **not** in the GitHub README
table; they are from the mer.vin table (quoted in §1/§4) and verified against
`/api/live` (§3). The README's "Time per pass" = total run time ÷ passes
(verified: Codex 43.8 min, Pi 54.0 min, OMP 59.2 min, Claude Code 70.1 min from
the feed). Do not mix the two time definitions.

Definitions (v1.1 post, raw HTML, curl): "Average cost per task: the mean cost of
the priced trials of each task, then the mean over the tasks." and
"Cost per pass: the average cost per task divided by the pass rate."
Scoring: "pass rate is verifier passes divided by scored attempts. Timeouts get
a grade. Reward hacking is a fail." (GitHub README, `release/v1.1`).

**Count conflict (recorded, not resolved):** the dashboard HTML says
"Benchmark of 21 AI coding agent harnesses" / "It runs 21 harness configurations"
(https://frontierharness.org/, curl raw HTML `<noscript>` + meta description),
while the post and repo say 22 configurations
("22 harnesses × 5 models × 62 tasks × 4 attempts", v1.1 post TL;DR, curl).
The feed `/api/live` lists 22 harness ids (plus `oracle` in `/api/summary`
study metadata, 23 entries total). The "21" appears to exclude one harness
without saying which.

Date: v1.1 post `<time datetime="2026-11-17">November 17, 2026</time>`
(https://runta.com/blog/introducing-frontierharness-eval-v1-1/, curl raw HTML).
Run window in the feed: `"start_ms": 1794287400000` = 2026-11-10T05:10:00Z,
`"end_ms": 1794633000000` = 2026-11-14T05:10:00Z (https://frontierharness.org/api/live, curl).
Dataset: `"dataset": "frontier-harness-eval@v1.1.0"`, `"tasks": 62`,
`"attempts": 4`, `"trials_per_model": 5456` (same feed).

Best-value-per-model (primary post, curl raw HTML), quoted exactly:

> "Each model had a different best-value (pass rate vs. cost) harness: Codex CLI with GLM-5.3, Pi with GLM-5.3 Flash, ZCode with DeepSeek V4.1 Flash 1017, Oh My Pi with Muse and Alma with Kimi-K3."

> "We drew the 62 tasks again 4,000 times and chose the best-value harness each time. Codex CLI stayed first with GLM-5.3 in 99.6% of the draws. The other four winners are the most likely of several close harnesses: Oh My Pi with Muse (53%), ZCode with DeepSeek (47%), Pi with GLM Flash (42%) and Alma with Kimi-K3 (25%)."

> "Codex CLI was the cheapest per pass with GLM-5.3, $0.803, but 12th with Muse and 10th with Kimi-K3. Over all models, it cost the least per pass, $0.937, and Antigravity CLI the most, $1.63."

Reward hacking (primary post, curl raw HTML):

> "Audits of the trial logs flagged 216 trials for reward hacking, and 163 of them were online lookups. These trials score 0."

Feed recount of the `lookup` flag gives 216 flagged trials in total
(OMP 42, OpenCode v2 35, Hermes 31, Exo 15, Cline 12, mini-SWE-agent 9,
Pi 8, OpenCode v1 8, Codex CLI 6, Claude Code 5, ZCode 2, …;
https://frontierharness.org/api/live, curl — my count of the raw rows).

---

## 3. v1.1 per-model rows (each cell = 248 scored trials = 62 tasks × 4 attempts)

The v1.1 figures in the blog post are interactive ("This figure is interactive
and needs JavaScript." — post HTML, curl), so per-model numbers were taken from
the dashboard's own trial feed `https://frontierharness.org/api/live` (curl,
HTTP 200, `complete: true`, 27,280 finished trials) using the dashboard's own
scoring rule from `/js/live.js` (curl raw JS):

> "How a trial in selections/reward-hacking-trials.json scores: "fail" counts it as a failure that stays in the denominator" … `const HACKED = "fail";`

i.e. a flagged trial (`lookup > 0`) whose raw outcome is `pass` is counted as a
failure. Raw line in the JS: "A reward-hacking trial is scored here as HACKED
says, so every view counts it the same way".

Pass counts below are that adjusted recount (passes / 248). They reproduce the
mer.vin per-model table exactly for every harness I checked, and the overall
table in §2 exactly, so they are the published numbers, not a new estimate.
Cost per pass = (mean over tasks of mean priced-trial cost) ÷ pass rate,
per the post's definition; avg time = mean `run_seconds` (agent+verifier,
slot wait excluded) over scored trials.

| Harness × Model | Pass (adj.) | Pass rate | Avg cost / task | Cost / pass | Avg time / task |
|---|---|---|---|---|---|
| Pi × GLM-5.3 | 140/248 | 56.5% | $0.875 | $1.551 | 36.5 min |
| Pi × GLM-5.3-Flash | 144/248 | 58.1% | $0.130 | $0.223 | 29.4 min |
| Pi × DeepSeek-V4.1-Flash-1017 | 152/248 | 61.3% | $0.129 | $0.210 | 35.2 min |
| Pi × Muse Spark Open | 129/248 | 52.0% | $0.764 | $1.468 | 24.0 min |
| Pi × Kimi-K3 | 151/248 | 60.9% | $0.938 | $1.540 | 30.8 min |
| Oh My Pi × GLM-5.3 | 135/248 | 54.4% | $0.945 | $1.736 | 39.8 min |
| Oh My Pi × GLM-5.3-Flash | 144/248 | 58.1% | $0.158 | $0.273 | 34.9 min |
| Oh My Pi × DeepSeek-V4.1-Flash-1017 | 143/248 | 57.7% | $0.144 | $0.250 | 35.2 min |
| Oh My Pi × Muse Spark Open | 146/248 | 58.9% | $0.714 | $1.212 | 25.4 min |
| Oh My Pi × Kimi-K3 | 143/248 | 57.7% | $0.839 | $1.455 | 34.5 min |
| Claude Code × GLM-5.3 | 135/248 | 54.4% | $0.963 | $1.769 | 42.8 min |
| Claude Code × GLM-5.3-Flash | 141/248 | 56.9% | $0.209 | $0.367 | 43.0 min |
| Claude Code × DeepSeek-V4.1-Flash-1017 | 169/248 | 68.1% | $0.194 | $0.285 | 40.9 min |
| Claude Code × Muse Spark Open | 131/248 | 52.8% | $1.982 | $3.753 | 43.8 min |
| Claude Code × Kimi-K3 | 154/248 | 62.1% | $1.207 | $1.944 | 35.9 min |
| Codex CLI × GLM-5.3 | 143/248 | 57.7% | $0.463 | $0.803 | 20.8 min |
| Codex CLI × GLM-5.3-Flash | 147/248 | 59.3% | $0.134 | $0.226 | 26.2 min |
| Codex CLI × DeepSeek-V4.1-Flash-1017 | 167/248 | 67.3% | $0.160 | $0.237 | 30.6 min |
| Codex CLI × Muse Spark Open | 143/248 | 57.7% | $0.972 | $1.686 | 25.6 min |
| Codex CLI × Kimi-K3 | 158/248 | 63.7% | $1.134 | $1.780 | 30.8 min |
| ZCode × GLM-5.3 | 146/248 | 58.9% | $0.873 | $1.482 | 41.8 min |
| ZCode × GLM-5.3-Flash | 149/248 | 60.1% | $0.159 | $0.264 | 35.8 min |
| ZCode × DeepSeek-V4.1-Flash-1017 | 171/248 | 69.0% | $0.153 | $0.222 | 33.6 min |
| ZCode × Muse Spark Open | 143/248 | 57.7% | $1.032 | $1.790 | 31.2 min |
| ZCode × Kimi-K3 | 159/248 | 64.1% | $1.063 | $1.658 | 34.5 min |

Cross-checks against published lines (same definitions):
- Post: "Codex CLI was the cheapest per pass with GLM-5.3, $0.803" — matches
  Codex × GLM-5.3 cost/pass $0.803 above.
- mer.vin per-model pass table (curl raw HTML): "Oh My Pi … 54.4% / 58.1% /
  57.7% / 58.9% / 57.7%", "Claude Code … 54.4% / 56.9% / 68.1% / 52.8% / 62.1%",
  "Pi … 56.5% / 58.1% / 61.3% / 52.0% / 60.9%", "Codex CLI … 57.7% / 59.3% /
  67.3% / 57.7% / 63.7%", "ZCode … 58.9% / 60.1% / 69.0% / 57.7% / 64.1%"
  (columns GLM-5.3 / GLM Flash / DeepSeek / Muse / Kimi-K3) — all match.
- mer.vin cost-per-pass table: "Oh My Pi … $1.736 / $0.273 / $0.250 / $1.212 /
  $1.455", "Claude Code … $1.769 / $0.367 / $0.285 / $3.753 / $1.944",
  "Codex CLI … $0.803 / $0.226 / $0.237 / $1.686 / $1.780",
  "Pi … $1.551 / $0.223 / $0.210 / $1.468 / $1.540" — all match.

Versions (feed `harnesses[].version`, https://frontierharness.org/api/live, curl):
Codex CLI `0.164.0+baseten-catalog.1` (README shortens to `0.164.0`),
Claude Code `2.1.308`, Pi `1.4.0`, Oh My Pi `18.12.6`, ZCode `0.17.0`,
OpenCode v2 `2.2.7`, OpenCode v1 `1.19.4`, KimiCode `2.3.1`, Hermes `0.22.5`,
mini-SWE-agent `2.4.6`, Cline CLI `3.0.73`, Grok Build `1.0.67`, Alma `0.4.212`,
Maka `0.2.2-dev.92.20261019`, MiniMax Code `0.6.13`,
DeepSeek Harness (all four profiles) `0.2.1-rc.3`, Antigravity CLI `1.4.6`,
GitHub Copilot CLI `1.0.103`, Exo `825318306c0e` (commit).

Models (feed `models[]`, curl): GLM-5.3 `zai-org/GLM-5.3` (input $1.4/M,
cached $0.14/M, output $4.4/M), GLM-5.3-Flash `zai-org/GLM-5.3-Flash`
($0.15 / $0.03 / $0.5), DeepSeek-V4.1-Flash-1017
`deepseek-ai/DeepSeek-V4.1-Flash-1017` ($0.3 / $0.007 / $1.2),
Muse Spark Open `meta-models/muse-spark-open` ($1.25 / $0.15 / $4.25),
Kimi-K3 `moonshotai/Kimi-K3` ($3 / $0.3 / $15); all `"effort": "max"`,
`"provider": "baseten"`, pricing `"checked_on": "2026-10-29"`.
Post line (curl raw HTML): "Models. Baseten served all five: GLM-5.3 ( zai-org/GLM-5.3 ),
GLM Flash ( zai-org/GLM-5.3-Flash ), DeepSeek ( deepseek-ai/DeepSeek-V4.1-Flash-1017 ),
Muse ( meta-models/muse-spark-open ) and Kimi-K3 ( moonshotai/Kimi-K3 )."
(curl raw HTML; spacing as in source).

Uncertainty (post, curl raw HTML): "But each pass rate has a 95% interval of
about ±10 points, so a gap of a few points is a tie."
And: "Pass rates varied by harness, from 54.0% to 69.0% with DeepSeek."

---

## 4. Secondary write-up (mer.vin) — full overall table quoted

URL: https://mer.vin/news/frontierharness-eval-v1-1-the-best-coding-agent-harness-per-model/
(read with curl raw HTML; table is server-rendered). Date line in page:
"Post date / November 17, 2026".

Frontier sentence (quoted in §1). Table header row in raw HTML:
`<th>#</th><th>Harness</th><th>Version</th><th>Pass rate</th><th>Cost per task</th><th>Cost per pass</th><th>Passes / scored</th><th>Avg time per task</th>`

Rows for the four required harnesses + ZCode (raw HTML, curl):

> "<tr><td>1</td><td>Codex CLI</td><td>0.164.0</td><td>61.1%</td><td>$0.573</td><td>$0.937</td><td>758 / 1240</td><td>26.8 min</td></tr>"
> "<tr><td>2</td><td>Pi</td><td>1.4.0</td><td>57.7%</td><td>$0.563</td><td>$0.976</td><td>716 / 1240</td><td>31.2 min</td></tr>"
> "<tr><td>4</td><td>Oh My Pi</td><td>18.12.6</td><td>57.3%</td><td>$0.564</td><td>$0.983</td><td>711 / 1240</td><td>34.0 min</td></tr>"
> "<tr><td>5</td><td>ZCode</td><td>0.17.0</td><td>61.9%</td><td>$0.659</td><td>$1.063</td><td>768 / 1240</td><td>35.4 min</td></tr>"
> "<tr><td>21</td><td>Claude Code</td><td>2.1.308</td><td>58.9%</td><td>$0.915</td><td>$1.555</td><td>730 / 1240</td><td>41.3 min</td></tr>"

Note one small conflict: mer.vin gives Claude Code cost/pass as $1.555 and Pi
as $0.976, while the GitHub README rounds to $1.55 / $0.976 (same to rounding);
mer.vin gives ZCode $1.063 vs README $1.06. No material conflict.
mer.vin's own summary table also states (raw HTML):
"<tr><td>Highest pass rate (all models)</td><td>ZCode, 61.9%</td></tr>" — i.e.
mer.vin itself attributes 61.9% to ZCode alone.

Caveat on independence: mer.vin is a secondary write-up of the Runta post
(it repeats the frontier sentence verbatim); its tables are however consistent
with the primary feed recount in §3 to the last trial.

---

## 5. Dashboard mechanics (how the numbers were got from frontierharness.org)

- `https://frontierharness.org/` (curl raw HTML) is a JS shell. Its `<noscript>`
  says: "Benchmark of 21 AI coding agent harnesses, including Claude Code,
  Codex CLI and OpenCode, on 5 models and 62 tasks." and "Every harness runs
  the same 62 pinned tasks with each model, 4 scored attempts per task."
- `/js/app.js` (curl) header: "One summary document (api/summary, ETag-polled)
  drives every view" and "The v1.0 leaderboard … needs no summary";
  "The leaderboard opens on v1.1 (/, /leaderboard/ and /leaderboard/v1.1/[<model>/])".
- `/api/summary` (curl; also `captures/fh-api-summary.json`, built-in browser
  capture — identical bytes) returns only study/task metadata
  (`"version": "a3884df42a2a2da6"`, `"hidden_views": ["trials", "runtime"]`,
  62 tasks). It contains **no scores**.
- Scores come from `/api/live` (curl): `"complete": true`, 27,280 finished
  trials, `"settings": {"dataset": "frontier-harness-eval@v1.1.0", "tasks": 62,
  "attempts": 4, "trials_per_model": 5456, …}`. `/js/live.js` (curl) rebuilds
  the summary in the browser; §3 applied its stated rules.
- `/leaderboard/eval-data.json` (curl) is the **v1.0** published dataset
  (`"model": "k3"`, 12 configurations — despite the `v1.1.0` string inside
  `board.html`'s example command, which refers to the Harbor dataset name).
  See §6.
- Advisor pointer check: `https://runta.com/_astro/hydrate.Cj8gX8iC.js` (curl)
  is **not** the v1.1 per-model table. Its first line is
  `dataset:\`frontier-harness-eval-lite@v1.0.0\`,tasks:25,attempts:4` and its
  boards link to `https://arena.frontierharness.org/…` — it is the Arena
  25-task lite sample (§7), with different pass rates (e.g. OMP "All models"
  passRate 76.4). Not used for v1.1 rows; recorded here so it is not mistaken
  for them.

---

## 6. Earlier version: v1.0 — YES, it includes OMP (and Pi, Claude Code, Codex)

Yes. v1.0 ran OMP. Three independent primary sources agree.

**Blog index** (https://runta.com/blog/, curl raw HTML): lists
"Introducing FrontierHarness Arena" (Nov 24, 2026),
"Introducing FrontierHarness Eval v1.1" (Nov 17, 2026; "22 coding-agent
harnesses with 5 models on the same 62 tasks, 4 times each: 27,280 runs"),
and "Introducing FrontierHarness Eval" (Sep 01, 2026; "9 production coding
harnesses on 30 agentic tasks—same model and runtime. Pass rates cluster;
cost spans 17x."). No earlier FrontierHarness version is listed.

**v1.0 post** (https://runta.com/blog/introducing-frontierharness-eval/, curl
raw HTML). Date: `<time datetime="2026-09-01">September 01, 2026</time>`.
Model: Kimi K3 via Fireworks ("Kimi K3 was chosen as the model to ensure no
harness had a home-field advantage, except for Kimi Code"; "We served it
through Fireworks"). Scope: "The harness benchmark covers 30 tasks
(21 Terminal-Bench tasks and 9 DeepSWE tasks) across 9 harnesses. These run
in 12 configurations for 360 total evaluations, with one canonical result for
every task and harness-configuration pair." and "One attempt per cell."

Full v1.0 table (post HTML table, curl; columns Harness | Median cost per
pass | Pass rate | Cache hit | Median time):

> "Codex | $3.47 | 66.7% | 88.0% | 6m 43s"
> "Claude Code | $18.34 | 63.3% | 67.8% | 9m 38s"
> "Pi | $2.43 | 60.0% | 79.4% | 7m 33s"
> "Oh My Pi | $4.75 | 56.7% | 82.2% | 6m 46s"
> "DSH Creator | $3.28 | 63.3% | 84.3% | 6m 44s"
> "DSH Standard | $3.46 | 60.0% | 86.5% | 6m 17s"
> "DSH PTC | $4.58 | 60.0% | 87.2% | 7m 44s"
> "Kimi Code | $3.65 | 56.7% | 88.0% | 7m 56s"
> "DSH Minimal | $4.72 | 56.7% | 84.6% | 5m 41s"
> "Exo Harness | $1.05 | 53.3% | 70.3% | 6m 17s"
> "Hermes | $2.90 | 50.0% | 85.9% | 6m 58s"
> "OpenCode | $3.24 | 50.0% | 78.4% | 6m 27s"

Trials: 30 per configuration (one attempt × 30 tasks); passes: Codex 20/30,
Claude Code 19/30, Pi 18/30, Oh My Pi 17/30 (from pass rates × 30; the post
also says "Claude Code and DSH Creator both pass 19 tasks" and
"Across all 360 cells: 209 successes, 151 failures. Field-wide pass rate is
58.1%; field-wide token-weighted cache hit rate is 92.4%.").

Cost metric warning: v1.0 cost is **median** cost per pass; v1.1 cost per
pass is **average** cost per task ÷ pass rate. They are not comparable
(post definitions, §2). Do not compare $4.75 (v1.0 OMP) with $0.983 (v1.1 OMP).

**GitHub `release/v1.0`** (gh raw API):
- Tag `v1.0` exists; branches include `release/v1.0` and `release/v1.1`
  (`gh api repos/frontier-harness-eval/eval/branches`).
- README table row: "| Oh My Pi | 56.7% | $4.75 | 82.2% | 6m 46s |" and
  "| Pi | 60.0% | $2.43 | 79.4% | 7m 33s |", "| Claude Code | 63.3% |
  $18.34 | 67.8% | 9m 38s |", "| **Codex** | **66.7%** | $3.47 | 88.0% |
  6m 43s |".
- Versions file `metadata/harness-versions.json` at `release/v1.0` (gh raw):
  `"oh-my-pi": {"version": "17.4.0", "version_source": "harbor agent_info.version (omp/17.4.0)"}`,
  `"pi-responses": {"version": "0.84.2", …}`,
  `"claude-code": {"version": "2.1.237", …}`,
  `"codex": {"version": "0.148.0", …}`,
  `"model": "k3"`, `"captured_at": "2026-08-22"`.
- `benchmark.json` at `release/v1.0`: `"name": "FrontierHarness Eval v1"`,
  `"model": "Kimi K3"`, `"model_provider": "Fireworks"`, `"task_count": 30`,
  `"harness_count": 9`, `"configuration_count": 12`, `"evaluation_count": 360`.
- Published data `results/eval-data.json` (= dashboard copy at `/leaderboard/eval-data.json`, curl): `"generated_at":
  "2026-08-22T16:04:57.538734+00:00"`, `"model": "k3"`,
  `"expected_cells": 360`, `"successful_cells": 209`.
  Per-harness raw fields: `oh-my-pi` `"pass_rate": 0.5666666666666667`,
  `"successful": 17`, `"expected": 30`,
  `"effective_cost_per_pass": 4.745542235294117`,
  `"median_duration_seconds": 406.40901`;
  `pi-responses` `"pass_rate": 0.6`, `"successful": 18`,
  `"effective_cost_per_pass": 2.4329655`, `"median_duration_seconds": 453.286729`;
  `claude-code` `"pass_rate": 0.6333…`, `"successful": 19`,
  `"effective_cost_per_pass": 18.33683390526316`,
  `"median_duration_seconds": 577.971591`;
  `codex` `"pass_rate": 0.6666…`, `"successful": 20`,
  `"effective_cost_per_pass": 3.468296325`, `"median_duration_seconds": 403.3207145`.
  (Note the id is `pi-responses` in v1.0 data vs `pi` in v1.1.)

**Example single-task table in the v1.0 post** (task
`datacurve/python-statemachine-state-data-scoping`, curl raw HTML) — shows the
cost spread the post is about; OMP failed this one of 12:
"Pi | pass | $2.50 | … | 39m", "Codex | pass | $5.97 | … | 37m",
"Claude Code | pass | $64.36 | 381 | 15.7% | 60m",
"Oh My Pi | fail | $2.71 | 86 | 98.3% | 42m".

**Other versions?** Repo branches (gh): `main`, `release/v1.0`, `release/v1.1`,
plus `codex/oracle-dataset-v1.2.0` and `docs/v1.1-inference-costs` — no
published v1.2 results found; only tag is `v1.0`
(`gh api repos/frontier-harness-eval/eval/tags` → just `v1.0`).
`gh search repos frontierharness` (gh) top hits:
`frontier-harness-eval/eval` ("Public results and task definitions for
FrontierHarness Eval", created 2026-08-31) and `frontier-harness-eval/arena`;
the rest are unrelated or third-party re-runs. The dashboard still serves
v1.0 at `/leaderboard/v1.0/` (curl HTTP 200; `/js/app.js`: "v1.0
(/leaderboard/v1.0/) needs no summary").

Wayback check for earlier snapshots: **failed** — CDX query returned
HTTP 503 "Internet Archive: Temporarily Offline" (see header note). So no
archived pre-v1.0 version could be checked that way; the blog index above is
the version list.

---

## 7. FrontierHarness Arena (related, not a ranked version — for completeness)

Post: https://runta.com/blog/introducing-frontierharness-arena/ (curl raw HTML),
`<time …>November 24, 2026</time>`. Lines quoted:
"The Arena launches with a baseline: the 22 harnesses from FrontierHarness
Eval v1.1 at their default settings, scored on the representative sample set
across five models."
"The Arena runs on the representative sample set, 25 of those 62 tasks"
Its embedded data (`frontier-harness-eval-lite@v1.0.0`, 25 tasks × 4 attempts —
`https://runta.com/_astro/hydrate.Cj8gX8iC.js`, curl raw JS) is a **sampled
re-score**, not the v1.1 result: e.g. all-models OMP
`{id:\`oh-my-pi\`,label:\`Oh My Pi\`,version:\`18.12.6\`,passRate:76.4,costPerPass:.2619,costPerTask:.2001,timePerPass:1481}`
vs Pi `{id:\`pi\`,…,passRate:78.2,costPerPass:.2272,…}`,
Claude Code `passRate:78.4`, Codex CLI `passRate:79.6`.
Do not cite Arena-lite pass rates as v1.1 scores. (Arena board itself was not
in scope for per-model rows; the post link is arena.frontierharness.org.)

---

## 8. One-line summary per harness (v1.1 overall, for the merge)

- OMP (Oh My Pi 18.12.6): 57.3% (711/1240), $0.564/task, $0.983/pass, 34.0 min avg/task.
- Pi (1.4.0): 57.7% (716/1240), $0.563/task, $0.976/pass, 31.2 min avg/task.
- Claude Code (2.1.308): 58.9% (730/1240), $0.915/task, $1.555/pass, 41.3 min avg/task.
- Codex CLI (0.164.0): 61.1% (758/1240), $0.573/task, $0.937/pass, 26.8 min avg/task.
- ZCode (0.17.0): 61.9% (768/1240) — the only 61.9%; $0.659/task, $1.063/pass, 35.4 min avg/task.

v1.0 (Kimi K3 only, 30 tasks × 1 attempt, median cost/pass):
OMP 17.4.0: 56.7% (17/30), $4.75; Pi 0.84.2: 60.0% (18/30), $2.43;
Claude Code 2.1.237: 63.3% (19/30), $18.34; Codex 0.148.0: 66.7% (20/30), $3.47.

## Provenance / files

Scratch (curl/gh raw outputs) in `work/l2/`: `fh.html`, `runta11.html`,
`runta10.html`, `blogindex.html`, `apisummary.json`, `apilive.json`,
`eval-data.json`, `board.html`, `app.js`, `leaderboard.js`, `live.js`,
`mer_news.html`, `hydrate.js`, `arena_blog.html`, header files, `wayback.*`.
No page in this lane was unreadable except the Wayback CDX query (HTTP 503,
exact error above) and the DuckDuckGo bot challenge (HTTP 202, exact text above).
