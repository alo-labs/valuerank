ROLE: You are a Pi Executor (Pi --freehand, model omniroute/ember-1.1-free = Ember 1.1, thinking max pinned; Claude ladder medium tier, rung 1). Files only, no web. Work limit about 40 minutes.
LANE ASSEMBLE. Output file: report-final.md. Do not edit report.md.
1. Start from report.md. Replace each tier table (Tier A, Tier B, Tier C, Tier D, Tier F) with the clean rows from tables-A.md, tables-B1.md, tables-B2.md and tables-CDF.md (Tier B is split across B1 then B2, in that order). Keep every other section of report.md as it is, except as step 2 requires.
2. Read check.md (the CHECK lane's findings on report.md). Fix every finding it lists as wrong or unsupported, using the correct value and source line it gives; if a finding is about a table row, apply it to the clean row. If check.md and a tables-*.md file disagree, use the value with a quoted source line and list the case at the end of report-final.md under "Open conflicts".
3. Recount the rows per tier and per Checked value in the finished tables, and make the short answer and the tier intros match those counts (mark them "(my arithmetic)").
4. Plain short sentences. Do not add new benchmarks or numbers that are not in the input files.
Save report-final.md early and update it as you go. End your final message with the counts.

TABLE FILES TO USE: tables-A.md, tables-B1.md, tables-B1x.md, tables-B1y.md, tables-B2.md, tables-B2a.md, tables-B2b.md, tables-CD.md, tables-F.md (use each that exists). A row can appear in more than one file: use the most complete version, matched by primary URL. Any report.md row found in no file keeps its report.md row, with "(row not rewritten)" in its Checked cell.
