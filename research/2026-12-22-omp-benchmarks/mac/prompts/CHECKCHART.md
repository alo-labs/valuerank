# Task: check the chart page (read-only, 10 minutes)

Model: Ember 1.1, effort Max (Claude medium ladder, first rung). Work limit: 10 minutes. Do not edit chart/index.html or any chart/ file.

Inputs: chart/index.html (the page), chart/data.json (24 records), chart/points.json (combined values), chart/data-notes.md.

Check, in this order, and stop at the time limit with what you have:
1. Every number shown on the page (combined table, all-24 table, small-chart axis labels, the stability line, the notes, the data embedded in the page script) matches data.json or points.json, allowing only rounding. List each mismatch with the page text and the file value.
2. Each source link on the page returns HTTP 200 (curl -sIL, no sign-in) and is the right page for that test.
3. The page has no em-dashes, no people's names and no outside requests (no external script, font, image or stylesheet).

Write work/checkchart/check.md. Its first line must be exactly "CHECK RESULT: N mismatches" (N = count). Then the list, then a line "Could not check:" with anything left.
