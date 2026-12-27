**t29 verdicts (revision 36 vs triage/t29.md)**

- #1 fixed — carve-out deleted, `_SENTENCE` definition added, lines 19, 23, 43, 93, 98, 108, 133 added to the named list (PLAN.md:318-321), exactly as narrowed. Residual gaps in that definition/list are new objection 1 below.
- #2 fixed — literal replaced by `{{max:anchorVersion}}` only (PLAN.md:317). Verified: `value_v3.py:1853` + `quality.py:129` (`FILE_TRACK = "max"`) make `v3-2026-12-17-a14` the max string (`data/scores.json`: common = `…-a14-common`), and r248:63 already contains `{{max:anchorVersion}}`.
- #3 fixed — post-amendment re-run now assigned: "in the 7.2a scratch tree against the rehearsal's scores with the amended draft-r249.src.md (and changelog) copied in, all before 7.4" (PLAN.md:371-372).

Other changed parts verified clean: r247:117 pattern (no max tau placeholder, panel `n|int`) vs `fmt` FigureError at `draft_figures.py:107-108`; Haiku 5.5 absent from `aa/cohort.json`; `changelog.py:45` withheld-again precedent; commit `844a7493` (max `n`=7, tau None, hold clear); `labelGate` at `value_v3.py:3312`; `perplexity/tools/{changed_text,review_copy}.py` exist with the stated roles; history lines 18-20 match the rev34→35→36 diffs.

**New objections**

1. **Location:** PLAN.md:318-321 (WBS 6a). **Problem:** The rev36 definition/list still does not match an exhaustive `draft_figures._SENTENCE` split of the r248 body. (a) As written ("contains \"today\""), a literal reading misses capital-Today-only sentences such as L23. (b) The named list omits substantive no-placeholder chunks at L34 (provider-claimed "(today none:…)", closed-source "(today Artificial Analysis…)" — only the gap-fill parenthetical is named), L55 ("…which is every route today"), and L124 ("…dormant today, E162, E165"). Lines 28 and 162-band are covered by other 6a items, but 34/55/124 rely solely on the generic "every" wording and the 7.2a generic re-check — the same mitigation r29 credited, hence same severity. **Rule broken:** r248:23 "Today the Plan frontier and bar outputs are unevaluable because no Plan route has an identified M_W" (capital-Today, no placeholder). **Fix:** Define the clause case-insensitively and add lines 34, 55 and 124 to the named re-read list (or state explicitly that the list is a non-exhaustive minimum under the "every" rule). **Severity:** Low.

<!-- tool calls: {"ctx_ls": 1, "bash": 9, "ctx_read": 4} -->
