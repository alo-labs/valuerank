# Round 32 review — PLAN.md revision 39 (rev38→39 diff only)

Verified directly: reproduced the lint pre-check (exactly 5 problems: 43, 44, 55 once each, 162 twice); r248:55 sentence 17 is one `_SENTENCE` unit holding both Haiku 5.5 mentions; `git grep` gives 110 files / 86 under `site/`; the 2026-12-26 v4 page contains no "archiv…" text at all (2026-12-17 had the banner div and "(archived)" title); v5-status headers show HTTP 307 to `/leaderboard.html` at 2026-12-27T02:38:00Z.

## t31 verdicts

- #1 fixed
- #2 fixed
- #3 fixed
- #4 fixed
- #5 fixed
- #6 fixed
- #7 fixed

## New objections

1. **PLAN.md:332, :344, :348, :409-410 (6a line 80 / red test / O209 enumeration / 7.2c amend list).** Problem: a second present-tense VulcanBench sentence exists at r248:92 — "runs v4 only on request; the v5 board is draft data, marked not to be cited…" — in the O230 adoption bullet, and no rev39 list names it: the rewrite instruction covers only line 80, the grep enumeration at :348 (cohort/departed model names + today/now/at this release/since O) matches neither that sentence nor any benchmark name, and the 7.2c amend list covers only r249:80. The "dated history allowed" gloss (:344) can also be read at paragraph level (the bullet is headed by the 2026-12-08 O230 decision), exempting a sentence that states current board behaviour. Rule broken: "no present-tense 'only on request'" (PLAN.md:344). Suggested fix: add r248:92's sentence to the 6a rewrite and 7.2c amend lists, add the banned phrases/benchmark names to the :348 grep, and state the dated-history allowance is per sentence. **Severity: Low.**
2. **PLAN.md:335 (lint pre-check call).** Problem: the recipe passes a bare `release_day`, but in `draft_figures.py` that name is the function at :604, while `lint` (:552) expects a string and `check` (:848) passes `release_day(scores)`; transcribed literally it raises `TypeError` in `dated()` (:543) or `NameError`. The gloss "release_day is the scores' release day" rescues intent but not the literal recipe t31 #1 required to be implementable. Rule broken: acceptance "lint pre-check pass on r249" (PLAN.md:446). Suggested fix: write `release_day(s)`. **Severity: Low.**
3. **PLAN.md:409-410 vs :395-398 (7.2c amend path).** Problem: "amended … through the 7.2a amend path" imports steps defined only for draft/changelog (regenerate changes-r249, O209 re-read, render/check in scratch). For emit_docs.py:61/:1240 the path never states the emitter red test is re-run or which sentences the O209 reviewer re-reads, and for third-party/README.md none of the 7.2a steps apply at all; only the "before 7.4" timing is unambiguous. Rule broken: t31 #6 fix — "extend the amend path to emit_docs.py:1240 and the README". Suggested fix: spell out per-artifact steps (emitter red test + O209 re-read for :1240; hash/record only for the README). **Severity: Low.**
4. **PLAN.md:335-338 vs :392-393, :446 (pre-check green scope).** Problem: "none on r249" is evaluated with the old filtered scores, whose `configuration_names` cannot contain new-cohort configurations absent from v3.13.0 `models` (e.g. `muse-ember-1-1-high/-xhigh`, `claude-opus-5-6*`), so an unmarked new configuration name in a today sentence passes the pre-check yet fails `draft_figures check` (:848) under the new scores. The 7.2a scratch render/check and acceptance :446 catch this downstream, but the pre-check's green is weaker than its wording suggests. Rule broken: "reports exactly 5 problems on r248 … and none on r249" (PLAN.md:337-338), unqualified. Suggested fix: mark the pre-check interim and require the same lint to pass under the rehearsal scores at 7.2a. **Severity: Low.**

No other new objections. Title/history line, tiers (6a high, WBS 6/7.2c medium), and the dated VulcanBench wording at :96, :332-334, :357-361, :452 are accurate against the captures and code cited.

<!-- tool calls: {"ctx_ls": 1, "bash": 25, "ctx_read": 6} -->
