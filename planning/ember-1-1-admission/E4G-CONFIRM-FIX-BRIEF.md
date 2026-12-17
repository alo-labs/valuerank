# E4g brief: fold the O209 confirmation round of r248 / v3.13.0

Role: Executor. Ladder: Claude medium, rung 1 = Ember 1.1 Max (Pi --freehand, omniroute/ember-1.1-free, effort max
pinned). Work limit: 90 minutes. Branch claude/project-thread-kdy18n (87add49e or later), fresh clone; PR 46 is open.
No AA, board or web reads; regen pinned to 2026-12-17T08:32:22Z (e4c/regen.sh); no anchor re-freeze. Light tests only
(touched modules); the Orchestrator reruns the full suites in the cloud. Verify each finding first; rebut with evidence
if wrong. Findings: research/2026-12-17-ember-1-1-admission/o209/CONFIRM-r248.md.

1. High: draft-r248.src.md:92 (O230/O231 paragraph) renders "the Frontier Leaders ranking 8 ... is below E41's floor
   again, so its labels are withheld (O187)", contradicting scores.json v3Tracks.max (n 8 = minRows, defined, labelGate
   null). Freeze that paragraph's counts as literals (28/7/14 at O230) and say the ranking "was below E41's floor and its
   labels were withheld until the 2026-12-17 re-capture". Re-render the draft and both perplexity copies with
   perplexity/tools/ (no hand edits).
2. Medium: data/previous_ranking_coverage.json pins v3.9.0, but O166 compares with the previous release, v3.12.0
   (origin/main data/scores.json rankingCoverage: max 7 of 31, aicd 14 of 31, common 28 of 31). Roll the pin to v3.12.0
   from origin/main's committed scores.json (cite the commit), restore the rankingCoverage.previous* placeholders at
   draft :179 instead of the hard-coded literal, regenerate, and add one ledger line under E366/v3.13.0. TDD: a test
   that the pin's version equals the previous release in valuerank/site/changelog.py or release history (fails first).
3. Low: draft :63 E253 sentence: add {{common:anchorVersion}} so all three anchor objects are named.
4. Low: data/price_records.json `review`: move "(eleven banded ... plus the three Claude Fable 5.2 ...)" to follow
   "fourteen" so the Fable rows do not read as reconciled.
5. Low: add the M5(c) caveat (at 2x/1.5x any whole-token cost solves to an integer, so the six OpenAI banded rows,
   GPT-6 Luna x4 and GPT-6.1 Sol x2, are tested by the bounds only) to ledger E366 and price_records.json `review`; in
   draft :58 name those six rows instead of "those six OpenAI banded rows".

Then `python3 -m valuerank.draft_figures check`; report per item in research/2026-12-17-ember-1-1-admission/e4g/REPORT.md
with TDD-LOG.md; signed commit by name; pull --rebase; push.
