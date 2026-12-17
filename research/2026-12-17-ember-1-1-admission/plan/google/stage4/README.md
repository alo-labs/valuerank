# Stage 4: HyperResearch (2026-12-17) — PARTIAL

**Outcome: partial.** The headless `/hyperresearch` 16-step pipeline did not run. Its driver (`claude -p`) returned
`401 OAuth access token has expired` when called from this sandbox (checked twice, `claude auth status` loggedIn true
but token expired, see the run log below). Re-login is an owner action (`claude auth login`). No cell verdict is taken
from this stage.

## What ran

- `hyperresearch` 0.13.3 installed from PyPI in `/Users/shafqat/projects/valuerank-ember11/e3-google/hr-venv`; vault at
  `/Users/shafqat/projects/valuerank-ember11/e3-google/hr-vault` (outside the repository). Run tag
  `google-plan-allowances-575231`.
- `hyperresearch install . --create --profile full` ran, which wrote the step skills and agent docs into the vault only.
- `hyperresearch fetch-batch` of 8 pages in the 06:58Z batch plus 4 from the 06:35Z and 05:15Z fetches; 12 vault notes in total (see `archive/MANIFEST.tsv`): antigravity plans, models, FAQ, the plan-change
  blog post, the Carbon blog, the Gemini API pricing page, AI Coding Daily, Wokey, forum topic 206231, forum topic
  206181, Google AI plans. The fetch tool reported `skipped: 3` in the 06:58Z batch and gave no per-URL reason in its output;
  the skipped URLs are not in the vault and are not archived.
- Comparison fetch of GitHub antigravity-cli #2086 comments (curl, HTTP 200), used only as a cross-check of the ferghost1 reading.
- Archived copy of the 2026-12-02 stage-4 raw page for forum topic 202481 (Zydr114).

## What did not run (deviation)

- `hyperresearch research <topic>` needs an agent's own web search (`NO_SEARCH`), so the discovery leg is the stage
  1-3 searches, not HyperResearch's.
- Steps 2-16 and the cite check need `claude -p` (blocked). `run verify` and `run report` were not run.

## Run log (exact)

- 2026-12-17T05:10:48Z `run init` step 1 done, step 2 started; no sources fetched by the pipeline (run.json shows
  `sources_fetched: 0`). No pipeline step ran in this run: step 1 completed and step 2 was left in `running`. The earlier runs ended on provider errors before any further step (see the run1/run2 notes in the lane folder).
- 2026-12-17T06:58Z `fetch-batch` of the 8 pages above, all `failed_urls: []`, `skipped: 3`.

## Archive

- `archive/MANIFEST.tsv`: URL, fetch UTC, SHA-256, bytes, file, status. Note: the `hr-note-*.md` files are the
  HyperResearch converted markdown, not raw bytes; the raw-byte copies are in stages 1-2. The manifest status
  column for those rows records the fetch tool's success, not an HTTP code.
- `archive/run-state/`: the run record copied from the vault as it stood (status `running`, step 2 never completed).
