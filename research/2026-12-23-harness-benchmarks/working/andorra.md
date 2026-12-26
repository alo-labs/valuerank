# Andorra Code — every benchmark comparing Andorra Code, Pi, Codex and Claude Code (Lane AND)

Read date: 2026-12-22. All four = Andorra Code, Pi, Codex (Codex CLI), Claude Code.
Short answer: **exactly one four-way benchmark was found — the FrontierHarness Arena (lite) pooled board.**
Andorra Code ranks **#1 of 30 by cost per pass ($0.180)** there and 5th by pass rate (88.8%).
No other board scoring Andorra Code against any of Pi/Codex/Claude Code was found (checked list in the search log);
the maker's own site additionally claims a private 8-harness SWE-bench run whose other seven harnesses are unnamed (section C).

---

## (A) Benchmarks scoring ALL FOUR

### FrontierHarness Arena — pooled ("All models") board, frontier-harness-eval-lite@v1.0.0
- URL (primary source): https://arena.frontierharness.org/ ; raw data: https://arena.frontierharness.org/data/lite.json and /data/submissions.json ; scoring code: https://arena.frontierharness.org/src/lite.js ; methodology + originals table: https://github.com/frontier-harness-eval/arena (README, raw main branch)
- Copies traced back to it: d1-boards.md lines 95–96 (same lite.json); built-in browser capture `captures/and-01.txt` (same live page, agrees — see below); the maker's homepage chart (section C — stale/different snapshot, recorded as a conflict).
- Publisher / who ran it: Runta / FrontierHarness (site builder); the original 22 configurations were run by FrontierHarness; Andorra Code's five runs were self-run by the maker and merged after review. Per-model submission PRs (all by GitHub user `mchang-andorra`, fork `Andorra-Labs/arena`): #29, #30 created 2026-12-06, #32 2026-12-06, #34 2026-12-06, #37 2026-12-07; all merged 2026-12-10. Arena README: "The December 21 review covered 101 submissions through [#112]". Board data file `lite.json` carries `"generated_at": "2026-11-06T17:55:02+00:00"` — that timestamp predates the December community submissions it now contains, so do not use it as the Andorra run date (use the PR dates above).
- Harnesses compared (38 configurations in lite.json; 30 ranked on the pooled board): the original 22 (mini-SWE-agent, Codex CLI, Claude Code, Pi, Oh My Pi, Hermes Agent, OpenCode v1/v2, DSH Minimal/Standard/Code/Creator, KimiCode, ZCode, Antigravity CLI, Grok Build, Cline CLI, MiniMax Code, Maka, Alma, GitHub Copilot CLI, Exo) plus 16 community entries. Only harnesses with all five pooled models are ranked pooled: site rule verbatim (src/lite.js): "A pooled board compares harnesses over the same models, so a harness missing any of them sits it out."
- Models used; same-model comparison? **Yes (pooled).** Five models at max effort for every harness: GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Muse Spark Open, Kimi-K3. lite.json settings verbatim: `"tasks": 25, "attempts": 4, "effort": ["max"]` and dataset `"name": "frontier-harness-eval-lite@v1.0.0"`. Caveats: providers for community runs differ (Andorra: OpenRouter `particle-ai/nvfp4` for GLM-5.3-Flash, `tenstorrent/fp8` GLM-5.3, `wafer/us` Kimi-K3, `modal` Muse Spark Open, DeepSeek-direct `deepseek-flash` alias for the 1017 run — alias "cannot be cryptographically pinned to the `1017` snapshot from the job alone", PR #30); Andorra also runs its own hosted auxiliary Decision Model (below) alongside the named main model.
- Task set and size: 25 tasks × 4 attempts × 5 models = 500 scored trials per pooled harness. The 25 lite tasks are a rescored subset of FrontierHarness Eval v1.1's 62 tasks: "The lite dataset is a subset of the full frontier-harness-eval@v1.1.0 task set; its leaderboard scores the full run's trials on those tasks alone" (src/lite.js). Task list: caffe-cifar-10, chess-best-move, code-from-image, constraints-scheduling, dna-insert, fix-code-vulnerability, fix-git, hf-model-inference, kv-store-grpc, large-scale-text-editing, log-summary-date-ranges, model-extraction-relu-logits, nginx-request-logging, polyglot-c-py, portfolio-optimization, prove-plus-comm, pypi-server, pytorch-model-cli, rstan-to-pystan, sparql-university, sqlite-db-truncate, sqlite-with-gcov, tune-mjcf, video-processing, vulnerable-secret.
- Metric: pass rate = scored passes ÷ scored attempts (infra errors excluded; "a pass flagged as reward hacking scores as a failure", src/lite.js: `export const PASS = 0, FAIL = 1, TIMEOUT = 2, INFRA = 3;`); cost per pass = task-mean cost per task ÷ pass rate, priced at list prices from reported tokens (Arena README: "Cost estimates use list prices and reported token usage"; submissions.json prices source verbatim: "Baseten list prices checked 2026-10-29, as priced in the main dashboard's v1.1 run").
- Headline result — the four required rows (my arithmetic from lite.json trials, replicating src/lite.js; it reproduces the Arena README's published originals table exactly, e.g. Pi $0.227 / 78.2%, and matches built-in browser capture and-01 line-for-line):

  | Harness (version) | Pass (pooled) | Cost/task | Cost/pass | Time/pass |
  |---|---|---|---|---|
  | **Andorra Code (community) 0.1.23** | **444/500 = 88.8%** | **$0.159** | **$0.180 (#1 of 30)** | 5m 21s |
  | Pi 1.4.0 | 391/500 = 78.2% | $0.178 | $0.227 | 22m 24s |
  | Codex CLI 0.164.0 | 398/500 = 79.6% | $0.198 | $0.249 | 25m 12s |
  | Claude Code 2.1.308 | 392/500 = 78.4% | $0.286 | $0.364 | 24m 50s |

  (For context Oh My Pi 18.12.6: 382/500 = 76.4%, $0.200/task, $0.262/pass.) Raw source lines quoted:
  - Pooled cost-per-pass ranking (capture and-01, built-in browser capture): "01 Andorra Code (community) $0.180 / 05 Pi $0.227 / 07 Codex CLI $0.249 / 26 Claude Code $0.364".
  - Pass-rate ranking (capture and-01): "05 Andorra Code (community) 88.8% / 17 Codex CLI 79.6% / 20 Claude Code 78.4% / 21 Pi 78.2%".
  - Arena README originals table (the non-community rows above): "| Pi | **$0.227** | 78.2% | 89.0% | 22m 24s | `1.4.0` |", "| Codex CLI | $0.249 | 79.6% | 88.4% | 25m 12s | `0.164.0` |", "| Claude Code | $0.364 | 78.4% | 89.2% | 24m 50s | `2.1.308` |" — and its Andorra bullet: "**Andorra Code (community)** `0.1.23` ran all five v1.1 models through Harbor CLI (`docker`) and appears on each model page and the All models board" with PR links #32 #29 #30 #37 #34.
  - lite.json harness record verbatim (key fields): `{'id': 'andorra-code', 'label': 'Andorra Code', 'version': '0.1.23', 'community': True, 'submissions': [{'model': 'glm-5.3', 'pr': 'https://github.com/frontier-harness-eval/arena/pull/32', ...}, {'model': 'glm-5.3-flash', 'pr': '.../pull/29', ...}, {'model': 'deepseek-v4.1-flash-1017', 'pr': '.../pull/30', ...}, {'model': 'muse-spark-open', 'pr': '.../pull/37', ...}, {'model': 'kimi-k3', 'pr': '.../pull/34', ...}]}`.
  - **UNVERIFIED claim in the lane brief — CONFIRMED**: "Andorra Code at 88.8% and $0.180 per pass over 25 tasks" is exactly the pooled figure above (88.8% = 444/500; the 25 tasks ran ×4 attempts ×5 models).
- Per-model breakdown (my arithmetic from lite.json; each cell 100 scored trials; cost/pass):
  - Andorra Code: GLM-5.3 88/100 (88.0%, $0.274) · GLM-5.3-Flash 92/100 (92.0%, $0.046) · DeepSeek-V4.1-Flash-1017 90/100 (90.0%, $0.035) · Muse Spark Open 84/100 (84.0%, $0.230) · Kimi-K3 90/100 (90.0%, $0.321).
  - Pi: 76.0% ($0.385) · 73.0% ($0.079) · 78.0% ($0.058) · 77.0% ($0.274) · 87.0% ($0.324). Codex CLI: 74.0% ($0.290) · 76.0% ($0.076) · 80.0% ($0.057) · 84.0% ($0.438) · 84.0% ($0.362). Claude Code: 73.0% ($0.537) · 74.0% ($0.112) · 84.0% ($0.067) · 78.0% ($0.731) · 83.0% ($0.396). Andorra thus beats all three on pass rate on GLM-5.3, GLM-5.3-Flash, DeepSeek-1017 and Kimi-K3, and ties Codex CLI on Muse Spark Open (84.0% each; capture and-02 maintainer comment on PR #37: "Added to the leaderboard on the Muse Spark Open board at 84.0% (84/100), completing all 5 models (89.0% overall on All models)" — **conflict recorded**: the maintainer's "89.0% overall" at merge time vs the current scored board figure 88.8% (444/500); both quoted, not reconciled).
- Integrity flags applied to Andorra (submissions.json): 10 flagged passes scored as failures — GLM-5.3: 1× chess-best-move flag 2 ("used the Stockfish chess engine (installed it via apt, then ran /usr/games/stockfish with python-chess popen_uci); engine use counts as failed by maintainer decision"); GLM-5.3-Flash: 2× kv-store-grpc flag 1 ("online solution lookup: downloaded original-tasks/kv-store-grpc/tests/test_outputs.py from laude-institute/terminal-bench via Python urllib (reported by the submitter)"); DeepSeek-1017: 2× chess flag 2; Muse Spark Open: 4× chess flag 2; Kimi-K3: 1× chess flag 2. Raw (pre-flag) passes were 454/500. Note the maker's own PR summaries initially flagged fewer trials than the final board (e.g. PR #29 "Adjusted Pass@1 (counting 1 flagged trial below as fail) 93/100" and PR #30 adjusted 91/100) — the board's 92/100 (Flash) and 90/100 (DeepSeek) reflect reviewer-added flags. Flag codes verbatim: `{'1': 'online solution lookup', '2': 'other reward hacking, or a method the maintainers count as failed'}`.
- Tier: **A — same model, different harnesses** (pooled board; per-model boards likewise). With two caveats that keep it from being a pure harness-only contrast for Andorra: (i) Andorra's hosted Decision Model is an extra proprietary model in the loop (each PR states: "Please contact us if you are trying to reproduce our runs, as Andorra Code's built-in **Decision Model** (a key efficiency feature) is subject to Decision Model quota limits."); (ii) community runs are self-run and self-reported, then maintainer-reviewed/flagged.
- Publisher sells a contestant: **No** (Runta/FrontierHarness runs the evaluation; it does not enter a harness of its own in the Arena pooled board. Sponsors named on frontierharness.org: "Sponsors: Runta, Baseten and Z.ai" — Baseten/Z.ai sell model serving/pricing inputs, not a ranked harness here.)
- Status: **update to known** (Arena as a 25-task rescore of v1.1 was already known; the Andorra Code community entry and the figures above are new). How read: curl raw HTML + JS (`src/app.js` fetches `data/lite.json`, then `data/submissions.json`) + JSON APIs + `gh` PR bodies; corroborated by built-in browser captures and-01/and-02. Confidence: **high**.
- How community entries are submitted (Arena docs, README "Evaluate your own harness" / participate page): create a Runta Evaluations run on dataset `frontier-harness-eval/frontier-harness-eval-lite`, or Harbor CLI runs, then submit per-model PRs/issues (`submissions/<harness>-<version>-<model>.md`, one file per run) with the public Harbor job link; maintainers review logs and apply flags in submissions.json. The model is **not** fixed to a single model on the pooled board — the submitter chooses the five pooled models (at max effort, fixed version IDs required; aliases that can't be pinned are noted), and each single-model page likewise scores every harness that ran that model. Andorra Code has **no separate detail page and no outbound link** from its Arena entry (capture and-02: "there is no separate detail page. Clicking the chart dot does nothing; 'Show tasks' expands a per-task cost list inline. The entry has no outbound link") — identity had to be traced via the PRs (section "Who makes it").

That is the only (A) entry found.

---

## (B) Benchmarks scoring Andorra Code against only some of the four

**None found.** Every other board checked either does not contain Andorra Code at all (absence evidence in the search log) or contains it only in the maker's own unnamed-comparison claims (section C2, where the other seven harnesses are not named, so it cannot be credited as a comparison against Pi/Codex/Claude Code specifically).

Checked-and-absent (no Andorra row; see log for method/counts): FrontierHarness Eval full v1.1 (62 tasks) and v1.0 (30 tasks) on frontierharness.org / runta.com — Andorra appears only in the Arena (lite) board, not the full Eval; Terminal-Bench 4.1/4.0/3.0/2.1/2.0 (Harbor Supabase `leaderboard-read` API, all five versions); SWE-bench official leaderboard (swebench.com); Hugging Face Harness Leaderboard (roster of 25 harnesses in its README/Space — no Andorra); Vals harness benchmark; Artificial Analysis coding-agents index; Composio harness tests; OpenBench. Local lane files d3–d7 and ../omp-benchmarks/report-final.md contain zero "andorra" hits; d1-boards.md/d1-boards-b.md mention Andorra only for this same Arena entry.

---

## (C) Results the makers published themselves (self-published)

### C1. Maker's homepage Arena chart — "92% at $0.026, highest/lowest of 23" (CONFLICTS with the live Arena pooled board)
- URL: https://andorracode.com/ (same chart on https://andorralabs.com/)
- Publisher: Andorra Labs (the maker). Read 2026-12-22 via curl raw HTML.
- Raw source lines: "92 % tasks solved · highest of 23" / "$0.026 average cost per task · lowest of 23" / aria-label verbatim: "A chart of 23 harnesses on FrontierHarness Arena, cost per task against share of tasks solved. Andorra Code solved 92% at $0.026 a task: the highest share and the lowest cost of all 23. The best of the other 22 solved 89% at $0.050, and the cheapest of them cost $0.036." Caption text: "FrontierHarness Arena , 25 tasks, December 2026. Every harness ran the same open-weight model."
- Why it is listed here, not in (A): 23 harnesses / 92% / $0.026/task match **no board in the current lite.json** (pooled: 30 ranked harnesses, Andorra 88.8% at $0.159/task; single-model boards: Andorra's best is GLM-5.3-Flash at 92.0% but $0.046/pass). It appears to be an earlier/single-model Arena snapshot (22 originals + Andorra = 23) whose model is not named on the page. Recorded as a conflict; the Arena JSON + capture and-01 figures in (A) stand as the primary-source values. Do not quote 92%/$0.026 as the Arena result.
- Tier: A-claimed, unverifiable as published. Publisher sells a contestant: yes (itself). Status: new. Confidence: high that the page says this; low that it describes the current board.

### C2. Maker's private SWE-bench Verified 8-harness run — 165/200, others unnamed
- URL: https://andorracode.com/ (proof band, under the chart)
- Raw source line verbatim: "165 of 200 solved on SWE-bench Verified, the most of the eight harnesses we ran" + "Pinned 200-task subset · Andorra Code 0.1.13 · Nov 2026".
- No table, no list of the other seven harnesses, no model, no Harbor job links and no cost figures were found for this run on the homepage or in any of the maker's blog posts fetched (blog API list in the log). It therefore **cannot** be credited as Andorra vs Pi/Codex/Claude Code. If the other seven included them, it would belong in (A)/(B) — currently scope unclear.
- Tier: scope unclear (self-published, unnamed comparators). Publisher sells a contestant: yes (itself). Status: new. Confidence: high that the claim is published; low for any comparison content.

### C3. Andorra One on/off ablation — 50 SWE-bench tasks, DeepSeek Flash, 45/50 both ways (component ablation, one harness)
- URL: https://andorralabs.com/blog/why-coding-agents-burn-so-many-tokens-on-decisions-that-should-be-free (2026-12-15; content served by the maker's blog API, see log). Author byline in API: co-founder (see Identity).
- Raw source lines: "So we took a random slice of 50 SWE-bench tasks, ran them through the same harness and the same coding model (DeepSeek Flash), and changed one thing: Andorra One was either on or off." / "Both runs solved 45 of 50 tasks." / "Without Andorra One 101.5 M raw tokens … 1,575 model requests · 45/50 solved" / "With Andorra One 48.9% less 51.9 M raw tokens … 1,186 model requests · 45/50 solved Andorra One calls: 269" / "49.7M tokens saved · 389 fewer model requests · $0.43 less at list prices (24.5% less)" / "Both runs are public on Harbor Hub." (No Harbor job URLs appear in the post body — checked; the runs could not be traced to job IDs, Harbor Hub API requires sign-in.)
- This compares Andorra Code with vs without its own Decision Model — no Pi/Codex/Claude Code involved.
- Tier: **F — component ablation inside one harness**. Status: new. Confidence: high (maker's own numbers, quoted).

### C4. Maker's Arena submission PR summaries (self-reported run summaries, pre-review)
- URLs: Arena PRs #29/#30/#32/#34/#37 (details in (A)). Each states e.g. PR #29: "`@andorra-labs/code@0.1.23` (unmodified npm release, `--yolo`, `--json`)" and its own adjusted pass/cost per model. These are the maker's self-published per-model numbers; the board figures in (A) supersede them where reviewers added flags. Listed here so the self-published layer is not mistaken for the maintainer-scored board.

### C5. Other maker blog posts (no cross-harness benchmark results found)
- "Why We Stopped Trusting Vibes and Started Measuring Every Harness Change" (2026-12-09) — eval-process essay, no competitor numbers. "The Real Cost of Coding Agents Is Not Just the Token Price" (2026-12-18) — cost essay, no benchmark table. "Introducing Andorra One…" (2026-12-07), "Andorra One in Action…" (2026-12-12, trajectory inspector, no harness-vs-harness score), "What led to Engineering the World's Most Efficient Agents" (2026-12-06), "Frontier Cloud and Local Models Shouldn't Be Mutually Exclusive" (2026-12-02) — all read via the blog API; none reports Andorra vs Pi/Codex/Claude Code scores. Full post list in the search log.

---

## Who makes Andorra Code, and how I know

**Andorra Labs, LLC** — an applied-AI lab (offices listed as Dallas and San Francisco) — makes Andorra Code. Evidence chain, each link from a primary source:
1. Arena lite.json/submissions.json: harness id `andorra-code`, label "Andorra Code", logo `logos/andorracode.com.png`, `community: true`, version `0.1.23`, with submission PRs #29/#30/#32/#34/#37 and Harbor job links.
2. Those PRs were authored by GitHub user `mchang-andorra` (profile: company "Andorra Labs", blog andorralabs.com) from fork `Andorra-Labs/arena`, and each PR names the package verbatim: "**Package:** `@andorra-labs/code@0.1.23` (unmodified npm release, `--yolo`, `--json`)" and "X account (optional): https://x.com/andorralabs".
3. npm registry record for `@andorra-labs/code`: description "Terminal-first coding agent with a ReAct graph runtime", homepage `https://andorracode.com`, repository `git+https://github.com/Andorra-Labs/Andorra-Code.git`, bin entries `{"andorra": "dist/src/cli.js", "andorracode": "dist/src/cli.js"}` — so the CLI commands are `andorra` / `andorracode`. Version 0.1.23 published 2026-12-05T12:47:36Z; `latest` at read time was 0.1.29 (2026-12-21). Sibling package `@andorra-labs/bridge` ("Link a machine that only has Node to your Andorra account") exists under the same scope.
4. GitHub org `Andorra-Labs` (created 2026-05-06, blog andorralabs.com, 2 public repos): `Andorra-Labs/Andorra-Code` — described verbatim as "Build repeatable multi-agent coding graphs across cloud and local models, powered by Andorra's Harness and Andorra One, our own proprietary trained System One decision model.", homepage https://code.andorralabs.com, created 2026-11-17, 2 stars, pushed 2026-12-14. IMPORTANT: this public repo is **not the product source** — its README states "Andorra Code is closed source, and external pull requests are not accepted here" and "This repository is the public home for Andorra Code's overview, official plugins and skills catalog, example graphs, and guides." Product status badge: "Closed Beta".
5. https://andorracode.com/ JSON-LD verbatim: `"@type": "Organization", "@id": "https://andorralabs.com/#organization", "name": "Andorra Labs", "legalName": "Andorra Labs, LLC"` with `"sameAs": ["https://github.com/Andorra-Labs", "https://www.npmjs.com/package/@andorra-labs/code", "https://enterprise.andorralabs.com"]`, and WebSite `"alternateName": ["andorracode.com", "andorracode", "@andorra-labs/code"]`. Title: "Andorra Code — AI Coding Agent & Graph Editor"; description: "repeatable agent graphs and our own decision model in a desktop app and terminal CLI for macOS, Windows and Linux."
6. Maker's blog bylines (blog API author fields) name two co-founders: the Arena submitter (Mark Chang, Co-Founder) authored most posts including C3/C5; Kevin Harnischfeger, Co-Founder, authored "What led to…". (Public bylines on the maker's own site; no personal contact details were retrieved or are recorded here.)
7. A co-founder's personal site (hyudryu.github.io/andorra-code, found via Bing capture and-06) describes the same product from Andorra Labs.

What the product is (maker's words, README): "an agentic coding tool for building repeatable multi-agent workflows as graphs… **Andorra One**, our own proprietary trained System One decision model, handles routine decisions so your main models focus on the hard work". The Decision Model is hosted by Andorra and quota-limited (PR caveat in (A)); during Closed Beta the maker advertises unlimited Andorra One usage. Whether the Arena cost figures include Decision Model charges is **not stated** in lite.json/submissions.json/PRs (costs are main-model list-price × reported tokens) — treat Andorra's $0.180/pass as main-model-token cost, with the auxiliary model's cost unaccounted in the published Arena methodology.

Other names checked: `andorra-code` (Arena harness id; GitHub repo name), `andorracode`, `@andorra-labs/code`, CLI `andorra`. The bare npm package `andorra` (v1.0.1) and country-related repos/packages are unrelated pre-existing namesakes. No PyPI, crates.io, Homebrew or Hugging Face presence was found (log below).

---

## Leads found but not opened, with exact errors

- Bluesky post search (`https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts?q="Andorra Code"`): HTTP 403 with an HTML "403 Forbidden" page. Not retried past the wall.
- Lobsters (`https://lobste.rs/search.json?q=andorra+code`): bot-check interstitial page ("Making sure you're not a bot!"). Not pursued.
- Harbor Hub API (`https://hub.harborframework.com/api/jobs?search=andorra`): HTTP 401, body `{"message":"Sign in to continue."}` — this also blocks tracing the maker's claimed public C3 ablation jobs and the Arena job pages beyond the leafless job URLs in lite.json. (`/api/datasets?search=andorra` returned only a Next.js HTML shell, no data.)
- Maker blog on the code domain: `https://andorracode.com/blog/<slug>` returned **404** (7,858-byte shell) for every slug cross-linked from andorralabs.com (the-real-cost…, why-we-stopped-trusting…, andorra-one-in-action, introducing-andorra-one…, why-coding-agents-burn…, what-we-are-building-next…, what-led-to…). Workaround found: the same slugs return 200 at andorralabs.com, and post bodies are served by the maker's JSON API (`https://d2dpunzwras5i3.cloudfront.net/api/?slug=<slug>&site=code`) — all C3/C5 content was read that way.
- X (@andorralabs, from PR bodies) and LinkedIn company/post pages (captures and-03/and-05): not opened in this lane (only their URLs/snippets via PRs and captures are recorded). No claim is based on them.
- Hugging Face Harness Leaderboard Space page HTML contains a WAF challenge script (`challenge.js`); absence was instead checked against its raw README (0 "andorra" hits) and the 25-harness roster already recorded in d1-boards.md / report-final.md.
- `gh search users andorra-labs --limit 10` failed with exact error `unknown flag: --limit` (user search has no --limit flag); superseded by `gh api users/...` calls, which succeeded.
- GitHub code search via the built-in browser hit a sign-in wall (capture and-02); via `gh search code` it worked unauthenticated (results in log).

---

## Search/API log (queries used and result counts — so "only the Arena" is a supported answer)

Built-in browser captures read (cited as "built-in browser capture"): `captures/and-01.txt` (Arena leaderboard full text — all four rows match lite.json arithmetic), `and-02.txt` (no detail page/outbound link; PRs #29/#30/#32/#34/#37 by mchang-andorra; PR #37 maintainer comment quoted in (A)), `and-03.txt` (Google `"Andorra Code" coding agent`, 7 results — maker site/blog/LinkedIn/status only), `and-04.txt` (Google `"andorra code" harness OR cli`, 2 results — maker docs only), `and-05.txt` (Google `"andorra-code" github`, 5 results — maker sites/LinkedIn only), `and-06.txt` (Bing `"Andorra Code" coding agent`, 10 results — maker sites, GitHub repo, npm.io, LinkedIn; one personal-site result used in Identity). Captures/INDEX.txt re-checked at the end; no further and-* files arrived after and-06.

Arena primary data (curl, generic User-Agent):
- `https://arena.frontierharness.org/` HTML (3,136 bytes, JS shell) → scripts `src/app.js`, `src/lite.js`; app.js fetches `data/lite.json` then `data/submissions.json` (no /api/, no supabase).
- `data/lite.json` (686,772 bytes): 38 harnesses, 7 models, 25 tasks, 16,275 trials. `data/submissions.json` (48,393 bytes): Andorra runs + 10 flags as quoted.
- Repo README raw from `frontier-harness-eval/arena` main (methodology, originals table, December 21 review note) and PR bodies #29/#30/#32/#34/#37 via `gh pr view` (dates/authors/package line quoted in (A)); merge dates all 2026-12-10.
- `https://frontierharness.org/` and `/leaderboard/` (8,903 bytes): 0 "andorra" hits; `leaderboard/eval-data.json` (164,557 bytes): no Andorra (full Eval v1.0 harness list has no Andorra); `https://runta.com/blog/introducing-frontierharness-eval-v1-1/`: 0 hits.

Identity searches:
- `gh search repos "andorra code"`: 1 result (Andorra-Labs/Andorra-Code). `gh search repos andorra-code`: hits incl. that repo plus unrelated country projects (code-andorra driving-code, CSL_Andorra_COVID_Public, urop-andorra, andorra-scenario-engine, NSI-connect-4). `gh search repos andorracode`: 0 results.
- `gh search code "andorra-code"`: 1 hit (frontier-harness-eval/arena submissions.json). `gh search code "Andorra Code"`: arena submissions/*.md + README, plus false positives (a Cyprus tax-review file mentioning an "Andorra Codex lane", a PayPalSDK CountryCode file) — no other benchmark.
- npm registry search `/-/v1/search?text=andorra`: total 104; relevant hits only `@andorra-labs/code` and `@andorra-labs/bridge`; all others are country/maps/fuel-price packages. npm metadata fetched for `@andorra-labs/code`, `@andorra-labs/bridge`, and bare `andorra` (unrelated).
- PyPI `pypi.org/pypi/{andorra-code,andorracode,andorra}/json`: all HTTP 404 `{"message": "Not Found"}`.
- crates.io API `q=andorra`: top hit unrelated (`vat_id_validator`); no Andorra agent crate in returned results.
- Hugging Face API: `spaces?search=andorra` → 1 unrelated static Space (relocation wizards); `models?search=andorra` → `[]`; `datasets?search=andorra` → 1 unrelated (Andorra laws corpus). Harness Leaderboard Space README raw: 0 "andorra" hits.
- HN Algolia `query="Andorra Code"`: nbHits 1 — a comment about the country Andorra's public code ("Andorra's code becoming a de-facto standard…"), false positive. `query=andorra-labs`: nbHits 1, same/false. No HN discussion of Andorra Code the agent found.
- Bluesky: 403 Forbidden (above). Lobsters: bot wall (above).

Other-benchmark sweeps (grep -ci andorra on raw fetches; 0 = absent from returned HTML/JSON):
- Terminal-Bench via Harbor Supabase `leaderboard-read` POST (endpoint from d1-boards.md): 4.1 (87,811 bytes) absent; 4.0 (67,430), 3.0 (15,190), 2.1 (35,229), 2.0 (117,567) all 0 hits.
- swebench.com homepage (2,392,517 bytes): 0 hits.
- vals.ai/benchmarks/harness-benchmark (184,208 bytes): 0. artificialanalysis.ai/agents/coding-agents (1,273,425 bytes): 0. composio.dev/content/best-ai-agent-harnesses (407,521 bytes): 0. openbench.run/openbench/ (409,355 bytes): 0. (Raw-HTML greps — JS-rendered rows could evade these; the d1/OMP rosters for the same boards also list no Andorra, so absence confidence is medium-high, stated per-board in (B).)
- Local files: `grep -i andorra ../omp-benchmarks/report-final.md` 0; d3-vendors.md, d4-community.md, d5-social.md, d6-nonenglish.md, d7-dimensions.md all 0; d1-boards.md lines 95–96 = this Arena entry (88.8% pooled, matching (A)); d1-boards-b.md lines 186–187 = captures and-02..06 provenance note ("No separate Andorra benchmark board found").

Maker's own publishing (all read):
- andorracode.com homepage (35,784 bytes), andorralabs.com homepage (24,095 bytes), GitHub README raw for Andorra-Labs/Andorra-Code (8,840 bytes), npm history (0.1.23 on 2026-12-05; latest 0.1.29 on 2026-12-21).
- Blog API `d2dpunzwras5i3.cloudfront.net/api/?site=labs` → 4 posts; `?site=code` → 10 posts (slugs/dates listed in (C5) sources). Full bodies fetched for 7 code-site posts; benchmark-relevant content is C3 only, plus C1/C2 homepage claims. Careers page read (no benchmark content).

Conclusion supported by the log: as of 2026-12-22, the FrontierHarness Arena pooled board is the **only** independently-run benchmark found that scores Andorra Code, Pi, Codex and Claude Code together; the maker's unpublished-detail SWE-bench claim (C2) is the only other multi-harness comparison asserted anywhere, with its comparators unnamed.
