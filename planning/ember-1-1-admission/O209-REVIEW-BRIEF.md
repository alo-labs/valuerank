# O209 targeted review brief: v3.13.0 methodology text (r248)

Role: reviewer (read-only Advisor role; do not edit or commit). Ladder: Claude Advisor, high context, rung Fable
Medium (Pi --freehand, thinking medium pinned). Work limit: 45 minutes. Branch claude/project-thread-kdy18n at
d8cb83cc or later. No web, AA or board reads; check claims against the committed files only.

Review research/2026-10-19-methodology-codesign/perplexity/changes-r248.md (the changed-text extract of
draft-r248.src.md) and the v3.13.0 text it summarises: AGENTS.md's v3.13.0 / O236 / O234 / E365 / E366 paragraphs,
the ledger entries O236, E365, E366 (research/2026-10-19-methodology-codesign/ledger.md), the release record and
changelog lines (valuerank/site/changelog.py, valuerank/release.py), and data/price_records.json.

Check, with file evidence:
1. Every number in the changed text matches data/scores.json, data/v3_frozen*.json, data/v3_dual_run*.json,
   data/ranking_summary.json and the research lanes (cutoff 2026-12-17T08:32:22Z; cohort 38 = 16 frontier, 13 near,
   9 retained; Ember 1.1 (max) ranked in ValueRank and Frontier Leaders, listed in AI Coding Daily for lack of an
   Argo-Bench max row; anchors a14 and their lows/highs; rank-change counts; Ember 1.1's headline value 56.6, not the
   superseded 61.4 anywhere).
2. O236 (AI Coding Daily follows the board's 2026-12-06 weights: Laravel 10, React-TS 10, Python 20, Edge 20,
   Improve-Speed 20 = 80 points scaled to 0-100; Bug Finding still out) is stated exactly and applied in code/data.
3. E366 (banded long-context valuation): the four price records match the archived pages in
   research/2026-12-17-ember-1-1-admission/e4e/prices/ (thresholds, multipliers: OpenAI 2x input/cache, 1.5x output
   above 272K; Haiku 5.5 5x above 100K; Muse Ember 1.0 3x above 200K); the text does not overclaim (two equations,
   integrality and bounds; Fable 5.2 stays unverified); it is consistent with E170, E141, E157, E184, O29, O12.
4. E365 (Meta's Muse Code "video creation" note is metering-only: no partition split or flag, disclosed beside the
   O234 route) and the O234 amendment are worded as decided.
5. Any stale text: superseded hold wording, "payload inconsistency", old cutoffs or counts, present-tense claims
   that should be dated.

Report: findings graded Critical/High/Medium/Low with file:line evidence and a suggested fix, plus "checked and
correct" items, at most 700 words, to /Users/shafqat/projects/valuerank-ember11/o209/report.md (not in the repo).
