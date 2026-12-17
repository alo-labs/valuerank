# Stage 4: HyperResearch (headless), Anthropic (2026-12-17): NOT RUN, blocked

Outcome: not completed. No stage-4 search, fetch-based research, synthesis or verification ran through the pipeline. The stage is blocked on the Claude Code sign-in, which the headless run needs.

## What was set up (outside the repository)
- Virtualenv: `/Users/shafqat/projects/valuerank-ember11/e3-anthropic/hr-venv` (Python 3.12.13). `hyperresearch` 0.13.3 installed from PyPI (`hyperresearch --version` checked).
- Vault: `/Users/shafqat/projects/valuerank-ember11/e3-anthropic/hr-vault` (`hyperresearch init`; `web_provider` builtin).
- Run tag `plan-allowance-anthropic-9c48d3`, profile `full`, created with `hyperresearch run init`, then set to blocked with `hyperresearch run block --on claude-sign-in-expired`. No budget set.
- Two plain `hyperresearch fetch` calls (Anthropic help pages "Claude Fable 5.2 launch offers" and "What is a limit reset?") saved as vault notes. These are fetches, not a stage-4 search. The same pages are archived by plain GET in `stage1/supplement/`, with SHA-256 in `stage1/MANIFEST.tsv`.

## Why it did not run
- `claude -p` (needed by the headless pipeline) failed five times, at about 05:56, 06:34, 06:55, 07:20 and 07:28 UTC. The message: "Failed to authenticate: this login reached its time limit and cannot be renewed. Run `claude auth login` to sign in again, or use `claude setup-token` ...". `claude auth status` reports `loggedIn: true` with `loginExpiresAt` 2026-12-15T10:51:53Z.
- `hyperresearch research` refuses to search with the builtin provider: "Provider 'builtin' cannot search. Use your agent's built-in search, then pipe URLs into 'hyperresearch fetch'." So the search step needs an agent session with search.
- No credential was read, printed, copied or minted, and no re-authentication was attempted from this lane.

## What is needed to finish stage 4
1. The owner or Orchestrator re-authenticates Claude Code on the Mac (`claude auth login`), or sets a setup token for unattended jobs. This lane does not do that.
2. Re-run the 2026-12-02 stage-4 method for the nine Anthropic cells (pattern: `research/2026-12-02-plan-allowances/stage4/prompt.txt`; window 2026-11-17..2026-12-17; archive and MANIFEST rules as in that prompt) under a fresh vault tag. Then archive every page relied on with SHA-256 in this folder and update this README and its outcome line.
3. Until then, under O222 and O224, no Anthropic cell may be published as "no Plan route" or admitted on stages 1-3 alone. The verdicts in `../README.md` are "not admitted, route unchanged", the safe default. Stage 4 can only add reports.

## Archive
`MANIFEST.tsv` lists no pages: the stage was not run.
