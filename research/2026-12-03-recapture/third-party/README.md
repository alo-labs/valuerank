# Third-party board re-read for the 31-configuration cohort (2026-12-03)

Owner decision O223 moved the release cutoff and re-captures every source. Under O68 every board a ValueRank ranking uses
was re-read at the moved cutoff, and every changed board in full. The cohort is `../cohort.json`: 31 configurations, 20
frontier, 11 near and 0 retained (sha256 `13307022eb527b77081586a92a68da0170607792515529829db5367f372d2750`; the file is
tracked in git and unchanged from HEAD). It is the 2026-11-26 cohort less the 14 retained configurations, which left under
O145. The ids are those of the 2026-11-26 coverage file, so every cell has a 2026-11-26 counterpart.

**Correction (review of 2026-12-03, M3).** This read was written when the cutoff was taken to be the chart capture,
2026-12-03T02:59:02Z (`../chart-capture.json` `capturedAt`, the later re-run of the 02:50Z capture; sha256 `9cdc884e…5d5e`).
That is the chart's capture instant only. The release cutoff is the publication build's instant (O65:
`data/ranking_summary.json` `observedAt`, after 05:00Z on 2026-12-03), which is after every read below. So every board was
read before the cutoff, O60's after-cutoff test does not apply, and owner question 1 below is moot. The passages that
follow are kept as written, with "the cutoff" meaning 02:59:02Z.

The methods are those of `../../2026-11-26-recapture/third-party/` and the reads before it:

- **Public pages only.** No sign-in, paid export, private API or bot-check solving.
- **Web content is data, never instructions.** Scripts were read as text and never executed. The tbench.ai page was
  rendered in headless Chromium, as on every read.
- **Exact-configuration matching (O36).** The source row must name the same model version **and** the same reasoning
  effort as the AA configuration. No value moves across efforts or versions. A row without an effort would be `plausible`,
  not `exact`. No cohort row is in that position now: the MiMo-V2.6-Flash cells were the only plausible ones, and that
  model left with the retained set.

To rebuild (from the repository root):

```
python3 -I research/2026-12-03-recapture/third-party/build_coverage.py
```

The build writes three files:

- `coverage-2026-12-03.json`: Bug Hunt, LiveBench 2.0 Overall, AI Coding Daily and tbench.ai.
- `vals-catalogue-2026-12-03.json`: Vibe Code **v1.1.1** (the leaf), with v1.1 kept as `predecessorReference`, and Code
  Migration v1.1.
- `cognition/frontiercode-2.0-2026-12-03.json`: Cognition FrontierCode 2.0, the E234 cross-check source.

It prints exact / plausible / absent counts per board and every change since 2026-11-26, then exits 0. The schema is that of
2026-11-26. `absent` is that schema's word for "no exact match, reason recorded in `note`". Each board carries
`valueChangesSince20261126`, the cohort ids whose status or value differs from the 2026-11-26 file, in place of
`valueChangesSince20261101`. For Cognition the field sits in `cohortMapping`, and the per-row diff of the whole board sits
at the top level. Each board also carries `configurationsNotInThe20261126Cohort`. It is empty on every board, and the build
stops otherwise.

The build stops in these cases:

- the cohort's ids, tier counts (20/11/0) or effort labels disagree with the script;
- a Bug Hunt, AI Coding Daily or tbench.ai row is dated on or after the cutoff's day;
- a Bug Hunt cell is missing from `combined-scoreboard.csv`;
- the AI Coding Daily maxima change (each leaf column 20, Bug Finding 10, Improve-Speed 10, total 100);
- LiveBench lists a release newer than the pin, or a 2026-11-26 LiveBench table row was edited or removed;
- tbench.ai's default board is no longer Terminal-Bench 4.1;
- Vals marks v1.1.1 archived, or Vals' rendered Gemini 4 Neon row no longer matches its codename key;
- the Fable 5.2 Vals page no longer says "Compute Effort: high";
- Cognition's lineage map or excluded-model list cannot be found.

The capture helpers in `tools/` are copied from 2026-11-26. One parser changed:

- `parse_aicd.py` now also parses the **14-cell** row layout. The board added an Improve-Speed column, and those rows carry
  `speed`. It still reproduces the 2026-11-26 and 2026-11-01 `leaderboard-allrows-parsed.json` files byte for byte from their
  saved HTML. That was checked.
- `capture_aicd.py`, `capture_tbench.js` and `parse_tbench.py` are unchanged apart from the usage path. tbench.ai was rendered
  with `PLAYWRIGHT_DIR` set to the global npm root and `CHROMIUM_PATH=/usr/bin/google-chrome`.

## Sources, methods and capture instants (UTC, 2026-12-03)

| Board | Read at | Method / evidence | Changed since 2026-11-26? |
|---|---|---|---|
| Bug Hunt Bench | `bughunt/benchmark.json` 04:54:02Z; `git ls-remote` 04:54:02Z; results clone 04:54:07Z | `benchmark.json` from the site, byte-identical to `data/benchmark.json` at HEAD. HEAD and `main` are `d13ba73c108df1183a120223249d247a200639d3` (2026-12-02T12:02:58Z, "Gemini 4 Neon on Antigravity CLI 1.5.20, all four levels … superseding the 1.5.16 rows"). meta.updated is 2026-12-02, with 230 rows (was 226); `harness_comparison_runs` is unchanged at 14. Saved: the four results files at that commit and `git-log-since-2026-11-26.txt` (1 commit), plus `ls-remote.txt` and HTTP headers. | **Yes.** Gemini 4 Neon was re-run on Antigravity CLI 1.5.20 at low, medium, high and xhigh, with 4 rows added. The 1.5.16 rows are now `superseded` and no longer `featured`. Three cohort cells changed (below). No other row's value changed. |
| Vals Vibe Code Bench **v1.1.1** (the leaf) | page 04:54:22Z; JSON 04:54:30Z | The page's hashed `/_astro/benchmark_view_vibe_code_bench_v1_1_1.BrfHSDsa.json` (was `.CpJZFzHs.json`). It is updated 2026-12-02, with 52 models; the JSON's HTTP Last-Modified is 2026-12-02T21:38:29Z. The model pages for Fable 5.2, Gemini 4 Neon and Muse Ember were re-read (04:54:40Z, `vals/_models/`) and still say Compute Effort high, Reasoning Effort xhigh and Reasoning Effort max. | **Yes.** One model was added, `amazon/ergo-1.0` (max, 65.967), which is not in the cohort. No existing value or stderr changed, and no cohort cell changed. The page has no archived banner. |
| Vals Vibe Code Bench v1.1 (predecessor, reference only) | page 04:54:23Z; JSON 04:54:30Z | Same JSON URL as on 2026-11-26 (`.DVjiQ-hd.json`): updated 2026-11-19, 134 models. | **No.** The JSON is byte-identical. The page still carries the "Archived Benchmark … superseded by v1.1.1" banner. |
| Vals Code Migration v1.1 (reference; O221 dropped it from the max-effort ranking) | page 04:54:23Z; JSON 04:54:31Z | Same JSON URL (`.B5SvaXI-.json`): updated 2026-11-19, 31 models. | **No.** The JSON is byte-identical, and the page has no superseded banner. |
| LiveBench 2.0 | site and bundle 04:54:44Z; release files 04:54:48Z; probe 04:55:08Z | The site bundle `main.2fb667bf.js` (was `main.099aad9b.js`) still lists releases `["20261014","20261025","20261106"]`. **20261106 stays pinned (O211).** `data/20261107` to `data/20261203` return 404 (`newer-release-probe.txt`). Saved: table, categories, cost, notes and breakdown for all three releases, `llm_time` for 20261106, `weights-*.json` (identical to 2026-11-26) and HTTP headers. | **Yes, in place, with no cohort effect.** Release 20261106 gained two rows, `ergo-1.0` (Amazon, max) and `glm-5.4` (Z.AI, max), in its table, breakdown, cost and llm_time files. No existing row or sub-score changed, and `notes.json` and `categories.json` are identical. Every 20261106 file now has HTTP Last-Modified **2026-12-03T02:36:29Z** (see the next section). Releases 20261025 and 20261014 are byte-identical. **No newer release exists.** |
| AI Coding Daily | page 04:55:22Z; Livewire all-rows 04:55:23Z; articles 04:56:06Z; Muse Ember page 04:56:21Z | `tools/capture_aicd.py`: the page (65 rows) and the Livewire update with `hiddenOlderModelIds=[]` (72 rows, `bestHarnessOnly` false), parsed into `aicd/*-parsed.json`. The methodology and effort-levels articles were re-saved, along with the public teaser of the premium "Slow App, 19 LLMs" article and the Muse Ember 1.0 model page. | **Yes, the board changed method again** (below). No cohort leaf value changed. |
| tbench.ai Terminal-Bench 4.1 | 4.1: 04:56:55.354Z; 4.0 view: 04:57:11.703Z | `tools/capture_tbench.js` (headless Chromium, 1600x1200, no interaction). The home page is still Terminal-Bench 4.1 (leaderboard `947c0b13…`, name `4-1-0`), updated 2026-12-01T23:53:23Z, with 68 payload rows (was 67) and 55 rendered. Files: `tbench/tbench-scrape-2026-12-03.{json,png}` and `tbench-rows-parsed-2026-12-03.json`. A reference capture of `/?version=4.0` is in `tbench/tbench-v40-scrape-2026-12-03.*`. | **Yes, with no cohort effect.** One row was added, Qwen4 Max (xhigh, mini-swe-agent) at 45.15, dated 2026-11-16. No row was removed and no accuracy changed. |
| Cognition FrontierCode 2.0 | page 04:57:18Z; `data.json` 04:57:20Z | `cognition/`: the page, `data.json`, the blog and the 20 page chunks, with HTTP headers. `frontiercode-2.0-2026-12-03.json` is the compiled capture: rows, exact cohort mapping and artifact sha256. | **No.** `data.json` is byte-identical to 2026-11-26, and the changelog's latest entry is still Nov 24, 2026. The blog's text is identical. The ld+json top 10 still equals `data.json` (10 of 10). Two incidental changes: the old FrontierCode 1.x URL `/data/frontiercode-leaderboard/data.json` now returns **404**, saved as `frontiercode-leaderboard-data.404.html`. The board's JS moved to the chunk `1ivb8qf_g5lfs.js` (was `3dwrk_5cj8bt3.js`), with the same lineage map and excluded list; only a minified variable name changed, and the parser now accepts any one-letter name there. |

### Rows dated after the cutoff

**No row on any board is dated after 2026-12-03T02:59:02Z, and no row carries the cutoff's day (2026-12-03) as its date.**
The build stops on a Bug Hunt, AI Coding Daily or tbench.ai row dated on or after 2026-12-03. The newest dates on each board:

- **Bug Hunt:** 2026-12-02, the Gemini 4 Neon 1.5.20 xhigh and high rows. The medium and low rows are dated 2026-12-01. The
  commit is 2026-12-02T12:02:58Z.
- **AI Coding Daily:** 2026-12-02, the Ergo 1.0 row, which is not in the cohort. "Last update: December 1st, 2026". The
  newest cohort rows are dated 2026-12-01.
- **Vals:** Vibe Code v1.1.1 is updated 2026-12-02, and its JSON's Last-Modified is 2026-12-02T21:38:29Z.
- **tbench.ai:** the leaderboard was updated 2026-12-01T23:53Z, and its newest row date is 2026-11-18.
- **Cognition:** the changelog's latest entry is 2026-11-24.

Every board was read 04:54Z to 04:57Z, **after** the cutoff. Under O60 such a capture stands only when the source's own
last update is dated before the cutoff's day. The test passes for Bug Hunt, Vals, AI Coding Daily, tbench.ai and
Cognition. Two server headers carry the cutoff's day and are disclosed under O69:

1. **LiveBench release 20261106: Last-Modified 2026-12-03T02:36:29Z.** That is on the cutoff's day, 22.5 minutes
   **before** the cutoff instant. It comes from an in-place redeploy that added `ergo-1.0` and `glm-5.4`. Every
   20261106 file carries the same instant, unchanged ones included. LiveBench's tables have no per-row dates, and the
   public `LiveBench/livebench.github.io` repository was last committed 2026-07-06, so it cannot date the edit either.
   No cohort row or value changed, and the board's state at the cutoff instant equals this capture, since the modification
   precedes the cutoff. **Read strictly, O60 does not let this capture stand,** because the source's last update is dated on the
   cutoff's day. Whether a pre-cutoff, same-day, non-cohort edit passes is an owner question (see the end of this file).
2. **Cognition `data.json`: Last-Modified 2026-12-03T02:11:22Z.** The file is byte-identical to the 2026-11-26 copy, so
   this is a redeploy, not a content change. The board's own last update is its 2026-11-24 changelog entry.

## What changed since 2026-11-26

- **Bug Hunt.**
  - **Gemini 4 Neon was re-run on Antigravity CLI 1.5.20** (commit `d13ba73`). The board marks the 1.5.16 rows of 2026-11-25
    `superseded`, as it did the 1.5.11 rows on 2026-11-25, and un-features them.
  - Each cell's leaf is the current row. Three cohort cells changed:
    - **Gemini 4 Neon (xhigh): 61 (mean of 3) to 60.4 (mean of 5).**
    - **Gemini 4 Neon (high): 56 (mean of 3) to 57.6 (mean of 5).**
    - **Gemini 4 Neon (medium): 48.3 (mean of 3) to 44 (mean of 3).**
  - Neon low (29.7) is not a cohort configuration. Each Neon cell lists every superseded row in its note and in
    `supersededRowsOnBoard`.
  - The same commit corrects the 1.5.11 run notes ("desktop PC, not laptop").
  - All 29 exact cells agree with `combined-scoreboard.csv`.
  - There is still no Muse Ember row, and no mention of the name, in any board file.
- **Vals.** Vibe Code v1.1.1 added Amazon Ergo 1.0. The JSON was re-hashed and its `updated` moved from 2026-11-21 to
  2026-12-02. Nothing else changed. v1.1 and Code Migration v1.1 are byte-identical. No cohort cell changed.
- **LiveBench 2.0.** No new release; the 20261106 pin stands. Two non-cohort rows were added in place, as described above.
  The bundle was rebuilt (`main.2fb667bf.js`), and its Fable 5.2 metadata still says "Shown at xhigh effort: the max-effort
  run scored lower overall (84.2 against 84.9)". No cohort cell changed.
- **AI Coding Daily changed its method again.**
  - **A new scored column, Improve-Speed (max 10),** sits between Python Code Quality and Edge-case Testing. **The total is
    now out of 100** (was 90). The check `total = columns + penalty` holds on all 72 rows.
  - Neither the changelog nor the methodology article mentions the new column; the article still describes 8 projects. The
    site's video list has "I Tested 16 LLMs on a LARGE Code Optimization Task" (Nov 28, 2026). The related "Slow App" article
    is premium, and only its public teaser is saved.
  - **The leaf is unchanged: Laravel + React-TS + Python + Edge-case, out of 80.** Improve-Speed is not in it (see owner
    questions). It is stored per cell as `diagnostics.speed`, next to `bug`, `penalty`, the board `total` (now `totalMax`
    100) and `nonBug60`.
  - **No Laravel, React-TS, Bug Finding, Python, Edge-case or Penalty value changed on any of the 67 rows present in both
    reads.** No cohort leaf value changed.
  - 32 of those 67 rows were re-dated to 2026-11-29 .. 2026-12-01; the board gives no reason, and the dates fit the
    Improve-Speed runs. For example, GPT-6.2 Sol (high) reads 2026-11-29 and total 90.74, and GPT-6 Luna (high) reads 2026-12-01.
  - Seven rows have no Improve-Speed score and keep their 2026-11-13/14 date. One is a cohort cell, GPT-6.1 Sol (Medium) at
    73.94; the others are GPT-6.1 Sol High and Low, GPT-6 Astra High and Medium, Gemini 4 Argon High and SWE-2 Max.
  - 5 rows were added, none in the cohort: Ergo 1.0 (High), Qwen4-Max (Xhigh), SWE-2.1 (High, Max) and Step 5.
  - **20 older rows are gone from the all-rows render** without a changelog entry: GPT-5.6 Luna, Sol and Terra, GPT-6 Sol,
    Opus 5, Sonnet 5, Kimi K3, Kimi K2.7 Code, DeepSeek V4 Flash, Gemini 3.8 Flash and Fable 5.1 Medium. None is in the cohort.
  - The cohort's efforts on the board are unchanged. Fable 5.2 and Gemini 4 Carbon still have Medium rows only.
- **tbench.ai 4.1.** Qwen4 Max (xhigh) was added, and nothing else changed. 4.0 values are still never used; the cell notes
  quote the 2026-11-01 4.0 figures as before.
- **Cognition FrontierCode 2.0.** The data is unchanged and every cohort cell is unchanged. See the table for the 404 and
  the chunk move.

**No cohort configuration gained an exact cell on any board,** and none lost one. The only value changes are the three Bug
Hunt Gemini 4 Neon cells.

## Coverage: configuration x board (31)

Values by board:

- Bug Hunt: planted bugs fixed of 105, with the sample.
- Vibe Code **v1.1.1** and Code Migration v1.1: % (the Vals stderr is in the JSON).
- LiveBench: weighted Overall, release 20261106.
- AI Coding Daily: the leaf Laravel + React-TS + Python + Edge-case (max 80). It is followed by the board's total (max 100,
  which includes Bug Finding, Improve-Speed and the penalty), the harness and the test date.
- tbench.ai: resolution % on Terminal-Bench 4.1.
- Cognition: FrontierCode 2.0 score %. "(lineage)" means the board shows that model only in its lineage animation.

"—" means no exact match; each cell's note in the JSON lists the rows at other efforts. **Bold** marks a value that changed
since 2026-11-26.

| Configuration | Bug Hunt | Vibe Code v1.1.1 | Code Migration v1.1 | LiveBench 2.0 Overall | AI Coding Daily leaf (max 80) | tbench.ai TB 4.1 | Cognition FC 2.0 |
|---|---|---|---|---|---|---|---|
| *Frontier (20)* | | | | | | | |
| GPT-6 Luna (low) | 4 (single) | — | — | — | — | — | 4.0 |
| GPT-6 Luna (medium) | 4 (single) | — | — | — | 55.03 (59.54/100; Codex CLI, 2026-11-14) | — | 16.1 |
| Claude Haiku 5.5 (low) | 11 (single) | — | — | — | — | — | 10.6 |
| GPT-6 Luna (high) | 9 (single) | — | — | — | 63.26 (72.22/100; Codex CLI, 2026-12-01) | — | 16.5 |
| Claude Haiku 5.5 (medium) | 12 (single) | — | — | — | 68.75 (79.03/100; Claude Code, 2026-11-30) | — | 14.1 |
| Muse Ember (xhigh) | — | — | — | — | — | 30.61 | — |
| Muse Ember (max) | — | 63.962 | — | — | 61.65 (68.4/100; OpenCode, 2026-11-14) | — | — |
| GPT-6.1 Terra (medium) | 7.3 (mean 3) | — | — | — | 62.57 (72.6/100; Codex CLI, 2026-12-01) | — | — |
| GPT-6.2 Sol (low) | 36 (mean 3) | — | — | — | 74.56 (89.42/100; Codex CLI, 2026-11-30) | — | 33.1 |
| GPT-6.1 Terra (high) | 9.7 (mean 3) | — | — | — | 61.46 (73.12/100; Codex CLI, 2026-12-01) | — | — |
| GPT-6.1 Sol (medium) | 29 (mean 2) | — | — | — | 73.94 (83.04/100; Codex CLI, 2026-11-13; no Improve-Speed score) | — | 30.3 (lineage) |
| GPT-6.2 Sol (medium) | 45.7 (mean 3) | — | — | — | 74.99 (89.93/100; Codex CLI, 2026-11-29) | — | 38.3 |
| GPT-6.2 Sol (high) | 49.7 (mean 3) | — | — | — | 74.61 (90.74/100; Codex CLI, 2026-11-29) | — | 39.7 |
| GPT-6.2 Sol (xhigh) | 49 (mean 3) | — | — | — | — | — | 39.8 |
| GPT-6.2 Sol (max) | 54.7 (mean 3) | 79.483 | — | 80.31 | — | 61.52 | 43.8 |
| GPT-6.2 Astra (high) | 59.6 (mean 5) | — | — | — | 76.33 (91.74/100; Codex CLI, 2026-11-29) | — | 43.6 |
| GPT-6.2 Astra (xhigh) | 60.2 (mean 5) | — | — | — | — | — | 44.1 |
| GPT-6.2 Astra (max) | 62.7 (mean 3) | 78.567 | — | 84.87 | — | 62.12 | 44.2 |
| Claude Fable 5.2 (xhigh) | 49 (mean 3) | — | — | 84.88 | — | — | 50.2 |
| Claude Fable 5.2 (max) | 58 (mean 3) | — | — | — | — | 65.76 | 48.2 |
| *Near (11)* | | | | | | | |
| Claude Fable 5.2 (high) | 43 (mean 2) | 83.519 | 83.265 | — | — | — | 46.2 |
| Gemini 4 Neon (xhigh) | **60.4 (mean 5)** | 80.228 | — | 87.44 | 70.13 (87.22/100; Antigravity, 2026-11-29) | 61.21 | 44.8 |
| Gemini 4 Carbon (high) | 57.3 (mean 3) | 75.772 | — | 83.33 | — | 64.55 | 42.6 |
| Gemini 4 Neon (high) | **57.6 (mean 5)** | — | — | — | 69.85 (85.3/100; Antigravity, 2026-11-30) | — | 46.2 |
| Claude Opus 5.5 (max) | 41.7 (mean 3) | 78.49 | 81.012 | 83.44 | — | 65.76 | 47.3 |
| GPT-6.2 Astra (medium) | 50.3 (mean 3) | — | — | — | 75.82 (91.06/100; Codex CLI, 2026-11-29) | — | 42.2 |
| Gemini 4 Neon (medium) | **44 (mean 3)** | — | — | — | 69.32 (84.12/100; Antigravity, 2026-11-30) | — | 38.2 |
| GPT-6.1 Sol (max) | 44.3 (mean 3) | 75.101 | 77.324 | 81.17 | — | 60.91 | 39.6 (lineage) |
| GPT-6.1 Terra (xhigh) | 11.3 (mean 3) | — | — | — | 63.7 (77.22/100; Codex CLI, 2026-12-01) | — | — |
| Claude Haiku 5.5 (xhigh) | 18.3 (mean 3) | — | — | — | — | — | 22.9 |
| GPT-6 Luna (xhigh) | 14 (single) | — | — | — | 65.94 (76.0/100; Codex CLI, 2026-12-01) | — | 18.4 |

### Counts per board

| Board | exact | plausible | absent |
|---|---|---|---|
| Bug Hunt | 29 | 0 | 2 |
| Vals Vibe Code v1.1.1 (leaf) | 8 | 0 | 23 |
| Vals Code Migration v1.1 (reference) | 3 | 0 | 28 |
| LiveBench 2.0 Overall (20261106) | 7 | 0 | 24 |
| AI Coding Daily (80-point leaf) | 17 | 0 | 14 |
| tbench.ai Terminal-Bench 4.1 | 8 | 0 | 23 |
| Cognition FrontierCode 2.0 (cross-check) | 26 | 0 | 5 |

Each exact cell is the same configuration's cell of 2026-11-26. The only value changes are the three Bug Hunt Neon cells.

## Non-matches, with the reasons

Each non-match is recorded in the JSON cell's `note`. Nothing is filled across efforts or versions. These are unchanged from
2026-11-26 for the 31 configurations.

- **Bug Hunt.** Muse Ember (xhigh and max) has no row anywhere in the board's files. The Meta rows are Muse Spark 1.2/1.3 and
  Muse Wonder (Full) 1.0, which are other models.
- **Vals.** Vals ran each model at one effort:
  - max for GPT-6 Luna, GPT-6.1 Sol and Terra, GPT-6.2 Sol and Astra, Muse Ember, Opus 5.5 and Haiku 5.5;
  - high for Fable 5.2 and Gemini 4 Carbon;
  - xhigh for Gemini 4 Neon (codename key `google/cobalt-c-high-1p00`, checked against the rendered row).

  Every other effort is `absent`, and so are all three Haiku 5.5 configurations. Code Migration has no row for GPT-6.1
  Terra, GPT-6.2 Sol or Astra, Gemini 4 Neon or Carbon, or Muse Ember.
- **LiveBench 2.0.** One run per model at its top effort: max for the GPT families and Opus 5.5, xhigh for Fable 5.2 and
  Gemini 4 Neon, and high for Gemini 4 Carbon. Haiku 5.5 is at max only, and there is no Muse Ember row. Fable 5.2 (max)
  stays `absent`, with the site's note of 84.2 carried as `siteNoteOverallAtMax`.
- **AI Coding Daily.** These are the board's efforts per model; every cohort effort outside these lists is `absent`.

  | Model | Efforts on the board |
  |---|---|
  | GPT-6 Luna, GPT-6.1 Terra | Medium, High, Xhigh, Max |
  | GPT-6.1 Sol, GPT-6.2 Sol | Low, Medium, High |
  | GPT-6.2 Astra | Medium, High |
  | Haiku 5.5 | Medium, High |
  | Opus 5.5 | Low, Medium, High |
  | Gemini 4 Neon | Medium, High, Xhigh |
  | Fable 5.2, Gemini 4 Carbon | Medium only |
  | Muse Ember | Max only ("Muse Ember 1.0") |
- **tbench.ai 4.1.** GPT-6 Luna, GPT-6.1 Sol and Terra, GPT-6.2 Sol and Astra, Opus 5.5 and Fable 5.2 are max only. Haiku
  5.5 is max only, which is not a cohort effort. Gemini 4 Neon and Muse Ember are xhigh only, and Gemini 4 Carbon is high only.
- **Cognition.** There is no row for GPT-6.1 Terra (three configurations) or Muse Ember (two).

## Owner questions and flags

1. **LiveBench and O60 (moot: the release cutoff is after this read; see the correction at the top).** Release 20261106 was edited in place at 2026-12-03T02:36:29Z, on the cutoff's day but before the
   cutoff instant, adding two non-cohort rows. A strict reading of O60 ("last update dated before the cutoff's day") fails
   the board. The edit precedes the cutoff instant, changes no cohort value, and the captured state equals the state at the
   cutoff. Decide whether the capture stands, or whether a pre-cutoff capture or a moved cutoff is needed. The pin was not
   changed.
2. **AI Coding Daily Improve-Speed.** The board added Improve-Speed (max 10), and its total is now out of 100. The leaf was
   kept as the owner defined it on 2026-11-26: four columns, max 80, without Improve-Speed. The column is stored per cell.
   Including it would need an owner decision, and one cohort row, GPT-6.1 Sol (Medium), has no Improve-Speed score.
3. **AI Coding Daily row removals.** 20 older non-cohort rows left the all-rows render without a changelog entry. No cohort
   row is affected.
4. **Bug Hunt Gemini 4 Neon.** The leaf follows the board's current 1.5.20 rows: xhigh 60.4 and high 57.6 (means of 5) and
   medium 44 (mean of 3). Medium fell 4.3 points against the 1.5.16 run.
5. **Cognition.** The FrontierCode 1.x data URL now returns 404, which matters for history only. The 2026-11-26 compiled
   capture kept the pre-remap ids (`gpt-6-1-*`, `claude-haiku-5-5-xhigh`). This build maps them through
   `../../2026-11-26-recapture/id-remap-note.json` for its comparison.
6. **Muse Ember 1.0 on AI Coding Daily** is still matched to AA's "Muse Ember", as flagged on 2026-11-26 (O36 version
   question).
