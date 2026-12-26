# Advice (Pi vs Pi --freehand)

**Wrong assumptions**
1. pi-freehand IS built on Microsoft's Freehand. README: "`pi-freehand` brings that setup to pi as an extension". It omits transcript editing. So F2's results are *related evidence*, never "Pi --freehand" results. Fix the "do NOT confuse" rule in common.md accordingly.
2. `--freehand` is not unique. npm `pi-freehand` = **xiyanzhou/pi-freehand** (editable transcript); the owner's is npm **@seandavi/pi-freehand**. Whamp/pi-freehand also uses `--freehand`. Every hit needs owner + version.
3. seandavi's repo dates from 2026-12-05, the paper from 1-2 Dec 2026 (search snippet, HN): the paper's original version cannot include it.

**Result so far:** seandavi's README and file tree show no benchmark; the README calls cost on pi "an open question". Expect "none found" for the exact pair. Report three groups: (A) exact seandavi; (B) other Freehand-style Pi extensions vs plain Pi; (C) Microsoft Freehand vs Pi.

**Missed leads (open these first)**
- B: github.com/SarthakAnil/pi-context-control `ab/RESULTS.md`: stock pi vs extension, Opus/Sonnet 5.5, n=3-9 per arm. Context pruning only, not bash-only.
- B: github.com/mattbarlow-sg/pi-durable-variations `docs/experiment-002.md`, `docs/experiment-003.md`, `docs/experiment-003-results.json`: Pi baseline vs its Pi FreeHand vs upstream.
- B/C: github.com/holybaechu/pi-extensions issues 22 and 37, branch `bench/shellmode-vs-freehand`, `extensions/pi-shellmode/bench/results`: Pi modes vs Microsoft Freehand.
- C: github.com/AnySwarm/anyswarm/issues/387 (Pi vs FreeHand; check for results).
- C: github.com/microsoft/FreeHand/issues/203 (baseline discrepancies).
- Built-in browser captures q01-q03: nwyin on X and Answer Overflow ("I've been able to replicate the results reported in the paper"; a different port, find numbers); Pedro Moratelli, LinkedIn; r/PiCodingAgent threads (read comments for small tests). Sean Davis's LinkedIn chart appears to show the paper's Freehand scores, not pi-freehand: verify.
- Traps: Molin-L/pi-freehand-ext `results.jsonl` is a test **fixture**; LevelUpWorldHub/freehand-ab-harness is synthetic; gardenm/ultimate-freehand's baseline is "Stock Ultimate", not plain Pi.

**Extra names/queries**
- `@seandavi/pi-freehand`, `PI_FREEHAND`, `PI_FREEHAND_TOOLS`, `"[freehand:usage]"`, `"freehand-child"`, `/freehand on`
- `pi-context-freehand`, `pi-freehand-ext`, `@wayne998/freehand-pi`, `@gfgghgftgffg/amox-pi-freehand`, `@kriswill/pi-hand`, `pi-nushell`; repos nwyin, hewliyang, eleqtrizit, eduardobrito21 (all `/pi-freehand`)
- "stock pi" / "default pi" / "bash-only pi" + freehand; pi.dev/packages; READMEs in Chinese (`极简 harness Pi Freehand 对比`)
- GitHub repo search with `created:>2026-11-25`; issues AND comments, branches, `ab/`, `bench/`, `docs/experiment*`

**Cut**
- F1: other threads' .md notes mention seandavi only as "ignored"; skip that grep. HN `pi-freehand` returned 0 hits.
- F0: identity is answered above; spend the time on issues, 7 forks and CHANGELOG.
- F2: give fl4p priority (independent, same model). Its Pi is bash-only with the native prompt: neither stock Pi nor --freehand.

## (a) Could not open
None blocked, but LinkedIn, X and Reddit pages were not opened (seen only as search snippets). One HN call returned non-JSON (my URL encoding); the retry worked. Not checked: papers, boards, captures after q03.

## (b) Queries used
gh api: repo/readme/tree for the repos named above, seandavi issues + forks, xiyanzhou issues. GitHub repo search: "pi freehand", "freehand pi-package", "freehand harness", "freehand agent benchmark", "pi-freehand". gh search issues "pi-freehand"; code "seandavi/pi-freehand". npm search "freehand pi". HN Algolia: "pi-freehand", "pi freehand", "freehand harness". Local grep of ../harness-benchmarks, ../omp-benchmarks.
