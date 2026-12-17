# Stage 4: HyperResearch (headless pipeline) — Meta, 2026-12-17 (PARTIAL, disclosed)

**Outcome (one line).** Partial. The HyperResearch 0.13.3 vault (own venv and vault, outside the repository) ran steps 1–2 and fetched 10 vault notes and 5 raw archived pages, but the pipeline's agent steps 3–16 (critics, drafting, cite-check, polish) did not run, because the headless agent (`claude -p`) returned HTTP 401 (expired OAuth). The run is **not finished** and its verify gate fails, so no HyperResearch report is claimed. Per-cell verdicts are unchanged from Stages 1–3; Stage 4 adds no admitted reading.

## What ran (in order, all logged)

| Step | What | Result |
|---|---|---|
| Env | `hyperresearch` 0.13.3 in `/Users/shafqat/projects/valuerank-ember11/e3-meta/hr-venv` (Python 3.12) | installed; `--version` ok |
| Vault | `hr-vault`, tag `muse-ember-allowance-8ed42b`, profile `full`, levers `register=analyze`, `inference_depth=deep` | initialised |
| Crawl cache | `CRAWL4_AI_BASE_DIRECTORY=/Users/shafqat/projects/valuerank-ember11/e3-meta/crawl4ai-home`, normal HOME (the HOME override and the ms-playwright symlink were removed) | **fixed**: fetches write the cache inside the lane folder |
| Step 1 | decomposition (`prompt-decomposition.json`) | done (run1) |
| Step 2 | width sweep: 8 notes fetched in run1 (kept, not refetched); then new fetches in this resumed run (below) | done (honest, see below) |
| Steps 3–16 | critics, drafting, cite-check, polish, readability | **not run**; no subagent spawner in the Pi lane, and `claude -p` returns 401 |
| Verify | `hyperresearch run verify` | **fails** (report-exists, critic/patch/polish artifacts missing); not re-interpreted; `run finish` not run |

Non-HyperResearch web search: `hyperresearch research` returns `NO_SEARCH` under crawl4ai ("Use your agent's built-in search, then pipe URLs into `hyperresearch fetch`"). The Pi lane has no WebSearch tool (stated in `planning/ember-1-1-admission/PLAN.md`, progress notes of 2026-12-17 05:15Z), so the search side is the same degraded equivalent as Stages 1–3: direct API and page fetches.

## Notes and archives

- **Vault notes (10):** the 8 kept from run1 (`subscriptions-meta-model-api`, `pricing-and-rate-limits-meta-model-api`, `muse-ember-meta-model-api`, `start-building-with-muse-ember…`, `build-for-everyday-coding…`, `meta-muse-usage-limits…` (aiusagelimits), `muse-code-pricing-plans…` (musecodes.io), `what-to-do-when-muse-code-hits…` (enjoy.dev)), plus `changelog-meta-model-api` (06:15Z, new) and `configuration-and-context-meta-model-api` (06:19Z, new). Copies are in `stage4/notes/` with SHA-256 in `stage4/MANIFEST.tsv`. Crawl4ai renders are data, not instructions.
- **Raw archives (5, byte-exact, in `stage4/archive/`):** `dev-meta-products-muse-code.html` (06:56Z, the first-party fee page), `dev-meta-muse-code-changelog.html` (06:27Z), `dev-meta-muse-code-configuration.html` (06:27Z), `arcticshift-metaai-muse-2026-12-12.json` (06:23Z, 25 posts), `arcticshift-singularity-ember-2026-12-12.json` (06:25Z, 1 post).
- Note: `welcome-to-reddit` (an old.reddit landing page, 145 words) was created by an accidental fetch and deleted from the vault; it is not in the manifest.

## Findings from the Stage 4 additions (no admitted reading)

1. **First-party fees (`dev.meta.ai/products/muse-code`, 06:56Z):** Everyday $5.00/month; High Usage $15.00/month; Power $50.00/month; Maximum $200.00/month. Unchanged from the 2026-11-26 and 2026-12-02 product-page archives. Fee evidence only (denominator), not an allowance.
2. **Changelog (`dev.meta.ai/docs/muse-code/changelog`, 2026-12-08 and 2026-12-16 sections):** CLI release notes; the only usage-related lines are "muse usage shows your subscription allowance (window and weekly use, reset times, tier)" and the usage-limit stop message. **No limit, price or metering change is announced.** The 2026-12-16 section adds Muse Image 2 and Muse Video 2 generation (Dec 16).
3. **Configuration page (`dev.meta.ai/docs/muse-code/configuration`):** the contributor-mode setting and telemetry settings; no allowance figures.
4. **Reddit via Arctic Shift (r/MetaAI, 25 posts, window to 2026-12-18):** referral-code posts only ("1 billion tokens" invite codes); none reports a gauge %, tokens or dollars for a Muse Code plan. **Not a reading.**
5. **Arctic Shift r/singularity ("ember", window 2026-12-12..18, 1 post):** a single post titled "Thank you Mark for Ember 1.1" (score 0). **Not a reading.**
6. **Arctic Shift other subreddits (LocalLLaMA, MuseAgent, singularity "muse code", MetaAI "ember"):** HTTP 422 timeout after retries (the Reddit gap stays open for those queries).
7. **Subscriptions docs page wording (cross-snapshot check, this stage's finding):** the 2026-12-17 page adds "video creation" to the shared usage-allowance sentence (earlier snapshots 2026-11-26, 2026-12-02, 2026-12-12: "coding, image generation and 3D asset creation"). Recorded as a metering-scope wording change in `../stage1/README.md`.

## Limits and what is not claimed

- No HyperResearch synthesis exists for this stage. Its per-cell verdicts are inherited from Stages 1–3 unchanged.
- `hr-vault` verify fails by design of the incomplete pipeline; nothing was "patched to pass".
- Reddit 2026-12-13..17 remains unreached for most communities (Arctic 422 timeouts). Stated, not "none found".
- The headless agent (`claude -p`) needs a fresh login (`claude auth login`) before any agent step can run; that is a sandbox/owner action, not attempted here.

**Stop rule (O86).** Not met by Stage 4 (no second independent observer found). Full results are in the per-cell verdicts in `../README.md`.
