# Third-party boards re-read for the v3.14.0 refresh (2026-12-27)

Executor capture for the v3.14.0 refresh cutoff, following the 2026-12-17 template
(`research/2026-12-17-ember-1-1-admission/third-party/`) exactly: same boards, same plain-HTTPS /
git methods, same raw-capture + `rows.json` shapes, scripts adapted only for paths, dates and
discovered values (see `tools/`). Every non-AA board a ranking uses was re-read in full, except
tbench.ai's rendered capture, which was **not attempted** (it needs a rendered browser; see
§tbench.ai). No cohort-coverage or missing-leaf decision is made here. New-model rows and every
row added since the 2026-12-17 capture are listed in `new-rows.md`.

All reads were taken 2026-12-26 between 23:21Z and 23:22Z (per-board `readAt.txt` / `capture.json`;
the capture folder is dated 2026-12-27 local). Source last-update dates are all on or before
2026-12-26. Web content was treated as data, never executed; downloads were read with
`python3 -I`. Scripts in `tools/` are the capture/parse logic; rebuild commands are given per board.

## Summary

| Board | Read at (UTC) | Source's own last update | Raw capture | Parsed rows |
|---|---|---|---|---|
| LiveBench 2.0 | 2026-12-26T23:21:45Z | Release **20261216 dated 2026-12-16** (site bundle `main.0fbe8384.js`, Last-Modified 2026-12-22T20:53 on every file) | `livebench/` (index, bundle, table/categories/cost/notes/breakdown/llm_time/weights for 20261014, 20261025, 20261106, 20261216 + headers) | `livebench/rows.json` (per-release, weighted Overall; 20261216: **37 rows**, was 31) |
| Bug Hunt Bench | site 2026-12-26T23:21:47Z; clone verify 23:22:29Z | `meta.updated` **2026-12-25**; HEAD `f74fd0b` 2026-12-25 | `bughunt/benchmark.json`, `ls-remote.txt`, `git-log-since-2026-12-17.txt` | `bughunt/rows.json` (278 runs, was 254) |
| VulcanBench Frontier v4 board, archived 2026-12-05 | 2026-12-26T23:21:50Z | Page: **Updated 2026-12-15** (Frontier v4 board, archived 2026-12-05; at the 2026-12-26 capture the v4 page showed no archive notice; unchanged) | `vulcan/swe-v4-board.csv`, `leaderboard.html` (= live page, byte-identical), `leaderboard-v5.html` (404 at new HEAD — see below), `ls-remote.txt` | `vulcan/rows.json` (106 rows — CSV byte-identical to 2026-12-17) |
| Argo-Bench v1.4.3 (TextQL) | 2026-12-26T23:22:10Z | Board data time **2026-12-22T12:02:23Z** (chunk `B622PqOf.js`, was `ClNXxhj3.js`) | `argo/index.html` + all 21 referenced chunks (data chunk `B622PqOf.js`) | `argo/rows.json` (29 models, 98 rows; was 27 / 90) |
| AI Coding Daily | page 2026-12-26T23:22:16Z; Livewire 23:22:18Z | "**Last update: December 26th, 2026**"; newest tested 2026-12-24 | `aicd/leaderboard.html`, `leaderboard-allrows.html`, `livewire-update-response.json` | `aicd/leaderboard-allrows-parsed.json` (87 rows, was 75) + `leaderboard-parsed.json` (80 rows) |
| tbench.ai Terminal-Bench 4.1 | 2026-12-26T23:24:00Z | board updated 2026-12-22T16:34:04Z | `tbench/` (HTML, headers, rendered rows) | `tbench/rows-v41.json` — 76 rows (63 rendered) |

Hashes: every board's `capture.json` records URL, status, fetch instant, byte count and SHA-256 per
file. `capture-manifest.json` at this folder's root is the raw `capture_all.py` output (AICD is in
`aicd/capture.json`). Per-board `readAt.txt` files hold the UTC read instant (Bughunt also has
`ls-remote.readAt.txt` + `clone.readAt.txt`; AICD has `leaderboard.readAt.txt` + `livewire.readAt.txt`).

## LiveBench 2.0 — no new release; release 20261216 edited in place (6 models added)

Method (as 2026-12-17): plain HTTPS from `https://livebench.ai/`; the bundle is now
`main.0fbe8384.js` (was `main.66801f8e.js`) and still lists releases
`["20261014","20261025","20261106","20261216"]`. Release 20261216 (16 December 2026) remains the
newest; all files of all releases were redeployed with Last-Modified 2026-12-22T20:53Z. Probe:
`data/20261217` and `data/20261218` return 404 (`livebench/newer-release-probe.txt`) — no newer release.

- **Release 20261216 was edited in place since 2026-12-17: 6 models added**
  (`claude-opus-5.6`, `claude-sonnet-5.6`, `gemini-helium`, `mistral-5-flash`, `mistral-5-nano`,
  `muse-glimmer-1.5`); no row removed or edited. Releases 20261014 / 20261025 / 20261106 are
  unchanged (every model's category scores identical to the 2026-12-17 capture).
- `notes-20261216.json` gained one entry: Claude Opus 5.6 / Sonnet 5.6 run with Anthropic's
  server-side refusal fallback (a declined step is retried on an earlier model); it served steps
  in 2 tasks for each model.
- Overall: weighted mean per `categories.json` `_overall_weights` (Long Agentic 2, Coding 1.5,
  Design 1.5, rest 1), as in the template. Site metadata (bundle, data only): one run per model at
  top effort — `claude-opus-5.6` max, `claude-sonnet-5.6` max, `muse-ember-1.1` max,
  `gpt-6.3-astra` max. `rows.json` carries per-category scores + Overall + extracted
  displayName/effort/version for every release.
- Caution for any pin decision: 17 models present in 20261106 are absent from 20261216 (listed in
  the template README; unchanged this capture). The pin question from 2026-12-17 is not decided here.

Rebuild: `python3 -I research/2026-12-27-refresh/third-party/tools/capture_all.py livebench` then
`python3 -I research/2026-12-27-refresh/third-party/tools/build_rows.py`.

## Bug Hunt Bench — HEAD f74fd0b (2026-12-25), 24 new runs

Method (brief + template): `git clone https://github.com/phuryn/bug-hunt-bench` (shallow, to /tmp),
`git ls-remote … HEAD refs/heads/main`, copy `data/benchmark.json`. HEAD and `main` are
**`f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb`** (2026-12-25T03:10:44+01:00, "Mistral 5 Nano in
Mistral Vibe CLI 3.2.9 at max, high and low…"). The clone's `data/benchmark.json` is
**byte-identical** to the site copy at `https://bughunt.productcompass.pm/data/benchmark.json`
(sha256 `6fc230c41349d4dfed4f5e9e8e5572461bee071ca7a1b30f`); the saved `benchmark.json` is that file.
`meta.updated` is **2026-12-25**, 278 runs / 70 models (was 254 / 61 on 2026-12-17).
`ls-remote.txt` in this folder holds the full `git ls-remote` output; `git-log-since-2026-12-17.txt`
lists the commits since the last capture (shallow depth 50).

**24 new run ids vs 2026-12-17, 0 removed, no same-id `fixed` value changed.** The new rows are the
Opus 5.6 ×5 and Sonnet 5.6 ×5 rows (see `new-rows.md`), Gemini Helium ×4 (2026-12-20), Mistral 5
Flash ×3 and Mistral 5 Nano ×3 (2026-12-24/25), Muse Glimmer 1.0 / 1.5 4-bit (2026-12-21) and
Qwen4-35B-A3B ×2 (2026-12-21). `harnessComparisonRuns` grew 14 → 23 (Mistral 5 Flash/Nano
comparisons); no comparison removed.

Rebuild: clone + `cmp` as above; parse is `build_rows.py` (rows.json = `runs` verbatim + meta).

## VulcanBench Frontier v4 board, archived 2026-12-05 — board unchanged; repo HEAD moved

Method (as 2026-12-17): board CSV from the repo at immutable HEAD (`assets/data/swe-v4-board.csv`
at `9dcdd8e6…`, was `0227db0a…`), page HTML from the repo and live
(`https://vulcanbench.com/leaderboard.html`, byte-identical), repo `git ls-remote`
(`vulcan/ls-remote.txt`). The CSV at the new HEAD is **byte-identical** to the 2026-12-17 capture
(sha256 `94d9c9b0929b8c30d48722a921badd9e2d90856d608abec5992c4349f3695611`): **106 rows, no column
added, removed or re-scored** (per-row diff is empty). Page still reads "Updated **2026-12-15** ·
23 tasks · 23 models · 106 model×effort columns · 2399 runs".

Two capture notes: (1) the repo copy of `leaderboard.html` changed bytes since 2026-12-17 but the
live page matches it exactly and still shows the same Updated/counts text — the board itself is
unchanged; (2) `leaderboard-v5.html` at the new HEAD returns **404** (14-byte body saved in
`vulcan/leaderboard-v5.html` with headers) — the file was moved/removed in the repo; it is not
needed for the v4 board. No Opus 5.6 / Sonnet 5.6 row exists on this board; the Muse Ember 1.1
five columns are unchanged (values in `new-rows.md` for completeness, marked UNCHANGED).

## Argo-Bench v1.4.3 (TextQL) — Opus 5.6 and Sonnet 5.6 added

Method (as 2026-12-17): plain HTTPS `https://argo-bench.com/`; save the index and the chunks it
references. The site was rebuilt again: the data chunk is now **`B622PqOf.js`** (was `ClNXxhj3.js`);
all 21 chunks referenced by the new index were saved (`argo/*.js`), and only the data chunk
(JSON.parse literal) was parsed. Version string in the chunk is still `v1.4.3`; board data time
`2026-12-22T12:02:23+00:00` (was 2026-12-14). Source path in chunk:
`reports/final-run-2026-09-25/export-preprint-29/final_results.json` (a path, not a URL; as before,
not fetched).

Parsed with `tools/extract_argo_rows.py` (template copy, adapted to take the board dir and to find
the data chunk by content): **29 models, 98 rows** (was 27 / 90). Exactly 8 new rungs (Claude
Opus 5.6 ×4, Claude Sonnet 5.6 ×4); every prior rung's score/solved/cost is unchanged. No max-effort
rung exists on this board (low–extra-high only), as before.

## AI Coding Daily — board re-scored; project columns reordered

Method (as 2026-12-17, stdlib port in `tools/capture_aicd_stdlib.py`): GET `/leaderboard`, replay
the page's own Livewire update with `hiddenOlderModelIds=[]`, save page + Livewire response +
all-rows render, parse with `tools/parse_aicd.py`. Cookies never written to disk (`set-cookie`
redacted).

Board: **"Last update: December 26th, 2026"**; 87 rows in the all-rows render (80 in the default
page render), was 75/75. **Two things changed vs 2026-12-17 that any consumer must handle:**

1. **Project columns reordered in the `<thead>`:** now Laravel (max 10) + React-TS (10) + **Python
   (20)** + **Improve-Speed (20)** + **Bug Fixing (20)** + Edge-case (max 20), plus the consistency
   Penalty (was Laravel, React-TS, Bug Finding, Python, Improve-Speed, Edge-case). `parse_aicd.py`
   therefore takes `--layout 2026-12-27` for this capture (field names unchanged; without the flag
   it keeps the template's 2026-12-17 order). Verified on all 87 rows: `total = sum(six project
   scores) + penalty` (penalty ≤ 0) holds exactly under the new order.
2. **Every continuing row's scores changed** (the board re-scored/re-tested between captures; e.g.
   Muse Ember 1.1 (Max) 80.84 → 83.04 with the same Laravel/React/Edge cells but Improve-Speed
   13.8 → 19.24 — read `rawCells` when diffing across the reorder). 14 (model,harness) keys are new
   and 2 left the board (see `new-rows.md`). This capture does not re-derive any leaf arithmetic.

## tbench.ai Terminal-Bench 4.1 — captured by the Orchestrator

Read 2026-12-26T23:24:00Z. Plain-HTTPS HTML (`index-v41.html`, 222,700 bytes, sha256 in `tbench/capture.json`)
parsed from its flight payload by `tools/parse_tbench.py` into `tbench/rows-v41.json`: 76 rows (every effort),
leaderboard `947c0b13`, last updated **2026-12-22T16:34:04Z**. Cross-checked against the built-in-browser
rendered table at 23:20:35Z (63 rows, each model's best effort, saved as `tbench/rendered-v41-rows.txt`):
all 63 rendered rates match the payload to one decimal. The `/terminal-bench/4.0` URL serves the same 4.1
board (same leaderboard id), so no 4.0 rows file is kept. New since 2026-12-17: Opus 5.6 (max) 70.3,
Sonnet 5.6 (max) 69.4, Gemini Helium (xhigh) 60.6. The board update postdates the 2026-12-17 cutoff, so under
O60 it stands only with a cutoff on or after 2026-12-23 (the refresh moves the cutoff, O243).

## What the release build must decide (not decided here)

1. LiveBench pin: stay on 20261106 or move to 20261216 (the 2026-12-17 question, still open);
   20261216 now also carries Opus 5.6 / Sonnet 5.6. Coding/Design changed meaning in 20261216.
2. tbench.ai: captured (see above).
3. AI Coding Daily: re-derive any leaf against the reordered columns and the re-scored rows
   (Improve-Speed headed max 20 as before); diff via `rawCells`, not field-by-field.
4. Bug Hunt pin at `f74fd0b` (newest row 2026-12-25).
