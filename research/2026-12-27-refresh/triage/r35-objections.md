New objections (both Low; no Critical/High/Medium):

1. **Location:** PLAN.md:252-254 (WBS 3a red test), cf. :245. **Problem:** The ban list omits the copied Argo basis instant `2026-12-14T19:58:23Z` (e4b/build_third_party.py:249). The `updated`-equality assert catches the `updated` field (2026-12-14 → 2026-12-22) and the `ClNXxhj3` ban forces a basis edit, but a basis rewritten only for the chunk name (`chunk B622PqOf.js`, keeping the Dec-14 instant) passes both tests while publishing a basis inconsistent with its own `updated`; this capture's instant is 2026-12-22T12:02:23+00:00 (argo/rows.json `updatedBasis`). **Rule:** "each `sources[key].updated` and `updatedBasis` is set from the matching capture file" (PLAN.md:244). **Fix:** Add `2026-12-14T19:58:23Z` to the ban list (scoped to Argo `updatedBasis`), or mandate the 2026-12-22T12:02:23+00:00 instant in the new basis. **Severity:** Low.

2. **Location:** PLAN.md:246-247 (WBS 3a, LiveBench edit clause). **Problem:** Neither the prose nor the `2026-12-16` ban drops the copied clause's parenthetical "(five models added, none removed or edited)" (e4b/build_third_party.py:218-219), which described the Dec-16 edit. This capture's table-20261106.csv is byte-identical to the Dec-17 capture's (verified by diff) with Last-Modified moved to 2026-12-22, and the headers carry no five-model claim; an executor who swaps in the Dec-22 date/instant but keeps the parenthetical publishes an unevidenced claim, and no test catches it. **Rule:** "re-read in full for in-place edits (O68)" (E373, PLAN.md:94). **Fix:** State that a kept clause carries the Dec-22 Last-Modified instant only (parenthetical dropped unless a Dec-22 diff evidences it), or is dropped. **Severity:** Low.

t34 verdicts:

- #1 fixed — `build_tb4.EXACT_ALIAS` :23-36 with E4a comment :34, `exact_match.TB4_BASE_NAMES` :34-67 with Muse Ember 1.1 at :64, all verified in source.
- #2 fixed — Muse tuple extended to 3 ids and Opus 5.6 (5 ids) / Sonnet 5.6 (4 ids) tuples stated; each set exactly equals aa/cohort.json (verified), and `select_tb4_row` (exact_match.py:105-111) will find the rendered max/xhigh rows.
- #3 fixed — ban now covers `metric` and `updatedBasis` with `ClNXxhj3`, `2026-12-06`, `December 15th` (residual Argo instant is new objection 1 above).
- #4 fixed — per-key derivations stated and verified: AICD prose date → 2026-12-26, Argo update instant → 2026-12-22, Vulcan `boardUpdated` 2026-12-15, LiveBench `20261106` → 2026-11-06.
- #5 fixed — :505-:519 fields named (`updated`, `sourceUrl`, `basis`, `versionsOffered`, `rowChangesVsPayload`) with 2026-12-26 / 63 rendered rows / 4.0-URL-serves-4.1, matching coverage/build_coverage.py:505-519 and the tbench capture.
- #6 fixed — Last-Modified clause set from livebench/table-20261106.headers.txt (Tue, 22 Dec 2026 20:53:18 GMT → 2026-12-22T20:53:18Z) or dropped, with `2026-12-16` banned (residual parenthetical is new objection 2 above).
- #7 fixed — rename and its ban conditional at :247-249 and :253 ("otherwise the metric text and that ban stay as they are"), per E376.

<!-- tool calls: {"bash": 23, "ctx_read": 2} -->
