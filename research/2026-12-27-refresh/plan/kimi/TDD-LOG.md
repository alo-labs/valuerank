# TDD-LOG — Verifier v-x4-kimi fixes (H1, M1, M2, L1, L4, L5; L2/L3 text)

Harness: `python3 -I research/2026-12-27-refresh/plan/kimi/check_deliverables.py` (this folder's checker).

## Original lane red run (from the prior lane report x4-kimi.report.md, quoted, not re-run)
`python3 -I research/2026-12-27-refresh/plan/kimi/check_deliverables.py` → exit 1, 17 structural failures (deliverables missing at the time).
Stage 3 `validate_report` output: `stage3/validation/validate_report.log` (PASSED, 1 warning); `stage3/validation/verify_claim_support.json` (10/10).

## Fix run — RED (assertions added to the checker first, run against the unfixed deliverables)
Assertions added: searchedOn; exact 10-plan set; exactly 10 cells; true O86 concordance helper + self-test; GH #6597 structured exclusion + archive total 3; change record provider-only (no plans/meterFamily/dateBasis, basis carries bracket+SHA prefixes); source+bracket SHA recomputation; change record loaded through `valuerank.plan_admission` (profile_records, splitting, check_directions, applies x10 plan labels, partition); search-log changesFound wording; stage3/not-reached instants (L1); README venue-bounded sentence (L5) and provider-only wording; TDD-LOG/validation archived (L4).
Command: `python3 -I research/2026-12-27-refresh/plan/kimi/check_deliverables.py` → exit 1, 9 structural failures (observed):
```
  FAIL  M1: GH #6597 in excludedCandidates (archive stage2/archive/gh-6597-cn-429.json, 2026-12-18, ineligible, reason)  [{}]
  FAIL  excludedCandidates archives total 3 (HN 50840650, GH 6318, GH 6597)  [2]
  FAIL  change record is provider-only: no plans, no meterFamily, no dateBasis; basis text carries bracket + both SHA prefixes  [['bracketSourceFile', 'bracketSourceSha256', 'change', 'date', 'dateBasis', 'direction', 'effect', 'id', 'meterFamily', 'plans', 'provider', 'sourceFile', 'sourceSha256', 'status', 'type']]
  FAIL  H1: change record loads through valuerank.plan_admission (profile_records, splitting, check_directions, applies x10 plans, partition)  [ValueError: change record Kimi 2026-12-26 names an unknown meter family 'Kimi membership credit pool (rolling 5-hour window + monthly shared pool)' (O113)]
  FAIL  search-log changesFound states the provider-only record (no meterFamily wording)  [research/2026-12-27-refresh/plan/kimi/reports.json changeRecords: kimi-weekly-quota-remove]
  FAIL  L1: every stage3/not-reached.tsv row cites an ISO attempt instant  [4 rows]
  FAIL  L5: README Part B carries the venue-bounded qualifier
  FAIL  README change-record text is provider-only (no meterFamily/plans-grouping claim)
  FAIL  L4: TDD-LOG.md and stage3 validation logs archived
structural failures: 9; substantive failures: 0
```

Red failures are for the intended behavioural reasons: e.g. H1 probe raised `ValueError: ... names an unknown meter family 'Kimi membership credit pool (...)' (O113)` from the real `profile_records()`; M1: no excludedCandidates entry for #6597 (archives 2, not 3).

## Fix run — GREEN
```
STRUCTURAL
  PASS  exists stage1/README.md
  PASS  exists stage2/README.md
  PASS  exists stage3/README.md
  PASS  exists stage4/README.md
  PASS  exists reports.json
  PASS  exists search-log-entry.json
  PASS  exists README.md
  PASS  exists stage1/MANIFEST.tsv
  PASS  exists stage2/MANIFEST.tsv
  PASS  exists stage3/MANIFEST.tsv
  PASS  exists stage4/MANIFEST.tsv
  PASS  manifest fetch times ISO (109 rows)
  PASS  manifest files exist
  PASS  manifest SHA-256 match
  PASS  reports.json parses
  PASS  every Kimi plan cell named (>=10 cells)
  PASS  reports archives exist/hash (3)
  PASS  eligible reports carry lower<=upper values
  PASS  O86 concordance helper self-test (1.20x boundary)
  PASS  O86: every admitted cell has >=2 eligible reports that are concordant (1.20x)
  PASS  zero admission is consistent: no eligible report, no admittedCells
  PASS  exactly 10 cells, all kimi-k3-1-pro, each with a verdict
  PASS  M1: GH #6597 in excludedCandidates (archive stage2/archive/gh-6597-cn-429.json, 2026-12-18, ineligible, reason)
  PASS  excludedCandidates archives total 3 (HN 50840650, GH 6318, GH 6597)
  PASS  exactly one change record, provider Kimi, type limit, direction benign, date 2026-12-26
  PASS  change record is provider-only: no plans, no meterFamily, no dateBasis; basis text carries bracket + both SHA prefixes
  PASS  change record sourceSha256/bracketSourceSha256 recomputed against stage1/archive files
  PASS  H1: change record loads through valuerank.plan_admission (profile_records, splitting, check_directions, applies x10 plans, partition)
  PASS  four stages in order with outcomes
  PASS  search-log providers/models/targetedCells, NO freshnessCheck
  PASS  search-log searchedOn == 2026-12-27
  PASS  search-log plans are exactly the 10 Kimi plans
  PASS  search-log changesFound states the provider-only record (no meterFamily wording)
  PASS  L1: every stage3/not-reached.tsv row cites an ISO attempt instant
  PASS  L5: README Part B carries the venue-bounded qualifier
  PASS  README change-record text is provider-only (no meterFamily/plans-grouping claim)
  PASS  L4: TDD-LOG.md and stage3 validation logs archived
  PASS  stage4 run-verify passed
SUBSTANTIVE
  PASS  stage 4 run, with archived pages
  PASS  stage 1 substitution disclosed
structural failures: 0; substantive failures: 0
```
EXIT=0.

## Mutation probes (copies under /tmp/kmut, VALUERANK_REPO pointing at the real repo; deliverables untouched)
Each previously exited 0 (Verifier M2); each now exits 1:
- search-log `plans` containing "Kimi Plus only WRONG" → FAIL "search-log plans are exactly the 10 Kimi plans"
- `searchedOn` 2026-01-01 → FAIL "search-log searchedOn == 2026-12-27"
- change record date 2026-12-25 → FAIL "exactly one change record ... date 2026-12-26" and the H1 admission probe (partition index)
- change record sourceSha256 `05cfc37e`→`05cfc37f` → FAIL "change record sourceSha256/bracketSourceSha256 recomputed"

## Admission proof (throwaway `python3 -I -B -c`, real valuerank.plan_admission)
```
profile_records -> [('Kimi', 'limit', 'benign', '2026-12-26', False)]
splitting -> ['2026-12-26']
check_directions -> None
 applies Kimi legacy Andante True
 applies Kimi legacy Moderato True
 applies Kimi legacy Allegretto True
 applies Kimi legacy Allegro True
 applies Kimi legacy Vivace True
 applies Kimi new Go True
 applies Kimi new Plus True
 applies Kimi new Pro True
 applies Kimi new Max True
 applies Kimi new Ultra True
 applies Anthropic Claude Pro False
OLD meterFamily shape -> ValueError change record Kimi 2026-12-26 names an unknown meter family 'Kimi membership credit pool (rolling 5-hour window + monthly shared pool)' (O113)
OLD grouped-plans applies Kimi new Plus -> False
```
