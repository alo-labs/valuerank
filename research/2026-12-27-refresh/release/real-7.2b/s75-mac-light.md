# 7.5 Mac §4 light checks (d2edf105)
- git status --short: only subagent-model-scores.csv modified (lane CSV row); no untracked site/ files.
- README: Version v3.14.0; Plan table renders (Muse Ember 1.1 max at Plan #1, 57.8).
- Built site checked headless (Playwright, routes served from site/ in-process; no HTTP server): / (45 rows), /rankings/ (41), /models/muse-ember-1-1/ (35), /changelog/: all titles carry v3.14.0, og:image present on each, 0 page/console errors, 0 missing assets.
- Full npm run verify: green in a Claude cloud session at the PR 48 head 581895f2, and CI run 52288736618 green with 100.00% Python coverage (verify-cloud-581895f2.md); the earlier run at 7523d824 is in verify-cloud-7523d824.md.
