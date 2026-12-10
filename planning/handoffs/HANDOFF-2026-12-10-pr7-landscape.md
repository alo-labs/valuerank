# Handoff: PR 7, the 2026-10-17 landscape research applied

Written 2026-12-10 by the cloud session that opened the PR, on the owner's request to move work out of a long session.

## Goal

Apply the implementation-facing items of `research/2026-10-17-value-ranking-sites-landscape/handoff.md`: (1) the narrow positioning claim with its conflict-of-interest note and a "How ValueRank differs" paragraph in README, `methodology.md`, `/methodology/` and `/plans/`; (2) plan-basis presentation: independent allowance measurements as dated ranges by measurer with evidence classes, the plan-unit disclaimer, the failure-rate caveat beside every API cost, the upstream-dependence note with the Index version; (3) the neighbour watch in `docs/refresh-and-release.md` step 1; (4) the open licensing check recorded in `AGENTS.md` and on the methodology page.

## Done

- Branch `claude/wizardly-hypatia-gt1ci8`, pull request https://github.com/alo-labs/valuerank/pull/7 (open, ready for review, into `main`). Head includes `main` up to `2b81c40` (v3.9.0 plus the benchmark-candidate research); the later `d9832fb` only edits the 2026-11-29 handoff and needs no merge.
- New: `valuerank/positioning.py` (shared copy), `valuerank/plan_allowances.py` (loader, ranges, route match), `data/plan_allowance_measurements.json` (research Tables 3 and 3b: Claude Max 20x, ChatGPT Pro 200), `valuerank/site/templates/partials/positioning.html`, `tests/test_plan_allowances.py`.
- Changed: `valuerank/emit_docs.py`, `valuerank/site/viewmodel.py`, `valuerank/site/evidence.py` (`measurement_grade`), templates `plans.html`, `model.html`, `methodology.html`, the three page fixtures, the template, view-model and emitter tests, `docs/site-data-contract.md`, `docs/architecture.md`, `docs/repository-layout.md`, `docs/refresh-and-release.md`, `AGENTS.md` (sections "Upstream data licensing" and "Positioning claim").
- Generated outputs regenerated with `VALUERANK_NOW` pinned to `data/ranking_summary.json` `observedAt` (2026-12-03T06:46:36Z). No score, rank, anchor or route changed.
- `npm run verify` green on the PR head: Python at 100% line and branch coverage, JS, e2e (Chromium via a symlink from the pinned build to the installed one), docs reproducible. GitHub CI green on both matrix jobs; no review threads or comments.

## Left

- The merge. The owner's publishing rule (`AGENTS.md`, "Publishing", 2026-12-02) merges a PR once CI is green and, for methodology text, after the O209-style review. This PR changes methodology text (positioning paragraphs, plan-basis caveats, licensing section), so the review is outstanding; the session did not merge.
- After the merge, confirm the deployed site shows the new sections on `/plans/`, `/methodology/` and a model page (for example `/models/claude-opus-5-5/`).
- Open research-level items the PR does not touch: the licensing check with Artificial Analysis and LiveBench (an owner action), and the neighbour watch on the next refresh.

## How to resume

1. `git fetch origin && git checkout claude/wizardly-hypatia-gt1ci8`. If `main` has moved, `git merge origin/main`, take `main`'s versions of generated files on conflict, resolve any source conflict by hand, then `VALUERANK_NOW=$(node -p "require('./data/ranking_summary.json').observedAt") npm run build:docs` and `npm run verify`; commit and push.
2. Run the O209-style review of the changed methodology text (the changed-text extract approach is described in `planning/handoffs/HANDOFF-2026-11-29.md` and `research/2026-10-19-methodology-codesign/HANDOFF.md`), fold in valid findings, push.
3. Merge when CI is green on the head, then check the live site.
