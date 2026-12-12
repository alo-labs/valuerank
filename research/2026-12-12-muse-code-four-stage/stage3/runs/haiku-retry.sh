#!/bin/bash
# Re-launch the Haiku Max repair after transient gateway 503s; at most 6 attempts, one minute apart.
for a in 1 2 3 4 5 6; do
  /Users/shafqat/projects/scratch/bin/pirun.sh claude-haiku-5-5 max 0 /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage3/runs/silver-haiku-max-resume$a.md "$(cat /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage3/prompt-silver-haiku-resume.txt)"
  if grep -q '"finalError":"503' /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage3/runs/silver-haiku-max-resume$a.md.jsonl; then echo "attempt $a: 503, retrying in 60s"; sleep 60; else echo "attempt $a: done"; break; fi
done
echo EXIT
