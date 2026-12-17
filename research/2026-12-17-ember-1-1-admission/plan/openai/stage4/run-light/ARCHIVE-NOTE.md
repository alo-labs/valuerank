# Stage 4 archive note

- `archive/` holds every page the stage-4 README relies on, as fetched (raw bytes), each with a row in `MANIFEST.tsv`
  (URL, fetch time UTC, SHA-256, bytes, HTTP status, file). `not-reached.tsv` lists the non-200 responses (Arctic Shift
  422 on four subreddit searches), kept as evidence and not relied on.
- Secrets: none stored. No cookies, tokens, or credentials were written or printed.
- Vault: `e3-openai/hr-vault` (outside the repo), tag `plan-allowance-openai-e3-52560c`. `run/` is not copied because the full
  pipeline did not run; the vault's `run.json`, `events.jsonl`, `prompt-decomposition.json` and `query.md` are the run record.
- The 2026-12-02 SearchInformed chart JPEGs and the AI Coding Daily 2026-12-02 snapshot were copied from
  `research/2026-12-02-plan-allowances/` into `stage1/archive/` with their SHA-256 values checked against that folder's
  manifest (see stage1 MANIFEST rows).
