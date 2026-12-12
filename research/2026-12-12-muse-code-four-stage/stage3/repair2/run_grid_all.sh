#!/bin/bash
# Repair run 2, step 1 driver (v3): pass 1 = posts (title, selftext) for all five subreddits; pass 2 = comments for all five.
# Resumable: grid_arctic_shift.sh skips keys already OK in arctic_shift_grid.tsv.
cd "$(dirname "$0")" || exit 1
SUBS="MetaAI singularity MuseAgent LocalLLaMA opencode"
for PASS in "posts:posts-title posts-selftext" "comments:comments-body"; do
  NAME="${PASS%%:*}"; K="${PASS#*:}"
  for S in $SUBS; do
    echo "START $NAME $S $(date -u +%H:%M:%SZ)" >> grid_driver.log
    KINDS="$K" bash ./grid_arctic_shift.sh "$S" >> grid_driver.log 2>&1
    echo "END $NAME $S $(date -u +%H:%M:%SZ)" >> grid_driver.log
  done
done
echo "ALLDONE $(date -u +%H:%M:%SZ)" >> grid_driver.log
