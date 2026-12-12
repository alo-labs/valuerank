#!/bin/bash
# Stage 4 HyperResearch at Ember 1.1 Max (Pi --freehand, free-first). Re-launch after transient gateway errors, at most 6 attempts, one minute apart.
for a in 1 2 3 4 5 6; do
  P="$(cat /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage4/prompt-hr-haiku.txt)"
  [ $a -gt 1 ] && P="$P

RESUME NOTE: attempt $a. An earlier attempt was cut off by a transient gateway error. Read the orchestrator notes and /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage4/README.md if present, and carry on from where it stopped; don't redo finished steps."
  /Users/shafqat/projects/scratch/bin/pirun.sh omniroute/free-first max 1 /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage4/runs/hr-ember-max-$a.md "$P"
  if grep -q '"finalError":"50[0-9]' /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage4/runs/hr-ember-max-$a.md.jsonl; then echo "attempt $a: gateway error, retrying in 60s"; sleep 60; else echo "attempt $a: done"; break; fi
done
echo EXIT
