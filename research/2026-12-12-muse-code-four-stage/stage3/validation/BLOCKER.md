# RESOLVED (attempt 5, Sonnet High): the blocker below no longer applies

`verify_claim_support.py verify --strict` now exits 0 on the repaired report (rebuilt claims.jsonl: 17 factual claims, all supported; 0 unsupported; 0 needs_review; 0 contradicted; 21 synthesis and 4 recommendation claims are uncited analysis). Logs: validation/vcs.l3.out, validation/verify_claim_support.sonnet5.out, repair2/loop_log.md. No status was edited by hand. The text below is the earlier (Haiku Max) blocker, kept for the record.

---

# BLOCKER: verify_claim_support.py verify --strict still fails after 3 repair loops

Run: repair run 2 (higher rung), Stage 3, 2026-12-12. Recorded 18:34Z (UTC).

## Gate result
- Command: `verify_claim_support.py verify --dir <stage3> --report research_report.md --strict`
- Real `claims.jsonl`: NOT rebuilt. It still holds the run-1 ledger (101 rows: 85 unsupported, 3 needs_review, 13 supported). No status was hand-edited.
- Rebuilt-ledger measurement (scratch copy of the repaired report, `extract` into an empty claims file, then `verify --strict`):
  - loop 0 baseline (run 1): factual 80; unsupported 64; needs_review 3; contradicted 0; exit 1
  - loop 1 (3 exact evidence spans; 8 lead-in sentences merged): unsupported 56; needs_review 7; exit 1
  - loop 2 (introduction and appendix rewritten; app-plan figures scoped; tracker spans added): unsupported 49; needs_review 10; exit 1
  - loop 3 (Finding 4 replaced with a coverage table; MetaAI/singularity status corrected): factual 62; unsupported 46; needs_review 8; contradicted 0; exit 1
- No claim is `contradicted`. The failures are all `unsupported` or `needs_review` factual claims.

## Residual items (54 rows in repair2/loop3_residual.tsv)
- executive_summary: 8 unsupported, 4 needs_review
- introduction: 6 unsupported (research question, operational goal, method sentences)
- main_analysis: 18 unsupported, 4 needs_review
- appendix_methodology: 13 unsupported (method prose)
- report_metadata: 1 unsupported (metadata line with a validation status)

## Why it is not fixed in 3 loops
1. The extractor treats every sentence over 30 characters as a factual claim. Method prose in the appendix and the
   introduction is therefore claim-bearing; a "Method note" label does not exempt it (measured). quality-gates.md
   exempts only navigation, short generic openers, and hedges or recommendations with no checkable figure.
2. Analytic conclusions in the executive summary and main analysis (for example "The reading is therefore strong evidence
   for absolute weighted-unit limits on High") are interpretations of sourced figures. They are not word-for-word quotes,
   so they need a span or a rewording that the gate can match. Rewording them until they repeat a quote would change what
   the report says, so I did not do it.
3. Findings cite the same source for several sentences, so one exact span cannot support several different claims.

## What is needed to clear it (next run, not this one)
- Rebuild claims.jsonl from the final report (extract appends and never deletes; start from an empty file).
- For each residual item: add its exact span with evidence_store.py add, then word the claim to repeat that span; or
  move a method sentence out of the claim set in the way quality-gates.md allows; or remove the claim.
- Decide, per the skill, how to treat methodology prose that carries no source fact. The extractor cannot exempt it.
  This is a gap in the skill's exemption rules, and the owner of the skill should decide it.

## Not claimed
- The report is not reported as verified while this gate fails (SKILL.md: "do not report a run as verified while review_required is true").
- validate_report.py and verify_citations.py were re-run; see validation/ logs for their results on the final report.
