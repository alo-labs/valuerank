Wrote `verify-boards-2.md` (round-1 `verify-boards.md` untouched). Bulk-fetch script and pages are in `work/V1b/` (`fetch.py`, `pages/`, `results.json`, raw READMEs).

Finding: round 1 had already verdicted all 48 `d1-boards`-sourced `###` entries, so the boards remainder was the 2 Tier-E `d1` short-list entries, the 13 known-only board lines, and 12 other-lane standing boards with no round-1 verdict anywhere.

Round-2 verdicts: 27 total — 16 CONFIRMED (incl. Buffon/HarnessRank as Tier-E tools with no published rows; Martian and SnowPR via built-in browser captures adv-06/adv-08), 1 CORRECTED (aarora79 fork: 82.83 is claude-opus-5 under omp on /swe3, Pi 77.62 not found, delta JSON 404), 10 NOT A COMPARISON (incl. Harness Arena Ondemand as-published — `/api/leaderboard` HTTP 404, and OpenCastor adjacent robotics). Snowflake primary curl was HTTP 403, recorded exactly; captures unchanged (63 files).

Slice total across both rounds: 48 + 27 = 75 verdicts. Boards-slice entries still without a verdict: none.

<!-- tool calls: {"bash": 26} -->
