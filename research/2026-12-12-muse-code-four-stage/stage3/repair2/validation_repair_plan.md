# Step 3 plan: verify_claim_support.py verify --strict (repair run 2)

Start state (run 1, backed up in repair2/pre-repair/): 101 claims; strict fails on 64 `factual` + `unsupported`
(section counts: executive_summary 9, introduction 13, main_analysis 30, appendix_methodology 11, report_metadata 1);
3 needs_review; 13 supported. Triage list: repair2/claims_triage.tsv.

Rules applied (skill SKILL.md "Validation" + quality-gates.md "claim-support gate" and "Resolving needs_review claims"):
- A claim is `supported` only when it repeats one linked quote word for word. Status is never edited by hand.
- Factual claim with a source-backed statement: add the exact sentence from the archived source via
  `evidence_store.py add --json -` (quote verbatim), then word the claim to repeat that quote.
- A method, scope or lead-in sentence that states no checkable fact (no figure, date, percentage, named thing as a
  finding) is moved out of the claim set by rewording into an unnumbered method note, per quality-gates.md
  (navigation / short-generic sentences are not claims; the extractor skips them). It is not counted as a claim.
- Claims that say something the source does not address are removed or corrected, not quoted.
- Each `extract` run appends new rows only, so the claims ledger is rebuilt from scratch from the repaired report
  (old ledger kept as repair2/pre-repair/claims.jsonl).

Loop budget: 3 repair loops. Loop 1 = evidence + claim rewording for executive_summary and main_analysis.
Loop 2 = introduction + appendix (method sentences moved out). Loop 3 = residual items. Blocker file if still failing.
