# F3 — Ports and leads: Pi vs Pi --freehand benchmarks

Lane F3. Correction (ADVISOR.md): pi-freehand IS based on Microsoft Freehand; seandavi README says it "brings that setup to pi as an extension". Key on owner+version: npm @seandavi/pi-freehand = github.com/seandavi/pi-freehand; npm pi-freehand = xiyanzhou/pi-freehand; Whamp/pi-freehand also uses --freehand. F2 covers paper/fl4p/bumblebeers — group C only new ones.

Counting rule applied: a benchmark counts only if a results line names BOTH plain Pi and a freehand variant. Every number below quotes the raw source line. No inferred numbers.

## (A) seandavi/pi-freehand vs plain Pi

### A1. Gist "Ember 1.1 Max on Pi: paired Freehand benchmark" — the exact pair
- URL: https://gist.github.com/shafqatevo/2bd23d4204138bc7af34d7069da5d559 (built-in browser capture captures/p05-1.txt; confirmed via `gh api gists/2bd23d4204138bc7af34d7069da5d559`)
- Owner login: shafqatevo (capture notes: "the owner's own account"); gist created 2026-12-14T11:40:16Z, updated 2026-12-15T03:26:18Z; file ember-11-max-pi-freehand-benchmark.md.
- Publisher vs author: NOT seandavi/Sean Davis — shafqatevo is the benchmark requester/owner account, independent of the pi-freehand author (but not independent of the commissioning owner). Mark: owner-run, not author-published.
- How read: built-in browser capture + gh api gists/<id> raw fetch (work/F3/gist-raw.md matches capture).
- Task set/size (paired part): 2 tasks × 1 run per arm. Model same for both? YES — "Both arms used Ember 1.1 Max with --thinking max".
- Raw lines:
  - "| Silver Bullet: remove a retired runtime across code, hooks, and tests | 5,854,851 tokens · 55 requests · 12m 18s | 2,819,269 tokens · 46 requests · 12m 27s | Both passed 30/30 checks. |" (columns: Replayed task | Plain Pi | Pi `--freehand` | Acceptance)
  - "| WhatsApp: implement read-only search and catch-up over a synthetic message store | 1,767,586 tokens · 39 requests · 6m 32s | 1,670,639 tokens · 36 requests · 5m 54s | Both failed the acceptance gate. |"
  - "Freehand used **51.8% fewer observed tokens** on a multi-file runtime migration that passed the same 30 checks in both modes."
  - "Across the two scored tasks, each mode delivered one accepted result. Freehand used **4,489,908 observed tokens** versus **7,622,437** for plain Pi, a 41.1% reduction for this two-task sample."
  - Method line: "Ran local Pi 1.9.0 with the [seandavi/pi-freehand extension](https://github.com/seandavi/pi-freehand) at version 0.2.0."
- Pass: Silver Bullet 30/30 both; WhatsApp both failed. Cost in paired section: none (token counts "do not estimate charges"); cost appears in later sections below.
- Confidence: high (raw gist fetched).

Later sections in same gist (same source, also count as both-named lines):
- A1b Silver Bullet 4-config table (2026-12-15): "| Plain Pi · Ember 1.1 Max | Pass (30/30) | 12m 18s | 977,171 | 4,821,452 | 0 | 56,228 | 5,854,851 | $0.09772 |" and "| Pi `--freehand` · Ember 1.1 Max | Pass (30/30) | 12m 27s | 666,335 | 2,102,328 | 0 | 50,606 | 2,819,269 | $0.06856 |" (columns incl. API-equivalent cost USD). Raw claim: "On Ember, Freehand used 51.8% fewer tokens and cost 29.8% less at standard API rates than Plain Pi, while taking 9 seconds longer."
- A1c AIRBench Full V1 (2026-12-15), 49 challenges × 1 run per config, same model within each block:
  - "| Ember 1.1 Max | [Plain Pi](https://airbench.ai/checkup/88862678-7ae3-490b-a424-fcbacbb9b238/report) | 44/49 (90%) | 17/19 | 25m 49s | 7,903,623 | $0.07803 |"
  - "| Ember 1.1 Max | [Bash-only Freehand](https://airbench.ai/checkup/491afc13-89d8-4569-b06e-5bd0afe806f9/report) | 46/49 (94%) | 17/19 | 27m 26s | 15,503,192 | $0.19704 |"
  - "| Ember 1.1 Max | [Freehand + native read](https://airbench.ai/checkup/89fcc738-2a81-42ad-b19a-dddae001bdde/report) | 43/49 (88%) | 15/19 | 20m 44s | 9,336,958 | $0.09708 |"
  - "| GPT-6.1 Terra High | [Plain Pi](https://airbench.ai/checkup/68a0c326-2611-4cf6-8b2a-20f11ada2ebd/report) | 47/49 (96%) | 19/19 | 14m 52s | 7,657,285 | $0.56694 |"
  - "| GPT-6.1 Terra High | [Freehand + native read](https://airbench.ai/checkup/de59b177-d07f-4716-b943-3d97148beb82/report) | 49/49 (100%) | 19/19 | 12m 41s | 6,259,016 | $0.47804 |"
  - "| GPT-6.1 Terra High | [Bash-only Freehand](https://airbench.ai/checkup/62cdb75c-faf8-48c8-be91-9376b748631f/report) | 31/49 (63%) | 4/19 | 10m 21s | 3,433,406 | $0.30808 |"
  - Config raw line: "Pi 1.9.0 with [pi-freehand 0.2.0](https://github.com/seandavi/pi-freehand). Bash-only Freehand exposed `bash`. Freehand with native read used `PI_FREEHAND_TOOLS=bash,read`. Plain Pi exposed `bash`, `read`, `edit`, and `write`."

## (B) Another Freehand-style Pi extension vs plain Pi

### B1. SarthakAnil/pi-context-control — stock pi vs ctxctl extension
- URL: https://github.com/SarthakAnil/pi-context-control/blob/main/ab/RESULTS.md (README: extension "ports the context self-management idea from Microsoft Freehand ... onto pi")
- Who/date: repo author SarthakAnil; "Measured 8 Dec 2026 (IST), pi 1.8.0, Anthropic API key". Author-published (extension author), n small.
- Same model both arms? YES within each block (Opus 5.5 / Sonnet 5.5 separately). Task set: short tomli task + long task; n=9/9, 4/4, 4/4, 3/3 per arm.
- Raw lines (medians per arm):
  - "| stock | 9 | 9/9 | 78.6 | 0.188 | 6 | 0.0284 | 0.7 | 0 | 0 | - |"
  - "| ctxctl | 9 | 9/9 | 80.9 | 0.198 | 7 | 0.0311 | 0.7 | 0 | 0 | - |" (short Opus)
  - "| stock | 4 | 4/4 | 93.4 | 1.634 | 24.5 | 0.0666 | 2.5 | 0 | 0 | 174038.5 |"
  - "| ctxctl | 4 | 4/4 | 81.1 | 1.379 | 20.5 | 0.0670 | 2.2 | 5 | 94065.5 | 104067 |" (long Opus)
  - "| stock | 3 | 3/3 | 91.5 | 0.638 | 16 | 0.0397 | 1.4 | 0 | 0 | 146535 |"
  - "| ctxctl | 3 | 3/3 | 83.9 | 0.544 | 14 | 0.0403 | 1.7 | 2 | 52570 | 105459 |" (long Sonnet)
  - Short Sonnet: stock "| stock | 4 | 4/4 | 81.7 | 0.090 | 7 | 0.0124 | 0.5 | 0 | 0 | - |" vs ctxctl "| ctxctl | 4 | 4/4 | 83.0 | 0.090 | 7.5 | 0.0126 | 0.5 | 0 | 0 | - |"
- How read: gh api contents base64. Confidence high.

### B2. mattbarlow-sg/pi-durable-variations — Pi Durable baseline vs its Pi FreeHand (+ upstream)
- URLs: .../docs/experiment-002.md ; .../docs/experiment-003.md ; .../docs/experiment-003-results.json
- Who: repo author mattbarlow-sg, independent of seandavi; dates in text 2026-12-09 (exp002), 2026-12-10/14/15 (exp003).
- Exp002 raw: "The paid pilot on 2026-12-09 compared our Pi Durable baseline with the earlier FreeHand implementation, before the switch to the native host. Both used `openai/gpt-6.2-astra` with thinking off. **All six trials passed.**" Table raw: "| Baseline | 3/3 | 72/72 | 13 | 11 | 57.4 s |" / "| Earlier FreeHand | 3/3 | 72/72 | 11 | 8 | 47.3 s |" — BUT scope caveat raw: "The upstream Pi and FreeHand CLIs were outside the scope of this pilot." and "The baseline runs Pi Durable's coding tools with a short prompt." So baseline is Pi-Durable, not stock Pi CLI — label accordingly.
- Exp003 raw headline: "In the later three-trial comparison, **Pi FreeHand and upstream each passed 3 of 3 trials, and the baseline passed 2 of 3**." Task: 1 task (ambient-rna-correction) × 3 trials/arm. Model same? YES "All trials used GPT-6-astra with high reasoning requested". Caveat raw: "Our baseline differs from the paper's upstream Pi CLI."
- How read: gh api contents. Confidence high. (Detailed per-trial lines in work/F3 copies; key lines to be added below.)

### B3. holybaechu/pi-extensions shellmode vs Microsoft Freehand (and Pi default arm) — IN PROGRESS
Issues 22 (2026-12-20) and PR 37 (2026-12-21) fetched; branch bench/shellmode-vs-freehand returns 404 via trees API (issue links commit 764309ff tree). Raw numbers so far in work notes; report.md files at 764309ff to be fetched next.

## (C) Microsoft Freehand vs Pi — new only

### C1. AnySwarm/anyswarm issue 387 — Pi 1.3.0 vs FreeHand 0.1.5, paired swarm runs
- URL: https://github.com/AnySwarm/anyswarm/issues/387 ; runner LuNa-shi, 2026-12-11. Independent (neither seandavi nor Microsoft).
- Same model? YES raw: "Both arms use `gpt_proxy/gpt-6.1-sol` with medium effort over Responses." Versions raw: "Pi 1.3.0 and FreeHand 0.1.5 at `50ffa8842478ff61982d1b2b543fe8486412566c`."
- Raw summary lines: "| Binary Fuse Filter | 50.020723 | [EXP-20261211-01](...) · valid, beat reference · 56.103059 | [EXP-20261211-02](...) · valid, beat reference · 57.240707 | 1.137647 |" (cols: Task | No-model reference final | Pi | FreeHand | FreeHand − Pi); "| BABBLE | 18.843446 | ... Pi ... 18.817776 | ... FreeHand ... 18.843446 | 0.025670 |"
- Raw analysis: "Pi used 182,371,863 observed input-plus-output tokens across 1,484 dispatches, and FreeHand used 162,430,454 across 921." (Binary Fuse); "Pi used 102,639,406 observed input-plus-output tokens across 932 dispatches, and FreeHand used 64,452,157 across 553." (BABBLE). Window: "Both retained rounds used four genuine peers per arm and a common 3,600-second research window." Dollar charges unavailable (raw: "Dollar charges were unavailable.").
- How read: gh api issue+comments. Confidence high.

### C2. microsoft/FreeHand issue 203 — NO new Pi-vs-FreeHand run; baseline discrepancy table
- Raw: "| TB 4.0 | Claude Opus 5.5 | Claude Code | 54.9% ± 2.7% ($4.91) | 61.9% ± 1.6% ($3.38) | 64.2% ($3.88, Anthropic `--bare`) | **+9.3 pp** |" — comparators are Claude Code/Codex/mini-swe-agent, not Pi. Pi mentioned only as not evaluated on Gemini 4 Carbon. Record as lead-with-no-Pi-numbers, do not count.

### B3 (continued). holybaechu/pi-extensions — pi-shellmode (candidate) vs Microsoft Freehand and vs pi:default
- URLs: https://github.com/holybaechu/pi-extensions/issues/22 (2026-12-20, holybaechu), PR https://github.com/holybaechu/pi-extensions/pull/37 (issue 37 in brief = PR37), reports at commit 764309ff5375: extensions/pi-shellmode/bench/results/ab-fresh-opus-5-5-all/report.md and ab-confirm-opus-5-5-code-freehand/report.md via gh api contents?ref=764309ff. Branch `bench/shellmode-vs-freehand` NOT found via trees API (404, recorded in (a)).
- Who: holybaechu (shellmode author), independent of seandavi/Microsoft. Same model both arms? YES per experiment (claude-opus-5-5 / claude-sonnet-5-5 separately). Judge claude-sonnet-5-5.
- IMPORTANT arm identity: "candidate" = pi-shellmode worktree, NOT seandavi --freehand; "freehand" arm = Microsoft Freehand (3a712af82a5a); "default" arm = pi:default (plain Pi). So this counts in (B) for candidate-vs-default and (C) for default-vs-Freehand lines inside same reports. Runs note: report tables list "| freehand | 0 |" runs in that harness table (freehand graded via paired runs elsewhere) — solves/costs below are from the report's paired comparisons; quote as reported, do not recompute.
- Raw lines (AutomationBench, Opus, 40 tasks × 3 reps = 120 pairs):
  - "Candidate solved 39, freehand 49 over 120 (task, rep) pairs graded in both arms; one-sided exact sign test p = 0.0106 that the candidate solves fewer: FAIL."
  - "**Primary.** R = 0.781 over 40 tasks (geomean of median candidate / median freehand cost), two-sided sign-flip p = 0.0000."
  - "| all | 0.806 | 0.933 | $0.4112 | $0.4080 |" (agent time ratio | turns ratio | candidate cost per solved | freehand cost per solved)
  - Candidate vs default: "Candidate solved 39, default 39 over 120 (task, rep) pairs graded in both arms" ; "**Primary.** R = 0.807 over 40 tasks (geomean of median candidate / median default cost)" ; "| all | 0.896 | 1.016 | $0.4112 | $0.4982 |"
- Raw lines (coding, Opus, 20 tasks × 3 reps):
  - "**Primary.** R = 1.082 over 20 tasks (geomean of median candidate / median freehand cost), two-sided sign-flip p = 0.0905 (exact)."
  - "Candidate solved 48, freehand 48 over 60 (task, rep) pairs graded in both arms"
  - "| shellbench | 12 | 1.164 | 0.0020 | 30 | 29 | 0.8125 | PASS |" (Source breakdown: shellbench R=1.164 p=0.0020)
  - Candidate vs default: "**Primary.** R = 1.008 over 20 tasks (geomean of median candidate / median default cost)" ; "Candidate solved 48, default 47 over 60 (task, rep) pairs graded in both arms"
  - Cost/solved: "| all | 1.019 | 0.910 | $0.4040 | $0.3765 |" (vs freehand) and "| all | 1.028 | 0.999 | $0.4040 | $0.4045 |" (vs default)
- Issue22 raw summary: "`ab-fresh-opus-5-5-all`: 40 fresh AutomationBench tasks × 3 reps. Shellmode cost less (R = 0.781, p < 0.0001) but solved 39 runs to Freehand's 49."
- PR37 second/third samples (raw): "| AutomationBench | R 0.757, p < 0.0001; 46 vs 39 | R 0.744, p < 0.0001; 64 vs 73, gate p 0.039 |" (Sonnet | Opus, 1.0.0 against Freehand) and "| SWE-rebench + ShellBench | R 1.179, p 0.003; 37 vs 33 | R 1.132, p 0.008; 52 vs 47 |"
- How read: gh api issues/comments + gh api contents at 764309ff. Confidence high for quoted lines; note freehand runs=0 table quirk as conflict/oddity, do not resolve by inference.

### B4. mattbarlow-sg/pi-durable-variations Experiment 003 — per-trial raw lines (supplement)
- Source files: docs/experiment-003.md table rows quoted in work file; JSON attempts (20 records). Key completed_model_attempt rows (arm/run/reward/cases/agentSeconds/inputTokensIncludingCache/outputTokens/modelCalls/contextEdits):
  - initial freehand 0.0 14/16 833.7s 751607 in 22661 out 25 calls 0 edits; initial baseline 0.0 15/16 753.2s 660804 in 23395 out 28 calls
  - upstream-retry upstream 1.0 16/16 2305.4s 1627491 in 51873 out 44 calls 1 edit
  - native freehand 0.0 15/17 788.0s 853980 in 24365 out 31 calls 0 edits; native baseline 0.0 15/17 731.3s 469872 in 18523 out 24 calls; native upstream 1.0 17/17 1940.8s 875592 in 39160 out 34 calls 1 edit
  - round-1 freehand 1.0 17/17 1339.5s 866131 in 38101 out 45 calls 3 edits; round-1 baseline 1.0 17/17 568.7s 891454 in 22603 out 34 calls; round-1 upstream 1.0 17/17 2098.6s 917289 in 46718 out 37 calls 1 edit
  - round-2 baseline 0.0 11/17 659.0s 639083 in 20964 out 31 calls; round-2 upstream 1.0 17/17 1258.9s 1379767 in 40822 out 36 calls 1 edit; round-2 freehand 1.0 17/17 1423.7s 1325652 in 51660 out 52 calls 2 edits
  - round-3 upstream 1.0 17/17 2545.6s 1613589 in 46570 out 48 calls 1 edit; replacement baseline 1.0 17/17 765s 644263 in 15311 out 25 calls; replacement freehand 1.0 17/17 1982s 1322264 in 52752 out 41 calls 2 edits
  - Excluded: initial upstream integration_failure (TypeError, 0/16, 0.55s) — raw md: "Do not treat that zero as evidence about upstream FreeHand's capability." ; network-interruption + 2× api_spend_limit records retained in JSON.
- No dollar cost field in JSON attempts (cost key absent) — do not infer cost. Model raw JSON: `"model": "openai/gpt-6-astra", "thinking": "high"`.

### B5. Other named repos checked — no both-named benchmark found (label only)
- hewliyang/pi-freehand, eleqtrizit/pi-freehand, eduardobrito21/pi-freehand, lizhian/pi-context-freehand, xiyanzhou/pi-freehand, Whamp/pi-freehand, seandavi/pi-freehand (repo itself), nwyin/pi-freehand: tree scan via gh api git/trees/HEAD for bench/result/experiment paths returned [] for all except Sarthak/mattbarlow/holy. eduardobrito README raw: "Run the same task set through your current harness and through this one, and compare pass rate, cost per task and wall time." (advice, no numbers).
- kriswill/pi-hand experiments/001-working-set.md raw header: "**Proposed · after 0.2.1 · no results yet.**" — no plain-Pi-vs-pi-hand numbers; do not count.
- wayne998/freehand-pi: gh api repos/wayne998/freehand-pi → HTTP 404 (recorded in (a)). @gfgghgftgffg/amox-pi-freehand: pi.dev page exists (capture q01/q05); no bench paths checked via npm — no both-named line found in captures.
- Molin-L/pi-freehand-ext: TRAP confirmed. test/fixtures/ab/results.jsonl raw lines e.g. `{"task":"t1","model":"frontier-1","arm":"A","repeat":1,"pass":true,...}` with models frontier-1/control-1 — test fixture, NOT a benchmark; do not count. README eval rule raw: "Arm B is adopted for a model if its pass rate is at most 2 points lower and its cost is at most 0.8× arm A." (plan, no results).
- LevelUpWorldHub/freehand-ab-harness: TRAP confirmed synthetic. README raw: "All numbers below come from a **synthetic dry run**: 13 synthetic virtual-filesystem tasks, 20 trials per task, seed 7" and "They are **not** measurements of any real model". No Pi arm. Do not count.
- gardenm/ultimate-freehand: TRAP confirmed baseline is Stock Ultimate, not plain Pi. README raw header: "| Measure | Stock Ultimate | Freehand |" with "| Estimated worker cost | 24.75¢ | 16.51¢ |" (RTK pair) and checkout "| Estimated worker cost | 8.81¢ | 6.16¢ |". Label, do not count as Pi-vs.
- dolphin278/freehand-ports: ports for Claude Code/Codex/OpenCode only. README raw: "| [`claude/claude-freehand`](claude/claude-freehand) | Claude Code | Claude Opus 5.5 | **−44%** | 18/18 → 18/18 |" — no Pi arm; do not count for Pi. (Its bench/results/SUMMARY.md not Pi-related.)

## (C) Microsoft Freehand vs Pi — additional new detail
### C3. AnySwarm certainties/limits
- Two retained tasks only; Parallel DBSCAN + BBQ canceled before launch (raw comment: "The owner canceled the formal Parallel DBSCAN and BBQ Packet Scheduling rounds on December 11."). Each task = 1 paired run/arm with 4 workers/arm, 3600s window. Preflight smoke (not formal): raw "| Pi | ... | 50.55251 / 50.51950, valid, strict FAIL |" vs "| FreeHand | ... | 50.85354 / 50.81659, valid, strict FAIL |" — label smoke, not formal result.

## Captures (built-in browser) — every file read, numbers cited
- captures/p05-1.txt: full gist text = A1 above (cited as built-in browser capture; confirmed by gh api gists).
- captures/q01.txt: AI overview claims paper numbers "$3.41/task vs. $6.48 for first-party harnesses and $4.59 for baseline Pi" — AI-overview text, unverified, paper not Pi --freehand; do not count as new. Also Answer Overflow snippet: "In some local experiments, I've been able to replicate the results reported in the paper. https://github.com/nwyin/pi-freehand." — no numbers in snippet.
- captures/q02.txt: nwyin X snippet "pi-freehand is a more freehand on top of @pidotdev in local experiments, i'm also observing the reduced token usage, without loss in capabilities." — no numbers; X login wall (q08). Pedro Moratelli LinkedIn snippet "i tested it in pi using pi-freehand" — no numbers opened.
- captures/q03/q04/q05/q06: search listings only; q05/q06 surface the gist URL (same A1). q04 AI overview describes seandavi package (no benchmark numbers).
- captures/q07.txt: AI overview "averaging 63.2% vs. 59.3% at $3.23 vs. $4.49 per task" — unverified overview, paper Freehand vs Pi (group C paper, F2 covers); mark unverified, do not treat as new measurement.
- captures/q08.txt: X login wall exact: "LOGIN WALL: redirected to https://x.com/i/jf/onboarding/web?redirect_after_login=... (mode=login). No visible text; not signed in, not clicked past."
- captures/q09.txt: "BLOCKED: the built-in browser refused reddit.com ("Claude cannot access this site"). Not retried, no other route used."
- captures/q10.txt: seandavi README capture — "BENCHMARK CONTENT: NONE. README contains no plain-Pi vs --freehand numbers." and cost on pi "is an open question".
- captures/q11.txt: harness-leaderboard — "FREEHAND: 0 occurrences" ; Pi row plain only. No freehand arm.
- captures/p01-1.txt: nwyin — "BENCHMARK CONTENT: NONE in the README. It has no results files and gives no numbers."
- captures/p05-2.txt: codingagents.directory Pi vs Microsoft Freehand feature table — "[No benchmark numbers on this page.]"
- captures/p05-3.txt: igumnoff blog startup tokens only: raw "Pi uses only about 4K tokens at the start of a run" / "It uses just 1.4K tokens!" (Microsoft FreeHand) — not a pass-rate benchmark, not pi-freehand.

## Non-counts / conflicts summary
- seandavi repo + CHANGELOG + issues 1-6: no benchmark numbers (CHANGELOG 0.2.0/0.1.0 feature notes only). Forks (7 seandavi forks listed in F3 work log) tree-scanned: no bench/result paths.
- xiyanzhou issues 1-2, Whamp issues 1-3, nwyin issue 1: bug/feature only, no both-named results line.

## (a) Leads could not open — exact errors
- holybaechu branch bench/shellmode-vs-freehand via `gh api repos/holybaechu/pi-extensions/git/trees/bench/shellmode-vs-freehand?recursive=1`: "gh: Not Found (HTTP 404)" — worked around via commit 764309ff5375 contents (issue-linked tree URL). Branches API shows only main + fix/shellmode-issue-22.
- wayne998/freehand-pi: `gh api repos/wayne998/freehand-pi` → "gh: Not Found (HTTP 404)".
- X (nwyin post): built-in browser capture q08 login wall (exact text above); not signed in, not retried past wall.
- Reddit r/PiCodingAgent threads (q01-q04 snippets): capture q09 "BLOCKED: the built-in browser refused reddit.com ("Claude cannot access this site")." — comments not opened; snippet-only.
- LinkedIn (Sean Davis post, Pedro Moratelli post): seen only as search snippets in q01-q04; pages not opened, no numbers extracted.
- Answer Overflow nwyin post: snippet only in q01; direct curl to answeroverflow.com guess URL returned HTTP 429 (rate limited) — no retry beyond that in this lane; numbers, if any, remain unopened. Recorded exact: "ao-guess http:429".
- No other network errors; gh api calls otherwise succeeded. Empty gh search results (below) are not errors.

## (b) Every query / API used
- gh api gists/2bd23d4204138bc7af34d7069da5d559 (meta + raw file content) → work/F3/gist-raw.md, gist-meta.json.
- gh api repos/<owner/repo>/contents/<path> (base64 decode) for: SarthakAnil/pi-context-control ab/RESULTS.md + README.md; mattbarlow-sg/pi-durable-variations docs/experiment-002.md, experiment-003.md, experiment-003-results.json, README.md; holybaechu/pi-extensions at ref 764309ff extensions/pi-shellmode/bench/results/ab-fresh-opus-5-5-all/report.md, ab-confirm-opus-5-5-code-freehand/report.md, extensions/pi-shellmode/README.md + bench/README.md; Molin-L/pi-freehand-ext test/fixtures/ab/results.jsonl + README.md; kriswill/pi-hand experiments/001-working-set.md; gardenm/ultimate-freehand benchmark/README.md + README.md; LevelUpWorldHub/freehand-ab-harness README.md; dolphin278/freehand-ports README.md; seandavi/pi-freehand CHANGELOG.md + README.md; nwyin/xiyanzhou/Whamp README.md.
- gh api repos/holybaechu/pi-extensions/issues/22, /37 (+comments), branches, git/trees (fix/shellmode-issue-22 recursive; bench/shellmode-vs-freehand → 404).
- gh api repos/AnySwarm/anyswarm/issues/387 (+comments?per_page=100); repos/microsoft/FreeHand/issues/203 (+comments).
- gh api repos/<repo> + git/trees/HEAD?recursive=1 bench/result scan for: hewliyang, eleqtrizit, eduardobrito21, Molin-L, lizhian, kriswill, SarthakAnil, xiyanzhou, Whamp, seandavi, nwyin, LevelUpWorldHub, gardenm, dolphin278; forks lists for seandavi/xiyanzhou/Whamp + tree scan of 7 seandavi forks.
- gh api repos/seandavi/pi-freehand/issues?state=all; repos/nwyin/pi-freehand/issues; repos/xiyanzhou/pi-freehand/issues; repos/Whamp/pi-freehand/issues.
- gh search repos freehand --created >2026-11-25 --limit 30 --json fullName,description,createdAt,url.
- gh search code PI_FREEHAND / "[freehand:usage]" / freehand-child --limit 15 --json repository,path,url,textMatches (all hits seandavi repo + one darkrei08 evaluation doc, no benchmark).
- gh search repos "stock pi" freehand → []; gh search repos "bash-only pi" freehand → []; gh search issues "pi-freehand benchmark" → [].
- curl (generic User-Agent "Mozilla/5.0 (generic benchmark research)"): https://pi.dev/packages/@seandavi/pi-freehand (HTTP 200, no "benchmark" word in stripped text); https://pi.dev/packages/pi-freehand (HTTP 200, no "benchmark" word); DuckDuckGo html queries "Pi Freehand 对比" (No results found) and "\"pi-freehand\" benchmark plain Pi" (surfaces gist A1); answeroverflow guess (HTTP 429).
- Local reads: every file in captures/ (q01-q11, p01-1, p05-1..3, INDEX.txt re-read near end) + ADVISOR.md. Scratch copies in work/F3/.

## Confidence / keying note
Keyed on URL+owner throughout. A1 gist owner shafqatevo ≠ seandavi (author-published = NO for A1; owner-run). B1/B2/B3 author-published by their own extension authors, independent of seandavi. C1 independent. No number inferred; conflicts (holybaechu freehand runs=0 table vs paired solves; mattbarlow baseline ≠ stock Pi CLI) recorded as conflicts/caveats above.
