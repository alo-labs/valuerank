#!/bin/bash
# E4c (v3.13.0) regeneration. Not a re-capture: the cutoff is the instant the real-clock refreeze stamped
# (O65), so every step after the build runs pinned to it.
# Run once before this script, in order:
#   PYTHONPATH=. python3 research/2026-12-17-ember-1-1-admission/e4c/apply_plan_registry.py
#   python3 -m valuerank.site.changelog  (no-op placeholder; changelog note is in RELEASE_NOTES)
#   PYTHONPATH=. python3 research/2026-12-17-ember-1-1-admission/e4c/refreeze.py   (anchors a14; a13 kept in previous-anchors/)
#   python3 -m valuerank.value_v3 dual-run --previous research/2026-12-17-ember-1-1-admission/e4c/previous-anchors/v3_frozen.json        (per ranking; see below)
#   python3 -m valuerank.value_v3 dual-run --track common --previous research/2026-12-17-ember-1-1-admission/e4c/previous-anchors/v3_frozen_common.json
#   python3 -m valuerank.value_v3 dual-run --track aicd   --previous research/2026-12-17-ember-1-1-admission/e4c/previous-anchors/v3_frozen_aicd.json
set -e
cd "$(dirname "$0")/../../.."
VALUERANK_NOW="$(python3 -c 'import json;print(json.load(open("data/ranking_summary.json"))["observedAt"])')"
export VALUERANK_NOW
python3 -m valuerank.value_v3 scenarios >/dev/null
python3 -m valuerank.build_scores >/dev/null
python3 -m valuerank.aa_reconciliation >/dev/null
npm run -s build:docs >/dev/null
npm run -s generate:og >/dev/null 2>&1 || true
python3 -m valuerank.draft_figures render
python3 -m valuerank.draft_figures check && echo CHECK_OK
