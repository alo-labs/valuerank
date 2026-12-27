## New objections

1. **Location:** PLAN.md:308-311 (6a red test) and :394 (acceptance criterion). **Problem:** The narrowed v5.1.1 guard is a single existential positive check ("its current-index statement names v5.1.1"; acceptance: "Index v5.1.1 as current"), but r248 has several present-tense Index-version statements. Line 42's basket definition ("the six SDLC evaluations of AA's Intelligence Index v5.0.2: …") contains no banned substring — no "657", no "CritPt v2 40", neither old field name — and line 43's "from Index v5.0.2 AA's pages print…" survives unless the executor happens to update it while fixing that sentence's task counts. A literal implementation of the test therefore passes with the governing spec still naming v5.0.2 as the current Index for the basket and page format, contradicting PLAN.md:39 ("Intelligence Index is **v5.1.1**"). **Rule:** emit_docs.py:1185, "where this summary is less precise, the specification governs". **Fix:** Pinpoint the positive check to the chart-identity and basket-definition/page-format statements (r248 lines 28, 42–43 equivalents) requiring v5.1.1 there, while the dated re-capture paragraphs (lines 65, 95 equivalents) keep v5.0.2 per t26's narrowing. **Severity:** Low.

## t26 verdicts (`triage/t26.md`)

- #1 fixed — case-sensitive bans on `automationBenchPartialScore`/`frontierCode20` plus the v5.1.1 positive check at PLAN.md:308-311, mirrored at :394, with no bare "Index v5" ban; residual gap is new objection 1 above.
- #2 fixed — token parenthetical replaced by the quoted hard-coded sentence at :305-307, present-tense cell claim covered, 26.85× allowed only dated to O223 as history.
- #3 fixed — WBS 6 keeps only the forward reference (:320); 7.2c writes the clause after the re-read, before 7.4 and 7.5 (:359-361).
- #4 fixed — PR #7 added to the WBS 6 decision list (:327); housekeeping 8 (:381) now states it stays open for the owner with no card.
- #5 fixed — routes defined by the plan_admission.py:520 predicate with ids/dates from the registry, never a literal (:315-317); red test uses a non-2026-12-03 stamp and a part-stamped route that must not be named (:317-319).

<!-- tool calls: {"ctx_ls": 1, "bash": 17, "ctx_read": 6} -->
