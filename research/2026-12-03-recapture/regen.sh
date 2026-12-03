#!/bin/bash
# Regenerate every output for the 2026-12-03 release (O223, O145) on the real clock: the release cutoff is the build
# instant (O65), so VALUERANK_NOW is not set. Scores, scenarios, scores again, docs, OG cards, the draft.
set -e
cd "$(dirname "$0")/../.."
python3 -m valuerank.build_scores >/dev/null
python3 -m valuerank.value_v3 scenarios >/dev/null
python3 -m valuerank.build_scores >/dev/null
python3 -m valuerank.aa_reconciliation >/dev/null
npm run -s build:docs >/dev/null
npm run -s generate:og >/dev/null 2>&1 || true
python3 -m valuerank.draft_figures render
python3 -m valuerank.draft_figures check && echo CHECK_OK
