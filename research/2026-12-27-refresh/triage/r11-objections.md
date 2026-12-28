**Round‑10 check**

- **#1 fixed** — E372 (PLAN.md:59) now sets `evidenceClass: user_assumption` (out of the "as on the donor" group), keeps `sourceEvidenceClass: owner_measurement` and donor `numeratorKind`/`allocationRegime`/`sourceEvidenceId`, states each clone's `notes` are its own assumption‑framed text never the donor's, and extends the test to `publication.plan_evidence_label` → "Provisional assumption" plus neither forbidden notes phrase — exactly t10's narrowed fix. Verified by simulation against current code: both graders return "assumption" and the label returns "Provisional assumption" for both clones; the rev11→rev12 diff touches only the title and E372.

**New objections**

No new objections.

<!-- tool calls: {"ctx_ls": 1, "bash": 33, "ctx_read": 7, "ctx_grep": 1} -->
