# E2a brief: re-read every third-party board (Executor; Claude ladder medium, rung 1)

Objective: capture every non-AA board a ranking uses, in full, for the new release cutoff (O59, O60, O68, O69).
Read first: AGENTS.md "Value scoring" (leaves and source clocks), docs/refresh-and-release.md, and how the last captures
were taken: research/2026-12-03-recapture/third-party/ (README.md, aicd, bughunt, livebench, tbench, tools,
build_coverage.py) and research/2026-12-08-adopt-vulcan-argo/ (vulcan, argo).

Owned files: research/2026-12-17-ember-1-1-admission/third-party/** only. Do not edit data/, valuerank/, tests/, site/.

Boards (each: raw copy, SHA-256, read instant UTC, the source's own last-update date, and a rows.json in the earlier
captures' shape):
- LiveBench 2.0 (valuerank.fetch_livebench logic; Overall and the seven categories).
- Terminal-Bench 4.x on tbench.ai (scripts/scrape-tb4.js logic; this needs a browser: if it can only run with
  Playwright, stop that one board and report it, because the owner's rule is built-in browser only; the Remote Control
  session will read it).
- Bug Hunt Bench: git clone https://github.com/phuryn/bug-hunt-bench, record `git ls-remote` and HEAD, copy
  data/benchmark.json; list every row dated on or after 2026-12-17 (O69 risk).
- VulcanBench Frontier v4 (archived): the board CSV ("Download the board (CSV)" on https://vulcanbench.com/leaderboard.html),
  the page HTML, the repository ls-remote; confirm Muse Ember 1.1's five effort columns (added 2026-12-15).
- Argo-Bench v1.4.3 (TextQL) and AI Coding Daily, as research/2026-12-08-adopt-vulcan-argo/argo and
  research/2026-12-03-recapture/third-party/aicd did (plain HTTPS where the earlier capture used it; if one needs a
  browser, stop that board and report it).
- For each board, list the rows for Muse Ember 1.1 (all efforts), GPT-6.3 Astra and DeepSeek V4.1 Flash 1214 (all
  efforts) and any other model whose row is new since the last capture, in new-rows.md.
Do not decide cohort coverage or missing-leaf searches; E2b does that once the cohort is fixed.

Acceptance: every board captured or explicitly reported as needing the built-in browser; hashes and dates recorded;
README.md in the folder with the method per board. Light checks only. Work limit: 2 hours. Commit (signed, files by
name) under the owned folder only; `git pull --rebase` then push to claude/project-thread-kdy18n. Final message: report
with paths, counts, dates, and open issues.
