#!/bin/bash
# sup.sh <wrapper_pid> <log> <model> <thinking> <prompt_file> <out_prefix> <resume_note> [freehand 0|1, default 0]
# After the 6-attempt wrapper exits, keep retrying every minute while the last run ended in a gateway 5xx.
WP=$1 LOG=$2 M=$3 T=$4 PF=$5 OP=$6 NOTE=$7 FH=${8:-0}
while kill -0 $WP 2>/dev/null; do sleep 30; done
grep -q "attempt 6: gateway error" $LOG || { echo "sup: wrapper ended without exhausting retries" >> $LOG; exit 0; }
a=7
while :; do
  echo "sup: attempt $a" >> $LOG
  /Users/shafqat/projects/scratch/bin/pirun.sh $M $T $FH $OP-$a.md "$(cat $PF)

$NOTE"
  if grep -q '"finalError":"50[0-9]' $OP-$a.md.jsonl; then echo "attempt $a: gateway error, retrying in 60s" >> $LOG; sleep 60; a=$((a+1)); else echo "attempt $a: done" >> $LOG; break; fi
done
echo EXIT >> $LOG
