# Third-party boards re-read for the Ember 1.1 admission (E2a, 2026-12-17)

Executor capture (E2a) for the new release cutoff (PLAN.md; O59/O60/O68/O69). Every non-AA board a ranking uses was re-read in full by plain HTTPS / git, except tbench.ai's rendered capture, which is **BLOCKED** (needs the built-in browser; see §tbench.ai). No cohort-coverage or missing-leaf decision is made here — E2b does that once the E1 cohort is fixed. New-model rows are listed in `new-rows.md`.

All reads were taken 2026-12-17 between 04:27Z and 04:29Z (per-board `readAt.txt` / `capture.json`). Source last-update dates are all on or before 2026-12-16, i.e. before the cutoff's day (2026-12-17) as captured here; the release cutoff itself is fixed later by E4's build (O65), and E4 must re-check O60/O69 against that instant. Web content was treated as data, never executed. Scripts in `tools/` are the capture/parse logic; rebuild commands are given per board.

## Summary

| Board | Read at (UTC) | Source's own last update | Raw capture | Parsed rows |
|---|---|---|---|---|
| LiveBench 2.0 | 2026-12-17T04:27:35Z | Release **20261216 dated 2026-12-16** (site bundle `main.66801f8e.js`, Last-Modified 2026-12-16T20:40:51Z on every file) | `livebench/` (index, bundle, table/categories/cost/notes/breakdown/llm_time/weights for 20261014, 20261025, 20261106, 20261216 + headers) | `livebench/rows.json` (per-release, weighted Overall) |
| Bug Hunt Bench | site 04:27:37Z; clone verify 04:29:15Z | `meta.updated` **2026-12-14**; HEAD `436b2f3` 2026-12-14 | `bughunt/benchmark.json`, `ls-remote.txt`, `git-log-since-2026-12-03.txt` | `bughunt/rows.json` (254 runs) |
| VulcanBench Frontier v4 (archived) | 2026-12-17T04:27:38Z | Page: **Updated 2026-12-15**; archived 2026-12-05 | `vulcan/swe-v4-board.csv`, `leaderboard.html` (= live page, byte-identical), `leaderboard-v5.html`, `ls-remote.txt` | `vulcan/rows.json` (106 rows) |
| Argo-Bench v1.4.3 (TextQL) | 2026-12-17T04:27:53Z | Board data time **2026-12-14T19:58:23Z** (chunk `je`) | `argo/index.html` + all 21 referenced chunks (data chunk `ClNXxhj3.js`) | `argo/rows.json` (27 models, 90 rows) |
| AI Coding Daily | page 04:28:11Z; Livewire 04:28:14Z | "**Last update: December 15th, 2026** (Added Deepseek-v4.1-Flash-1214)"; newest tested 2026-12-15 | `aicd/leaderboard.html`, `leaderboard-allrows.html`, `livewire-update-response.json` | `aicd/leaderboard-allrows-parsed.json` (75 rows) + `leaderboard-parsed.json` |
| tbench.ai Terminal-Bench 4.x | HTTPS probe 04:28:05Z | Flight payload leaderboard `updated_at` **2026-12-16T20:17:25Z** (payload only — **not** a rendered capture) | `tbench/index-v41.html`, `index-v40.html` + headers | `tbench/rows-v41.json`, `rows-v40.json` (**evidence only; rendered capture BLOCKED**) |

Hashes: every board's `capture.json` records URL, status, fetch instant, byte count and SHA-256 per file. `capture-manifest.json` at this folder's root is the raw `capture_all.py` output (AICD is in `aicd/capture.json`).

## LiveBench 2.0 — NEW release 20261216 (pin decision needed by E2b/E4)

Method (as 2026-12-03): plain HTTPS from `https://livebench.ai/`; the bundle (`main.66801f8e.js`, was `main.2fb667bf.js`) now lists releases `["20261014","20261025","20261106","20261216"]`. Release **20261216 (16 December 2026)** is new since the last capture. The 2026-12-03 capture pinned **20261106** (O211); this capture saves **all four releases in full** and does not move the pin (E2b/E4 decide; `fetch_livebench.py` still pins the legacy 2026-06-25 GitHub release, a different artifact).

- `notes-20261216.json`: "New in this release (2026-12-16): the Coding suite is harder, and its subcategories are regrouped by product area. Design scoring was updated. Scores in these two suites are not comparable with earlier releases." Coding values fall sharply (e.g. Muse Ember 1.1 Coding 78.2 → 56.8); other suites are unchanged for continuing models.
- Release 20261106 was also edited **in place** since 2026-12-03: 5 models added (`muse-ember-1.1`, `gpt-6.3-astra`, `deepseek-v4.1-flash-1214`, `minimax-m4`, `qwen4-35b-a3b`), no row removed or edited. All files of all releases now carry Last-Modified 2026-12-16T20:40:51Z (redeploy).
- The 20261216 table has 31 models; 17 models in 20261106 are absent from it (claude-fable-5.1, gemini-3.8-flash, gemini-4-argon, gemma-4-31b, gpt-5.6-terra, gpt-6-astra, gpt-6.1-sol, gpt-6.2-astra, grok-4.6, inkling, kimi-k3, mistral-large-4, muse-spark-open, qwen3.8-27b, qwen3.8-max, smaug-nemotron-3.5-nvfp4, step-5-preview). Probe: `data/20261217` and `data/20261218` return 404 (`livebench/newer-release-probe.txt`) — no newer release.
- Overall: weighted mean per `categories.json` `_overall_weights` (Long Agentic 2, Coding 1.5, Design 1.5, rest 1), verified to reproduce the 2026-12-03 published Overalls (Fable 5.2 xhigh 84.88, GPT-6.2 Sol max 80.31, GPT-6.2 Astra max 84.87) exactly. Site metadata (bundle, data only): one run per model at top effort — `muse-ember-1.1` max, `gpt-6.3-astra` max, `deepseek-v4.1-flash-1214` max. `rows.json` carries per-category scores + Overall + extracted displayName/effort/version for every release.

Rebuild: `python3 research/2026-12-17-ember-1-1-admission/third-party/tools/capture_all.py livebench` then `python3 research/2026-12-17-ember-1-1-admission/third-party/tools/build_rows.py`.

## Bug Hunt Bench — HEAD 436b2f3 (2026-12-14), no O69 row

Method (brief + `docs/refresh-and-release.md`): `git clone https://github.com/phuryn/bug-hunt-bench` (shallow, to /tmp), `git ls-remote … HEAD refs/heads/main`, copy `data/benchmark.json`. HEAD and `main` are **`436b2f3ffeae4fbb6c38ceb06af9435549b703aa`** (2026-12-14T16:32:18+01:00, "DeepSeek V4.1 Flash 1214 in DeepSeek Harness, max 49.0, high 47.3, low 46.3…"). The clone's `data/benchmark.json` is **byte-identical** to the site copy at `https://bughunt.productcompass.pm/data/benchmark.json` (sha256 `70f4edc03596080b33c58dc024f5521f529be42b39c04972118d2c31a11fa4da`); the saved `benchmark.json` is that file. `meta.updated` is **2026-12-14**, 254 runs / 61 models (was 230 / 56 on 2026-12-03). `ls-remote.txt` in this folder holds the full `git ls-remote` output; `git-log-since-2026-12-03.txt` lists the 20 commits since the last capture.

**O69: no row is dated on or after 2026-12-17** (newest 2026-12-14). The board is clear to pin at `436b2f3`; E4 still checks this at build time (O69).

Rebuild: clone + `cmp` as above; parse is `build_rows.py` (rows.json = `runs` verbatim + meta).

## VulcanBench Frontier v4 (archived) — Ember 1.1 five columns confirmed

Method (as 2026-12-08): board CSV from the repo at immutable HEAD (`assets/data/swe-v4-board.csv` at `0227db0a…`), page HTML from the repo and live (`https://vulcanbench.com/leaderboard.html`, byte-identical), repo `git ls-remote` (`vulcan/ls-remote.txt`; HEAD/main `0227db0af5a7e0703b45327cd3ffa4290d424ad9`, was `d507bb1` on 2026-12-08). The page's "Download the board (CSV)" distribution URL (`https://vulcanbench.com/assets/data/swe-v4-board.csv`) serves the same board; the repo copy at HEAD is the pinned artifact saved here.

Page text: "Updated **2026-12-15** · 23 tasks · 23 models · 106 model×effort columns · 2399 runs" and "Archived 2026-12-05 when the Frontier v5 board launched; Frontier v4 runs only on request… **Amazon Ergo and Muse Ember 1.1, run on request, were added on 2026-12-09 and 2026-12-15**."

**Muse Ember 1.1 confirmed: five effort columns** (low, medium, high, extra-high, max; Muse Code; report `benchmarks/swe-v4-muse-ember11-v336.html`) — values in `new-rows.md`. Exactly 6 new columns vs 2026-12-08 (Amazon Ergo default + Ember 1.1 ×5); nothing removed or re-scored. No GPT-6.3 Astra or DeepSeek 1214 (version-named) row.

## Argo-Bench v1.4.3 (TextQL)

Method (as 2026-12-08): plain HTTPS `https://argo-bench.com/`; save the index and the data chunk it references. The site has been rebuilt: the data chunk is now **`ClNXxhj3.js`** (was `4AJZGNwu.js`); all 21 chunks referenced by the new index were saved (`argo/*.js`), and only the data chunk (JSON.parse literal) was parsed. Version string in the chunk is still `v1.4.3`; board data time `je = 2026-12-14T19:58:23+00:00` (was 2026-11-20). Source path in chunk: `reports/final-run-2026-09-25/export-preprint-28/final_results.json` (a path, not a URL; as before, not fetched).

Parsed with `tools/extract_argo_rows.py` (copied from the 2026-12-08 capture, adapted to take the board dir): **27 models, 90 rows** (was 24 / 82). Exactly 8 new rungs (Muse Ember 1.1 ×4, GPT-6.3 Astra ×4); every prior rung's score/solved/cost is unchanged. No DeepSeek 1214 row. No max-effort rung exists on this board (low–extra-high only), as before.

## AI Coding Daily

Method (as 2026-12-03, stdlib port in `tools/capture_aicd_stdlib.py` — `requests` is not installed on this Mac, so the 2026-12-03 `capture_aicd.py` was ported to `urllib`): GET `/leaderboard`, replay the page's own Livewire update with `hiddenOlderModelIds=[]`, save page + Livewire response + all-rows render, parse with the copied `tools/parse_aicd.py` (verified to reproduce the 2026-12-03 parsed file byte-for-byte from its saved HTML). Cookies never written to disk (`set-cookie` redacted).

Board: **"Last update: December 15th, 2026 (Added Deepseek-v4.1-Flash-1214)"**; 75 rows in both the default and all-rows renders (they coincide today). Columns (thead verified): Total (max 100) = Laravel (10) + React-TS (10) + Bug Finding (20) + Python (20) + Improve-Speed (**20** — was max 10 on 2026-12-03) + Edge-case (max 20), plus the consistency Penalty. Verified on all 75 rows: `total = sum(six project scores) + penalty` (penalty ≤ 0) holds exactly. Note the six headed maxima sum to 100 before the penalty, whereas on 2026-12-03 they summed to 90 (Improve-Speed max 10) — E2b must re-derive the O228 leaf (90-point leaf incl. Improve-Speed) against the new maxima; this capture does not decide it. New/gone rows vs 2026-12-03 are listed in `new-rows.md`.

## tbench.ai Terminal-Bench 4.x — BLOCKED: needs the built-in browser

**This board was NOT captured by the rendered method, and the plain-HTTPS files saved here are not a capture.** `scripts/scrape-tb4.js` and `research/2026-12-03-recapture/third-party/tools/capture_tbench.js` both work by launching headless Chromium via Playwright (`chromium.launch`) and reading the rendered DOM. The owner's rule allows only the Claude app's built-in browser on this Mac, so per the brief this board is **stopped and reported** for the Remote Control session to read in the built-in browser (same logic/output shape as `capture_tbench.js`: rendered text, rows, links, tabs, inline scripts, screenshot).

Evidence saved by plain HTTPS (for the Remote Control session's cross-check, not a substitute): `tbench/index-v41.html` / `index-v40.html` + headers (read 2026-12-17T04:28:05Z). The SSR HTML is a skeleton table, but the Next.js flight payload in the inline scripts embeds the full leaderboard JSON, which `tools/build_rows.py` extracts to `tbench/rows-v41.json` (73 rows, leaderboard updated 2026-12-16T20:17:25Z): GPT-6.3 Astra max 68.18, DeepSeek V4.1 Flash 1214 max 56.97, Muse Ember 1.1 xhigh 47.27. Two cautions: (1) `?version=4.0` serves the same 4.1 payload today — the version switch is client-side, so `rows-v40.json` must not be used as a 4.0 read; (2) a hand-rolled RSC request returned HTTP 500, so no RSC shortcut was relied on. The Remote Control built-in-browser read supersedes `rows-v41.json`.

## What E2b / E4 must decide (not decided here)

1. LiveBench pin: stay on 20261106 (O211) or move to 20261216? Coding/Design changed meaning; 17 models left the new table (incl. GPT-6.2 Astra). Either way the Ember 1.1 / GPT-6.3 / DeepSeek 1214 rows exist in both.
2. tbench.ai rendered capture in the built-in browser (above).
3. AI Coding Daily leaf maxima (Improve-Speed now headed max 20): confirm the O228 90-point leaf arithmetic at E2b.
4. Bug Hunt pin at `436b2f3` (O69 clear on this capture; re-check at build).
