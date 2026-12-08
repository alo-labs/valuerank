#!/bin/bash
# O230 and O231 (2026-12-08) regeneration. Not a re-capture: the cutoff stays the v3.7.0 build instant (O65), so every step runs on it.
# Run once before this script, in order (each edits data in place and is not idempotent):
#   (research/2026-12-08-adopt-vulcan-argo/argo/extract_rows.py wrote argo/rows.json from the captured data chunk first.)
#   PYTHONPATH=. python3 research/2026-12-08-adopt-vulcan-argo/update_tracks.py   (O230 VulcanBench and O231 Argo-Bench records and sources)
#   PYTHONPATH=. python3 research/2026-12-08-adopt-vulcan-argo/log_search.py   (O36 searches for every configuration without either leaf)
#   PYTHONPATH=. python3 research/2026-12-08-adopt-vulcan-argo/refreeze.py      (anchors a13; a12 kept in previous-anchors/)
#   python3 -m valuerank.value_v3 dual-run for each ranking (O12, a12 against a13)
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
