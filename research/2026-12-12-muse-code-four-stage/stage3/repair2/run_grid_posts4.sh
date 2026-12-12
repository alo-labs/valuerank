#!/bin/bash
# Repair run 2 (Sonnet High rung): posts only, for singularity, MuseAgent, LocalLLaMA, opencode. Same resumable grid script.
# Stop with: kill $(cat repair2/grid.pid)   (TERM trap also kills the child by saved PID; no pkill/pgrep)
cd "$(dirname "$0")" || exit 1
CHILD=""
trap '[ -n "$CHILD" ] && kill "$CHILD" 2>/dev/null; echo "TRAP-TERM $(date -u +%H:%M:%SZ)" >> grid_driver.log; exit 0' TERM INT
for S in singularity MuseAgent LocalLLaMA opencode; do
  echo "START posts $S $(date -u +%H:%M:%SZ) (sonnet rung)" >> grid_driver.log
  KINDS="posts-title posts-selftext" bash ./grid_arctic_shift.sh "$S" >> grid_driver.log 2>&1 &
  CHILD=$!; echo "$CHILD" > grid_child.pid
  wait "$CHILD"
  echo "END posts $S $(date -u +%H:%M:%SZ)" >> grid_driver.log
done
echo "ALLDONE-posts4 $(date -u +%H:%M:%SZ)" >> grid_driver.log
