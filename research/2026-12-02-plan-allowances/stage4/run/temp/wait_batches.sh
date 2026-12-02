#!/bin/bash
# Wait until N fetch-batch reports exist (arg1 = N), then list them.
d=/home/user/hr-vault/research/runs/plan-allowance-model-evidence-e73309/temp
n=$1
while true; do
  c=$(ls "$d" | grep -c '^fetch-batch-')
  if [ "$c" -ge "$n" ]; then break; fi
  sleep 20
done
ls "$d" | grep '^fetch-batch-'
