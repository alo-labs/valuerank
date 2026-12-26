Wrote `work/checkchart/check.md` (first line: `CHECK RESULT: 0 mismatches`).

Findings: every number on the page — combined table, stability line (16/12/5/3), all-24 table, small-chart captions/frontiers, notes, and the embedded script DATA — matches `chart/data.json` / `chart/points.json` to rounding; combined indexes and frontiers recompute exactly. All 7 source links return HTTP 200 via `curl -sIL` and are the right page for their test (title/keyword verified on raw HTML, incl. the Composio DeepSeek Pi note). No em-dashes, no people's names, and no external requests (only the 7 navigation hyperlinks and the SVG namespace string). No chart file was edited.

<!-- tool calls: {"bash": 18} -->
