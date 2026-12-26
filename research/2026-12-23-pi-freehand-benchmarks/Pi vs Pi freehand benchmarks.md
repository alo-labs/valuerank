# Benchmarks comparing plain Pi with Pi --freehand (2026-12-22, final)
Pi --freehand = github.com/seandavi/pi-freehand (npm @seandavi/pi-freehand), a Pi extension that ports Microsoft's Freehand harness (one bash tool, ~200-word prompt, usage meter) but leaves out Freehand's editable transcript. Other projects share the name: xiyanzhou/pi-freehand (npm "pi-freehand"), Whamp, nwyin, JPFrancoia and more.
All research by Pi lanes on the Mac (Ember 1.1 Max, --freehand; Advisor Opus High). Lane files: Mac /Users/shafqat/projects/pi-freehand-benchmarks/ (f0-identity.md, f1-search.md, f2-freehand-vs-pi.md, f3-ports-and-leads.md, ADVISOR.md, captures/).

## A. Plain Pi vs seandavi Pi --freehand (exact pair)
Only one found: the owner's own gist, https://gist.github.com/shafqatevo/2bd23d4204138bc7af34d7069da5d559 (Dec 14-15 2026; Pi 1.9.0, pi-freehand 0.2.0; one run per cell). Not from the pi-freehand author. The author (seandavi) publishes no numbers; README calls the cost question "an open question".
| Task | Model | Plain Pi | Pi --freehand |
|---|---|---|---|
| Silver Bullet (30 checks) | Ember 1.1 Max | pass 30/30, 5.85M tok, $0.098, 12m18s | pass 30/30, 2.82M tok, $0.069, 12m27s |
| WhatsApp (synthetic) | Ember 1.1 Max | fail, 1.77M tok, 6m32s | fail, 1.67M tok, 5m54s |
| AIRBench Full V1 (49) | Ember 1.1 Max | 44/49, $0.078, 25m49s | bash-only 46/49, $0.197, 27m26s; +read 43/49, $0.097, 20m44s |
| AIRBench Full V1 (49) | GPT-6.1 Terra High | 47/49, $0.567, 14m52s | bash-only 31/49, $0.308, 10m21s; +read 49/49, $0.478, 12m41s |
Costs are API-rate equivalents from measured tokens (Ember ran on a $0 promo).

## C. Microsoft Freehand vs plain Pi (related, not Pi --freehand)
- Microsoft paper arXiv 2612.02442 v2 (publisher sells a contestant): 10 same-model cells (GPT-6-astra, Claude Opus 5.5; TB4, TB-Science, ALE, OSWorld 2.1, AutomationBench). Mean score Freehand 63.2% vs Pi 59.3%; $3.41 vs $4.59 per task; 31.7 vs 36.5 min. Freehand ahead on score and cost in all 10.
- fl4p/harness-benchmarks (independent, DeepSeek V4.1 Flash 1214): bash-only Pi 86/108 vs FreeHand compact-both 86/108; 2.07 vs 2.55 cents per solve. Not stock Pi, mostly not stock Freehand. Smaller studies: swe8 Pi 5/16 vs FH 7/16; terminal8 13/16 each; terminal6 Pi 12/12, FH-compact 11/12, FH-stock 12/12.
- bumblebeers: not a real pair (Freehand numbers copied from the paper). HF Harness Leaderboard v0.1.21: Microsoft Freehand 0.1.6 configured but unreleased, no row.

## B. Other Freehand-style Pi extensions vs plain Pi (not seandavi's)
- holybaechu/pi-extensions (pi-shellmode, PR 37 / issue 22, Dec 20-21; Claude Opus 5.5): AutomationBench 40 tasks x 3: shellmode 39 solved vs plain Pi 39, cost per solve $0.411 vs $0.498; vs Microsoft Freehand 39 vs 49. Coding 20 x 3: shellmode 48, plain Pi 47, Freehand 48; $0.404 vs $0.405 vs $0.377 per solve.
- SarthakAnil/pi-context-control ab/RESULTS.md (Dec 8, pi 1.8.0, Opus/Sonnet 5.5, 3-9 runs per arm): ports Freehand's context self-management only. All arms passed; long tasks used fewer tokens with the extension.
- mattbarlow-sg/pi-durable-variations exp 002/003 (Dec 9-15, GPT-6.2-astra / GPT-6-astra): baseline is their "Pi Durable", not stock Pi. Exp 003, 1 task x 3: their Pi FreeHand 3/3, Microsoft Freehand 3/3, baseline 2/3.
- JPFrancoia/skills_and_commands docs/pi-freehand.md: own editable-context extension, one task, 3 runs: "Pi with these changes" $1.00, 423 s, 3/3 passed; native Freehand 4 of 6.
- Not counted: Molin-L results.jsonl (test fixture), LevelUpWorldHub (synthetic), gardenm/ultimate-freehand (baseline not Pi), kriswill/pi-hand (no results yet), nwyin/pi-freehand (claims a replication, no numbers).

## C2. More Microsoft Freehand vs Pi
- AnySwarm/anyswarm issue 387 (Dec 11, independent; Pi 1.3.0 vs FreeHand 0.1.5, GPT-6.1 Sol medium, 2 research tasks, 1 paired run each): Binary Fuse Filter 56.10 (Pi) vs 57.24 (FreeHand), 182M vs 162M tokens; BABBLE 18.82 vs 18.84, 103M vs 64M tokens. No dollar costs.

## Not reachable
Reddit (browser refused), X (login), Lobsters (bot check), LinkedIn post by Sean Davis (snippets only; appears to repost the paper's chart).
