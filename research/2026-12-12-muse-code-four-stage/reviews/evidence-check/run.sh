#!/bin/bash
D=/Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/reviews/evidence-check
for a in 1 2 3 4 5 6; do
  P="$(cat $D/prompt.txt)"
  [ $a -gt 1 ] && P="$P

RESUME NOTE: attempt $a. An earlier attempt was cut off by a transient gateway error. If findings.md exists, read it and continue from where it stops."
  /Users/shafqat/projects/scratch/bin/pirun.sh omniroute/free-first max 1 $D/ember-max-$a.md "$P"
  if grep -q '"finalError":"50[0-9]' $D/ember-max-$a.md.jsonl; then echo "attempt $a: gateway error, retrying in 60s"; sleep 60; else echo "attempt $a: done"; break; fi
done
echo EXIT
