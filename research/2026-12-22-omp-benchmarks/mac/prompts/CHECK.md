
---
LANE CHECK. You are an independent checker. Read report.md (the final report, written by another run) and compare it with the source files. Write your findings to check.md in the working folder (create it). Change no other existing file, and never edit report.md. Scratch notes go in work/check/.

SOURCES (the only ground truth): ADVISOR.md, discovery.md, boards.md, verify.md, frontierharness.md, harness-leaderboard.md, discovery2-code.md, discovery2-web.md, discovery3-papers.md, the *.report.md files, every file in captures/, work/report/aws-check.txt, and prompts/REPORT.md (the brief the report had to follow). Where a lane file's summary and its detailed section disagree, the detailed section wins.

WHAT TO CHECK:
1. Every number in report.md (scores, counts, costs, tokens, times, dates, versions, margins, task/run counts, ranks or groups). Find it in a source file. It must match exactly, and it must be attached to the same test, model, agent and metric there.
2. Every link (URL) in report.md. It must appear in a source file and point to the same thing the report says. You may also curl a link to confirm it resolves; record the HTTP code.
3. Every quoted string in report.md. It must appear verbatim in a source file.
4. The brief's specific required facts (prompts/REPORT.md): ties and groups, margins, the cost exception, the OMP-leads cases, SoL-Pi numbers, the AWS fork numbers and the quoted warning, conflicts of interest in Table A, the test count matching the Table A rows (OMP+Pi tests separated from OMP-with-other-agents tests), and the v1.0 median vs v1.1 average rule.
5. Brief rules: plain English, no em-dashes, length 1,200 to 1,800 words (report the measured count from `wc -w report.md` and say whether tables appear to account for the excess), section order as the brief lists.
6. Claims with no source at all (a number, test or fact that appears in no source file).

OUTPUT FORMAT for check.md:
- Line 1: "CHECK RESULT: N mismatches" (N = number of mismatch lines below; write 0 if none).
- Then one line per mismatch: `report.md:<line> | <what report says> | <what the source says> | <source file:line> | <type: number/link/quote/brief-rule/unsourced>`.
- Then a section "Checked OK" with counts: numbers checked, links checked, quotes checked, required facts checked.
- Then a section "Could not verify" listing items you could not find either way, with the reason.
Be exact. A mismatch is something wrong, missing or unsourced, not a style preference.
