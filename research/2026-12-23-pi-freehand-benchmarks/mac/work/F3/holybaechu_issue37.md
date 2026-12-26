This PR shortens the text Shellmode itself writes (2.0.0) and reports two earlier, negative A/Bs for #22. What other commands print is unchanged.

## Fewer tokens in Shellmode's own text

| | 1.0.0 | 2.0.0 |
|---|---|---|
| `shellmode <group> --list`, mean over the MCP servers of 40 AutomationBench tasks | 1,084 tokens | 715 (-34%) |
| `shellmode <group> <tool> --help`, the first tool of each | 155 | 106 (-32%) |
| Shellmode's section with one MCP server | 234 | 216 (-8%) |
| Shellmode's section with only Pi's `read`, as in the coding tasks | 216 | 31 (-86%) |

- `--list` used to name most flags twice, in the synopsis and in a hint. Each is now stated once.
- In every recorded AutomationBench run, the server connected after the first request and Pi sent the whole bash description (about 1,500 characters) again. The server's line is now there from the first request on and never changes.
- Pi's `mcp_servers` and `codemode` sections are left out once the description lists their servers.
- JSON views indent by one space, about 2% fewer tokens in the recorded results. The line after cut output names its file once.

The counts use OpenAI's `o200k_base` tokenizer as a stand-in for Claude's, on tool schemas from recorded runs. **No model has run 2.0.0 yet**, so its effect on cost and solves is unknown. It is a major version because 1.0.0 promised a stable `--list` and `--help`.

The commits were reworded to pass the commit check. Each names its original SHA, which the benchmark reports cite.

# The two A/Bs

Both changes made no useful difference and are reverted here. #22 stays open.

## What was tested

Reading the Opus transcripts behind #22:
- **MCP tasks:** 18 of Shellmode's 19 failed runs, on the tasks where Freehand solved more, were judgment errors. Pi's default arm makes them as well: it solved 39 runs, the same as Shellmode. One failure was Shellmode's own: about 400 background calls whose errors `2>&1 | grep` hid.
- **ShellBench:** most of the extra cost was cache writes. Shellmode's runs printed 29% more tool output than Freehand's.

The candidate (17e3a9a, reverted in 17c1831) added two lines to the shell description:
- `Run a few at a time, and keep their stderr: a loop that hides it hides failed calls.`
- `Everything a command prints stays in context for the rest of the session: check sizes first, and read large files and results in parts.`

There were four preregistered experiments, each with three arms (candidate, `v1` = pi-shellmode@1.0.0, Freehand) and 3 reps. The AutomationBench tasks are new (`generate.py fresh2`, continuing `pick_fresh`'s seeded order); the coding tasks are the same 20 confirm tasks as before.

## Results: candidate against v1 (the preregistered question)

| | Sonnet 5.5 | Opus 5.5 |
|---|---|---|
| 40 new AutomationBench tasks | R 1.002, p 0.88; solved 44 vs 46 | **R 1.090, p 0.006**; solved 66 vs 64 |
| 20 SWE-rebench + ShellBench tasks | R 0.980, p 0.56; solved 38 vs 37 | R 1.030, p 0.40; solved 49 vs 52 |

By the preregistered rule, all four are no difference. On Opus MCP the change cost 9% more, just under the 1.10 LOSS threshold, so it is not shipped.

Against Freehand, the candidate's Opus MCP solved gate passes (66 vs 73, p 0.095), while v1's fails (64 vs 73, p 0.039). The candidate and v1 differ by only 2 solves, so this is noise around the threshold, not a fix.

## 1.0.0 against Freehand (a second sample, not preregistered)

| | Sonnet 5.5 | Opus 5.5 |
|---|---|---|
| AutomationBench | R 0.757, p < 0.0001; 46 vs 39 | R 0.744, p < 0.0001; 64 vs 73, gate p 0.039 |
| SWE-rebench + ShellBench | R 1.179, p 0.003; 37 vs 33 | R 1.132, p 0.008; 52 vs 47 |

This repeats both gaps in #22 on new MCP tasks. On the coding tasks, Freehand is now significantly cheaper on both models; previously the difference was R 1.082 with p 0.09 on Opus. The main README describes this run and says that this comparison was not preregistered.

## Deviation

The laptop suspended from 19:02 to 20:08 KST, so three `hugegraph-3037` r3 runs in the Opus coding experiment (one per arm) were recorded as agent timeouts. They were reclassified as infra errors and rerun, and all three solved. The details are in [the report](extensions/pi-shellmode/bench/results/ab-confirm-opus-5-5-issue-22/report.md#deviation).




## Second A/B: a footer on each shell result (also negative, also reverted)

A closer look at the 1.0.0 vs Freehand coding runs showed the gap is fatter turns, not more turns. Pi made 6–11% fewer model calls than Freehand, but Shellmode's results were 24% larger, and cache writes and reads were 58–80% of the dollar gap. Freehand's model capped more of its reads. Freehand shows `[exit N, Ts]` after each result and adds a per-turn status line; Pi shows neither.

So a61e423 (reverted in de6bcc7) ended each shell result with `[exit 0 · 0.3s · 2.1k chars]`. This was preregistered the same way as the first A/B, with 40 new AutomationBench tasks (`generate.py fresh3`, generalized as `pick_fresh_set`; `fresh2.txt` regenerates unchanged).

| candidate vs v1 | Sonnet 5.5 | Opus 5.5 |
|---|---|---|
| AutomationBench | R 1.015, p 0.24; 51 vs 49 | R 1.011, p 0.64; 62 vs 59 |
| SWE-rebench + ShellBench | R 0.903, p 0.30; **gate FAIL**, 30 vs 39 (p 0.006) | **R 1.075, p 0.022**; 43 vs 44 |

The mechanism never engaged: Opus ShellBench commands capped 52% of the time, against 57% for v1, and output size stayed about the same. Sonnet's lost solves are spread over 4 SWE-rebench tasks. Two Opus candidate runs were given up after three infra errors and are excluded, as the preregistration says.

A third sample of 1.0.0 against Freehand (not preregistered): on AutomationBench, R 0.755 on Opus (59 vs 63 solved, gate p 0.145) and R 0.701 on Sonnet (49 vs 50). On coding, R 1.108 on Opus (p 0.016) and R 1.112 on Sonnet (p 0.048). The main README now summarizes both later samples.

Refs #22

