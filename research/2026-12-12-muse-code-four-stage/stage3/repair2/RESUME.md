# How to resume the Arctic Shift grid (repair run 2, step 1)

The grid is partial. It was stopped by the coordinator at 18:36Z. Completed keys are skipped on resume.

    cd /Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage3
    nohup bash repair2/run_grid_all.sh >/dev/null 2>&1 &

Order: posts (title, selftext) for MetaAI, singularity, MuseAgent, LocalLLaMA, opencode; then comments for the same five.
Spacing: 5 s per call; retries after 20 s and 45 s. Endpoint returns HTTP 422 "Timeout. Maybe slow down a bit" under load.
Output: repair2/arctic_shift_grid.tsv (per call), archive/r2-as-*.json (raw bytes), not-reached.tsv (failures), queries.md (log).

Not run yet: r/singularity, r/MuseAgent, r/LocalLLaMA, r/opencode (posts and comments), r/MetaAI comments.
Remaining step 1 must check every new archive for Ember or Muse Code text with a percentage and a token or cost figure.
