cd /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage2
for t in code official; do /Users/shafqat/projects/scratch/bin/pirun.sh claude-sonnet-5-5 high 0 runs/researcher-$t-sonnet-high.md "$(cat prompt-$t-sonnet.txt)" & done; wait
