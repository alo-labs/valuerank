#!/bin/bash
# O227 and O228 (2026-12-04) regeneration. Not a re-capture: the cutoff stays the v3.7.0 build instant (O65), so every step runs on it.
# Run once before this script, in order (each edits data in place and is not idempotent):
#   PYTHONPATH=. python3 research/2026-12-04-o227/update_tracks.py   (O227 site note, O228 90-point AICD records)
#   PYTHONPATH=. python3 research/2026-12-04-o227/log_search.py      (O36 search for GPT-6.1 Sol (medium), AICD)
#   PYTHONPATH=. python3 research/2026-12-04-o227/refreeze.py        (anchors a12; a11 kept in previous-anchors/)
#   python3 -m valuerank.value_v3 dual-run for each ranking (O12, a11 against a12)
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
