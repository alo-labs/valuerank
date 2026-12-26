
---
LANE FIX. Correct report.md using check.md. report.md was written by one run and checked by another; check.md lists mismatches, one per line, then "Could not verify" items. Edit report.md in place (it is the one file you may change; first copy it to work/fix/report.before-fix.md). Change no other existing file. Scratch notes go in work/fix/.

SOURCES (ground truth): ADVISOR.md, discovery.md, boards.md, verify.md, frontierharness.md, harness-leaderboard.md, discovery2-code.md, discovery2-web.md, discovery3-papers.md, the *.report.md files, every file in captures/, every file in work/report/ (the REPORT run's own fresh curl/gh reads, e.g. work/report/hl-api-index-live.json, hl-public-live.json, aws-check.txt), and prompts/REPORT.md (the brief).

FOR EACH MISMATCH LINE in check.md:
- First look for the value in all sources above, including work/report/*.json (the checker did not search work/report/ JSON). If the exact value is there, keep it and add its source and how it was read (for example "curl of /api/index on 2026-12-22, saved as work/report/hl-api-index-live.json"). If not there, you may re-read it once with curl from the same public URL; if it then matches, keep it and cite that read. Otherwise remove the number or replace it with the sourced value.
- Quotes: make every quoted string verbatim from its source (use the exact source wording, mark any cut with "..."), or turn it into an unquoted paraphrase.
- Own arithmetic: mark every derived value "(my arithmetic: a / b)".
- Length: bring prose (lines outside tables) to at most 1,800 words by cutting repetition, without losing any required fact from prompts/REPORT.md. Tables may stay as they are.
FOR "Could not verify" items: resolve each from sources if you can (e.g. count the Strands substituted cells and state the sourced count, give the DuckDuckGo code with the query it belongs to, drop the unsourced "open" adjective or source it, fix or remove the unclear closing phrase, label the AWS FP8 column only as its source labels it). If one cannot be resolved, state the uncertainty briefly in the report.

Keep the brief's rules: plain English, no em-dashes, section order 1 to 7, test count equal to Table A rows (OMP+Pi tests separated from OMP-with-other-agents tests).
Finally write work/fix/fix-log.md: one line per check.md item with what you did (kept+sourced / corrected / removed / unresolved) and the source file:line. Report the final `wc -w report.md` and the prose-only word count.
