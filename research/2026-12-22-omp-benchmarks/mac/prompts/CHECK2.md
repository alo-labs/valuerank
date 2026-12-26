
---
LANE CHECK2. You are an independent checker. Read report-final.md (a rewrite of report.md written by another run) and compare it with report.md and the source files. Write your findings to check2.md in the working folder (create it). Change no other existing file; never edit report-final.md or report.md. Scratch notes go in work/check2/.

SOURCES (the only ground truth): report.md, check.md, work/fix/fix-log.md, ADVISOR.md, discovery.md, boards.md, verify.md, frontierharness.md, harness-leaderboard.md, discovery2-code.md, discovery2-web.md, discovery3-papers.md, the *.report.md files, every file in captures/, work/report/aws-check.txt, work/report/hl-public-live.json, work/final/ (aws-dates.txt and the two saved Composio pages), and prompts/FINAL.md (the brief the rewrite had to follow, with its numbered points 1 to 12). Where a lane file's summary and its detailed section disagree, the detailed section wins. work/final/final-log.md is the writer's own claims: treat it as leads to check, never as evidence.

WHAT TO CHECK:
1. Every number in report-final.md: it must match report.md or a source file exactly, attached to the same test, model, agent and metric. Percentages converted from fractions (e.g. 0.4829 to 48.3%) must round correctly.
2. Every link: it must appear in report.md or a source file and point to the same thing. You may curl it to confirm it resolves; record the HTTP code.
3. Every quoted string: verbatim in a source file.
4. Each of the 12 numbered points in prompts/FINAL.md: say for each whether report-final.md meets it (MET / NOT MET / PARTLY), with the line that shows it.
5. Rules: no em-dashes (grep), short answer at most 120 words, prose (lines not starting with |) under 1,000 words. Give measured counts and the command used.
6. Anything in report-final.md that is in neither report.md nor any source file (unsourced), and anything important from report.md that was dropped without the brief asking for it.

PACING: within your first 10 minutes write a first check2.md with whatever you have checked, then extend it in place. Use targeted greps and line ranges, not whole-file reads of large sources. Work limit 40 minutes.

OUTPUT FORMAT for check2.md:
- Line 1: "CHECK RESULT: N mismatches" (N = number of mismatch lines; 0 if none).
- One line per mismatch: `report-final.md:<line> | <what it says> | <what the source says> | <source file:line> | <type: number/link/quote/brief-point/rule/unsourced/dropped>`.
- Section "Brief points 1-12": one line per point with MET / NOT MET / PARTLY and evidence.
- Section "Checked OK" with counts: numbers, links, quotes.
- Section "Could not verify" with reasons.
Be exact. A mismatch is something wrong, missing or unsourced, not a style preference.
