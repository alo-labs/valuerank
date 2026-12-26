# FIX2 log

File edited: report-final.md only. Baseline for diff: work/final/report-final.pre-fix2.md

## Edit 1: line 119 (AWS fork, Opus 5 row)

Change: note cell "Bedrock metered rows only." to "Bedrock metered rows only; dollars derived from hardware time are not comparable across rows."

Source: report.md:88: "AWS fork, Bedrock metered rows only (hardware derived dollars are not comparable across rows): per task cost 11.95 dollars for OMP against 5.83 dollars for Pi on Opus 5, 4.6715 against 2.31 dollars on Sonnet 5, and 0.7648 against 0.54 dollars on Haiku 4-5, each over 21 tasks in one run (OMP Sonnet and Haiku per-task costs are printed as "mean_cost_per_task" 4.6715 and 0.7648 in gh raw docs/metrics/pareto-frontier-omp-swe3.json at ref abdc7c80f5af, read for this fix and saved as work/fix/aws-pareto-omp-fresh.json). The FP8 pair interval includes zero: "the paired per-task delta is +2.22 with sd 8.27, a 95% confidence interval of -1.32 to +5.75, and codex ahead on 11 of 21 tasks" (Codex 61.45 against OMP 59.23; gh raw do-not-include/README.md at the same ref heads that column "Tokens/task", with 4,850,652 for Codex against 10,186,260 for OMP)."

Before (line 119):
| AWS fork, Opus 5 | Cost per task | $11.95 | $5.83 | Bedrock metered rows only. |

After (line 119):
| AWS fork, Opus 5 | Cost per task | $11.95 | $5.83 | Bedrock metered rows only; dollars derived from hardware time are not comparable across rows. |

Pipes before: 6  Pipes after: 6

## Edit 2: line 49 (AWS fork note)

Change: "Dataset, skill, judge" to 'Dataset ("mcp-gateway-registry-v2"), skill ("swe3"), judge'

Source: work/report/aws-check.txt:15: "- Dataset (scope): "mcp-gateway-registry-v2" in all 6 omp/pi run-summaries and both FP8 summaries."
Source: work/report/aws-check.txt:16: "- Skill: "swe3" in all 8 run-summaries and in all 8 sampled metrics.json files."

Before (line 49):
**AWS fork note.** Dataset, skill, judge ("openai.gpt-5.6-sol" via "codex-exec", high effort), repo ref "1.23.0" and per-task refs are identical on both sides, and 76.97 is a printed row ("| claude-sonnet-5 | 76.97 | 21/21 |"), not derived. Serving instance and context window differ. The fork's page warns "Different task sets and harnesses, so the scores here do not compare with it." Because the data match, the pair stays in the count, with that warning and the placeholder caveat in Table 2.

After (line 49):
**AWS fork note.** Dataset ("mcp-gateway-registry-v2"), skill ("swe3"), judge ("openai.gpt-5.6-sol" via "codex-exec", high effort), repo ref "1.23.0" and per-task refs are identical on both sides, and 76.97 is a printed row ("| claude-sonnet-5 | 76.97 | 21/21 |"), not derived. Serving instance and context window differ. The fork's page warns "Different task sets and harnesses, so the scores here do not compare with it." Because the data match, the pair stays in the count, with that warning and the placeholder caveat in Table 2.

Pipes before: 4  Pipes after: 4

## Edit 3: line 43 (Strands row, Table 2 Versions cell)

Change: "Not stated on the page" to "Not stated in the blog post or its embedded sheet"

Source: report.md:23: "| Strands Harbor analysis, https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice | Strands (AWS) | 2026-10-13, snapshot 2026-09-17 | 12 models claimed, 9 in plotted subset | About 94,000 trials claimed over 8 benchmarks, per cell counts not given | Per model means in section 3 | not tested | Per model means in section 3 | Per model means in section 3 | Unstated in lane reads | Strands sells its harness, which wins its own comparison. Only Terminal-Bench 2.1 of the two coding benchmarks is inside the plotted six averages, and only inside the averages. Costs are measured where captured, else inferred, with substituted cells (lane count 7, quoted embed comment enumerates 6; see section 3). |"

Before (line 43):
| [Strands Harbor analysis](https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice) | Strands (AWS) | Posted 2026-10-13, data snapshot 2026-09-17 | Not stated on the page | Strands makes its own harness, which wins its own comparison. Terminal-Bench 2.1 is the only coding benchmark inside the six averages, and only inside the averages. Costs are "measured where captured, else inferred". Six cells are substituted from another sheet (1 Claude Code, 4 OMP, 1 Codex), including the ContextBench cell for all four OMP points. |

After (line 43):
| [Strands Harbor analysis](https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice) | Strands (AWS) | Posted 2026-10-13, data snapshot 2026-09-17 | Not stated in the blog post or its embedded sheet | Strands makes its own harness, which wins its own comparison. Terminal-Bench 2.1 is the only coding benchmark inside the six averages, and only inside the averages. Costs are "measured where captured, else inferred". Six cells are substituted from another sheet (1 Claude Code, 4 OMP, 1 Codex), including the ContextBench cell for all four OMP points. |

Pipes before: 6  Pipes after: 6

## Grep verification (new strings present in report-final.md)

```
119:| AWS fork, Opus 5 | Cost per task | $11.95 | $5.83 | Bedrock metered rows only; dollars derived from hardware time are not comparable across rows. |
49:**AWS fork note.** Dataset ("mcp-gateway-registry-v2"), skill ("swe3"), judge ("openai.gpt-5.6-sol" via "codex-exec", high effort), repo ref "1.23.0" and per-task refs are identical on both sides, and 76.97 is a printed row ("| claude-sonnet-5 | 76.97 | 21/21 |"), not derived. Serving instance and context window differ. The fork's page warns "Different task sets and harnesses, so the scores here do not compare with it." Because the data match, the pair stays in the count, with that warning and the placeholder caveat in Table 2.
43:| [Strands Harbor analysis](https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice) | Strands (AWS) | Posted 2026-10-13, data snapshot 2026-09-17 | Not stated in the blog post or its embedded sheet | Strands makes its own harness, which wins its own comparison. Terminal-Bench 2.1 is the only coding benchmark inside the six averages, and only inside the averages. Costs are "measured where captured, else inferred". Six cells are substituted from another sheet (1 Claude Code, 4 OMP, 1 Codex), including the ContextBench cell for all four OMP points. |
```

## Grep verification (old strings absent)

```
old119: no match
old49: no match
old43: no match
```

## Pipe counts

Before (work/final/report-final.pre-fix2.md):
```
43: pipes=6
49: pipes=4
119: pipes=6
```

After (report-final.md):
```
43: pipes=6 :: | [Strands Harbor analysis](https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice) | Strands (AWS) | Posted 2026-10-13, data snapshot 2026-09-17 | Not stated in the blog post or its embedded sheet | Strands makes its own harness, which wins its own comparison. Terminal-Bench 2.1 is the only coding benchmark inside the six averages, and only inside the averages. Costs are "measured where captured, else inferred". Six cells are substituted from another sheet (1 Claude Code, 4 OMP, 1 Codex), including the ContextBench cell for all four OMP points. |
49: pipes=4 :: **AWS fork note.** Dataset ("mcp-gateway-registry-v2"), skill ("swe3"), judge ("openai.gpt-5.6-sol" via "codex-exec", high effort), repo ref "1.23.0" and per-task refs are identical on both sides, and 76.97 is a printed row ("| claude-sonnet-5 | 76.97 | 21/21 |"), not derived. Serving instance and context window differ. The fork's page warns "Different task sets and harnesses, so the scores here do not compare with it." Because the data match, the pair stays in the count, with that warning and the placeholder caveat in Table 2.
119: pipes=6 :: | AWS fork, Opus 5 | Cost per task | $11.95 | $5.83 | Bedrock metered rows only; dollars derived from hardware time are not comparable across rows. |
```

Pipe counts unchanged on lines 43, 49 and 119. No em-dash (U+2014) in any edited line; checked in the edit script.

## Diff confirmation

Command: diff work/final/report-final.pre-fix2.md report-final.md

```
43c43
< | [Strands Harbor analysis](https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice) | Strands (AWS) | Posted 2026-10-13, data snapshot 2026-09-17 | Not stated on the page | Strands makes its own harness, which wins its own comparison. Terminal-Bench 2.1 is the only coding benchmark inside the six averages, and only inside the averages. Costs are "measured where captured, else inferred". Six cells are substituted from another sheet (1 Claude Code, 4 OMP, 1 Codex), including the ContextBench cell for all four OMP points. |
---
> | [Strands Harbor analysis](https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice) | Strands (AWS) | Posted 2026-10-13, data snapshot 2026-09-17 | Not stated in the blog post or its embedded sheet | Strands makes its own harness, which wins its own comparison. Terminal-Bench 2.1 is the only coding benchmark inside the six averages, and only inside the averages. Costs are "measured where captured, else inferred". Six cells are substituted from another sheet (1 Claude Code, 4 OMP, 1 Codex), including the ContextBench cell for all four OMP points. |
49c49
< **AWS fork note.** Dataset, skill, judge ("openai.gpt-5.6-sol" via "codex-exec", high effort), repo ref "1.23.0" and per-task refs are identical on both sides, and 76.97 is a printed row ("| claude-sonnet-5 | 76.97 | 21/21 |"), not derived. Serving instance and context window differ. The fork's page warns "Different task sets and harnesses, so the scores here do not compare with it." Because the data match, the pair stays in the count, with that warning and the placeholder caveat in Table 2.
---
> **AWS fork note.** Dataset ("mcp-gateway-registry-v2"), skill ("swe3"), judge ("openai.gpt-5.6-sol" via "codex-exec", high effort), repo ref "1.23.0" and per-task refs are identical on both sides, and 76.97 is a printed row ("| claude-sonnet-5 | 76.97 | 21/21 |"), not derived. Serving instance and context window differ. The fork's page warns "Different task sets and harnesses, so the scores here do not compare with it." Because the data match, the pair stays in the count, with that warning and the placeholder caveat in Table 2.
119c119
< | AWS fork, Opus 5 | Cost per task | $11.95 | $5.83 | Bedrock metered rows only. |
---
> | AWS fork, Opus 5 | Cost per task | $11.95 | $5.83 | Bedrock metered rows only; dollars derived from hardware time are not comparable across rows. |
exit:1
```

Diff shows changes on lines 43, 49 and 119 only; no other lines changed.

Unified diff:

```
--- work/final/report-final.pre-fix2.md	2026-12-23 03:02:57
+++ report-final.md	2026-12-23 03:04:03
@@ -40,13 +40,13 @@
 | [SoL-Pi paper, Table 1](https://arxiv.org/abs/2609.20519) | Paper authors | 2026-09-17 | Not stated | The authors built SoL-Pi, a Pi-based harness, and it wins their Table 1. Claude Code appears only in their Table 2 with Opus 5. |
 | [Composio Kimi K3 test](https://composio.dev/content/best-ai-agent-harnesses) | Composio (the run owner's Reddit post repeats the numbers) | 2026-08-04 | Not stated | One test only. The Korean page, deuts.org and the Reddit post repeat these numbers. Tasks use Composio MCP tools, and Composio sells tool integration. |
 | [Composio DeepSeek V4 Flash test](https://composio.dev/content/best-agent-harness-deepseek-v4-flash) | Composio | Report 2026-08-11; pi-vs-omp page 2026-09-01 | Not stated | Pi ran on high reasoning, not max, and 24 of 30 Pi trials used the official DeepSeek API. Composio's main report page (the linked test) says "OMP had the highest comparable pass rate" while its table puts Pi first (66.7% against 56.7%). This is not a contradiction: the same page says Pi "used a different reasoning setting, and it used two model providers. This limits a direct comparison." The OMP and Pi rows are repeated on the [pi-vs-omp page](https://composio.dev/content/pi-vs-omp), which carries the high-reasoning and API warning but not the "highest comparable" sentence. |
-| [Strands Harbor analysis](https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice) | Strands (AWS) | Posted 2026-10-13, data snapshot 2026-09-17 | Not stated on the page | Strands makes its own harness, which wins its own comparison. Terminal-Bench 2.1 is the only coding benchmark inside the six averages, and only inside the averages. Costs are "measured where captured, else inferred". Six cells are substituted from another sheet (1 Claude Code, 4 OMP, 1 Codex), including the ContextBench cell for all four OMP points. |
+| [Strands Harbor analysis](https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice) | Strands (AWS) | Posted 2026-10-13, data snapshot 2026-09-17 | Not stated in the blog post or its embedded sheet | Strands makes its own harness, which wins its own comparison. Terminal-Bench 2.1 is the only coding benchmark inside the six averages, and only inside the averages. Costs are "measured where captured, else inferred". Six cells are substituted from another sheet (1 Claude Code, 4 OMP, 1 Codex), including the ContextBench cell for all four OMP points. |
 | [Firment record](https://github.com/MoRiv447/Firment/blob/main/BENCHMARK.md) | Firment authors | 2026-08-07 | Not stated | Small vendor record. Firment's own agent scores 4.95 and OMP is last of four. |
 | [YouTube race](https://www.youtube.com/watch?v=aDHajKImwEw) | Video author | 2026-12-10 | Pi 1.8.0, OMP 19.4.9, OpenCode 2.5.0 | All three pass everything, so only time, cost and tokens separate them. |
 | [Orbi micro test](https://orbi.build/zh/blog/pi-vs-oh-my-pi/) | Orbi blog author | 2026-11-23 | Pi 1.6.0, OMP 19.1.0 | One small task. The author states it cannot show who writes better code on hard tasks. |
 | [AI Tech Insights Notebook](https://aitechinsights.net/posts/benchmarking-agentic-coding-harnesses-a-comparative-analysis/) | Blog author | 2026-10-01 | Not stated | Weak reporting. The same page also gives 96% for Pi and 97% for Codex, which cannot be reconciled with 29/29. Both figures are recorded as a conflict. |
 
-**AWS fork note.** Dataset, skill, judge ("openai.gpt-5.6-sol" via "codex-exec", high effort), repo ref "1.23.0" and per-task refs are identical on both sides, and 76.97 is a printed row ("| claude-sonnet-5 | 76.97 | 21/21 |"), not derived. Serving instance and context window differ. The fork's page warns "Different task sets and harnesses, so the scores here do not compare with it." Because the data match, the pair stays in the count, with that warning and the placeholder caveat in Table 2.
+**AWS fork note.** Dataset ("mcp-gateway-registry-v2"), skill ("swe3"), judge ("openai.gpt-5.6-sol" via "codex-exec", high effort), repo ref "1.23.0" and per-task refs are identical on both sides, and 76.97 is a printed row ("| claude-sonnet-5 | 76.97 | 21/21 |"), not derived. Serving instance and context window differ. The fork's page warns "Different task sets and harnesses, so the scores here do not compare with it." Because the data match, the pair stays in the count, with that warning and the placeholder caveat in Table 2.
 
 **Not counted as tests:**
 
@@ -116,7 +116,7 @@
 | FrontierHarness v1.0 | Median cost per pass | $4.75 | $2.43 | Medians: do not compare with v1.1 averages. The 17/30 against 18/30 gap is one task. |
 | FrontierHarness v1.0 | Median time | 6m 46s | 7m 33s | OMP faster. |
 | MiniMax | Candidate tokens per task | 23.82M | 17.35M | Paired intervals cover only MiniMax's own harness, e.g. "−0.05 pt [−3.93, +3.76] vs. oh-my-pi" and "ΔQ = −0.59 pt [−3.65, +2.46] vs. Claude Code". No OMP against Pi interval. |
-| AWS fork, Opus 5 | Cost per task | $11.95 | $5.83 | Bedrock metered rows only. |
+| AWS fork, Opus 5 | Cost per task | $11.95 | $5.83 | Bedrock metered rows only; dollars derived from hardware time are not comparable across rows. |
 | AWS fork, Sonnet 5 | Cost per task | $4.6715 | $2.31 | OMP figure printed as "mean_cost_per_task" in the fork's data file. |
 | AWS fork, Haiku 4.5 | Cost per task | $0.7648 | $0.54 | Same. |
 | AWS fork, FP8 pair | Tokens per task | 10,186,260 | not run | OMP against Codex, not Pi (Codex used 4,850,652): "the paired per-task delta is +2.22 with sd 8.27, a 95% confidence interval of -1.32 to +5.75, and codex ahead on 11 of 21 tasks" (Codex 61.45, OMP 59.23). |
```
