#!/bin/bash
# O226 (2026-12-04) regeneration: the common-leaf ranking leads as the ValueRank ranking; no anchor is re-frozen. Not a re-capture: the cutoff stays the v3.7.0 build instant (O65), so every step runs on it.
set -e
cd "$(dirname "$0")/../.."
VALUERANK_NOW=2026-12-03T06:46:36Z
export VALUERANK_NOW
python3 -m valuerank.build_scores >/dev/null
python3 -m valuerank.value_v3 scenarios >/dev/null
python3 -m valuerank.build_scores >/dev/null
python3 -m valuerank.aa_reconciliation >/dev/null
npm run -s build:docs >/dev/null
npm run -s generate:og >/dev/null 2>&1 || true
python3 -m valuerank.draft_figures render
python3 -m valuerank.draft_figures check && echo CHECK_OK
