`report-final.md` is written. `report.md` and every other existing file are unchanged.

- **Counts:** the prose outside tables is 850 words, under the 1,000 limit. The short answer is 99 words. `grep -c '—'` returns 0.
- **Point 1:** the Hugging Face adapters post is out of the tables and the count. It now sits under "Not counted as tests". The count is 13 tests: 11 score both OMP and Pi, and 2 (Strands, Firment) score OMP against other agents only.
- **Point 2:** the nwyin sentence now says replace is listed first and hashline second. Hashline was slightly ahead on OMP's react-edit benchmark, and replace was ahead on nwyin's edit-bench.
- **Point 3:** the AWS row carries the upstream "indicative placeholders" quote and notes that the fork's files have no such notice. I re-read the run files from GitHub for the dates. The OMP and Pi pairs were judged 27 to 31 August 2026, and the FP8 pair on 10 and 11 September 2026. The draft's "Aug to Sep" is now exact.
- **Point 4:** I fetched both Composio pages again. The "highest comparable" sentence is on the main DeepSeek V4 Flash report and not on pi-vs-omp. I wrote it up as not a contradiction, and both pages are linked.
- **Point 5:** Strands now says six substituted cells, including the ContextBench cell for all four OMP points. It says Strands "makes" its harness.
- **Point 6:** the two Composio DeepSeek V4 Pro sets of figures are called two sets that could not be reconciled.
- **Short answer:** it says OMP is not clearly ahead of Claude Code or Codex in any large test. OMP beat both in the two small Composio tests. In the MiniMax test it was within a point of both. Each claim matches the tables.
- **Other changes:** I made the readability changes in points 8 to 12. Section 4 is one table with a Note column.

I added one number beyond the 12 points: the FrontierHarness v1.0 median time (6m 46s for OMP, 7m 33s for Pi), so the Section 4 table shows where OMP was faster. Its source is `frontierharness.md:339-340`.

The log with sources for each of the 12 points is `work/final/final-log.md`. `work/final/` also holds the scratch fetches (`aws-dates.txt` and the two Composio pages).

<!-- tool calls: {"bash": 28, "write": 1} -->
