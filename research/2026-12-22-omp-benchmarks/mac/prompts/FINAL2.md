
---
LANE FINAL. Write a new file report-final.md: a reader-ready rewrite of report.md for someone who has never seen this work. Do NOT change report.md or any other existing file. Scratch notes go in work/final/.

INPUTS: report.md (the reviewed draft; its numbers were found to hold), check.md, work/fix/fix-log.md, and the sources: discovery.md (section 9 for edit benchmarks), discovery2-code.md (section A1 for the AWS fork), discovery2-web.md, discovery3-papers.md, boards.md, verify.md, frontierharness.md, harness-leaderboard.md, ADVISOR.md, work/report/aws-check.txt, work/report/*.json, work/fix/*, captures/. Verify every changed fact against these sources before writing it. Take numbers from report.md or the sources only; invent nothing.

FACTS TO CORRECT
1. Hugging Face harness adapters post compares OMP with an adapter against OMP without one, with no other agent. Remove it from Table A and from the count; list it under "Not counted as tests". Count becomes 13 tests: 11 score both OMP and Pi; 2 (Strands, Firment) score OMP against other agents only. Update the short answer.
2. nwyin sentence: its table gives replace first and hashline second. On OMP's own react-edit benchmark hashline was slightly ahead (Haiku 4.5: 75.0% replace, 76.3% hashline). On nwyin's edit-bench replace was ahead (Haiku 4.5: 73.3% and 72.2%; GPT-5.4-mini: 95.0% and 62.2%). Confirm against discovery.md section 9 and write it correctly.
3. AWS fork: add the limit that the upstream AWS sample repository says "Model names in the published results are indicative placeholders, not the models that were run", and that the fork's files read carry no such notice, so the model names may not be the real models. Source: discovery2-code.md section A1 (quote verbatim from there). Check the run dates in this row against discovery2-code.md and work/report/aws-check.txt and correct them if needed.
4. Composio DeepSeek V4 Flash: the phrase about OMP having the highest comparable pass rate is on Composio's main report page (composio.dev/content/best-agent-harness-deepseek-v4-flash), not on the pi-vs-omp page. It is not a contradiction: Composio says Pi's different reasoning setting and two providers limit a direct comparison. Say that and link both pages (verify in the sources).
5. Strands: the page's own comment lists six substituted cells (1 Claude Code, 4 OMP, 1 Codex). Say six, and that they include the ContextBench cell for all four OMP points (verify in discovery.md around line 107). Drop the 7-against-6 conflict. Say Strands "makes" its harness, not "sells", unless a source file shows a sale.
6. Composio Bench compare page and the Composio Pi against Codex page give different DeepSeek V4 Pro counts: call them two sets of figures that could not be reconciled.

SHORT ANSWER
7. At most 120 words. Add what the tests show against Claude Code and Codex: in no large test is OMP clearly ahead of Claude Code or Codex; it beat both in the two small Composio tests; in the MiniMax test it was within a point of both. Verify each against the tables.

READABILITY
8. Remove every trace of process: the words "lane", "lane count", "coordinator fact", "read for this fix", "captures", any work/... path, any file name with line numbers, "I checked", saved JSON names, and the last sentence about a "first" cell. Keep a short "How this was checked" note: pages read on 22 December 2026 from raw pages or public data files; rows marked "not re-checked" were read only through page summaries.
9. Split Table A in two. Table 1 columns only: Test (linked name), Setup (models, tasks, runs), OMP, Pi, Claude Code, Codex. Table 2 columns: Test, Who ran it, Date, Versions, What limits it (include conflicts of interest). Same order and names in both. Use markdown linked names [Name](url) instead of bare URLs everywhere in the file.
10. Write model names the usual way (e.g. Haiku 4.5, Opus 5, Sonnet 5). Show Harness Leaderboard scores as percentages with one decimal (0.4829 -> 48.3%, intervals likewise), and call the score "average pass rate over the two benchmarks". Explain "group rank" once in plain words. Leave out the vs_head figure.
11. Section 7: one line per kind of unreadable source, without HTTP codes or error strings.
12. Section 4: turn the cost and time prose into one table (Test, Measure, OMP, Pi), with notes only where a number needs one. Say plainly that the Harness Leaderboard is one of the tests where OMP was faster than Pi (1581.0 s against 2146.0 s per trial).

RULES: prose outside tables under 1,000 words (count it and report the count; tables do not count). No em-dashes. Plain English. Keep every other verified fact and number from report.md unless a point above changes it. Keep the section order of report.md (1 short answer, 2 tests with OMP, 3 per-model tables, 4 cost and time, 5 edit-format test, 6 tests with Pi but no OMP, 7 boards with neither and unreadable pages), plus the How this was checked note.
Finally write work/final/final-log.md: one line per point 1-12 with what you did and the source file:line you verified it against, plus the prose word count and `grep -c '—' report-final.md`.

PACING (a first try timed out after 40 minutes of reading without writing anything): within your first 12 minutes write a complete first draft of report-final.md built from report.md and the 12 points, then verify each changed fact and edit the draft in place. Use targeted greps and line ranges, not whole-file reads of large sources. Write work/final/final-log.md before you finish. Your work limit is 50 minutes.
