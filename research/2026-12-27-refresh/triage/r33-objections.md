Round 33 review (rev39→40 diff only; lint reproduced on r248 with filtered scores: exactly 5 problems at 43, 44, 55, 162×2).

## New objections

1. **PLAN.md:18 (Revision 40 history line).** Problem: it calls round 32 "a clean round, the first of this re-entry," but t32.md:1 rules the opposite: "Since four were accepted, round 32 is not clean." The plan's history therefore misrecords its own binding Triager verdict (and the streak count then rests on a contested label). Rule broken: t32.md:1 — "Since four were accepted, round 32 is not clean". Suggested fix: reword to match t32 ("Low only, 4/4 accepted, three narrowed; not a clean round") or record explicitly which clean-round convention governs. **Severity: Low.**
2. **PLAN.md:347–349 (red-test bans + per-`_SENTENCE` dated-history allowance).** Problem: the allowance is stated but no decidable predicate is given for "present-tense … dated history allowed, judged per `_SENTENCE` unit," and the obvious candidate misfires: `dated()` (draft_figures.py:543) requires a date `< release_day`, so reusing the pre-check's old `release_day(s)` (2026-12-17) classifies the prescribed 2026-12-26/27 dated facts at :334–336 as undated. Rule broken: PLAN.md:349 — "fails on r248 and passes on r249". Suggested fix: name the predicate — ban the phrases only in `_SENTENCE` units not dated against the planned release day (not the old scores' day), or state that a dated unit gets an explicit O209-judgment pass. **Severity: Low.**

## t32 verdicts (revision 40)

- #1 fixed — r248:92 joins the 6a rewrite (:333–334) and the 7.2c amend list (:413); per-`_SENTENCE` allowance stated (:347–348; verified: the :92 unit is undated under `dated()`, its dated neighbours are not).
- #2 fixed — call now passes `release_day(s)` (:337); reproduced: 5 problems on r248 as claimed.
- #3 fixed — 7.2c gives per-file steps (:413–415): 7.2a path for r249:80/:92, emitter red test + O209 re-read for emit_docs.py:61/:1240, amend-and-record for third-party/README.md:22/:78.
- #4 fixed — pre-check marked interim with the 12-of-41 scope (:339–341; verified: 12 cohort ids absent from v3.13.0 scores), 7.2a scratch `check` named the binding gate.

<!-- tool calls: {"ctx_ls": 1, "bash": 12, "ctx_read": 2} -->
