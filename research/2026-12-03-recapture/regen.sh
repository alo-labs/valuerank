#!/bin/bash
# Regenerate every output for the 2026-12-03 release (O223, O145) on the real clock: the release cutoff is the build
# instant (O65), so VALUERANK_NOW is not set for the build; the steps after it are pinned to the instant it stamped. Scores, scenarios, scores again, docs, OG cards, the draft.
set -e
cd "$(dirname "$0")/../.."
python3 -m valuerank.build_scores >/dev/null
python3 -m valuerank.value_v3 scenarios >/dev/null
python3 -m valuerank.build_scores >/dev/null
# Every later step reads the publication clock the build stamped, as npm run verify:docs does (confirmation-round fix:
# the reconciliation report had carried the wall-clock instant a few seconds after the build).
VALUERANK_NOW="$(python3 -c 'import json;print(json.load(open("data/ranking_summary.json"))["observedAt"])')"
export VALUERANK_NOW
python3 -m valuerank.aa_reconciliation >/dev/null
npm run -s build:docs >/dev/null
npm run -s generate:og >/dev/null 2>&1 || true
python3 -m valuerank.draft_figures render
python3 -m valuerank.draft_figures check && echo CHECK_OK
