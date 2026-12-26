# F2 — Microsoft Freehand vs plain Pi: re-read from primary sources

Lane F2 (Pi --freehand, model omniroute/ember-1.1-free = Ember 1.1, thinking max).
Scope: MICROSOFT's Freehand harness (github.com/microsoft/FreeHand, arXiv 2612.02442)
next to plain Pi, kept as a SEPARATE group from seandavi/pi-freehand in case
pi-freehand turns out to follow Freehand's approach. Only cells where BOTH
Freehand and Pi were run on the same task set with the same model are tabulated
as paired benchmarks. Every number below is quoted from its raw primary source
line; nothing is inferred. Conflicts are recorded as conflicts.

Short answer: two true paired sources exist.
(1) Microsoft's own paper/repo — 10 cells (5 benchmarks x 2 frontier models),
publisher sells a contestant (Microsoft runs its own Freehand).
(2) fl4p/harness-benchmarks (independent) — 5 paired studies on DeepSeek
V4.1 Flash 1214, incl. the 36-issue x 3-round headline. Pi there is
"bash-only minimal Pi" (native Pi prompt, bash only; NOT stock Pi) and
FreeHand is mostly fl4p's custom "compact-both" prompt (NOT stock Freehand),
except one stock arm in terminal6.
bumblebeers/harness-benchmark-results does NOT pair them: fresh stock pi.dev
was run only on CL-Bench (no Freehand there); Freehand numbers on
Terminal-Bench 4 were copied from Microsoft Table 8, and no fresh Pi was run
on Terminal-Bench 4. So there is no same-benchmark/model cell in that repo
where both were run by bumblebeers. See section 3 for the proof lines.
family-digital/one-tool-agent (inventory 81) has a "freehand" arm but no Pi
arm at all — excluded, see section 4.

## 0. Does Microsoft Freehand / the paper mention seandavi/pi-freehand or Freehand-inside-Pi?

No. Searched and found zero occurrences of `seandavi`, `pi-freehand`,
`--freehand` in: arXiv abs page, arXiv HTML v2, arXiv PDF (pdftotext),
microsoft/FreeHand README.md, microsoft/FreeHand docs/benchmarks.md; and
`gh search code seandavi --repo microsoft/FreeHand` and `gh search code
pi-freehand --repo microsoft/FreeHand` both returned `[]`.
The paper's only Pi-inside-Freehand relationship is the reverse framing:
Pi (earendil-works/pi) is a baseline/precursor, not a host. Raw lines:
- "Minimalist precursors like Pi [ 4 ] trade heavy prompts for shell tooling yet still keep file tools and threshold compaction." (HTML v2, Introduction)
- "Among practitioner systems, Pi [4] is a key conceptual precursor that inspired the minimalist direction, arguing that frontier models already know how to act as coding agents without heavy prompts and advocating lightweight shell tooling; indeed, Pi is our strongest and cheapest baseline, corroborating the value of simpler harnesses on frontier models." (HTML v2, Related Work)
- Audit table pins Pi as `earendil-works/pi`, "4 default tools (read, write, edit, bash)" with auto-compaction (HTML Appendix A, Table 3; PDF line: `Pi earendil-works/pi 4 default tools (read, write, edit,`).
By contrast seandavi/pi-freehand (F0's local copy, work/F0/README.md) DOES
cite Microsoft: "[Freehand](https://github.com/microsoft/FreeHand) (Microsoft Research) is an agent harness built on one rule..." and badges linking
microsoft.github.io/FreeHand and arXiv 2612.02442, saying it "leaves out
Freehand's editable transcript (the model pruning its own context), partly
to keep the prompt cache intact". The link is one-directional in the
primary sources checked here: pi-freehand points at Freehand; Freehand's
paper/repo never mention pi-freehand / seandavi / `--freehand`.

---

## 1. Microsoft paper + repo — arXiv 2612.02442 / microsoft/FreeHand

- Primary URL: https://arxiv.org/abs/2612.02442 (v2); HTML https://arxiv.org/html/2612.02442v2 ; PDF https://arxiv.org/pdf/2612.02442 ; code https://github.com/microsoft/FreeHand
- Copies: README Results table (same numbers, no Pi rows — see below); microsoft.github.io/FreeHand project page (not separately fetched; README alt-text carries its summary).
- Who ran it / date: Microsoft authors (Zezi Zeng et al.). Abs page: "Submitted on 1 Dec 2026 ( v1 ), last revised 9 Dec 2026 (this version, v2)". Repo pushed 2026-12-22 (gh: pushedAt 2026-12-22T02:04:54Z).
- Publisher sells a contestant? YES — "publisher sells a contestant": Microsoft publishes Freehand and runs it as "Freehand (Ours)" against Pi/OpenCode/etc. NOT independent.
- Freehand variant: stock Freehand throughout the main table — "~200-word core runtime system prompt", single `bash`, editable `transcript.json`, meter; "Freehand uses the identical prompt and interface across all models and benchmarks". Ablation variants (w/o Self-Management; +Codex Prompt+Tools) are Freehand-vs-Freehand, no Pi — not tabulated as Pi pairs.
- Pi setup: stock/default Pi, four tools. Raw: "even lightweight Pi separates file access into four tools ( read , write , edit , bash ; ~1.2K tokens)" and Appendix I: "we include ... Pi as a lightweight four-tool coding harness across ten settings". Pinned versions (Table 4): Pi 0.87.1 (Terminal-Bench 4; TB-Science/ALE "0.87.1 / 1.5.2"), Pi 1.5.2 (OSWorld 2.1, AutomationBench). All harnesses "pinned to their latest default versions at evaluation time".
- Models / same model? YES per cell, high reasoning effort: GPT-6-astra, Claude Opus 5.5 (all 10 Pi cells); Gemini 4 Carbon only on Terminal-Bench 4 and Pi was NOT run there (only Gemini CLI vs Freehand). Raw setup line: "We evaluate GPT-6-astra and Claude Opus 5.5 across five cross-domain benchmarks, plus Gemini 4 Carbon on Terminal-Bench 4 (11 model–benchmark settings, all at high reasoning effort)".
- Task sets / sizes (tasks x rounds): Terminal-Bench 4: 63 x 5; Terminal-Bench Science: 70 x 3; Agents' Last Exam (ALE): 105 x 3; OSWorld 2.1: 108 x 3; AutomationBench: 600 x 2. Raw: "Terminal-Bench 4 (63 systems/security tasks), Terminal-Bench Science (70 scientific computing tasks), Agents' Last Exam (ALE; 105 research/engineering tasks), OSWorld 2.1 (108 Ubuntu GUI tasks), and AutomationBench (600 enterprise workflow tasks)" and "(2–5 independent rounds per benchmark depending on task count...) spanning 191 evaluation rounds".
- Metrics: mean official score (%); per-task cost ($) at unified list prices; normalized net runtime (min/task). Raw Table 2 caption: "Mean official score (%), per-task cost ($), and normalized net agent runtime (minutes; Appendix H) across evaluation rounds". NOTE: "score %" is the official benchmark score, not always a binary pass rate (ALE/OSWorld use partial-credit style scoring; AutomationBench Table 2 score is the binary full-task pass rate — paper Appendix D: "(49.5% vs. 44.8% on GPT-6-astra; 54.4% vs. 47.9% on Claude Opus 5.5)"). Do not relabel as pass rate where the paper says score.
- How read: curl arXiv abs + HTML v2 + PDF (pdftotext 26.07.0), curl raw microsoft/FreeHand README.md + docs/benchmarks.md, gh repo view/search. Confidence: high (HTML, PDF and README agree on headline cells; checked Pi rows in both HTML Table 2 and PDF text).
- Version conflict (recorded, not resolved): v2/abs says "45% lower cost"; v1/HF/social say 49%. Raw v2 abstract: "It outscores the first-party harness of every model (Codex, Claude Code, and Gemini CLI) in all 11 settings, by 5.1 points on average at 45% lower cost, and runs fastest on average: in a controlled side-by-side rerun, each of the other harnesses takes 17–62% longer." The 45% is vs FIRST-PARTY harnesses, not vs Pi. Vs Pi the paper's own macro line is score 63.2% vs 59.3%, cost $3.41 vs $4.59 ("26% lower mean cost than Pi across all 10 settings: $3.41 vs. $4.59"), time 31.7 vs 36.5 min.

### Table 1a — Main Table 2, every Pi-vs-Freehand cell (same benchmark, same model)

| Benchmark (tasks x rounds) | Model | Pi score / cost $ / time min | Freehand score / cost $ / time min |
|---|---|---|---|
| Terminal-Bench 4 (63 x 5) | GPT-6-astra | 51.1 / 4.06 / 19.6 | 57.1 / 3.34 / 18.7 |
| Terminal-Bench 4 (63 x 5) | Claude Opus 5.5 | 57.1 / 5.23 / 47.2 | 61.9 / 3.38 / 39.4 |
| Terminal-Bench Science (70 x 3) | GPT-6-astra | 62.9 / 9.31 / 47.3 | 63.8 / 8.54 / 58.8 |
| Terminal-Bench Science (70 x 3) | Claude Opus 5.5 | 47.1 / 11.02 / 163.9 | 55.2 / 8.16 / 129.7 |
| Agents' Last Exam (105 x 3) | GPT-6-astra | 66.5 / 2.76 / 14.8 | 67.5 / 2.06 / 14.4 |
| Agents' Last Exam (105 x 3) | Claude Opus 5.5 | 62.1 / 1.46 / 27.1 | 66.5 / 1.20 / 25.7 |
| OSWorld 2.1 (108 x 3) | GPT-6-astra | 72.0 / 8.48 / 20.1 | 76.2 / 4.51 / 12.0 |
| OSWorld 2.1 (108 x 3) | Claude Opus 5.5 | 72.9 / 2.77 / 21.7 | 80.1 / 2.09 / 15.5 |
| AutomationBench (600 x 2) | GPT-6-astra | 47.8 / 0.64 / 2.0 | 49.5 / 0.61 / 2.0 |
| AutomationBench (600 x 2) | Claude Opus 5.5 | 53.3 / 0.20 / 0.9 | 54.4 / 0.19 / 0.9 |

Raw source lines (HTML v2 Table 2, cell order Benchmark|Model|Harness|Score|Cost|Time; PDF agrees, e.g. "Pi 51.1 4.06 19.6" / "Freehand (Ours) 57.1 3.34 18.7"):
- TB4 Astra Pi: `Pi | 51.1 | 4.06 | 19.6` ; Freehand: `Freehand (Ours) | 57.1 | 3.34 | 18.7`
- TB4 Opus Pi: `Pi | 57.1 | 5.23 | 47.2` ; Freehand: `Freehand (Ours) | 61.9 | 3.38 | 39.4`
- TB-Science Astra Pi: `Pi | 62.9 | 9.31 | 47.3` ; Freehand: `Freehand (Ours) | 63.8 | 8.54 | 58.8`
- TB-Science Opus Pi: `Pi | 47.1 | 11.02 | 163.9` ; Freehand: `Freehand (Ours) | 55.2 | 8.16 | 129.7`
- ALE Astra Pi: `Pi | 66.5 | 2.76 | 14.8` ; Freehand: `Freehand (Ours) | 67.5 | 2.06 | 14.4`
- ALE Opus Pi: `Pi | 62.1 | 1.46 | 27.1` ; Freehand: `Freehand (Ours) | 66.5 | 1.20 | 25.7`
- OSWorld Astra Pi: `Pi | 72.0 | 8.48 | 20.1` ; Freehand: `Freehand (Ours) | 76.2 | 4.51 | 12.0`
- OSWorld Opus Pi: `Pi | 72.9 | 2.77 | 21.7` ; Freehand: `Freehand (Ours) | 80.1 | 2.09 | 15.5`
- AutomationBench Astra Pi: `Pi | 47.8 | 0.64 | 2.0` ; Freehand: `Freehand (Ours) | 49.5 | 0.61 | 2.0`
- AutomationBench Opus Pi: `Pi | 53.3 | 0.20 | 0.9` ; Freehand: `Freehand (Ours) | 54.4 | 0.19 | 0.9`
- Gemini 4 Carbon TB4 has NO Pi row (only Gemini CLI 49.5/13.72/108.1 vs Freehand 57.1/8.76/107.9) — excluded from Pi pairs.
- Macro (10 Astra/Opus settings): "Freehand scores 63.2% against 58.4% for first-party harnesses, 59.3% for Pi, 57.4% for DeepSeek Harness, and 56.8% for OpenCode, at $3.41 per task (vs. $6.48, $4.59, $13.31, and $5.06) and 31.7 min normalized net runtime per task (vs. 32.0 min for OpenCode, 33.0 min for first-party harnesses, 35.2 min for DeepSeek Harness, and 36.5 min for Pi...)"
- Pi-specific gloss: "on Terminal-Bench 4, removing Pi's remaining file-tool rules and threshold compaction yields +6.0 pp (Astra) and +4.8 pp (Opus) at 18–35% lower cost (26% lower mean cost than Pi across all 10 settings: $3.41 vs. $4.59)"

### Table 1b — Controlled 5-way lockstep rerun (Appendix H, Tables 15-16) — also paired, same subset

Same 5 harnesses incl. Pi, same 2 models, common-completed subset only:
44 tasks (20 AutomationBench, 9 ALE, 9 OSWorld 2.1, 4 TB4, 2 TB-Science), 440 trials.
Macro raw lines: "Freehand is the fastest harness overall (6.25 min, 1.00×) while simultaneously achieving the highest average score (69.1%), ahead of Pi (7.24 min, 1.17×)..." Table 15: `Freehand (Ours) | 6.25 | 1.00× | 69.1` ; `Pi | 7.24 | 1.17× | 59.3`. No per-cell cost in Tables 15-16 (time + score only). Per-cell times (Freehand vs Pi, min): AutomationBench Astra 1.97 vs 1.63 (N=20); Opus 0.77 vs 0.87; ALE Astra 2.81 vs 2.33 (N=9); ALE Opus 1.04 vs 2.04; OSWorld Astra 3.62 vs 5.01 (N=9); OSWorld Opus 4.24 vs 6.33; TB4 Astra 6.28 vs 5.01 (N=4); TB4 Opus 5.73 vs 5.32; TB-Science Astra 12.45 vs 11.83 (N=2); TB-Science Opus 23.61 vs 32.02. Raw setup: "For every task, all five harnesses (Freehand, Codex / Claude Code, Pi, OpenCode, and DeepSeek Harness, using the identical pinned versions and configurations from Table 4) launch simultaneously in 5-way lockstep...". Note Pi was FASTER than Freehand in 4/10 lockstep cells (AutomationBench-Astra, ALE-Astra, TB4-Astra, TB4-Opus) — recorded as printed, no inference.

### Table 1c — Sensitivity Table 5 (score-only, matched retained task sets) — paired but score-only

Excludes tasks where ANY harness died on API payload/classifier errors, drops same tasks from all harnesses. Retained Pi vs Freehand scores (%): TB4 Astra 51.9 vs 56.5 (62/63); TB4 Opus 58.0 vs 61.3 (60/63); TB-Science Astra 66.1 vs 66.1 (63/70) [tie]; TB-Science Opus 51.1 vs 56.5 (62/70); ALE Astra 67.1 vs 68.1 (104/105); ALE Opus 63.2 vs 67.6 (101/105); OSWorld Astra 73.3 vs 76.4 (90/108); OSWorld Opus 84.0 vs 83.4 (86/108) [Pi ahead]; AutomationBench Astra 47.8 vs 49.5 (600/600); AutomationBench Opus 53.3 vs 54.3 (598/600). Raw gloss: "leads Pi by +2.4 pp on average (8 wins, 1 tie, and a 0.6 pp difference within cross-round SD on OSWorld 2.1 Opus)". No cost/time in Table 5 — listed here so the cell is not missed; Table 1a remains the cost/time source.

### NOT paired in the paper (recorded so they are not miscounted)
- Lower-tier Table 8 (TB4, 63x5): GPT-6 Sol Codex-vs-Freehand, Claude Sonnet 5.5 Claude-Code-vs-Freehand, DeepSeek V4.1 Flash DeepSeek-Harness-vs-Freehand. Raw: "On Terminal-Bench 4 the first-party harness scores higher with GPT-6 Sol (Codex 34.9% vs. 29.2%), Claude Sonnet 5.5 (Claude Code 41.6% vs. 34.9%) and DeepSeek V4.1 Flash (DeepSeek Harness 28.9% vs. 23.8%)". NO Pi arm — cannot pair with Pi. (This is the source of bumblebeers' copied 23.8% — see section 3.)
- Ablations Table 7 / Appendix I Table 17 (Terminus-2, DeepSeek Harness Minimal, mini-swe-agent): no Pi arm.
- AutomationBench partial_credit (Appendix D): "82.4% vs. Codex 79.3%, OpenCode 78.9%, Pi 81.3%, DeepSeek Harness 78.2% on Astra; 86.4% vs. Claude Code 82.9%, OpenCode 84.5%, Pi 86.1%, DeepSeek Harness 84.6% on Opus" — same tasks/models as Table 1a AutomationBench rows but a SECOND metric (continuous partial credit vs binary pass). Recorded here; do not double-count as separate runs.

### README copy (microsoft/FreeHand)
README Results table lists ONLY Freehand vs first-party (no Pi rows, no times):
raw rows include "| Terminal-Bench 4 | GPT-6-astra | **57.1%** · **$3.34** | Codex 54.6% · $6.13 |" and "| | Claude Opus 5.5 | **61.9%** · **$3.38** | Claude Code 54.9% · $4.91 |" (all 11 cells; values match Table 2). Pi appears only in prose/alt-text: "Against Codex, Claude Code, Gemini CLI, OpenCode, Pi and DeepSeek Harness, on five benchmarks with three model families, it scored highest and cost least in every setting we ran" and alt text "Freehand versus first-party harnesses, OpenCode, Pi and DeepSeek Harness, averaged over five benchmarks with GPT-6-astra and Claude Opus 5.5: best mean score (63.2%), lowest mean cost per task ($3.41) and fastest mean normalized time per task (31.7 minutes)". Lower-tier reversal prose matches Table 8 (no Pi). docs/benchmarks.md (curl raw) contains NO Pi/seandavi/pi-freehand mentions — it is run instructions only.

---

## 2. github.com/fl4p/harness-benchmarks — independent, Bash-only Pi vs FreeHand

- Primary URL: https://github.com/fl4p/harness-benchmarks (README.md + RESULTS.md + METHODS.md + GLOSSARY.md, all curl raw main)
- Copies: docs/harness-*.md write-ups inside same repo (not separately fetched; README/RESULTS/METHODS/GLOSSARY carry the numbers). Public-leaderboard re-analysis inside repo is explicitly NOT a new run (see below).
- Who ran it / date: fl4p (repo owner). gh: pushedAt 2026-12-22T16:39:55Z; README gives no run dates beyond "runs 2026" — record as 2026, exact dates not in README/RESULTS. Description (gh): "Bash-only Pi vs FreeHand, OpenHands and DeepSeek Harness. Paired repair outcomes, cost per solve and reproducible plots."
- Publisher sells a contestant? NO — vendor-neutral study; neither Pi nor FreeHand is fl4p's product. INDEPENDENT of both Microsoft and Pi.
- Model / same model? YES — one model for all local studies: "DeepSeek V4.1 Flash 1214 served by Fireworks", ID `accounts/fireworks/models/deepseek-v4p1-flash-1214`, high effort, 900 s limit. Raw: "We used DeepSeek V4.1 Flash 1214 on Fireworks Standard at high effort with a 900-second limit per attempt."
- Pi setup: NOT stock Pi. "Bash-only Pi is Pi in our minimal configuration. It kept the native system prompt and exposed only Bash... The comparison did not include stock Pi." Glossary: "`pi-minimal` | The Pi coding agent with its native system prompt and one tool, Bash. Skills, extensions, project instructions, MCP servers and subagents were off." Runner flags (METHODS): "`--provider <relay-provider> --model <model> --thinking high --mode json --no-session --no-approve -ne -ns -nc -np --no-mcp --no-themes --tools bash -p`" (Pi 1.10.0 in crossover study).
- FreeHand variant: mostly fl4p's OWN prompt, not Microsoft stock. "FreeHand compact-both is FreeHand with our short Bash-only system prompt plus two added rules..." Glossary: "`freehand-compact-both` | FreeHand with our short system prompt in place of its stock prompt, and Bash as the only tool." Only ONE stock arm exists: `freehand-stock` in terminal6 ("FreeHand with its own default system prompt. In terminal6 it ran with rolling compaction on", 96,000 tokens). FreeHand 0.1.3 in crossover.
- Time metric: NONE reported per arm (no seconds/minutes column in README or RESULTS). Only the common 900 s cap. Cost metric is estimated USD spend + cents per solve (incl. failures). Requests/tools also given. Record time as "not reported" — do not infer from cap.

### Table 2a — Headline four-harness study (36 SWE-bench Verified Python issues x 3 rounds = 108 attempts/arm)

| Harness | Passed | Pass rate (95% CI) | Requests | Spend (108 att.) | Cents/solve | Time |
|---|---|---|---|---|---|---|
| Pi, Bash only (`pi-minimal`) | 86/108 | 79.6% (66.7–91.7%) | 2,018 | $1.777 | 2.07¢ | not reported |
| FreeHand, compact-both | 86/108 | 79.6% (66.7–90.7%) | 2,475 | $2.192 | 2.55¢ | not reported |
| DeepSeek Harness (context) | 83/108 | 76.9% (63.9–88.9%) | 2,227 | $2.076 | 2.50¢ | not reported |
| OpenHands SDK (context) | 86/108 | 79.6% (66.7–91.7%) | 2,402 | $2.381 | 2.77¢ | not reported |

Raw README lines: "| Pi, Bash only | 86/108 | 79.6% (66.7–91.7%) | 2,018 | $1.777 | **2.07¢** |" ; "| FreeHand, compact-both | 86/108 | 79.6% (66.7–90.7%) | 2,475 | $2.192 | 2.55¢ |" ; "Bash-only Pi had the lowest cost per solve (2.07¢) and tied FreeHand and OpenHands at 86/108 passes." ; "Pi cost 18.9% less per solve than FreeHand and 25.4% less than OpenHands."
Raw RESULTS.md lines (arm labels): "| harnesses | freehand-compact-both | 86/108 | 79.6% | 2,475 | 3,002 | 2.19158 | 2.5483 |" ; "| harnesses | pi-minimal | 86/108 | 79.6% | 2,018 | 2,746 | 1.77700 | 2.0663 |" (columns: Passed|Rate|Requests|Tools|USD|Cents per solve). Bootstrap: "Pi · Bash only | 66.7–91.7% | 1.47–2.89" vs "FreeHand | 66.7–90.7% | 1.76–3.68 | 4.6–31.0%" saving. Task mix raw: "15 Django, 9 Sphinx, 9 SymPy and 3 pytest issues" selected from SWE-bench Verified (93 screened). Caveat raw: "The comparison did not include stock Pi." and "Their tool definitions, system prompts, request options and execution overhead could differ. The measurements compare complete setups."

### Table 2b — Prompt crossover (same 36 issues x 3 = 108/arm; runtime x prompt, Bash held fixed)

| Runtime | Pi prompt | compact-both prompt |
|---|---|---|
| Pi (`pi-pi` / `pi-compact`) | 85/108 passed, 2,058 req, $1.66038, 1.9534¢ | 82/108 passed, 2,358 req, ≥$1.70770, ≥2.0826¢ |
| FreeHand (`fh-pi` / `fh-compact`) | 86/108 passed, 2,043 req, $1.70423, 1.9817¢ | 84/108 passed, 2,348 req, $1.82698, 2.1750¢ |

Raw README: "| Pi | 2,058 requests · 85/108 passed | 2,358 requests · 82/108 passed |" ; "| FreeHand | 2,043 requests · 86/108 passed | 2,348 requests · 84/108 passed |" ; "In FreeHand, switching to Pi's prompt cut cost per solve by 8.9%." Raw RESULTS: "| crossover | fh-pi | 86/108 | 79.6% | 2,043 | 2,554 | 1.70423 | 1.9817 |" ; "| crossover | pi-pi | 85/108 | 78.7% | 2,058 | 2,638 | 1.66038 | 1.9534 |". Paired Pi-vs-FreeHand cells here: pi-pi vs fh-pi (both Pi prompt) and pi-compact vs fh-compact (both compact prompt), same model/tasks. Time: not reported.

### Table 2c — Smaller paired Pi-vs-FreeHand studies (all DeepSeek V4.1 Flash 1214, same model)

| Study (tasks x runs) | Pi arm | FreeHand arm | Raw lines |
|---|---|---|---|
| swe8: 8 SWE-bench Verified issues x 2 = 16/arm | pi-minimal 5/16 (31.2%), $0.56107, 11.2214¢ | freehand-compact-both 7/16 (43.8%), $0.64564, 9.2235¢ | RESULTS: "\| swe8 \| freehand-compact-both \| 7/16 \| 43.8% \| 608 \| 691 \| 0.64564 \| 9.2235 \|" ; README: "Pi cost less per attempt but solved 5/16 versus FreeHand's 7/16. That made **FreeHand cheaper per solve, 9.22¢ vs 11.22¢**." |
| terminal8: Terminal-Bench 2.1, 8 tasks x 2 = 16/arm | pi-minimal 13/16 (81.2%), $0.11839, 0.9107¢ | freehand-compact-both 13/16 (81.2%), $0.17408, 1.3391¢ | RESULTS: "\| terminal8 \| pi-minimal \| 13/16 \| 81.2% \| 132 \| 149 \| 0.11839 \| 0.9107 \|" ; README: "Bash-only Pi and FreeHand compact-both each finished at 13/16." ; "Pi cost **0.91¢** per solve versus **1.34¢** for FreeHand." |
| terminal6: Terminal-Bench 2.1 harder, 6 tasks x 2 = 12/arm | pi-minimal 12/12 (100%), $0.42774, 3.5645¢ | freehand-compact-both 11/12 (91.7%), $0.38651, 3.5137¢ ; freehand-STOCK 12/12 (100%), $0.44247, 3.6872¢ | RESULTS rows as in file; README: "costs between 3.51¢ and 3.69¢ per solve across three configurations: Bash-only Pi, FreeHand compact-both and stock FreeHand." (ONLY stock-FreeHand paired cell in fl4p.) |
| tools (standalone): 6 Python tasks x 2 = 12/arm | pi-minimal 12/12, $0.04411, 0.3676¢ ; pi-4tool 12/12, $0.05620, 0.4683¢ | freehand-compact-both 12/12, $0.07490, 0.6242¢ | RESULTS: "\| tools \| freehand-compact-both \| 12/12 \| 100.0% \| 69 \| 60 \| 0.07490 \| 0.6242 \|" etc. README: "the extra tools raised estimated spend from $0.0441 to $0.0562 (+27%)" (Pi arms). |
| tools (SWE host pilot): 6 issues x 3 = 18/arm | pi-minimal 9/18 ; pi-4tool 6/18 | freehand-compact-both 7/18 | RESULTS: "freehand-compact-both · 7/18 passed · 2 timeouts · 2 missing costs" ; "pi-minimal · 9/18 passed · 4 timeouts · 4 missing costs" ; "pi-4tool · 6/18 passed · 3 timeouts · 2 missing costs". Costs incomplete (≥) — pass counts only usable. |

Time for all Table 2b/2c: not reported (900 s cap only). Reasoning-effort studies (pi-effort 60 trials; fh-effort 306 trials) were run in SINGLE harnesses on DIFFERENT samples — no Pi-vs-FreeHand cell, excluded from pairing. Public-leaderboard re-analysis (29,250 attempts, 25 harnesses) is a re-analysis of HF Harness Leaderboard releases, explicitly: "Do not equate the board's Pi configuration with our local Bash-only setup" and "`pi` in leaderboard.csv | The public board's own four-tool Pi configuration. It is a different setup from `pi-minimal`." — and it contains no FreeHand-vs-Pi paired cell (FreeHand is not a board arm in the quoted tables). Excluded as a Pi-vs-FreeHand run; recorded here so it is not miscounted.

---

## 3. github.com/bumblebeers/harness-benchmark-results — NOT a paired Pi-vs-Freehand run

- Primary URL: https://github.com/bumblebeers/harness-benchmark-results (README.md + RESULTS.md + METHODOLOGIES.md, curl raw main; gh pushedAt 2026-12-16T21:15:38Z)
- Who ran it: bumblebeers (repo owner); subjects BGI-Foundry/Omega and patham9/iter are third-party. Publisher sells a contestant? NO for Pi/Freehand (subjects are Omega/Iter). Independent of Microsoft/Pi — but see pairing verdict.
- What bumblebeers actually ran fresh: Omega + Iter on (a) CL-Bench, (b) DolphinBench Morgan, (c) Terminal-Bench 4; PLUS fresh stock pi.dev ONLY on CL-Bench. Freehand was NEVER run fresh by bumblebeers; its TB4 numbers were copied from Microsoft Table 8.
- Proof lines (METHODOLOGIES.md): "we also ran a fresh, stock install of pi.dev (@earendil-works/pi-coding-agent 1.10.0) with zero extensions or memory plugins" in CL-Bench context; harness table lists only Omega/Iter/pi.dev(ref) — no Freehand row. Stage table: Stage 3 Terminal-Bench 4 baselines "DeepSeek Harness (28.9% ± 7.3%), Freehand (23.8% ± 6.3%)" with models tested "`DeepSeek-V4.1-Flash` (Iter & Omega), `Qwen4-35B-A3B` (Iter only)" — i.e. Pi not tested on TB4, Freehand not run.
- Proof lines (TB4 SUMMARY.md, curl raw): "`Freehand` (Freehand Table 8, 5-rd mean) | **`23.8% ± 6.3%`** (`15.9–30.2%`)" and "`DeepSeek Harness (0.2.2rc2)` (Freehand Table 8, 5-rd mean) | **`28.9% ± 7.3%`**" — explicitly "Published Target"/"Minimalist Baseline", vs fresh Iter 6.3% (4/63), $6.56 and Omega 0.0% (0/63), $2.19. These 23.8/28.9 values are Microsoft's lower-tier Table 8 (DeepSeek V4.1 Flash, 63x5, vs DeepSeek Harness — Pi absent), NOT a bumblebeers run.
- CL-Bench Pi numbers (fresh, but NO Freehand arm — cannot pair): cross-session stock pi.dev DeepSeek-V4.1-Flash `0.450`, Qwen4-35B-A3B `0.543` (README table); continuous DeepSeek `0.768` vs Iter `0.632`, Qwen `0.703` vs `0.642` (RESULTS). DolphinBench: no Pi, no Freehand (Hermes/Iter/Omega only).
- Verdict: ZERO cells where bumblebeers ran both Freehand and Pi on same task set+model. The inventory headline "| **Terminal-Bench 4** *(63 CPU)* | `DeepSeek-V4.1-Flash` | **`23.8%–28.9%`** *(Freehand / DeepSeek)* |" is a range across TWO DIFFERENT Microsoft harnesses (Freehand 23.8, DeepSeek Harness 28.9), not Pi. Do NOT count bumblebeers as Pi-vs-Freehand. Its Pi setup where run: stock pi.dev 1.10.0, zero extensions (METHODOLOGIES harness table). Freehand variant "run" by bumblebeers: none (copied stock Table 8 values).

---

## 4. Other ../harness-benchmarks sources mentioning Freehand — checked, no further Pi pairs

Method: `grep -il freehand ../harness-benchmarks/*.md` (ADVISOR, D2b.report, D5.report, D6b.report, D8.report, MAC-BRIEF, MERGE.report, PLAN, V2.report, V4b.report, d2-papers-b, d5-social, d6-nonenglish-b, d8-github, gaps, inventory-index, inventory, verify-community-2, verify-community, verify-papers + work_slice_list.txt) plus `grep -il freehand ../omp-benchmarks/*.md` (boards, discovery, discovery2-code, discovery2-web, discovery3-papers). Each hit was inspected for a BOTH-numbers line.

- d2-papers-b.md / d5-social.md / d8-github.md / verify-papers.md / verify-community.md (#42): all describe the SAME arXiv:2612.02442 / microsoft/FreeHand source as section 1 (copies/traces, not additional runs). Verify-papers verdict on the 45%/49% conflict: "HF papers API (v1 abstract) says 49% lower cost; arXiv abs v2 (this fetch, HTTP 200, 65s-spaced) says 45%." No new Pi cells.
- d8-github.md fl4p (#40-equiv) and bumblebeers blocks: same repos as sections 2-3; re-read from primary above. Inventory numbering note: brief cited "40, 42, 81" — in current inventory.md the fl4p/Freehand/bumblebeers/one-tool blocks sit at lines ~402/~1719/~1940/~2452 (headings may have renumbered since the other thread's notes); content matched by URL+owner, not number alone.
- family-digital/one-tool-agent (inventory 81; d5-social.md): "8 arms (minimal, framed, prescriptive, freehand, freehand-no-meter, no-prompt, be-curious, claude-code) vs Claude Code headless" on Claude Opus 5.5 / Sonnet 5.5, 36 tasks/600 runs. NO Pi arm anywhere in its lane line — a Freehand-style replication vs Claude Code only. EXCLUDED from Pi pairs (no Pi numbers to quote). Not re-fetched from primary because the brief's rule is both-numbers; recorded here as checked-and-excluded.
- snow3labo note.com summary (d6-nonenglish-b.md, verify-community-2 R2-13): explicit copy of arXiv:2612.02442 ("Explicit 3-part summary... known copy" / "DUPLICATE of arXiv:2612.02442 — do not count"). Quotes the v1/social "「1タスクあたり平均で約49%低い」[~49% lower cost/task]". No Pi cells, no new run. EXCLUDED as duplicate.
- The New Stack bash-only experiment (via d5-social.md): "same model Gemini 4 Argon, ~350 tasks, scores 69.4%–74.9%, harness caveat 'he ran each task only once per harness'". As recorded in the lane file it is Philipp Schmid's own bash-only experiment reported inside the article — the lane line names no Pi arm/cell. No Pi-vs-Freehand numbers quoted there, so not counted here; would need the article itself + a Pi arm to count. Recorded as a lead (see (a)), not a pair.
- ../omp-benchmarks files: every "freehand" hit is identity/exclusion boilerplate, e.g. boards.md: "Ignored lookalikes: seandavi/pi-freehand (launcher), Inflection Pi, Raspberry Pi..."; discovery3-papers.md lists 2612.02442v2 among papers fetched for OMP with "0 hits" for oh-my-pi. No Microsoft-Freehand-vs-Pi numbers. Nothing to extract.
- ADVISOR/MERGE/V/reports/gaps/PLAN/MAC-BRIEF hits are planning/status references to the same inventory items (e.g. gaps.md: "2612.02442 Freehand — COVERED... microsoft/FreeHand — COVERED (with paper)"). No independent numbers.

---

## 5. Cross-source summary (paired cells only)

| Source | Independent? | Pi setup | Freehand variant | Paired cells | Headline direction (as printed) |
|---|---|---|---|---|---|
| Microsoft paper/repo (sec 1) | NO — publisher sells contestant (Freehand Ours) | stock Pi 0.87.1/1.5.2, 4 tools | stock Freehand | 10 main + 10 lockstep(time/score) + 10 sensitivity(score) | Freehand higher score + lower cost in all 10 main cells; Pi faster in 4/10 lockstep cells |
| fl4p (sec 2) | YES | bash-only minimal Pi (native prompt) — stock Pi NOT run | compact-both (custom prompt); stock only in terminal6 | harnesses(108/arm) + crossover(108/arm) + swe8/terminal8/terminal6/tools | Tie on passes in headline (86/108 both); Pi cheaper/solve (2.07¢ vs 2.55¢); swe8 reverses (FreeHand cheaper/solve) |
| bumblebeers (sec 3) | YES but unpaired | stock pi.dev 1.10.0 (CL-Bench only) | none fresh (copied Table 8) | 0 | — do not count — |

Conflicts recorded: (i) 45% (v2, vs first-party) vs 49% (v1/HF/social, incl. built-in browser capture q01 AI Overview) lower cost — both quoted, v2 preferred as primary, neither is a Pi-specific figure; Pi-specific macro is 26% lower ($3.41 vs $4.59). (ii) Microsoft README table omits Pi rows/times present in paper Table 2 — paper is primary for Pi cells. (iii) fl4p "FreeHand" headline arm is compact-both, not stock Microsoft Freehand — must not be cited as stock-Freehand-vs-stock-Pi.

## Captures read (built-in browser capture)

captures/ held q01-q06 plus p05-1 and p05-2 at the final check near the end of this lane (no INDEX.txt present). All read in full:
- captures/q01.txt (google "pi-freehand"): AI Overview claims Microsoft paper "averaged +5.1 pp over first-party harnesses at 49% lower cost... (e.g., $3.41/task vs. $6.48 for first-party harnesses and $4.59 for baseline Pi...)". The $4.59 Pi figure matches paper macro above; the 49% conflicts with v2 45% (recorded). Also lists arXiv HTML/PDF result with "+2.7 pp" snippet — that snippet was NOT in the HTML v2 text fetched here (possible different version/section aggregation); not used for any number in tables above. Cited as built-in browser capture only.
- captures/q02.txt (google "pi-freehand" benchmark) + q03.txt (google "pi --freehand"): search listings pointing at arXiv paper and pi-freehand extension posts; no Pi-vs-Microsoft-Freehand numbers beyond the paper listings. No numbers taken from these.
- captures/q04.txt (google seandavi pi-freehand): extension description; snippet "Freehand maintains..." links back to microsoft.github.io/FreeHand. No paired numbers taken.
- captures/q05.txt (bing "pi-freehand") + q06.txt (duckduckgo): listings incl. seandavi/pi-freehand repo, xiyanzhou port, and a gist "Ember 1.1 Max on Pi: paired Freehand benchmark" (that gist is a pi-freehand-vs-Pi lead for lane F1, NOT a Microsoft-Freehand-vs-Pi source — out of F2 scope, flagged not counted). No Microsoft-vs-Pi numbers taken from q05/q06.
- captures/p05-2.txt (arrived at final check; read in full — built-in browser capture of https://codingagents.directory/compare/pi-vs-freehand): qualitative Pi-vs-Freehand directory page, explicitly "[No benchmark numbers on this page.]". No numbers taken; recorded to close the capture set.
- captures/p05-1.txt (arrived after first capture check; read in full near end — built-in browser capture of https://gist.github.com/.../2bd23d4204138bc7af34d7069da5d559 (full URL in capture p05-1.txt line 1)): owner's own gist "Ember 1.1 Max on Pi: paired Freehand benchmark (December 2026)" — "Ran local Pi 1.9.0 with the seandavi/pi-freehand extension at version 0.2.0. Both arms used Ember 1.1 Max...". This is Pi-vs-pi-freehand (seandavi), NOT Microsoft-Freehand-vs-Pi, so NO numbers from it are used in sections 1-4; flagged here for lane F1/orchestrator. (Personal name in URL is as printed in the capture; not repeated elsewhere.)

## (a) Leads could not open, with exact errors

- thenewstack.io/bash-only-agent-harness/ (Philipp Schmid bash-only write-up traced in d5-social.md): NOT fetched in this lane (lane line already shows no Pi arm; ~350 tasks, Gemini 4 Argon, 69.4%–74.9%, once per harness). No curl error — deliberately not opened; listed so a follow-up can check for a Pi arm. Exact status: not attempted.
- microsoft.github.io/FreeHand/ project page: NOT fetched separately (README + paper HTML/PDF already carry all Pi cells; README alt-text quotes the page summary). No curl error — not attempted.
- No network errors, rate limits, login walls or bot checks were hit in this lane: all curl/gh fetches below returned HTTP 200 / JSON. (One benign pdftotext "Syntax Warning: Mismatch between font type and embedded font file" on stderr; text extraction succeeded, 1990 lines.)
- Captures INDEX.txt: absent at every check (`ls captures/` shows q01-q06.txt and, at the end, p05-1.txt + p05-2.txt; no INDEX.txt) — recorded, not an error.

## (b) Every query/API used

Local (read-only): `cat PLAN.md MAC-BRIEF.md f0-identity.md`; `grep -n -i freehand ../harness-benchmarks/inventory.md` + sed ranges (400-460, 1715-1760, 1935-1975, 2445-2490, 10865-10900); `grep -il freehand ../harness-benchmarks/*.md`, `grep -il freehand ../omp-benchmarks/*.md`, targeted greps of d2-papers-b/d5-social/d8-github/d6-nonenglish-b/verify-papers/verify-community/verify-community-2/gaps + omp boards/discovery* files; `cat captures/q*.txt` (q01-q06, checked at start [empty], mid-lane, and near end) + `cat captures/p05-1.txt` + `cat captures/p05-2.txt` at final check.
Web (curl, generic User-Agent "Mozilla/5.0 (generic research; curl)", no personal/project names):
- `curl https://arxiv.org/abs/2612.02442` -> work/F2/arxiv_abs.html (42K)
- `curl https://arxiv.org/html/2612.02442v2` -> work/F2/arxiv_html_v2.html (783K), text-extracted to work/F2/arxiv_html_v2.txt
- `curl https://arxiv.org/pdf/2612.02442` -> work/F2/arxiv_2612.02442.pdf (1.7M); `pdftotext -layout` -> work/F2/arxiv_pdf.txt
- `curl https://raw.githubusercontent.com/microsoft/FreeHand/main/README.md` -> work/F2/raw/microsoft-FreeHand-README.md; `.../docs/benchmarks.md` -> work/F2/raw/microsoft-benchmarks.md
- `curl https://raw.githubusercontent.com/fl4p/harness-benchmarks/main/{README.md,RESULTS.md,METHODS.md,GLOSSARY.md}` -> work/F2/raw/fl4p-*.md
- `curl https://raw.githubusercontent.com/bumblebeers/harness-benchmark-results/main/{README.md,RESULTS.md,METHODOLOGIES.md}` + `.../data/traces/terminal_bench_4/deepseek_flash/SUMMARY.md` -> work/F2/raw/bumble-*.md
GitHub CLI (read-only): `gh repo view microsoft/FreeHand|fl4p/harness-benchmarks|bumblebeers/harness-benchmark-results --json ...`; `gh api repos/<owner>/<repo>/git/trees/main?recursive=1` for all three repos; `gh search code "seandavi" --repo microsoft/FreeHand` -> []; `gh search code "pi-freehand" --repo microsoft/FreeHand` -> [].
Python3 local text processing only (HTML tag-strip to work/F2/arxiv_html_v2.txt; seandavi/pi-freehand substring checks on abs/HTML/PDF text).
No posts, comments, stars, logins or submissions. Nothing written outside this workspace; scratch in work/F2/.
