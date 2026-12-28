# Research plan (deep mode, 9 phases)

- DR-SCOPE: cells/window/eligibility as in scope.md.
- DR-PLAN: reuse stage-1/2 archives; verify every quote as substring; no new fetches except copies.
- DR-RETRIEVE: stages 1–2 (docs/API, HN, Bluesky, GitHub).
- DR-EVIDENCE: 11 quotes across 6 sources (evidence.jsonl), verified against the archived copies by build_stage3.py (10/11 raw-exact; the 11th exact against the parsed text after JSON unescaping).
- DR-ANALYZE: screen candidates (tracker tooling, unpriced, mixed, non-cohort) → 0 eligible reports among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable).
- DR-CLAIMS: 11 factual claims (claims.jsonl), verify_claim_support pass (11 supported, 0 unsupported).
- DR-DRAFT: research_report.md; validate_report PASSED with 1 warning (recommended sections).
- DR-CRITIQUE: 2 cycles (critique.md).
- DR-PACKAGE: decision-record.md, handoff.md, vloop-rollup.json.
