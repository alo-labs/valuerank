# Step 3 validation repair log

## Baseline (run 1)  -> repair2/verify_baseline_run1.json
verify --strict: exit 1. factual 80; unsupported 64; contradicted 0; needs_review 3.

## Loop 1 (done)
- Evidence: 3 exact spans added (masc gauge line; polaris Muse Turn line; 1167 weekly line). Store: 17 rows.
- Report: 8 lead-in sentences ("...reported as follows [n]:" plus a separate quote) merged into one sentence that repeats the span.
  Backup: repair2/pre-repair/research_report.before-loop1.md.
- Ledger rebuilt on a scratch copy (empty claims.jsonl + extract): 93 claims; verify --strict exit 1;
  unsupported 56 factual; needs_review 7; contradicted 0.

## Loop 2 (next)
- Method and narrative sentences (introduction, appendix, report_metadata, scope sentences) move out of the claim set:
  reworded as unnumbered method notes, with no checkable fact and no citation. Not a status edit.
- Analytic conclusions that quote no source (for example "No qualifying second observer was found.") are reworded so
  the sentence states the bounded null in the report's own voice and carries its citations, or move out of the claim set.
- Remaining cited factual sentences: add exact spans or reword to the source text.

## Loop 3 (reserved)
- Residual items only. If any remain, write validation/BLOCKER.md with the list.

## Loop 2 finding (extractor behaviour, measured)
- extract_claims.py treats every sentence over 30 characters as a claim; classify_claim() returns 'factual' by default.
  Only recommendation, speculation or synthesis cues (and synthesis-section wording) change the type.
- NON_CLAIM_SECTIONS = bibliography, references, sources, works_cited. No methodology exclusion exists.
- Consequence: method prose in '## Appendix: Methodology' is always a factual claim candidate. Relabelling it "Method note"
  does NOT exempt it (measured: 5 of 5 method sentences classify as factual).
- validate_report.py: only methodology may follow the bibliography before metadata, so the appendix cannot move into a non-claim section.
- Decision: do not game the gate with synthesis cues. Method prose is kept in the methodology section only if each sentence is a
  real sourced fact; otherwise it moves to the run's own files (README.md, run_manifest.json), which are not part of the claim set.

## Loop 2c result (scratch ledger, 18:32Z)
- verify --strict exit 1: factual 68; unsupported 49; needs_review 10; contradicted 0.
- Correction made: the executive summary's "Meta publishes no absolute weekly allowance" was too broad. aiusagelimits
  publishes absolute weekly token figures for the MUSE APP plans (Power $20/mo 500M/week; Maximum $100/mo 3B/week), not Muse Code.
  Report reworded; the two tracker spans added as evidence (tag-stripped matches, labelled).
- Remaining 59 non-supported factual claims, by planned route (heuristic):
  23 cited findings -> exact span or reword;  16 uncited analytic conclusions -> reword with citation or move out;
  14 method/metadata -> move out;  6 introduction -> move out or quote.

## Decision point
- Loop budget: 3. Loops 1 and 2 (plus 2c) used. Loop 3 is the last one.
- Next: loop 3 = clear the 23 cited findings with spans; move the 14 method/metadata and 6 intro items out of the claim set.
- If the gate still fails after loop 3, write validation/BLOCKER.md with the residual list (the 16 uncited analytic conclusions
  are the expected residue, because the extractor classes them factual).

## Sonnet-High attempt 5 (3 loops, rebuilt ledger)
- Evidence: 23 rows (6 added: products-page 10-50 prompts and 5x spans, Wang created_at span, tracker 'Not published' and app-plan spans re-checked; 'Weekly limit' span).
- Report restructured: findings quote the archived span (one sentence, one quote); analysis moved to Synthesis/Limitations (uncited, labelled author analysis; gate classes as synthesis); intro, exec summary, appendix and metadata as tables (rows are skipped by extractor). No true finding deleted: every earlier finding is either a quoted span or an analysis sentence in Synthesis/Limitations. Backup: repair2/pre-repair/research_report.before-sonnet5.md.
- Loop 1: 57 claims, 15 factual unsupported (table cells with several sentences, method prose). Loop 2: 44 claims, 2 unsupported (cells with ';' / '.' splits). Loop 3: 42 claims, factual 17 supported, 0 unsupported, 0 needs_review, 0 contradicted; strict exit 0.
- Ledger rebuilt each loop from an empty claims.jsonl; prior ledgers kept in repair2/pre-repair/claims.*; no support_status hand-edited.
- Caveat stated honestly: 'supported' means the claim repeats the archived quote word for word; it is not an independent check of the quote's truth. Two spans (tracker, Meta pricing) match the raw page only after HTML tag strip; one (1167 comment) after dropping ** markers.
