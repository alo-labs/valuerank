#!/bin/bash
# WBS 7.2 (v3.14.0) pinned regeneration. Not a re-capture: the cutoff is the instant the real-clock
# refreeze stamped (O65), so every step runs pinned to data/ranking_summary.json observedAt.
# Modelled on research/2026-12-17-ember-1-1-admission/e4c/regen.sh.
# Run once before this script:
#   PYTHONPATH=. python3 research/2026-12-27-refresh/release/refreeze.py   (anchors a15, real clock; a14 kept in previous-anchors/)
# The dual runs below are the only dual-run execution and are also the old-to-new bar bridge: dual_run() publishes each
# bar's result under both the previous and the current bar objects (value_v3.py dual_run, "bars"); no separate bridge step.
# E184: a ranking whose main workload hash differs from a14's has no dual run. That is never skipped silently: e184_check.py
# stops this script, naming the ranking, unless it is listed in E184_TRACKS (e.g. E184_TRACKS="common aicd") after the
# disclosure is recorded (PLAN 7.2a). A listed ranking is skipped with an echo; a listed ranking whose hashes match is a stale listing and stops.
set -e
cd "$(dirname "$0")/../../.."
VALUERANK_NOW="$(python3 -c 'import json;print(json.load(open("data/ranking_summary.json"))["observedAt"])')"
export VALUERANK_NOW
PREVIOUS=research/2026-12-27-refresh/release/previous-anchors
PLAN="$(python3 research/2026-12-27-refresh/release/e184_check.py "$PREVIOUS" data)"
dual_run() { # <track> <previous file> [dual-run track args...]
  local track="$1" previous="$2"; shift 2
  case " $(echo $PLAN) " in
    *" skip:$track "*) echo "E184: no dual run for $track"; return 0 ;;
  esac
  python3 -m valuerank.value_v3 dual-run "$@" --previous "$PREVIOUS/$previous"
}
dual_run max v3_frozen.json --track max
dual_run common v3_frozen_common.json --track common
dual_run aicd v3_frozen_aicd.json --track aicd
python3 -m valuerank.value_v3 scenarios >/dev/null
python3 -m valuerank.build_scores >/dev/null
python3 -m valuerank.aa_reconciliation >/dev/null
npm run -s build:docs >/dev/null
npm run -s generate:og >/dev/null 2>&1 || true
python3 -m valuerank.draft_figures render
python3 -m valuerank.draft_figures check && echo CHECK_OK
