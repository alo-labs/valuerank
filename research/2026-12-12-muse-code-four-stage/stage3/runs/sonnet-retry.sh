#!/bin/bash
for a in 1 2 3 4 5 6; do
  P="$(cat /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage3/prompt-silver-sonnet.txt)"
  [ $a -gt 1 ] && P="$P

RESUME NOTE: attempt $a after a transient gateway error; read repair2/PROGRESS.md and carry on."
  /Users/shafqat/projects/scratch/bin/pirun.sh claude-sonnet-5-5 high 0 /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage3/runs/silver-sonnet-high-$a.md "$P"
  if grep -q '"finalError":"50[0-9]' /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage3/runs/silver-sonnet-high-$a.md.jsonl; then echo "attempt $a: gateway error, retrying in 60s"; sleep 60; else echo "attempt $a: done"; break; fi
done
echo EXIT
